from fractions import Fraction as F
from itertools import product
from random import Random
import json,math
B=((0,1),(0,1)); intervals=[(0,0),(0,1),(1,1)];boxes=list(product(intervals,repeat=2))
def inside(q,p): return q is None or p is not None and all(a<=c<=d<=b for (c,d),(a,b) in zip(q,p))
def contains(p,z): return all(a<=x<=b for x,(a,b) in zip(z,p))
def width(p):return sum(b-a for a,b in p)
def active(data,p):return [(z,v) for z,v,scope in data if inside(scope,p)]
def faces(data,p):
 pts=active(data,p)
 return [min((v for z,v in pts if z[i]==e),default=None) for i in range(2) for e in p[i]]
def supported(data,p,u,strict=False):
 return p is not None and all(v is not None and (v<u if strict else v<=u) for v in faces(data,p))
def peel(data,p,u,strict=False,visited=None):
 while p is not None:
  if visited is not None: assert p not in visited;visited.append(p)
  f=faces(data,p);bad=[v is None or (v>=u if strict else v>u) for v in f]
  if not any(bad):return p,f
  q=tuple((a+int(bad[2*i]),b-int(bad[2*i+1])) for i,(a,b) in enumerate(p))
  p=q if all(a<=b for a,b in q) else None
 return None,None
def direct(data,p,u):
 while p is not None:
  s=[z for z,v in active(data,p) if v<=u]
  if not s:return None
  q=tuple((math.ceil(min(z[i] for z in s)),math.floor(max(z[i] for z in s))) for i in range(2))
  if any(a>b for a,b in q):return None
  if q==p:return q
  p=q
 return None
rng=Random(120030);checks=paths=0
for case in range(400):
 data=[]
 for z in product([F(0),F(1,2),F(1)],repeat=2):
  if rng.randrange(4)==0:continue
  choices=[p for p in boxes if contains(p,z)]
  data.append((z,F(rng.randrange(-2,3)),rng.choice(choices)))
 # Scope activation establishes complete lifted nesting and can rebuild membership.
 for p in boxes:
  for q in boxes:
   if inside(q,p):assert set(active(data,q))<=set(active(data,p))
 for p in boxes:
  for u in map(F,[-3,-2,-1,0,1,2,3]):
   got,_=peel(data,p,u);assert got==direct(data,p,u)
   for strict in [False,True]:
    got,_=peel(data,p,u,strict)
    candidates=[q for q in boxes if inside(q,p) and supported(data,q,u,strict)]
    assert (got is None and not candidates) or got in candidates and all(inside(q,got) for q in candidates)
    checks+=1
 # Build a finite example path only, then test equality, ties and jumps.
 visited=[];p,f=peel(data,B,F(3),visited=visited);init=p;events=[]
 while p is not None:
  t=max(f)
  # Reuse this table and remove its tied maximum faces before querying a successor.
  bad=[v>=t for v in f]
  q=tuple((a+int(bad[2*i]),b-int(bad[2*i+1])) for i,(a,b) in enumerate(p))
  q=q if all(a<=b for a,b in q) else None
  p,f=peel(data,q,t,True,visited);events.append((t,p))
 assert len(visited)<=width(B)+1
 assert len(events)<=width(init)+1 if init is not None else not events
 assert all(a[0]>b[0] for a,b in zip(events,events[1:]))
 previous=init
 for u in [F(3),F(2),F(3,2),F(1),F(1),F(0),F(-1),F(-2),F(-3)]:
  got=init
  for t,p in events:
   if u<t:got=p
   else:break
  assert got==direct(data,B,u)
  assert direct(data,previous,u)==got;previous=got
  checks+=1
 paths+=1
# Generic weak-dual and Farkas signs on explicit exact rows.
for a in [F(1,4),F(3,4)]:
 q=(F(1),F(0));c=(F(0),F(1));A=(a,F(-1));lam=F(1);eta=a;p=F(1);rhs=F(0)
 assert tuple(eta*q[i]-A[i]*lam for i in range(2))==c
 dual=eta*p-rhs*lam;z=(F(1),a)
 assert sum(c[i]*z[i] for i in range(2))==dual
assert F(1)*1+F(1)*(-1)==0 and F(1)*0+F(1)*(-1)<0
print(json.dumps({'status':'PASS','seed':120030,'rebuilt_2d_families':400,'paths':paths,'closed_strict_replay_checks':checks,'scope':'independent finite compact lifted-set examples; no producer imports, LP solver, native solve, general completeness or speed proof'},indent=2))
