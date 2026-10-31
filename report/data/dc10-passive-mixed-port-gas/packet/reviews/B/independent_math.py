"""New independent bounded secant and one-edge checks for DC10 review B."""
from fractions import Fraction as Q
from pathlib import Path
import json
from checker import check,encode
B=Path(__file__).resolve().parent
scalars=0
values=[Q(i,2) for i in range(-4,5)]
for beta in [Q(1,4),Q(1),Q(3)]:
 for x in values:
  for y in values:
   M=max(Q(1),abs(x),abs(y))
   d=beta*x*abs(x);f=beta*y*abs(y)
   assert abs(d-f)<=2*beta*M*abs(x-y)
   if d!=f:assert (x-y)/(d-f)>=1/(2*beta*M)
   scalars+=1
records=[]
for b in [Q(-2),Q(-1,2),Q(0),Q(1,2),Q(2)]:
 for q in [Q(-3),Q(0),Q(1)]:
  for orientation in [1,-1]:
   root=Q(5);truth=root+b*abs(b);candidate=root+q*abs(q)
   edge=[1,0,'1',str(b-4),str(b+4)] if orientation==1 else [0,1,'1',str(-b-4),str(-b+4)]
   f=dict(n=2,ports={'0':str(root)},injections={'1':str(b)},potential_boxes=[[str(root),str(root)],[str(truth-Q(1,3)),str(truth+Q(1,3))]],edges=[edge],mode='residual',candidate=[str(root),str(candidate)],bits=24)
   r=check(f);assert r['status']=='UNRESOLVED'
   assert abs(candidate-truth)<=r['H']
   assert r['potentials'][1][0]<=truth<=r['potentials'][1][1]
   assert r['flows'][0][0]<=orientation*b<=r['flows'][0][1]
   assert r['port_outputs'][0][0]<=-b<=r['port_outputs'][0][1]
   records.append(dict(input=f,known_pressure=truth,known_flow=orientation*b,result=r))
   f=dict(f,mode='comparison',lower=[str(root),str(truth-Q(1,4))],upper=[str(root),str(truth+Q(1,4))])
   r=check(f);assert r['status']=='ENCLOSED_PASSIVE_STATE'
   assert r['flows'][0][0]<=orientation*b<=r['flows'][0][1]
   records.append(dict(input=f,known_pressure=truth,known_flow=orientation*b,result=r))
(B/'independent-math.json').write_text(json.dumps(encode(dict(status='PASS',secant_pairs=scalars,one_edge_cases=len(records),records=records)),indent=2)+'\n')
print('PASS',scalars,'exact secant pairs and',len(records),'independently constructed one-edge certificates')
