"""Output-only profile observer: default solve, no replacements or feature rows."""
import sys,os,json,time,hashlib,traceback
from pathlib import Path
R=Path(__file__).resolve().parent
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',DISCOPT_MILP_CONCURRENT_CROSS='0')
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import numpy as np
import discopt,discopt._rust as rust
from discopt.modeling import from_nl
from discopt._relax.canonical_expr import canonicalize
from discopt._relax.mccormick_lp import MccormickLPRelaxer
from discopt._relax.mccormick_lp import _tuning

def conv(x):
 if isinstance(x,np.ndarray):return x.tolist()
 if isinstance(x,np.generic):return x.item()
 if isinstance(x,(str,int,float,bool,type(None))):return x
 if isinstance(x,dict):return {str(k):conv(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [conv(v) for v in x]
 return repr(x)
def write(n,x): (R/n).write_text(json.dumps(x,indent=2,allow_nan=True)+'\n')
def modeldata(m):
 d=canonicalize(m)
 return {'domains':[{'name':v.name,'lb':float(v._lb),'ub':float(v._ub),'type':str(v.var_type)} for v in m._variables], 'objective':repr(d.objective.key) if d.objective else None,'sense':str(m._objective.sense),'rows':[{'source':int(i),'body':repr(n.key),'sense':str(m._constraints[i].sense)} for i,n in zip(d.constraint_index,d.constraints)]}
def matrix(a):
 if a is None:return None
 from scipy.sparse import csr_matrix
 a=csr_matrix(a);return {'shape':list(a.shape),'indptr':a.indptr.tolist(),'indices':a.indices.tolist(),'data':a.data.tolist()}
code=MccormickLPRelaxer.solve_at_node.__code__;entries=[];captures=[];start=time.perf_counter();observer_seconds=0

def profile(frame,event,arg):
 global observer_seconds
 if frame.f_code is not code or event!='return':return
 t=time.perf_counter();v=frame.f_locals;self=v['self']
 entry={'return_line':frame.f_lineno,'elapsed':t-start,'status':getattr(arg,'status',None),'separate':v.get('separate'),'cold_milp_present':'milp' in v,'skip_pool_separators':v.get('skip_pool_separators'),'yield_round':v.get('yield_round'),'caller':frame.f_back.f_code.co_name if frame.f_back else None};entries.append(entry)
 if len(captures)<2 and 'milp' in v and v.get('separate'):
  milp=v['milp'];res=v.get('res');idx=len(captures);entry['capture']=idx
  data={'entry':entry,'result':conv(vars(arg)) if hasattr(arg,'__dict__') else repr(arg),'res':conv(vars(res)) if hasattr(res,'__dict__') else repr(res),'presep':conv(vars(v['_presep_res'])) if hasattr(v.get('_presep_res'),'__dict__') else None,'varmap':conv(v.get('varmap')),'model':modeldata(self._model),'node_lb':conv(v.get('node_lb')),'node_ub':conv(v.get('node_ub')),'n_orig':self._n_orig,'psd_cuts':self._psd_cuts,'rlt_cuts':self._rlt_cuts,'separation_timers':conv(self._sep_timers),'lp':{'c':conv(milp._c),'A_ub':matrix(milp._A_ub),'b_ub':conv(milp._b_ub),'A_eq':matrix(milp._A_eq),'b_eq':conv(milp._b_eq),'bounds':conv(milp._bounds) if hasattr(milp,'_bounds') else None,'attributes':list(vars(milp))}}
  write(f'discopt-checkpoint-{idx}.json',data);captures.append(idx)
 observer_seconds+=time.perf_counter()-t
try:
 m=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/waterno2_06.nl');write('discopt-loaded-source.json',modeldata(m));write('discopt-tuning.json',conv(vars(_tuning())))
 sys.setprofile(profile)
 result=m.solve(time_limit=45,threads=1)
 sys.setprofile(None)
 final=conv(vars(result));status='returned'
except BaseException:
 sys.setprofile(None);final=traceback.format_exc();status='observer-or-solve-failed'
write('discopt-observation.json',{'status':status,'result':final,'entries':entries,'captures':captures,'elapsed_seconds':time.perf_counter()-start,'copy_observer_seconds':observer_seconds,'env':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','OMP_','MKL_','OPENBLAS_','NUMEXPR_'))},'python':sys.executable,'module':discopt.__file__,'rust':rust.__file__,'selection':'waterno2_06 only; first two cold solve_at_node returns with separate=True, regardless of status or violation; all attempted calls retained; no route override','authority':'Floating baseline LP proposals; exact source and offline validity checked separately.'})
print(status,len(entries),len(captures))
