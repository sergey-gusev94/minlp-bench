"""Observe existing APIs without changing their arguments or decisions."""
import functools,hashlib,json,os,sys,time
from pathlib import Path
import discopt.modeling as dm
import discopt.solver as solver
import discopt._rust as rust
from discopt.solvers import nlp_backend
out,case=Path(sys.argv[1]),sys.argv[2]
events={k:[] for k in ('horizon','seeds','nlp','native')}
def wrap(owner,name,make):setattr(owner,name,make(getattr(owner,name)))
def horizon(fn):
 @functools.wraps(fn)
 def call(*a,**kw):
  result=fn(*a,**kw);now=time.perf_counter();events['horizon'].append({'actual':result,'now':now,'nonbinding':result>now});return result
 return call
def seeds(fn):
 @functools.wraps(fn)
 def call(*a,**kw):
  event={'deadline':kw.get('deadline',a[-1]),'yields':0,'complete':False};events['seeds'].append(event)
  for p in fn(*a,**kw):event['yields']+=1;yield p
  event.update(complete=True,finished=time.perf_counter());event['nonbinding']=event['finished']<event['deadline']
 return call
def factory(fn):
 @functools.wraps(fn)
 def get(*a,**kw):
  real=fn(*a,**kw)
  @functools.wraps(real)
  def call(*a,**kw):
   budget=(kw.get('options') or {}).get('max_wall_time');start=time.perf_counter();r=real(*a,**kw);elapsed=time.perf_counter()-start
   events['nlp'].append({'budget':budget,'elapsed':elapsed,'status':str(getattr(r,'status',None)),'nonbinding':budget is None or elapsed<budget});return r
  return call
 return get
def native(fn):
 @functools.wraps(fn)
 def call(*a,**kw):
  start=time.perf_counter();r=fn(*a,**kw);elapsed=time.perf_counter()-start;budget=kw.get('time_limit_s')
  events['native'].append({'budget':budget,'elapsed':elapsed,'status':r.get('status') if r else None,'nonbinding':(budget is None or elapsed<budget) and (not r or r.get('status')!='time_limit')});return r
 return call
wrap(solver,'_role2_horizon',horizon);wrap(solver,'_native_kernel_seed_candidates',seeds);wrap(nlp_backend,'get_nlp_solver',factory);wrap(rust,'solve_spatial_tree_py',native)
if case=='nvs13':m=dm.from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/nvs13.nl')
else:
 assert case=='continuous';m=dm.Model();x=m.continuous('x',lb=0,ub=1);y=m.continuous('y',lb=0,ub=1);m.minimize(-x*y)
assert time.perf_counter()<5e8
start=time.perf_counter();r=m.solve(deterministic=True,threads=1,max_nodes=1,time_limit=1e9);wall=time.perf_counter()-start
checks={k:bool(v) and all(e['nonbinding'] for e in v) for k,v in events.items()}
checks.update(outer=wall<90,feature_absent='discopt._relax.reciprocal_resource' not in sys.modules,work_termination=r.status in ('optimal','node_limit'))
modules={n:{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for n,v in list(sys.modules.items()) if n.startswith(('discopt','pounce')) and (f:=getattr(v,'__file__',None)) and (p:=Path(f)).is_file()}
data={'case':case,'fields':{k:getattr(r,k,None) for k in ('status','objective','bound','node_count','root_bound','algorithm_route')},'events':events,'checks':checks,'wall':wall,'modules':modules,'python':sys.version,'executable':sys.executable,'environment':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','PYTHON'))}}
out.write_text(json.dumps(data,indent=2)+'\n');assert all(checks.values()),checks
