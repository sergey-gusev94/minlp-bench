"""Independent exact loaded-source/carrier check, without production collector."""
from pathlib import Path
from fractions import Fraction as F
import os,json,hashlib,subprocess
import numpy as np
from discopt.modeling import core as c
from discopt._relax.spatial_producer import build_spatial_kernel_spec
HERE=Path(__file__).resolve().parent
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
p=T/'inputs/corpus/crossdock_15x7';expected=json.loads((p/'source.json').read_text())
m=c.from_nl(str(p/'crossdock_15x7.nl'))
ids={id(v):i for i,v in enumerate(m._variables)}
actual_domains=[[v.var_type.value,str(F(float(v.lb))),str(F(float(v.ub)))] for v in m._variables]
if actual_domains!=expected['domains']:raise ValueError('actual domains mismatch')
def scalar(a):
 a=np.asarray(a)
 if a.shape!=() or a.dtype!=np.float64:raise ValueError('nonbinary64 scalar')
 return F(float(a))
def collect(expression):
 out={};stack=[(expression,F(1))];steps=0
 while stack:
  e,q=stack.pop();steps+=1
  if steps>200000:raise ValueError('independent work cap')
  if type(e) is c.SumOverExpression:stack.extend((z,q) for z in e.terms);continue
  if type(e) is c.BinaryOp and e.op in ('+','-'):
   stack.extend(((e.left,q),(e.right,q if e.op=='+' else -q)));continue
  if type(e) is c.UnaryOp and e.op in ('neg','-'):stack.append((e.operand,-q));continue
  factors=[e];mon=[]
  while factors:
   z=factors.pop()
   if type(z) is c.BinaryOp and z.op=='*':factors.extend((z.left,z.right))
   elif type(z) is c.Constant:q*=scalar(z.value)
   elif type(z) is c.Variable:mon.append(ids[id(z)])
   else:raise ValueError('independent source grammar')
  k=tuple(sorted(mon));out[k]=out.get(k,F(0))+q
 return {k:q for k,q in out.items() if q}
obj=collect(m._objective.expression)
if obj!={tuple(k):F(q) for k,q in expected['objective']}:raise ValueError('complete objective mismatch')
if m._objective.sense!=c.ObjectiveSense.MINIMIZE:raise ValueError('sense')
if len(m._constraints)!=len(expected['rows']):raise ValueError('row count')
for row,want in zip(m._constraints,expected['rows']):
 actual=collect(row.body);actual[()]=actual.get((),F(0))-F(float(row.rhs));actual={k:q for k,q in actual.items() if q}
 if row.sense!=want['sense'] or actual!={tuple(k):F(q) for k,q in want['polynomial']}:raise ValueError('complete row mismatch')
os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0';off=build_spatial_kernel_spec(m)
os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='1';on=build_spatial_kernel_spec(m)
if off is None or on is None or on.get('meta_onehot_floor')!=13092:raise ValueError('actual publication')
for field in off:
 if field.startswith('fixed_'):
  if not np.array_equal(off[field],on[field][:len(off[field])]):raise ValueError('existing fixed row changed '+field)
 elif not np.array_equal(off[field],on[field]):raise ValueError('ordinary field changed '+field)
actual={};outputs=set()
for n,w in enumerate(on['blf_w']):
 mon=[]
 for side in ('a','b'):
  q0,q1=map(int,on['blf_'+side+'_ptr'][n:n+2])
  if q1!=q0+1 or on['blf_'+side+'_coeffs'][q0]!=1 or on['blf_'+side+'_const'][n]!=0:raise ValueError('nontrivial native factor')
  mon.append(int(on['blf_'+side+'_cols'][q0]))
 key=tuple(sorted(mon));actual[key]=actual.get(key,F(0))+F(float(on['c'][int(w)]));outputs.add(int(w))
if any(q and i not in outputs for i,q in enumerate(on['c'])) or actual!=obj:raise ValueError('complete native carrier')
start=int(on['fixed_row_ptr'][-2]);cols=on['fixed_cols'][start:];coeffs=on['fixed_coeffs'][start:]
if not np.array_equal(cols,np.flatnonzero(on['c'])) or not np.array_equal(coeffs,-on['c'][cols]) or on['fixed_rhs'][-1]!=-13092:raise ValueError('stored objective row')
blocks={}
for (i,j),v in obj.items():blocks.setdefault((i//7,j//7),{})[i%7,j%7]=v
edges={gh:B[0,0]/8 for gh,B in blocks.items()}
base=sum(min(B.values()) for B in blocks.values())
def connected(threshold):
 seen={0};todo=[0]
 while todo:
  a=todo.pop()
  for (g,h),q in edges.items():
   if q<threshold:continue
   if a==g and h not in seen:seen.add(h);todo.append(h)
   if a==h and g not in seen:seen.add(g);todo.append(g)
 return len(seen)==30
bottleneck=max(q for q in edges.values() if connected(q))
if base!=12992 or bottleneck!=20:raise ValueError('independent bottleneck')
summary={'head':subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','rev-parse','HEAD'],text=True).strip(),'NL_sha256':hashlib.sha256((p/'crossdock_15x7.nl').read_bytes()).hexdigest(),'actual_domains_checked':len(actual_domains),'actual_rows_checked':len(m._constraints),'actual_objective_terms_checked':len(obj),'complete_native_carrier':True,'native_unchanged_fields_and_fixed_row_prefix':True,'added_row_nnz':len(cols),'source_base_floor':str(base),'independent_threshold_connectivity_bottleneck':str(bottleneck),'integer_floor':13092,'stored_rhs':float(on['fixed_rhs'][-1]),'scope':'ordinary loaded source and spec readback; no native optimization or speed test'}
(HERE/'independent-loaded-source-optimized.json').write_text(json.dumps(summary,indent=2)+'\n');print(summary)
