import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import bench
from bench import compare, gap


class GapTest(unittest.TestCase):
    def test_relative_gap(self):
        self.assertAlmostEqual(gap(10.0, 8.0), 0.2)
        self.assertAlmostEqual(gap(-10.0, -8.0), 0.2)  # a maximization problem in minimization form
        self.assertEqual(gap(0.0, 0.0), 0.0)
        self.assertEqual(gap(0.0, 5.0), 1.0)

    def test_missing_value_or_sign_change_is_full_gap(self):
        self.assertEqual(gap(None, 5.0), 1.0)
        self.assertEqual(gap(5.0, None), 1.0)
        self.assertEqual(gap(None, None), 1.0)
        self.assertEqual(gap(2.0, -1.0), 1.0)

    def test_values_within_the_tolerance_have_no_gap(self):
        self.assertEqual(gap(1.44e-7, 0.0), 0.0)  # as compare() finds them the same
        self.assertEqual(gap(-1e-7, 1e-7), 0.0)
        self.assertEqual(gap(1000.05, 1000.0), 0.0)
        self.assertAlmostEqual(gap(1000.2, 1000.0), 0.2 / 1000.2)


class CompareTest(unittest.TestCase):
    def test_lower_is_better_beyond_tolerance(self):
        self.assertEqual(compare(10.0, 9.0), 1)
        self.assertEqual(compare(10.0, 11.0), -1)
        self.assertEqual(compare(1000.0, 1000.05), 0)  # within 1e-6 + 1e-4 * 1000
        self.assertEqual(compare(1000.0, 1000.2), -1)

    def test_missing_value_is_worst(self):
        self.assertEqual(compare(None, 5.0), 1)
        self.assertEqual(compare(5.0, None), -1)
        self.assertEqual(compare(None, None), 0)


class LimitSectionTest(unittest.TestCase):
    REF = {"lo": {"objsense": "min", "primalbound": "10", "dualbound": "8"},
           "hi": {"objsense": "max", "primalbound": "10", "dualbound": "12"},
           "none": {"objsense": "min", "primalbound": "10", "dualbound": "8"},
           "done": {"objsense": "min", "primalbound": "1", "dualbound": "1"}}

    def report(self, records):
        run = {"solver": "scip", "set": "test", "time_limit": 60, "workers": 1, "host": "h",
               "arms": {a: {"ref": a, "sha": "0" * 10, "opts": {}} for a in ("base", "cand")}}
        with tempfile.TemporaryDirectory() as d:
            Path(d, "run.json").write_text(json.dumps(run))
            Path(d, "results.jsonl").write_text("".join(json.dumps({"wall": 60, "nodes": None, **r}) + "\n"
                                                        for r in records))
            with mock.patch.object(bench, "reference", return_value=self.REF), redirect_stdout(StringIO()):
                bench.report(d)
            return json.loads(Path(d, "summary.json").read_text())["limits"]

    def test_values_are_compared_in_the_objective_sense(self):
        rec = lambda name, arm, obj, bnd, status="time_limit": {
            "name": name, "arm": arm, "status": status, "objective": obj, "bound": bnd}
        limits = self.report([
            # min: the base has no incumbent; the candidate has a higher (better) bound
            rec("lo", "base", None, 9.0), rec("lo", "cand", 11.0, 9.5),
            # max: the candidate has a higher incumbent and a lower bound, both better
            rec("hi", "base", 8.0, 11.0), rec("hi", "cand", 9.0, 10.5),
            # neither arm has an incumbent; the bounds are equal within the tolerance
            rec("none", "base", None, 9.0), rec("none", "cand", None, 9.0000001),
            # finished in both arms: not counted
            rec("done", "base", 1.0, 1.0, "optimal"), rec("done", "cand", 1.0, 1.0, "optimal"),
        ])
        self.assertEqual(limits["instances"], 3)
        self.assertEqual(limits["incumbents"], [1, 2])
        self.assertEqual(limits["incumbent_change"], {"better": 2, "worse": 0, "same": 0, "missing": 1})
        self.assertEqual(limits["bound_change"], {"better": 2, "worse": 0, "same": 1, "missing": 0})
        self.assertAlmostEqual(limits["final_gap"][0], (1 + 3 / 11 + 1) / 3)
        self.assertAlmostEqual(limits["primal_gap"][0], (1 + 2 / 10 + 1) / 3)
        self.assertAlmostEqual(limits["dual_gap"][1], (0.5 / 10 + 0.5 / 10.5 + 1 / 10) / 3)


if __name__ == "__main__":
    unittest.main()
