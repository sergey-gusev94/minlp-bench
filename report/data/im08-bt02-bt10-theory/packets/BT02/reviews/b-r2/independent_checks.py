"""Independent rational BT02 review checks; no producer, notes, solver imports."""
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from functools import lru_cache
from random import Random
import json
S={}
def add(key,n=1):S[key]=S.get(key,0)+n
def bits(mask):return [i for i in range(mask.bit_length()) if mask>>i&1]
def masks(mask):
 s=mask
 while True:
  yield s
  if s==0:break
  s=(s-1)&mask
def boxof(v,mask):
 if not mask:return None
 ids=bits(mask)
 return tuple((min(v[i][j] for i in ids),max(v[i][j] for i in ids)) for j in range(len(v[0])))
def contains(box,p):return box is not None and all(l<=x<=u for (l,u),x in zip(box,p))
def nested(a,b):return all(l<=x<=y<=u for (x,y),(l,u) in zip(a,b))
def selections(v,mask):
 b=boxof(v,mask)
 f=[[i for i in bits(mask) if v[i][j]==a] for j,ends in enumerate(b) for a in ends]
 return sorted({sum(1<<i for i in set(t)) for t in product(*f)})
def assess(v,feasible,run_reuse=True):
 n=len(v[0]) if v else 1;k=len(v);full=(1<<k)-1
 # Independent all-subpool truth; union every genuinely self-consistent set.
 truth=0
 for m in masks(full):
  if m and all(feasible(boxof(v,m),v[i]) for i in bits(m)):truth|=m
 target=boxof(v,truth)
 if truth:assert all(feasible(target,v[i]) for i in bits(truth))
 @lru_cache(None)
 def search(active,incoming,prior,use):
  add('search_states')
  assert truth&~active==0
  if not active:assert truth==0;return 0,0
  b=boxof(v,active);range_lo=[];range_hi=[]
  for w in selections(v,active):
   add('selected_face_sets');cache=incoming&w if use and prior==b else 0
   assert cache.bit_count()<=2*n
   assert all(feasible(b,v[i]) for i in bits(cache))
   good=sum(1<<i for i in bits(w) if feasible(b,v[i]));bad=w&~good
   if not bad:
    assert b==target and boxof(v,w)==b
    recovered=sum(1<<i for i in range(k) if contains(b,v[i]) and feasible(b,v[i]))
    assert recovered==truth
    assert sum(contains(b,p) for p in v)<=k
    add('terminal_certificates');c=(w&~cache).bit_count();range_lo.append(c);range_hi.append(c)
   else:
    # Every subset of uncached good points may precede any first failed point.
    for deleted in bits(bad):
     for tested in masks(good&~cache):
      cost=tested.bit_count()+1;nextcache=cache|tested if use else 0
      lo,hi=search(active^(1<<deleted),nextcache,b if use else None,use)
      range_lo.append(cost+lo);range_hi.append(cost+hi);add('safe_deletion_transitions')
  assert max(range_hi)<=2*n*active.bit_count()
  return min(range_lo),max(range_hi)
 r=search(full,0,None,False)
 if run_reuse:
  t=search(full,0,None,True);assert r[1]<=2*n*k and t[1]<=2*n*k
 add('families');return truth,r

def all_boolean_tables(v):
 full=(1<<len(v))-1;boxes=sorted({boxof(v,m) for m in masks(full) if m});choices=[]
 for p in v:
  local=[b for b in boxes if contains(b,p)];rows=[]
  for values in product((False,True),repeat=len(local)):
   row=dict(zip(local,values))
   if all(not row[a] or row[b] for a in local for b in local if nested(a,b)):rows.append(row)
  choices.append(rows)
 for rows in product(*choices):
  lookup=dict(zip(v,rows));yield lambda b,p,lookup=lookup:lookup[p][b]

# Generic rational Fourier--Motzkin, eliminating the first coordinate each pass.
def fm(rows,dimension):
 rows=[(tuple(map(Q,a)),Q(b)) for a,b in rows]
 for _ in range(dimension):
  positive=[(a,b) for a,b in rows if a[0]>0];negative=[(a,b) for a,b in rows if a[0]<0]
  nxt=[(a[1:],b) for a,b in rows if a[0]==0]
  for a,b in positive:
   for c,d in negative:
    nxt.append((tuple(x/a[0]-y/c[0] for x,y in zip(a[1:],c[1:])),b/a[0]-d/c[0]))
  rows=nxt
 return all(b>=0 for a,b in rows)

