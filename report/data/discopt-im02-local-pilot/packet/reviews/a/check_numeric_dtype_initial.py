from pathlib import Path
import sys,json
import numpy as np
from fractions import Fraction as F
sys.path.insert(0,'/home/sgusev/repo/discopt-dev/python/tests')
from test_onehot_floor import model
from discopt.modeling import core as c
import subprocess, types
old=types.ModuleType('review_old_onehot_floor')
old_source=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show','2356b8e6ea1d597f67a6712358589075c36cbaa8:python/discopt/_relax/onehot_floor.py'],text=True)
exec(compile(old_source,'2356b8e6:onehot_floor.py','exec'),old.__dict__)
_Budget,add_floor=old._Budget,old.add_floor
from discopt._relax.spatial_producer import build_spatial_kernel_spec
m=model(capacity=False)
s=build_spatial_kernel_spec(m)
stack=[m._objective.expression];seen=set();numbers=[]
while stack:
 x=stack.pop()
 if id(x) in seen:continue
 seen.add(id(x))
 if type(x) is c.Constant:
  old=np.asarray(x.value)
  if old.shape==() and old>0:
   value=np.longdouble(old)-np.longdouble('1e-19')
   x.value=np.asarray(value)
   numbers.append((str(old),str(value),F(*value.as_integer_ratio())))
 elif type(x) is c.SumOverExpression:stack.extend(x.terms)
 elif type(x) is c.BinaryOp:stack.extend((x.left,x.right))
 elif type(x) is c.UnaryOp:stack.append(x.operand)
b=_Budget(None);q=np.longdouble('0.9999999999999999999')
out=add_floor(m,s)
print('accepted_scalar',str(q),'exact',str(F(*q.as_integer_ratio())),'returned',str(b.scalar(q)))
print('constants',numbers[:3])
print('published_floor',out.get('meta_onehot_floor'),'source_mutated',len(numbers),'same_spec',out is s)

print('exact_same_label_source_objective',3*F(*q.as_integer_ratio()),'published_floor',out.get('meta_onehot_floor'))
