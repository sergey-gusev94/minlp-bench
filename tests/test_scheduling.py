import argparse
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import bench


class LaunchTest(unittest.TestCase):
    def launch(self, solver):
        with tempfile.TemporaryDirectory() as d:
            run = {"solver": solver, "time_limit": 60, "memory_mb": 16000, "dir": d, "scip_deps": "/deps",
                   "arms": {"cand": {"build": "/build", "opts": {}}}}
            with mock.patch.object(bench.subprocess, "Popen") as popen:
                popen.return_value.wait.return_value = 0
                bench.solve({"name": "case", "arm": "cand"}, run)
            return popen.call_args

    def test_solvers_start_directly_with_one_thread_in_their_libraries(self):
        for solver, executable in (("discopt", "/build/venv/bin/python"), ("scip", "/build/build/bin/scip")):
            with self.subTest(solver=solver):
                call = self.launch(solver)
                self.assertEqual(call.args[0][0], executable)
                for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
                    self.assertEqual(call.kwargs["env"][key], "1")

    def test_scip_prints_the_statistics_after_the_solve(self):
        cmd = self.launch("scip").args[0]
        self.assertLess(cmd.index("optimize"), cmd.index("display statistics"))
        self.assertLess(cmd.index("display statistics"), cmd.index("quit"))


