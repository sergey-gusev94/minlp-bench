import importlib.util
from random import Random
import numpy as np
from discopt import Model
from discopt.modeling.core import BinaryOp, Constant
from discopt._relax.milp_relaxation import _separable_objective_lower_bound
p='/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/discopt/python/discopt/_relax/separable_refusal.py'
spec=importlib.util.spec_from_file_location('prior_separable',p); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
m=Model('audit');x=[m.continuous(f'x{i}',lb=-1,ub=1) for i in range(32)]
vars={id(v):i for i,v in enumerate(x)}
r=Random(20261027); count=0;declined=0
for repeat in range(300):
 def affine():
  out=Constant(r.choice([-4,-2,-1,0,1,2,4])/8)
  for k in range(r.randrange(2,9)):
   out=BinaryOp('+',out,BinaryOp('*',Constant(r.choice([-4,-2,-1,0,1,2,4])/8),r.choice(x)))
  return out
 a,b=affine(),affine()
 term=BinaryOp('*',a,b) if repeat%2 else BinaryOp('**',a,Constant(2))
 if repeat%3==0:term=BinaryOp('/',term,Constant(2))
 env=mod.dyadic_envelope(term,vars,True)
 if env is None:continue
 z,l,rr,bb=env[3]
 if bb-l-rr+z==0:continue
 try:old=_separable_objective_lower_bound(term,m,np.full(32,-1.),np.full(32,1.),True)
 except RecursionError:
  declined+=1;continue
 assert old is None,(repeat,old)
 count+=1
print(f'{count} nonzero mixed witnesses all led to legacy None; {declined} recursion refusals')
# Small exact coefficients are not dropped by this baseline matcher.
term=BinaryOp('*',BinaryOp('*',Constant(2.0**-900),x[0]),x[1])
print('tiny witness result:',_separable_objective_lower_bound(term,m,np.full(32,-1.),np.full(32,1.),True))
