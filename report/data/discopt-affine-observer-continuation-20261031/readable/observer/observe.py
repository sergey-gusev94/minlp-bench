"""Fresh-process ordinary source route, with an isolated extension loaded before discopt."""
import json,pathlib,os,sys,hashlib,importlib.util,time,traceback,datetime
B=pathlib.Path(__file__).resolve().parent
label,artifact,mode=sys.argv[1:];name=label.split('-')[0]
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def clean(v):
 if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 if hasattr(v,'tolist'):return clean(v.tolist())
 if callable(v):return {'callable':str(type(v))}
 return v if v is None or isinstance(v,(str,int,float,bool)) else repr(v)
def save(n,x):(B/n).write_text(json.dumps(clean(x),indent=2)+'\n')
spec=importlib.util.spec_from_file_location('discopt._rust',artifact)
native=importlib.util.module_from_spec(spec);sys.modules['discopt._rust']=native;spec.loader.exec_module(native)
import discopt
discopt._rust=native
from discopt.modeling import from_nl
assert discopt._rust is native
calls=[]
raw=native.solve_spatial_tree_py
def call(**kw):
 r={'spec_and_options':clean(kw),'observations':[]};calls.append(r)
 def observer(d):
  r['observations'].append(clean(d));save(label+'-partial.json',{'calls':calls})
 extra={'diagnostic_probe':True} if mode=='probe' else {}
 result=raw(**kw,node_observer=observer,**extra);r['result']=clean(result)
 save(label+'-partial.json',{'calls':calls});return result
native.solve_spatial_tree_py=call
src=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl')
try:
 model=from_nl(str(src));opts={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600.0}
 start=time.perf_counter();result=model.solve(**opts);wall=time.perf_counter()-start
 modules={n:m.__file__ for n,m in list(sys.modules.items()) if n.startswith('discopt') and getattr(m,'__file__',None)}
 assert all('/discopt-baseline/venv/' in p for n,p in modules.items() if n!='discopt._rust'),modules
 assert modules['discopt._rust']==artifact
 runtime={}
 for line in pathlib.Path('/proc/self/maps').read_text().splitlines():
  p=line.split()[-1]
  if p.startswith('/') and pathlib.Path(p).is_file() and ('.so' in p or 'python3.12' in p):runtime[p]=ref(p)
 save(label+'.json',{'label':label,'mode':mode,'python':{'path':sys.executable,**ref(sys.executable)},'extension':{'path':artifact,**ref(artifact)},'input':{'path':str(src),**ref(src)},'options':opts,'calls':calls,'outcome':{k:clean(getattr(result,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified','solver_stats']},'wall_s':wall,'modules':modules,'runtime':runtime,'structural_accesses':{'getters':0,'module_file_reads':len(modules),'automatic_node_observer_deliveries':sum(len(c['observations']) for c in calls)}})
except BaseException as e:
 save(label+'-failed.json',{'error':repr(e),'traceback':traceback.format_exc(),'calls':calls});raise
