"""One pinned sppb0pq LP; exact construction, standard library only.

No generic OSiL frontend. Unsupported structure aborts. Each emitted row is
an equality or <= inequality, with a raw/generated identity for replay.
"""
from collections import defaultdict
from fractions import Fraction as F
import hashlib
import importlib.util
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TOPIC = next(p for p in HERE.parents if (p / 'PROGRAM.md').is_file())
REPO = TOPIC.parent
RAW = REPO / 'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
DECODER = TOPIC / 'audit/native-structure-fit/check_structure.py'
RAW_SHA = '59c425121fcc924c77eda60e7f3b5f67b1f7f36ab533dd285f7e72099e9e0851'
DECODER_SHA = 'b7c330f25dbfaffbad37bc059cac54f5a4c4165c01cdc3502634dfcc56d844b9'
TARGET_Q = 114
TARGET_W = tuple(range(1118, 1124))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build():
    assert sha(RAW) == RAW_SHA and sha(DECODER) == DECODER_SHA
    spec = importlib.util.spec_from_file_location('sf_decoder', DECODER)
    sf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sf)
    xml = ET.parse(RAW).getroot().find(sf.NS + 'instanceData')
    assert all(F(r.get('constant', '0')) == 0 for r in xml.find(sf.NS + 'constraints'))
    d = sf.read(RAW)
    assert set(d['types']) == {'C'}
    assert all(lo <= hi for lo, hi in d['bounds'])
    # read() rejects nonlinear sections; path_definitions exhaustively checks
    # every quadratic row is exactly w-q*y=0 with one defining monomial.
    defs = sf.path_definitions(d)
    assert all(len(ds) == 1 for ds in defs.values())
    inputs = {v for ds in defs.values() for _, pair in ds for v in pair}
    pools, qpool = [], {}
    for i, r in enumerate(d['rows']):
        if not r['quad'] and r['lo'] == r['hi'] == '1' and set(r['lin']) <= inputs:
            assert r['lin'] and set(r['lin'].values()) == {F(1)}
            qs = sorted(r['lin'])
            for q in qs:
                assert q not in qpool
                qpool[q] = len(pools)
            pools.append({'simplex': i, 'q': qs})
    assert pools
    by_y, by_pool = defaultdict(dict), defaultdict(list)
    products, ypool = {}, {}
    for w, ds in sorted(defs.items()):
        rid, pair = ds[0]
        assert len(set(pair)) == 2
        qs = set(pair) & qpool.keys()
        assert len(qs) == 1
        q, = qs
        y, = set(pair) - qs
        assert q not in by_y[y]
        by_y[y][q] = w
        p = qpool[q]
        assert ypool.get(y, p) == p
        ypool[y] = p
        by_pool[p].append(w)
        products[w] = {'q': q, 'y': y, 'definition': rid}
    assert not (set(qpool) & set(by_y))
    assert not (set(defs) & inputs)
    assert set(qpool) <= inputs
    for y, qw in by_y.items():
        assert set(qw) == set(pools[ypool[y]]['q']), 'incomplete PQ column'
    for p, pool in enumerate(pools):
        ws = set(by_pool[p])
        caps = [(i, r) for i, r in enumerate(d['rows'])
                if not r['quad'] and set(r['lin']) == ws
                and set(r['lin'].values()) == {F(1)} and r['hi'] != 'INF']
        assert len(caps) == 1, 'pool capacity support not unique'
        rid, r = caps[0]
        pool.update(cap_row=rid, cap=F(r['hi']), paths=sorted(ws),
                    outlets=sorted(y for y in by_y if ypool[y] == p))
        assert pool['cap'] >= 0
        assert all(d['bounds'][q][0] >= 0 for q in pool['q'])
        # Completeness of every column + no duplicate (q,y) guarantees the
        # whole pool is the Cartesian product of its q and outlet lists.
        assert len(ws) == len(pool['q']) * len(pool['outlets'])
    assert qpool[TARGET_Q] == 0
    selected = pools[0]
    assert selected['cap_row'] == 35 and selected['cap'] == 191
    assert selected['q'] == [7, 27, 106, 114, 120, 157]
    assert selected['simplex'] == 787 and selected['outlets'] == list(range(269, 275))
    assert tuple(sorted(w for w, p in products.items() if p['q'] == TARGET_Q)) == TARGET_W
    rows = []

    def add(label, coefs, rhs, eq=False):
        c = defaultdict(F)
        for j, a in coefs:
            c[j] += a
        rows.append({'id': label, 'a': {j: a for j, a in c.items() if a},
                     'b': F(rhs), 'eq': eq})

    for i, r in enumerate(d['rows']):
        if r['quad']:
            continue
        lo = None if r['lo'] == '-INF' else F(r['lo'])
        hi = None if r['hi'] == 'INF' else F(r['hi'])
        if lo == hi and lo is not None:
            add(f'raw:{i}:eq', r['lin'].items(), hi, True)
        else:
            if hi is not None:
                add(f'raw:{i}:hi', r['lin'].items(), hi)
            if lo is not None:
                add(f'raw:{i}:lo', ((j, -a) for j, a in r['lin'].items()), -lo)
    for w, p in products.items():
        q, y = p['q'], p['y']
        lq, uq = d['bounds'][q]
        ly, uy = d['bounds'][y]
        add(f'mc:{w}:ll', [(w, -1), (q, ly), (y, lq)], lq * ly)
        add(f'mc:{w}:uu', [(w, -1), (q, uy), (y, uq)], uq * uy)
        add(f'mc:{w}:lu', [(w, 1), (q, uy * -1), (y, -lq)], -lq * uy)
        add(f'mc:{w}:ul', [(w, 1), (q, -ly), (y, -uq)], -uq * ly)
    for y, qw in sorted(by_y.items()):
        add(f'column:{y}', [(w, 1) for w in qw.values()] + [(y, -1)], 0, True)
    target = None
    for p, pool in enumerate(pools):
        for q in pool['q']:
            coefs = [(w, 1) for w in pool['paths'] if products[w]['q'] == q]
            coefs.append((q, -pool['cap']))
            if q == TARGET_Q:
                assert target is None
                target = {'id': f'rlt:{p}:{q}', 'a': dict(coefs), 'b': F(0), 'eq': False}
            else:
                add(f'rlt:{p}:{q}', coefs, 0)
    assert target is not None
    assert len({r['id'] for r in rows}) == len(rows)
    assert target['id'] not in {r['id'] for r in rows}
    return {'raw': d, 'rows': rows, 'products': products, 'pools': pools,
            'columns': by_y, 'target': target}


