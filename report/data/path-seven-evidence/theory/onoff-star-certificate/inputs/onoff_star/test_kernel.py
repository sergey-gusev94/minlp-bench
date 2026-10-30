"""Focused tests, intentionally UNRUN in the source-only implementation task."""

from fractions import Fraction as F
from itertools import product
import unittest
from unittest.mock import patch

from features.onoff_star import Refused, certify, lower_bound, propose, verify
from features.onoff_star import kernel


def problem(feeds=((1, 0, 0, 1, 1),), sink=(1, -6, 0, 3),
            d=0, offset=0, rows=()):
    return feeds, sink, d, offset, rows


def tiny_reference(p):
    """Independent exact active-face enumeration; at most three total blocks.

    For each selector mask, enumerate each coordinate's lower/upper/free face
    and the coupling's inactive/active face. Solve the diagonal KKT equations
    for the free coordinates. Every strictly convex face minimizer is listed.
    Extra feasible candidates do not lower the true minimum. No kernel helpers,
    block-minimum formulas, saturation proposal, or numerical solvers are used.
    """
    feeds, sink, d, offset, rows = p
    blocks = feeds + (sink,)
    if len(blocks) > 3 or rows:
        raise ValueError("tiny reference supports <=3 blocks and no extra rows")
    r = tuple(-F(b[4]) for b in feeds) + (F(1),)
    best = None
    for selectors in product((0, 1), repeat=len(blocks)):
        states = tuple(("lo", "hi", "free") if y else ("lo",)
                       for y in selectors)
        for face in product(*states):
            fixed = {i: F(0) if s == "lo" else F(blocks[i][3])
                     for i, s in enumerate(face) if s != "free"}
            free = tuple(i for i, s in enumerate(face) if s == "free")
            for active in (False, True):
                x = dict(fixed)
                if active:
                    numerator = sum((r[i]*v for i, v in fixed.items()), F(0)) - F(d)
                    numerator += sum((-r[i]*F(blocks[i][1])/(2*F(blocks[i][0]))
                                      for i in free), F(0))
                    denominator = sum((r[i]*r[i]/(2*F(blocks[i][0]))
                                       for i in free), F(0))
                    if not denominator:
                        if numerator:
                            continue
                        lam = F(0)
                    else:
                        lam = numerator / denominator
                        if lam < 0:
                            continue
                else:
                    lam = F(0)
                for i in free:
                    x[i] = -(F(blocks[i][1]) + lam*r[i])/(2*F(blocks[i][0]))
                if any(not 0 <= x[i] <= F(b[3])*selectors[i]
                       for i, b in enumerate(blocks)):
                    continue
                residual = sum((r[i]*x[i] for i in x), F(0)) - F(d)
                if residual > 0 or (active and residual != 0):
                    continue
                objective = F(offset) + sum((F(b[0])*x[i]*x[i] +
                                            F(b[1])*x[i] + F(b[2])*selectors[i]
                                            for i, b in enumerate(blocks)), F(0))
                best = objective if best is None else min(best, objective)
    if best is None:
        raise ValueError("reference found no feasible point")
    return best


