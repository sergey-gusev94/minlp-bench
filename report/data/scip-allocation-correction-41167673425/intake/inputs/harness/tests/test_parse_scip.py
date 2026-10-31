import unittest
from pathlib import Path

from bench import classify, parse_scip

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


if __name__ == "__main__":
    unittest.main()
