"""Reviewer A: independent elimination reference and frozen-object audit.

No candidate module or native/archive solver source is imported or executed.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import json
import math
import random
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def projection(rows, keep):
    """Fourier-Motzkin projection, independent of vertex enumeration."""
    n = len(rows[0][0])
    rr = [(tuple(map(Q, a)), Q(b)) for a, b in rows]
    for col in reversed(range(n)):
        if col == keep:
            continue
        pos, neg, zero = [], [], []
        for a, b in rr:
            t = a[col]
            rest = a[:col] + a[col + 1:]
            if t > 0:
                pos.append((tuple(x/t for x in rest), b/t))
            elif t < 0:
                neg.append((tuple(x/-t for x in rest), b/-t))
            else:
                zero.append((rest, b))
        rr = zero + [(tuple(x+y for x, y in zip(a, c)), b+d)
                     for a, b in pos for c, d in neg]
        rr = list(set(rr))
    low, high = None, None
    for a, b in rr:
        v = a[0]
        if v == 0:
            if b < 0:
                return None
        elif v > 0:
            high = b/v if high is None else min(high, b/v)
        else:
            low = b/v if low is None else max(low, b/v)
    if low is not None and high is not None and low > high:
        return None
    return low, high


def boxrows(box):
    rr = []
    for j, (l, u) in enumerate(box):
        a = tuple(Q(int(k == j)) for k in range(len(box)))
        rr += [(a, u), (tuple(-v for v in a), -l)]
    return rr


def square(l, u, cap):
    return [((2*l, -Q(1)), l*l), ((2*u, -Q(1)), u*u),
            ((-l-u, Q(1)), -l*u), ((-l-u, Q(1)), -l*u),
            ((Q(0), Q(1)), cap)]


def direct_lagrangian_max(rows, box, c, weights):
    # Maximize the aggregate affine function by enumerating box corners.
    # This deliberately avoids reproducing the residual-support summation.
    return max(sum(x*y for x, y in zip(c, p)) +
               sum(w*(b-sum(x*y for x, y in zip(a, p)))
                   for (a, b), w in zip(rows, weights))
               for p in product(*box))


def math_checks():
    rng = random.Random(940713)
    counts = Counter()
    for case in range(150):
        box = [(Q(-2), Q(3)), (Q(-3), Q(4))]
        # Arbitrary coupling, redundant and zero rows; may be infeasible.
        rows = [(tuple(Q(rng.randint(-3, 3), 2) for _ in range(2)),
                 Q(rng.randint(-4, 7), 3)) for _ in range(5)]
        rr = rows + boxrows(box)
        for j, sign in product(range(2), [-1, 1]):
            interval = projection(rr, j)
            if interval is None:
                counts['empty_reference_projections'] += 1
                continue
            c = tuple(Q(sign*int(k == j)) for k in range(2))
            weights = [Q(rng.randint(0, 5), 3) for _ in rows]
            upper = direct_lagrangian_max(rows, box, c, weights)
            exact_support = interval[1] if sign > 0 else -interval[0]
            assert exact_support <= upper
            counts['elimination_signed_support_checks'] += 1

    box = [(Q(0), Q(5, 4)), (Q(-4), Q(4))]
    rows = square(Q(0), Q(5, 4), Q(1))
    assert projection(rows + boxrows(box), 0)[1] == Q(41, 40)
    assert direct_lagrangian_max(rows, box, (1, 0), [0, Q(1, 4), 0, 0, Q(1, 4)]) == Q(71, 64)
    p = (Q(1), Q(1))
    assert all(sum(x*y for x, y in zip(a, p)) <= b for a, b in rows)
    fixed_x = [((Q(1), Q(0)), Q(1)), ((-Q(1), Q(0)), -Q(1))]
    assert projection(rows + boxrows(box) + fixed_x, 1) == (Q(15, 16), Q(1))
    assert projection(rows + boxrows(box) + fixed_x + [((Q(0), Q(1)), Q(1, 2))], 1) is None
    counts['square_support_and_repair_boundaries'] = 4
    # Degenerate reference problems: point, line, infeasible and singleton box.
    assert projection([((1, 0), 1), ((-1, 0), -1), ((0, 1), 2), ((0, -1), -2)], 0) == (1, 1)
    assert projection([((1, 1), 0), ((-1, -1), 0)] + boxrows([(Q(-1), Q(1))]*2), 0) == (-1, 1)
    assert projection([((1, 0), 0), ((-1, 0), -1)] + boxrows([(Q(-2), Q(2))]*2), 0) is None
    assert projection(boxrows([(Q(2), Q(2)), (Q(-1), Q(3))]), 0) == (2, 2)
    counts['degenerate_projection_cases'] = 4

    # Pointwise facet domination is independent of stationarity and support algebra.
    for square_alias in [False, True]:
        for case in range(100):
            old = [(Q(-3), Q(5)), (Q(-2), Q(4))]
            new = [(Q(rng.randint(-3, 0)), Q(rng.randint(0, 5))),
                   (Q(rng.randint(-2, 0)), Q(rng.randint(0, 4)))]
            if square_alias:
                old[1], new[1] = old[0], new[0]
            for aend, bend in product([0, 1], repeat=2):
                s = 1 if aend == bend else -1
                alpha, beta = old[0][aend], old[1][bend]
                aa, bb = new[0][aend], new[1][bend]
                gain = abs((aa-alpha)*(bb-beta))
                pts = [(x, x) for x in new[0]] if square_alias else product(*new)
                slacks = [s*(alpha*beta-aa*bb-(beta-bb)*x-(alpha-aa)*y) for x, y in pts]
                assert min(slacks) >= gain
                if square_alias and s == -1:
                    d, e = new[0][0]-old[0][0], old[0][1]-new[0][1]
                    v = new[0][1]-new[0][0]
                    assert min(slacks) == d*e + v*min(d, e)
                counts['pointwise_facet_checks'] += 1

    # A positive scaling must transform multipliers; permutation preserves maxima.
    weights = [Q(0), Q(1, 4), Q(0), Q(0), Q(1, 4)]
    scales = [Q(3), Q(2, 7), Q(5), Q(3, 2), Q(13)]
    scaled = [(tuple(v*t for v in a), b*t) for (a, b), t in zip(rows, scales)]
    D = direct_lagrangian_max(rows, box, (1, 0), weights)
    assert direct_lagrangian_max(scaled, box, (1, 0), [w/t for w, t in zip(weights, scales)]) == D
    assert direct_lagrangian_max([(a[::-1], b) for a, b in rows], box[::-1], (0, 1), weights) == D
    counts['scaling_and_permutation_checks'] = 2

    # Directed export includes subnormal underflow and negative values.
    for val in [Q(1, 10), -Q(1, 10), Q(1, 2**1075), -Q(1, 2**1075), Q(2**100+1), Q(0)]:
        up = float(val)
        if Q(up) < val:
            up = math.nextafter(up, math.inf)
        down = -float(-val)
        if Q(down) > val:
            down = math.nextafter(down, -math.inf)
        assert Q(down) <= val <= Q(up)
        counts['directed_export_checks'] += 1
    return dict(counts)


def source_checks():
    inv = json.loads((ROOT/'input-inventory.json').read_text())
    checked = []
    for f in inv['files']:
        if f.get('authority') != 'immutable Git object':
            continue
        rel = '/'.join(Path(f['path']).parts[2:])
        obj = f"{f['commit']}:{rel}"
        data = subprocess.check_output(['git', '-C', f['repository'], 'show', obj])
        blob = subprocess.check_output(['git', '-C', f['repository'], 'rev-parse', obj], text=True).strip()
        assert data == (ROOT/f['path']).read_bytes()
        assert blob == f['blob']
        checked.append({'path': f['path'], 'commit': f['commit'], 'blob': blob})
    return checked


def archive_checks():
    root = ROOT/'inputs/notes/research-20261003-adaptive-obbt/experiments'
    run = root/'runs/campaign-01'
    hashes = json.loads((run/'artifact_hashes.json').read_text())
    for name, digest in hashes.items():
        assert sha(run/name) == digest
    assert len(hashes) == 246
    content = {r['path']: r for r in json.loads((ROOT/'content-manifest.json').read_text())['files']}
    assert all(str((run/name).relative_to(ROOT)) in content for name in hashes)
    c = json.loads((run/'campaign.json').read_text())
    # Logs begin at presolving; installed version is campaign metadata, not
    # an executable identity or a version banner authenticated in every log.
    assert c['scip'] == '10.0.2' and c['pyscipopt'] == '6.2.1'
    m = json.loads((root/'frozen/manifest.json').read_text())
    assert sha(root/'frozen/manifest.json') == c['manifest_sha256']
    for name, digest in c['source_sha256'].items():
        assert sha(run/'source'/name) == digest
    models = {r['name']: r for r in m['models']}
    scheduled = {t['key']: t for t in c['tasks']}
    assert len(scheduled) == 120
    counts = defaultdict(Counter)
    events = defaultdict(Counter)
    seen = set()
    for f in sorted((run/'raw').glob('*.json')):
        raw = json.loads(f.read_text())
        t = raw['task']; key = t['key']; out = raw['outcome']; arm = t['arm']
        assert key not in seen
        seen.add(key)
        assert all(t[k] == v for k, v in scheduled[key].items())
        assert sha(root/'frozen'/t['model']) == t['model_sha256']
        assert t.get('source_sha256') == models[t['name']].get('source_sha256')
        log = (run/'logs'/f'{key}.log').read_text()
        assert 'SCIP Status' in log
        assert raw['process_complete'] and raw['process_exitcode'] == 0 and not raw['hard_timeout']
        assert out['name'] == t['name'] and out['policy'] == arm and out['seed'] == t['seed']
        counts[arm]['records'] += 1
        counts[arm]['solved'] += int(out['status'] == 'optimal' and raw['validation']['valid'])
        counts[arm]['no_incumbent'] += int(out['solution'] is None)
        counts[arm]['process_seconds'] += raw['process_wall_seconds']
        counts[arm]['par2_total'] += raw['process_wall_seconds'] if out['status'] == 'optimal' and raw['validation']['valid'] else 20
        for k in ['lp_calls', 'calls', 'lp_failures', 'screened', 'time', 'unsupported', 'tightened']:
            counts[arm][k] += out['obbt'][k]
        counts[arm]['stored_exceptions'] += len(out['obbt']['errors'])
        for ev in out['obbt']['events']:
            events[arm][ev['stop']] += 1
    assert seen == set(scheduled)
    assert counts['fixed']['lp_calls'] == 2172 and counts['adaptive']['lp_calls'] == 1719
    assert counts['fixed']['lp_failures'] == 4 and counts['adaptive']['lp_failures'] == 26
    assert all(v['solved'] == 14 and v['no_incumbent'] == 1 for v in counts.values())
    return {'archive_hashes': len(hashes), 'all_directly_bound': True, 'raw_log_model_bindings': len(seen),
            'counts': {k: dict(v) for k, v in counts.items()}, 'event_stops': {k: dict(v) for k, v in events.items()}}


if __name__ == '__main__':
    result = {'math': math_checks(), 'git_objects': source_checks(), 'archive': archive_checks()}
    (OUT/'independent-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
