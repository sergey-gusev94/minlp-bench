"""Independent extra source-context and geometric boundary checks; no saved imports."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import csv, hashlib, io, json, math, subprocess
H=Path(__file__).resolve().parent
P=H.parent.parent
triage=json.loads((P/'inputs/triage/input-identities.json').read_text())
endpoints={}
for entry in triage['immutable_git_inputs'][:2]:
    raw=subprocess.run(['git','-C',entry['repo'],'show',entry['commit']+':'+entry['path']],check=True,capture_output=True).stdout
    assert len(raw)==entry['bytes'] and hashlib.sha256(raw).hexdigest()==entry['sha256']
    matches=[r for r in csv.DictReader(io.StringIO(raw.decode())) if r['instance']=='stockcycle']
    assert len(matches)==1
    row=matches[0]
    endpoints['discopt' if 'discopt-' in entry['path'] else 'scip']={k:row[k] for k in ('base_time','base_objective','base_bound','base_nodes')}
assert endpoints['discopt']=={'base_time':'60.8','base_objective':'160342.18576923077','base_bound':'117916.20267441077','base_nodes':'367.0'}
assert endpoints['scip']=={'base_time':'0.71','base_objective':'119948.688333333','base_bound':'119948.688333333','base_nodes':'138.0'}
# Finite graph combination has selector masses as unique barycentric coordinates.
# Duplicate values are still different selector vertices. Negative and zero costs preserve equality.
mixtures=0
for ds,c in product(((F(1),F(3)),(F(2),F(2),F(7)),(F(3),F(6),F(11))), (F(-4),F(0),F(5,3))):
    for masses in product(range(5),repeat=len(ds)):
        if sum(masses)!=4:continue
        z=tuple(F(a,4) for a in masses)
        x=sum(a*d for a,d in zip(z,ds));u=sum(c*a/d for a,d in zip(z,ds))
        assert sum(z)==1 and x>0
        if c>0:assert u>=c/x
        if c<0:assert u<=c/x
        mixtures+=1
# Global side row removes the second integer choice but does not remove the simplex edge midpoint.
assert F(1,2)*1+F(1,2)*3==2 and 3>2
assert F(1,2)/1+F(1,2)/3==F(2,3)>F(1,2)
# A lower reciprocal carrier cannot replace a negatively weighted graph; an outside-use lower bound blocks lowering.
assert -2*F(2)<-2*F(1)
assert F(1)<2<=F(2)
# Exact shifted vertex values are required: actual x=a+D_l.
assert F(1)/(F(1)+F(3))!=F(1)/F(3)
# Exact power-of-two export units and negative underflow.
def floor64(x):
    y=float(x)
    if F(y)>x:y=math.nextafter(y,-math.inf)
    return F(y)
for scale,a in product((F(1,2**20),F(1),F(2**20)),(F(1,3),F(-2,7),F(0))):assert floor64(scale*a)/scale<=a
assert floor64(-F(1,2**1076))==-F(1,2**1074)
# The six-atom sharp common-law witness, reconstructed directly.
atoms=[(F(0),(0,3),F(1,6)),(F(0),(0,4),F(1,12)),(F(1,4),(3,4),F(1,3)),(F(1),(1,2),F(1,12)),(F(1),(1,4),F(1,6)),(F(1),(2,4),F(1,6))]
assert sum(w for s,ids,w in atoms)==1
assert sum(s*w for s,ids,w in atoms)==F(1,2)
assert [sum(w for s,ids,w in atoms if j in ids) for j in range(5)]==[F(1,4),F(1,4),F(1,4),F(1,2),F(3,4)]
assert [sum(s*w for s,ids,w in atoms if j in ids) for j in range(5)]==[F(0),F(1,4),F(1,4),F(1,12),F(5,12)]
assert sum(s*s*w for s,ids,w in atoms)==F(7,16)
assert sum(w/(1+s) for s,ids,w in atoms)==F(29,40)
result={'immutable_BASE_CSVs_verified':2,'saved_stockcycle_endpoints':endpoints,'exact_local_graph_mixtures':mixtures,'offset_signed_carrier_side_row_scale_subnormal_boundaries':'pass','six_atom_moments_and_anchor_values':'pass','full_stockcycle_optimization_executed':False,'native_execution':False}
(H/'extra-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));print('PASS independent extra checks')
