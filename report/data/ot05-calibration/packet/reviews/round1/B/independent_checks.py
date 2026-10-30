"""Reviewer B's own standard-library exact fixtures; no saved program imports."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import subprocess
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
passed = []
def check(name, value):
    assert value, name
    passed.append(name)

# Bind every pre-review core byte and each retained Git source independently.
manifest = json.loads((BASE / 'final-content-manifest.json').read_text())
for entry in manifest['files']:
    raw = (BASE / entry['path']).read_bytes()
    assert len(raw) == entry['bytes']
    assert hashlib.sha256(raw).hexdigest() == entry['sha256'], entry['path']
check('all sealed core bytes match manifest', True)
ids = json.loads((BASE / 'source-identities.json').read_text())
entries = next(v for v in ids.values() if isinstance(v, list) and v and isinstance(v[0], dict))
git_count = 0
for entry in entries:
    if 'repository' not in entry:
        continue
    blob = subprocess.check_output(['git', '-C', entry['repository'], 'rev-parse', entry['commit'] + ':' + entry['path']]).decode().strip()
    data = subprocess.check_output(['git', '-C', entry['repository'], 'show', entry['commit'] + ':' + entry['path']])
    assert blob == entry['blob_oid']
    assert data == (BASE / entry['retained']).read_bytes()
    git_count += 1
check('retained native/report sources equal frozen Git objects', git_count > 10)
extra_path = 'src/scip/scip_expr.c'
extra_commit = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
extra_data = subprocess.check_output(['git', '-C', '/home/sgusev/repo/scip-dev', 'show', extra_commit + ':' + extra_path])
extra_blob = subprocess.check_output(['git', '-C', '/home/sgusev/repo/scip-dev', 'rev-parse', extra_commit + ':' + extra_path]).decode().strip()

# Independent whole-original semantic replay by inferring chains from coefficients,
# rather than assuming the packet's explicit variable-index formulas.
raw = (BASE / 'inputs/original/optcdeg2.osil').read_bytes()
root = ET.fromstring(raw)
ns = '{os.optimizationservices.org}'
d = root.find(ns + 'instanceData')
vs, obs, cs, linear, quad = list(d)
assert [e.tag.removeprefix(ns) for e in d] == ['variables','objectives','constraints','linearConstraintCoefficients','quadraticCoefficients']
def vector(elem):
    values = []
    for e in elem:
        values.extend(F(e.text) + j * F(e.get('incr', '0')) for j in range(int(e.get('mult', '1'))))
    return values
starts = list(map(int, vector(linear.find(ns + 'start'))))
cols = list(map(int, vector(linear.find(ns + 'colIdx'))))
values = vector(linear.find(ns + 'value'))
n = len(cs) // 2
assert n == 50000 and len(vs) == 3*n+2 and len(cs) == 2*n
rows = [dict(zip(cols[starts[i]:starts[i+1]], values[starts[i]:starts[i+1]])) for i in range(2*n)]
h,a,b,w = F(1,2500), F(1,125000), F(1,12500), F(1,5000)
ys = []; velocities = []; controls = []
for t in range(n):
    row = rows[t]
    assert len(row) == 3 and set(row.values()) == {-1, 1, -h}
    inv = {co: i for i, co in row.items()}
    if t == 0:
        ys.append(inv[-1])
    assert ys[-1] == inv[-1]
    ys.append(inv[1]); velocities.append(inv[-h])
for t in range(n):
    row = rows[n+t]
    assert len(row) == 4 and row[velocities[t]] == -1 and row[ys[t]] == a
    rest = {co: i for i, co in row.items() if i not in (velocities[t], ys[t])}
    assert set(rest) == {1, -h}
    if t+1 < n:
        assert rest[1] == velocities[t+1]
    else:
        velocities.append(rest[1])
    controls.append(rest[-h])
assert len(set(ys+velocities+controls)) == len(vs)
expected_quad = {(-1, i, i):w for i in ys}
expected_quad.update({(n+t, velocities[t], velocities[t]):b for t in range(n)})
actual_quad = {(int(e.get('idx')),int(e.get('idxOne')),int(e.get('idxTwo'))):F(e.get('coef')) for e in quad}
assert actual_quad == expected_quad and len(actual_quad) == len(quad) == 100001
assert len(obs) == 1 and obs[0].get('maxOrMin') == 'min' and len(obs[0]) == 0 and F(obs[0].get('constant','0')) == 0
assert all(c.get('lb') == c.get('ub') == '0' and F(c.get('constant','0')) == 0 for c in cs)
for indices, lo, hi in [(controls,'-.2','.2'),(ys[1:],'-INF','INF'),(velocities[1:-1],'-1','INF')]:
    assert all((vs[i].get('lb','0'),vs[i].get('ub','INF')) == (lo,hi) for i in indices)
assert (vs[ys[0]].get('lb'),vs[ys[0]].get('ub')) == ('10','10')
assert all((vs[i].get('lb','0'),vs[i].get('ub','INF')) == ('0','0') for i in [velocities[0],velocities[-1]])
assert all(e.get('type','C') == 'C' for e in vs)
check('full literal original rows/objective/domains and inferred index map', True)

def storage(z,y,v):
    py,pv,q,c = z
    return py*y + pv*v + q*(v-c)**2/2
def residual(y,v,u,z,znext,H,A,B,W):
    return W*y*y + storage(znext,y+H*v,v+H*u-A*y-B*v*v)-storage(z,y,v)

# Degree-sized tensor grid determines the entire difference polynomial exactly.
H,A,B,W = F(1,2),F(1,3),F(1,5),F(2,3)
for curvature in [F(-1),F(0),F(3)]:
    z = (F(2),F(-3),F(4),F(1,7))
    zn = (F(-2),F(5),curvature,F(-2,5))
    py,pv,q,c = z; ry,rv,r,center = zn
    aa = W+r*A*A/2; dd = ry-py-A*rv
    kk = r*W/(2*aa); ll = rv+dd*r*A/(2*aa)
    for y in map(F,[-2,0,3]):
        for v in map(F,[-2,-1,0,1,3]):
            for u in map(F,[-1,0,2]):
                e = v-B*v*v+H*u-center
                ff = (H*ry-pv)*v-q*(v-c)**2/2+rv*center-dd*dd/(4*aa)
                yy = -(dd-r*A*e)/(2*aa)
                assert residual(y,v,u,z,zn,H,A,B,W) == aa*(y-yy)**2+ff+kk*e*e+ll*e
check('complete-square coefficient identity for positive zero negative next curvature', True)
rzero = -2*W/(A*A)
zz = (F(0),)*4
zn = (F(0),F(0),rzero,F(0))
assert all(residual(y,0,0,zz,zn,H,A,B,W) == 0 for y in map(F,[-100,0,100]))
assert residual(-100,0,1,zz,zn,H,A,B,W) < residual(0,0,1,zz,zn,H,A,B,W)
assert residual(100,0,0,zz,(0,0,2*rzero,0),H,A,B,W) < 0
check('A zero constant/slope and negative unbounded witnesses', True)

# Removing true interior feasibility is safe only in the lower direction.
# K=1,L=0,g(v)=v-v^2,h=1,U=[0,1],V={1/2}; e*=0 is infeasible.
e_low = F(1,2)-F(1,2)**2
assert e_low == F(1,4) and e_low**2 == F(1,16) > 0
check('containing interior relaxation strictly lowers infeasible-attainer example', True)

# A feasible literal two-stage example needs both terminal constraints, both endpoint costs.
y=[F(10)];v=[F(0)];u=[F(1,5),F(1,5)]
for control in u:
    y.append(y[-1]+h*v[-1]);v.append(v[-1]+h*control-a*y[-2]-b*v[-1]**2)
assert y == [10,10,10] and v == [0,0,0]
z1=(F(1,7),F(-3),F(2),F(4));z2=(F(-1,9),F(5),F(-1),F(3))
terms = 100*w+storage(z1,y[1],v[1])+residual(y[1],v[1],u[1],z1,z2,h,a,b,w)+w*y[2]**2-storage(z2,y[2],0)
assert terms == 300*w
terminal = -z2[0]**2/(4*w)-z2[2]*z2[3]**2/2
ystar = z2[0]/(2*w)
assert w*ystar**2-storage(z2,ystar,0) == terminal
check('feasible full-horizon telescope plus nonzero terminal center', True)

# Independent small exact polynomial Euclidean/Sturm code, not production isolation.
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def deriv(p): return trim([i*p[i] for i in range(1,len(p))] or [F(0)])
def val(p,x): return sum(c*x**i for i,c in enumerate(p))
def rem(p,q):
    p=list(p)
    while len(p)>=len(q) and p!=[0]:
        power=len(p)-len(q);scale=p[-1]/q[-1]
        for i,c in enumerate(q):p[i+power]-=scale*c
        trim(p)
    return p
def chain(p):
    seq=[p,deriv(p)]
    while seq[-1] != [0]:
        rr=rem(seq[-2],seq[-1])
        if rr == [0]:break
        seq.append([-x for x in rr])
    return seq
def variations(seq,x):
    signs=[(v>0)-(v<0) for p in seq if (v:=val(p,x))]
    return sum(a!=b for a,b in zip(signs,signs[1:]))
for p,expected in [([0,0,0,4],1),([0,-4,0,4],3),([0,0,3],1),([-1,0,1],2)]:
    p=list(map(F,p));s=chain(p)
    assert variations(s,F(-2))-variations(s,F(2)) == expected
check('Sturm distinct-root counts including repeated critical roots', True)
assert all((x*x-1)**2 >= 0 for x in map(F,range(-3,4)))
assert (F(-1)**2-1)**2 == (F(1)**2-1)**2 == 0
check('quartic tied minima and multiplicity fixtures', True)

upper = a*h*50000*49999/2
assert upper == F(49999,12500) and 1-2*b*8 > 0
k=25000
elementary=w*h*h*k*(k+1)*(2*k+1)/6+w*(100-(10-h)**2)
assert elementary == F(5208645887499,31250000000)
check('global enclosure monotonicity and elementary objective floor', True)
q=F(1,10);near=float(q);down=math.nextafter(near,-math.inf)
assert F(down)<q<F(near)
small=-F(1,2**1100)
assert float(small)==0 and F(math.nextafter(0,-math.inf))<small
edge=F(1)+F(1,2**53)
assert F(float(edge))<=edge<F(math.nextafter(float(edge),math.inf))
assert F(float(F(1,5)))>F(1,5)
check('outward state/export tie and negative-underflow boundaries', True)

receipt = dict(report_sha256=hashlib.sha256((BASE/'report.tex').read_bytes()).hexdigest(),
    core_files=len(manifest['files']),frozen_git_objects=git_count,passed=passed,
    extra_frozen_source=dict(commit=extra_commit,path=extra_path,blob_oid=extra_blob,bytes=len(extra_data),sha256=hashlib.sha256(extra_data).hexdigest(),read_lines='1048-1175'),
    limitations=['No saved program executed or imported.','No NPZ decoded.','No full saved 50000-stage calibration evaluated.','No native solver, build, benchmark, TeX, scientific import, installation, or network.','Polynomial tests are small exact fixtures, not a production all-branch isolator.'])
(OUT/'check-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
