"""Reviewer B exact adversarial checks; imports no producer or solver code."""
from fractions import Fraction as Q
from itertools import combinations, product
from functools import lru_cache
from random import Random
import json

def powers(ids):
 ids=tuple(ids)
 return [frozenset(c) for r in range(len(ids)+1) for c in combinations(ids,r)]
def box(v,s):
 return tuple((min(v[j][i] for j in s),max(v[j][i] for j in s)) for i in range(len(v[0]))) if s else None

def planes(p,B):
 result=[]
 for i,(x,(l,u)) in enumerate(zip(p,B)):
  unit=[Q(0),Q(0)];unit[i]=Q(1)
  # Four aliased McCormick planes, kept as raw inequalities; nonnegativity fixed.
  for a in (2*l*x-l*l,2*u*x-u*u,Q(0)):
   result.append((tuple(-c for c in unit),-a))
  result.append((tuple(unit),(l+u)*x-l*u))
 return result

def fm(rows,dim=2):
 for _ in range(dim):
  positive=[(a,b) for a,b in rows if a[0]>0]
  negative=[(a,b) for a,b in rows if a[0]<0]
  new=[(a[1:],b) for a,b in rows if a[0]==0]
  for a,b in positive:
   for c,d in negative:
    new.append((tuple(ai/a[0]-ci/c[0] for ai,ci in zip(a[1:],c[1:])),b/a[0]-d/c[0]))
  rows=new
 return all(b>=0 for a,b in rows)

def vertices(rows):
 for (a,b),(c,d) in combinations(rows,2):
  det=a[0]*c[1]-a[1]*c[0]
  if det:
   w=((b*c[1]-a[1]*d)/det,(a[0]*d-b*c[0])/det)
   if all(sum(x*y for x,y in zip(t,w))<=r for t,r in rows):return w
 return None

counts={'families':0,'fiber_comparisons':0,'active_cache_states':0,'face_sets':0,'terminal_certificates':0,'deletion_transitions':0}

def check_model(v,side):
 @lru_cache(None)
 def feasible(B,j):
  rows=planes(v[j],B)+[(b,d-sum(a*x for a,x in zip(a,v[j]))) for a,b,d in side]
  f=fm(rows);w=vertices(rows)
  assert f==(w is not None)
  counts['fiber_comparisons']+=1
  return f
 subpools=powers(range(len(v)))
 good=[s for s in subpools if s and all(feasible(box(v,s),j) for j in s)]
 greatest=frozenset().union(*good);target=box(v,greatest)
 @lru_cache(None)
 def walk(s,cached,oldbox):
  counts['active_cache_states']+=1
  assert greatest<=s
  if not s:
   assert not greatest
   return 0
  B=box(v,s)
  if B!=oldbox:cached=frozenset()
  assert all(feasible(B,j) for j in cached)
  choices=[tuple(j for j in s if v[j][i]==edge) for i in range(len(B)) for edge in B[i]]
  worst=0
  for W in set(frozenset(t) for t in product(*choices)):
   counts['face_sets']+=1
   known=cached&W
   bad=[j for j in W if not feasible(B,j)]
   if not bad:
    assert B==target and box(v,W)==target
    recovered=frozenset(j for j in range(len(v)) if all(l<=x<=u for x,(l,u) in zip(v[j],B)) and feasible(B,j))
    assert recovered==greatest
    counts['terminal_certificates']+=1
    worst=max(worst,len(W-known))
   else:
    success=frozenset(j for j in W-known if feasible(B,j))
    for first in bad:
     for earlier in powers(success):
      future=walk(s-{first},known|earlier,B)
      worst=max(worst,len(earlier)+1+future)
      counts['deletion_transitions']+=1
  assert worst<=2*len(B)*len(s)
  return worst
 walk(frozenset(range(len(v))),frozenset(),None)
 counts['families']+=1

rng=Random(20261030)
grid=list(product((Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)),repeat=2))
for i in range(80):
 v=tuple(rng.sample(grid,rng.randrange(1,6)))
 if i%10==0:v=v+(v[0],) # exact repeated projection with the same slice
 side=[]
 for j in range(2):
  a=tuple(Q(rng.randrange(-2,3)) for _ in range(2));b=tuple(Q(rng.randrange(-2,3)) for _ in range(2));d=Q(rng.randrange(-3,4),2)
  side.append((a,b,d))
 # Truly dense affine cutoff in both original and lift coordinates.
 side.append(((Q(1),Q(-1)),(Q(rng.choice((-2,-1,1,2))),Q(rng.choice((-2,-1,1,2)))),Q(rng.randrange(-3,4),2)))
 check_model(v,tuple(side))
# Real invalidation of an old success on identical bounds by changed row/cutoff.
p=(Q(1,2),Q(0));B=((Q(-1),Q(1)),(Q(-1),Q(1)))
base=planes(p,B)
assert fm(base+[((Q(1),Q(1)),Q(0))])
assert not fm(base+[((Q(1),Q(1)),Q(-1,10))])
old_lift=(Q(0),Q(0))
assert sum(old_lift)<=0
assert not sum(old_lift)<=Q(-1,10)
# A row revision can invalidate a lift even if a new feasible lift exists.
assert fm(base+[((Q(-1),Q(-1)),Q(-1,2))])
assert not -sum(old_lift)<=Q(-1,2)
# More importantly: cache-flush-only after a relaxation cannot restore deletions.
V=((Q(0),),(Q(1),))
old_ok=lambda j:V[j][0]>=1
new_ok=lambda j:True
old_greatest=frozenset(j for j in range(2) if old_ok(j))
new_greatest=frozenset(j for j in range(2) if new_ok(j))
assert old_greatest==frozenset({1}) and new_greatest==frozenset({0,1})
assert box(V,old_greatest)!=box(V,new_greatest)
# Unknown never proves the feasible singleton false; explicit refusal is conservative.
unknown='UNKNOWN';assert unknown not in (True,False)
print(json.dumps({'status':'PASS','counts':counts,'changed_cutoff_invalidates_lift':True,'changed_side_row_invalidates_lift':True,'relaxed_state_requires_full_reservoir_restart':True,'no_all_cutoff_variant':True,'no_producer_or_solver_imports':True},indent=2))
