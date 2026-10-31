"""Exact IM07 research checks. No native optimization; no assert authority.

Uses the snapshotted existing producer/replay against the frozen baseline
modeling classes. The original syntax evaluator below is independent of both
category algorithms and the package's capture/evaluate/feasible routines.
"""
from pathlib import Path
from fractions import Fraction as Q
from dataclasses import replace
from itertools import product
from math import isqrt
import json,time
import discopt.modeling as dm
from discopt.modeling.core import Variable,Constant,BinaryOp,UnaryOp,SumOverExpression
from chain_certificates import products as oracle
from chain_certificates._scope import Refusal
OUT=Path(__file__).resolve().parent
checks=[]
def require(pred,msg):
 if not pred:raise RuntimeError(msg)
 checks.append(msg)
def sqrtq(v):
 a,b=isqrt(v.numerator),isqrt(v.denominator)
 if a*a!=v.numerator or b*b!=v.denominator:raise ValueError('nonrational root')
 return Q(a,b)
def ev(e,point,index):
 if type(e) is Constant:return Q(float(e.value))
 if type(e) is Variable:return point[index[id(e)]]
 if type(e) is SumOverExpression:return sum((ev(t,point,index)for t in e.terms),Q(0))
 if type(e) is UnaryOp and e.op in ('neg','-'):return -ev(e.operand,point,index)
 if type(e) is not BinaryOp:raise ValueError('independent unsupported syntax')
 a,b=ev(e.left,point,index),ev(e.right,point,index)
 if e.op=='+':return a+b
 if e.op=='-':return a-b
 if e.op=='*':return a*b
 if e.op=='/':return a/b
 if e.op=='**' and b==Q(1,2):return sqrtq(a)
 if e.op=='**' and b in (0,1,2):return a**int(b)
 raise ValueError('independent unsupported operator')
def original_replay(m,point,omit=()):
 ix={id(v):i for i,v in enumerate(m._variables)}
 ok=all(Q(float(v.lb))<=t<=Q(float(v.ub))and(v.var_type!=dm.VarType.BINARY or t in (0,1))for v,t in zip(m._variables,point))
 rows=[]
 for i,r in enumerate(m._constraints):
  value=ev(r.body,point,ix)-Q(r.rhs)
  valid=value<=0 if r.sense=='<=' else value>=0 if r.sense=='>=' else value==0
  rows.append(dict(index=i,value=str(value),feasible=valid,omitted=i in omit))
  if i not in omit:ok=ok and valid
 return ok,ev(m._objective.expression,point,ix),rows

def fixture(n=2,R=4,K=1,weights=None,charges=None,signed=False,maximize=False):
 m=dm.Model();z=m.continuous('z',lb=-1 if signed else 0,ub=1)
 blocks=[];weights=weights or [1]*n;charges=charges or [-i/2 for i in range(n)]
 obj=7-z*z
 for i,w in enumerate(weights):
  cap=4/w;x=m.continuous('x'+str(i),lb=0,ub=cap);y=m.continuous('y'+str(i),lb=-cap if signed else 0,ub=cap);b=m.binary('b'+str(i))
  m.subject_to(y==x*z);m.subject_to(x<=cap*b)
  obj=obj+(i+1)*x**.5-i*x+(1-3*i)*y+charges[i]*b;blocks.append((x,y,b))
 m.subject_to(sum(b for x,y,b in blocks)<=K);m.subject_to(sum(w*x for w,(x,y,b)in zip(weights,blocks))==R)
 (m.maximize if maximize else m.minimize)(-obj if maximize else obj)
 return m,z,blocks

def prepare(m,**kw):return oracle.prepare(m,deadline=time.perf_counter()+10,**kw)
def reject(m,p):
 try:oracle.verify(m,p,deadline=time.perf_counter()+10)
 except Refusal:return True
 return False
receipts=[]
# Exact producer enumeration, independent package count-DP replay, independent
# original syntax replay, and an independent allocation-grid lower comparison.
for n in (1,2,3,4):
 for R in (0,1,4,5):
  if R>4*n:continue
  K=n;weights=[1 if i%2==0 else 4 for i in range(n)]
  m,z,bs=fixture(n,R,K,weights,signed=True)
  out=prepare(m);require(out.authority=='exact_optimum',f'roundtrip n={n} R={R}')
  require(oracle.verify(m,out.certificate,deadline=time.perf_counter()+10)==out,f'DP agrees n={n} R={R}')
  ok,value,rows=original_replay(m,out.point)
  require(ok and value==out.bound,f'independent original replay n={n} R={R}')
  # This is a finite regression sample, not the proof of continuum coverage.
  values=[];ix={id(v):i for i,v in enumerate(m._variables)}
  for ts in product((0,1,4),repeat=n):
   if sum(ts)!=R:continue
   for bits in product((0,1),repeat=n):
    if sum(bits)>K or any(t>4*b for t,b in zip(ts,bits)):continue
    for zz in (Q(-1),Q(0),Q(1)):
     pt=[zz]
     for t,w,b in zip(ts,weights,bits):pt.extend((Q(t,w),Q(t,w)*zz,Q(b)))
     values.append(ev(m._objective.expression,tuple(pt),ix))
  require(bool(values) and min(values)==out.bound,f'independent allocation sample n={n} R={R}')
  receipts.append(dict(n=n,R=R,bound=str(out.bound),point=list(map(str,out.point)),rows=rows))
