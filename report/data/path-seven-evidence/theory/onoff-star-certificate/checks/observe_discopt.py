"""Read-only baseline observation; no feature rows, bounds, or route changes."""
from pathlib import Path
import json, time
import discopt
from discopt.modeling import from_nl
from discopt._relax.perspective import perspective_objective_terms, perspective_oa_cut_enabled, perspective_disaggregation_enabled
ROOT=Path(__file__).resolve().parents[1]
t=time.monotonic();m=from_nl(str(ROOT/'inputs/st_miqp4.nl'))
print('module',discopt.__file__,flush=True)
print('variables',[(v.name,str(v.var_type),str(v.lb),str(v.ub))for v in m._variables],flush=True)
print('perspective_terms',perspective_objective_terms(m),'oa_enabled',perspective_oa_cut_enabled(),'disaggregation_enabled',perspective_disaggregation_enabled(),flush=True)
print('parse_introspection_wall',time.monotonic()-t,flush=True)
t=time.monotonic();r=m.solve(time_limit=60,threads=1,deterministic=True,max_nodes=1000)
print('solve_wall',time.monotonic()-t,flush=True)
print('result',repr(r),flush=True)
print('result_fields',{k:str(v)for k,v in vars(r).items()},flush=True)
