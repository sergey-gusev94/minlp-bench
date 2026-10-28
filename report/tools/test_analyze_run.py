"""Narrow regression checks for protocol timing and comparison metadata."""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from analyze_run import metrics

MISSING = object()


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


class CpuPlacementMetadataTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)

    def run_calculator(
        self,
        decision_cpus,
        comparison_cpus,
        *,
        historical_noise_reference=False,
        decision_overrides=None,
        comparison_overrides=None,
        comparison_name="example",
    ):
        directory = Path(tempfile.mkdtemp(dir=self.directory))
        decision = directory / "decision"
        comparison = directory / "comparison"
        for path, candidate, cpus, overrides, name in (
            (decision, "candidate", decision_cpus, decision_overrides, "example"),
            (comparison, "baseline", comparison_cpus, comparison_overrides, comparison_name),
        ):
            path.mkdir()
            metadata = {
                "solver": "scip",
                "time_limit": 60,
                "workers": 2,
                "host": "test-host",
                "memory_mb": 16000,
                "results_recipe": "test-recipe",
                "shift": 1,
                "arms": {
                    "base": {"sha": "baseline", "opts": {}},
                    "cand": {"sha": candidate, "opts": {}},
                },
            }
            if cpus is not MISSING:
                metadata["cpus"] = cpus
            for key, value in (overrides or {}).items():
                if value is MISSING:
                    metadata.pop(key, None)
                else:
                    metadata[key] = value
            (path / "run.json").write_text(json.dumps(metadata))
            (path / "summary.json").write_text(json.dumps({"names": 1}))
            case = row(name, "solved", "solved", 1, 1)
            case.update(base_gap="", cand_gap="", base_nodes="0", cand_nodes="0")
            with (path / "instances.csv").open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(case))
                writer.writeheader()
                writer.writerow(case)
        affected = directory / "affected.txt"
        affected.write_text("example\n")
        output = directory / "output"
        command = [
            sys.executable,
            str(Path(__file__).with_name("analyze_run.py")),
            str(decision),
            "--affected", str(affected),
            "--self-comparison", str(comparison),
            "--label", "cpu-placement",
            "--out", str(output),
        ]
        if historical_noise_reference:
            command.append("--historical-noise-reference")
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )
        return result, output

    def assert_accepted(self, cpus):
        result, output = self.run_calculator(cpus, cpus)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            {path.name for path in output.iterdir()},
            {"analysis.json", "summary.tex", "affected.tex"},
        )
        analysis = json.loads((output / "analysis.json").read_text())
        self.assertEqual(analysis["full"]["instances"], 1)
        self.assertEqual(analysis["full"]["sgm_ratio"], 1)
        self.assertNotIn("historical_noise_reference", analysis)

    def assert_rejected(self, decision_cpus, comparison_cpus):
        result, output = self.run_calculator(decision_cpus, comparison_cpus)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("required metadata: cpus", result.stderr)
        self.assertFalse(output.exists())

    def test_matching_pinned_ordered_list_is_accepted(self):
        self.assert_accepted([2, 7])

    def test_matching_automatic_placement_is_accepted(self):
        self.assert_accepted(None)

    def test_mixed_placement_modes_are_rejected_in_both_directions(self):
        for decision, comparison in (([2, 7], None), (None, [2, 7])):
            with self.subTest(decision=decision, comparison=comparison):
                self.assert_rejected(decision, comparison)

    def test_different_or_reordered_pinned_lists_are_rejected(self):
        for comparison in ([2, 8], [7, 2]):
            with self.subTest(comparison=comparison):
                self.assert_rejected([2, 7], comparison)

    def test_missing_metadata_is_rejected_even_against_none(self):
        for decision, comparison in (
            (MISSING, [2, 7]),
            ([2, 7], MISSING),
            (MISSING, None),
            (None, MISSING),
            (MISSING, MISSING),
        ):
            with self.subTest(decision=decision, comparison=comparison):
                self.assert_rejected(decision, comparison)

    def test_historical_mode_records_exact_profile_differences(self):
        measured = {
            "workers": 24,
            "cpus": None,
            "results_recipe": "automatic-recipe",
            "bench_commit": "automatic-bench",
        }
        reference = {
            "workers": 48,
            "cpus": list(range(48)),
            "results_recipe": "pinned-recipe",
            "bench_commit": "pinned-bench",
        }
        result, output = self.run_calculator(
            None,
            list(range(48)),
            historical_noise_reference=True,
            decision_overrides=measured,
            comparison_overrides=reference,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        analysis = json.loads((output / "analysis.json").read_text())
        note = analysis["historical_noise_reference"]
        self.assertEqual(
            set(note),
            {"measured_profile", "reference_profile", "differences", "interpretation"},
        )
        self.assertEqual(note["measured_profile"], measured)
        self.assertEqual(note["reference_profile"], reference)
        self.assertEqual(
            note["differences"],
            {
                key: {"measured": measured[key], "reference": reference[key]}
                for key in measured
            },
        )
        self.assertIsInstance(note["interpretation"], str)
        self.assertTrue(note["interpretation"].strip())
        self.assertIn("historical", note["interpretation"].lower())
        self.assertIn("not a current-profile noise estimate", note["interpretation"])
        self.assertEqual(analysis["full"]["sgm_ratio"], 1)

    def test_profile_transition_requires_the_explicit_flag(self):
        cases = [
            (
                None, list(range(48)),
                {"workers": 24, "results_recipe": "automatic-recipe",
                 "bench_commit": "automatic-bench"},
                {"workers": 48, "results_recipe": "pinned-recipe",
                 "bench_commit": "pinned-bench"},
                "workers",
            ),
            (None, None, {"workers": 24}, {"workers": 48}, "workers"),
            (
                None, None,
                {"results_recipe": "automatic-recipe"},
                {"results_recipe": "pinned-recipe"},
                "results_recipe",
            ),
        ]
        for decision_cpus, comparison_cpus, decision, comparison, key in cases:
            with self.subTest(decision=decision, comparison=comparison):
                result, output = self.run_calculator(
                    decision_cpus,
                    comparison_cpus,
                    decision_overrides=decision,
                    comparison_overrides=comparison,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("metadata: " + key, result.stderr)
                self.assertFalse(output.exists())

    def test_historical_mode_keeps_the_hard_guards(self):
        cases = [
            (
                {"arms": {"base": {"sha": "different", "opts": {}},
                          "cand": {"sha": "candidate", "opts": {}}}},
                {}, "example", "Self-comparison",
            ),
            (
                {},
                {"arms": {"base": {"sha": "baseline", "opts": {}},
                          "cand": {"sha": "different", "opts": {}}}},
                "example", "Self-comparison",
            ),
            ({"solver": "discopt"}, {}, "example", "Self-comparison"),
            ({"time_limit": 30}, {}, "example", "Self-comparison"),
            ({"host": "other-host"}, {}, "example", "metadata: host"),
            ({}, {"memory_mb": 32000}, "example", "metadata: memory_mb"),
            (
                {"arms": {"base": {"sha": "baseline", "opts": {"x": "1"}},
                          "cand": {"sha": "candidate", "opts": {}}}},
                {}, "example", "empty options",
            ),
            (
                {},
                {"arms": {"base": {"sha": "baseline", "opts": {"x": "1"}},
                          "cand": {"sha": "baseline", "opts": {}}}},
                "example", "empty options",
            ),
            (
                {},
                {"arms": {"base": {"sha": "baseline", "opts": {}},
                          "cand": {"sha": "baseline", "opts": {"x": "1"}}}},
                "example", "empty options",
            ),
            ({}, {"shift": 2}, "example", "one-second shift"),
            ({}, {}, "other", "different instance sets"),
        ]
        for decision, comparison, name, diagnostic in cases:
            with self.subTest(decision=decision, comparison=comparison, name=name):
                result, output = self.run_calculator(
                    None,
                    list(range(48)),
                    historical_noise_reference=True,
                    decision_overrides={"workers": 24, **decision},
                    comparison_overrides={"workers": 48, **comparison},
                    comparison_name=name,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(diagnostic, result.stderr)
                self.assertFalse(output.exists())

    def test_historical_mode_still_requires_profile_keys(self):
        for key in ("workers", "cpus", "results_recipe"):
            for missing_decision, missing_comparison in (
                (True, False), (False, True), (True, True),
            ):
                with self.subTest(
                    key=key,
                    missing_decision=missing_decision,
                    missing_comparison=missing_comparison,
                ):
                    decision = {key: MISSING} if missing_decision else {}
                    comparison = {key: MISSING} if missing_comparison else {}
                    result, output = self.run_calculator(
                        None,
                        None,
                        historical_noise_reference=True,
                        decision_overrides=decision,
                        comparison_overrides=comparison,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("metadata: " + key, result.stderr)
                    self.assertFalse(output.exists())

    def test_historical_flag_only_adds_the_annotation(self):
        for decision, comparison in (
            ({}, {}),
            ({"bench_commit": "new-bench"}, {"bench_commit": "old-bench"}),
        ):
            with self.subTest(decision=decision, comparison=comparison):
                strict, output = self.run_calculator(
                    [2, 7],
                    [2, 7],
                    decision_overrides=decision,
                    comparison_overrides=comparison,
                )
                self.assertEqual(strict.returncode, 0, strict.stderr)
                before = {path.name: path.read_bytes() for path in output.iterdir()}
                original = json.loads(before["analysis.json"])
                self.assertNotIn("historical_noise_reference", original)
                historical = subprocess.run(
                    [*strict.args, "--historical-noise-reference"],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(historical.returncode, 0, historical.stderr)
                analysis = json.loads((output / "analysis.json").read_text())
                note = analysis.pop("historical_noise_reference")
                self.assertEqual(analysis, original)
                self.assertEqual((output / "summary.tex").read_bytes(), before["summary.tex"])
                self.assertEqual((output / "affected.tex").read_bytes(), before["affected.tex"])
                expected = (
                    {"bench_commit": {"measured": "new-bench", "reference": "old-bench"}}
                    if decision else {}
                )
                self.assertEqual(note["differences"], expected)
                if not decision:
                    self.assertIsNone(note["measured_profile"]["bench_commit"])
                    self.assertIsNone(note["reference_profile"]["bench_commit"])


if __name__ == "__main__":
    unittest.main()
