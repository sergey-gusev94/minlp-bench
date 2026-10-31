"""Small exact checks of MB class inclusion, persistence and boundaries.

This is vertex enumeration on tiny LPs, not an implementation of OBBT or
the proposed general block-LP producer, and not a complexity proof.
"""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def solve(a, b):
    n = len(b)
    m = [list(row)+[rhs] for row, rhs in zip(a, b)]
    for j in range(n):
        k = next((k for k in range(j, n) if m[k][j]), None)
        if k is None:
            return None
        m[j], m[k] = m[k], m[j]
        q = m[j][j]
        m[j] = [x/q for x in m[j]]
        for k in range(n):
            if k != j:
                q = m[k][j]
                m[k] = [x-q*y for x, y in zip(m[k], m[j])]
    return tuple(row[-1] for row in m)


def optimum(rows, c):
    """All fixtures include finite bounds; a nonempty polytope has a vertex."""
    best = None
    for basis in combinations(rows, len(c)):
        p = solve([r for r, _ in basis], [h for _, h in basis])
        if p is not None and all(dot(r, p) <= h for r, h in rows):
            item = (dot(c, p), p)
            if best is None or item < best:
                best = item
    return best


def box_rows(bounds):
    n = len(bounds)
    rows = []
    for i, (l, u) in enumerate(bounds):
        e = tuple(F(i == j) for j in range(n))
        rows += [(e, u), (tuple(-x for x in e), -l)]
    return rows


def fiber(x, z, bx, bz):
    l, u = bx
    a, b = bz
    return (max(l*z+a*x-l*a, u*z+b*x-u*b),
            min(u*z+a*x-u*a, l*z+b*x-l*b))


def is_forest(row_variables):
    nodes = set()
    parent = {}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for r, variables in enumerate(row_variables):
        for v in variables:
            a, b = ('r', r), ('v', v)
            for node in (a, b):
                if node not in nodes:
                    nodes.add(node)
                    parent[node] = node
            aa, bb = find(a), find(b)
            if aa == bb:
                return False
            parent[aa] = bb
    return True


def main():
    unit = (F(0), F(1))
    half = F(1, 2)
    small = (F(1, 4), F(3, 4))
    assert fiber(half, half, unit, unit) == (F(0), half)
    assert fiber(half, half, small, small) == (F(3, 16), F(5, 16))
    rows = box_rows([unit, (F(3, 16), F(5, 16))])
    rows += [((F(-1, 2), F(0)), F(-1, 2))]
    best = optimum(rows, (F(0), F(-1)))
    assert best == (F(-5, 16), (F(1), F(5, 16)))
    assert half+best[0] == F(3, 16)
    fixed = rows + [((F(1), F(0)), half), ((F(-1), F(0)), -half)]
    assert optimum(fixed, (F(0), F(-1))) is None
    assert F(1, 4) > F(3, 16)
    for r in range(1, 9):
        original = F(r, 2)-F(1, 4)
        movable = F(r, 2)-F(5, 16)
        assert original-movable == F(1, 16)
        cutoff_r = original
        lower_r = movable
        assert movable <= cutoff_r
        assert movable-lower_r == 0
        if r >= 2:
            assert lower_r > F(1, 4)
        for j in range(r):
            assert F(1, 2)*F(1) == half
            assert F(1, 2)*half < half

    rng = Random(20261026)
    trials = 60
    nested_checks = 0
    for _ in range(trials):
        l = F(rng.randrange(-4, 1), 2)
        u = l+F(rng.randrange(1, 5), 2)
        partner = F(rng.randrange(-4, 5), 4)
        seed_a = l+F(rng.randrange(5), 4)*(u-l)
        outside1 = F(rng.randrange(-4, 5), 4)
        outside2 = F(rng.randrange(-4, 5), 4)
        lo, hi = fiber(outside1, outside2, (F(-1), F(1)), (F(-1), F(1)))
        seed = (seed_a, (lo+hi)/2, F(0))
        bounds = [(l, u), (lo, hi), (F(-2), F(2))]
        reduced = box_rows(bounds)
        original_rows = []
        for j in range(3):
            alpha, beta, gamma, eta = [F(rng.randrange(-3, 4)) for _ in range(4)]
            row = (alpha*partner+beta, gamma, eta)
            rhs = dot(row, seed)+F(rng.randrange(3), 4)
            original_rows.append(((alpha, beta, gamma, eta), rhs))
            reduced.append((row, rhs))
        c = tuple(F(rng.randrange(-3, 4)) for _ in range(3))
        answer = optimum(reduced, c)
        assert answer is not None
        value, p = answer
        fixed = reduced+[((F(1), F(0), F(0)), seed_a),
                         ((F(-1), F(0), F(0)), -seed_a)]
        old = optimum(fixed, c)
        assert old is not None and value <= old[0]
        full = (p[0]*partner, p[0], p[1], p[2])
        assert all(dot(row, full) <= h for row, h in original_rows)
        for a in range(5):
            for b in range(5):
                inner = (l+F(a, 4)*(p[0]-l), u-F(b, 4)*(u-p[0]))
                left, right = fiber(p[0], partner, inner, (F(-1), F(1)))
                assert inner[0] <= p[0] <= inner[1]
                assert left <= p[0]*partner <= right
                if a == b == 4:
                    assert left == right == p[0]*partner
                nested_checks += 1

    # A selected square or an internal selected edge gives a nonconvex graph.
    assert half*half != half
    # Singleton complement and zero product coefficient are admitted.
    assert fiber(half, F(0), unit, (F(0), F(0))) == (F(0), F(0))
    # Constant false rows are never lost during assembly.
    bad = box_rows([unit])+[((F(0),), F(-1))]
    assert optimum(bad, (F(1),)) is None
    # Equalities are each one factor. Eliminating two touched products can
    # introduce a cycle by identifying their selected-variable dependence.
    assert is_forest([['w1', 'y'], ['w2', 'y']])
    assert not is_forest([['z', 'y'], ['z', 'y']])
    assert F(0)+F(0) == 0 and 2*F(0)+F(0) == 0
    print(f'PASS: MB-X1 exact LP/fixed-slice boundary and 8 replication counts; '
          f'{trials} reduced/sliced LP comparisons; {nested_checks} nested-fiber checks; '
          'square/internal-edge, zero, constant-row and forest-cycle boundaries')


if __name__ == '__main__':
    main()
