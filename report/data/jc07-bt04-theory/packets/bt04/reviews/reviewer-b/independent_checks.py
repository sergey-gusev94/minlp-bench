"""Reviewer B checks: no solver, antecedent execution, or packet mutation."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import importlib.util
import hashlib
import json
import random
import re
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
spec = importlib.util.spec_from_file_location('bt04_checked', BASE / 'check_exact.py')
bt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bt)
out = {}

# An independent integral enumeration is complete for these integral network
# fixtures: the bounded node-arc incidence system is totally unimodular.
rng = random.Random(8472)
topologies = [[(0, 0)], [(0, 0), (0, 1)],
              [(0, 0), (1, 0), (1, 1), (2, 1)],
              [(0, 0), (0, 1), (1, 2)], []]
counts = defaultdict(int)
for trial in range(400):
    edges = topologies[trial % len(topologies)]
    ints = []
    for e in edges:
        lo = rng.randrange(-2, 3)
        ints.append((lo, lo + rng.randrange(3)))
    M = {p: F(rng.randrange(-3, 4)) for p in {p for p, t in edges} | {4}}
    R = {}
    for t in {t for p, t in edges} | {5}:
        lo = rng.randrange(-3, 4)
        R[t] = (F(lo), F(lo + rng.randrange(4)))
    # Valid finite input rows; fixtures intentionally include global failures.
    feasible = [tuple(map(F, vs)) for vs in product(*(range(l, h+1) for l, h in ints))
                if all(sum(v for v, (q, t) in zip(vs, edges) if q == p) == m for p, m in M.items())
                and all(l <= sum(v for v, (p, q) in zip(vs, edges) if q == t) <= h
                        for t, (l, h) in R.items())]
    # Force half the cases to have feasible base (including isolated factors).
    if trial % 2 == 0:
        anchor = [F(rng.randrange(l, h+1)) for l, h in ints]
        M = {p: sum((v for v, (q, t) in zip(anchor, edges) if q == p), F(0)) for p in M}
        R = {t: (sum((v for v, (p, q) in zip(anchor, edges) if q == t), F(0)) - 1,
                 sum((v for v, (p, q) in zip(anchor, edges) if q == t), F(0)) + 1) for t in R}
        feasible = [tuple(map(F, vs)) for vs in product(*(range(l, h+1) for l, h in ints))
                    if all(sum(v for v, (q, t) in zip(vs, edges) if q == p) == m for p, m in M.items())
                    and all(l <= sum(v for v, (p, q) in zip(vs, edges) if q == t) <= h
                            for t, (l, h) in R.items())]
    I = [tuple(map(F, x)) for x in ints]
    targets = [F(rng.randrange(-3, 4)) for _ in edges]
    base, ff, cf, P = bt.flags(edges, I, M, R, targets)
    assert base == bool(feasible)
    assert (bt.repair(edges, I, M, R) is not None) == bool(feasible)
    counts['feasible_bases' if base else 'infeasible_bases'] += 1
    for i, g in enumerate(targets):
        matching = [vs for vs in feasible if vs[i] == g]
        assert ff[i] == bool(matching)
        got = bt.repair(edges, I, M, R, {i: g})
        assert (got is not None) == bool(matching)
        if got is not None:
            assert tuple(got) in matching
        if base:
            assert P[i] == (min(vs[i] for vs in feasible), max(vs[i] for vs in feasible))
        counts['flow_flags'] += 1
    for p in M:
        forced = {i: targets[i] for i, (q, t) in enumerate(edges) if p == q}
        matching = [vs for vs in feasible if all(vs[i] == g for i, g in forced.items())]
        assert cf[p] == bool(matching)
        got = bt.repair(edges, I, M, R, forced)
        assert (got is not None) == bool(matching)
        if got is not None:
            assert tuple(got) in matching
        counts['star_flags'] += 1
out['integral_enumeration'] = dict(counts)

# Check the signed cut inequality directly over every vertex subset, using
# neither the author's max-flow reduction nor tree messages for the reference.
counts = defaultdict(int)
for trial in range(200):
    ends = [(0, 1), (1, 2), (2, 0), (0, 1)]
    arcs = []
    for u, v in ends:
        l = rng.randrange(-2, 3)
        arcs.append((u, v, F(l), F(l + rng.randrange(3))))
    feasible = []
    for vs in product(*(range(int(l), int(h)+1) for u, v, l, h in arcs)):
        if all(sum(x for x, (u, v, l, h) in zip(vs, arcs) if v == k) ==
               sum(x for x, (u, v, l, h) in zip(vs, arcs) if u == k) for k in range(3)):
            feasible.append(vs)
    badcuts = []
    for bits in product([False, True], repeat=3):
        S = {i for i, b in enumerate(bits) if b}
        deficit = sum(l for u, v, l, h in arcs if u in S and v not in S) - sum(h for u, v, l, h in arcs if u not in S and v in S)
        if deficit > 0:
            badcuts.append((S, deficit))
    vals, failure = bt.circulation(arcs)
    assert bool(feasible) == (not badcuts) == (vals is not None)
    if vals is not None:
        assert tuple(vals) in feasible
    else:
        assert F(failure['cut_deficit']) in [v for S, v in badcuts]
    counts['signed_parallel_networks'] += 1
    counts['feasible' if feasible else 'infeasible'] += 1
out['signed_cut_enumeration'] = dict(counts)

# Independently parse the complete small official text NL file. This is a
# literal bounded grammar audit, not the baseline reader or a general parser.
perm = list(range(20, 44)) + list(range(20)) + list(range(44, 53))
lines = [l.split('#')[0].strip() for l in (BASE/'inputs/official/genpooling_lee2.nl').read_text().splitlines()]
assert list(map(int, lines[1].split())) == [53, 92, 1, 0, 16]
pos = 10
def get():
    global pos
    v = lines[pos]
    pos += 1
    return v
def add(a, b):
    z = defaultdict(F, a)
    for k, v in b.items(): z[k] += v
    return {k:v for k,v in z.items() if v}
def expr():
    token = get()
    if token.startswith('n'):
        v = F(float(token[1:]))
        return {(): v} if v else {}
    if token.startswith('v'):
        return {(perm[int(token[1:])],): F(1)}
    if token == 'o16':
        return {k: -v for k, v in expr().items()}
    if token == 'o2':
        a, b = expr(), expr()
        z = defaultdict(F)
        for k, v in a.items():
            for j, w in b.items(): z[tuple(sorted(k+j))] += v*w
        return {k:v for k,v in z.items() if v}
    assert token == 'o54', token
    n = int(get()); z = {}
    for _ in range(n): z = add(z, expr())
    return z
assert get() == 'b'
domains = []
for i in range(53):
    kind, lo, hi = get().split(); assert kind == '0'
    domains.append((F(float(lo)), F(float(hi))))
x = get(); assert x.startswith('x')
for _ in range(int(x[1:])): get()
assert get() == 'r'
sides = [get().split() for _ in range(92)]
polys = {}
for i in range(92):
    assert get() == 'C'+str(i)
    polys[i] = expr()
assert get() == 'O0 0'
objective = expr()
k = get(); assert k == 'k52'
for _ in range(52): get()
for i in range(92):
    h = get().split(); assert h[0] == 'J'+str(i)
    for _ in range(int(h[1])):
        j, v = get().split()
        polys[i] = add(polys[i], {(perm[int(j)],): F(float(v))})
g = get().split(); assert g == ['G0', '41']
for _ in range(41):
    j, v = get().split(); objective = add(objective, {(perm[int(j)],): F(float(v))})
assert pos == len(lines)
audit = json.loads((BASE/'source-audit.json').read_text())
for r in audit['rows']:
    i = r['nl_row']; typ, rhs = sides[i]
    p = add(polys[i], {(): -F(float(rhs))})
    saved = {tuple(t['monomial']):F(t['coefficient']) for t in r['polynomial_minus_rhs'] if F(t['coefficient'])}
    assert p == saved, (i, p, saved)
    assert r['sense'] == ('==' if typ == '4' else '<=')
for d in audit['domains']:
    i = d['nl_column']
    assert d['retained_column'] == perm[i]
    assert domains[i] == (F(d['lo']), F(d['hi']))
    assert d['type'] == ('binary' if i >= 44 else 'continuous')
assert objective == {tuple(t['monomial']):F(t['coefficient']) for t in audit['objective']}

# A separate direct OSiL read checks every saved row against its retained
# counterpart, all domains/types, the whole objective, and all sign pairs.
root = ET.parse(BASE/'inputs/retained/genpooling_lee2.osil').getroot()
ns = {'o':'os.optimizationservices.org'}
data = root.find('o:instanceData', ns)
vs = data.find('o:variables', ns); cs = data.find('o:constraints', ns)
rp = [defaultdict(F) for _ in cs]
def expanded(e):
    return [F(t.text)+i*F(t.get('incr','0')) for t in e for i in range(int(t.get('mult','1')))]
lc = data.find('o:linearConstraintCoefficients',ns)
starts = list(map(int,expanded(lc.find('o:start',ns))))
ids = list(map(int,expanded(lc.find('o:colIdx',ns))))
values = expanded(lc.find('o:value',ns))
assert len(starts) == 93 and starts[-1] == len(ids) == len(values)
for i in range(92):
    for q in range(starts[i],starts[i+1]): rp[i][(ids[q],)] += F(float(values[q]))
for t in data.find('o:quadraticCoefficients',ns):
    rp[int(t.get('idx'))][tuple(sorted((int(t.get('idxOne')),int(t.get('idxTwo')))))] += F(float(t.get('coef','1')))
def canon(p, sense):
    p = {k:v for k,v in p.items() if v}
    if sense == '>=': p = {k:-v for k,v in p.items()}; sense = '<='
    if sense == '==' and p and p[min(p)]<0: p = {k:-v for k,v in p.items()}
    return sense, p
for r in audit['rows']:
    j = r['retained_row']; lo, hi = cs[j].get('lb','-INF'),cs[j].get('ub','INF')
    sense = '==' if lo == hi else '<=' if lo == '-INF' else '>='
    side = hi if sense == '<=' else lo
    q = add(rp[j], {():-F(float(side))})
    p = {tuple(t['monomial']):F(t['coefficient']) for t in r['polynomial_minus_rhs']}
    assert canon(p,r['sense']) == canon(q,sense)
for i,v in enumerate(vs):
    d = next(d for d in audit['domains'] if d['retained_column']==i)
    assert (F(float(v.get('lb','0'))),F(float(v.get('ub','1' if v.get('type')=='B' else 'inf')))) == (F(d['lo']),F(d['hi']))
    assert (v.get('type','C')=='B') == (d['type']=='binary')
obj = data.find('o:objectives',ns)[0]
assert obj.get('maxOrMin')=='min' and F(obj.get('constant','0'))==0
assert {(int(t.get('idx')),):F(float(t.text)) for t in obj} == objective
for j in range(22,31):
    assert dict(rp[j]) == {k:-v for k,v in rp[j+9].items()}
assert len({r['retained_row'] for r in audit['rows']})==92
assert sum(not any(len(k)==2 for k in p) for p in rp)==62
assert len({k for p in rp for k in p if len(k)==2})==36
out['independent_source_parse']={'NL_rows':92,'OSiL_rows':92,'domains':53,'objective_entries':len(objective),'terminal_sign_pairs':9,'original_only_rows':62,'shared_products':36,'mapping_bijection':True}

archive=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip')
assert hashlib.sha256(archive.read_bytes()).hexdigest()==audit['pinned_archive_sha256']
with zipfile.ZipFile(archive) as z:
    assert z.read(audit['archive_member'])==(BASE/'inputs/official/genpooling_lee2.nl').read_bytes()
assert len(list((archive.parent/'nl').glob('*.nl')))==1609
assert 'genpooling_lee2' in (BASE/'inputs/harness/sets/full.txt').read_text().splitlines()

# Complete text exports are diagnostic only; independently inventory all rows
# and columns without construing their decimal values as an admitted LP state.
lp=(BASE/'observations/scip-current.lp').read_text()
rows=re.findall(r'^ C(\d+)\s*:',lp,re.M)
cols=set(re.findall(r'\bx(\d+)\b',lp))
assert rows==list(map(str,range(154))) and cols==set(map(str,range(119)))
cip=(BASE/'observations/scip-transformed.cip').read_text()
assert 'Offset           : -7892.1' in cip
out['diagnostic_exports']={'all_LP_rows':len(rows),'indexed_LP_columns':len(cols),'CIP_offset': '-7892.1','live_binary64_admitted':False}
(HERE/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
