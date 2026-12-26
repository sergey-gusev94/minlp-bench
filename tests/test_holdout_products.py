import random
import unittest

from bench import DATA
from holdout.products import generate


def changes(name):
    source = (DATA / "nl" / f"{name}.nl").read_bytes()
    result, _ = generate(name, source, random.Random(123))
    return [(a, b) for a, b in zip(source.splitlines(), result.splitlines(), strict=True) if a != b]


@unittest.skipUnless((DATA / "nl/hhfair.nl").exists(), "requires the pinned MINLPLib inputs")
class ProductsTest(unittest.TestCase):
    def test_fermentation_twins_share_readout_weights(self):
        weights = changes("ann_fermentation_exp")
        self.assertEqual(weights, changes("ann_fermentation_tanh"))
        self.assertEqual([after.split()[0] for _, after in weights], [b"9", b"10"])

    def test_component_failure_probabilities_increase_but_stay_below_one(self):
        for name in ("ex1224", "st_e29"):
            with self.subTest(name=name):
                logs = changes(name)
                self.assertEqual([int(b.split()[0]) for _, b in logs], list(range(3, 11)))
                for old, new in logs:
                    self.assertTrue(float(old.split()[1]) < float(new.split()[1]) < 0)

    def test_feed_concentration_matches_across_reactors(self):
        feeds = changes("ex8_3_7")
        self.assertEqual([a for a, _ in feeds], [f"{i} -6".encode() for i in range(121, 126)])
        values = {float(b.split()[1]) for _, b in feeds}
        self.assertEqual(len(values), 1)
        self.assertTrue(-6 < values.pop() < 0)

    def test_discount_compounds(self):
        beta, squared = [float(b[1:]) for _, b in changes("hhfair")]
        self.assertTrue(0 < beta < 1)
        self.assertAlmostEqual(squared, beta**2)

    def test_common_pressure_limit_increases(self):
        for name in ("primary", "st_e32"):
            with self.subTest(name=name):
                limits = changes(name)
                self.assertEqual([a for a, _ in limits], [b"0 1.4 14"] * 2)
                self.assertEqual(limits[0], limits[1])
                self.assertGreater(float(limits[0][1].split()[-1]), 14)

    def test_resource_relaxations_preserve_sign_and_direction(self):
        for name in ("st_e09", "nvs21", "st_glmp_fp1", "st_glmp_fp2", "st_glmp_fp3", "st_glmp_kk92"):
            with self.subTest(name=name):
                limits = changes(name)
                self.assertTrue(limits)
                for old, new in limits:
                    kind, before = old.split()
                    self.assertIn(kind, (b"1", b"2"))
                    self.assertEqual(kind, new.split()[0])
                    after = float(new.split()[1])
                    self.assertGreater(after * float(before), 0)
                    self.assertEqual(after > float(before), kind == b"1")
