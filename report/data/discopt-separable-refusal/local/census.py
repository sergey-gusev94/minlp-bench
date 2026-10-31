"""Record prospective structural footprint; no optimization or timings."""
import csv,json
from pathlib import Path
import discopt.modeling as dm
from discopt._relax.separable_refusal import futile_separable_expansion
from discopt._relax.milp_relaxation import _flatten_additive_terms,_DISTRIBUTE_TERM_BUDGET
r=Path('/home/sgusev/work/minlp-campaign/separable-refusal');nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
rows=list(csv.DictReader(open(nl.parent/'instancedata.csv'),delimiter=';'))
footprint=[]; admitted=[];errors=[]
for row in rows:
 if row['name'] not in full or not 32<=int(row['nvars'])<=128:continue
 name=row['name'];footprint.append(name)
 try:
  model=dm.from_nl(str(nl/(name+'.nl')))
  expressions=[model._objective.expression] if model._objective else[]
  expressions+=[row.body for row in model._constraints]
  count=0
  for expr in expressions:
   terms=[];_flatten_additive_terms(expr,1.0,terms)
   count+=sum(futile_separable_expansion(term,model,expansion_limit=_DISTRIBUTE_TERM_BUDGET) for _,term in terms)
  if count:admitted.append(dict(instance=name,raw_terms=count))
 except RecursionError:errors.append(dict(instance=name,error='Earlier additive flattening exceeded recursion limit'))
(r/'affected.txt').write_text('\n'.join(footprint)+'\n');(r/'source-census.json').write_text(json.dumps(dict(structural_footprint=footprint,admitted_original_terms=admitted,earlier_errors=errors),indent=2)+'\n')
print('Declared structural footprint',len(footprint));print('Original objective/row admissions',admitted);print('Earlier scan errors',errors)