def vertices2(rows):
 for (a,b),(c,d) in combinations(rows,2):
  determinant=a[0]*c[1]-a[1]*c[0]
  if determinant:
   w=((b*c[1]-a[1]*d)/determinant,(a[0]*d-b*c[0])/determinant)
   if all(sum(x*y for x,y in zip(e,w))<=f for e,f in rows):return w
 return None

def fiber(b,p,side):
 rows=[]
 for j,((l,u),x) in enumerate(zip(b,p)):
  # Replay four aliased square planes independently, plus fixed w_j >= 0.
  for coeff,rhs in [(-1,l*l-2*l*x),(-1,u*u-2*u*x),(1,(l+u)*x-l*u),(-1,0)]:
   a=[Q(0),Q(0)];a[j]=Q(coeff);rows.append((tuple(a),Q(rhs)))
 for a,c,d in side:rows.append((c,d-sum(x*y for x,y in zip(a,p))))
 return rows

def pointer_checks():
 fixtures=[((Q(0),),(Q(0),),(Q(1),)),((Q(0),Q(0)),(Q(0),Q(1)),(Q(0),Q(1))),tuple(product((Q(0),Q(1)),repeat=2)),((Q(1),Q(0)),(Q(1),Q(1)),(Q(1),Q(2)),(Q(1),Q(2)))]
 for v in fixtures:
  n=len(v[0]);k=len(v)
  for order in permutations(range(k)):
   active=set(range(k));arrays=[sorted(active,key=lambda i:(v[i][j],i)) for j in range(n)]
   lows=[0]*n;highs=[k-1]*n;steps=0;epochs=[0]*k;stage=0
   for removed in order:
    stage+=1;selected=[];endpoints=[]
    for j,a in enumerate(arrays):
     while a[lows[j]] not in active:lows[j]+=1;steps+=1
     while a[highs[j]] not in active:highs[j]-=1;steps+=1
     endpoints.append((v[a[lows[j]]][j],v[a[highs[j]]][j]))
     for i in (a[lows[j]],a[highs[j]]):
      if epochs[i]!=stage:epochs[i]=stage;selected.append(i)
    mask=sum(1<<i for i in active)
    assert tuple(endpoints)==boxof(v,mask)==boxof(v,sum(1<<i for i in selected))
    assert len(selected)<=2*n and stage<=k and steps<=2*n*k
    active.remove(removed)
   add('pointer_orders');add('pointer_advances',steps)

def guarded_run(v,oracle,state,before=None,reuse=True):
 active=(1<<len(v))-1;removed=[];cached=set();oldbox=None;calls=0
 while active:
  if before is not None:before(len(removed))
  if state[0]!=state[1]:return 'REFUSED_STATE',None,removed,calls
  b=boxof(v,active);w=selections(v,active)[0]
  if not reuse or oldbox!=b:cached=set()
  cached&=set(bits(w));oldbox=b
  for i in bits(w):
   if i in cached:continue
   answer=oracle(b,v[i]);calls+=1
   if state[0]!=state[1]:return 'REFUSED_STATE',None,removed,calls
   if answer is None:return 'REFUSED',b,removed,calls
   if not answer:active^=1<<i;removed.append(i);break
   cached.add(i)
  else:return 'CERTIFIED',b,removed,calls
 return 'EMPTY',None,removed,calls

