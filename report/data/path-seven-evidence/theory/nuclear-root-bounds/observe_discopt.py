"""Read-only frozen-reader observer; exact polynomial expansion of captured native DAG.
No solve, changed rows, bounds, presolve invocation or native feature implementation.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import hashlib,json,sys,math,subprocess,time
import numpy as np
import discopt
from discopt.modeling import from_nl
from kernel import cw,ratio,upper_float,source_guards,reload_preflight
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'antecedents/research-20260922/benchmark-observations/code/review_nuclear'))
import kchk
names=[r['name'] for r in json.loads((P/'source-selection.json').read_text())['instances']]
base=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline')
installed=Path(discopt.__file__).parent
receipt={'installed':str(installed),'rust_sha256':hashlib.sha256((installed/'_rust.abi3.so').read_bytes()).hexdigest(),'source_checks':[],'kind':'reader-only observation; not default-solve/presolve coverage'}
for f in ['crates/discopt-core/src/nl_parser.rs','python/discopt/modeling/core.py','python/discopt/_relax/presolve_pipeline.py','python/discopt/solver.py']:
 frozen=P/'frozen/discopt'/f
 local=base/'src'/f
 assert local.read_bytes()==frozen.read_bytes()
 if f.startswith('python/'):
  assert (installed.parent/f[len('python/'):]).read_bytes()==frozen.read_bytes()
 receipt['source_checks'].append(dict(path=f,sha256=hashlib.sha256(frozen.read_bytes()).hexdigest(),match=True))
models={}
def native_load(nm):
 m=from_nl(str(P/'inputs/nl'/(nm+'.nl')));r=m._nl_repr
 def add(a,b,s=F(1)):
  o=a.copy()
  for k,v in b.items():o[k]=o.get(k,F(0))+s*v
  return {k:v for k,v in o.items() if v}
 @lru_cache(None)
 def poly(i):
  n=r.get_node(i);t=n['type']
  if t=='constant':return {():F(n['value'])} if n['value'] else {}
  if t=='variable':assert n['size']==1;return {(n['index'],):F(1)}
  if t=='sum_over':
   z={}
   for a in n['terms']:z=add(z,poly(a))
   return z
  if t=='unary_op' and n['op']=='neg':return {k:-v for k,v in poly(n['arg']).items()}
  if t=='binary_op':
   a,b=poly(n['left']),poly(n['right']);op=n['op']
   if op=='+':return add(a,b)
   if op=='-':return add(a,b,F(-1))
   if op=='*':
    z={}
    for ka,va in a.items():
     for kb,vb in b.items():
      k=tuple(sorted(ka+kb));assert len(k)<=2
      z[k]=z.get(k,F(0))+va*vb
    return {k:v for k,v in z.items() if v}
  raise ValueError(('unsupported native DAG',n))
 def bound(x):return ('-INF' if x<0 else 'INF') if math.isinf(x) else F(x)
 V=[dict(name=n,lb=bound(l),ub=bound(u),type=('B' if t in ('binary','integer') and l==0 and u==1 else 'C')) for n,l,u,t in zip(r.var_names(),[r.var_lb(i)[0] for i in range(r.n_vars)],[r.var_ub(i)[0] for i in range(r.n_vars)],r.var_types())]
 C=[]
 for i,id in enumerate(r.constraint_ids()):
  p=poly(id);const=p.get((),F(0));rhs=F(r.constraint_rhs(i))-const;s=r.constraint_sense(i)
  assert s in ('==','<=','>=')
  C.append(dict(name=str(i),lb=rhs if s in ('==','>=') else '-INF',ub=rhs if s in ('==','<=') else 'INF',const=F(0),lin={k[0]:v for k,v in p.items() if len(k)==1},quad={k:v for k,v in p.items() if len(k)==2}))
 p=poly(r.objective_id());O=dict(sense='min' if r.objective_sense=='minimize' else 'max',const=p.get((),F(0)),lin={k[0]:v for k,v in p.items() if len(k)==1},quad={k:v for k,v in p.items() if len(k)==2})
 models[nm]=(V,C,O)
 return V,C,O
kchk.ns.load=native_load
records=[]
for nm in names:
 t=time.monotonic()
 try:
  rep,info,S=kchk.check(nm)
  source_guards(rep,info)
  reload_preflight(*models[nm],S,info)
  N=S['N'];G=[[S['G'].get((i,j),F(0)) for j in range(N)] for i in range(N)]
  A=np.array(G,dtype=float);ev,w=np.linalg.eig(A);w=np.abs(w[:,np.argmax(ev.real)].real);w=np.maximum(w/w.max(),1e-12)
  wr=[F(float(x)).limit_denominator(10**9) for x in w];assert all(wr)
  h=[info['KF']]*N;value=cw(G,h,wr)
  # Saved y is an arbitrary proposal even if node order differs; exact recheck supplies authority.
  old=next(x for x in json.loads((P/'antecedents/research-20260922/benchmark-observations/nuclear_cw_bounds.json').read_text()) if x['name']==nm)
  V=[S['Vw'][i] for i in range(N)];c=[S['peak'][i,S['T']-1] for i in range(N)]
  pv,iterations=ratio(G,h,list(map(F,old['y'])),V,c)
  records.append(dict(name=nm,status='recognized used E/N/B/K/peak rows and sign/domain requirements',family=info['fam'],N=N,T=S['T'],bounds_exact_binary_DAG=True,cw=str(value),peak=str(pv),best=str(min(value,pv)),upper_float=upper_float(min(value,pv)),max_rowsum=str(max(map(sum,G))),elapsed_observer_seconds=time.monotonic()-t,default_presolve_observed=False,source_map={'k':{str(k):v for k,v in S['kvar'].items()},'phi':{str(k):v for k,v in S['phi'].items()},'lambda':S['lam']},w=list(map(str,wr)),y=old['y']))
 except Exception as e:records.append(dict(name=nm,status='REFUSE',error=repr(e),elapsed_observer_seconds=time.monotonic()-t))
 print(nm,records[-1]['status'],flush=True)
 (P/'discopt-reader.json').write_text(json.dumps(dict(receipt=receipt,records=records),indent=2)+'\n')
