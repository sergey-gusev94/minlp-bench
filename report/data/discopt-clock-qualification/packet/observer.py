"""Pass-through actual OFF observer. No model, solver or budget result is changed."""
import argparse, functools, hashlib, importlib.abc, importlib.util
import json, math, os, sys, time
from pathlib import Path

parser=argparse.ArgumentParser()
parser.add_argument('--job',required=True)
parser.add_argument('--extension',required=True)
parser.add_argument('--extension-sha256',required=True)
args=parser.parse_args()
job=Path(args.job);spec=json.loads((job/'job.json').read_text())
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
extension=Path(args.extension);assert sha(extension)==args.extension_sha256
assert not list(Path(sys.pycache_prefix).rglob('*')),'cache prefix must begin empty'
assert sys.dont_write_bytecode

# Import only the immutable extension qualified for this exact source head.
# The working tree's ignored _rust.abi3.so link is deliberately left untouched.
class ExactRust(importlib.abc.MetaPathFinder):
    def find_spec(self,fullname,path=None,target=None):
        if fullname=='discopt._rust':
            return importlib.util.spec_from_file_location(fullname,str(extension))
sys.meta_path.insert(0,ExactRust())

import discopt, discopt._rust
import discopt.modeling as dm
import discopt.solver as solver
from discopt._relax import spatial_producer as producer
from discopt.solvers import nlp_backend

clocks=[];seeds=[];nlps=[];native=[]
real_horizon=solver._role2_horizon
@functools.wraps(real_horizon)
def observe_horizon(seconds):
    before=time.perf_counter();value=real_horizon(seconds);after=time.perf_counter()
    remaining=solver._role1_remaining();deadline=solver._role1_deadline()
    clocks.append({'entered':before,'returned':after,'requested':seconds,'actual':value,
                   'role1_remaining':remaining,'role1_deadline':deadline,
                   'returned_future':value>after,'role1_future':deadline is None or deadline>after})
    return value
solver._role2_horizon=observe_horizon
real_candidates=solver._native_kernel_seed_candidates
@functools.wraps(real_candidates)
def observe_candidates(*a,**kw):
    entered=time.perf_counter();deadline=kw.get('deadline',a[-1] if a else None)
    event={'entered':entered,'deadline':deadline,'yielded':0,'completed_naturally':False};seeds.append(event)
    try:
        for point in real_candidates(*a,**kw):event['yielded']+=1;yield point
        event['completed_naturally']=True
    finally:
        event['finished']=time.perf_counter();event['seconds']=event['finished']-entered
        event['deadline_unexpired_at_completion']=event['completed_naturally'] and event['finished']<deadline
solver._native_kernel_seed_candidates=observe_candidates
real_factory=nlp_backend.get_nlp_solver
@functools.wraps(real_factory)
def observe_factory(*a,**kw):
    backend=real_factory(*a,**kw)
    @functools.wraps(backend)
    def call(*a,**kw):
        opts=kw.get('options',{}) or {};event={'entered':time.perf_counter(),'max_wall_time':opts.get('max_wall_time')};nlps.append(event)
        try:
            result=backend(*a,**kw);event['status']=str(getattr(result,'status',None));return result
        finally:
            event['finished']=time.perf_counter();event['seconds']=event['finished']-event['entered']
            budget=event['max_wall_time'];event['wall_budget_nonbinding']=budget is None or event['seconds']<float(budget)
    return call
nlp_backend.get_nlp_solver=observe_factory
real_tree=discopt._rust.solve_spatial_tree_py
@functools.wraps(real_tree)
def observe_tree(*a,**kw):
    entered=time.perf_counter();event={'entered':entered,'time_limit_s':kw.get('time_limit_s'),'max_nodes':kw.get('max_nodes'),
        'book_callback_present':kw.get('book_cut_callback') is not None,
        'path_callback_present':kw.get('path_cut_callback') is not None}
    native.append(event)
    try:
        result=real_tree(*a,**kw)
        event['returned_status']=None if result is None else result.get('status')
        return result
    finally:
        event['finished']=time.perf_counter();event['seconds']=event['finished']-entered
        event['wall_budget_nonbinding']=event['time_limit_s'] is None or event['seconds']<float(event['time_limit_s'])
discopt._rust.solve_spatial_tree_py=observe_tree

if spec['case']=='nvs13':
    source=Path('/home/sgusev/minlp-bench-data/minlplib/nl/nvs13.nl')
    assert sha(source)=='4bacacf1b5d32221113e7172084f79c85c1e959f9b424f7745ae0a00f68f4219'
    model=dm.from_nl(str(source));source_description={'kind':'official_NL','path':str(source),'sha256':sha(source)}
