"""Nonbinding default native OFF controls, with actual internal clock readback."""
import os,sys,json,time,hashlib,functools
from pathlib import Path
for k in list(os.environ):
    if k.startswith('DISCOPT_'):os.environ.pop(k)
os.environ.update(DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
if sys.argv[1]=='off':os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0'
import discopt,discopt._rust
import discopt.modeling as dm
import discopt.solver as solver
from discopt._relax import spatial_producer as sp
from discopt.solvers import nlp_backend
case=sys.argv[3] if len(sys.argv)>3 else 'continuous'
clocks=[];nlps=[];seed=[]
real_horizon=solver._role2_horizon
@functools.wraps(real_horizon)
def horizon(seconds):
    now=time.perf_counter();value=real_horizon(seconds)
    clocks.append({'kind':'role2_horizon','perf_counter':now,'requested':seconds,'actual_deadline':value,'future':value>now})
    return value
solver._role2_horizon=horizon
real_candidates=solver._native_kernel_seed_candidates
@functools.wraps(real_candidates)
def candidates(*a,**kw):
    entered=time.perf_counter();event={'entered':entered,'deadline':a[-1],'yielded':0};seed.append(event)
    for x in real_candidates(*a,**kw):event['yielded']+=1;yield x
    event['seconds']=time.perf_counter()-entered
    event['nonbinding_deadline']=time.perf_counter()<a[-1]
solver._native_kernel_seed_candidates=candidates
real_factory=nlp_backend.get_nlp_solver
@functools.wraps(real_factory)
def factory(*a,**kw):
    backend=real_factory(*a,**kw)
    @functools.wraps(backend)
    def observe(*args,**kwargs):
        opts=kwargs.get('options',{});event={'max_wall_time':opts.get('max_wall_time')};nlps.append(event)
        now=time.perf_counter();r=backend(*args,**kwargs);event.update(seconds=time.perf_counter()-now,status=str(getattr(r,'status',None)))
        return r
    return observe
nlp_backend.get_nlp_solver=factory
if case=='nvs13':
    source=Path('/home/sgusev/minlp-bench-data/minlplib/nl/nvs13.nl');m=dm.from_nl(str(source));description='official nvs13 NL '+hashlib.sha256(source.read_bytes()).hexdigest()
else:
    m=dm.Model('small-native-off-control');x=m.continuous('x',lb=0,ub=1);y=m.continuous('y',lb=0,ub=1);m.minimize(-x*y);description='exact objective -x*y, continuous [0,1]^2, no rows; synthetic OFF control only'
# The unchanged baseline erroneously treats a remaining duration as absolute
# in the seed horizon. This fixed declared budget lies beyond perf_counter,
# so the bounded seed work actually completes instead of being skipped.
limit=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
if limit>=1e9 and time.perf_counter()>limit/2:raise ValueError('declared control budget not sufficiently future')
start=time.perf_counter();r=m.solve(deterministic=True,threads=1,max_nodes=1,time_limit=limit);wall=time.perf_counter()-start
out={'source':description,'case':case,'settings':{'deterministic':True,'threads':1,'max_nodes':1,'time_limit':limit,'DISCOPT_MILP_CONCURRENT_CROSS':'0'},'result':{k:getattr(r,k,None) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','solver_stats']},'elapsed':wall,'actual_internal_horizons':clocks,'actual_seed_completion':seed,'actual_nlp_calls':nlps,'feature_imported':'discopt._relax.onehot_floor' in sys.modules,'modules':{mod.__name__:{'path':mod.__file__,'sha256':hashlib.sha256(Path(mod.__file__).read_bytes()).hexdigest()} for mod in [discopt,discopt._rust,sp]}}
D=Path(__file__).resolve().parents[1];(D/'results'/('nonbinding-'+case+'-'+sys.argv[1]+'-'+sys.argv[2]+'.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if not (r.algorithm_route or '').startswith('native-spatial') or wall>=60 or out['feature_imported'] or not clocks or not seed or not all(c['future'] for c in clocks) or not all(c.get('nonbinding_deadline') for c in seed) or not all(c['max_wall_time'] is None or c['seconds']<c['max_wall_time'] for c in nlps):raise ValueError('unqualified native OFF control')