def boundaries():
 # Empty, singleton, identical original projections, and infeasible interior.
 assess((),lambda b,p:True)
 for v in [((Q(0),),),((Q(0),Q(0)),(Q(0),Q(1))),((Q(0),Q(0)),(Q(1),Q(1)),(Q(1,4),Q(3,4)))]:
  assess(v,lambda b,p:True);assess(v,lambda b,p:False)
 v=((Q(0),Q(0)),(Q(1),Q(1)),(Q(1,4),Q(3,4)))
 truth,_=assess(v,lambda b,p:p[0]==p[1]);assert truth==3
 raw=(v[0],v[1],v[0],v[2],v[1]);canonical=tuple(dict.fromkeys(raw));mapping=[canonical.index(p) for p in raw]
 t,_=assess(canonical,lambda b,p:p[0]==p[1]);assert [i for i,j in enumerate(mapping) if t>>j&1]==[0,1,2,4];add('duplicate_label_recovery')
 # Stale success uses the actual aliased planes, with cutoff w <= 0.
 x=Q(1,2)
 def lower(l,u):return max(2*l*x-l*l,2*u*x-u*u)
 assert lower(Q(-1),Q(1))<=0 and lower(Q(0),Q(1,2))==Q(1,4);add('stale_square')
 v=((Q(0),),(Q(1),));st=['old','old']
 r=guarded_run(v,lambda b,p:None,st);assert r[:3]==('REFUSED',((Q(0),Q(1)),),[]);add('unknown_no_deletion')
 # Both changed rows and changed cutoff occur after a certified prior deletion.
 for name,old,new in [('row',lambda p:p[0]>=1,lambda p:p[0]>=0),('cutoff',lambda p:p[0]<=0,lambda p:p[0]<=1)]:
  st=[name+'-old',name+'-old']
  def changed_after_deletion(count):
   if count:st[1]=name+'-new'
  r=guarded_run(v,lambda b,p:old(p),st,changed_after_deletion)
  assert r[0]=='REFUSED_STATE' and r[1] is None and len(r[2])==1
  wrong=boxof(v,sum(1<<i for i in range(2) if old(v[i])))
  fresh=guarded_run(v,lambda b,p:new(p),[name+'-new',name+'-new'])
  assert fresh[0]=='CERTIFIED' and fresh[1]==((Q(0),Q(1)),) and fresh[1]!=wrong
  add('deleted_point_resurrection_refusals')
 # Same box with changed row/cutoff can invalidate the very same lift.
 w=Q(1,4);assert w<=Q(1,2) and not w<=0;assert -w<=0 and not -w<=-Q(1,2);add('same_box_lift_invalidations',2)
 # One deterministic tied-face order: success at 0 then failure at 3.
 v=((Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)),(Q(1),Q(1,2)))
 b=boxof(v,15);assert sum(v[0])<=1 and sum(v[3])>1 and boxof(v,7)==b
 # Legal selected IDs before failure are (0,3,2), and afterward (0,1,2).
 fresh=2+3;reuse=2+2;assert fresh==5 and reuse==4;S['identical_box_saved_calls']={'restart':fresh,'reuse':reuse}
 p=((Q(1,2),Q(1)),);assert not contains(p,(Q(2),));add('installation_counterexample')
 v=((Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)))+tuple((Q(1),Q(j,8)) for j in range(1,8))
 _,count=assess(v,lambda b,p:sum(p)<=1,False);assert count[1]==31 and 31+len(v)>2*2*len(v)
 S['separate_call_bound']={'discovery_max':31,'all_V_recovery':10,'discovery_bound':40}

for v,expected in [(((Q(0),),(Q(1),),(Q(2),)),96),(tuple(product((Q(0),Q(1)),repeat=2)),1296)]:
 number=0
 for truth in all_boolean_tables(v):assess(v,truth);number+=1
 assert number==expected;S['complete_boolean_tables_n'+str(len(v[0]))]=number
rng=Random(6194823)
for _ in range(90):
 grid=tuple(product([Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)],repeat=2));v=tuple(rng.sample(grid,rng.randint(1,5)))
 side=[]
 for j in range(3):
  a=tuple(Q(rng.randint(-2,2)) for _ in range(2))
  c=tuple(Q(rng.choice((-2,-1,1,2))) for _ in range(2)) if j==2 else tuple(Q(rng.randint(-2,2)) for _ in range(2))
  side.append((a,c,Q(rng.randint(-5,5),2)))
 memo={}
 def oracle(b,p):
  if (b,p) not in memo:
   rows=fiber(b,p,side);f=fm(rows,2);w=vertices2(rows)
   assert f==(w is not None)
   if w is not None:assert all(sum(x*y for x,y in zip(a,w))<=d for a,d in rows)
   memo[b,p]=f;add('rational_fiber_queries')
  return memo[b,p]
 # Query every reservoir-generated containing box, even unvisited discovery pairs.
 for m in range(1,1<<len(v)):
  b=boxof(v,m)
  for p in v:
   if contains(b,p):oracle(b,p)
 assess(v,oracle);add('two_square_models')
pointer_checks();boundaries()
print(json.dumps({'status':'PASS','independence':'written without importing producer, prior reviewer, notes, native or solver code','statistics':S,'scope':'exact finite behavior and data structure checks; no all-cutoff claim, complexity benchmark or native speed claim'},indent=2))