# Original minimum -5/2; omitted x1<=0 forces alternative full item, value 9.
m,_,bs=fixture();m.subject_to(bs[1][0]<=0);om=(len(m._constraints)-1,)
a=prepare(m,omitted_indices=om)
require(a.authority=='lower_bound' and a.bound==Q(-5,2) and a.point is None,'omitted row lower-only, complete objective constant retained')
ok,value,rows=original_replay(m,a.certificate.core_point,om)
require(ok and value==a.bound and not rows[-1]['feasible'],'independent core replay exposes omitted original violation')
require(reject(m,replace(a.certificate,authority='exact_optimum',original_point=a.certificate.core_point)),'forged original completion rejected')
pt=tuple(map(Q,(0,4,0,1,0,0,0)))
ok,val,_=original_replay(m,pt);require(ok and val==9,'alternative original feasible point; omitted winner never infeasibility')
receipts.append(dict(case='omitted',floor=str(a.bound),original_feasible_value=str(val),rows=rows))
# Negative fixed charge at zero throughput must retain empty-on.
m,z,_=fixture(R=0);z.lb=z.ub=0;a=prepare(m)
require(a.bound==Q(13,2) and a.point[-1]==1,'zero-resource empty-on beats all-off 7')
# Maximization is minimization normalization once, retaining constants.
m,_,_=fixture(maximize=True);a=prepare(m)
require(a.authority=='exact_optimum' and a.bound==Q(5,2),'maximize-of-negative sense and offset')
# Coherent data/floor corruption, source mutation and stronger domain guards.
m,_,_=fixture();a=prepare(m);require(reject(m,replace(a.certificate,normalized_floor=a.bound+1)),'forged floor rejected')
old=m._objective;m.minimize(old.expression+1)
require(reject(m,a.certificate),'changed complete objective rejected')
m,z,bs=fixture();bs[0][1].ub=1;require(prepare(m).authority=='none','restrictive product upper bound refuses')
m,z,bs=fixture(signed=True);bs[0][1].lb=0;require(prepare(m).authority=='none','restrictive signed product lower bound refuses')
m,_,_=fixture(R=2);require(prepare(m).authority=='none','irrational category root refuses')
m,z,_=fixture();m.minimize(m._objective.expression+2*z*z);require(prepare(m).authority=='none','convex state refuses')
m,_,_=fixture(n=8,R=13,K=8);a=prepare(m)
require(a.authority=='none' and a.bound is None and 'work or deadline' in a.reason,'exponential producer exhaustion publishes no partial floor')
# A positive shift must contribute at x=0, for off and empty-on alike.
for R,expected in ((0,Q(6)),(7,Q(15))):
 m=dm.Model();z=m.continuous('z',lb=-1,ub=1);x=m.continuous('x',lb=0,ub=16);y=m.continuous('y',lb=-16,ub=16);b=m.binary('b')
 m.subject_to(y==x*z);m.subject_to(x<=16*b);m.subject_to(b<=1);m.subject_to(x==R)
 m.minimize(5-z*z+2*(9+x)**.5+3*x+2*y-4*b)
 a=prepare(m);require(a.authority=='exact_optimum' and a.bound==expected,f'shifted baseline R={R}')
 ok,v,rs=original_replay(m,a.point);require(ok and v==expected,f'shifted independent original replay R={R}')
 receipts.append(dict(case='shifted',R=R,bound=str(a.bound),rows=rs))
# Historical interval corner counterexample: include the residual sink.
def negative_cycle(edges):
 nodes=set(v for a,b,c in edges for v in (a,b));dist={v:Q(0) for v in nodes}
 for _ in nodes:
  changed=False
  for a,b,c in edges:
   if dist[b]>dist[a]+c:dist[b]=dist[a]+c;changed=True
  if not changed:return False
 return changed
edges=[('off','item',Q(0)),('item','full',Q(-2)),('full','on',Q(0)),('on','sink',Q(0)),('sink','off',Q(0))]
require(negative_cycle(edges),'interval corner full residual rejects suboptimal off')
require(not negative_cycle([e for e in edges if 'sink' not in e[:2]]),'deleting sink hides improving corner cycle')
result=dict(status='PASS',checks=len(checks),labels=checks,receipts=receipts,scope='constructed exact research fixtures; no official activation, native solving, or performance claim')
(OUT/('checks-optimized.json' if not __debug__ else 'checks.json')).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(checks),fixtures=len(receipts),optimized=not __debug__)))
