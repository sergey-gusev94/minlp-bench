"""Independent final-review graph/export probe. No source or solve mutations."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,math,time,hashlib
from discopt._relax import path_cuts as pc
ROOT=Path(__file__).parent
boxes=[((-3,7),(2,5),(-2,2),(0,9)),((2,5),(-8,-2),(-1,3),(4,7)),
       ((-5,-1),(-4,-1),(-3,-1),(-2,-1)),((0,1),(0,1),(0,1),(0,1)),
       ((-F(7,4),F(11,8)),(F(3,8),F(47,8)),(-9,F(1,2)),(3,F(23,4)))]
m=[F(999,1000)*a+F(1,2000) for a in [F(21,200),F(69,250),F(69,250),F(21,200)]]
q=[F(999,1000)*a+F(1,4000) for a in [F(3,50),F(181,1000),F(181,1000),F(3,50)]]
p=[F(999,1000)*a+F(1,4000) for a in [F(19,200),0,F(19,200)]]
rows=atoms=zero_checks=0;refused=0
for box in boxes:
 box=[tuple(map(F,b)) for b in box];lower=[b[0] for b in box];width=[b[1]-b[0] for b in box]
 s=dict(n_orig=4,n_cols=11,term_kind=[1]*4,term_i=list(range(4)),term_p=[2]*4,term_out=[4,5,6,7],blf_w=[8,9,10],blf_a_ptr=[0,1,2,3],blf_b_ptr=[0,1,2,3],blf_a_cols=[0,1,2],blf_b_cols=[1,2,3],blf_a_coeffs=[1]*3,blf_b_coeffs=[1]*3,blf_a_const=[0]*3,blf_b_const=[0]*3,integrality=[0]*11,global_lo=[float(b[0]) for b in box]+[0]*7,global_hi=[float(b[1]) for b in box]+[1000]*7)
 source=pc._source(s);assert source is not None
 for flags in product((0,1),repeat=4):
  mm=[1-v if f else v for v,f in zip(m,flags)];qq=[1-2*v+z if f else z for v,z,f in zip(m,q,flags)]
  pp=[]
  for i in range(3):
   c,d=flags[i:i+2];t,u=1-2*c,1-2*d;pp.append(c*d+c*u*m[i+1]+t*d*m[i]+t*u*p[i])
  query=[lower[i]+width[i]*mm[i] for i in range(4)]
  query += [lower[i]**2+2*lower[i]*width[i]*mm[i]+width[i]**2*qq[i] for i in range(4)]
  query += [lower[i]*lower[i+1]+lower[i]*width[i+1]*mm[i+1]+width[i]*lower[i+1]*mm[i]+width[i]*width[i+1]*pp[i] for i in range(3)]
  for U in [F(3),F(10,3)]:
   row=pc._export(source,(0,1,2,3),flags,U,list(map(float,query)))
   if row is None:refused+=1;continue
   rows+=1;cols,a,rhs=row
   # Separate the exact stored query; no feasibility tolerance repairs it.
   assert sum(F(v)*F(float(query[c])) for c,v in zip(cols,a))>F(rhs)
   candidates=list(product((F(0),F(1,3),F(1)),repeat=4))
   # Include a true zero of this fan, reflected back into physical coordinates.
   zero=[F(0),1/U,F(0),F(0)]
   candidates.append(tuple(1-v if f else v for v,f in zip(zero,flags)))
   for z in candidates:
    atom=[lower[i]+width[i]*z[i] for i in range(4)]
    point=atom+[v*v for v in atom]+[atom[i]*atom[i+1] for i in range(3)]
    lhs=sum(F(v)*point[c] for c,v in zip(cols,a));assert lhs<=F(rhs)
    for c in range(4,8):
     assert dict(zip(cols,a)).get(c,0)<=0
     shifted=point[:];shifted[c]+=10**100
     assert sum(F(v)*shifted[k] for k,v in zip(cols,a))<=F(rhs)
    atoms+=1
   zero_checks+=1
# Independent scalar stationary oracle on many arbitrary rational queries.
scalar=0
for A,D in product([F(-3),F(-1,3),F(0),F(1,10),F(1),F(7)],repeat=2):
 # q0=A; m0=D gives exactly the required quadratic, even negative moments.
 U,value=pc._price([D,0,0,0],[A,0,0,0],[0,0,0])
 candidates=[F(0),F(8)]
 if A>0 and 0<=-D/A<=8:candidates.append(-D/A)
 expected=min(1+A*u*u+2*D*u for u in candidates)
 assert value==expected and value==1+A*U*U+2*D*U;scalar+=1
result=dict(status='PASS',exported_rows=rows,refused=refused,exact_graph_points=atoms,square_slack_checks=4*atoms,zero_fan_atoms=zero_checks,scalar_queries=scalar,scope='Independent exact arbitrary-query scalar minimum, signed/non-dyadic physical boxes, reflections, graph atoms, zero-fan boundary and unbounded square slack.')
(ROOT/'independent-probe.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
