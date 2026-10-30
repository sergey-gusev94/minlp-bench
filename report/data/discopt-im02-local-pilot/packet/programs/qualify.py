"""Serial native controls and exact-option readback, with complete raw receipts."""
import os,sys,time,json,hashlib
from pathlib import Path
D=Path(__file__).resolve().parents[1]
mode,case,repeat=sys.argv[1:]
for k in list(os.environ):
    if k.startswith('DISCOPT_'):os.environ.pop(k)
os.environ.update(DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
if mode=='on':os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='1'
elif mode=='off':os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0'
import discopt,discopt._rust
from discopt.modeling import from_nl
from discopt._relax import spatial_producer as sp
import discopt.solver as solver
from discopt.solver_tuning import SolverTuning
fixture=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge/inputs/corpus')/case/(case+'.nl')
if not fixture.exists():
    fixture=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(case+'.nl')
receipt={'mode':mode,'case':case,'repeat':repeat,'modules':{},'events':[], 'fixture':str(fixture)}
path=D/'results'/f'qualify-{mode}-{case}-{repeat}.json'
def save():path.write_text(json.dumps(receipt,indent=2,default=str)+'\n')
for module in [discopt,discopt._rust,sp,solver]:
    p=Path(module.__file__);receipt['modules'][module.__name__]={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
orig=sp.build_spatial_kernel_spec
def observe(*args,**kwargs):
    t=time.perf_counter();spec=orig(*args,**kwargs)
    event={'phase':'producer','seconds':time.perf_counter()-t,'declined':spec is None}
    if spec is not None:
        event.update(n_cols=spec['n_cols'],fixed_rows=len(spec['fixed_rhs']),floor=spec.get('meta_onehot_floor'),block_floor=spec.get('meta_onehot_block_floor'))
        if 'meta_onehot_floor' in spec:
            start=int(spec['fixed_row_ptr'][-2]);end=int(spec['fixed_row_ptr'][-1])
            cols=spec['fixed_cols'][start:end];coeffs=spec['fixed_coeffs'][start:end]
            event.update(stored_rhs=float(spec['fixed_rhs'][-1]),row_nnz=len(cols),row_equals_negative_complete_objective=bool((coeffs==-spec['c'][cols]).all()),row_sha256=hashlib.sha256(cols.tobytes()+coeffs.tobytes()+spec['fixed_rhs'][-1:].tobytes()).hexdigest())
    receipt['events'].append(event);save();print(event,flush=True);return spec
sp.build_spatial_kernel_spec=observe
native=discopt._rust.solve_spatial_tree_py
def consume(**kwargs):
    receipt['events'].append({'phase':'actual_rust_call','rows':len(kwargs['fixed_rhs']),'last_rhs':float(kwargs['fixed_rhs'][-1]),'default_route_unchanged':True});save()
    return native(**kwargs)
discopt._rust.solve_spatial_tree_py=consume
m=from_nl(str(fixture));receipt['fixture_sha256']=hashlib.sha256(fixture.read_bytes()).hexdigest()
receipt['settings']={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':(120 if repeat.startswith('long') else 5) if case.startswith('crossdock') else 600}
receipt['tuning']={k:getattr(SolverTuning(),k) for k in ['rlt1_root_bound','rlt1_lagrangian','rlt_lineq','deterministic']}
save();t=time.perf_counter();r=m.solve(**receipt['settings'])
receipt['elapsed']=time.perf_counter()-t
receipt['result']={k:getattr(r,k,None) for k in ['status','objective','bound','bound_valid','node_count','wall_time','algorithm_route','root_bound','solver_stats']}
receipt['feature_imported']='discopt._relax.onehot_floor' in sys.modules
if receipt['feature_imported']:
    helper=Path(sys.modules['discopt._relax.onehot_floor'].__file__)
    receipt['modules']['discopt._relax.onehot_floor']={'path':str(helper),'sha256':hashlib.sha256(helper.read_bytes()).hexdigest()}
save();print(receipt['result'],flush=True)
