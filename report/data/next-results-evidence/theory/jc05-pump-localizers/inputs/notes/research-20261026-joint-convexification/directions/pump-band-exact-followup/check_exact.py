"""Scoped exact checks for the pump-band ray construction.

Standard library only. Writes certificate.json beside this script. The
interpolation checks exercise the proof; they do not prove completeness,
historical priority, or performance of an optimization implementation.
"""

from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from math import comb, lcm
import hashlib
import json


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
A, B, D0 = map(F, ("34.92732674", "2.03724124", "63.61644904"))
PC = list(map(F, ("17.4714791", "-39.98407808", "134.55943082", "-135.88441782")))
KAPPA, GMAX = F("0.309838295393634"), F("42.066542469172")
CAP = KAPPA * GMAX
MON = [(i, j) for i in range(4) for j in range(4-i)]


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q, factor=F(1)):
    r = [F(0)] * max(len(p), len(q))
    for i, x in enumerate(p):
        r[i] += x
    for i, x in enumerate(q):
        r[i] += factor*x
    return trim(r)


def mul(p, q):
    r = [F(0)] * (len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i+j] += x*y
    return trim(r)


def power(p, k):
    r = [F(1)]
    for _ in range(k):
        r = mul(r, p)
    return r


def value(p, x):
    return sum(c*x**i for i, c in enumerate(p))


def bernstein(p, lo, hi):
    """Exact Bernstein coefficients on [lo, hi], at actual degree."""
    n = len(p)-1
    translated = [sum(p[j]*comb(j, k)*lo**(j-k)*(hi-lo)**k
                      for j in range(k, n+1)) for k in range(n+1)]
    return [sum(translated[k]*F(comb(i, k), comb(n, k))
                for k in range(i+1)) for i in range(n+1)]


def derivative(p):
    return trim([i*p[i] for i in range(1, len(p))] or [F(0)])


def badd(p, q):
    r = dict(p)
    for ij, x in q.items():
        r[ij] = r.get(ij, F(0))+x
    return {ij: x for ij, x in r.items() if x}


def bscale(p, x):
    return {ij: c*x for ij, c in p.items() if c*x}


def bmul(p, q):
    r = {}
    for (i, j), x in p.items():
        for (k, l), y in q.items():
            ij = (i+k, j+l)
            r[ij] = r.get(ij, F(0))+x*y
    return r


def bvalue(p, q, w):
    return sum(c*q**i*w**j for (i, j), c in p.items())


def interval(x):
    return x if isinstance(x, tuple) else (F(x), F(x))


def isum(x, y):
    x, y = interval(x), interval(y)
    return x[0]+y[0], x[1]+y[1]


def imul(x, y):
    x, y = interval(x), interval(y)
    z = [a*b for a in x for b in y]
    return min(z), max(z)


def ipow(x, k):
    r = interval(1)
    for _ in range(k):
        r = imul(r, x)
    return r


def ibvalue(p, q, w):
    r = interval(0)
    for (i, j), c in p.items():
        r = isum(r, imul(c, imul(ipow(q, i), ipow(w, j))))
    return r


def root_interval(x, degree, iterations=100):
    assert x > 0
    if degree == 1:
        return interval(x)
    lo, hi = F(0), max(F(1), x)
    for _ in range(iterations):
        mid = (lo+hi)/2
        if mid**degree <= x:
            lo = mid
        else:
            hi = mid
    assert lo**degree <= x <= hi**degree
    return lo, hi


def radial_functions(d):
    head = [A, B, -d]
    # Each record is (name, positive numerator, positive denominator, root order).
    lower = [("speed-L", [F(7, 10)], [F(1)], 1),
             ("flow-L", [F(6, 25)], [F(0), F(1)], 1),
             ("head-L", [F(10)], head, 2)]
    upper = [("speed-U", [F(1)], [F(1)], 1),
             ("flow-U", [F(29, 50)], [F(0), F(1)], 1),
             ("head-U", [F(33, 2)], head, 2),
             ("power-U", [CAP], PC, 3)]
    return lower, upper


