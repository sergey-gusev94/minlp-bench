"""Read-only installed-baseline source/carrier observer; no solve or feature rows."""
from pathlib import Path
import json,hashlib,time,traceback,inspect
import discopt,discopt._rust as rust
from discopt.modeling import from_nl
from discopt._relax.canonical_expr import canonicalize
from discopt._relax.milp_relaxation import build_milp_relaxation
from discopt._relax import uniform_relax
R=Path(__file__).resolve().parent
(R/'evidence').mkdir(exist_ok=True)
D=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
source={}
for rel in ['modeling/core.py','_relax/canonical_expr.py','_relax/uniform_relax.py','_relax/milp_relaxation.py']:
 p=Path(discopt.__file__).parent/rel
 source[rel]={'path':str(p),'sha256':sha(p),'matches_frozen':p.read_bytes()==(R/'inputs/discopt/python/discopt'/rel).read_bytes()}
assert all(x['matches_frozen'] for x in source.values())
result={'python':__import__('sys').executable,'rust':{'path':rust.__file__,'sha256':sha(Path(rust.__file__))},'modules':source,'selection':'all five historical regenerated waterno2 cases, plus chp_partload, super3t, ghg_2veh, ghg_3veh, ex8_4_7, lnts100; selected before results, including adverse/unsupported controls','cases':[]}
for name in ['waterno2_06','waterno2_09','waterno2_12','waterno2_18','waterno2_24','chp_partload','super3t','ghg_2veh','ghg_3veh','ex8_4_7','lnts100']:
 p=D/(name+'.nl');rec={'name':name,'nl_sha256':sha(p)};t=time.monotonic()
 try:
  m=from_nl(str(p)); d=canonicalize(m)
  powers={}
  for n in d.nodes:
   if n.kind=='pow' and n.children[0].kind=='var':powers.setdefault(n.children[0].payload,set()).add(n.payload)
  candidates={i:sorted(v) for i,v in powers.items() if 2 in v and (3 in v or -1 in v)}
  domains=[{'name':v.name,'lb':float(v._lb),'ub':float(v._ub),'type':str(v.var_type)} for v in m._variables]
  rec.update(nvar=len(m._variables),ncon=len(m._constraints),nodes=len(d.nodes),bare_power_candidates=candidates)
  data={'domains':domains,'objective':repr(d.objective.key) if d.objective else None,'sense':str(m._objective.sense),'rows':[{'source':i,'body':repr(n.key),'sense':str(m._constraints[i].sense)} for i,n in zip(d.constraint_index,d.constraints)]}
  (R/'evidence').mkdir(exist_ok=True);(R/'evidence'/(name+'-source.json')).write_text(json.dumps(data,indent=2)+'\n')
  if name in ['waterno2_06','chp_partload']:
   # Use actual default public builder with default flags; terms/disc_state ignored at an unpartitioned root.
   rel,vm=build_milp_relaxation(m,None,None)
   rec['varmap']={k:repr(v) for k,v in vm.items() if k in ['monomial','bilinear','univariate','monomial_var_map','bilinear_var_map','univariate_atom_specs']}
   rec['all_varmap_keys']=list(vm)
   rec['columns']=len(rel._c)
 except Exception as e:rec['error']=repr(e);rec['traceback']=traceback.format_exc()
 rec['observer_seconds']=time.monotonic()-t
 result['cases'].append(rec)
(R/'evidence/discopt-observation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps([{k:v for k,v in r.items() if k not in ['varmap','traceback']} for r in result['cases']],indent=2))
