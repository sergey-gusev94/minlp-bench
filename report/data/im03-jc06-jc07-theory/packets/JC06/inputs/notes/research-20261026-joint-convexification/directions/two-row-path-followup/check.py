"""Targeted exact research checks; standard library only; no author imports.

This is a small-instance certificate checker, not solver integration.
All outputs stay beside this file. General completeness relies on review.md.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def det(a):
    a = [list(map(F, r)) for r in a]
    result = F(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[p], a[j] = a[j], a[p]
            result = -result
        t = a[j][j]
        result *= t
        for i in range(j + 1, len(a)):
            ratio = a[i][j] / t
            for k in range(j + 1, len(a)):
                a[i][k] -= ratio * a[j][k]
    return result


def principal_minors(a, strict=False):
    ans = {}
    for k in range(1, len(a) + 1):
        for s in combinations(range(len(a)), k):
            v = det([[a[i][j] for j in s] for i in s])
            assert v > 0 if strict else v >= 0
            ans[','.join(map(str, s))] = str(v)
    return ans


def vertex_list(q, theta, s):
    n = len(q)
    ans = []
    for i in s:
        if q[i] == theta:
            u = [F(0)] * n
            u[i] = F(1)
            ans.append(tuple(u))
    for i, j in combinations(s, 2):
        if (q[i] - theta) * (q[j] - theta) < 0:
            u = [F(0)] * n
            u[i] = (F(q[j]) - theta) / (F(q[j]) - q[i])
            u[j] = 1 - u[i]
            ans.append(tuple(u))
    return ans


def admissible(s, edges, q=None):
    for pair in combinations(s, 2):
        if pair not in edges and q is not None and q[pair[0]] == q[pair[1]]:
            return False
    return not any(all(p not in edges for p in combinations(t, 2))
                   for t in combinations(s, 3))


def forest_supports(n, edges):
    supports = {(i,) for i in range(n)}
    supports.update(combinations(range(n), 2))
    for e in edges:
        for v in range(n):
            if v not in e:
                supports.add(tuple(sorted((*e, v))))
    for e, f in combinations(sorted(edges), 2):
        if len(set(e + f)) == 4:
            supports.add(tuple(sorted(e + f)))
    return supports


def cross(a, b, c, i, j):
    return (b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i])


def triangulate(vertices):
    if len(vertices) <= 3:
        return [vertices] if vertices else []
    assert len(vertices) == 4
    ij = next((p for p in combinations(range(len(vertices[0])), 2)
               if any(cross(*v, *p) for v in combinations(vertices, 3))), None)
    assert ij is not None
    for tail in permutations(vertices[1:]):
        v = [vertices[0], *tail]
        if all(cross(v[k], v[(k+1) % 4], v[(k+2) % 4], *ij) > 0
               for k in range(4)):
            return [[v[0], v[1], v[2]], [v[0], v[2], v[3]]]
    raise AssertionError('No strict convex quadrilateral ordering')


def scalar_oracle(n, edges, q, theta, linear, coeffs, squares=None):
    """Exact finite-face oracle prototype, returning an attaining row atom."""
    squares = squares or {}
    assert all(d >= 0 for d in squares.values())
    q = tuple(map(F, q)); theta = F(theta)
    best = None
    statistics = {'nonempty_supports': 0, 'simplices': 0, 'candidates': 0}
    for s in sorted(forest_supports(n, edges)):
        if not admissible(s, edges, q):
            continue
        vertices = vertex_list(q, theta, s)
        if not vertices:
            continue
        statistics['nonempty_supports'] += 1
        assert len(vertices) <= 4
        es = [(e, coeffs.get(e, F(0))) for e in combinations(s, 2) if e in edges]

        def value(u):
            return (sum(F(linear[i])*u[i] for i in s)
                    + sum(c*u[i]*u[j] for (i, j), c in es)
                    + sum(squares.get(i, F(0))*u[i]*u[i] for i in s))

        for triangle in triangulate(vertices):
            statistics['simplices'] += 1
            points = list(triangle)
            # Edges: recover the exact one-variable quadratic by three values.
            for u, v in combinations(triangle, 2):
                mid = tuple((a+b)/2 for a, b in zip(u, v))
                f0, f1, fm = value(u), value(v), value(mid)
                aa = 2*(f0+f1-2*fm)
                bb = f1-f0-aa
                if aa:
                    t = -bb/(2*aa)
                    if 0 < t < 1:
                        points.append(tuple((1-t)*a+t*b for a, b in zip(u, v)))
            if len(triangle) == 3:
                u, v, w = triangle
                dv = tuple(b-a for a, b in zip(u, v))
                dw = tuple(b-a for a, b in zip(u, w))
                # Directly compute the 2-by-2 tangent Hessian and gradient.
                def bilinear(a, b):
                    return (sum(c*(a[i]*b[j]+a[j]*b[i]) for (i, j), c in es)
                            + 2*sum(squares.get(i, F(0))*a[i]*b[i] for i in s))
                h00, h01, h11 = bilinear(dv, dv), bilinear(dv, dw), bilinear(dw, dw)
                b0 = sum(F(linear[i])*dv[i] for i in s) + bilinear(u, dv)
                b1 = sum(F(linear[i])*dw[i] for i in s) + bilinear(u, dw)
                dd = h00*h11-h01*h01
                if dd:
                    ss = (-h11*b0+h01*b1)/dd
                    tt = (h01*b0-h00*b1)/dd
                    if ss >= 0 and tt >= 0 and ss+tt <= 1:
                        points.append(tuple(u[i]+ss*dv[i]+tt*dw[i] for i in range(n)))
            for u in points:
                statistics['candidates'] += 1
                assert all(t >= 0 for t in u)
                assert sum(u) == 1 and sum(qi*ui for qi, ui in zip(q, u)) == theta
                val = value(u)
                if best is None or val > best[0]:
                    best = val, u
    return best, statistics


def is_forest(n, edges):
    parents = list(range(n))
    def get(v):
        while parents[v] != v:
            v = parents[v]
        return v
    for u, v in edges:
        a, b = get(u), get(v)
        if a == b:
            return False
        parents[a] = b
    return True


def forest_count_checks():
    stats = {}
    for n in range(1, 7):
        all_edges = list(combinations(range(n), 2))
        count = 0
        for mask in range(1 << len(all_edges)):
            edges = {e for k, e in enumerate(all_edges) if mask & (1 << k)}
            if not is_forest(n, edges):
                continue
            count += 1
            generated = forest_supports(n, edges)
            brute = {s for k in range(1, n+1) for s in combinations(range(n), k)
                     if admissible(s, edges)}
            assert generated == brute
            m = len(edges)
            degrees = [sum(i in e for e in edges) for i in range(n)]
            d = sum(t*(t-1)//2 for t in degrees)
            expected = n+n*(n-1)//2+m*(n-2)+m*(m-1)//2-2*d
            assert len(generated) == expected
        path = {(i, i+1) for i in range(n-1)}
        assert len(forest_supports(n, path)) == (1 if n == 1 else 2*n*n-6*n+7)
        stats[str(n)] = {'labeled_forests_checked': count,
                         'path_unfiltered_supports': len(forest_supports(n, path))}
    return stats


def spectral(x, X, edges):
    ans = [[x[i] if i == j else F(0) for j in range(len(x))] for i in range(len(x))]
    for i, j in edges:
        for a in (i, j):
            for b in (i, j):
                ans[a][b] -= X[i][j]
    return ans


def baseline_certificate(X, q, edges, cut_linear, cut_edges):
    n = len(q)
    x = [sum(row) for row in X]
    assert sum(x) == 1 and sum(a*b for a, b in zip(x, q)) == 0
    assert all(sum(row[j]*q[j] for j in range(n)) == 0 for row in X)
    assert all(a >= 0 for row in X for a in row)
    shor = [[F(1), *x], *[[x[i], *X[i]] for i in range(n)]]
    M = spectral(x, X, edges)
    minors = {'moment': principal_minors(X), 'shor': principal_minors(shor),
              'one_row': principal_minors(M, strict=True)}
    vv = vertex_list(q, F(0), tuple(range(n)))
    bounds = [max(v[i] for v in vv) for i in range(n)]
    for i in range(n):
        assert X[i][i] <= x[i]-sum(X[i][j] for j in range(n)
                                             if tuple(sorted((i, j))) in edges)
        for j in range(n):
            assert bounds[i]*x[j]-X[i][j] >= 0
            assert bounds[j]*x[i]-X[i][j] >= 0
            assert bounds[i]*bounds[j]-bounds[i]*x[j]-bounds[j]*x[i]+X[i][j] >= 0
    C = []
    for v in vv:
        row = []
        for w in vv:
            val = (sum(cut_linear[i]*(v[i]+w[i]) for i in range(n))
                   - sum(c*(v[i]*w[j]+w[i]*v[j]) for (i, j), c in cut_edges.items()))/2
            assert val >= 0
            row.append(val)
        C.append(row)
    gap = (sum(c*X[i][j] for (i, j), c in cut_edges.items())
           - sum(cut_linear[i]*x[i] for i in range(n)))
    assert gap > 0
    return {'x': x, 'X': X, 'cut_pair_slacks': C, 'violation': gap,
            'principal_minors': minors, 'tight_bounds': bounds}


def oracle_checks():
    examples = []
    # Closed-form negative example: all coordinates and all path products positive.
    n = 5; edges = {(i, i+1) for i in range(n-1)}; q = (-1, -1, 0, 1, 1)
    c = {(0, 1): F(1), (3, 4): F(1)}
    result, stat = scalar_oracle(n, edges, q, 0, [0]*n, c)
    assert result[0] == F(1, 8)
    assert F(2, 25)-F(1, 16) == F(7, 400)
    positive_atom = (F(1, 5),)*5
    law = [(F(1, 3), (F(0), F(1, 5), F(3, 5), F(1, 5), F(0))),
           (F(2, 3), (F(3, 10), F(1, 5), F(0), F(1, 5), F(3, 10)))]
    for mass, u in law:
        assert sum(u) == 1 and sum(q[i]*u[i] for i in range(n)) == 0
    assert tuple(sum(m*u[i] for m, u in law) for i in range(n)) == positive_atom
    for i, j in edges:
        assert sum(m*u[i]*u[j] for m, u in law) == F(1, 25)
    # Exhaustively check the restricted face optima, independently of the bound proof.
    restricted_values = []
    for s in forest_supports(n, edges):
        if s == (0, 1, 3, 4) or not admissible(s, edges, q):
            continue
        # Force coordinates outside s to zero by constructing a smaller induced problem.
        local_edges = {(s.index(i), s.index(j)) for i, j in edges if i in s and j in s}
        local_c = {(s.index(i), s.index(j)): v for (i, j), v in c.items() if i in s and j in s}
        sub, _ = scalar_oracle(len(s), local_edges, [q[i] for i in s], 0, [0]*len(s), local_c)
        if sub is not None:
            restricted_values.append(sub[0])
    assert max(restricted_values) == F(1, 16)
    examples.append({'name': 'P5 disconnected-support obstruction', 'optimum': result[0],
                     'argmax': result[1], 'restricted_optimum': max(restricted_values),
                     'positive_atom_value': F(2, 25), 'statistics': stat})
    # Actual interior maximum on a 2D row slice, not a row vertex.
    q = (-1, -1, 1, 1); edges = {(0, 1), (1, 2), (2, 3)}
    best, stat = scalar_oracle(4, edges, q, 0, [0]*4,
                               {(0, 1): F(1), (2, 3): F(1)})
    assert best == (F(1, 8), (F(1, 4),)*4)
    examples.append({'name': 'P4 nonsingular interior stationary maximum',
                     'optimum': best[0], 'argmax': best[1], 'statistics': stat})
    # Singular tangent Hessian: one pair product, independent of the other free coordinate.
    best, stat = scalar_oracle(4, edges, q, 0, [0]*4, {(0, 1): F(1)})
    assert best[0] == F(1, 16)
    examples.append({'name': 'singular stationary ridge', 'optimum': best[0], 'statistics': stat})
    # Rank-one/redundant rows, endpoint face, empty domain, repeated coefficients.
    configurations = [([0]*5, 0), ([-2, -2, 0, 3, 3], -2),
                      ([-2, -2, 0, 3, 3], 4), ([-2, -2, 0, 3, 3], 0),
                      ([-100, -1, 0, 1, 100], F(1, 101))]
    edges = {(i, i+1) for i in range(4)}
    for q, theta in configurations:
        # A linear objective must attain its maximum at a listed row vertex.
        linear = [F(2), F(-3), F(1, 7), F(4), F(-5)]
        vv = vertex_list(q, F(theta), tuple(range(5)))
        best, stat = scalar_oracle(5, edges, q, theta, linear, {})
        expected = max((sum(a*b for a, b in zip(linear, v)) for v in vv), default=None)
        assert (None if best is None else best[0]) == expected
        examples.append({'name': 'degenerate/linear row test', 'q': q, 'theta': theta,
                         'optimum': expected, 'statistics': stat})
    best, stat = scalar_oracle(5, edges, [0]*5, 0, [0]*5, {}, {i: F(1) for i in range(5)})
    assert best[0] == 1
    examples.append({'name': 'all square hypographs positive objective', 'optimum': best[0],
                     'statistics': stat})
    for q, theta in [([7], 7), ([7], 8)]:
        best, stat = scalar_oracle(1, set(), q, theta, [F(-2)], {})
        assert (None if best is None else best[0]) == (F(-2) if theta == 7 else None)
        examples.append({'name': 'singleton feasible/empty', 'theta': theta,
                         'optimum': None if best is None else best[0], 'statistics': stat})
    return examples


def main():
    N = [[2416, 0, 132, 12, 2440], [0, 3016, 0, 1904, 80],
         [132, 0, 3519, 1349, 0], [12, 1904, 1349, 1735, 0],
         [2440, 80, 0, 0, 2480]]
    X = [[F(v, 25000) for v in row] for row in N]
    q = [-4, -2, -1, 3, 4]
    edges = {(1, 2), (2, 3), (3, 4), (0, 4)}
    cut_edges = {(1, 2): -3, (2, 3): 12, (3, 4): -9, (0, 4): 16}
    a = [8, 0, 3, 0, 0]
    core = baseline_certificate(X, q, edges, a, cut_edges)
    assert core['violation'] == F(57, 6250)
    vv = vertex_list(q, F(0), tuple(range(5)))
    law = [(F(2, 5), next(v for v in vv if v[0] == F(1, 2))),
           (F(1, 3), next(v for v in vv if v[1] == F(3, 5))),
           (F(4, 15), next(v for v in vv if v[2] == F(3, 4)))]
    assert sum(m for m, _ in law) == 1
    assert all(sum(m*v[i] for m, v in law) == F(1, 5) for i in range(5))
    assert sum(m*sum(c*v[i]*v[j] for (i, j), c in cut_edges.items()) for m, v in law) == F(11, 5)
    eps = F(1, 1000)
    XX = [[(1-eps)*(X[i][j] if i < 5 and j < 5 else 0)+eps/36
           for j in range(6)] for i in range(6)]
    edges6 = edges | {(0, 5)}
    extended = baseline_certificate(XX, q+[0], edges6, a+[0], cut_edges)
    assert extended['violation'] == F(217181, 28125000)
    assert min(v for row in XX for v in row) == F(1, 36000)
    # Complete new forest oracle, independently of the old vertex-pair certificate.
    best, oracle_stat = scalar_oracle(6, edges6, q+[0], 0, [-v for v in a]+[0], cut_edges)
    assert best[0] == 0
    assert sum(v > 0 for v in best[1]) <= 4
    scale, shift = F(2**80+1, 3), F(2**100+3, 7)
    large_q = [scale*v+shift for v in q+[0]]
    large_best, _ = scalar_oracle(6, edges6, large_q, shift, [-v for v in a]+[0], cut_edges)
    assert large_best[0] == 0
    examples = oracle_checks()
    manifest_results = []
    for name in ['input-manifest.json', 'comparison-input-manifest.json', 'primary-input-manifest.json']:
        for row in json.loads((HERE/name).read_text())['files']:
            assert hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest() == row['sha256']
            assert hashlib.sha256((HERE/'inputs'/row['path']).read_bytes()).hexdigest() == row['sha256']
            manifest_results.append(row['path'])
    receipt = json.loads((HERE/'independence-receipt.json').read_text())
    assert hashlib.sha256((HERE/'reconstruction-before-reviews.md').read_bytes()).hexdigest() == receipt['reconstruction_sha256']
    result = {'status': 'passed', 'forest_count_checks': forest_count_checks(),
              'oracle_examples': examples, 'core_baseline': core, 'extended_baseline': extended,
              'full_forest_cut_oracle': {'optimum': best[0], 'argmax': best[1], 'statistics': oracle_stat},
              'unchanged_frozen_and_live_inputs': manifest_results,
              'independent_reconstruction_unchanged': True}
    (HERE/'check-output.json').write_text(json.dumps(result, indent=2, default=str)+'\n')
    print(json.dumps({'status': 'passed', 'labeled_forests': sum(v['labeled_forests_checked'] for v in result['forest_count_checks'].values()),
                      'oracle_examples': len(examples), 'strong_baseline_violation': str(extended['violation']),
                      'forest_oracle_cut_maximum': str(best[0]), 'unchanged_inputs': len(manifest_results)}))


if __name__ == '__main__':
    main()
