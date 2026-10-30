import os,sys,json,pathlib,hashlib,subprocess,time
import discopt,discopt._rust as rust
from discopt.modeling import from_nl
OUT=pathlib.Path(sys.argv[2]);name=sys.argv[1]
DATA=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
def digest(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def enc(v):
 if hasattr(v,'tolist'):return v.tolist()
 if isinstance(v,dict):return {k:enc(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [enc(x) for x in v]
 if callable(v):return '<callable>'
 return v
rec=dict(name=name,python=sys.executable,python_package=discopt.__file__,extension=rust.__file__,extension_sha256=digest(rust.__file__),input_sha256=digest(DATA/(name+'.nl')),env={k:v for k,v in os.environ.items() if k.startswith('DISCOPT_')},solve_kwargs=dict(time_limit=600,threads=1,deterministic=True,max_nodes=1),native=[])
real=rust.solve_spatial_tree_py
if os.environ.get('DISCOPT_QUADRATIC_PATH_CUTS')=='1':
 import discopt._relax.path_cuts as book
 factory=book.make_separator
 def factory_wrap(spec,deadline=None):
  sep=factory(spec,deadline);entry={'admitted':sep is not None,'spec':enc(spec),'calls':[]};rec.setdefault('path',[]).append(entry)
  if sep is None:return None
  def proof(x):
   rows=sep(x);entry['calls'].append({'query':enc(x),'rows':enc(rows)});return rows
  return proof
 book.make_separator=factory_wrap
 def wrap(**kw):
  e={'book_callback':kw.get('path_cut_callback') is not None,'observations':[]};rec['native'].append(e)
  kw['node_observer']=lambda o:e['observations'].append(enc(o))
  r=real(**kw);e['result']=enc(r);return r
 rust.solve_spatial_tree_py=wrap
try:
 m=from_nl(str(DATA/(name+'.nl')));started=time.perf_counter();r=m.solve(**rec['solve_kwargs']);rec['wall_budget_check_s']=time.perf_counter()-started
 rec['outcome']={k:enc(getattr(r,k,None)) for k in ('status','objective','bound','node_count','algorithm_route','root_bound','gap_certified','solver_stats')}
 if r.x is not None:
  import numpy as np
  from discopt.validation.feasibility import verify_point
  flat=np.concatenate([np.asarray(r.x[v.name],dtype=float).reshape(-1) for v in m._variables]) if isinstance(r.x,dict) else np.asarray(r.x,dtype=float).reshape(-1)
  verification=verify_point(m,flat,with_objective=True)
  rec['source_point_check']={'ok':verification.ok,'objective':verification.objective,'reason':verification.reason,'x':flat.tolist()}
 rec['feature_imported']='discopt._relax.path_cuts' in sys.modules
except BaseException as e:
 import traceback
 rec['error']=repr(e);rec['traceback']=traceback.format_exc()
OUT.write_text(json.dumps(rec,indent=2,allow_nan=True));print(name,rec.get('outcome',rec.get('error')),flush=True)
