"""One qualification solve; numerical contracts and activation, no timing claim."""
import argparse,json,sys
from pathlib import Path
import numpy as np
from discopt.modeling import from_nl
from discopt.validation.feasibility import verify_point
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import make_case

p=argparse.ArgumentParser();p.add_argument('case');p.add_argument('out');p.add_argument('--on',action='store_true');a=p.parse_args()
if a.case.startswith('core'):
 model,expected=make_case(a.case)
else:
 model=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+a.case+'.nl');expected=None
result=model.solve(time_limit=3600 if not a.on else 60,max_nodes=3 if not a.on else 100,deterministic=True,threads=1)
point=None
if result.x:
 point=np.concatenate([np.asarray(result.x[v.name]).reshape(-1) for v in model._variables])
 check=verify_point(model,point,with_objective=True)
 assert check.ok,(a.case,check)
if a.on:
 assert result.algorithm_route.startswith('cardinality-core:'),(a.case,result.algorithm_route)
 assert result.objective==result.bound==expected,(a.case,result.objective,result.bound,expected)
record={'case':a.case,'status':result.status,'objective':result.objective,'bound':result.bound,'nodes':result.node_count,'route':result.algorithm_route,'stats':result.solver_stats,'expected':expected,'point_verified':point is not None}
Path(a.out).write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record),flush=True)
