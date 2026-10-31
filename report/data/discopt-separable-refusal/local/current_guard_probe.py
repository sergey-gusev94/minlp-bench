import importlib.util
from random import Random
import numpy as np
from discopt import Model
from discopt.modeling.core import BinaryOp, Constant
from discopt._relax.milp_relaxation import _separable_objective_lower_bound
p='/home/sgusev/worktrees/minlp-separable-refusal/python/discopt/_relax/separable_refusal.py'
spec=importlib.util.spec_from_file_location('current_separable',p); mod=importlib.util.module_from_spec(spec)
import sys;sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
m=Model('audit');x=[m.continuous(f'x{i}',lb=-1,ub=1) for i in range(32)]
r=Random(20261027); admitted=0
for repeat in range(30):
 def affine():
  terms=[BinaryOp('*',Constant(r.choice([-4,-2,-1,0,1,2,4])/8),r.choice(x)) for _ in range(64)]
  while len(terms)>1:
   terms=[BinaryOp('+',terms[i],terms[i+1]) for i in range(0,len(terms),2)]
  return terms[0]
 a,b=affine(),affine();term=BinaryOp('*',a,b) if repeat%2 else BinaryOp('**',a,Constant(2))
 if repeat%3==0:term=BinaryOp('/',term,Constant(2))
 if not mod.futile_separable_expansion(term,m,expansion_limit=1<<20):continue
 old=_separable_objective_lower_bound(term,m,np.full(32,-1.),np.full(32,1.),True)
 assert old is None,(repeat,old)
 admitted+=1
print(f'{admitted} current guard admissions all produced legacy None')
