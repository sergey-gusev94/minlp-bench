"""Narrow regression checks for the protocol's wall-time slowdown audit."""

import unittest

from analyze_run import metrics


def row(name, base_class, cand_class, base_time, cand_time):
    return {
        "instance": name,
        "base_class": base_class,
        "cand_class": cand_class,
        "base_time": str(base_time),
        "cand_time": str(cand_time),
    }


class SlowdownAuditTests(unittest.TestCase):
    def test_finished_to_limit_retains_actual_time_and_classes(self):
        case = row("lost", "solved", "limit", 5, 13)
        result = metrics([case], 10)
        self.assertEqual(result["large_slowdowns"], [case])
        self.assertEqual(result["lost"], ["lost"])
        # The SGM still penalizes unfinished work at the declared limit.
        self.assertAlmostEqual(result["sgm"]["base"], 5)
        self.assertAlmostEqual(result["sgm"]["cand"], 10)

    def test_limit_to_limit_overrun_is_a_slowdown(self):
        case = row("overrun", "limit", "limit", 30, 70)
        result = metrics([case], 30)
        self.assertEqual(result["large_slowdowns"], [case])
        self.assertEqual(result["both_finished"], 0)
        self.assertAlmostEqual(result["sgm_ratio"], 1)

    def test_both_thresholds_are_strict(self):
        cases = [
            row("exact_two", "solved", "solved", 10, 20),
            row("exact_five", "limit", "limit", 2, 7),
            row("above_two", "solved", "limit", 10, 20.000001),
            row("above_five", "limit", "limit", 2, 7.000001),
        ]
        result = metrics(cases, 30)
        self.assertEqual(
            [case["instance"] for case in result["large_slowdowns"]],
            ["above_two", "above_five"],
        )

    def test_rounded_zero_base_time_needs_no_division(self):
        case = row("zero_base", "error", "error", 0, 5.01)
        self.assertEqual(metrics([case], 10)["large_slowdowns"], [case])

    def test_decimal_five_second_boundaries_are_exact(self):
        cases = [
            row("subtract_roundoff", "limit", "limit", "3.30", "8.30"),
            row("addition_roundoff", "limit", "limit", "0.69", "5.69"),
            row("another_boundary", "solved", "limit", "2.03", "7.03"),
            row("strictly_above", "solved", "limit", "3.30", "8.300001"),
        ]
        result = metrics(cases, 30)
        self.assertEqual(
            [case["instance"] for case in result["large_slowdowns"]],
            ["strictly_above"],
        )


if __name__ == "__main__":
    unittest.main()
