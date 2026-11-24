import re
import unittest
from pathlib import Path

from bench import REFUSAL_CHARS, classify, parse_features, parse_refusals, parse_scip

DATA = Path(__file__).parent / "data"
# MINLPLib reference values; both instances maximize.
SPORTTOURNAMENT30 = {"objsense": "max", "primalbound": "422.0", "dualbound": "425.0489482"}


class KilledScipTest(unittest.TestCase):
    """Logs of SCIP 10.1.0 killed with SIGKILL during the solve, ending inside the progress table."""

    def test_last_progress_line_gives_objective_and_bound(self):
        rec = parse_scip((DATA / "scip_killed_sporttournament30.txt").read_text())
        self.assertIsNone(rec["status"])
        self.assertEqual((rec["objective"], rec["bound"]), (262.0, 452.8861))
        # The values are in the original (max) sense, so the bound is consistent with the reference.
        self.assertEqual(classify({**rec, "killed": True}, SPORTTOURNAMENT30), "limit")

    def test_no_incumbent(self):
        rec = parse_scip((DATA / "scip_killed_blend480.txt").read_text())
        self.assertEqual((rec["objective"], rec["bound"]), (None, 10.88051))

    def test_line_cut_off_by_the_kill_is_skipped(self):
        text = (DATA / "scip_killed_sporttournament30.txt").read_text()
        rec = parse_scip(text + "  3.7s|     1 |     0 | 26200 |     - |    39M |   0 |1276 | 841 |2607 | 957 | 25 |")
        self.assertEqual((rec["objective"], rec["bound"]), (262.0, 452.8861))

    def test_unterminated_last_row_is_skipped(self):
        # With primalbound as the last column, a cut inside its value keeps every separator.
        text = (" time | node  |  dualbound   | primalbound  \n"
                "  1.0s|     1 | 1.000000e+02 | 2.020000e+02 \n"
                "  2.0s|     1 | 1.100000e+02 | 2.020000e+0")
        rec = parse_scip(text)
        self.assertEqual((rec["objective"], rec["bound"]), (202.0, 100.0))
        rec = parse_scip(text + "2 \n")
        self.assertEqual((rec["objective"], rec["bound"]), (202.0, 110.0))

    def test_row_is_read_with_its_own_header(self):
        # A new header (other columns) and then the kill, before a row of the new layout.
        text = (" time | node  |  dualbound   | primalbound  \n"
                "  1.0s|     1 | 1.000000e+02 | 2.020000e+02 \n")
        for head in (" time | node  | primalbound  |  dualbound   \n",  # same cells, other order
                     " time | node  | left  |  dualbound   | primalbound  \n"):  # more cells
            rec = parse_scip(text + head)
            self.assertEqual((rec["objective"], rec["bound"]), (202.0, 100.0))

    def test_final_statistics_take_precedence(self):
        text = (DATA / "scip_killed_sporttournament30.txt").read_text() + (
            "\nSCIP Status        : solving was interrupted [time limit reached]\n"
            "Primal Bound       : +2.62000000000000e+02 (5 solutions)\n"
            "Dual Bound         : +4.51696838413117e+02\n")
        rec = parse_scip(text)
        self.assertEqual((rec["status"], rec["objective"], rec["bound"]), ("time_limit", 262.0, 451.696838413117))


