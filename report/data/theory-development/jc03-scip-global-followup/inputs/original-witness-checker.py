"""Independent exact verification of the existing two-band shared-triple witness.

Read-only antecedent certificate, stdlib Fraction arithmetic. Sylvester leading
minor tests are separate from the antecedent checker's LDL recurrence. CP4=DNN4
is an explicit mathematical input; rational atom recovery is not claimed.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

SOURCE = Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/book6-cone-structure/rational-certificate.json')
OUT = Path(__file__).with_name('witness-results.json')

def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum(((-1)**j * a[0][j] * det([r[:j]+r[j+1:] for r in a[1:]]) for j in range(len(a))), F(0))

def pd_by_sylvester(a):
    assert all(len(row) == len(a) for row in a)
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    ds = [det([row[:k] for row in a[:k]]) for k in range(1, len(a)+1)]
    assert all(d > 0 for d in ds)
    return ds

raw = SOURCE.read_bytes()
data = json.loads(raw)
M = [[F(s) for s in row] for row in data['M']]
assert len(M) == 6 and M[0][0] == 1
major = pd_by_sylvester(M)
# Include ordered and diagonal RLT pairs explicitly, plus mean bounds.
slacks = []
for i in range(1,6):
    slacks += [M[0][i], 1-M[0][i]]
    for j in range(1,6):
        slacks += [M[i][j], M[0][i]-M[i][j], M[0][j]-M[i][j], 1-M[0][i]-M[0][j]+M[i][j]]
assert min(slacks) == F(1,400000)
# Reconstruct the five-tetrahedron cube triangulation without trusting stored lists.
even = [v for v in product((0,1),repeat=3) if sum(v)%2 == 0]
# Existing certificate uses the non-lexicographic even vertex order below.
even = [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]
tets = [even] + [[odd] + [v for v in even if sum(abs(x-y) for x,y in zip(odd,v)) == 1] for odd in product((0,1),repeat=3) if sum(odd)%2]
assert data['tetrahedra'] == [[list(v) for v in tet] for tet in tets]
assert set(data['blocks']) == {str(ids) for ids in combinations(range(1,6),3)}
blocks = 0
least_entry = None
least_minor = None
for ids in combinations(range(1,6),3):
    target = [[M[i][j] for j in (0,)+ids] for i in (0,)+ids]
    reconstruction = [[F(0) for j in range(4)] for i in range(4)]
    assert len(data['blocks'][str(ids)]) == 5
    for tet,zraw in zip(tets,data['blocks'][str(ids)]):
        Z = [[F(s) for s in row] for row in zraw]
        assert len(Z) == 4
        minors = pd_by_sylvester(Z)
        entries = [z for row in Z for z in row]
        assert min(entries) > 0
        least_entry = min(entries) if least_entry is None else min(least_entry,*entries)
        least_minor = min(minors) if least_minor is None else min(least_minor,*minors)
        columns = [(1,)+v for v in tet]
        for a in range(4):
            for b in range(4):
                reconstruction[a][b] += sum((F(columns[i][a])*Z[i][j]*F(columns[j][b]) for i in range(4) for j in range(4)),F(0))
        blocks += 1
    assert target == reconstruction
# Expand the exact polynomial directly from coefficient pairs (homogeneous 1,x).
coeff = {(0,0):7,(0,1):-19,(1,1):13,(2,2):1,(3,3):12,(4,4):12,(5,5):1,(0,2):-1,(1,2):2,(0,3):-18,(1,3):24,(0,4):12,(1,4):-18,(0,5):4,(1,5):-5}
value = sum((F(c)*M[i][j] for (i,j),c in coeff.items()),F(0))
assert value == F(-50583631,10**10)
assert sum(abs(c) for c in coeff.values()) == 149
assert max(abs(c) for c in coeff.values()) == 24
# Independent exact bounded-clipping derivation. A positive leaf quadratic
# d*y^2+(e+f*t)*y minimizes at clipped -(e+f*t)/(2*d).
leaf = [(1,-1,2),(12,-18,24),(12,12,-18),(1,4,-5)]
knots = sorted({F(0),F(1)} | {-F(e,f) for d,e,f in leaf if 0 < -F(e,f) < 1})
assert knots == [F(0),F(1,2),F(2,3),F(3,4),F(4,5),F(1)]
expected = [(0,0,0),(1,-1,F(1,4)),(F(-23,4),8,F(-11,4)),(F(25,4),-10,4),(0,0,0)]
for lo,hi,goal in zip(knots,knots[1:],expected):
    abc = [F(13),F(-19),F(7)]
    for d,e,f in leaf:
        ymax = max(F(0),-F(e,2*d),-F(e+f,2*d))
        assert ymax <= 1
        if e+f*(lo+hi)/2 < 0:
            abc[0] -= F(f*f,4*d)
            abc[1] -= F(2*e*f,4*d)
            abc[2] -= F(e*e,4*d)
    assert tuple(abc) == tuple(goal)
    A,B,C = abc
    candidates = [lo,hi]
    if A > 0 and lo <= -B/(2*A) <= hi:
        candidates.append(-B/(2*A))
    assert min(A*t*t+B*t+C for t in candidates) >= 0
out = {'status':'PASS','arithmetic':'Python standard-library exact Fraction; determinant/Sylvester PSD tests','source':str(SOURCE),'source_sha256':hashlib.sha256(raw).hexdigest(),'matrix_order':6,'matrix_PD':True,'minimum_full_RLT_slack':str(min(slacks)),'full_triples':10,'DNN4_blocks':blocks,'all_blocks_PD_entrywise_positive':True,'minimum_block_entry':str(least_entry),'minimum_block_leading_minor':str(least_minor),'cut_value':str(value),'coefficient_L1_including_constant':149,'coefficient_max_abs':24,'bounded_clipping_verified':True,'limits':['CP4=DNN4 is an explicit classical input, not proved by this finite checker.','No rational CP factors or rational atoms are recovered.','Constructed gap is not native solver activation or speed evidence.']}
OUT.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