class ExactStarTests(unittest.TestCase):
    def test_saturated_interior_capacity_nonunit_and_three_blocks(self):
        cases = (
            (problem(), F(-4)),
            (problem(sink=(1, -6, 0, 1)), F(-4)),
            (problem(feeds=((1, 0, 0, 1, F(3, 2)),),
                     sink=(1, -8, 0, 2), d=F(-1, 2)), F(-6)),
            (problem(feeds=((1, 0, 0, 1, 1), (2, -1, -1, 1, 2)),
                     sink=(1, -12, -1, 4)), F(-27)),
        )
        for p, expected in cases:
            with self.subTest(p=p):
                certificate = propose(p)
                self.assertIsNotNone(certificate)
                self.assertTrue(verify(p, certificate))
                self.assertEqual(F(*certificate[3]), expected)
                self.assertEqual(tiny_reference(p), expected)

    def test_arbitrary_floors_against_independent_active_faces(self):
        cases = (
            problem(),
            problem(feeds=((2, -3, -2, 2, F(1, 2)),), sink=(3, 1, -1, 2), d=0),
            problem(feeds=((1, 2, 1, 2, 1),), sink=(1, 0, 0, 1)),
            problem(feeds=((1, -1, 2, 1, 2), (2, 3, -1, 2, 1)),
                    sink=(2, -4, 1, 3), d=-1, offset=F(2, 3)),
        )
        for p in cases:
            optimum = tiny_reference(p)
            for lam in (F(0), F(1, 2), F(2), F(7)):
                with self.subTest(p=p, lam=lam):
                    self.assertLessEqual(lower_bound(p, lam), optimum)

    def test_capacity_interval_compares_active_cost_with_off(self):
        # Positive feed fixed cost makes the active/off inequality, rather
        # than its derivative, determine the lower multiplier endpoint 4.
        p = problem(feeds=((1, 0, 3, 1, 1),), sink=(1, -6, 0, 1))
        certificate = propose(p)
        self.assertTrue(verify(p, certificate))
        self.assertEqual(certificate[1], (4, 1))
        self.assertEqual(F(*certificate[3]), -1)
        self.assertEqual(tiny_reference(p), -1)
        # The sink's capacity derivative alone permits lambda<=4, but its
        # fixed charge makes active capacity worse than off at every lambda>=0.
        p = problem(sink=(1, -6, 10, 1))
        self.assertIsNone(propose(p))
        self.assertEqual(tiny_reference(p), 0)
        self.assertTrue(verify(p, certify(p, 0, ((0, 0), (0, 0)))))
        # An interior stationary sink does not by itself validate active feeds.
        self.assertIsNone(propose(problem(feeds=((1, 0, 10, 1, 1),))))

    def test_independently_completed_squares_stationary_and_boundaries(self):
        # Feed x²-2x=(x-1)²-1 and sink 2x²-4x=2(x-1)²-2.
        p = problem(feeds=((1, -2, 0, 3, 1),), sink=(2, -4, 0, 3))
        certificate = certify(p, 0, ((1, 1), (1, 1)))
        self.assertEqual(F(*certificate[3]), -3)
        self.assertEqual(tiny_reference(p), -3)
        self.assertTrue(verify(p, certificate))
        # Feed x²-4x is decreasing on [0,1], with minimum -3 at capacity.
        # Sink x²+2x has minimum zero at its lower boundary.
        p = problem(feeds=((1, -4, 0, 1, 1),), sink=(1, 2, 0, 2), d=0)
        self.assertEqual(lower_bound(p, 0), -3)
        self.assertTrue(verify(p, certify(p, 0, ((1, 1), (0, 0)))))

    def test_off_on_zero_negative_fixed_cost_and_ties(self):
        p = problem(feeds=((1, 0, -2, 1, 1),), sink=(1, 0, -2, 1))
        # q=x²-2y >= -2 independently, attained only by active zero flow.
        certificate = certify(p, 0, ((0, 1), (0, 1)))
        self.assertEqual(F(*certificate[3]), -4)
        self.assertEqual(tiny_reference(p), -4)
        self.assertTrue(verify(p, certificate))
        with self.assertRaises(Refused):
            certify(p, 0, ((0, 0), (0, 0)))
        ties = problem(feeds=((1, 0, 0, 2, 1),), sink=(1, 0, 0, 1))
        for point in (((0, 0), (0, 0)), ((0, 1), (0, 1))):
            self.assertTrue(verify(ties, certify(ties, 0, point)))

    def test_all_on_miss_does_not_rule_out_zero_optimum(self):
        p = problem(feeds=((1, 0, 0, 2, 1),), sink=(1, 0, 0, 1))
        self.assertIsNone(propose(p))
        self.assertEqual(tiny_reference(p), 0)
        self.assertTrue(verify(p, certify(p, 0, ((0, 0), (0, 0)))))

    def test_zero_sink_stationarity_and_safe_proposal_limit(self):
        p = problem(sink=(1, -4, 0, 2), d=-1)
        certificate = propose(p)
        self.assertTrue(verify(p, certificate))
        self.assertEqual(certificate[2][-1], ((0, 1), 1))
        self.assertEqual(F(*certificate[3]), tiny_reference(p))
        # At t=0 the historical derivative proposal can be negative, although
        # a different nonnegative multiplier certifies the same saturated point.
        p = problem(sink=(1, 2, 0, 2), d=-1)
        self.assertIsNone(propose(p))
        self.assertTrue(verify(p, certify(p, 2, ((1, 1), (0, 1)))))
        self.assertEqual(tiny_reference(p), 1)

    def test_extra_rows_preserve_floor_but_can_destroy_attainment(self):
        p = problem()
        certificate = propose(p)
        restricted = problem(rows=(("<=", (1, 0, 0, 0), 0),))
        self.assertEqual(lower_bound(p, 4), lower_bound(restricted, 4))
        self.assertIsNone(propose(restricted))
        self.assertFalse(verify(restricted, certificate))
        with self.assertRaises(Refused):
            certify(restricted, 4, ((1, 1), (1, 1)))
        # With feed fixed to zero, coupling forces sink zero; square costs
        # make the restricted optimum 0, strictly above the relaxed floor -4.
        self.assertEqual(lower_bound(restricted, 4), -4)
        for sense, coefficients, rhs in ((">=", (1, 0, 0, 0), 1),
                                         ("==", (0, 1, 0, 1), 2),
                                         ("<=", (0, 0, 1, 0), 1)):
            q = problem(rows=((sense, coefficients, rhs),))
            self.assertTrue(verify(q, propose(q)))

    def test_exact_offsets_signs_binding_and_tampering(self):
        p = problem(offset=F(7, 3))
        certificate = propose(p)
        self.assertTrue(verify(p, certificate))
        self.assertEqual(F(*certificate[3]), F(-5, 3))
        for changed in (problem(offset=F(7, 3) + F(1, 2**60)),
                        problem(d=1, offset=F(7, 3)),
                        problem(feeds=((1, 0, 0, 1, 2),), offset=F(7, 3)),
                        problem(sink=(1, -6, 0, 4), offset=F(7, 3)),
                        problem(rows=(("<=", (0, 0, 0, 0), 0),), offset=F(7, 3))):
            self.assertFalse(verify(changed, certificate))
        binding, lam, point, floor = certificate
        for bad in ((binding, (-4, 1), point, floor),
                    (binding, lam, point, (0, 1)),
                    (binding, lam, (((0, 1), 0), point[1]), floor),
                    (binding + b"x", lam, point, floor),
                    (binding, (8, 2), point, floor),
                    (binding, lam, point, floor, "extra")):
            self.assertFalse(verify(p, bad))
        with self.assertRaises(Refused):
            lower_bound(p, -1)

    def test_original_coupling_and_domain_replay_not_just_objective(self):
        # At lambda=0 both square minima attain -4, but x_s=2 > x_f=0.
        p = problem(sink=(1, -4, 0, 3))
        self.assertEqual(lower_bound(p, 0), -4)
        with self.assertRaises(Refused):
            certify(p, 0, ((0, 0), (2, 1)))
        # An off selector cannot carry flow even at the quadratic minimum.
        p = problem(feeds=((1, -2, 0, 2, 1),), sink=(1, -2, 0, 2))
        with self.assertRaises(Refused):
            certify(p, 0, ((1, 0), (1, 1)))