class SetNameTest(unittest.TestCase):
    def test_load_set_accepts_affected_lists_and_rejects_other_paths(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(bench, "ROOT", Path(d)):
            (Path(d) / "sets/affected").mkdir(parents=True)
            (Path(d) / "sets/full.txt").write_text("a\n# note\nb\n")
            (Path(d) / "sets/affected/scip-x.txt").write_text("b\n")
            self.assertEqual(bench.load_set("full"), ["a", "b"])
            self.assertEqual(bench.load_set("affected/scip-x"), ["b"])
            for bad in ("affected/absent", "../full", "other/full"):
                with self.subTest(bad=bad), self.assertRaisesRegex(SystemExit, "unknown test set"):
                    bench.load_set(bad)


class SideBySideRunTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        data = self.home / "minlplib"
        (data / "nl").mkdir(parents=True)
        for name in ("case", "other"):
            (data / f"nl/{name}.nl").touch()
        lists = {"test": ["case", "other"], "affected/scip-x": ["case"], "affected/scip-bad": ["absent"]}
        replacements = {
            "HOME": self.home, "DATA": data,
            "load_set": mock.Mock(side_effect=lists.__getitem__),
            "resolve": mock.Mock(return_value="a" * 40),
            "build": mock.Mock(return_value=Path("/build")),
            "git": mock.Mock(return_value="harness-commit"),
            "solve": mock.Mock(side_effect=lambda task, run: {**task, "wall": 0.0, "status": "optimal"}),
            "report": mock.Mock(),
        }
        patch = mock.patch.multiple(bench, **replacements)
        patch.start()
        self.addCleanup(patch.stop)

    def run_harness(self, out, workers=2, time_limit=60, solver="scip", affected=None, feature=None, set_name="test"):
        args = argparse.Namespace(solver=solver, set=set_name, base="baseline", cand="candidate",
                                  time_limit=time_limit, memory_mb=16000, workers=workers, base_opt=[], cand_opt=[],
                                  out=str(out), feature=feature, affected=affected)
        with redirect_stdout(StringIO()):
            bench.run_bench(args)
        records = [json.loads(line) for line in (Path(out) / "results.jsonl").read_text().splitlines()]
        return json.loads((Path(out) / "run.json").read_text()), records

    def test_every_run_solves_both_arms_of_every_instance(self):
        for out in ("first", "second"):
            run, records = self.run_harness(self.home / out)
            self.assertEqual(sorted((r["name"], r["arm"]) for r in records),
                             [("case", "base"), ("case", "cand"), ("other", "base"), ("other", "cand")])
        self.assertEqual(run["instances"], ["case", "other"])
        self.assertFalse((self.home / "baselines").exists())

    def test_the_shift_depends_on_the_time_limit(self):
        self.assertEqual(self.run_harness(self.home / "a", time_limit=60)[0]["shift"], 1.0)
        self.assertEqual(self.run_harness(self.home / "b", time_limit=600)[0]["shift"], 10.0)

    def test_the_memory_limit_is_recorded_for_scip_only(self):
        self.assertEqual(self.run_harness(self.home / "a", solver="scip")[0]["memory_mb"], 16000)
        self.assertIsNone(self.run_harness(self.home / "b", solver="discopt")[0]["memory_mb"])

    def test_the_affected_list_and_feature_are_copied_into_run_json(self):
        run, _ = self.run_harness(self.home / "a", affected="scip-x", feature="gate")
        self.assertEqual(run["affected"], {"name": "scip-x", "instances": ["case"]})
        self.assertEqual(run["feature"], "gate")

    def test_an_affected_instance_without_a_model_stops_before_any_build(self):
        with self.assertRaisesRegex(SystemExit, "absent"):
            self.run_harness(self.home / "a", affected="scip-bad")
        bench.build.assert_not_called()

    def test_a_relative_output_directory_becomes_absolute(self):
        previous = os.getcwd()
        os.chdir(self.home)
        self.addCleanup(os.chdir, previous)
        run, _ = self.run_harness("relative")
        self.assertEqual(Path(run["dir"]), (self.home / "relative").resolve())

    def test_resume_keeps_records_and_rejects_changed_workers(self):
        out = self.home / "a"
        _, records = self.run_harness(out)
        bench.solve.reset_mock()
        self.run_harness(out)
        bench.solve.assert_not_called()
        with self.assertRaisesRegex(SystemExit, "workers differ"):
            self.run_harness(out, workers=1)
        self.assertEqual([json.loads(line) for line in (out / "results.jsonl").read_text().splitlines()], records)

    def test_resume_solves_only_what_is_missing(self):
        out = self.home / "a"
        self.run_harness(out)
        lines = (out / "results.jsonl").read_text().splitlines()
        (out / "results.jsonl").write_text("\n".join(lines[:3]) + "\n")
        bench.solve.reset_mock()
        _, records = self.run_harness(out)
        self.assertEqual(bench.solve.call_count, 1)
        self.assertEqual(len(records), 4)

    def test_invalid_worker_counts_are_rejected(self):
        for workers in (0, -1):
            with self.subTest(workers=workers), self.assertRaisesRegex(SystemExit, "workers must be at least 1"):
                self.run_harness(self.home / "a", workers=workers)
        bench.build.assert_not_called()


class ReportTest(unittest.TestCase):
    REF = {"both": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
           "half": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
           "free": {"objsense": "min", "primalbound": "", "dualbound": ""}}

    def report(self, records, **run_fields):
        run = {"solver": "scip", "set": "test", "time_limit": 60, "workers": 1, "host": "h",
               "arms": {a: {"ref": a, "sha": "0" * 10, "opts": {}} for a in ("base", "cand")}, **run_fields}
        with tempfile.TemporaryDirectory() as d:
            Path(d, "run.json").write_text(json.dumps(run))
            Path(d, "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
            with mock.patch.object(bench, "reference", return_value=self.REF), redirect_stdout(StringIO()):
                bench.report(d)
            return (json.loads(Path(d, "summary.json").read_text()), Path(d, "report.md").read_text(),
                    Path(d, "instances.csv").read_text())

    @staticmethod
    def rec(name, arm, obj=10.0, status="optimal", wall=1.0, **extra):
        return {"name": name, "arm": arm, "wall": wall, "status": status, "objective": obj, "bound": obj, "nodes": 1,
                **extra}

    def test_an_unpaired_or_unsolved_instance_is_reported_and_stays_out_of_the_comparison(self):
        summary, text, table = self.report(
            [self.rec("both", "base"), self.rec("both", "cand"), self.rec("half", "base")],
            instances=["both", "half", "never"])
        self.assertEqual(summary["names"], 1)
        self.assertEqual(summary["unpaired"], {"half": ["cand"], "never": ["base", "cand"]})
        self.assertIn("2 requested instances lack a result", text)
        self.assertIn("| half | cand |", text)
        self.assertIn(",missing,", next(line for line in table.splitlines() if line.startswith("half,")))

    def test_arms_that_finish_with_different_objectives_are_flagged_without_a_reference(self):
        summary, text, _ = self.report([self.rec("free", "base", 5.0), self.rec("free", "cand", 6.0),
                                        self.rec("both", "base"), self.rec("both", "cand", 10.0 + 1e-6)])
        self.assertEqual(summary["disagreements"], ["free"])
        self.assertIn("different objectives", text)

    def test_marker_lines_win_over_plugin_statistics_in_the_feature_columns(self):
        marker = {"features": {"gate": {"applicable": 1, "acted": 1, "seconds": 0.5}},
                  "plugins": {"gate": {"time": 9.0, "calls": 0, "changes": 0}}}
        self.assertEqual(bench.feature_columns(marker, "gate"), (1, 1, 0.5))
        plugin = {"features": {}, "plugins": {"gate": {"time": 2.0, "calls": 3, "changes": 0}}}
        self.assertEqual(bench.feature_columns(plugin, "gate"), (1, 0, 2.0))

    def test_plugin_names_match_as_scip_cuts_them(self):
        rec = {"plugins": {"shared-scalar-cub": {"time": 1.0, "calls": 1, "changes": 4}}}
        self.assertEqual(bench.feature_columns(rec, "shared-scalar-cubic-cuts"), (1, 1, 1.0))

    def test_an_unknown_feature_stays_unknown(self):
        self.assertEqual(bench.feature_columns({"plugins": {"other": {}}, "features": {}}, "gate"), (None, None, None))
        self.assertEqual(bench.feature_columns({"status": "optimal"}, None), (None, None, None))

    def test_the_affected_sections_come_with_a_list(self):
        records = [self.rec("both", "base"), self.rec("both", "cand"), self.rec("half", "base"), self.rec("half", "cand")]
        _, text, _ = self.report(records, affected={"name": "x", "instances": ["both"]})
        self.assertIn("### Affected set A", text)
        self.assertIn("### Outside A", text)
        self.assertNotIn("### Affected set A", self.report(records)[1])


if __name__ == "__main__":
    unittest.main()
