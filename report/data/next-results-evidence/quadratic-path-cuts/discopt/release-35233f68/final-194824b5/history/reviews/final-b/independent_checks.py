"""Independent finite export/scalar probes, not a replacement for the proof."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,random,hashlib,ast,subprocess
from discopt._relax import path_cuts as pc
OUT=Path(__file__).parent
rng=random.Random(26030);accepted=0;atoms=0
for case in range(16):
 bounds=[]
 for i in range(4):
  lo=Q(rng.randint(-11,5),rng.choice([1,2,4]));width=Q(rng.randint(1,15),rng.choice([1,2,4]));bounds.append((lo,lo+width))
 s=dict(n_orig=4,n_cols=11,term_kind=[1]*4,term_i=list(range(4)),term_out=list(range(4,8)),term_p=[2]*4,blf_w=[8,9,10],blf_a_ptr=[0,1,2,3],blf_b_ptr=[0,1,2,3],blf_a_cols=[0,1,2],blf_b_cols=[1,2,3],blf_a_coeffs=[1]*3,blf_b_coeffs=[1]*3,blf_a_const=[0]*3,blf_b_const=[0]*3,integrality=[0]*11,global_lo=[float(a) for a,b in bounds]+[0]*7,global_hi=[float(b) for a,b in bounds]+[1e6]*7)
 # Arbitrary finite LP query: normalized means1/2, negative second moments.
 m=[Q(1,2)]*4;q=[Q(-100)]*4;p=[Q(1,4)]*3
 lo=[a for a,b in bounds];w=[b-a for a,b in bounds]
 query=[lo[i]+w[i]*m[i] for i in range(4)]+[lo[i]**2+2*lo[i]*w[i]*m[i]+w[i]**2*q[i] for i in range(4)]+[lo[i]*lo[i+1]+lo[i]*w[i+1]*m[i+1]+w[i]*lo[i+1]*m[i]+w[i]*w[i+1]*p[i] for i in range(3)]
 source=pc._source(s)
 for flags in product((0,1),repeat=4):
  U=Q(7,3);row=pc._export(source,(0,1,2,3),flags,U,query);assert row is not None
  cols,a,rhs=row;accepted+=1
  assert sum(Q(v)*query[c] for c,v in zip(cols,a))>Q(rhs)
  for z in product((Q(0),Q(3,7),Q(1)),repeat=4):
   x=[lo[i]+w[i]*z[i] for i in range(4)];point=x+[v*v for v in x]+[x[i]*x[i+1] for i in range(3)]
   lhs=sum(Q(v)*point[c] for c,v in zip(cols,a));assert lhs<=Q(rhs)
   slack=point.copy()
   for c in range(4,8):slack[c]+=Q(10**100)
   assert sum(Q(v)*slack[c] for c,v in zip(cols,a))<=Q(rhs)
   atoms+=1
# Independent scalar minima: compare returned candidate against full rational grid
# for arbitrary finite moments with positive/zero/negative A and D.
scalar=0
for _ in range(100):
 m=[Q(rng.randint(-5,5),rng.randint(1,7)) for _ in range(4)];q=[Q(rng.randint(-5,5),rng.randint(1,7)) for _ in range(4)];p=[Q(rng.randint(-5,5),rng.randint(1,7)) for _ in range(3)]
 A=sum(q)-2*p[0]+2*p[1]-2*p[2];D=m[0]-m[1]-m[2]+m[3]
 U,v=pc._price(m,q,p);assert 0<=U<=8;assert v==1+A*U*U+2*D*U
 assert all(v<=1+A*t*t+2*D*t for t in [Q(i,10) for i in range(81)])
 scalar+=1
result=dict(status='PASS',exported_rows=accepted,graph_plus_huge_square_slack_atom_checks=atoms,arbitrary_finite_scalar_cases=scalar)
(OUT/'independent-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
