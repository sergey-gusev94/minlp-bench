import tempfile
import unittest
from pathlib import Path

from tools import plots


def row(name, base, cand, base_time, cand_time, ref="100", base_bound="", cand_bound=""):
    return {"instance": name, "ref_primal": ref, "base_class": base, "cand_class": cand, "base_time": base_time,
            "cand_time": cand_time, "base_bound": base_bound, "cand_bound": cand_bound}


# a: both finish, main exactly twice as fast, which is within a factor 2 and not more than twice as fast; b: only main finishes, below the 1 s floor; c: both stop at the limit, with
# dual gaps 0.5 and 0.2 to the reference; n: the same without a reference; d: the baseline finishes below the floor
# and main takes 3 s; e: unverified in the baseline, both 50 s.
ROWS = [row("a", "solved", "solved", 10, 5), row("b", "limit", "solved", 600, 0.5),
        row("c", "limit", "limit", 600, 600, base_bound="50", cand_bound="80"),
        row("n", "limit", "limit", 600, 600, ref="", base_bound="50", cand_bound="80"),
        row("d", "solved", "solved", 0.2, 3), row("e", "unverified", "solved", 50, 50)]


class FinalFiguresTest(unittest.TestCase):
    def test_the_curves_and_counts_follow_the_finished_and_time_conventions(self):
        times = [0.1, 0.2, 10, 50, 600]
        self.assertEqual(plots.finished_by(ROWS, "base", times), [0, 1, 2, 3, 3])
        self.assertEqual(plots.finished_by(ROWS, "cand", times), [0, 0, 3, 4, 4])
        inf = float("inf")
        self.assertEqual(plots.profile_ratios(ROWS), {"base": [1, 1, 2, inf], "cand": [1, 1, 1, 3]})
        self.assertEqual(plots.dual_gaps(ROWS), {"base": [0.5], "cand": [0.2]})
        self.assertEqual(plots.figure_counts(ROWS), {
            "instances": 6, "finished-any": 4, "finished-more": 1, "faster:main": 0, "faster:base": 1, "within:base": 3,
            "within:main": 3, "dual-gap-median:base": "0.50", "dual-gap-median:main": "0.20"})

    def test_the_group_counts_split_the_instances_by_the_affected_set(self):
        # Affected: a, b and an instance outside the run; the others are c, n, d and e.
        self.assertEqual(plots.group_counts(ROWS, {"a", "b", "z"}), {
            "affected:instances": 2, "affected:finished:base": 1, "affected:finished:main": 2, "affected:finished-more": 1,
            "affected:faster:main": 0, "affected:faster:base": 0,
            "other:instances": 4, "other:finished:base": 2, "other:finished:main": 2, "other:finished-more": 0,
            "other:faster:main": 0, "other:faster:base": 1})

    def test_the_figures_are_written_and_the_same_data_give_the_same_files(self):
        names = ["final-solved-over-time.pdf", "final-solved-split.pdf", "final-profile.pdf", "final-scatter.pdf",
                 "final-dual-gap.pdf"]
        with tempfile.TemporaryDirectory() as d:
            files = []
            for sub in ("one", "two"):
                out = Path(d, sub)
                out.mkdir()
                plots.final_figures(out, [("SCIP", 600.0, ROWS, {"a", "b"}), ("Discopt", 600.0, ROWS, set())])
                files.append([(out / name).read_bytes() for name in names])
        self.assertTrue(all(f.startswith(b"%PDF") for f in files[0]))
        self.assertEqual(files[0], files[1])


if __name__ == "__main__":
    unittest.main()
