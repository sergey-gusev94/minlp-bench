"""Read-only baseline LP observer; never adds a row or changes a bound."""
from pathlib import Path
import hashlib,json,inspect,os,sys
import numpy as np
from scipy.optimize import linprog
from discopt.modeling import from_nl
from discopt.tightening import fbbt_box
from discopt._relax.uniform_relax import build_uniform_relaxation
from discopt._relax.spatial_producer import build_spatial_kernel_spec
from discopt.solver_tuning import current
import discopt,discopt._rust
R=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
m=from_nl(str(R/'source/ex2_1_8.nl'));box=fbbt_box(m)
t=current();rel=build_uniform_relaxation(m,box=(box.lb,box.ub),rlt_lineq=t.rlt_lineq,rlt_ineq=t.rlt_ineq,skip_separable_floor=True,skip_convex_lift=True)
p=rel.model
ans=linprog(p._c,A_ub=p._A_ub,b_ub=p._b_ub,bounds=p._bounds,method='highs',options={'threads':1})
spec=build_spatial_kernel_spec(m,bounds=(box.lb,box.ub))
result={'python':sys.executable,'discopt_file':discopt.__file__,'rust_file':discopt._rust.__file__,'rust_sha256':digest(discopt._rust.__file__),'environment':{k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']},'module_hashes':{inspect.getsourcefile(f):digest(inspect.getsourcefile(f)) for f in [from_nl,fbbt_box,build_uniform_relaxation,build_spatial_kernel_spec,current]},'settings':{'rlt_lineq':t.rlt_lineq,'rlt_ineq':t.rlt_ineq},'box':{'lb':box.lb.tolist(),'ub':box.ub.tolist(),'infeasible':box.infeasible,'n_tightened':box.n_tightened},'producer_accepted':spec is not None,'spec_n_cols':spec['n_cols'],'spec_n_orig':spec['n_orig'],'lp_rows':p._A_ub.shape[0],'lp_success':ans.success,'lp_message':ans.message,'lp_value':ans.fun+rel.obj_offset,'lp_primal':ans.x.tolist(),'lp_matrix':{'A':p._A_ub.toarray().tolist(),'b':p._b_ub.tolist(),'c':p._c.tolist(),'bounds':p._bounds,'offset':rel.obj_offset},'lp_duals':{'ineqlin':ans.ineqlin.marginals.tolist(),'lower':ans.lower.marginals.tolist(),'upper':ans.upper.marginals.tolist()},'monomial_map':{str(k):v for k,v in rel.monomial_map.items()},'note':'One original model, default from_nl and FBBT, native-producer equivalent real-box LP. scipy/HiGHS diagnostic LP only; omits later default OBBT, cuts and search. No feature row, altered bound, solver timing or default solve claim.'}
(R/'source/discopt-observation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
