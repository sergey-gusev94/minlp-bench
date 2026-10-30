#!/usr/bin/env python3
"""Exact, standard-library-only mathematical fixtures; no solver imports/runs."""
from fractions import Fraction as F
from itertools import combinations,product
import random,math,json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent

def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def solve(A,b):
 n=len(b);M=[list(map(F,a))+[F(v)] for a,v in zip(A,b)]
 for j in range(n):
  k=next((k for k in range(j,n) if M[k][j]),None)
  if k is None:return None
  M[j],M[k]=M[k],M[j];v=M[j][j];M[j]=[x/v for x in M[j]]
  for k in range(n):
   if k!=j:
    v=M[k][j];M[k]=[x-v*y for x,y in zip(M[k],M[j])]
 return tuple(r[-1] for r in M)

def vertices(rows,box):
 n=len(box);rr=list(rows)
 for j,(l,u) in enumerate(box):
  e=[F(0)]*n;e[j]=F(1);rr.append((tuple(e),u));rr.append((tuple(-x for x in e),-l))
 out=set()
 for inds in combinations(range(len(rr)),n):
  p=solve([rr[k][0] for k in inds],[rr[k][1] for k in inds])
  if p is not None and all(dot(a,p)<=b for a,b in rr):out.add(p)
 return out

def support(rows,box,c):
 ps=vertices(rows,box)
 return None if not ps else max(dot(c,p) for p in ps)
def dual(rows,box,c,lam):
 if len(rows)!=len(lam) or any(v<0 for v in lam):raise ValueError('multiplier')
 q=[c[j]-sum((v*a[j] for (a,b),v in zip(rows,lam)),F(0)) for j in range(len(c))]
 D=sum((b*v for (a,b),v in zip(rows,lam)),F(0))
 for qj,(l,u) in zip(q,box):
  if not qj:continue
  if l is None or u is None:raise ValueError('residual support')
  D+=max(qj*l,qj*u)
 return D,q

def feasible(rows,box,p):return all(l<=x<=u for x,(l,u) in zip(p,box)) and all(dot(a,p)<=b for a,b in rows)
def omit(rows,box,c,lam,p,eps,scope=True,complete=True,ids=True):
 if not(scope and complete and ids) or eps<0:return False
 try:D,q=dual(rows,box,c,lam)
 except ValueError:return False
 return feasible(rows,box,p) and D-dot(c,p)<=eps

def mc(box,i,j,k,corner):
 a,b=corner;s=1 if a==b else -1
 alpha=box[i][a];beta=box[j][b];r=[F(0)]*len(box)
 r[i]+=s*beta;r[j]+=s*alpha;r[k]-=s
 return tuple(r),s*alpha*beta

def repair(rows,box,p,j):
 l,u=box[j]
 if any(not(lk<=p[k]<=uk) for k,(lk,uk) in enumerate(box) if k!=j):return None
 for a,b in rows:
  rhs=b-sum((a[k]*p[k] for k in range(len(p)) if k!=j),F(0))
  if a[j]>0:u=min(u,rhs/a[j])
  elif a[j]<0:l=max(l,rhs/a[j])
  elif rhs<0:return None
 if l>u:return None
 pp=list(p);pp[j]=min(u,max(l,p[j]));return tuple(pp)

class Cache:
 def __init__(self,rows,box,c,lam,p):
  self.rows=dict(rows);self.box=list(box);self.c=list(c);self.lam=dict(lam);self.p=p
  self.s=sum((self.lam.get(r,F(0))*b for r,(a,b) in self.rows.items()),F(0))
  self.q=[c[j]-sum((self.lam.get(r,F(0))*a[j] for r,(a,b) in self.rows.items()),F(0)) for j in range(len(c))]
  self.slack={r:b-dot(a,p) for r,(a,b) in self.rows.items()};self.visits=0
 def row(self,r,new):
  old=self.rows.get(r,((F(0),)*len(self.c),F(0)));w=self.lam.get(r,F(0));a,b=new or ((F(0),)*len(self.c),F(0))
  if w:
   self.s+=w*(b-old[1]);self.visits+=1
   for j in range(len(a)):
    if a[j]!=old[0][j]:self.q[j]-=w*(a[j]-old[0][j]);self.visits+=1
  if new is None:
   self.rows.pop(r,None);self.lam.pop(r,None);self.slack.pop(r,None)
  else:
   self.rows[r]=new;self.slack[r]=self.slack.get(r,F(0))+(b-old[1])-dot(tuple(x-y for x,y in zip(a,old[0])),self.p)
 def objective(self,c):
  self.q=[v+new-old for v,new,old in zip(self.q,c,self.c)];self.c=list(c)
 def check(self):
  rr=list(self.rows.values());ll=[self.lam.get(r,F(0)) for r in self.rows]
  D,q=dual(rr,self.box,self.c,ll);assert q==self.q
  assert D==self.s+sum((max(v*l,v*u) for v,(l,u) in zip(self.q,self.box)),F(0))
  assert all(self.slack[r]==b-dot(a,self.p) for r,(a,b) in self.rows.items())
  assert (all(s>=0 for s in self.slack.values()) and all(l<=x<=u for x,(l,u) in zip(self.p,self.box)))==feasible(rr,self.box,self.p)

