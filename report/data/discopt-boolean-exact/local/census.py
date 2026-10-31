"""Structural admission census. Never runs the optimization kernel."""
import csv,json
from pathlib import Path
import discopt.modeling as dm
from discopt.solvers import boolean_exact as exact
root=Path('/home/sgusev/work/minlp-campaign/discopt-boolean')
nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
rows=list(csv.DictReader(open(nl.parent/'instancedata.csv'),delimiter=';'))
records=[]
current=None
class Captured(Exception): pass
def capture(poly,n,*,budget):
 records.append(dict(instance=current,variables=n,terms=len(poly),degree=max((mask.bit_count() for mask in poly),default=0)))
 raise Captured
exact.solve_polynomial=capture
for row in rows:
 if row['name'] not in full or int(row['ncontvars'])>1 or not 1<int(row['nvars'])<=512 or int(row['nintvars'])+int(row['nbinvars'])<1:
  continue
 current=row['name']
 try:
  model=dm.from_nl(str(nl/(current+'.nl')))
  exact.try_solve_boolean(model)
 except Captured:
  print(current,flush=True)
(root/'affected-structure.json').write_text(json.dumps(records,indent=2)+'\n')
(root/'affected.txt').write_text(''.join(r['instance']+'\n' for r in records))
print('Affected structural subset:',len(records))
