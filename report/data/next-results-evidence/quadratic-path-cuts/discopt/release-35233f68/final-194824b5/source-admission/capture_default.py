import os,sys,json,hashlib,pathlib,inspect,time,traceback
os.environ['DISCOPT_MILP_CONCURRENT_CROSS']='0'
from discopt.modeling import from_nl
import discopt,discopt._rust as rust
import discopt.solver as solver
import discopt._relax.spatial_producer as producer
import numpy as np
OUT=pathlib.Path(__file__).parent
DATA=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
def digest(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def encode(x):
 if isinstance(x,np.ndarray):return x.tolist()
 if isinstance(x,np.generic):return x.item()
 if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [encode(v) for v in x]
 if isinstance(x,(int,float,bool,str)) or x is None:return x
 return {'callable_type':str(type(x))}
base={'python':sys.executable,'module':discopt.__file__,'baseline_sha':'8740242d1688072bd9b444cc106a5b2370ccad86','files':{str(p):digest(p) for p in [rust.__file__,solver.__file__,producer.__file__]},'kwargs':{'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600},'env':{'DISCOPT_MILP_CONCURRENT_CROSS':os.environ['DISCOPT_MILP_CONCURRENT_CROSS']},'diagnostic_only':'Read-only wrapper adds node_observer; no other solve kwargs altered. No timing claim. Observer includes actual final post-OA LP primal x via single-line diagnostic binding patch. Matrices omit dynamic OA rows.'}
real=rust.solve_spatial_tree_py
for name in sys.argv[1:]:
 rec=dict(base,name=name,nl_sha256=digest(DATA/(name+'.nl')),calls=[])
 def wrap(*args,**kwargs):
  call={'spec_and_options':encode(kwargs),'observations':[]};rec['calls'].append(call)
  old=kwargs.get('node_observer')
  def obs(r):
   call['observations'].append(encode(r))
   if old is not None:old(r)
  kwargs['node_observer']=obs
  result=real(*args,**kwargs);call['result']=encode(result);return result
 rust.solve_spatial_tree_py=wrap
 try:
  m=from_nl(str(DATA/(name+'.nl')));r=m.solve(**base['kwargs'])
  rec['outcome']={k:encode(getattr(r,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified','solver_stats']}
 except BaseException as e:rec['error']=repr(e);rec['traceback']=traceback.format_exc()
 finally:
  rust.solve_spatial_tree_py=real
  path=OUT/(name+'-default.json');path.write_text(json.dumps(rec,indent=2,allow_nan=True));print(name,json.dumps(rec.get('outcome',{'error':rec.get('error')})), 'calls',len(rec['calls']), 'observations',sum(len(c['observations']) for c in rec['calls']),flush=True)
