"""Pass-through baseline call observation. No solver algorithm or option changes."""
from pathlib import Path
import os,sys,json,hashlib,traceback,inspect,math
O=Path(__file__).resolve().parent
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/bt03-objective-stopping/source-gate')
prov=json.loads((BASE/'runtime-provenance.json').read_text())
for name,want in prov['runtime_files'].items():
 assert hashlib.sha256((BASE/name).read_bytes()).hexdigest()==want,name
sys.path.insert(0,str(BASE/'runtime'))
import numpy as np
import discopt,discopt._rust as rust
import discopt._relax.obbt as obbt
from discopt.modeling import from_nl
from discopt.modeling.core import VarType
name=sys.argv[1]; dest=O/'diagnostics'/(name+'-r3');dest.mkdir(parents=True,exist_ok=False)
def enc(v):
 if isinstance(v,np.ndarray):return enc(v.tolist())
 if isinstance(v,np.generic):return enc(v.item())
 if isinstance(v,float):return {'float_hex':v.hex()}
 if isinstance(v,(list,tuple)):return [enc(x) for x in v]
 if isinstance(v,dict):return {str(k):enc(x) for k,x in v.items()}
 if v is None or isinstance(v,(str,int,bool)):return v
 return str(v)
def sha(data):return hashlib.sha256(data).hexdigest()
def payload(m):
 a=m._A_ub
 return enc({'c':m._c,'offset':m._obj_offset,'bounds':m._bounds,'A':{'shape':a.shape,'data':a.tocsr().data,'indices':a.tocsr().indices,'indptr':a.tocsr().indptr} if hasattr(a,'tocsr') else a,'b':m._b_ub,'truncated':getattr(m,'_build_truncated',False)})
rec={'baseline':prov['baseline'],'prior_runtime_manifest_sha256':sha((BASE/'runtime-provenance.json').read_bytes()),'python':sys.executable,'pid':os.getpid(),'package':discopt.__file__,'extension':rust.__file__,'extension_sha256':sha(Path(rust.__file__).read_bytes()),'instance':name,'kwargs':{'threads':1,'deterministic':True,'max_nodes':16,'time_limit':10},'root_calls':[],'sweeps':[],'linear_calls':[],'probe_calls':[],'scope':'bounded native default solve, pass-through instrumentation; no exact event or speed claim','env':{k:v for k,v in os.environ.items() if k.startswith(('DISCOPT_','OMP_','OPENBLAS_','MKL_','PYTHON'))}}
roots=[]; originals={k:getattr(obbt,k) for k in ['obbt_tighten_root','run_obbt_on_relaxation','run_obbt']}
def root(*a,**k):
 args=inspect.signature(originals['obbt_tighten_root']).bind(*a,**k).arguments;model=args['model'];mask=np.array([v.var_type in (VarType.INTEGER,VarType.BINARY) for v in model._variables for _ in range(v.size)])
 lo=np.asarray(args['lb']);hi=np.asarray(args['ub']);widths=hi[mask]-lo[mask]
 item={'cutoff':enc(k.get('incumbent_cutoff')),'integer_widths':enc(widths),'continuous_bounds':enc([lo[~mask],hi[~mask]]),'integer_bounds':enc([lo[mask],hi[mask]]),'context':[f.function for f in inspect.stack()[1:6]]};rec['root_calls'].append(item);roots.append(mask)
 try:
  r=originals['obbt_tighten_root'](*a,**k);item['result']=enc(vars(r));return r
 finally:roots.pop()
def sweep(*a,**k):
 m=a[0] if a else k['relaxation'];data=payload(m);serial=json.dumps(data,sort_keys=True).encode();idx=len(rec['sweeps']);fn='lp-%03d.json'%idx;(dest/fn).write_bytes(serial+b'\n')
 item={'cutoff':enc(k.get('incumbent_cutoff')),'lp_file':fn,'coefficients_sha256':sha(serial),'context':[f.function for f in inspect.stack()[1:6]],'candidate_idxs':enc(k.get('candidate_idxs')),'integer_mask':enc(roots[-1]) if roots else None};rec['sweeps'].append(item)
 r=originals['run_obbt_on_relaxation'](*a,**k);item['result']=enc(vars(r));return r
def linear(*a,**k):
 item={'cutoff':enc(k.get('incumbent_cutoff')),'context':[f.function for f in inspect.stack()[1:6]]};rec['linear_calls'].append(item);r=originals['run_obbt'](*a,**k);item['result']=enc(vars(r));return r
original_probe=obbt._PersistentProbeLP.solve
probe_matrices={}
def probe(self,c,lb,ub,basis):
 data=enc({key:getattr(self,key) for key in ['_n','_m','_data','_indices','_indptr','_b']});serial=json.dumps(data,sort_keys=True).encode();digest=sha(serial)
 if digest not in probe_matrices:
  fn='probe-matrix-'+digest+'.json';(dest/fn).write_bytes(serial+b'\n');probe_matrices[digest]=fn
 nz=np.flatnonzero(c);col=int(nz[0]) if len(nz)==1 else None
 item={'matrix_sha256':digest,'c':enc(c),'lb':enc(lb),'ub':enc(ub),'tracked_integer':bool(roots[-1][col]) if roots and col is not None and col<len(roots[-1]) else None}
 rec['probe_calls'].append(item)
 return original_probe(self,c,lb,ub,basis)
obbt._PersistentProbeLP.solve=probe
obbt.obbt_tighten_root=root;obbt.run_obbt_on_relaxation=sweep;obbt.run_obbt=linear
try:
 p=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl');rec['nl_sha256']=sha(p.read_bytes());model=from_nl(str(p));r=model.solve(**rec['kwargs']);rec['outcome']={k:enc(getattr(r,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified']}
except BaseException as e:rec['error']=repr(e);rec['traceback']=traceback.format_exc()
finally:
 obbt._PersistentProbeLP.solve=original_probe
 for k,v in originals.items():setattr(obbt,k,v)
 (dest/'trace.json').write_text(json.dumps(rec,indent=2)+'\n');print(name,rec.get('outcome'),'roots',len(rec['root_calls']),'sweeps',len(rec['sweeps']),'error',rec.get('error'),flush=True)
