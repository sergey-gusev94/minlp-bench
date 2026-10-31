"""One Chakra default-route solve; output-only profiling, no replacements."""
from pathlib import Path
import sys, os, json, time, hashlib, traceback, dataclasses
R=Path(__file__).resolve().parent
START=time.perf_counter(); CPU=time.process_time(); OBS=0.0
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',DISCOPT_MILP_CONCURRENT_CROSS='0')
# Fail closed on inherited feature settings; the ordinary harness sets only CROSS.
assert all(k=='DISCOPT_MILP_CONCURRENT_CROSS' for k in os.environ if k.startswith('DISCOPT_'))
import numpy as np
import discopt, discopt._rust as rust
from discopt.modeling import from_nl
from discopt._relax.canonical_expr import canonicalize
from discopt._relax.mccormick_lp import _tuning

def conv(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,dict):return {str(k):conv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [conv(v) for v in x]
    if isinstance(x,(str,int,float,bool,type(None))):return x
    if dataclasses.is_dataclass(x):return conv(dataclasses.asdict(x))
    return repr(x)
def write(n,x):
    with (R/n).open('x') as f:json.dump(conv(x),f,indent=2,allow_nan=True);f.write('\n');f.flush();os.fsync(f.fileno())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def loaded(n):
    entries=[]
    for name,m in sorted(sys.modules.copy().items()):
        f=getattr(m,'__file__',None)
        if f and Path(f).is_file():
            p=Path(f).resolve();entries.append(dict(module=name,path=str(p),sha256=sha(p)))
    maps=Path('/proc/self/maps').read_text();(R/(n+'-maps.txt')).write_text(maps)
    libs=[]
    for p in sorted(set(l.split()[-1] for l in maps.splitlines() if len(l.split())>=6 and l.split()[-1].startswith('/'))):
        if Path(p).is_file():libs.append(dict(path=p,sha256=sha(Path(p))))
    auth=json.loads((R/'authentication.json').read_text());expected={e['path']:e['sha256'] for e in auth['python_files']+[auth['native']]}
    for e in entries:
        if e['module']=='discopt' or e['module'].startswith('discopt.'):
            assert e['path'] in expected and e['sha256']==expected[e['path']],e
    write(n+'.json',dict(executable=sys.executable,executable_realpath=str(Path(sys.executable).resolve()),executable_sha256=sha(Path(sys.executable)),python=sys.version,path=sys.path,pycache_prefix=sys.pycache_prefix,modules=entries,mapped_files=libs))
def modeldata(m):
    d=canonicalize(m)
    return dict(domains=[dict(index=i,name=v.name,lb=float(v._lb),ub=float(v._ub),type=str(v.var_type)) for i,v in enumerate(m._variables)],objective=d.objective.key if d.objective else None,sense=str(m._objective.sense),rows=[dict(source=int(i),body=n.key,sense=str(m._constraints[i].sense)) for i,n in zip(d.constraint_index,d.constraints)],model_constraint_count=len(m._constraints),builder_present=getattr(m,'_builder',None) is not None,source_nl_path=getattr(m,'_source_nl_path',None),source_nl_sha256=getattr(m,'_source_nl_sha256',None))

events=(R/'events.jsonl').open('x',buffering=1);counts={};enters={}
targets={'run_root_presolve','propagate_bounds_to_model','_try_native_spatial_kernel','_native_kernel_seed','_role2_horizon','build_spatial_kernel_spec','solve_at_node','_solve_at_node_checked','tighten_nonlinear_bounds'}
def profile(frame,event,arg):
    global OBS
    name=frame.f_code.co_name
    native=event in ('c_call','c_return') and getattr(arg,'__name__','')=='solve_spatial_tree_py'
    if not native and (name not in targets or event not in ('call','return')):return
    if '/site-packages/discopt/' not in frame.f_code.co_filename:return
    t=time.perf_counter();v=frame.f_locals
    key=(name,event);counts[key]=counts.get(key,0)+1
    cap=counts[key] <= (6 if name=='build_spatial_kernel_spec' else 3)
    data=dict(function=name,event=event,call=counts[key],elapsed=t-START,perf_counter=t,process_cpu=time.process_time()-CPU,line=frame.f_lineno,caller=frame.f_back.f_code.co_name if frame.f_back else None)
    if event=='call':enters[id(frame)]=t
    if event=='return':data['inclusive_seconds']=t-enters.pop(id(frame),t)
    if native and counts[key]<=8:
        data.update(native_function='solve_spatial_tree_py',spec=v.get('spec'),solve_kwargs=v.get('solve_kwargs'),probe=v.get('_probe'),remaining=v.get('remaining'))
    if cap:
        for k in ['node_lb','node_ub','lb','ub','bounds','n_vars','n_orig','outer_deadline','deadline','seconds','time_limit','time_limit_ms','max_nodes']:
            if k in v:data[k]=v[k]
        if name in ('run_root_presolve','build_spatial_kernel_spec','solve_at_node','_solve_at_node_checked','_native_kernel_seed','_role2_horizon','tighten_nonlinear_bounds') and event=='return':data['result']=vars(arg) if hasattr(arg,'__dict__') else arg
        m=v.get('model')
        if m is None and name in ('solve_at_node','_solve_at_node_checked'):m=getattr(v.get('self'),'_model',None)
        if m is not None and name not in ('_native_kernel_seed',):data['model']=modeldata(m)
        if name=='propagate_bounds_to_model' and event=='return':data['stats']=v.get('presolve_stats');data['updates']=arg
    events.write(json.dumps(conv(data),allow_nan=True)+'\n');events.flush();os.fsync(events.fileno())
    print(name,event,counts[key],round(t-START,6),flush=True)
    OBS+=time.perf_counter()-t

status='not-started'
try:
    loaded('imports-before')
    t=time.perf_counter();m=from_nl(str(R/'chakra.nl'));write('original-model.json',modeldata(m));write('tuning.json',vars(_tuning()))
    write('start.json',dict(import_elapsed=t-START,load_and_snapshot_seconds=time.perf_counter()-t,environment={k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','OMP_','OPENBLAS_','MKL_','NUMEXPR_'))},nl_sha256=sha(R/'chakra.nl'),command=sys.argv,clock=time.get_clock_info('perf_counter').__dict__,process_cpu=time.process_time()-CPU))
    print('DEFAULT SOLVE time_limit=60 threads=1 deterministic unset',flush=True)
    sys.setprofile(profile)
    result=m.solve(time_limit=60,threads=1)
    sys.setprofile(None);status='returned';final=vars(result)
except BaseException:
    sys.setprofile(None);status='exception';final=traceback.format_exc();print(final,flush=True)
finally:
    sys.setprofile(None)
    write('observation.json',dict(status=status,result=final,elapsed=time.perf_counter()-START,process_cpu=time.process_time()-CPU,explicit_observer_seconds=OBS,counts={str(k):v for k,v in counts.items()}))
    loaded('imports-after');events.close()
print(status,conv(final),flush=True)
