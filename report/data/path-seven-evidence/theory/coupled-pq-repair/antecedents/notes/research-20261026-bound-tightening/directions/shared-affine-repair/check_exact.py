#!/usr/bin/env python3
"""Exact classical affine-repair compiler and narrow boundary checks."""
from fractions import Fraction as F
from random import Random


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a))) if a else []


def mm(a, b):
    if not a:
        return []
    n = len(b[0]) if b else 0
    out = [[F(0)]*n for _ in a]
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            if value:
                for j in range(n):
                    out[i][j] += value*b[k][j]
    return out


def mv(a, b):
    return [sum((x*y for x, y in zip(row, b)), F(0)) for row in a]


def solve(a, b):
    """Rational particular solution, or an explicit left-null inconsistency witness."""
    n = len(a[0]) if a else 0
    mat = [list(map(F, row))+[F(rhs)] for row, rhs in zip(a, b)]
    ops = eye(len(a))
    pivots, pivot_row = [], 0
    for col in range(n):
        chosen = next((i for i in range(pivot_row, len(mat)) if mat[i][col]), None)
        if chosen is None:
            continue
        mat[pivot_row], mat[chosen] = mat[chosen], mat[pivot_row]
        ops[pivot_row], ops[chosen] = ops[chosen], ops[pivot_row]
        div = mat[pivot_row][col]
        mat[pivot_row] = [x/div for x in mat[pivot_row]]
        ops[pivot_row] = [x/div for x in ops[pivot_row]]
        for i in range(len(mat)):
            if i == pivot_row or not mat[i][col]:
                continue
            scale = mat[i][col]
            mat[i] = [x-scale*y for x, y in zip(mat[i], mat[pivot_row])]
            ops[i] = [x-scale*y for x, y in zip(ops[i], ops[pivot_row])]
        pivots.append(col)
        pivot_row += 1
    for i, row in enumerate(mat):
        if not any(row[:n]) and row[n]:
            return None, ops[i]
    x = [F(0)]*n
    for row, col in enumerate(pivots):
        x[col] = mat[row][n]
    return x, None


def row_basis(a):
    if not a:
        return []
    mat = [list(map(F, row)) for row in a]
    r = 0
    for col in range(len(mat[0])):
        chosen = next((i for i in range(r, len(mat)) if mat[i][col]), None)
        if chosen is None:
            continue
        mat[r], mat[chosen] = mat[chosen], mat[r]
        div = mat[r][col]
        mat[r] = [x/div for x in mat[r]]
        for i in range(len(mat)):
            if i == r or not mat[i][col]:
                continue
            scale = mat[i][col]
            mat[i] = [x-scale*y for x, y in zip(mat[i], mat[r])]
        r += 1
    return mat[:r]


def inverse(a):
    n = len(a)
    mat = [list(map(F, row)) for row in a]
    inv = eye(n)
    for col in range(n):
        chosen = next((i for i in range(col, n) if mat[i][col]), None)
        assert chosen is not None, 'singular inverse input'
        mat[col], mat[chosen] = mat[chosen], mat[col]
        inv[col], inv[chosen] = inv[chosen], inv[col]
        div = mat[col][col]
        mat[col] = [x/div for x in mat[col]]
        inv[col] = [x/div for x in inv[col]]
        for i in range(n):
            if i == col or not mat[i][col]:
                continue
            scale = mat[i][col]
            mat[i] = [x-scale*y for x, y in zip(mat[i], mat[col])]
            inv[i] = [x-scale*y for x, y in zip(inv[i], inv[col])]
    assert mat == eye(n)
    return inv


def projector(e, n):
    # Sparse row outer products cost sum deg(row)^2, not m*n^2.
    k = [[F(0)]*n for _ in range(n)]
    for row in e:
        entries = [(j, value) for j, value in enumerate(row) if value]
        for j, a in entries:
            for l, b in entries:
                k[j][l] += a*b
    basis = row_basis(k)
    p = eye(n)
    if basis:
        bt = transpose(basis)
        correction = mm(mm(bt, inverse(mm(basis, bt))), basis)
        p = [[x-y for x, y in zip(pr, cr)] for pr, cr in zip(p, correction)]
    return p