class FinalStatisticsTest(unittest.TestCase):
    """The log of SCIP 10.1.0 on tspn05: optimize, display statistics, stopped by a 6 s limit."""

    @classmethod
    def setUpClass(cls):
        cls.text = (DATA / "scip_statistics_tspn05.txt").read_text()
        cls.rec = parse_scip(cls.text)

    def test_the_short_results_are_unchanged_by_the_full_statistics(self):
        self.assertEqual(self.rec["status"], "time_limit")
        self.assertIsNotNone(self.rec["objective"])
        self.assertIsNotNone(self.rec["bound"])
        self.assertIsNotNone(self.rec["nodes"])

    def test_nodes_are_the_total_over_restarts(self):
        restarted = "SCIP Status        : problem is solved [optimal solution found]\n" \
                    "Solving Nodes      : 7 (total of 900 nodes in 2 runs)\n"
        self.assertEqual(parse_scip(restarted)["nodes"], 900.0)
        self.assertEqual(parse_scip(restarted.replace(" (total of 900 nodes in 2 runs)", ""))["nodes"], 7.0)

    def test_lp_iterations_add_the_disjoint_rows(self):
        # dual LP 817 + diving/probing LP 359; other rows of this log are zero.
        self.assertEqual(self.rec["lp_iterations"], 817 + 359)

    def test_lp_iterations_leave_out_the_rows_that_are_subsets(self):
        text = self.text.replace("  resolve instable :       0.00          0          0",
                                 "  resolve instable :       0.00          5        500")
        text = text.replace("    (at root node) :          -          0          0",
                            "    (at root node) :          -          7        700")
        self.assertEqual(parse_scip(text)["lp_iterations"], 817 + 359)

    def test_the_root_bound_is_the_final_dual_bound_of_the_root_section(self):
        self.assertAlmostEqual(self.rec["root_bound"], 85.7811776223688)

    def test_the_integral_is_normalized_to_gap_fraction_times_seconds(self):
        self.assertAlmostEqual(self.rec["pdi"], 5.1242)

    def test_plugins_hold_time_calls_and_changes(self):
        plugins = self.rec["plugins"]
        self.assertEqual(plugins["nonlinear"], {"time": 0.0, "calls": 4, "changes": 1})
        self.assertEqual(plugins["aggregation"]["calls"], 23)
        self.assertEqual(plugins["aggregation"]["time"], 0.1)
        self.assertGreater(plugins["aggregation"]["changes"], 0)
        self.assertEqual(plugins["redvub"], {"time": 0.0, "calls": 0, "changes": 0})

    def test_rows_that_are_not_plugins_are_left_out(self):
        for name in ("cut pool", "root node", "> cmir"):
            self.assertNotIn(name, self.rec["plugins"])

    def test_a_row_outside_the_plugin_tables_does_not_count(self):
        self.assertEqual(self.rec["plugins"]["gomory"]["calls"], 10)  # the cut selector table has a gomory row too

    def test_dash_values_are_unknown(self):
        text = self.text.replace("  Final Dual Bound : +8.57811776223688e+01", "  Final Dual Bound :          -")
        text = text.replace("  primal-dual      :     512.42      84.14",
                            "  primal-dual      :          -          - (problem infeasible)")
        rec = parse_scip(text)
        self.assertIsNone(rec["root_bound"])
        self.assertIsNone(rec["pdi"])

    def test_a_killed_solve_has_no_statistics(self):
        rec = parse_scip((DATA / "scip_killed_blend480.txt").read_text())
        self.assertIsNone(rec["lp_iterations"])
        self.assertIsNone(rec["root_bound"])
        self.assertIsNone(rec["pdi"])
        self.assertEqual(rec["plugins"], {})