class BoundaryTests(unittest.TestCase):
    def test_strict_domains_and_payload_shapes(self):
        for p in (problem(feeds=()),
                  problem(feeds=((0, 0, 0, 1, 1),)),
                  problem(feeds=((1, 0, 0, 0, 1),)),
                  problem(feeds=((1, 0, 0, 1, -1),)),
                  problem(sink=(-1, 0, 0, 1)),
                  problem(rows=(("<", (0, 0, 0, 0), 0),)),
                  problem(rows=(("<=", (0, 0), 0),)),
                  problem(d=0.0), problem(d=True),
                  list(problem())):
            with self.subTest(p=p), self.assertRaises(Refused):
                propose(p)
        with self.assertRaises(Refused):
            certify(problem(), 4, ((1, True), (1, 1)))

    def test_custom_payloads_are_not_compared_copied_or_coerced(self):
        class Trap:
            def __eq__(self, other):
                raise AssertionError("custom equality executed")
            def __float__(self):
                raise AssertionError("custom coercion executed")
            def __int__(self):
                raise AssertionError("custom coercion executed")
            def __iter__(self):
                raise AssertionError("custom iteration executed")
        class TupleSubclass(tuple):
            def __iter__(self):
                raise AssertionError("subclass iteration executed")
        bad_fraction = F(1)
        bad_fraction._numerator = Trap()
        missing_fraction = F(1)
        del missing_fraction._denominator
        for value in (Trap(), bad_fraction, missing_fraction):
            with self.assertRaises(Refused):
                propose(problem(d=value))
        with self.assertRaises(Refused):
            propose(TupleSubclass(problem()))
        p = problem()
        certificate = propose(p)
        for bad in (Trap(), (Trap(), certificate[1], certificate[2], certificate[3]),
                    (certificate[0], (Trap(), 1), certificate[2], certificate[3])):
            self.assertFalse(verify(p, bad))
        for n, d in ((2, 2), (0, 2), (1, -1), (True, 1)):
            corrupt = F(1)
            corrupt._numerator, corrupt._denominator = n, d
            with self.assertRaises(Refused):
                lower_bound(problem(d=corrupt), 0)

    def test_full_binding_is_immutable_and_semantically_canonical(self):
        curvature = F(1)
        p = problem(feeds=((curvature, 0, 0, 1, 1),))
        certificate = propose(p)
        self.assertTrue(verify(problem(), certificate))
        curvature._numerator = 2
        self.assertFalse(verify(p, certificate))
        self.assertTrue(verify(problem(), certificate))
        def immutable(value):
            if type(value) is tuple:
                return all(immutable(v) for v in value)
            return type(value) in (int, bytes)
        self.assertTrue(immutable(certificate))

    def test_scale_size_arithmetic_and_work_caps(self):
        p = problem(feeds=((1, 0, 0, 1, 1),)*127, sink=(1, -256, 0, 128))
        certificate = propose(p)
        self.assertTrue(verify(p, certificate))
        with self.assertRaises(Refused):
            propose(problem(feeds=((1, 0, 0, 1, 1),)*128))
        with self.assertRaises(Refused):
            propose(problem(rows=(("<=", (0, 0, 0, 0), 0),)*33))
        with self.assertRaises(Refused):
            propose(problem(d=1 << 256))
        with self.assertRaises(Refused):
            lower_bound(problem(d=1 << 255), F(1 << 4095))
        for budget in (0, True, 200_001, 1):
            with self.assertRaises(Refused):
                propose(problem(), max_work=budget)
            self.assertFalse(verify(problem(), certificate, max_work=budget))
        # This bounded allowance admits validation plus the floor, but cannot
        # also fund point replay. A fresh allowance per phase would hide that.
        self.assertEqual(lower_bound(problem(), 4, max_work=110), -4)
        with self.assertRaises(Refused):
            certify(problem(), 4, ((1, 1), (1, 1)), max_work=110)
        huge = (b"x"*(kernel.MAX_BINDING_BYTES + 1), (0, 1), (), (0, 1))
        self.assertFalse(verify(problem(), huge))
        bad = (certificate[0], certificate[1], certificate[2], (1 << 4096, 1))
        self.assertFalse(verify(p, bad))

    def test_deadline_at_entry_and_during_replay(self):
        p = problem()
        certificate = propose(p)
        for value in (0.0, float("inf"), float("nan"), True, 1):
            with self.assertRaises(Refused):
                propose(p, deadline=value)
            self.assertFalse(verify(p, certificate, deadline=value))
        # Flip a fake monotonic clock when block replay starts. Validation ran
        # before expiration; no stage may replace or drop the inherited deadline.
        original = kernel._block_minimum
        for operation in (lambda: propose(p, deadline=1.0),
                          lambda: certify(p, 4, ((1, 1), (1, 1)), deadline=1.0),
                          lambda: lower_bound(p, 4, deadline=1.0)):
            clock = [0.0]
            def expired(*args):
                clock[0] = 2.0
                return original(*args)
            with patch.object(kernel, "monotonic", side_effect=lambda: clock[0]), \
                 patch.object(kernel, "_block_minimum", side_effect=expired):
                with self.assertRaises(Refused):
                    operation()
        clock = [0.0]
        def expired(*args):
            clock[0] = 2.0
            return original(*args)
        with patch.object(kernel, "monotonic", side_effect=lambda: clock[0]), \
             patch.object(kernel, "_block_minimum", side_effect=expired):
            self.assertFalse(verify(p, certificate, deadline=1.0))


if __name__ == "__main__":
    unittest.main()
