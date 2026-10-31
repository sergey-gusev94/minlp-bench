"""New bounded constructed-state regression for residual soundness, not native execution."""
from fractions import Fraction as Q
from pathlib import Path
import json
from checker import check,encode
P=Path(__file__).resolve().parent
rows=[]
for n in range(2,7):
 for ports in ([0],[0,n-1]):
  for variant in range(3):
   p=[Q((v*v+variant*v)%7) for v in range(n)];b=[Q(0) for _ in p];edges=[];true=[]
   links=[(v,v+1) for v in range(n-1)]+([(0,n-1),(0,1)] if n>2 else [(1,0)])
   for j,(t,h) in enumerate(links):
    if (j+variant)%2:t,h=h,t
    d=p[t]-p[h];x=Q((j%3)+1)*(1 if d>0 else -1 if d<0 else 0)
    beta=abs(d)/(x*x) if x else Q(1)
    edges.append([t,h,str(beta),str(x-2),str(x+2)]);true.append(x);b[t]+=x;b[h]-=x
   base=dict(n=n,ports={str(v):str(p[v]) for v in ports},injections={str(v):str(b[v]) for v in range(n) if v not in ports},edges=edges,potential_boxes=[[str(v-3),str(v+3)] for v in p],bits=24)
   for sign in (-1,1):
    phi=[v if i in ports else v+Q(sign*(i+1),11) for i,v in enumerate(p)]
    f=dict(base,mode='residual',candidate=list(map(str,phi)))
    z=check(f);assert z['status']=='UNRESOLVED'
    assert all(abs(p[v]-phi[v])<=z['H'] for v in range(n))
    assert all(l<=v<=u for v,(l,u) in zip(p,z['potentials']))
    assert all(l<=v<=u for v,(l,u) in zip(true,z['flows']))
    assert all(z['port_outputs'][v][0]<=b[v]<=z['port_outputs'][v][1] for v in ports)
    rows.append(dict(input=f,known_potentials=p,known_flows=true,result=z))
   f=dict(base,mode='comparison',lower=list(map(str,p)),upper=list(map(str,p)))
   z=check(f);assert z['status']=='ENCLOSED_PASSIVE_STATE'
   assert all(l==v==u for v,(l,u) in zip(true,z['flows']))
   rows.append(dict(input=f,known_potentials=p,known_flows=true,result=z))
(P/'results/constructed-states.json').write_text(json.dumps(encode(dict(status='PASS',cases=len(rows),records=rows)),indent=2)+'\n')
print(json.dumps(dict(status='PASS',constructed_states=len(rows))))
