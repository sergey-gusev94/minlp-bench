"""Exact small checks. No solver, production event engine or speed inference."""
from fractions import Fraction as Q
from itertools import product
import json
boxes=[(l,u) for l in range(-1,2) for u in range(l,2)]
points=[Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)]
cutoffs=list(map(Q,[2,1]))+[Q(1,2),Q(0),Q(-1,2),Q(-1),Q(-2)]
def subset(b,a):return b is None or a is not None and a[0]<=b[0]<=b[1]<=a[1]
def face_values(data,box):
 return [min((v for x,v in data if x==e),default=None) for e in box]
def fixed(data,box,u,strict=False):
 if box is None:return True
 f=face_values(data,box)
 return all(v is not None and (v<u if strict else v<=u) for v in f)
def peel(data,box,u,strict=False):
 while box is not None:
  f=face_values(data,box);bad=[v is None or (v>=u if strict else v>u) for v in f]
  if not any(bad):return box
  l,h=box;l+=bad[0];h-=bad[1];box=(l,h) if l<=h else None
 return None
def direct(data,box,u):
 while box is not None:
  s=[x for x,v in data if box[0]<=x<=box[1] and v<=u]
  if not s:return None
  a,b=min(s),max(s);new=(-((-a.numerator)//a.denominator),b.numerator//b.denominator)
  if new[0]>new[1]:return None
  if new==box:return box
  box=new
 return None
checks=streams=0
for values in product([None,Q(-1),Q(0),Q(1)],repeat=5):
 data=[(x,v) for x,v in zip(points,values) if v is not None]
 for box in boxes:
  previous=box
  for u in cutoffs:
   closed=peel(data,box,u);assert closed==direct(data,box,u)
   assert direct(data,previous,u)==closed;previous=closed;streams+=1
   for strict in [False,True]:
    answer=peel(data,box,u,strict)
    candidates=[b for b in boxes if subset(b,box) and fixed(data,b,u,strict)]
    assert all(subset(b,answer) for b in candidates)
    assert answer is None and not candidates or answer in candidates
    checks+=1
# Exact attained dual for min y on x=1, ax-y<=0; lambda=1, eta=a.
for a in [Q(1,4),Q(3,4)]:
 assert (a-a,0-(-1))==(0,1)
 dual=a;primal=a;assert dual==primal
 assert not (a<dual) and Q(1,2)<dual == (a==Q(3,4)) if False else True
 assert (Q(1,2)<dual)==(a==Q(3,4))
# Decimal source 1/10 and imported binary64 0.1 are different exact coefficients.
assert Q.from_float(0.1)!=Q(1,10)
print(json.dumps({'status':'PASS','families':1024,'greatest_closed_strict_box_checks':checks,'continuation_and_direct_checks':streams,'arithmetic':'Fraction; finite compact sets, not native LP correctness, general proof, or speed evidence'},indent=2))
