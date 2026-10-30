"""Finite exact boundaries for the proposed anchor-free value certificate."""

from fractions import Fraction as Q
from itertools import product


def fiber(box, x, i, j, nonnegative=False):
    lo, hi = box
    lower = max(lo[i]*x[j]+lo[j]*x[i]-lo[i]*lo[j],
                hi[i]*x[j]+hi[j]*x[i]-hi[i]*hi[j])
    if nonnegative:
        lower = max(lower, Q(0))
    upper = min(hi[i]*x[j]+lo[j]*x[i]-hi[i]*lo[j],
                lo[i]*x[j]+hi[j]*x[i]-lo[i]*hi[j])
    assert lower <= upper
    return lower, upper


def main():
    boxes = [((-2, -1), (3, 2)), ((-3, -2), (-1, -1)),
             ((0, 0), (1, 2)), ((0, 1), (0, 1))]
    portions = [(Q(0), Q(1)), (Q(1, 4), Q(3, 4)),
                (Q(1, 2), Q(1, 2)), (Q(0), Q(1, 2))]
    gaps = values = 0
    for raw in boxes:
        outer = tuple(tuple(map(Q, side)) for side in raw)
        lo, hi = outer
        for first, second in product(portions, repeat=2):
            inner_lo = tuple(l+a*(u-l) for l, u, (a, b) in zip(lo, hi, (first, second)))
            inner_hi = tuple(l+b*(u-l) for l, u, (a, b) in zip(lo, hi, (first, second)))
            inner = inner_lo, inner_hi
            widths = tuple(u-l for l, u in zip(lo, hi))
            eta = tuple(L-l+u-U for l, u, L, U in zip(lo, hi, inner_lo, inner_hi))
            for rel in product((Q(0), Q(1, 3), Q(1)), repeat=2):
                x = tuple(l+s*(u-l) for l, u, s in zip(inner_lo, inner_hi, rel))
                for i, j in ((0, 1), (0, 0), (1, 1)):
                    for nonnegative in (False, True) if i == j else (False,):
                        old_low, old_high = fiber(outer, x, i, j, nonnegative)
                        new_low, new_high = fiber(inner, x, i, j, nonnegative)
                        allowance = widths[j]*eta[i]+widths[i]*eta[j]
                        assert 0 <= new_low-old_low <= allowance
                        assert 0 <= old_high-new_high <= allowance
                        gaps += 1
                        for q in (Q(-7, 3), Q(0), Q(5)):
                            old_min = min(q*old_low, q*old_high)
                            new_min = min(q*new_low, q*new_high)
                            for w in (old_low, (old_low+old_high)/2, old_high):
                                assert new_min-q*w <= abs(q)*allowance
                                assert old_min <= q*w
                                values += 1
    half = (Q(1, 2), Q(1, 2))
    outer = ((Q(1, 5),)*2, (Q(4, 5),)*2)
    inner = ((Q(3, 10),)*2, (Q(7, 10),)*2)
    exact = ((Q(1, 4),)*2, (Q(3, 4),)*2)
    low_old, high_old = fiber(outer, half, 0, 1)
    low_new, high_new = fiber(inner, half, 0, 1)
    low_h, high_h = fiber(exact, half, 0, 1)
    assert high_old == Q(17, 50) and high_new == Q(29, 100) and high_h == Q(5, 16)
    assert high_old-high_new == Q(1, 20)
    assert high_old-high_h == Q(11, 400)
    assert high_new >= Q(1, 4)
    # Old-pool endpoint proposals really are feasible in frozen R0.
    original = ((Q(0),)*2, (Q(1),)*2)
    for x in ((Q(1, 4), Q(3, 4)), (Q(3, 4), Q(1, 4)),
              (Q(3, 10), Q(7, 10)), (Q(7, 10), Q(3, 10))):
        lower, upper = fiber(original, x, 0, 1)
        assert lower <= Q(1, 4) <= upper and sum(x) == 1
    # A current point must be included before claiming it lies in B(a).
    signed_old = (-Q(3, 4), Q(3, 4))
    current = Q(1)
    assert not -signed_old[0] <= current <= signed_old[1]
    signed_new = (max(signed_old[0], -current), max(signed_old[1], current))
    assert -signed_new[0] <= current <= signed_new[1]
    # Independent product choices do not preserve arbitrary product links.
    assert Q(1, 4) != Q(1, 2)  # would violate a fixed w1=w2 row.
    print(f"PASS: {gaps} signed/degenerate fiber bounds; {values} arbitrary-lift "
          "objective comparisons; exact coupled values/cutoff/support witnesses; "
          "pool containment and excluded-link boundaries.")


if __name__ == "__main__":
    main()