def comparison_polynomial(left, right):
    _, ln, ld, le = left
    _, rn, rd, re = right
    degree = lcm(le, re)
    return add(mul(power(ln, degree//le), power(rd, degree//re)),
               mul(power(rn, degree//re), power(ld, degree//le)), -1)


def radial_compare(left, right, v):
    p = comparison_polynomial(left, right)
    z = value(p, v)
    return (z > 0)-(z < 0)


def active(functions, v, maximum):
    chosen = functions[0]
    for f in functions[1:]:
        c = radial_compare(f, chosen, v)
        if (maximum and c > 0) or (not maximum and c < 0):
            chosen = f
    return chosen


def radial_interval(function, v):
    _, n, den, degree = function
    return root_interval(value(n, v)/value(den, v), degree)


def features(v, low, up, xi, eta):
    w = isum(imul(1-xi, radial_interval(low, v)), imul(xi, radial_interval(up, v)))
    q = imul(v, w)
    values = [imul(ipow(q, i), ipow(w, j)) for i, j in MON]
    p = {(0, 3): PC[0], (1, 2): PC[1], (2, 1): PC[2], (3, 0): PC[3]}
    values.append(isum(imul((1-eta)/CAP, ibvalue(p, q, w)), eta))
    return values


def solve(matrix, rhs):
    rows = [list(row)+[x] for row, x in zip(matrix, rhs)]
    for col in range(len(rows)):
        pivot = next(i for i in range(col, len(rows)) if rows[i][col])
        rows[pivot], rows[col] = rows[col], rows[pivot]
        c = rows[col][col]
        rows[col] = [x/c for x in rows[col]]
        for i in range(len(rows)):
            if i != col:
                c = rows[i][col]
                rows[i] = [x-c*y for x, y in zip(rows[i], rows[col])]
    return [r[-1] for r in rows]


def psd2(a, b, c):
    return a >= 0 and c >= 0 and a*c-b*b >= 0


def ray_cone(y, lo, hi):
    y0, y1, y2, y3 = y
    return (y0 >= 0
            and psd2(y1-lo*y0, y2-lo*y1, y3-lo*y2)
            and psd2(hi*y0-y1, hi*y1-y2, hi*y2-y3))


def main():
    manifest = json.loads((HERE/'inputs.sha256.json').read_text())
    for item in manifest['files']:
        for base in [ROOT, HERE/'frozen']:
            raw = (base/item['path']).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == item['sha256'], item['path']
    source = (HERE/'frozen/research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms').read_text()
    assert '34.92732674' in source and '- 0.24*b44 + x362' in source
    assert 'x542.lo = 0.7; x542.up = 1;' in source
    assert all(str(x) in source for x in ['2.03724124', '63.61644904', '42.066542469172', '0.309838295393634'])
    source_markers = [
        'e44..    x146 - 2.03724124*x147 - 34.92732674*x148 + 63.61644904*x149 =E= 0;',
        'e498..    b44 - b50 =G= 0;',
        'e516..    x225 - x362 - x374 =E= 0;',
        'e720.. sqr(x224) - x836 =E= 0;',
        'e721..    x435 - 5*x836 =E= 0;',
        'e564..  - 2000*b44 + x146 - x464 =G= -2000;',
        'e618..    1095*b44 + x146 - x464 =L= 1095;',
        'e1170.. x362*x542 - x147 =E= 0;',
        'e1171.. x542*x926 - x767 =E= 0;',
        'e1174.. sqr(x542) - x986 =E= 0;',
        'e1176.. x362*x986 - x766 =E= 0;',
        'e1178.. POWER(x542,3) - x987 =E= 0;',
        'e1179.. b44*x987 - x765 =E= 0;',
        'e1180.. b50*x987 - x795 =E= 0;',
        'x255.lo = 2.5; x255.up = 5;',
        'x267.lo = 2; x267.up = 6;',
    ]
    assert all(marker in source for marker in source_markers)
    positive_variables = source.split('Positive Variables', 1)[1].split(';', 1)[0]
    assert 'x764' in positive_variables and 'x794' in positive_variables

    ray_cases = 0
    for lo, hi in [(F(7, 10), F(1)), (F(7, 10), F(7, 10)), (F(0), F(0)), (F(0), F(1))]:
        for mass in (F(0), F(7, 10), F(1, 10**12)):
            y = [mass*(lo**i+2*hi**i)/3 for i in range(4)]
            assert ray_cone(y, lo, hi)
            ray_cases += 1
    assert not ray_cone([F(-1), F(-7, 10), F(-49, 100), F(-343, 1000)], F(7, 10), F(7, 10))
    assert not ray_cone([F(0), F(0), F(0), F(1)], F(7, 10), F(1))
    assert not ray_cone([F(0), F(1), F(1), F(1)], F(7, 10), F(1))

    bern = bernstein(PC, F(0), F(2, 3))
    assert min(bern) > 8
    assert max(abs(x) for x in bernstein(derivative(PC), F(0), F(2, 3))) < 50
    assert max(abs(x) for x in bernstein(derivative(derivative(PC)), F(0), F(2, 3))) < 275
    assert CAP > 13 and sum(map(abs, PC)) < 328
    derivative_bounds = {
        'head_first': F(114, 20),
        'head_second': 3*F(114)**2/F(400)+F(84, 10),
        'flow_first': F(25, 6),
        'flow_second': F(625, 18),
        'cap_first': F(50, 24),
        'cap_second': F(4*50**2, 9*8**2)+F(275, 24),
    }
    assert max(derivative_bounds[k] for k in derivative_bounds if k.endswith('first')) < 6
    assert max(derivative_bounds[k] for k in derivative_bounds if k.endswith('second')) < 106
    assert 2*6+F(2, 3)*106 < 83
    assert 6*6**2+3*106 == 534
    assert F(534*328, 13) < 13500

    ppoly = {(0, 3): PC[0], (1, 2): PC[1], (2, 1): PC[2], (3, 0): PC[3]}
    qbox, wbox = (F(39, 100), F(41, 100)), (F(21, 25), F(43, 50))
    power_box = ibvalue(ppoly, qbox, wbox)
    assert 0 < power_box[0] <= power_box[1] < CAP
    branch_results = []
    interpolation_checks = 0
    for count in (1, 2):
        d = D0+5*count**2
        hpoly = {(0, 2): A, (1, 1): B, (2, 0): -d}
        hbox = ibvalue(hpoly, qbox, wbox)
        assert 10 < hbox[0] <= hbox[1] < F(33, 2)
        assert value([A, B, -d], F(2, 3)) < 10
        assert B-2*d*F(2, 3) < 0
        assert B+2*d*F(2, 3) < 114
        assert d < 84
        assert 2*d*F(29, 50)+B+2*A+B*F(29, 50) < 171
        center_head = bvalue(hpoly, F(2, 5), F(17, 20))
        head_distance = min(center_head-10, F(33, 2)-center_head)
        assert head_distance > 0
        lower, upper = radial_functions(d)
        comparisons = [comparison_polynomial(x, y) for x, y in combinations(lower+upper, 2)]
        assert max(len(p)-1 for p in comparisons) <= 6
        cells = []
        for n in range(25, 62):
            v = F(n, 100)
            lo, hi = v-F(1, 10000), v+F(1, 10000)
            if min(bernstein([A-10, B, -d], lo, hi)) <= 0:
                continue
            # A sign certificate for every pair rules out branch switches in this cell.
            if any(not (min(bernstein(p, lo, hi)) > 0 or max(bernstein(p, lo, hi)) < 0)
                   for p in comparisons if any(p)):
                continue
            lf, uf = active(lower, v, True), active(upper, v, False)
            if radial_compare(lf, uf, v) > 0:
                continue
            cells.append((str(lo), str(hi), lf[0], uf[0]))
            for xi in (F(0), F(1, 3), F(1)):
                for eta in (F(0), F(2, 5), F(1)):
                    left, mid, right = [features(t, lf, uf, xi, eta) for t in (lo, v, hi)]
                    for index, (lval, mval, rval) in enumerate(zip(left, mid, right)):
                        error = isum(mval, imul(F(-1, 2), isum(lval, rval)))
                        bound = F(13500 if index == len(MON) else 534)*(hi-lo)**2/8
                        assert max(abs(x) for x in error) <= bound
                        interpolation_checks += 1
        assert cells
        branch_results.append(dict(count=count, open_rectangle_head_bounds=list(map(str, hbox)),
                                   center_head=str(center_head), endpoint_head_support_gap_lower=str((head_distance/171)**2),
                                   exercised_cells=cells))

    # Reconstruct the prior six-atom strong baseline without executing its checker.
    atoms = [(F(1, 3), F(7, 10)), (F(1679, 5000), F(7, 10)),
             (F(3203, 7500), F(317, 400)), (F(7627, 15000), F(7, 10)),
             (F(4313, 7500), F(19, 20)), (F(8663, 15000), F(19, 20))]
    d = D0+5
    def g(q, w):
        return A*w*w+B*q*w-d*q*q-10
    rows = [[F(1)]*6, [g(q, w) for q, w in atoms],
            [q*g(q, w) for q, w in atoms], [w*g(q, w) for q, w in atoms],
            [q for q, w in atoms], [w for q, w in atoms]]
    weights = solve(rows, [F(1), F(0), F(0), F(0), F(11, 25), F(2019, 2500)])
    assert all(x > 0 for x in weights)
    assert all(sum(c*x for c, x in zip(row, weights)) == rhs
               for row, rhs in zip(rows, [F(1), F(0), F(0), F(0), F(11, 25), F(2019, 2500)]))
    for q, w in atoms:
        assert F(33256, 100000) < q <= F(29, 50)
        assert F(7, 10) <= w < F(95646, 100000)
        assert 0 <= bvalue(ppoly, q, w) <= CAP
    assert g(F(11, 25), F(2019, 2500)) > 0
    assert F(7, 10)+(F(95646, 100000)-F(7, 10))*(F(11, 25)-F(33256, 100000))/(F(29, 50)-F(33256, 100000)) > F(2019, 2500)
    # Sharp coordinate-root brackets and monotone/strictly convex graph are used in review.md.
    assert g(F(33255, 100000), F(7, 10)) > 0
    assert g(F(33256, 100000), F(7, 10)) < 0
    assert g(F(29, 50), F(95646, 100000)) < 0
    assert g(F(29, 50), F(95647, 100000)) > 0
    e, rad, delta = B/(2*A), d/A+(B/(2*A))**2, 10/A
    s = {(0, 1): F(1), (1, 0): e}
    zero = {}
    nmatrix = [[s, {(1, 0): rad}, {(0, 0): delta}],
               [{(1, 0): rad}, bscale(s, rad), zero],
               [{(0, 0): delta}, zero, bscale(s, delta)]]
    direction = [496, 701, -1000, -391, -738, 890, -241, 195, 192]
    basis = [(0, 0), (1, 0), (0, 1)]
    fs = [dict(zip(basis, map(F, direction[i:i+3]))) for i in (0, 3, 6)]
    cut = {}
    for i in range(3):
        for j in range(3):
            cut = badd(cut, bmul(nmatrix[i][j], bmul(fs[i], fs[j])))
    assert max(i+j for i, j in cut) <= 3
    cut_value = sum(prob*bvalue(cut, q, w) for prob, (q, w) in zip(weights, atoms))
    assert cut_value < -F(9, 10)
    coefficient_norm = sum(abs(c) for ij, c in cut.items() if ij != (0, 0))
    certified_epsilon = -cut_value/(2*coefficient_norm)
    assert certified_epsilon > 0
    result = dict(status='PASS: scoped exact arithmetic checks; independent reviews pending',
                  frozen_inputs=len(manifest['files']), interpolation_coordinate_checks=interpolation_checks,
                  literal_source_markers=len(source_markers), ray_cone_boundary_cases=ray_cases+3,
                  power_Bernstein_coefficients=list(map(str, bern)), power_cap=str(CAP),
                  derivative_bounds={k: str(v) for k, v in derivative_bounds.items()},
                  moment_second_derivative_bound=534, normalized_cost_second_derivative_bound=13500,
                  open_rectangle=[list(map(str, qbox)), list(map(str, wbox))],
                  open_rectangle_power_bounds=list(map(str, power_box)), branches=branch_results,
                  baseline_weights=list(map(str, weights)), baseline_cut={f'{i},{j}': str(c) for (i, j), c in sorted(cut.items())},
                  baseline_cut_value=str(cut_value), baseline_coefficient_l1=str(coefficient_norm),
                  baseline_outer_epsilon_sufficient=str(certified_epsilon),
                  finite_test_limit='No completeness, priority, solver-performance, or independent-review claim.')
    (HERE/'certificate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ['status', 'frozen_inputs', 'literal_source_markers', 'ray_cone_boundary_cases', 'interpolation_coordinate_checks',
                                         'moment_second_derivative_bound', 'normalized_cost_second_derivative_bound']}, indent=2))


if __name__ == '__main__':
    main()
