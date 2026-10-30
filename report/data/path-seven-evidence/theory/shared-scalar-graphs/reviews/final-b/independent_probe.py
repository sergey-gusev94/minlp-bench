"""Reviewer B's independent small exact probes. Writes only beside this script."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import ast
import hashlib
import json
import random
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
K = runpy.run_path(str(ROOT / 'check.py'))
rng = random.Random(110430)


def law(a, b, mean, qs, ws):
    # Form slope/intercept pairs and retain original line labels.
    lines = [(Q(0), Q(0), ('zero',)), (-Q(1), mean, ('mean',))]
    for j, (q, w) in enumerate(zip(qs, ws)):
        lines += [(-q, w, ('selected', j)), (q-1, mean-w, ('complement', j))]
    by_slope = {}
    for slope, intercept, label in lines:
        if slope not in by_slope or by_slope[slope][0] < intercept:
            by_slope[slope] = (intercept, label)
    stack = []
    for slope, (intercept, label) in sorted(by_slope.items()):
        start = None
        while stack:
            os, oi, ol, ot = stack[-1]
            start = (oi-intercept)/(slope-os)
            if ot is None or start > ot:
                break
            stack.pop()
        stack.append((slope, intercept, label, start if stack else None))
    pieces = []
    for i, (s, c, label, lo) in enumerate(stack):
        hi = stack[i+1][3] if i+1 < len(stack) else None
        lo, hi = max(a, lo) if lo is not None else a, min(b, hi) if hi is not None else b
        if lo < hi:
            pieces.append((lo, hi, s, c, label))
    atoms = []
    previous = -Q(1)
    for lo, hi, slope, intercept, label in pieces:
        if slope > previous:
            atoms.append((lo, slope-previous))
        previous = slope
    if previous < 0:
        atoms.append((b, -previous))
    assert sum(p for x, p in atoms) == 1
    assert sum(p*x for x, p in atoms) == mean
    assert len(atoms) <= len(qs)+1
    knots = {a, b}
    for s, c, _ in lines:
        for ss, cc, _ in lines:
            if s != ss and a <= (cc-c)/(s-ss) <= b:
                knots.add((cc-c)/(s-ss))
    for x in knots:
        assert sum(p*max(Q(0), r-x) for r, p in atoms) == max(s*x+c for s, c, _ in lines)
    return atoms, pieces


def integral(side, z, a, b, mean, qs, ws, pieces):
    if side == 0:
        out = (2*z+a)*mean-z*z-2*a*z
        left, right, ordinary, inverse = z, b, Q(2), -2*a*z*z
    else:
        out = -a*a+b*z*z/a+(-2*a-b*z*z/a**2)*(mean-a)
        left, right, ordinary, inverse = a, z, -Q(2), 2*b*z*z
    for lo, hi, slope, intercept, label in pieces:
        lo, hi = max(lo, left), min(hi, right)
        if lo >= hi:
            continue
        if label[0] == 'zero':
            U, V = Q(0), Q(0)
        elif label[0] == 'mean':
            U, V = mean, Q(1)
        elif label[0] == 'selected':
            j = label[1]; U, V = ws[j], qs[j]
        else:
            j = label[1]; U, V = mean-ws[j], 1-qs[j]
        out += ordinary*(U*(hi-lo)-V*(hi**2-lo**2)/2)
        out += inverse*(U*(lo**-2-hi**-2)/2-V*(lo**-1-hi**-1))
    return out


star_laws = star_contact = star_vertex_checks = 0
for trial in range(72):
    a, b = [(Q(1),Q(3)),(Q(1,100),Q(3,100)),(Q(11,10),Q(111,100)),(Q(7),Q(11))][trial % 4]
    n = trial % 5
    xs = [a+(b-a)*Q(rng.randrange(9),8) for _ in range(4)]
    raw = [rng.randrange(1,9) for _ in range(4)]
    masses = [Q(w,sum(raw)) for w in raw]
    ys = [[Q(rng.randrange(5),4) for _ in range(n)] for x in xs]
    if trial % 9 == 0:
        xs = [a]*4
    if n and trial % 6 == 0:
        for y in ys:
            y[0] = Q(0)
    if n > 1 and trial % 7 == 0:
        for y in ys:
            y[1] = 1-y[0]
    mean = sum(p*x for p,x in zip(masses,xs))
    qs = [sum(p*y[j] for p,y in zip(masses,ys)) for j in range(n)]
    ws = [sum(p*x*y[j] for p,x,y in zip(masses,xs,ys)) for j in range(n)]
    atoms, pieces = law(a,b,mean,qs,ws)
    star_laws += 1
    for side in range(2):
        z = a+(b-a)*Q(rng.randrange(11),10)
        def psi(x):
            if side == 0:
                return (2*z+a)*x-z*z-2*a*z if x <= z else x*x-a*z*z/x
            return -x*x+b*z*z/x if x <= z else (-2*z-b)*x+z*z+2*b*z
        expected = sum(p*psi(x) for x,p in atoms)
        assert integral(side,z,a,b,mean,qs,ws,pieces) == expected
        star_contact += 1
        for step in range(9):
            x = a+(b-a)*Q(step,8)
            for leaf in product([Q(0),Q(1)],repeat=n):
                # Candidate partition stays frozen, coordinates change to a graph point.
                val = integral(side,z,a,b,x,leaf,[x*y for y in leaf],pieces)
                graph = x*x-a*z*z/x if side == 0 else -x*x+b*z*z/x
                assert val <= graph
                star_vertex_checks += 1


def scalar_membership(a,b,m,v,t):
    # Independent scalar Schur-complement characterization, including endpoint branches.
    if not a <= m <= b:
        return False
    if m == a or m == b:
        return v == m*m and t == m**3
    return (m*m <= v <= (a+b)*m-a*b and
            a*v+(v-a*m)**2/(m-a) <= t <= b*v-(b*m-v)**2/(b-m))


cubic_grid = cubic_graph_checks = 0
for a,b in [(Q(0),Q(1)),(Q(-3),Q(-1)),(Q(-2),Q(3)),(Q(1,100),Q(2,100))]:
    for _ in range(240):
        m = a+(b-a)*Q(rng.randrange(-2,13),10)
        v = Q(rng.randrange(-20,80),10)*(b-a)**2
        t = Q(rng.randrange(-40,100),10)*(b-a)**3
        cut = K['moment3_separator'](a,b,m,v,t)
        assert (cut is None) == scalar_membership(a,b,m,v,t)
        cubic_grid += 1
        if cut is not None:
            assert sum(c*x for c,x in zip(cut,[Q(1),m,v,t])) < 0
            for j in range(17):
                x=a+(b-a)*Q(j,16)
                assert sum(c*x**i for i,c in enumerate(cut)) >= 0
                cubic_graph_checks += 1


export_cases = export_vertices = 0
for _ in range(120):
    coeff = [Q(rng.randrange(-100,101),rng.randrange(1,100)) for j in range(3)]
    rhs = Q(rng.randrange(-40,41),rng.randrange(1,60))
    boxes = []
    for j in range(3):
        lo = Q(rng.randrange(-20,20),3)
        boxes.append((lo,lo+Q(rng.randrange(1,30),7)))
    published, bound = K['export_leq'](coeff,rhs,boxes)
    for vertex in product(*boxes):
        assert sum((cc-c)*x for cc,c,x in zip(published,coeff,vertex)) <= bound-rhs
        export_vertices += 1
    export_cases += 1


obs = json.loads((ROOT/'evidence/discopt-observation.json').read_text())
maps = json.loads((ROOT/'evidence/original-carriers.json').read_text())
inventory = {x['name']:x for x in json.loads((ROOT/'evidence/corpus-manifest.json').read_text())}
assert len(inventory) == 1609
carrier_rows = 0
source_summary = []
for rec, mapping in zip(obs['cases'], maps):
    name = rec['name']; assert mapping['name'] == name
    source = json.loads((ROOT/'evidence'/f'{name}-source.json').read_text())
    raw_nl = (ROOT/'inputs/nl'/f'{name}.nl').read_bytes()
    assert hashlib.sha256(raw_nl).hexdigest() == inventory[name+'.nl']['sha256'] == rec['nl_sha256']
    assert len(raw_nl) == inventory[name+'.nl']['bytes']
    lines = raw_nl.decode().splitlines()
    nvar,ncon = map(int,lines[1].split()[:2])
    assert nvar == len(source['domains']) == rec['nvar']
    assert ncon == len(source['rows']) == rec['ncon']
    by_row = {x['source']:x for x in source['rows']}
    assert len(by_row) == ncon
    for original, pair in mapping['explicit_equality_pairs'].items():
        for power, info in pair.items():
            row = by_row[info['row']]
            assert row['sense'] == '=='
            node = ast.literal_eval(row['body'])
            assert node[0] == 'sum' and node[2] == 0
            assert set(node[1]) == {(1.,('pow',('var',int(original)),float(power))),(-1.,('var',info['carrier']))}
            # Direct check against copied NL syntax and row side, independent of Python reader.
            idx = lines.index('C'+str(info['row']))
            assert lines[idx+1:idx+4] == ['o5','v'+original,'n'+power]
            jac = next(i for i,x in enumerate(lines) if x.startswith('J'+str(info['row'])+' '))
            entries = dict((int(x.split()[0]),Q(x.split()[1])) for x in lines[jac+1:jac+3])
            assert entries[int(original)] == 0 and entries[info['carrier']] == -1
            assert lines[lines.index('r')+1+info['row']] == '4 0'
            carrier_rows += 1
    source_summary.append({'name':name,'variables':nvar,'rows':ncon,'explicit_pairs':len(mapping['explicit_equality_pairs'])})

result = dict(status='PASS',star_laws=star_laws,star_integral_contact_checks=star_contact,
              star_frozen_row_graph_vertex_checks=star_vertex_checks,cubic_schur_comparisons=cubic_grid,
              cubic_returned_row_graph_checks=cubic_graph_checks,export_cases=export_cases,
              export_box_vertex_checks=export_vertices,direct_NL_carrier_rows=carrier_rows,
              source_summary=source_summary,
              limits='Finite exact corroboration; no native LP point, binary replay, novelty proof, or speed claim.')
(HERE/'independent-probe-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
