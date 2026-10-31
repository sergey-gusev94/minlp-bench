import itertools
import json
import random
from fractions import Fraction
import numpy as np
from discopt import Model
from discopt.solvers.boolean_exact import _Budget,solve_polynomial,try_solve_boolean
from discopt.validation.feasibility import verify_point

rng=random.Random(271019)
checked=published=0
for n in range(2,9):
 for trial in range(24):
  masks=rng.sample(range(1<<n),min(30,1<<n))
  poly={m:rng.randrange(-50,51) for m in masks}
  exact=lambda bits:sum(c for m,c in poly.items() if bits&m==m)
  value,witness,stats=solve_polynomial(poly,n)
  assert value==min(exact(i) for i in range(1<<n))
  assert exact(witness)==value
  model=Model('independent-'+str(checked))
  x=[model.binary('v'+str(i)) for i in range(n)]
  expression=0
  for mask,c in poly.items():
   term=c/4
   for i in range(n):
    if mask>>i&1:term=term*x[i]
   expression=expression+term
  maximize=trial%2
  (model.maximize if maximize else model.minimize)(expression)
  fixed={}
  if trial%3==0:
   i=rng.randrange(n);fixed[i]=rng.randrange(2);model.subject_to(x[i]==fixed[i])
  result=try_solve_boolean(model)
  if result is not None:
   feasible=[exact(i)/4 for i in range(1<<n) if all((i>>j&1)==v for j,v in fixed.items())]
   wanted=(max if maximize else min)(feasible)
   assert result.objective==result.bound==wanted
   point=np.array([float(result.x[v.name]) for v in x])
   assert verify_point(model,point).ok
   assert result.bound_valid and result.gap_certified and result.node_count==0
   published+=1
  checked+=1
print(json.dumps({'independent_exact_kernels':checked,'independent_original_models':checked,'published_and_point_checked':published}))
