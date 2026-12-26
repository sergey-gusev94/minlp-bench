import unittest
from random import Random

from bench import DATA
from holdout.single import generate


def variant(name):
    source = (DATA / "nl" / f"{name}.nl").read_bytes()
    data, _ = generate(name, source, Random(123))
    return data.decode().splitlines()


def row(lines, j):
    header = next(i for i, s in enumerate(lines) if s.startswith(f"J{j} "))
    count = int(lines[header].split()[1])
    return {int(c): float(v) for c, v in (s.split() for s in lines[header + 1:header + 1 + count])}


@unittest.skipUnless((DATA / "nl/st_robot.nl").exists(), "requires pinned MINLPLib inputs")
class SingleTest(unittest.TestCase):
    def test_residual_targets_keep_opposite_signs(self):
        for name, j, k, original in (("ex14_1_4", 1, 3, 2.5019678106022),
                                      ("ex14_2_1", 0, 3, 10.7545020354713)):
            lines = variant(name)
            r = lines.index("r") + 1
            target = float(lines[r + j].split()[1])
            self.assertEqual(target, -float(lines[r + k].split()[1]))
            self.assertLess(target, original)

    def test_feed_fractions_match_across_all_inlets(self):
        lines = variant("ex8_3_9")
        first = row(lines, 0)[73]
        self.assertNotEqual(first, -.45)
        for j in range(5):
            self.assertEqual(row(lines, 2*j)[73 + j], first)
            self.assertAlmostEqual(row(lines, 2*j + 1)[73 + j] + first, -1)

    def test_discounted_revenues_and_costs_share_a_rate(self):
        charges = row(variant("arki0003"), 1830)
        annual = charges[2101]
        self.assertTrue(1 / 1.08 < annual < 1)
        for t in range(30):
            self.assertAlmostEqual(charges[2100 + t], annual**t)
            self.assertEqual(charges[2100 + t], -charges[2131 + t])

    def test_network_bounds_cover_each_possible_readout(self):
        lines = variant("kan_peaks_h1_n2_g3")
        b = lines.index("b") + 1
        bias = float(lines[lines.index("r") + 235].split()[1])
        weights = row(lines, 234)
        self.assertEqual(weights.pop(202), 1)
        self.assertEqual(len(set(weights.values())), 2)
        lo, hi = map(float, lines[b + 202].split()[1:])
        for x in map(float, lines[b + 203].split()[1:]):
            for y in map(float, lines[b + 204].split()[1:]):
                output = bias - x * weights[203] - y * weights[204]
                self.assertTrue(lo - 1e-12 <= output <= hi + 1e-12)