rng=random.Random(1701);counts={}
def run():
 # General weak duality versus independent exact reference optimization, signed endpoints.
 nref=0;naccept=0
 for case in range(100):
  box=[(F(-2),F(3)),(F(-1),F(2)),(F(-6),F(6))]
  rows=[mc(box,0,1,2,k) for k in product((0,1),repeat=2)]
  # Complete extra affine/lift coupling rows, not just independent fibers.
  rows += [((F(1),F(1),F(1)),F(rng.randrange(1,8)))]
  lam=[F(rng.randrange(4),3) for _ in rows]
  for j,sgn in product(range(3),(-1,1)):
   c=tuple(F(sgn if k==j else 0) for k in range(3));h=support(rows,box,c);assert h is not None
   D,q=dual(rows,box,c,lam);assert D>=h;nref+=1
   p=max(vertices(rows,box),key=lambda p:dot(c,p));eps=D-dot(c,p)
   assert omit(rows,box,c,lam,p,eps);assert not omit(rows,box,c,lam,p,eps-F(1,10000));naccept+=1
 counts['exact_endpoint_reference_LPs']=nref;counts['gap_threshold_pairs']=naccept
 # Every corner and square alias; nonstationary exact gain incl initial residual and cancellation.
 nm=0
 for case in range(240):
  square=case%2==0
  old=[(F(-3),F(4)),(F(-2),F(5)),(F(-30),F(30))]
  new=[(F(rng.randrange(-3,1)),F(rng.randrange(1,5))),(F(rng.randrange(-2,1)),F(rng.randrange(1,6))),(F(-29),F(29))]
  j=0 if square else 1;corners=list(product((0,1),repeat=2))
  r0=[mc(old,0,j,2,k) for k in corners];r1=[mc(new,0,j,2,k) for k in corners]
  lam=[F(rng.randrange(5),4) for _ in r0];c=(F(1),F(-1),F(1,3))
  D0,q0=dual(r0,old,c,lam);D1,q1=dual(r1,new,c,lam)
  incidence=[[v] for v in q0];g=F(0)
  for k,w in zip(corners,lam):
   a,b=k;s=1 if a==b else -1;da=new[0][a]-old[0][a];db=new[j][b]-old[j][b]
   incidence[0].append(-w*s*db);incidence[j].append(-w*s*da);g+=w*abs(da*db)
  H=lambda q,Z:sum((max(v*l,v*u) for v,(l,u) in zip(q,Z)),F(0))
  cancel=sum(((new[i][1]-new[i][0])*min(sum((v for v in ii if v>0),F(0)),-sum((v for v in ii if v<0),F(0))) for i,ii in enumerate(incidence)),F(0))
  assert D1==D0-g-(H(q0,old)-H(q0,new))-cancel
  assert D1<=D0-g
  assert (D1<D0)==(g+(H(q0,old)-H(q0,new))+cancel>0)
  for k in corners:
   a0,b0=mc(old,0,j,2,k);a1,b1=mc(new,0,j,2,k)
   vals=[b0-dot(a0,p)-(b1-dot(a1,p)) for p in product(*[(l,u) for l,u in new])]
   a,b=k;gk=abs((new[0][a]-old[0][a])*(new[j][b]-old[j][b]));assert min(vals)>=gk
  nm+=1
 counts['matched_gain_cases']=nm
 # Event algebra across coefficient/RHS/cutoff/row/objective/support changes.
 box=[(F(-2),F(2))]*3;rows={f'r{k}':(tuple(F(rng.randrange(-2,3)) for _ in range(3)),F(4)) for k in range(7)}
 ca=Cache(rows,box,(F(1),F(0),F(0)),{r:F(k%3,2) for k,r in enumerate(rows)},(F(0),)*3)
 for event in range(150):
  r=f'r{rng.randrange(10)}'
  if event%7==0:ca.row(r,None)
  else:ca.row(r,(tuple(F(rng.randrange(-3,4),2) for _ in range(3)),F(rng.randrange(-2,8))))
  if event%3==0:ca.box[rng.randrange(3)]=(F(-rng.randrange(3)),F(rng.randrange(3)))
  if event%11==0:ca.objective(tuple(F(rng.randrange(-1,2)) for _ in range(3)))
  ca.check()
 counts['general_events']=150;counts['weighted_visits_not_total_work']=ca.visits
 # Square complete LP: all four rows, support box, cutoff; exact support independently enumerated.
 old=[(F(0),F(2)),(F(-4),F(4))];new=[(F(0),F(5,4)),(F(-4),F(4))]
 rr=lambda Z:[mc(Z,0,0,1,k) for k in product((0,1),repeat=2)]+[((F(0),F(1)),F(1))]
 r0,r1=rr(old),rr(new);lam=[F(0),F(0),F(0),F(1,4),F(1,4)];c=(F(1),F(0));p=(F(1),F(1))
 assert dual(r0,old,c,lam)[0]==F(5,4);assert dual(r1,new,c,lam)[0]==F(71,64)
 assert support(r1,new,c)==F(41,40);assert omit(r1,new,c,lam,p,F(7,64))
 assert not omit(r1,new,c,lam,p,F(7,64)-F(1,2**60));assert not omit(r1,new,c,lam,p,F(1,10))
 assert not feasible(r1,new,(F(5,4),F(1)))
 repaired=repair(r1,new,(F(1),F(0)),1);assert repaired==(F(1),F(15,16));assert feasible(r1,new,repaired)
 # Full coupling row defeats independent-fiber-only repair.
 bad=r1+[((F(0),F(1)),F(1,2))];assert repair(bad,new,(F(1),F(0)),1) is None
 # Compare one-column existence to exact sliced LP, both success and refusal cases.
 for x in [F(k,16) for k in range(21)]:
  for rows2 in [r1,bad]:
   pp=repair(rows2,new,(x,F(0)),1)
   fixed=rows2+[((F(1),F(0)),x),((F(-1),F(0)),-x)]
   h=support(fixed,new,(F(0),F(1)))
   assert (pp is not None)==(h is not None)
   if pp is not None:assert feasible(rows2,new,pp)
 counts['one_column_reference_slices']=42
 # Scope/identity/completeness and numerical refusal contracts.
 for key in ['scope','complete','ids']:
  assert not omit(r1,new,c,lam,p,F(1),**{key:False})
 assert not omit(r1,new,c,[-F(1)]*5,p,F(1))
 assert dual([],[(None,None)],[F(0)],[])[0]==0
 try:dual([],[(None,None)],[F(1,2**100)],[])
 except ValueError:pass
 else:assert False
 # Old bound is invalid for an expanded domain; invalid local row must be dropped.
 assert support([],[(F(0),F(2))],[F(1)])==2
 assert dual([((F(1),),F(1))],[(F(0),F(1))],[F(1)],[F(1)])[0]==1
 # Arbitrary replacement worsens fixed certificate despite equal feasible set.
 assert dual([((F(0),),F(1))],[(F(0),F(1))],[F(1)],[F(1)])[0]==2
 # Added row preserves dual bound but rejects witness. Zero-width and residual-zero ties.
 assert not omit([((F(1),),F(0))],[(F(0),F(1))],[F(1)],[F(0)],[F(1)],F(1))
 assert omit([],[(F(2),F(2))],[F(-1)],[],[F(2)],F(0))
 # Outward endpoint rounding. Tiny positive residual on open bound was already refused above.
 for v in [F(1,10),F(-1,10),F(71,64),F(2**100+1),F(1,2**1075)]:
  f=float(v)
  if F.from_float(f)<v:f=math.nextafter(f,math.inf)
  assert F.from_float(f)>=v
 # Integer endpoint equality predicate, same floor cell sufficient even with positive gap.
 D=F(19,10);L=F(11,10);assert D-L>0 and math.floor(D)==math.floor(L)==1
 assert math.floor(F(2))!=math.floor(L)
 # Explicit box RHS and cutoff gain, also for a nonstationary auxiliary residual.
 Z0=[(F(-2),F(4)),(F(-5),F(5))];Z1=[(F(-1),F(3)),(F(-4),F(4))]
 A=[(F(-1),F(0)),(F(1),F(0)),(F(0),F(1))]
 rr0=list(zip(A,[F(2),F(4),F(3)]));rr1=list(zip(A,[F(1),F(3),F(2)]));ww=[F(1,3),F(2,3),F(1,2)]
 V0,q=dual(rr0,Z0,[F(1),F(1)],ww);V1,qq=dual(rr1,Z1,[F(1),F(1)],ww);assert q==qq
 HH=lambda Z:sum((max(v*l,v*u) for v,(l,u) in zip(q,Z)),F(0))
 assert V1==V0-F(1,3)-F(2,3)-F(1,2)-(HH(Z0)-HH(Z1))
 # One endpoint change on a product star has full leaf-block rank.
 for m in range(1,10):
  M=[[F(3,7) if i==j else F(0) for j in range(m)] for i in range(m)]
  assert solve(M,[F(1)]*m)==(F(7,3),)*m
 counts['boundary_groups']=14
 return counts

if __name__=='__main__':
 out=run();print(json.dumps(dict(status='PASS',counts=out,authority='exact synthetic mathematical fixtures; no native speed/activation'),indent=2))
