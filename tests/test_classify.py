import unittest

from bench import classify

MIN = {"objsense": "min", "primalbound": "10", "dualbound": "9"}
MAX = {"objsense": "max", "primalbound": "10", "dualbound": "11"}
INFEASIBLE = {"objsense": "min", "primalbound": "", "dualbound": "inf"}
NO_REFERENCE = {"objsense": "min", "primalbound": "", "dualbound": ""}


def rec(status, objective=None, bound=None, killed=False):
    return {"status": status, "objective": objective, "bound": bound, "killed": killed}


class ClassifyTest(unittest.TestCase):
    def test_consistent_optimum_is_solved(self):
        self.assertEqual(classify(rec("optimal", 10.0, 10.0), MIN), "solved")
        self.assertEqual(classify(rec("optimal", 10.0, 10.0), MAX), "solved")

    def test_optimum_worse_than_known_value_is_wrong(self):
        self.assertEqual(classify(rec("optimal", 10.5, 10.5), MIN), "wrong")
        self.assertEqual(classify(rec("optimal", 9.5, 9.5), MAX), "wrong")

    def test_bound_cutting_off_known_value_is_wrong(self):
        self.assertEqual(classify(rec("time_limit", 12.0, 10.5), MIN), "wrong")
        self.assertEqual(classify(rec("time_limit", 8.0, 9.5), MAX), "wrong")

    def test_value_better_than_proven_bound_is_wrong(self):
        self.assertEqual(classify(rec("time_limit", 8.0, 7.0), MIN), "wrong")
        self.assertEqual(classify(rec("time_limit", 12.0, 13.0), MAX), "wrong")

    def test_infeasibility(self):
        self.assertEqual(classify(rec("infeasible"), MIN), "wrong")
        self.assertEqual(classify(rec("infeasible"), INFEASIBLE), "solved")
        self.assertEqual(classify(rec("time_limit", 5.0), INFEASIBLE), "wrong")
        self.assertEqual(classify(rec("infeasible"), NO_REFERENCE), "unverified")

    def test_limits_and_errors(self):
        self.assertEqual(classify(rec("time_limit", 11.0, 9.5), MIN), "limit")
        self.assertEqual(classify(rec("optimal", 3.0, 3.0), NO_REFERENCE), "unverified")
        self.assertEqual(classify(rec("error"), MIN), "error")
        self.assertEqual(classify(rec(None), MIN), "error")

    def test_killed_solve_is_limit_unless_wrong_or_error(self):
        self.assertEqual(classify(rec(None, killed=True), MIN), "limit")
        self.assertEqual(classify(rec(None, 12.0, 10.5, killed=True), MIN), "wrong")
        self.assertEqual(classify(rec("infeasible", killed=True), MIN), "wrong")
        self.assertEqual(classify(rec("optimal", 10.5, 10.5, killed=True), MIN), "wrong")
        self.assertEqual(classify(rec("optimal", 10.0, 10.0, killed=True), MIN), "limit")
        self.assertEqual(classify(rec("error", killed=True), MIN), "error")


if __name__ == "__main__":
    unittest.main()
