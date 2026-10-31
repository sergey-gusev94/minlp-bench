"""New observation-only wrapper around the installed, unchanged ordinary solve."""
import datetime,hashlib,json,os,pathlib,sys,time,traceback
O=pathlib.Path(__file__).resolve().parent
name,rep=sys.argv[1:];label=f'{name}-{rep}'
def emit(event,**kw):
 with (O/'journal.jsonl').open('a') as f:
  f.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'label':label,'event':event,**kw})+'\n');f.flush();os.fsync(f.fileno())
def clean(v):
 if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
 if isinstance(v,(tuple,list)):return [clean(x) for x in v]
 if hasattr(v,'tolist'):return clean(v.tolist())
 if callable(v):return {'callable_type':str(type(v))}
 if v is None or isinstance(v,(str,int,float,bool)):return v
 return repr(v)
def save(n,d): (O/n).write_text(json.dumps(clean(d),indent=2)+'\n')
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
emit('before_native_module_import')
import discopt
from discopt import _rust
from discopt.modeling import from_nl
assert '/discopt-baseline/venv/' in discopt.__file__,discopt.__file__
raw=_rust.solve_spatial_tree_py
calls=[]
def observe_call(**kw):
 record={'spec_and_options':clean(kw),'observations':[]};calls.append(record)
 def observe(d):
  emit('automatic_root_observer_delivery',id=int(d['id']),keys=sorted(d))
  record['observations'].append(clean(d));save(label+'-partial.json',{'calls':calls})
 assert 'node_observer' not in kw
 emit('before_ordinary_internal_native_tree_call',call=len(calls),extra_explicit=False)
 t=time.perf_counter()
 result=raw(**kw,node_observer=observe)
 record['native_call_wall_s']=time.perf_counter()-t
 record['result']=clean(result);save(label+'-partial.json',{'calls':calls})
 return result
_rust.solve_spatial_tree_py=observe_call
src=pathlib.Path(f'/home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl')
try:
 emit('before_model_reader',conservative_extra_charge=1)
 model=from_nl(str(src))
 opts={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600.0}
 emit('before_ordinary_model_solve',ordinary_charge=1)
 t=time.perf_counter();result=model.solve(**opts);wall=time.perf_counter()-t
 outcome={k:clean(getattr(result,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified','solver_stats']}
 modules={n:str(m.__file__) for n,m in list(sys.modules.items()) if n.startswith('discopt') and getattr(m,'__file__',None)}
 assert all('/discopt-baseline/venv/' in p for p in modules.values()),modules
 runtime={}
 for line in pathlib.Path('/proc/self/maps').read_text().splitlines():
  p=line.split()[-1]
  if p.startswith('/') and pathlib.Path(p).is_file() and ('.so' in p or 'python3.12' in p): runtime[p]=ref(p)
 save(label+'.json',{'name':name,'rep':rep,'kwargs':opts,'python':sys.executable,'module':discopt.__file__,'extension':{'path':_rust.__file__,**ref(_rust.__file__)},'input':{'path':str(src),**ref(src)},'env':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT','OMP','OPENBLAS','MKL','RAYON','XLA','JAX','PYTHON','XDG','TMP'))},'calls':calls,'outcome':outcome,'wall_s':wall,'imported_discopt_modules':modules,'runtime_dependencies':runtime})
 emit('ordinary_solve_completed',native_tree_calls=len(calls),wall_s=wall)
except BaseException as e:
 emit('failure',error=repr(e));save(label+'-failed.json',{'calls':calls,'error':repr(e),'traceback':traceback.format_exc()});raise
