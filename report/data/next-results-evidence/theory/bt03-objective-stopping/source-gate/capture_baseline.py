import os,sys,json,hashlib,pathlib,time,traceback,inspect
OUT=pathlib.Path(__file__).parent; DATA=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
import discopt
from discopt.modeling import from_nl
import discopt._rust as rust
import discopt._relax.obbt as obbt
import discopt._relax.mccormick_lp as mc
from discopt._relax.term_classifier import classify_nonlinear_terms
from discopt._relax.model_utils import flat_variable_bounds
import numpy as np

def enc(x):
 if isinstance(x,np.ndarray):return x.tolist()
 if isinstance(x,np.generic):return x.item()
 if isinstance(x,dict):return {str(k):enc(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [enc(v) for v in x]
 if isinstance(x,(int,float,bool,str)) or x is None:return x
 return str(x)
def hashfile(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def lpdata(m):
 a=m._A_ub;return {'c':enc(m._c),'obj_offset':enc(m._obj_offset),'bounds':enc(m._bounds),'A_ub':enc(a.toarray() if hasattr(a,'toarray') else a),'b_ub':enc(m._b_ub),'build_truncated':bool(getattr(m,'_build_truncated',False))}
name=sys.argv[1]; rec={'baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','python':sys.executable,'package':discopt.__file__,'extension':rust.__file__,'extension_sha256':hashfile(rust.__file__),'nl':str(DATA/(name+'.nl')),'nl_sha256':hashfile(DATA/(name+'.nl')),'env':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','OMP_','OPENBLAS_','JAX_','XLA_','PYTHON','MKL_','NUMBA_'))},'kwargs':{'threads':1,'deterministic':True,'max_nodes':1,'time_limit':60},'root_calls':[],'sweeps':[],'builds':[],'probe_count':0,'diagnostic':'Read-only isolated frozen source with in-memory pass-through wrappers. Separate post-solve objective checkpoint is numerical proposal only; no validated AF1 stop and no speed claim.'}
realroot=obbt.obbt_tighten_root;realsweep=obbt.run_obbt_on_relaxation;realbuild=mc.build_milp_relaxation;realprobe=obbt._PersistentProbeLP.solve
lastcontext={}
def build(*a,**k):
 t=time.perf_counter();r=realbuild(*a,**k);rec['builds'].append({'seconds_observed':time.perf_counter()-t,'override':enc(k.get('bound_override')),'varmap':enc(r[1]),'lp':lpdata(r[0]),'context':[f.function for f in inspect.stack()[1:5]]});return r
def probe(*a,**k):
 rec['probe_count']+=1;return realprobe(*a,**k)
def sweep(*a,**k):
 entry={'context':[f.function for f in inspect.stack()[1:5]],'n_orig':a[1] if len(a)>1 else k.get('n_orig'),'kwargs':enc(k),'lp_before':lpdata(a[0])};rec['sweeps'].append(entry);t=time.perf_counter();r=realsweep(*a,**k);entry['seconds_observed']=time.perf_counter()-t;entry['result']=enc(vars(r));return r
def root(*a,**k):
 entry={'context':[f.function for f in inspect.stack()[1:6]],'kwargs':enc(k),'lb_in':enc(a[1]),'ub_in':enc(a[2])};rec['root_calls'].append(entry);t=time.perf_counter();r=realroot(*a,**k);entry['seconds_observed']=time.perf_counter()-t;entry['result']=enc(vars(r));lastcontext.update(model=a[0],lb=r.lb,ub=r.ub);return r
mc.build_milp_relaxation=build;obbt.run_obbt_on_relaxation=sweep;obbt.obbt_tighten_root=root;obbt._PersistentProbeLP.solve=probe
try:
 model=from_nl(rec['nl']);rec['model']={'nvar':sum(v.size for v in model._variables),'ncons':len(model._constraints),'objective':str(model._objective),'var_types':[str(v.var_type) for v in model._variables],'constraints':[str(c) for c in model._constraints],'terms':enc(vars(classify_nonlinear_terms(model)))}
 r=model.solve(**rec['kwargs']);rec['outcome']={k:enc(getattr(r,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified']}
 if lastcontext:
  m=lastcontext['model'];relaxer=mc.MccormickLPRelaxer(m,build_incremental=False);t=time.perf_counter();rebuilt,varmap=realbuild(relaxer._model,relaxer._terms,relaxer._disc,bound_override=(lastcontext['lb'],lastcontext['ub']));buildseconds=time.perf_counter()-t
  oracle=obbt.get_exact_dual_lp_solver() or obbt.get_exact_lp_solver();t=time.perf_counter();p=oracle(c=rebuilt._c,A_ub=rebuilt._A_ub,b_ub=rebuilt._b_ub,bounds=rebuilt._bounds,time_limit=1.0);secs=time.perf_counter()-t
  rec['post_solve_checkpoint']={'build_seconds_observed':buildseconds,'lp_seconds_observed':secs,'status':enc(p.status),'objective':enc(p.objective),'lp':lpdata(rebuilt),'varmap':enc(varmap),'scope':'Rebuilt final returned box after baseline solve, not a mid-sweep checkpoint, no cutoff; numerical observation only, not exact feasibility/certified bound.'}
except BaseException as e:rec['error']=repr(e);rec['traceback']=traceback.format_exc()
finally:
 (OUT/(name+'-baseline-trace.json')).write_text(json.dumps(rec,indent=2,allow_nan=True)+'\n');print(name,rec.get('outcome'), 'root',len(rec['root_calls']),'sweeps',len(rec['sweeps']),'probes',rec['probe_count'],'error',rec.get('error'),flush=True)
