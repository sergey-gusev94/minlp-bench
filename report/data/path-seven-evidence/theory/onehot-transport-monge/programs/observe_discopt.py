from pathlib import Path
import sys,json,hashlib,time,traceback
D=Path(__file__).resolve().parents[1];sys.path.insert(0,str(D/'programs'))
from census import sa,source
import discopt,discopt._rust,discopt.modeling.core as core
from fractions import Fraction as F
def hashfile(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
result={'authority':'bounded original-model introspection only; no solve/feature/native bound publication','python':sys.executable,'modules':{},'checks':{}}
for mod in [discopt,discopt._rust,core]:
 result['modules'][mod.__name__]={'path':mod.__file__,'sha256':hashfile(mod.__file__)}
result['checks']['core_matches_frozen']=hashfile(core.__file__)==hashfile(D/'inputs/frozen/discopt/python/discopt/modeling/core.py')
for name in ['crossdock_15x7']:
 try:
  p=D/'inputs/corpus'/name/(name+'.nl');m=core.from_nl(str(p))
  ca=sa._Canonical(time.perf_counter()+10)
  labels=tuple('ordinal_'+str(i) for i in range(len(m._variables)))
  (dom,sense,obj,rows),mapping=sa._imported_source(m,ca,labels,None)
  ex=sa.ExactSource(labels,dom,sense,tuple(ca.nodes),obj,rows)
  s=source(ex,('observed original model',));raw=json.loads((p.parent/'source.json').read_text())
  def poly(p):return [[list(mon),str(v)] for mon,v in p]
  def normalize(s,p):return ('<=',[[list(mon),str(-F(v))] for mon,v in p]) if s=='>=' else (s,[[list(mon),str(v)] for mon,v in p])
  actual=[normalize(r.sense,r.polynomial) for r in s.rows];expected=[normalize(r['sense'],r['polynomial']) for r in raw['rows']]
  ok=(s.names==tuple(raw['names']) and [[k,str(lo),str(hi)] for k,lo,hi in dom]==raw['domains'] and sense==raw['sense'] and poly(s.objective)==raw['objective'] and actual==expected)
  result[name]={'full_original_polynomial_domain_row_comparison':ok,'n':len(dom),'rows':len(rows),'objective_terms':len(s.objective),'mapping_positions':mapping.original_to_model,'native_names':mapping.model_columns,'exact_polynomial_module_available':False}
  try:
   import discopt._relax.exact_polynomial
   result[name]['exact_polynomial_module_available']=True
  except ImportError as e:result[name]['old_builder_import_failure']=str(e)
 except Exception as e:result[name]={'error':repr(e),'traceback':traceback.format_exc()}
(D/'results/discopt-observer.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='crossdock_15x7'},indent=2));print({k:v for k,v in result.get('crossdock_15x7',{}).items() if k not in ('native_names','mapping_positions')})