class FeatureMarkerTest(unittest.TestCase):
    def test_captured_composite_markers_match_the_harness(self):
        # Complete lines captured from the SCIP and discopt activation probes.
        for solver, line, seconds in (
            ("scip", "[feature] name=composite applicable=1 acted=1 seconds=0.173685000", 0.173685),
            ("discopt", "[feature] name=composite applicable=1 acted=1 seconds=2.615842336", 2.615842336),
        ):
            with self.subTest(solver=solver):
                self.assertEqual(parse_features(line + "\n"), {
                    "composite": {"applicable": 1, "acted": 1, "seconds": seconds},
                })
                self.assertEqual(parse_features(line + " visits=42\n"), {})

    def test_the_format_in_the_protocol_is_the_one_the_parser_reads(self):
        protocol = (Path(__file__).parent.parent / "PROTOCOL.md").read_text()
        documented = re.search(r"`(\[feature\][^`]*)`", protocol).group(1)
        line = (documented.replace("<name>", "gate").replace("<0|1>", "1", 1).replace("<0|1>", "0")
                .replace("<float>", "0.5"))
        self.assertEqual(parse_features(line + "\n"), {"gate": {"applicable": 1, "acted": 0, "seconds": 0.5}})

    def test_allocation_projection_real_scip_and_discopt_markers(self):
        # Captured from the native debug restart and deadline regression logs.
        # Counters belong on their own line, never after the seconds value.
        for seconds in ("0.005034000", "1.478145248"):
            line = ("[feature] name=allocationprojection applicable=1 acted=1 "
                    f"seconds={seconds}\n")
            with self.subTest(seconds=seconds):
                text = "[allocationprojection] candidates=250 rows=134\n" + line
                self.assertEqual(parse_features(text), {
                    "allocationprojection": {
                        "applicable": 1, "acted": 1, "seconds": float(seconds),
                    },
                })
                self.assertEqual(parse_features(line.rstrip() + " rows=134\n"), {})

    def test_dualgap_native_incumbent_only_action(self):
        # Captured from the native deferred-call regression: successful storage
        # is an action even when neither a bound nor a fixing is published.
        text = (DATA / "dualgap_incumbent_only_scip.txt").read_text()
        self.assertIn("published=0 incumbents=1", text)
        self.assertIn("fixings=0", text)
        feature = parse_features(text)["dual-gap-budgets"]
        self.assertEqual((feature["applicable"], feature["acted"]), (1, 1))
        self.assertGreater(feature["seconds"], 0)

    def test_lines_aggregate_per_name(self):
        text = ("output\n"
                "[feature] name=gate applicable=1 acted=0 seconds=0.25\n"
                "[feature] name=gate applicable=0 acted=1 seconds=1e-1\n"
                "[feature] name=other applicable=0 acted=0 seconds=2\n"
                "more output\n")
        features = parse_features(text)
        self.assertEqual(features["other"], {"applicable": 0, "acted": 0, "seconds": 2.0})
        self.assertEqual((features["gate"]["applicable"], features["gate"]["acted"]), (1, 1))
        self.assertAlmostEqual(features["gate"]["seconds"], 0.35)

    def test_real_termwise_markers_from_both_solvers(self):
        for solver in ("scip", "discopt"):
            with self.subTest(solver=solver):
                text = (DATA / f"termwise_{solver}_markers.txt").read_text()
                features = parse_features(text)
                self.assertEqual(set(features), {"termwiseconvexity"})
                feature = features["termwiseconvexity"]
                self.assertEqual((feature["applicable"], feature["acted"]), (1, 1))
                self.assertGreater(feature["seconds"], 0.0)

    def test_malformed_lines_are_ignored(self):
        for line in ("[feature] name=gate applicable=2 acted=0 seconds=1", "[feature] name=gate acted=0 seconds=1",
                     "[feature] name=gate applicable=1 acted=0 seconds=nan", "x [feature] name=gate applicable=1 acted=0 seconds=1",
                     "[feature] name=gate applicable=1 acted=0 seconds=1 producer_units=100"):
            with self.subTest(line=line):
                self.assertEqual(parse_features(line + "\n"), {})

    def test_finite_image_solver_markers_and_separate_diagnostics(self):
        # Captured from the SCIP and Discopt native solve hooks. Extra counters
        # on the marker line silently suppress activity in the benchmark.
        markers = {
            "scip": "[feature] name=finite-log-images applicable=1 acted=1 seconds=0.023411\n",
            "discopt": "[feature] name=finite-log-images applicable=1 acted=1 seconds=0.085322\n",
        }
        for solver, line in markers.items():
            with self.subTest(solver=solver):
                fields = parse_features(line)["finite-log-images"]
                self.assertEqual((fields["applicable"], fields["acted"]), (1, 1))
                self.assertGreaterEqual(fields["seconds"], 0)
                self.assertEqual(parse_features(line.rstrip("\n") + " blocks=4\n"), {})
                self.assertEqual(parse_features(line + "blocks=4 rows=89\n"),
                                 {"finite-log-images": fields})

    def test_a_line_cut_off_by_a_kill_is_skipped(self):
        text = "[feature] name=gate applicable=1 acted=1 seconds=1.5\n[feature] name=gate applicable=1 acted=1 seconds=2"
        self.assertEqual(parse_features(text)["gate"]["seconds"], 1.5)


if __name__ == "__main__":
    unittest.main()


class RefusalLineTest(unittest.TestCase):
    # Captured from a local chordalshor run on powerflow0057p.
    LINE = "[chordalshor] refused: no positive accepted-point infeasibility margin"

    def test_the_last_reason_per_name_is_kept(self):
        text = f"[chordalshor] refused: budget\n{self.LINE}\n[other] refused: no model\r\n"
        self.assertEqual(parse_refusals(text), {
            "chordalshor": "no positive accepted-point infeasibility margin", "other": "no model"})

    def test_a_cut_final_line_is_ignored(self):
        self.assertEqual(parse_refusals("output\n" + self.LINE), {})

    def test_a_long_reason_is_cut(self):
        reason = parse_refusals(f"[gate] refused: {'x' * 500}\n")["gate"]
        self.assertEqual(reason, "x" * REFUSAL_CHARS)
