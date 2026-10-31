"""Independent review probe: frozen legacy matcher plus candidate helper by path."""
import importlib.util
import json
import os
from fractions import Fraction
from pathlib import Path
from random import Random
import sys
import numpy as np
import discopt.modeling as dm
from discopt.modeling.core import BinaryOp as B, Constant as C, SumOverExpression as S, UnaryOp as U, Variable
from discopt._relax import milp_relaxation as old

p=Path('/home/sgusev/worktrees/minlp-separable-refusal/python/discopt/_relax/separable_refusal.py')
spec=importlib.util.spec_from_file_location('independent_candidate_guard',p)
g=importlib.util.module_from_spec(spec);sys.modules[spec.name]=g;spec.loader.exec_module(g)
assert 'worktrees' not in old.__file__, old.__file__
m=dm.Model('independent-review');x=[m.continuous('x'+str(i),lb=-1,ub=1) for i in range(64)]
indices={id(v):i for i,v in enumerate(x)}
lo=np.full(64,-1.);hi=np.ones(64)
def bound(t,expand=True):return old._separable_objective_lower_bound(t,m,lo,hi,expand_powers=expand)
def guard(t):return g.futile_separable_expansion(t,m,expansion_limit=1<<20)
def add(a,b):
 d=dict(a)
 for k,v in b.items():d[k]=d.get(k,Fraction())+v
 return {k:v for k,v in d.items() if v}
def mul(a,b):
 d={}
 for ka,va in a.items():
  for kb,vb in b.items():
   key=tuple(sorted(ka+kb));d[key]=d.get(key,Fraction())+va*vb
 return {k:v for k,v in d.items() if v}
def poly(t):
 if type(t) is C:return {():Fraction(float(t.value))}
 if type(t) is Variable:return {(indices[id(t)],):Fraction(1)}
 if type(t) is S:
  d={}
  for a in t.terms:d=add(d,poly(a))
  return d
 if type(t) is U:return {k:-v for k,v in poly(t.operand).items()}
 a=poly(t.left)
 if t.op=='**':
  n=int(float(t.right.value));out={():Fraction(1)}
  for _ in range(n):out=mul(out,a)
  return out
 b=poly(t.right)
 if t.op=='+':return add(a,b)
 if t.op=='-':return add(a,{k:-v for k,v in b.items()})
 if t.op=='*':return mul(a,b)
 if t.op=='/':return {k:v/b[()] for k,v in a.items()}
 raise AssertionError(t.op)
def exact_lanes(d):
 return [sum(v for k,v in d.items() if all(lane==3 or (lane==1 and i%2==0) or (lane==2 and i%2==1) for i in k)) for lane in range(4)]
def balanced(terms):
 while len(terms)>1:terms=[B('+',terms[i],terms[i+1]) for i in range(0,len(terms),2)]
 return terms[0]
rng=Random(173951)
admitted=0;opaque=0
for case in range(72):
 def affine():
  terms=[]
  for i in range(64):
   t=B('*',C(rng.choice([-4,-3,-2,-1,1,2,3,4])/8),x[rng.randrange(64)])
   if case%6==1:t=B('**',t,C(1))
   if case%6==2:t=U('neg',t)
   terms.append(t)
  return S(terms) if case%6==3 else balanced(terms)
 a=affine();b=a if case%2==0 else affine()
 t=B('**',a,C(2)) if case%2==0 else B('*',a,b)
 if case%4==0:t=B('/',t,C(-8))
 if case%6==4:t=B('*',t,B('**',B('+',x[0],x[1]),C(0)))
 if case%6==5:t=B('*',t,B('+',B('*',C(0),B('**',x[1],C(0))),C(1)))
 capture=g._capture(t,indices,1<<20);oracle=exact_lanes(poly(t))
 assert [Fraction(v,1<<capture.denominator) for v in capture.values]==oracle,case
 mixed=oracle[3]-oracle[1]-oracle[2]+oracle[0]
 assert guard(t)==bool(mixed),case
 if guard(t):
  assert bound(t) is None,case
  admitted+=1;opaque+=case%6==3
# Tiny exact coefficient, syntactic cancellation, zero envelope, and division limits.
base=balanced(x)
square=B('**',base,C(2))
assert guard(B('/',square,C(2.**900))) and bound(B('/',square,C(2.**900))) is None
assert not guard(B('/',square,C(2.**901)))
assert not guard(B('*',square,B('*',C(0),C(2.**54))))
assert not guard(B('*',square,B('-',C(1),C(1))))
assert not guard(B('*',square,B('**',B('*',x[0],x[1]),C(2))))
# A small shared DAG can exceed the actual legacy budget and retain a useful square.
a=B('+',x[0],x[1])
for _ in range(10):a=B('+',a,B('**',a,C(1)))
oversized=B('**',a,C(2))
assert g._capture(oversized,indices,1<<20).occurrences>1<<20
assert not guard(oversized)
assert bound(oversized)==0.0
# Accepted legacy bounds stay outside refusal; both usual and unusual separable cases.
accepted=[B('**',B('-',x[0],C(2)),C(2)), B('*',C(0),x[0]),
 B('*',C(3),B('**',x[0],C(2))),B('**',balanced([x[0]]*64),C(2)),oversized]
for t in accepted:
 assert bound(t) is not None
 assert not guard(t)
# No expansion mode retains its square bound.
assert bound(square,False)==0.
print(json.dumps(dict(legacy_module=old.__file__,random_cases=72,admitted=admitted,opaque_admitted=opaque,accepted_preserved=len(accepted),oversized_square_bound=bound(oversized),tiny_dyadic='passed'),indent=2))
