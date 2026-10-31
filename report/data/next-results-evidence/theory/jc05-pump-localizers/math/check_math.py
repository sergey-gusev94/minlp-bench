#!/usr/bin/env python3
"""Independent exact arithmetic checks for JC05's local algebra and oracle.

This checker is a mathematical prototype, not a solver implementation.
It writes only math/check-results.json. It intentionally does not repeat
source authentication or the separate improvement checker's minor census.
"""
from fractions import Fraction as Q
from pathlib import Path
import json


def quadratic(A, v):
    return sum(v[i] * A[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


def certificate(A):
    """Return None iff rational symmetric A is PSD, else exact negative v."""
    n = len(A)
    assert all(len(r) == n for r in A)
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    if n == 0:
        return None
    for i in range(n):
        if A[i][i] < 0:
            return [Q(int(j == i)) for j in range(n)]
    for i in range(n):
        if A[i][i] == 0:
            for j in range(n):
                if A[i][j] != 0:
                    v = [Q(0)] * n
                    v[j] = Q(1)
                    v[i] = -(A[j][j] + 1) / (2 * A[i][j])
                    assert quadratic(A, v) == -1
                    return v
    # Zero rows can now be deleted, because their every entry is zero.
    active = [i for i in range(n) if A[i][i] > 0]
    if len(active) < n:
        v = certificate([[A[i][j] for j in active] for i in active])
        if v is None:
            return None
        result = [Q(0)] * n
        for i, z in zip(active, v):
            result[i] = z
        assert quadratic(A, result) < 0
        return result
    a = A[0][0]
    S = [[A[i][j] - A[i][0] * A[0][j] / a for j in range(1, n)] for i in range(1, n)]
    y = certificate(S)
    if y is None:
        return None
    v = [-sum(A[0][j + 1] * y[j] for j in range(n - 1)) / a] + y
    assert quadratic(A, v) == quadratic(S, y) < 0
    return v


def matrix_product(A, B):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def transpose(A):
    return list(map(list, zip(*A)))


def inverse(A):
    n = len(A)
    rows = [list(r) + [Q(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for k in range(n):
        i = next(i for i in range(k, n) if rows[i][k])
        rows[i], rows[k] = rows[k], rows[i]
        pivot = rows[k][k]
        rows[k] = [v / pivot for v in rows[k]]
        for i in range(n):
            if i != k:
                f = rows[i][k]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[k])]
    return [r[n:] for r in rows]


def main():
    cases = [([], True), ([[Q(0)]], True), ([[Q(-1)]], False),
             ([[Q(0), Q(1)], [Q(1), Q(0)]], False),
             ([[Q(1), Q(2)], [Q(2), Q(4)]], True),
             ([[Q(1), Q(2)], [Q(2), Q(3)]], False),
             ([[Q(1), Q(1), Q(0)], [Q(1), Q(1), Q(1)], [Q(0), Q(1), Q(1)]], False),
             ([[Q(0), Q(0)], [Q(0), Q(2)]], True)]
    for A, psd in cases:
        v = certificate(A)
        assert (v is None) == psd
        if v is not None:
            assert quadratic(A, v) < 0
    # Congruence transformations exercise pivot and zero diagonal paths.
    T = [[Q(1), Q(2), Q(3)], [Q(0), Q(1), Q(-1)], [Q(0), Q(0), Q(1)]]
    for diag in [(0, 0, 0), (0, 1, 2), (1, 1, 1), (1, -1, 1), (-2, -1, 4)]:
        D = [[Q(diag[i] if i == j else 0) for j in range(3)] for i in range(3)]
        A = matrix_product(transpose(T), matrix_product(D, T))
        v = certificate(A)
        assert (v is None) == all(z >= 0 for z in diag)
    # Cubic positivity identity tested over rational independent variables;
    # the universal argument is in derivation.md, not inferred from a grid.
    identities = 0
    for delta in (Q(1), Q(2, 3), Q(10, 7)):
        for c in (Q(1, 5), Q(3, 2), Q(7)):
            for t in (Q(1, 3), Q(1), Q(5)):
                for u in (Q(1, 7), Q(1), Q(4)):
                    D = t**3-6*c*t*t+15*c*c*t-20*c**3+15*c**4*u/delta-6*c**5*u*u/delta**2+c**6*u**3/delta**3
                    v0, v1 = t-3*c, 3*c*c-c**3*u/delta
                    E = t*v0*v0 + 2*v0*v1 + u*v1*v1/delta + 2*c**3*(t*u/delta-1)
                    assert D == E
                    if t*u >= delta:
                        assert D >= 0
                    identities += 1
    # Schur reduction on a noncommuting rational B,H, followed by explicit
    # full-space certificate lifting. No positive-definite inverse assumption
    # is silently used in the general certificate oracle above.
    A = [[Q(2), Q(1)], [Q(1), Q(3)]]
    B = [[Q(1), Q(2)], [Q(2), Q(0)]]
    H = [[Q(2), Q(-1)], [Q(-1), Q(1)]]
    R, delta = Q(3, 2), Q(2, 3)
    Ainv = inverse(A)
    BA = matrix_product(B, matrix_product(Ainv, B))
    HA = matrix_product(H, matrix_product(Ainv, H))
    S = [[A[i][j]-R*BA[i][j]-delta*HA[i][j] for j in range(2)] for i in range(2)]
    L = [[Q(0)] * 6 for _ in range(6)]
    for i in range(2):
        for j in range(2):
            L[i][j] = A[i][j]
            L[i][j+2] = L[i+2][j] = R*B[i][j]
            L[i][j+4] = L[i+4][j] = delta*H[i][j]
            L[i+2][j+2] = R*A[i][j]
            L[i+4][j+4] = delta*A[i][j]
    u = certificate(S)
    assert u is not None
    y1 = matrix_product(Ainv, matrix_product(B, [[x] for x in u]))
    y2 = matrix_product(Ainv, matrix_product(H, [[x] for x in u]))
    v = u + [-x[0] for x in y1] + [-x[0] for x in y2]
    assert quadratic(L, v) == quadratic(S, u) < 0
    # Finite-box row export: upward constant compensates arbitrary coefficient
    # perturbations, including coordinates with negative bounds.
    exact, exported = [Q(3, 7), Q(-2, 3), Q(4, 5)], [Q(43, 100), Q(-67, 100), Q(80, 100)]
    bounds = [(Q(-2), Q(3)), (Q(0), Q(5))]
    rho = abs(exported[0]-exact[0]) + sum(abs(a-b)*max(abs(l),abs(u)) for a,b,(l,u) in zip(exact[1:],exported[1:],bounds))
    for x in (Q(-2), Q(0), Q(3)):
        for y in (Q(0), Q(5)):
            gap = exported[0]-exact[0] + (exported[1]-exact[1])*x + (exported[2]-exact[2])*y
            assert gap + rho >= 0
    result = {"status": "PASS", "oracle_boundary_cases": len(cases)+5, "rational_cubic_identity_checks": identities,
              "noncommuting_schur_identity": True, "finite_box_export_compensation": str(rho),
              "scope": "Arithmetic fixtures supplement explicit proofs; no native solver activation or performance measurement."}
    (Path(__file__).parent/'check-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
