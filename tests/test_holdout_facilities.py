import math
import random
import re
import unittest

from bench import DATA
from holdout.facilities import generate


def pair(name):
    for suffix in ("", "persp"):
        source = (DATA / "nl" / f"{name}{suffix}.nl").read_bytes()
        yield generate(name + suffix, source, random.Random(123))


def prices(data):
    return [float(row.split()[1]) for row in data.split(b"\nG0 ")[1].splitlines()[1:]]


@unittest.skipUnless((DATA / "nl/sssd08-04.nl").exists(), "requires the pinned MINLPLib inputs")
class FacilityTest(unittest.TestCase):
    def test_squfl_shipping_costs_match_the_price_of_each_cone(self):
        for path in (DATA / "nl").glob("squfl*[0-9].nl"):
            with self.subTest(name=path.stem):
                plain, perspective = pair(path.stem)
                m, n = map(int, path.stem[5:].split("-"))
                shipping = [float(q) for q in re.findall(rb"\nn(.+)\nv\d+\nv\d+", plain)]
                gradient = prices(plain)
                self.assertEqual(len(shipping), m * n)
                self.assertTrue(all(0 < q <= 50 * math.sqrt(2) for q in shipping))
                self.assertTrue(all(1 <= fee <= 100 and fee.is_integer() for fee in gradient[-m:]))
                self.assertEqual(gradient[:-m], [0] * (m * n))
                self.assertEqual(prices(perspective), shipping + gradient[-m:])
                self.assertNotEqual(gradient, prices(path.read_bytes()))

    def test_sssd_prices_match_after_reordering_assignments_and_modes(self):
        for path in (DATA / "nl").glob("sssd*[0-9].nl"):
            with self.subTest(name=path.stem):
                plain, perspective = pair(path.stem)
                customers, stations = map(int, path.stem[4:].split("-"))
                original = path.read_bytes()
                self.assertEqual(plain.split(b"\nG0 ")[0], original.split(b"\nG0 ")[0])
                values = prices(plain)
                service = values[:stations]
                assignments = values[stations:-3 * stations]
                modes = values[-3 * stations:]
                self.assertEqual(modes, prices(original)[-3 * stations:])
                self.assertEqual(len(assignments), customers * stations)
                self.assertNotEqual(assignments, prices(original)[stations:-3 * stations])
                self.assertTrue(all(c > 0 for c in assignments))
                self.assertTrue(all(math.isclose(c, 100 * max(assignments)) for c in service))
                self.assertEqual(prices(perspective), service + modes + assignments)
