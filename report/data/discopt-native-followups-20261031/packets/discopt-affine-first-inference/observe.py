"""New bounded observer of unchanged installed native APIs, original model only."""
import os,sys,json,hashlib,time,dataclasses,traceback
from pathlib import Path
import numpy as np
import discopt as dm
import discopt._rust as native
from discopt.modeling.core import BinaryOp,Constant,Variable
D=Path(__file__).resolve().parent;F=Path(os.environ['DIAG_FOLDER']);mode=sys.argv[1]
def clean(v):
 if isinstance(v,np.ndarray):return clean(v.tolist())
 if isinstance(v,np.generic):return clean(v.item())
 if isinstance(v,float):return dict(hex=v.hex(),decimal=repr(v))
 if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
 if isinstance(v,(tuple,list)):return [clean(x) for x in v]
 if v is None or isinstance(v,(str,int,bool)):return v
 return dict(type=type(v).__name__,repr=repr(v))
def emit(e,**kw):
 with open(F/'events.jsonl','a') as f:f.write(json.dumps(dict(event=e,**clean(kw)),sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True).encode()).hexdigest()
def arr(v):
 # tobytes is a detached immutable pre-call copy; no numpy alias retained.
 a=np.asarray(v);b=a.tobytes(order='C');return dict(dtype=a.dtype.str,shape=list(a.shape),bytes_hex=b.hex())
def build():
 m=dm.Model('affine_first_inference');g=[]
 for i in range(2):
  x=m.continuous('x'+str(i),lb=3,ub=6);a=m.binary('a'+str(i));b=m.binary('b'+str(i));g.append((x,a,b))
  m.subject_to(a+b==1);m.subject_to(x==3*a+6*b)
 m.subject_to(g[0][0]+g[1][0]<=9)
 a=g[0][1];t=BinaryOp('*',Constant(float(2**53)),a)
 m.subject_to((((t+a)-t)-a)==0);m.minimize(6000/g[0][0]+12000/g[1][0]);return m
m=build()
# Strong refs preserve access to the entire original graph even if a solver changes owner roots.
original_columns=tuple(m._variables);original_rows=tuple(m._constraints);original_obj=m._objective

def snapshot():
 ids={};nodes=[]
 def walk(e):
  if id(e) in ids:return ids[id(e)]
  i=len(nodes);ids[id(e)]=i;nodes.append(None)
  n=dict(id=i,python_id=id(e),type=type(e).__name__,shape=list(e.shape))
  if isinstance(e,Constant):n['value']=arr(e.value)
  elif isinstance(e,Variable):n.update(name=e.name,kind=str(e.var_type),index=e._index,lb=arr(e.lb),ub=arr(e.ub))
  elif isinstance(e,BinaryOp):n.update(op=e.op,left=walk(e.left),right=walk(e.right))
  else:raise TypeError(type(e))
  nodes[i]=n;return i
 obj=walk(original_obj.expression)
 rows=[dict(ordinal=i,python_id=id(c),root=walk(c.body),sense=c.sense,rhs=arr(c.rhs),name=c.name) for i,c in enumerate(original_rows)]
 cols=[walk(v) for v in original_columns]
 return dict(nodes=nodes,columns=cols,rows=rows,objective=obj,objective_sense=str(original_obj.sense),ownership=dict(columns=[id(v) for v in m._variables],rows=[id(c) for c in m._constraints],objective=id(m._objective)))
pre=snapshot();emit('source_entry',snapshot=pre,sha256=digest(pre))
def metadata(r):return dict(n_nodes=r.n_nodes,n_vars=r.n_vars,n_constraints=r.n_constraints,n_var_blocks=r.n_var_blocks,objective=r.objective_id(),objective_sense=r.objective_sense,columns=[dict(name=n,type=t,shape=s,lb=r.var_lb(i),ub=r.var_ub(i)) for i,(n,t,s) in enumerate(zip(r.var_names(),r.var_types(),r.var_shapes()))],rows=[dict(ordinal=i,name=r.constraint_name(i),info=r.constraint_info(i)) for i in range(r.n_constraints)],nodes=[dict(r.get_node(i),arena_index=i) for i in range(r.n_nodes)])