def patch(p, support, delta):
    if not support:
        return [F(0)]*len(p), [], None
    gram = [[p[i][j] for j in support] for i in support]
    lam, witness = solve(gram, delta)
    if witness is not None:
        assert all(x == 0 for x in mv(transpose(gram), witness))
        assert sum(v*d for v, d in zip(witness, delta)) != 0
        return None, None, witness
    h = [sum((row[j]*v for j, v in zip(support, lam)), F(0)) for row in p]
    assert [h[j] for j in support] == list(delta)
    return h, lam, None


def test_random():
    rng = Random(314159)
    count = 0
    for n in range(1, 7):
        for _ in range(12):
            e = [[F(rng.randint(-2, 2)) for j in range(n)] for i in range(n//2)]
            # Force a redundant raw equality in half the fixtures.
            if e and count % 2 == 0:
                e.append([2*x for x in e[0]])
            p = projector(e, n)
            assert p == transpose(p) and mm(p, p) == p
            assert not e or all(x == 0 for row in mm(e, p) for x in row)
            v = [F(rng.randint(-2, 2)) for _ in range(n)]
            u = mv(p, v)
            for support in [[], [0], list(range(n))]:
                d = [u[j] for j in support]
                h, lam, witness = patch(p, support, d)
                assert witness is None
                assert all(x == 0 for x in mv(e, h))
                # Orthogonality proves minimum norm against this known feasible u.
                assert sum(x*(a-x) for x, a in zip(h, u)) == 0
                count += 1
    return count


def test_boundaries():
    assert projector([],0)==[] and patch([],[],[])[0]==[]
    zero=projector([[F(1),F(0)],[F(0),F(1)]],2)
    assert zero==[[F(0),F(0)],[F(0),F(0)]]
    assert patch(zero,[0],[F(0)])[0]==[F(0),F(0)]
    assert patch(zero,[0],[F(1)])[2] is not None
    # Singular Gram, both consistent and inconsistent.
    p = projector([[F(1), F(-1)]], 2)
    h, lam, witness = patch(p, [0, 1], [F(1), F(1)])
    assert h == [F(1), F(1)] and witness is None
    h, lam, witness = patch(p, [0, 1], [F(1), F(0)])
    assert h is None and witness is not None
    # No equality, active inequality w-y<=0: min-norm proposal fails but slice feasible.
    p = projector([], 2)
    h, _, _ = patch(p, [0], [F(1, 4)])
    assert h == [F(1, 4), F(0)] and h[0]-h[1] > 0
    alternate = [F(1, 4), F(1, 4)]
    assert alternate[0]-alternate[1] <= 0
    # Active inequality -w-y<=0: moving strictly inward is allowed.
    assert -h[0]-h[1] < 0
    active_as_equality = projector([[F(-1), F(-1)]], 2)
    wrong, _, _ = patch(active_as_equality, [0], [F(1, 4)])
    assert wrong == [F(1, 4), F(-1, 4)]  # violates y>=0
    # Bounds may reject a unique minimum-norm equality repair while another passes.
    p = projector([[F(1), F(1), F(1)]], 3)
    h, _, _ = patch(p, [0], [F(1)])
    assert h == [F(1), F(-1, 2), F(-1, 2)]
    assert h[1] < 0
    alt = [F(1), F(0), F(-1)]
    assert mv([[F(1), F(1), F(1)]], alt) == [0]
    return 7


def main():
    print(f'PASS: {test_random()} exact projector/range/minimum-norm fixtures')
    print(f'PASS: {test_boundaries()} singular/inequality/bound boundaries')


if __name__ == '__main__':
    main()
