from pathlib import Path
import sys,json,subprocess
import numpy as np
from fractions import Fraction as F
sys.path.insert(0,'/home/sgusev/repo/discopt-dev/python/tests')
from test_onehot_floor import model
from discopt.modeling import core as c
from discopt._relax.onehot_floor import _Budget,add_floor,_Refuse
from discopt._relax.spatial_producer import build_spatial_kernel_spec
m=model(capacity=False);s=build_spatial_kernel_spec(m)
stack=[m._objective.expression];seen=set();mutated=0
while stack:
 x=stack.pop()
 if id(x) in seen:continue
 seen.add(id(x))
 if type(x) is c.Constant:
  old=np.asarray(x.value)
  if old.shape==() and old>0:x.value=np.asarray(np.longdouble(old)-np.longdouble('1e-19'));mutated+=1
 elif type(x) is c.SumOverExpression:stack.extend(x.terms)
 elif type(x) is c.BinaryOp:stack.extend((x.left,x.right))
 elif type(x) is c.UnaryOp:stack.append(x.operand)
q=np.longdouble('0.9999999999999999999')
try:_Budget(None).scalar(q)
except _Refuse:refused=True
else:refused=False
out=add_floor(m,s)
if not refused or out is not s:raise ValueError('numeric mutation was not refused')
result={'head':subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','rev-parse','HEAD'],text=True).strip(),'exact_mutated_value':str(F(*q.as_integer_ratio())),'wider_scalar_refused':refused,'mutated_constants':mutated,'no_row_published':out is s}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
