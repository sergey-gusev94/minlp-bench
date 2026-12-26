import random
import re
import unittest
from collections import Counter, defaultdict

from bench import DATA
from holdout.special import generate


def variants(pattern):
    for path in (DATA / "nl").glob(pattern + ".nl"):
        source = path.read_bytes()
        yield path.stem, source, generate(path.stem, source, random.Random(123))[0]


def split_rows(data):
    rhs, body = data.split(b"\nr\n")[1].split(b"\nC0\n")
    return rhs.splitlines(), body


@unittest.skipUnless((DATA / "nl/gastrans.nl").exists(), "requires the pinned MINLPLib inputs")
class SpecialTest(unittest.TestCase):
    def test_crossing_cost_is_a_weighted_sum_of_disagreements_and_agreements(self):
        for name, source, variant in variants("edgecross*"):
            with self.subTest(name=name):
                before, _ = split_rows(source)
                after, body = split_rows(variant)
                objective = body.split(b"\nC1\n")[0]
                terms = re.findall(rb"(?m)^(o16\n)?(?:o2\no2\nn(\d+)\nv(\d+)\nv(\d+)"
                                   rb"|(?:o2\nn(-?\d+)\n)?v(\d+))$", objective)
                self.assertEqual(len(terms), int(objective.splitlines()[1]))
                balance = Counter()
                extra_constant = 0
                for negative, scalar, x, y, coefficient, v in terms:
                    sign = -1 if negative else 1
                    if v:
                        balance[v] += sign * int(coefficient or 1)
                    else:
                        self.assertIn(scalar, (b"2", b"4"))
                        weight = int(scalar) // 2
                        balance[x] += sign * weight
                        balance[y] += sign * weight
                        if negative:
                            extra_constant += weight - 1
                self.assertIn(b"\nn4\n", objective)
                self.assertFalse(any(balance.values()))
                self.assertEqual(int(after[0][2:]), float(before[0][2:]) + extra_constant)
                self.assertEqual(before[1:], after[1:])

    def test_portfolio_adds_only_positive_diagonal_risk(self):
        for name, source, variant in variants("smallinvDAXr*"):
            with self.subTest(name=name):
                old = source.splitlines()
                new = variant.splitlines()
                changed = [i for i, (a, b) in enumerate(zip(old, new, strict=True)) if a != b]
                self.assertEqual(len(changed), 30)
                for asset, i in enumerate(changed):
                    self.assertEqual(new[i+1:i+4], [b"o5", f"v{asset}".encode(), b"n2"])
                    self.assertGreater(float(new[i][1:]), float(old[i][1:]))

    def test_supply_prices_stay_tied_and_their_ratio_changes(self):
        _, source, variant = next(variants("gastrans"))
        before, _ = source.split(b"\nG0 ")
        after, prices = variant.split(b"\nG0 ")
        self.assertEqual(before, after)
        a, b, c, d, e = [float(line.split()[1]) for line in prices.splitlines()[1:]]
        self.assertEqual((a, c, a), (b, d, e))
        self.assertGreater(a, c)
        self.assertNotAlmostEqual(a / c, 2.28 / 1.68)

    def test_velocity_limits_change_at_both_ends_of_every_pipe(self):
        for name, source, variant in variants("gastrans[0-9]*"):
            with self.subTest(name=name):
                old, original = split_rows(source)
                new, body = split_rows(variant)
                self.assertEqual(body, original)
                pipes = defaultdict(list)
                for i, expr in enumerate(re.split(rb"\nC\d+\n", body)):
                    flow = re.search(rb"o15\nv(\d+)\n", expr)
                    if old[i] == b"1 50" and flow:
                        self.assertGreater(float(new[i][2:]), 50)
                        pipes[flow[1]].append(new[i])
                    else:
                        self.assertEqual(old[i], new[i])
                self.assertTrue(pipes)
                for ends in pipes.values():
                    self.assertEqual(ends, [ends[0], ends[0]])

    def test_nuclear_changes_only_the_common_peaking_limit(self):
        for name, source, variant in variants("nuclear*"):
            with self.subTest(name=name):
                old, original = split_rows(source)
                new, body = split_rows(variant)
                self.assertEqual(body, original)
                caps = set()
                for i, expr in enumerate(re.split(rb"\nC\d+\n", body)):
                    if re.fullmatch(rb"o2\nv\d+\nv\d+", expr) and old[i].startswith(b"1 "):
                        self.assertGreater(float(new[i][2:]), float(old[i][2:]))
                        caps.add(new[i])
                    else:
                        self.assertEqual(old[i], new[i])
                self.assertEqual(len(caps), 1)
