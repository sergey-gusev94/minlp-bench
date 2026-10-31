from pathlib import Path
import os,json,sys
for k in list(os.environ):
 if k.startswith('DISCOPT_'):os.environ.pop(k)
os.environ.update(DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
D=Path(__file__).resolve().parents[1]
import discopt.modeling as dm
from discopt.solver_tuning import SolverTuning
m=dm.from_nl(str(D/'inputs/corpus/crossdock_15x7/crossdock_15x7.nl'))
t=SolverTuning()
r=m.solve(time_limit=5,threads=1,deterministic=True,max_nodes=1)
def value(x):return x if x is None or type(x) in (str,int,float,bool) else str(x)
out=dict(authority='single bounded unchanged baseline observation; no feature timing or exact native bound certificate',settings=dict(time_limit=5,threads=1,deterministic=True,max_nodes=1,milp_concurrent_cross=0,rlt1_root_bound=t.rlt1_root_bound,rlt1_lagrangian=t.rlt1_lagrangian),result={k:value(getattr(r,k,None)) for k in ['status','objective','bound','bound_valid','node_count','wall_time']})
(D/'results/discopt-bound.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