def call(label,fn,*args,**kw):
 # Journal before every explicit native diagnostic operation, including a failed call.
 count=sum(1 for _ in (D/'calls.jsonl').open()) if (D/'calls.jsonl').exists() else 0
 assert count<16
 with open(D/'calls.jsonl','a') as f:f.write(json.dumps(dict(number=count+1,process=F.name,label=label,kwargs=clean(kw),status='attempt_before_call'))+'\n');f.flush();os.fsync(f.fileno())
 before=snapshot();emit('explicit_enter',label=label,source=before)
 try:r=fn(*args,**kw)
 except BaseException as exc:emit('explicit_error',label=label,error=repr(exc),source=snapshot());raise
 after=snapshot();emit('explicit_return',label=label,source=after,source_equal=before==after);return r

try:
 if mode=='direct':
  r=call('model_to_repr',native.model_to_repr,m)
  meta=metadata(r);emit('native_original',metadata=meta);(F/'native.json').write_text(json.dumps(clean(meta),sort_keys=True,indent=2)+'\n')
  out,stats=call('implied_only_one_sweep',r.presolve,passes=['implied_bounds'],max_iterations=1,time_limit_ms=1000,work_unit_budget=10000)
  emit('implied_only_return',stats=stats,metadata=metadata(out))
 elif mode=='ordinary':
  from discopt._tape_nlp_evaluator import TapeNLPEvaluator
  counts={};unique={digest(pre)}
  def snap_record():
   s=snapshot();k=digest(s)
   if k not in unique:emit('source_new_state',sha256=k,snapshot=s);unique.add(k)
   return k
  for method in ['evaluate_objective','evaluate_gradient','evaluate_constraints','evaluate_jacobian_values','evaluate_hessian_values']:
   original=getattr(TapeNLPEvaluator,method)
   def wrapper(self,*args,_fn=original,_name=method,**kwargs):
    before=snap_record();counts[_name]=counts.get(_name,0)+1
    emit('callback_enter',method=_name,source_sha256=before,args=args,kwargs=kwargs)
    try:result=_fn(self,*args,**kwargs)
    except BaseException as exc:emit('callback_error',method=_name,error=repr(exc),source_sha256=snap_record());raise
    emit('callback_return',method=_name,source_sha256=snap_record(),result=result);return result
   setattr(TapeNLPEvaluator,method,wrapper)
  import discopt._relax.presolve_pipeline as pipeline
  old=pipeline.run_root_presolve
  def root(r,*args,**kw):
   emit('root_enter',source=snapshot(),metadata=metadata(r),kwargs=kw)
   out=old(r,*args,**kw)
   emit('root_return',source=snapshot(),metadata=metadata(out[0]),stats=out[1]);return out
  pipeline.run_root_presolve=root
  emit('ordinary_enter',source=snapshot(),options=dict(deterministic=True,threads=1,max_nodes=1,time_limit=1e9))
  result=m.solve(deterministic=True,threads=1,max_nodes=1,time_limit=1e9)
  emit('ordinary_return',source=snapshot(),result={f.name:getattr(result,f.name) for f in dataclasses.fields(result)},callback_counts=counts,source_states=len(unique))
 else:raise ValueError(mode)
except BaseException:
 emit('failure',traceback=traceback.format_exc());raise
finally:
 post=snapshot();emit('source_exit',snapshot=post,sha256=digest(post),source_equal=pre==post)
 files=[]
 for name,module in tuple(sys.modules.items()):
  p=getattr(module,'__file__',None)
  if p and Path(p).is_file():
   p=Path(p).resolve();b=p.read_bytes();files.append(dict(module=name,path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
 emit('runtime',executable=sys.executable,executable_realpath=str(Path(sys.executable).resolve()),files=files,maps=Path('/proc/self/maps').read_text())
