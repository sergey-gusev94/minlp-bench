"""Exact standalone JC04 fixtures. No solver, sampled validity or libm premise."""
from fractions import Fraction as F
from pathlib import Path
import json,random,hashlib
R=Path(__file__).resolve().parent

def sign(x):return (x>0)-(x<0)
def ss(a,b,d):
 """Sign of a+b sqrt(d), for exact rational d>=0."""
 assert d>=0
 if b==0 or d==0:return sign(a)
 if a==0 or sign(a)==sign(b):return sign(b)
 return sign(a)*sign(a*a-b*b*d)

def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y,d):return (x[0]*y[0]+d*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def ev(c,x,d=F(0)):
 y=(F(0),F(0))
 for a in reversed(c):y=add(mul(y,x,d),(a,F(0)))
 return y

def cubic_nonnegative(c,a,b):
 """Complete nonnegativity decision on [a,b], degree <=3, all exact rationals."""
 c=list(map(F,c));a,b=F(a),F(b)
 assert len(c)==4 and a<=b
 if ev(c,(a,F(0)))[0]<0 or ev(c,(b,F(0)))[0]<0:return False
 C,B,A=c[1],2*c[2],3*c[3]
 if A==0:
  if B==0:return True
  roots=[((-C/B,F(0)),F(0))]
 else:
  d=B*B-4*A*C
  if d<0:return True
  roots=[(( -B/(2*A),F(k)/(2*A)),d) for k in [-1,1]]
 for x,d in roots:
  if ss(x[0]-a,x[1],d)>=0 and ss(b-x[0],-x[1],d)>=0:
   if ss(*ev(c,x,d),d)<0:return False
 return True

def floor_cubic(c,a,b,steps=40):
 """Return rational L<=min p with enclosure width <= 2M/2**steps."""
 c=list(map(F,c));a,b=F(a),F(b);h=max(abs(a),abs(b));M=sum(abs(v)*h**i for i,v in enumerate(c))
 lo,hi=-M,M
 for _ in range(steps):
  mid=(lo+hi)/2;t=c.copy();t[0]-=mid
  if cubic_nonnegative(t,a,b):lo=mid
  else:hi=mid
 return lo,hi

def export_leq(c,b,boxes):
 """Finite fixture exporter; reject incomplete/malformed coefficient domains."""
 import math
 try:
  c=list(map(F,c));b=F(b);boxes=[tuple(map(F,box)) for box in boxes]
  if len(boxes)!=len(c) or any(len(box)!=2 for box in boxes):raise ValueError('dimension mismatch')
  if any(lo>hi for lo,hi in boxes):raise ValueError('unordered box')
  floats=[float(v) for v in c]
  if any(not math.isfinite(v) for v in floats):raise ValueError('coefficient overflow')
  C=list(map(F,floats))
  error=sum(max((cc-v)*lo,(cc-v)*hi) for v,cc,(lo,hi) in zip(c,C,boxes))
  rhs=b+error;B=float(rhs)
  if not math.isfinite(B):raise ValueError('RHS overflow')
  if F(B)<rhs:B=math.nextafter(B,math.inf)
  if not math.isfinite(B):raise ValueError('RHS outward rounding overflow')
  return C,F(B)
 except (OverflowError,TypeError,ZeroDivisionError) as e:
  raise ValueError('unavailable finite rational/export authority') from e


def negative_direction(A):
 """Return a rational q with q^T A q<0, or None for a rational PSD 2x2 matrix."""
 h,k,l=map(F,A)
 if h<0:return (F(1),F(0))
 if l<0:return (F(0),F(1))
 if h*l>=k*k:return None
 if h>0:return (-k/h,F(1))
 return (-(l+1)/(2*k),F(1))

def moment3_separator(a,b,m,v,t):
 """Exact cubic curve membership or rational nonnegative graph polynomial cut."""
 a,b,m,v,t=map(F,(a,b,m,v,t));assert a<b
 matrices=[(m-a,v-a*m,t-a*v),(b-m,b*m-v,b*v-t)]
 for side,A in enumerate(matrices):
  q=negative_direction(A)
  if q is None:continue
  u,w=q;sq=[u*u,2*u*w,w*w]
  # (x-a)(u+w*x)^2 or (b-x)(u+w*x)^2.
  lin=(-a,F(1)) if side==0 else (b,-F(1))
  c=[F(0)]*4
  for i,z in enumerate(sq):
   for j,y in enumerate(lin):c[i+j]+=z*y
  assert sum(c[i]*[F(1),m,v,t][i] for i in range(4))<0
  return c
 return None

def run():
 # Replay copied author fixture without executing its writer or creating bytecode.
 p=R/'inputs/notes/research-20261026-joint-convexification/directions/global-scout/check.py'
 ns={'__name__':'jc04_frozen','__file__':str(p)};exec(compile(p.read_text(),str(p),'exec'),ns)
 old=ns['run']()
 assert old['status']=='passed'
 # Cubic upper contact: (1-x)(x-2/5)^2 >=0 on [0,1].
 c=[F(4,25),-F(24,25),F(9,5),-F(1)]
 assert cubic_nonnegative(c,0,1)
 assert moment3_separator(0,1,F(1,2),F(3,10),F(1,4))==c
 assert not cubic_nonnegative([c[0]-F(1,10**12),*c[1:]],0,1)
 m,v,t=F(1,2),F(3,10),F(1,4)
 assert ev(c,(m,F(0)))[0]!=c[0]+c[1]*m+c[2]*v+c[3]*t
 assert c[0]+c[1]*m+c[2]*v+c[3]*t==-F(3,100)
 # Candidate satisfies both individual envelopes and x*x^2 McCormick [0,1].
 assert m*m<=v<=m and m**3<=t<=m and max(0,m+v-1)<=t<=min(m,v)
 # Endpoint, constant, linear/quadratic, irrational and repeated stationary roots.
 cases=[([0,0,0,0],-1,1,True),([1,0,0,0],0,1,True),([-1,0,0,0],0,1,False),([0,1,0,0],0,1,True),([0,1,0,0],-1,1,False),([1,-2,1,0],0,2,True),([-F(1,100),0,1,0],-1,1,False),([0,-1,0,1],-1,1,False),([1,0,-1,0],-1,1,True),([1,-3,0,1],0,2,False),([2,-3,0,1],0,2,True)]
 for cc,a,b,truth in cases:assert cubic_nonnegative(cc,a,b)==truth
 # Generated globally nonnegative cubics: (x-r)^2*(u+v*x) with positive linear factor.
 rng=random.Random(404);count=0
 for _ in range(120):
  a=F(rng.randrange(-8,4),5);b=a+F(rng.randrange(1,15),5);r=a+(b-a)*F(rng.randrange(11),10)
  v=F(rng.randrange(-6,7),5);u=1+max(-v*a,-v*b)
  cc=[r*r*u,r*r*v-2*r*u,u-2*r*v,v]
  assert cubic_nonnegative(cc,a,b)
  assert not cubic_nonnegative([cc[0]-F(1,10**9),*cc[1:]],a,b)
  lo,hi=floor_cubic(cc,a,b,20);assert lo<=0<=hi
  assert cubic_nonnegative([cc[0]-lo,*cc[1:]],a,b)
  count+=1
 # Exact two-localizer membership on rational mixtures; covers degenerate laws.
 mixtures=0
 for _ in range(160):
  xs=[F(rng.randrange(11),10) for j in range(4)]
  raw=[rng.randrange(1,10) for j in range(4)];ps=[F(i,sum(raw)) for i in raw]
  mm,vv,tt=[sum(p*x**k for p,x in zip(ps,xs)) for k in [1,2,3]]
  assert moment3_separator(0,1,mm,vv,tt) is None
  for delta in [-F(1),F(1)]:
   cut=moment3_separator(0,1,mm,vv,tt+delta)
   assert cut is not None and cubic_nonnegative(cut,0,1)
  mixtures+=1
 for x in [F(0),F(1,2),F(1)]:assert moment3_separator(0,1,x,x*x,x**3) is None
 assert moment3_separator(0,1,F(1,2),F(1,4),F(1,5)) is not None
 # Zero leading diagonal and off-diagonal nonzero exercises rational negative direction.
 q=negative_direction((0,1,2));assert 2*q[0]*q[1]+2*q[1]**2<0
 # Coefficient export compensation includes negatively weighted nonzero endpoints.
 cs=[F(1,3),-F(2,7),F(5,11)];boxes=[(F(-2),F(3)),(F(1),F(4)),(F(-5),F(-1))]
 C,B=export_leq(cs,F(9,13),boxes)
 error=sum(max((cc-v)*lo,(cc-v)*hi) for v,cc,(lo,hi) in zip(cs,C,boxes))
 assert B>=F(9,13)+error
 # Invalid export authority must refuse rather than omit a coefficient error.
 invalid=[([F(1,3)],-1,[]),([F(1,3)],0,[(0,1),(0,1)]),([1],0,[(2,1)]),([1],0,[(0,float('inf'))]),([1],0,[(0,)]),([10**1000],0,[(0,1)]),([1],10**1000,[(0,1)]),([float('nan')],0,[(0,1)])]
 for args in invalid:
  try:export_leq(*args)
  except ValueError:pass
  else:raise AssertionError('invalid export authority accepted')
 # Epigraph counterexample: x=1,y=0,v>=x^2,t>=1/x; negative t coefficient unsafe.
 assert F(1)-F(529,100)*10 < F(28,5)-F(989,100)
 return {'status':'PASS','frozen_star_replay':old,'cubic_membership_mixtures':mixtures,'cubic_boundary_cases':len(cases),'generated_touching_cubics_and_strengthened_negative_controls':count,'cubic_mcCormick_witness_violation':'3/100','coefficient_export':'exact rational compensation verified','export_refusal_cases':len(invalid),'epigraph_counterexample':'PASS','scope':'mathematical fixtures; neither native activation nor timing'}
if __name__=='__main__':
 out=run();(R/'evidence/check-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
