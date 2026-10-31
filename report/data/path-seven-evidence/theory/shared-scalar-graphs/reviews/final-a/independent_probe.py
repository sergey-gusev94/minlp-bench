"""Reviewer A's exact checks. Reads sealed inputs; writes only final-a."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import ast
import hashlib
import json
import random
import runpy

R = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
manifest = json.loads((R / 'content-manifest.json').read_text())
digest = sha(R / 'content-manifest.json')
assert digest == '5ac59b2fb2b30545b95175214c7c3cc4aa8e4aabfa0cd496b77e5e78212ee7ea'
for rel, value in manifest['files'].items():
    assert sha(R / rel) == value, rel
ns = runpy.run_path(str(R / 'check.py'))
oldpath = R / 'inputs/notes/research-20261026-joint-convexification/directions/global-scout/check.py'
old = runpy.run_path(str(oldpath))
rng = random.Random(309430)


def stack_envelope(a, b, m, qs, ws):
    lines = [(Q(0), Q(0)), (m, Q(1))]
    for q, w in zip(qs, ws):
        lines.extend([(w, q), (m-w, 1-q)])
    unique = {}
    for u, v in lines:
        unique[v] = max(unique.get(v, u), u)
    stack = []
    for v, u in sorted(unique.items(), reverse=True):
        start = None
        while stack:
            pu, pv, ps = stack[-1]
            start = (pu-u)/(pv-v)
            if ps is None or start > ps:
                break
            stack.pop()
        stack.append((u, v, start if stack else None))
    pieces = []
    for i, (u, v, start) in enumerate(stack):
        lo = a if start is None else max(a, start)
        hi = b if i+1 == len(stack) else min(b, stack[i+1][2])
        if lo < hi:
            pieces.append((lo, hi, u, v))
    atoms = []
    previous = Q(1)
    for lo, hi, u, v in pieces:
        if previous != v:
            atoms.append((lo, previous-v))
        previous = v
    if previous:
        atoms.append((b, previous))
    return atoms, pieces


def frozen_rhs(family, z, a, b, values, chosen):
    m, *tail = values
    n = len(tail)//2
    qs, ws = tail[:n], tail[n:]
    lines = [(Q(0), Q(0)), (m, Q(1))]
    for q, w in zip(qs, ws):
        lines.extend([(w, q), (m-w, 1-q)])
    if family == 'A':
        value = (2*z+a)*m-z*z-2*a*z
        left, right, c0, c1 = z, b, Q(2), -2*a*z*z
    else:
        value = -a*a+b*z*z/a+(-2*a-b*z*z/a**2)*(m-a)
        left, right, c0, c1 = a, z, -Q(2), 2*b*z*z
    for lo, hi, index in chosen:
        lo, hi = max(lo, left), min(hi, right)
        if lo >= hi:
            continue
        u, v = lines[index]
        ordinary = u*(hi-lo)-v*(hi**2-lo**2)/2
        inverse = u*(lo**-2-hi**-2)/2-v*(lo**-1-hi**-1)
        value += c0*ordinary+c1*inverse
    return value


# Cubic verifier checked against known rational factorizations. Between roots,
# every factor's sign is constant, so test signs are an independent exact oracle.
factored_cubics = 0
for trial in range(2400):
    a = Q(rng.randrange(-20, 10), 7)
    b = a+Q(rng.randrange(1, 25), 7)
    roots = [Q(rng.randrange(-30, 31), 7) for _ in range(trial % 4)]
    if trial % 9 == 0 and roots:
        roots[0] = a
    if trial % 11 == 0 and len(roots) > 1:
        roots[1] = roots[0]
    p = [Q((-1)**trial * rng.randrange(1, 10), rng.randrange(1, 10))]
    for root in roots:
        nxt = [Q(0)]*(len(p)+1)
        for i, c in enumerate(p):
            nxt[i] -= root*c
            nxt[i+1] += c
        p = nxt
    p += [Q(0)]*(4-len(p))
    evalp = lambda x: sum(c*x**i for i, c in enumerate(p))
    knots = sorted({a, b, *(x for x in roots if a <= x <= b)})
    probes = knots+[(l+h)/2 for l, h in zip(knots, knots[1:])]
    expected = all(evalp(x) >= 0 for x in probes)
    assert ns['cubic_nonnegative'](p, a, b) == expected, (p, a, b)
    factored_cubics += 1

# Every small symmetric matrix: independent PSD criterion and negative-vector
# validity. This includes all signs, rank-one boundaries and zero pivots.
matrix_cases = 0
for h, k, l in product(range(-5, 6), repeat=3):
    q = ns['negative_direction']((h, k, l))
    expected = h >= 0 and l >= 0 and h*l >= k*k
    assert (q is None) == expected
    if q is not None:
        assert h*q[0]**2+2*k*q[0]*q[1]+l*q[1]**2 < 0
    matrix_cases += 1

# Independent stack construction, direct prefix-free support minima and exact
# validity of complete exported star affine rows, over every leaf endpoint.
star_cases = affine_rows = binary_slice_certificates = 0
intervals = [(Q(1), Q(3)), (Q(1, 10), Q(1, 5)), (Q(5), Q(6)), (Q(2), Q(201, 100))]
for trial in range(80):
    a, b = intervals[trial % len(intervals)]
    n = trial % 5
    xs = [a+(b-a)*Q(rng.randrange(9), 8) for _ in range(4)]
    raw = [rng.randrange(1, 8) for _ in xs]
    ps = [Q(v, sum(raw)) for v in raw]
    ys = [[Q(rng.randrange(5), 4) for _ in range(n)] for _ in xs]
    if n and trial % 7 == 0:
        for row in ys:
            row[0] = Q(trial % 2)
    if n > 1 and trial % 3 == 0:
        for row in ys:
            row[1] = 1-row[0]
    m = sum(p*x for p, x in zip(ps, xs))
    qs = [sum(p*y[j] for p, y in zip(ps, ys)) for j in range(n)]
    ws = [sum(p*x*y[j] for p, x, y in zip(ps, xs, ys)) for j in range(n)]
    atoms, pieces = stack_envelope(a, b, m, qs, ws)
    ref_atoms, ref_pieces = old['call_law'](a, b, m, qs, ws)
    assert atoms == ref_atoms and pieces == ref_pieces
    assert len(atoms) <= n+1
    lines = [(Q(0), Q(0)), (m, Q(1))]
    for q, w in zip(qs, ws):
        lines.extend([(w, q), (m-w, 1-q)])
    chosen = [(lo, hi, lines.index((u, v))) for lo, hi, u, v in pieces]
    values = [m, *qs, *ws]
    for family, z in product(('A', 'B'), (a, (2*a+b)/3, b)):
        zero = [Q(0)]*len(values)
        constant = frozen_rhs(family, z, a, b, zero, chosen)
        coeffs = []
        for i in range(len(values)):
            basis = zero.copy(); basis[i] = Q(1)
            coeffs.append(frozen_rhs(family, z, a, b, basis, chosen)-constant)
        psi = old['psi_a'] if family == 'A' else old['psi_b']
        bound = sum(p*psi(x, z, a if family == 'A' else b) for x, p in atoms)
        assert constant+sum(c*v for c, v in zip(coeffs, values)) == bound
        # Multiply by x>0: each fixed binary leaf slice becomes a cubic.
        for bits in product((Q(0), Q(1)), repeat=n):
            alpha = coeffs[0]+sum(coeffs[1+n+j]*bits[j] for j in range(n))
            beta = constant+sum(coeffs[1+j]*bits[j] for j in range(n))
            polynomial = [-a*z*z, -beta, -alpha, Q(1)] if family == 'A' else [b*z*z, -beta, -alpha, -Q(1)]
            assert ns['cubic_nonnegative'](polynomial, a, b)
            binary_slice_certificates += 1
        affine_rows += 1
    star_cases += 1

# Constant-depth cubic localizers on translated, negative and narrow intervals.
cubic_mixtures = cubic_rejections = 0
for trial in range(240):
    a = Q(rng.randrange(-30, 10), 7)
    b = a+Q(rng.randrange(1, 24), 7)
    xs = [a+(b-a)*Q(rng.randrange(9), 8) for _ in range(3)]
    raw = [rng.randrange(1, 8) for _ in xs]; ps = [Q(v, sum(raw)) for v in raw]
    moments = [sum(p*x**k for p, x in zip(ps, xs)) for k in (1, 2, 3)]
    assert ns['moment3_separator'](a, b, *moments) is None
    for direction in (-1, 1):
        mm, vv, tt = moments
        # Larger than the maximum absolute third moment and hence impossible.
        tt += direction*(1+2*max(abs(a), abs(b))**3)
        cut = ns['moment3_separator'](a, b, mm, vv, tt)
        assert cut is not None
        assert ns['cubic_nonnegative'](cut, a, b)
        cubic_rejections += 1
    cubic_mixtures += 1

# Final-byte publication: exact endpoint maximization proves compensation on
# the full boxes, including subnormal coefficient conversion and negative RHS.
export_cases = 0
for trial in range(100):
    c = [Q(rng.randrange(-10, 11), rng.randrange(1, 20)) for _ in range(3)]
    if trial == 0:
        c[0] = Q(1, 2**1080)
    boxes = [(Q(-5), Q(3)), (Q(-4), Q(-1)), (Q(2), Q(7))]
    rhs = Q(rng.randrange(-9, 10), 13)
    C, B = ns['export_leq'](c, rhs, boxes)
    for vertex in product(*boxes):
        assert sum((cc-rr)*x for cc, rr, x in zip(C, c, vertex)) <= B-rhs
    export_cases += 1

# Original source equality authority, independently cross-checked against raw
# NL prefix-power records, linear J records and equality row bounds for water.
obs = json.loads((R/'evidence/discopt-observation.json').read_text())
carriers = json.loads((R/'evidence/original-carriers.json').read_text())
raw_nl_pairs = 0
for case, mapped in zip(obs['cases'], carriers):
    source = json.loads((R/'evidence'/(case['name']+'-source.json')).read_text())
    assert len(source['domains']) == case['nvar']
    assert len(source['rows']) == case['ncon']
    assert [row['source'] for row in source['rows']] == list(range(case['ncon']))
    if not case['name'].startswith('waterno2_'):
        continue
    lines = (R/'inputs/nl'/(case['name']+'.nl')).read_text().splitlines()
    positions = {line: i for i, line in enumerate(lines) if line.startswith(('C', 'J'))}
    ri = lines.index('r'); bounds = lines[ri+1:ri+1+case['ncon']]
    for x, powers in mapped['explicit_equality_pairs'].items():
        for power, record in powers.items():
            row, carrier = record['row'], record['carrier']
            ci = positions['C'+str(row)]
            assert lines[ci+1:ci+4] == ['o5', 'v'+x, 'n'+power]
            ji = positions['J'+str(row)+' 2']
            assert set(lines[ji+1:ji+3]) == {x+' 0', str(carrier)+' -1'}
            assert bounds[row] == '4 0'
        raw_nl_pairs += 1

for rel, value in manifest['files'].items():
    assert sha(R/rel) == value, rel
result = dict(status='PASS', content_manifest_sha256=digest,
              factored_cubic_truth_cases=factored_cubics,
              exhaustive_symmetric_matrices=matrix_cases,
              stack_star_cases=star_cases, full_affine_rows=affine_rows,
              exact_binary_slice_cubic_certificates=binary_slice_certificates,
              translated_cubic_mixtures=cubic_mixtures,
              translated_cubic_negative_cases=cubic_rejections,
              exact_export_box_cases=export_cases,
              raw_nl_original_graph_pairs=raw_nl_pairs,
              sealed_content_unchanged=True)
(OUT/'independent-results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