else:
    assert spec['case']=='continuous'
    model=dm.Model('small-native-off-control');x=model.continuous('x',lb=0,ub=1);y=model.continuous('y',lb=0,ub=1);model.minimize(-x*y)
    source_description={'kind':'synthetic_OFF_control','grammar':'minimize -x*y; x,y continuous in[0,1]; no rows','same_fixture_as':'IM02 final native_controls.py'}

entered=time.perf_counter()
if entered>=5e8:raise ValueError('predeclared1e9 budget not sufficiently future for this machine clock')
result=model.solve(deterministic=True,threads=1,max_nodes=1,time_limit=1e9)
finished=time.perf_counter()
modules={}
repo=Path(spec['repository'])
for name,module in sorted(sys.modules.copy().items()):
    filename=getattr(module,'__file__',None)
    if name.startswith('discopt') and filename:
        path=Path(filename);record={'path':str(path),'sha256':sha(path)}
        if path.suffix=='.py':
            rel=str(path.relative_to(repo));assert record['sha256']==spec['python_sources'][rel],(name,path)
        modules[name]=record
flags={k:v for k,v in os.environ.items() if k.startswith('DISCOPT_')}
unexpected_flags={k:v for k,v in flags.items() if k!='DISCOPT_MILP_CONCURRENT_CROSS'}
feature_modules=[name for name in sys.modules if name in ['discopt._relax.book_cuts','discopt._relax.path_cuts','discopt._relax.onehot_floor']]
values={k:getattr(result,k,None) for k in ['status','objective','bound','node_count','root_bound','algorithm_route']}
out={'schema':1,'job':{k:v for k,v in spec.items() if k!='python_sources'},'source':source_description,
     'settings':{'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1e9,'DISCOPT_MILP_CONCURRENT_CROSS':'0','feature_flags':'all unset'},
     'result':values,'solver_stats':getattr(result,'solver_stats',None),'entered':entered,'finished':finished,'wall_seconds':finished-entered,
     'horizon_calls':clocks,'seed_calls':seeds,'NLP_calls':nlps,'native_calls':native,'feature_modules_imported':feature_modules,
     'DISCOPT_environment':flags,'unexpected_DISCOPT_flags':unexpected_flags,'modules':modules,'python_executable':sys.executable,
     'python_version':sys.version,'PYCACHEPREFIX':sys.pycache_prefix,'dont_write_bytecode':sys.dont_write_bytecode,
     'native_extension':{'path':str(extension),'sha256':sha(extension),'loaded_path':discopt._rust.__file__},
     'observer':'Pass-through wrappers record actual returned values and delegate exactly once. They add observation cost; no measured timing comparison is made.'}
checks={
 'default_native_route':str(values['algorithm_route']).startswith('native-spatial'),
 'node_limited_or_optimal':values['status'] in ['node_limit','optimal'],
 'outer_budget_nonbinding':finished-entered<60,
 'global_horizons_future':bool(clocks) and all(e['returned_future'] and e['role1_future'] for e in clocks),
 'seed_completed_before_deadline':bool(seeds) and all(e['deadline_unexpired_at_completion'] for e in seeds),
 'seed_actually_yielded':sum(e['yielded'] for e in seeds)>0,
 'all_NLP_wall_budgets_nonbinding':bool(nlps) and all(e['wall_budget_nonbinding'] for e in nlps),
 'native_wall_budgets_nonbinding':bool(native) and all(e['wall_budget_nonbinding'] and e['returned_status']!='time_limit' for e in native),
 'no_feature_callback':all(not e['book_callback_present'] and not e['path_callback_present'] for e in native),
 'feature_modules_absent':not feature_modules,'feature_flags_unset':not unexpected_flags,
 'exact_native_artifact_loaded':Path(discopt._rust.__file__).resolve()==extension.resolve() and sha(extension)==args.extension_sha256,
 'fresh_source_compilation':not list(Path(sys.pycache_prefix).rglob('*')) and sys.dont_write_bytecode,
}
out['checks']=checks;out['qualified']=all(checks.values());(job/'result.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'job':spec['id'],'qualified':out['qualified'],'result':values,'NLP_calls':len(nlps),'seed_yields':sum(e['yielded'] for e in seeds),'wall':out['wall_seconds']},indent=2))
if not out['qualified']:raise ValueError('Nonbinding OFF qualification failed; raw evidence retained')
