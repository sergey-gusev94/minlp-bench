"""Read-only, bounded default-route observation; never installs a row or changes a bound."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']: os.environ[k]='1'
os.environ['DISCOPT_MILP_CONCURRENT_CROSS']='0'
import sys,json,hashlib,subprocess,time,traceback
from pathlib import Path
OUT=Path(__file__).resolve().parent
import discopt,numpy as np
from discopt.modeling import from_nl
import discopt._rust as rust
rec={'python':sys.executable,'discopt':discopt.__file__,'rust':rust.__file__,'rust_sha256':hashlib.sha256(Path(rust.__file__).read_bytes()).hexdigest(),'settings':{'time_limit':3.0,'threads':1,'MILP_CONCURRENT_CROSS':'0'},'events':{},'captures':[]}
# Authenticate every installed Python source in the package against frozen tracked bytes.
repo='/home/sgusev/repo/discopt-dev'; sha='8740242d1688072bd9b444cc106a5b2370ccad86'
tracked=subprocess.check_output(['git','-C',repo,'ls-tree','-r','--name-only',sha,'python/discopt']).decode().splitlines()
base=Path(discopt.__file__).parent.parent; mismatches=[];checked=0
for p in tracked:
 if not p.endswith('.py'):continue
 installed=base/p.removeprefix('python/'); raw=subprocess.check_output(['git','-C',repo,'show',sha+':'+p]); checked+=1
 if not installed.exists() or installed.read_bytes()!=raw:mismatches.append(p)
rec['installed_python_authentication']={'commit':sha,'checked':checked,'mismatches':mismatches}
def encode(x):
 if isinstance(x,np.ndarray):return {'shape':list(x.shape),'dtype':str(x.dtype),'values_hex': [v.hex() if isinstance(v,float) else int(v) for v in x.ravel().tolist()]}
 if isinstance(x,(int,str,bool)) or x is None:return x
 if isinstance(x,float):return {'float_hex':x.hex()}
 if isinstance(x,(list,tuple)):return [encode(v) for v in x]
 if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
 return {'type':type(x).__name__}
seen=set()
def profile(frame,event,arg):
 name=frame.f_code.co_name;file=frame.f_code.co_filename
 if '/discopt/' not in file:return
 key=Path(file).name+':'+name
 if event=='call' and (name in ['run_obbt_on_relaxation','obbt_tighten_root','build_spatial_kernel_spec','try_solve_spatial_kernel'] or 'obbt' in name):rec['events'][key]=rec['events'].get(key,0)+1
 if event=='return' and name=='build_spatial_kernel_spec' and key not in seen:
  seen.add(key);rec['captures'].append({'event':key,'role':'compiler template, NOT current LP','data':encode(arg)})
 if event=='call' and name=='solve' and frame.f_locals.get('self',object()).__class__.__name__=='_PersistentProbeLP' and 'probe' not in seen:
  seen.add('probe');rec['captures'].append({'event':key,'role':'first current Python probe arguments','data':{k:encode(v) for k,v in frame.f_locals.items() if k!='self'}})
try:
 t=time.perf_counter();model=from_nl(str(OUT/'inputs/official/genpooling_lee2.nl'));rec['load_seconds']=time.perf_counter()-t
 sys.setprofile(profile);t=time.perf_counter();res=model.solve(time_limit=3.0,threads=1);rec['solve_seconds']=time.perf_counter()-t;sys.setprofile(None)
 rec['result']={k:str(getattr(res,k,None)) for k in ['status','objective','bound','node_count']}
except BaseException:
 sys.setprofile(None);rec['error']=traceback.format_exc()
(OUT/'observations/discopt.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items() if k!='captures'},indent=2))
print('captures',[(v['event'],v['role']) for v in rec['captures']])
