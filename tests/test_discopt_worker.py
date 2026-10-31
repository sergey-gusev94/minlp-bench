import json
import math
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import bench
from solvers import discopt_worker


class WorkerTest(unittest.TestCase):
    def record(self, result=None, failure=None):
        model = mock.Mock()
        model.solve.return_value = result
        model.solve.side_effect = failure
        modeling = types.ModuleType("discopt.modeling")
        modeling.from_nl = mock.Mock(return_value=model)
        discopt = types.ModuleType("discopt")
        discopt.__version__ = "fake-version"
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "result.json"
            with mock.patch.dict(sys.modules, {"discopt": discopt, "discopt.modeling": modeling}), \
                    mock.patch.object(sys, "argv", ["worker", "case.nl", "60", str(out)]), \
                    mock.patch.dict("os.environ", {"DISCOPT_MILP_CONCURRENT_CROSS": "0"}):
                discopt_worker.main()
            rec = json.loads(out.read_text())
        modeling.from_nl.assert_called_once_with("case.nl")
        model.solve.assert_called_once_with(time_limit=60.0, threads=1)
        return rec

    def test_returned_error_and_scopes_preserve_legacy_result(self):
        result = types.SimpleNamespace(
            status="error", objective=12, bound=3, node_count=4,
            error="nonlinear row point authority is not qualified",
            algorithm_route="source-bound:numerical-affine-rows", termination=None,
            bound_source=None, gap_certified=False, bound_valid=False,
            incumbent_verification_failed=False,
            solver_stats={"source_refusal": "nonlinear row point authority is not qualified",
                          "source_sha256": "a" * 64, "exact_source": True,
                          "source_point_checked": False, "certificate_scope": None,
                          "primal_scope": None, "global_bound_qualified": False,
                          "suspended_transforms": True, "source_domain": {"lb": [0] * 10000}},
        )
        rec = self.record(result)
        for field, value in {"status": "error", "objective": 12.0, "bound": 3.0,
                             "nodes": 4.0, "milp_concurrent_cross": "0",
                             "discopt_version": "fake-version"}.items():
            self.assertEqual(rec[field], value)
        for field in ("load_time", "solver_time"):
            self.assertGreaterEqual(rec[field], 0)
        self.assertEqual(rec["returned_error"], result.error)
        self.assertNotIn("error", rec)
        self.assertEqual(rec["algorithm_route"], result.algorithm_route)
        self.assertFalse(rec["gap_certified"])
        self.assertEqual(rec["solver_stats"]["source_sha256"], "a" * 64)
        self.assertEqual(rec["solver_stats"]["source_refusal"], result.error)
        self.assertIsNone(rec["solver_stats"]["certificate_scope"])
        self.assertNotIn("source_domain", rec["solver_stats"])

    def test_optional_diagnostics_are_bounded_and_cannot_invalidate_feasible_result(self):
        class Unsupported:
            def __repr__(self):
                raise AssertionError("must not serialize arbitrary objects")

        class Result:
            status, objective, bound, node_count = "feasible", 10, None, 2

            @property
            def algorithm_route(self):
                raise ValueError("unsupported optional accessor")

        for stats in (None, Unsupported(), {"source_refusal": "x" * 10000,
                                           "exact_source": {"nested": True},
                                           "source_sha256": Unsupported(),
                                           "certificate_scope": math.inf,
                                           "primal_scope": [1, 2],
                                           "global_bound_qualified": 10 ** 1000}):
            with self.subTest(stats_type=type(stats).__name__):
                result = Result()
                result.solver_stats = stats
                result.error = Unsupported()
                rec = self.record(result)
                self.assertEqual((rec["status"], rec["objective"], rec["nodes"]), ("feasible", 10, 2))
                self.assertNotIn("error", rec)
                self.assertIsNone(rec["returned_error"])
                self.assertNotIn("algorithm_route", rec)
                json.dumps(rec, allow_nan=False)
                if type(stats) is dict:
                    self.assertEqual(rec["solver_stats"]["source_refusal"], "x" * 2000)
                    for key in stats.keys() - {"source_refusal"}:
                        self.assertIsNone(rec["solver_stats"][key])
                else:
                    self.assertNotIn("solver_stats", rec)

    def test_legacy_result_without_optional_fields_and_real_solve_failures(self):
        rec = self.record(types.SimpleNamespace(status="optimal", objective=0))
        self.assertEqual((rec["status"], rec["objective"], rec["bound"], rec["nodes"]),
                         ("optimal", 0, None, None))
        for failure in (RuntimeError("backend failed"), SystemExit(7)):
            with self.subTest(failure=type(failure).__name__):
                rec = self.record(failure=failure)
                self.assertEqual(rec["status"], "error")
                self.assertEqual(rec["error"], repr(failure))
                self.assertIn(type(failure).__name__, rec["traceback"])
                self.assertNotIn("returned_error", rec)

    def test_raw_record_keeps_diagnostics_without_changing_classification(self):
        for status, expected in (("error", "error"), ("feasible", "limit"), ("optimal", "solved")):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                worker_record = self.record(types.SimpleNamespace(
                    status=status, objective=10, bound=10, node_count=1,
                    error="returned reason", solver_stats={"primal_scope": "captured-original-domain"}))
                run = {"solver": "discopt", "time_limit": 60, "dir": directory,
                       "arms": {"cand": {"build": "/fake-build", "opts": {}}}}

                def launch(*args, **kwargs):
                    work = Path(kwargs["cwd"])
                    (work / "result.json").write_text(json.dumps(worker_record))
                    return mock.Mock(wait=mock.Mock(return_value=0))

                with mock.patch.object(bench.subprocess, "Popen", side_effect=launch):
                    rec = bench.solve({"name": "case", "arm": "cand"}, None, run)
                for key, value in worker_record.items():
                    self.assertEqual(rec[key], value)
                self.assertEqual((rec["name"], rec["arm"], rec["rc"], rec["killed"]),
                                 ("case", "cand", 0, False))
                self.assertEqual(bench.classify(rec, {"primalbound": "10", "dualbound": "10"}), expected)


if __name__ == "__main__":
    unittest.main()
