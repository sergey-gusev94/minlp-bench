"""Read-only bounded diagnosis; observes the ordinary route and never adds a floor."""
import os, sys, time, json, hashlib
from pathlib import Path
D = Path(__file__).resolve().parents[1]
for k in list(os.environ):
    if k.startswith('DISCOPT_'): os.environ.pop(k)
os.environ.update(DISCOPT_MILP_CONCURRENT_CROSS='0', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
import discopt, discopt._rust
import discopt.modeling.core as core
import discopt.solver as solver
import discopt._relax.spatial_producer as producer
from discopt.solver_tuning import SolverTuning
fixture = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge/inputs/corpus/crossdock_15x7/crossdock_15x7.nl')
result = {'scope':'read-only original baseline route diagnosis; no feature, activation or speed evidence', 'modules':{}, 'events':[]}
for mod in [discopt, discopt._rust, core, solver, producer]:
    p=Path(mod.__file__); result['modules'][mod.__name__]={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
result['fixture_sha256'] = hashlib.sha256(fixture.read_bytes()).hexdigest()
def save():
    (D/'results'/('diagnose-corrected-'+sys.argv[1]+'.json')).write_text(json.dumps(result,indent=2,default=str)+'\n')
def event(kind, **data):
    result['events'].append({'kind':kind,**data}); save(); print(kind,data,flush=True)
orig=producer.build_spatial_kernel_spec
def observe(*args, **kwargs):
    t=time.perf_counter(); event('producer_enter',n=len(args[0]._variables), constraints=len(args[0]._constraints))
    spec=orig(*args,**kwargs)
    if spec is None:event('producer_decline',seconds=time.perf_counter()-t)
    else:event('producer_return',seconds=time.perf_counter()-t,n_cols=spec['n_cols'],n_orig=spec['n_orig'],fixed_rows=len(spec['fixed_rhs']),objective_nonzeros=int((spec['c']!=0).sum()),offset=spec['meta_obj_offset'],sign=spec['meta_obj_sense_sign'])
    return spec
producer.build_spatial_kernel_spec=observe
m=core.from_nl(str(fixture)); event('loaded',n=len(m._variables),constraints=len(m._constraints))
if sys.argv[1]=='spec':
    spec=observe(m,deadline=time.perf_counter()+10)
else:
    result['settings']={'time_limit':120,'threads':1,'deterministic':True,'max_nodes':1,'DISCOPT_MILP_CONCURRENT_CROSS':'0'}
    t=time.perf_counter(); r=m.solve(**{k:v for k,v in result['settings'].items() if not k.startswith('DISCOPT')})
    event('solve_return',elapsed=time.perf_counter()-t,**{k:getattr(r,k,None) for k in ['status','objective','bound','bound_valid','node_count','wall_time','algorithm_route','root_bound','solver_stats']})
save()
