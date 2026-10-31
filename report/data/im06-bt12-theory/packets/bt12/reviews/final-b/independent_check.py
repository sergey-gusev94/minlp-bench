from fractions import Fraction as F
from itertools import product
import random,json
rng=random.Random(12062026)
initial=((-1,1),(-1,1))
intervals=[(l,u) for l in range(-1,2) for u in range(l,2)]
boxes=list(product(intervals,repeat=2))
def sub(q,p):return q is None or p is not None and all(l<=a<=b<=u for (a,b),(l,u) in zip(q,p))
def width(p):return sum(u-l for l,u in p)
def active(data,p):return [(z,v) for z,v,activation in data if sub(activation,p)]
def faces(data,p):
 points=active(data,p)
 return [min((v for z,v in points if z[i]==e),default=None) for i,ends in enumerate(p) for e in ends]
def stable(data,p,u,strict=False):
 return p is not None and all(v is not None and (v<u if strict else v<=u) for v in faces(data,p))
def peel(data,p,u,strict=False,cache=None):
 while p is not None:
  if cache is not None:
   if p not in cache:cache[p]=faces(data,p)
   vals=cache[p]
  else:vals=faces(data,p)
  rejected=[v is None or (v>=u if strict else v>u) for v in vals]
  if not any(rejected):return p
  new=tuple((l+rejected[2*i],u-rejected[2*i+1]) for i,(l,u) in enumerate(p))
  p=None if any(l>u for l,u in new) else new
 return None
def direct(data,p,u):
 while p is not None:
  points=[z for z,v in active(data,p) if v<=u]
  if not points:return None
  new=tuple((-((-min(z[i] for z in points).numerator)//min(z[i] for z in points).denominator),max(z[i] for z in points).numerator//max(z[i] for z in points).denominator) for i in range(2))
  if any(l>u for l,u in new):return None
  if new==p:return p
  p=new
 return None
cases=0;comparisons=0;strictchecks=0;prefixchecks=0
for case in range(120):
 data=[]
 for _ in range(rng.randrange(18)):
  z=tuple(F(rng.randrange(-2,3),2) for _ in range(2));v=F(rng.randrange(-4,5),2)
  activation=tuple((rng.randint(-1,int(a//1)),rng.randint(int(-(-a//1)),1)) for a in z)
  data.append((z,v,activation))
 for start in [F(3),F(0),F(-3)]:
  cache={};p=peel(data,initial,start,cache=cache);p0=p;events=[]
  while p is not None:
   vals=cache[p];assert None not in vals;t=max(vals);q=peel(data,p,t,True,cache);assert q!=p;events.append((t,q));p=q
  assert len(cache)<=width(initial)+1
  assert len(events)<=width(p0)+1 if p0 is not None else not events
  assert all(events[i][0]>events[i+1][0] for i in range(len(events)-1))
  probes={start,F(-4)}
  for t,_ in events:probes.update([t,t-F(1,4),t+F(1,4)])
  for u in [x for x in probes if x<=start]:
   q=p0
   for t,nxt in events:
    if u<t:q=nxt
    else:break
   expected=direct(data,initial,u);assert q==expected
   allfixed=[b for b in boxes if stable(data,b,u)]
   assert all(sub(b,expected) for b in allfixed)
   assert expected in allfixed if expected is not None else not allfixed
   comparisons+=1
  prior=peel(data,initial,start);prefixcache={}
  if prior is not None:prefixcache[prior]=faces(data,prior)
  for u in sorted([x for x in probes if x<=start],reverse=True):
   prior=peel(data,prior,u,cache=prefixcache) if prior is not None else None
   assert prior==direct(data,initial,u);prefixchecks+=1
  assert len(prefixcache)<=width(initial)+1
  cases+=1
 for t in [F(-3),F(-1,2),F(0),F(1),F(3)]:
  q=peel(data,initial,t,True);opts=[b for b in boxes if stable(data,b,t,True)]
  assert all(sub(b,q) for b in opts)
  assert q in opts if q is not None else not opts
  strictchecks+=1
print(json.dumps({'status':'PASS','generated_2d_rebuilt_families':120,'paths':cases,'direct_exhaustive_greatest_checks':comparisons,'strict_greatest_checks':strictchecks,'demand_continuation_checks':prefixchecks,'seed':12062026,'scope':'Finite compact complete-point families with box-dependent activation, no imported author code or LP solver; not general proof or native speed evidence'},indent=2))