def evaluate(row, point):
    return sum((a * point[j] for j, a in row['a'].items()), F(0)) - row['b']


def projection_cut(m):
    """One selected ordinary eliminated-row cut, with exact row provenance."""
    pool = m['pools'][0]
    # q157 is the positive nontarget source in the retained numerical seed;
    # y272 is the unique smallest outlet upper bound in this pool.
    j, y = 157, 272
    assert j in pool['q'] and j != TARGET_Q
    assert y in pool['outlets']
    d = m['raw']['bounds'][y][1]
    assert d == 21 and all(d < m['raw']['bounds'][other][1]
                          for other in pool['outlets'] if other != y)
    wjs, = [w for w in pool['paths'] if m['products'][w]['q'] == j and m['products'][w]['y'] == y]
    assert wjs == 1420 and m['raw']['bounds'][j] == (F(0), F(1))
    assert m['raw']['bounds'][y][0] == 0
    coefs = {w: 1/pool['cap'] for w in pool['paths'] if m['products'][w]['q'] != j}
    coefs[wjs] = 1/d
    weights = [(f'rlt:0:{q}', 1/pool['cap']) for q in pool['q'] if q != j]
    weights += [(f'mc:{wjs}:lu', 1/d), (f"raw:{pool['simplex']}:eq", F(1))]
    # Verify the exact coefficient/RHS identity, including the omitted T.
    lookup = {r['id']: r for r in m['rows'] + [m['target']]}
    combined = defaultdict(F)
    rhs = F(0)
    for rid, weight in weights:
        r = lookup[rid]
        assert r['eq'] or weight >= 0
        for v,a in r['a'].items():
            combined[v] += weight*a
        rhs += weight*r['b']
    assert {v:a for v,a in combined.items() if a} == coefs and rhs == 1
    assert not (set(coefs) & {q for p in m['pools'] for q in p['q']})
    return {'id': 'projected:pool0:j157:y272', 'a': coefs, 'b': F(1), 'eq': False,
            'j': j, 'y': y, 'wjs': wjs, 'd': d, 'weights': weights}


def check(model, point):
    assert len(point) == len(model['raw']['bounds'])
    violations = []
    for j, (lo, hi) in enumerate(model['raw']['bounds']):
        if point[j] < lo or point[j] > hi:
            violations.append((f'box:{j}', str(point[j]), str(lo), str(hi)))
    for r in model['rows']:
        v = evaluate(r, point)
        if (r['eq'] and v != 0) or (not r['eq'] and v > 0):
            violations.append((r['id'], str(v)))
    return violations
