"""Experimental SCIP pipeline: checked original proof -> full-objective lower cut.
Creates a private native instance; never changes production or a caller's model.
"""
from pathlib import Path
from fractions import Fraction as Q
import time,tempfile,shutil,hashlib,math,numpy as np
from pyscipopt import Model as SCIP,quicksum
from discopt.modeling.core import from_nl,VarType
from nl_mapping import original_columns
from scip_seed1715 import install
from bound_data_core2102 import solve as proof_solve
from bound_data_core2102 import verify as proof_verify
from nl_objective_map2052 import declared_linear

def downward(value):
 value=Q(value);f=float(value)
 if not math.isfinite(f):raise ValueError('nonfinite_objective_bound')
 return math.nextafter(f,-math.inf)if Q.from_float(f)>value else f

def run(path,omitted_indices,core_type='equality',use_certificate=True,seconds=5.):
 start=time.perf_counter();path=Path(path);payload=path.read_bytes();digest=hashlib.sha256(payload).hexdigest();out=dict(injected=False,native_called=True,use_certificate=use_certificate,input_sha256=digest,original_loads=1)
 with tempfile.TemporaryDirectory(prefix='native-proof-')as tmp:
  copy=Path(tmp)/'problem.nl';copy.write_bytes(payload)
  for suffix in ['.col','.row']:
   if path.with_suffix(suffix).exists():shutil.copy2(path.with_suffix(suffix),copy.with_suffix(suffix))
  original=from_nl(str(copy));s=SCIP();s.hideOutput();s.readProblem(str(copy));columns=original_columns(s,copy,len(original._variables));s.setRealParam('numerics/feastol',1e-9);s.setRealParam('limits/gap',1e-6);s.setRealParam('limits/absgap',1e-7);s.setIntParam('parallel/maxnthreads',1)
  entries=dict(original._nl_repr.initial_point())
  if len(entries)==len(original._variables):out['common_seed']=install(s,original,columns,[entries[j]for j in range(len(original._variables))])
  if use_certificate:
   remaining=seconds-(time.perf_counter()-start)
   proof=proof_solve(original,omitted_indices,core_type=core_type,seconds=max(.01,min(1.,remaining)));out['proof']=proof
   if proof['status']in ['strict_original_model_gap_certificate','verified_original_bounds_open','verified_original_lower_bound']:
    out['proof_check']=proof_verify(original,proof)
    try:expected=declared_linear(payload,len(columns))
    except (ValueError,UnicodeError,IndexError):expected=None
    original_names={v.name for v in columns};aux=[v for v in s.getVars()if v.name not in original_names and v.getObj()!=0.]
    if expected is not None and all(Q.from_float(v.getObj())==expected[j]for j,v in enumerate(columns))and len(aux)==1 and aux[0].name=='nlobjvar'and aux[0].getObj()==1.:
     offset=Q.from_float(s.getObjoffset());rhs=downward(proof['lower']-offset);coefficients=[(v,v.getObj())for v in s.getVars()if v.getObj()!=0.];s.addCons(quicksum(c*v for v,c in coefficients)>=rhs,name='checked_full_objective_lower');out['objective_cut']=dict(rhs=rhs,offset=offset,proof_lower=proof['lower'],coefficients=[(v.name,c)for v,c in coefficients]);out['injected']=True
     out['proof_seed_policy']='not_installed_in_bound_only_comparison'
    else:out['injection_decline']='native_linear_objective_mapping'
  s.setRealParam('limits/time',max(.001,min(4.5,seconds-(time.perf_counter()-start))));s.optimize();best=s.getBestSol();point=[s.getSolVal(best,v)for v in columns]if best else None;out.update(status=str(s.getStatus()),bound=s.getDualbound(),objective=s.getObjVal()if best else None,point=point,nodes=s.getNNodes(),total_wall=time.perf_counter()-start)
  if point is not None:
   obj,cv,bv=original._nl_repr.evaluate_point(np.array(point));integ=max([abs(point[j]-round(point[j]))for j,v in enumerate(original._variables)if v.var_type in [VarType.BINARY,VarType.INTEGER]]or[0.]);out['validation']=dict(objective=obj,constraint=cv,bound=bv,integrality=integ,accepted=max(cv,bv,integ)<=1e-7 and abs(obj-out['objective'])<=max(1e-7,1e-6*abs(obj)))
  else:out['validation']=dict(accepted=False)
  lo,up=out['bound'],out['objective'];gap=None if up is None else up-lo;out['qualified']=bool(out['total_wall']<=seconds and out['validation']['accepted']and gap is not None and math.isfinite(gap)and abs(lo)<1e19 and gap>=-1e-7 and(gap<=1e-7 or gap<=1e-6*max(abs(lo),abs(up),1e-10)))
 assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
 return out
