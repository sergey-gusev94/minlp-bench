"""Additional default native-route OFF control; no polish or feature activation."""
import os,sys,json,time,hashlib
from pathlib import Path
for k in list(os.environ):
    if k.startswith('DISCOPT_'):os.environ.pop(k)
os.environ.update(DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
if sys.argv[1]=='off':os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0'
import discopt,discopt._rust
import discopt.modeling as dm
from discopt._relax import spatial_producer as sp
m=dm.Model('small-native-off-control');x=m.continuous('x',lb=0,ub=1);y=m.continuous('y',lb=0,ub=1);m.minimize(-x*y)
start=time.perf_counter();r=m.solve(deterministic=True,threads=1,max_nodes=1,time_limit=600);wall=time.perf_counter()-start
out={'source':'exact objective -x*y, continuous [0,1]^2, no rows; synthetic OFF control only, no feature or general completeness authority','settings':{'deterministic':True,'threads':1,'max_nodes':1,'time_limit':600,'DISCOPT_MILP_CONCURRENT_CROSS':'0'},'result':{k:getattr(r,k,None) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','solver_stats']},'elapsed':wall,'feature_imported':'discopt._relax.onehot_floor' in sys.modules,'modules':{mod.__name__:{'path':mod.__file__,'sha256':hashlib.sha256(Path(mod.__file__).read_bytes()).hexdigest()} for mod in [discopt,discopt._rust,sp]}}
D=Path(__file__).resolve().parents[1];(D/'results'/('continuous-control-'+sys.argv[1]+'-'+sys.argv[2]+'.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if not (r.algorithm_route or '').startswith('native-spatial') or r.status!='optimal' or wall>=4 or out['feature_imported']:raise ValueError('unqualified native OFF control')
