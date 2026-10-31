"""Fresh source-bound ordinary activation and complete exact/native readback."""
import hashlib,json,os,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import discopt.modeling as dm
from discopt.modeling.core import Variable,Constant,UnaryOp,BinaryOp
from discopt.validation.feasibility import verify_point
O=Path(__file__).parent
assert os.environ['DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE']=='1'
p=Path('/home/sgusev/minlp-bench-data/minlplib/nl/stockcycle.nl')
m=dm.from_nl(str(p));rep=m._nl_repr
source={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'native_nodes':[rep.get_node(i) for i in range(rep.arena_len())],'native_rows':[rep.constraint_info(i) for i in range(rep.n_constraints)],'objective_id':rep.objective_id(),'variables':[{'name':v.name,'type':v.var_type.value,'lb':float(v.lb),'ub':float(v.ub),'native_lb':rep.var_lb(i),'native_ub':rep.var_ub(i),'native_type':rep.var_types()[i]} for i,v in enumerate(m._variables)]}
results=[]
for index in (1,2):
 started=time.perf_counter();r=m.solve(time_limit=60,threads=1);elapsed=time.perf_counter()-started
 assert r.status=='optimal' and r.algorithm_route=='reciprocal-resource-source-certificate'
 assert r._model is m and m._last_solve_result is r and r.bound_valid and r.gap_certified
 point=[F(float(r.x[v.name])) for v in m._variables];columns={id(v):i for i,v in enumerate(m._variables)}
 def value(node):
  if type(node) is Variable:return point[columns[id(node)]]
  if type(node) is Constant:return F(float(node.value))
  if type(node) is UnaryOp:assert node.op=='neg';return -value(node.operand)
  assert type(node) is BinaryOp;a,b=value(node.left),value(node.right)
  if node.op=='+':return a+b
  if node.op=='-':return a-b
  if node.op=='*':return a*b
  assert node.op=='/';return a/b
 exact=value(m._objective.expression);rows=[value(c.body) for c in m._constraints]
 assert all(v==0 if c.sense=='==' else v<=0 if c.sense=='<=' else v>=0 for c,v in zip(m._constraints,rows))
 for v,x in zip(m._variables,point):
  assert F(float(v.lb))<=x<=F(float(v.ub))
  if v.var_type!=dm.VarType.CONTINUOUS:assert x.denominator==1
 assert F(r.bound)<=exact<=F(r.objective)
 native=[]
 for node in source['native_nodes']:
  kind=node['type']
  if kind=='constant':v=F(node['value'])
  elif kind=='variable':v=point[node['index']]
  elif kind=='unary_op':assert node['op']=='neg';v=-native[node['arg']]
  elif kind=='sum_over':v=sum(native[i] for i in node['terms'])
  else:
   assert kind=='binary_op';a,b=native[node['left']],native[node['right']];op=node['op']
   if op=='+':v=a+b
   elif op=='-':v=a-b
   elif op=='*':v=a*b
   else:assert op=='/';v=a/b
  native.append(v)
 assert native[rep.objective_id()]==exact
 for node,sense,rhs in source['native_rows']:
  v=native[node];side=F(rhs);assert v==side if sense=='==' else v<=side if sense=='<=' else v>=side
 flat=np.asarray([float(x) for x in point]);verdict=verify_point(m,flat,with_objective=True);assert verdict.ok
 result={'repeat':index,'fields':{k:getattr(r,k) for k in ('status','objective','bound','node_count','gap','gap_certified','bound_valid','algorithm_route','termination','solver_stats')},'timing':{k:getattr(r,k) for k in ('wall_time','rust_time','pounce_time','python_time','jax_time')},'external_solve_wall':elapsed,'point':[str(v) for v in point],'exact_objective':str(exact),'python_rows':[str(v) for v in rows],'native_exact_nodes':[str(v) for v in native],'native_float_rows':[rep.evaluate_constraint(i,flat) for i in range(rep.n_constraints)],'native_float_objective':rep.evaluate_objective(flat),'primal_gate':{'ok':verdict.ok,'objective':verdict.objective}}
 assert r.rust_time>0 and r.rust_time+r.python_time==r.wall_time
 results.append(result)
# Actual ordinary fallback, on supported nonattainment and unsupported objective.
# No artificial cancellation source or archived diagnostic is executed.
fallbacks=[]
for unsupported in (False,True):
 n=dm.Model();a=n.continuous('length',lb=3,ub=6);z=n.binary('short');w=n.binary('long');n.subject_to(z+w==1);n.subject_to(a==3*z+6*w);n.subject_to(a<=5);n.minimize(a if unsupported else 6000/a)
 from discopt._relax import reciprocal_resource as rc
 assert rc.try_solve(n,started=time.perf_counter(),deadline=time.perf_counter()+30,gap_tolerance=1e-4,abs_gap_tolerance=None) is None
 t=time.perf_counter();r=n.solve(time_limit=1e9,threads=1,max_nodes=1,deterministic=True)
 assert type(r) is dm.SolveResult
 fallbacks.append({'unsupported':unsupported,'fields':{k:getattr(r,k) for k in ('status','objective','bound','node_count','algorithm_route','termination')},'timing':{k:getattr(r,k) for k in ('wall_time','rust_time','python_time')},'external_solve_wall':time.perf_counter()-t})
modules={n:{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for n,v in list(sys.modules.items()) if (f:=getattr(v,'__file__',None)) and (p:=Path(f)).is_file()}
data={'status':'PASS','source_manifest_sha256':hashlib.sha256((O/'source.json').read_bytes()).hexdigest(),'source':source,'activation':results,'fallbacks':fallbacks,'modules':modules,'executable':sys.executable,'python':sys.version,'environment':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','PYTHON'))},'limits':'Finite local correctness/delivery observations; no speed, server activation, affine repair or transitive build claim.'}
(O/'native-final.json').write_text(json.dumps(data,indent=2)+'\n');print('PASS',len(point),len(rows),len(native))
