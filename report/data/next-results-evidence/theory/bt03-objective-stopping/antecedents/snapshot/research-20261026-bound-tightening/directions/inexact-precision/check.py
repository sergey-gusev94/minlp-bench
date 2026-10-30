"""Small exact diagnostics for main.md; no numerical LP solver or dependencies."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, floor
from random import Random


def vertices(rows):
    """Vertices of a bounded two-variable rational polyhedron, by row pairs."""
    answer = set()
    for (a, b, r), (c, d, s) in combinations(rows, 2):
        det = a * d - b * c
        if not det:
            continue
        point = (Q(r * d - b * s, det), Q(a * s - r * c, det))
        if all(u * point[0] + v * point[1] <= w for u, v, w in rows):
            answer.add(point)
    return answer


def square_rows(q):
    return [
        (Q(-1), Q(0), Q(0)),
        (Q(1), Q(0), q),
        (Q(0), Q(-1), Q(0)),
        (2 * q, Q(-1), q * q),
        (-q, Q(1), Q(0)),
        (Q(0), Q(1), Q(1)),
    ]


def objective(point, alpha):
    return point[1] - alpha * point[0]


def square_checks():
    initial = vertices(square_rows(Q(2)))
    assert max(x for x, _ in initial) == Q(5, 4)
    assert max(x for x, _ in vertices(square_rows(Q(5, 4)))) == Q(41, 40)
    cases = 0
    for q, alpha in product(
        [Q(1), Q(9, 8), Q(5, 4), Q(3, 2), Q(2)],
        [Q(1, 4), Q(1, 2), Q(1), Q(3, 2)],
    ):
        points = vertices(square_rows(q))
        assert min(objective(z, alpha) for z in points) == -alpha * q / 2
        assert min(y for _, y in points) == 0
        cases += 1
    old = (Q(5, 4), Q(1))
    assert all(a * old[0] + b * old[1] <= r for a, b, r in square_rows(Q(2)))
    assert any(a * old[0] + b * old[1] > r for a, b, r in square_rows(Q(5, 4)))
    # Repeated-operand square rows are not multi-affine in one endpoint.
    residual = lambda q: q - q * q
    assert residual(Q(0)) == residual(Q(1)) == 0
    assert residual(Q(1, 2)) == Q(1, 4)
    # The square secant depends on TWO endpoint parameters. Corresponding
    # endpoint pairs can pass while a mixed corner fails at the same anchor.
    secant = lambda low, high: Q(11, 4) - (low + high) * Q(3, 2) + low * high
    assert secant(Q(0), Q(2)) == secant(Q(1), Q(3)) == -Q(1, 4)
    assert secant(Q(1), Q(2)) == Q(1, 4)
    assert secant(Q(0), Q(3)) == -Q(7, 4)
    return cases


def repair_checks():
    anchor = (Q(1, 2), Q(1, 4))
    alpha = Q(1, 2)
    cases = 0
    for a, b in product([Q(1), Q(9, 8), Q(5, 4)], [Q(5, 4), Q(3, 2), Q(2)]):
        if a > b:
            continue
        y = (b / 2, Q(0))
        rows = square_rows(a)
        slacks = [r - u * anchor[0] - v * anchor[1] for u, v, r in rows]
        assert all(s > 0 for s in slacks)
        violations = [max(Q(0), u * y[0] + v * y[1] - r) for u, v, r in rows]
        t = max(r / (r + s) if r else Q(0) for r, s in zip(violations, slacks))
        repaired = tuple((1 - t) * z + t * z0 for z, z0 in zip(y, anchor))
        assert all(u * repaired[0] + v * repaired[1] <= r for u, v, r in rows)
        lower = -alpha * b / 2
        upper = objective(y, alpha) + t * (objective(anchor, alpha) - objective(y, alpha))
        for h in [a, (a + b) / 2, b]:
            exact = -alpha * h / 2
            assert 0 <= exact - lower <= upper - lower
            # Q=[1,2], Z=[0,2]x[0,1]: C=1 and weight 16 are certified below.
            assert exact - lower <= 16 * (b - a)
        cases += 1
    # Uniform anchor margins for varying rows: x-q, 2qx-q^2-y, y-qx.
    for q in [Q(1), Q(5, 4), Q(3, 2), Q(2)]:
        x, y0 = anchor
        assert x - q <= -Q(1, 2)
        assert 2 * q * x - q * q - y0 <= -Q(1, 4)
        assert y0 - q * x <= -Q(1, 4)
    # Derivative maxima at exact corners of Q x [0,2].
    assert max(abs(2 * x - 2 * q) for q, x in product([Q(1), Q(2)], [Q(0), Q(2)])) == 4
    assert objective(anchor, alpha) - (-Q(1)) == 1
    return cases


def allocate(r, costs, epsilon):
    """Rational active-set computation; level rounding uses no logarithms."""
    assert all(x > 0 for x in r) and all(x > 0 for x in costs)
    if sum(r) <= epsilon:
        return [0] * len(r), set()
    active = set(range(len(r)))
    capped = Q(0)
    while True:
        scale = (epsilon - capped) / sum(costs[j] for j in active)
        newly_capped = {j for j in active if r[j] <= scale * costs[j]}
        if not newly_capped:
            break
        capped += sum(r[j] for j in newly_capped)
        active -= newly_capped
        assert active
    targets = [min(value, scale * cost) for value, cost in zip(r, costs)]
    levels = []
    for value, target in zip(r, targets):
        level = 0
        while value > target * 2**level:
            level += 1
        levels.append(level)
    assert sum(value / 2**level for value, level in zip(r, levels)) <= epsilon
    return levels, active


def allocation_checks():
    cases = 0
    values = [Q(1, 4), Q(1), Q(3)]
    costs_list = [Q(1), Q(2)]
    vectors = list(product(values, repeat=2))
    vectors += [(Q(1, 4), Q(1), Q(3)), (Q(3), Q(3), Q(1, 4))]
    for r in vectors:
        for costs in product(costs_list, repeat=len(r)):
            for epsilon in [Q(1, 8), Q(1, 2), Q(2)]:
                levels, active = allocate(r, costs, epsilon)
                assert max(levels) <= 8
                actual = sum(cost * level for cost, level in zip(costs, levels))
                # Finite-range engine P=8. Exhaustion is independent of the allocator.
                feasible_costs = (
                    sum(cost * level for cost, level in zip(costs, trial))
                    for trial in product(range(9), repeat=len(r))
                    if sum(value / 2**level for value, level in zip(r, trial)) <= epsilon
                )
                optimum = min(feasible_costs)
                assert actual >= optimum
                if active:
                    assert actual < optimum + sum(costs[j] for j in active)
                else:
                    assert actual == optimum == 0
                cases += 1
    for n, k in product([2, 3, 8, 20], [2, 5, 12]):
        epsilon = Q(1, 2**k)
        r = [Q(1)] + [epsilon / (4 * (n - 1))] * (n - 1)
        levels, _ = allocate(r, [Q(1)] * n, epsilon)
        assert levels == [k + 1] + [0] * (n - 1)
        assert n * (k + 1) == n * sum(levels)
    return cases


def rounded_certificate(a, b, denominator_bound):
    k = floor(b)
    if floor(a) == k or a > k - Q(1, denominator_bound):
        return k
    return None


def integer_checks():
    cases = 0
    boundary_cases = 0
    for bound in range(1, 13):
        supports = {Q(p, q) for q in range(1, bound + 1) for p in range(-18, 19)}
        for h in supports:
            assert h.denominator <= bound
            for left, right in product(range(5), repeat=2):
                a = h - Q(left, 8 * bound)
                b = h + Q(right, 8 * bound)
                certificate = rounded_certificate(a, b, bound)
                if certificate is not None:
                    assert certificate == floor(h)
                if b - a < Q(1, bound):
                    assert certificate == floor(h)
                if h.denominator == 1 and left and right and b - a < Q(1, bound):
                    assert floor(a) != floor(b)
                    assert certificate == h
                    boundary_cases += 1
                cases += 1
            # A wider interval exercises abstention as well as successful coarse exits.
            for a, b in [(h - Q(3, 4), h + Q(3, 4)), (h - 1, h + 1)]:
                cert = rounded_certificate(a, b, bound)
                assert cert is None or cert == floor(h)
    # Mutating > to >= is false at this exact guard boundary.
    a, b, h, bound = Q(1, 2), Q(1), Q(1, 2), 2
    assert a == floor(b) - Q(1, bound)
    assert rounded_certificate(a, b, bound) is None
    assert floor(h) != floor(b)
    # A finite refinement range can expire before exact rounded inference.
    # For true support h=1, g=2, D=1, cap P=1 only promises width <=1.
    # The level-1 bracket [0,1] is valid but neither exact-rounding test passes.
    assert rounded_certificate(Q(0), Q(1), 1) is None
    # One more allowed level supplies the strict-width certificate.
    assert rounded_certificate(Q(1, 2), Q(1), 1) == 1
    assert boundary_cases > 0
    return cases, boundary_cases


def determinant_checks():
    rng = Random(20261026)
    feasible = 0
    for _ in range(300):
        rows = [(-1, 0, 0), (0, -1, 0), (1, 0, 3), (0, 1, 3)]
        rows += [(rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(-3, 6)) for _ in range(4)]
        points = vertices(rows)
        if not points:
            continue
        coefficient_max = max(abs(x) for row in rows for x in row[:2])
        bound = factorial(2) * coefficient_max**2
        for p in points:
            assert all(x.denominator <= bound for x in p)
        for coordinate, sign in product(range(2), [-1, 1]):
            support = max(sign * p[coordinate] for p in points)
            assert support.denominator <= bound
        feasible += 1
    assert feasible > 100
    return feasible


def main():
    print(f"square-envelope exact value cases: {square_checks()}")
    print(f"segment-repair bracket cases: {repair_checks()}")
    print(f"allocation cases against exhaustive finite-range optimum: {allocation_checks()}")
    integer_cases, boundary_cases = integer_checks()
    print(f"rational rounding brackets: {integer_cases}; integer-boundary brackets: {boundary_cases}")
    print(f"nonempty integer-data polytopes for determinant checks: {determinant_checks()}")
    print("PASS: exact checks; no solver or performance claim")


if __name__ == "__main__":
    main()
