"""Prospective metadata superset; source admission without solving."""
from pathlib import Path
import csv,json
from discopt.modeling import from_nl
from discopt.solvers.count_frontier import _Source,_Budget,_Decline,try_solve_count_frontier
ROOT=Path('/home/sgusev/work/minlp-campaign/count-frontier/discopt')
DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
rows=list(csv.DictReader(open(DATA/'instancedata.csv'),delimiter=';'))
records=[]
for row in rows:
 if row['name'] not in full or not(2<=int(row['nbinvars'])+int(row['nintvars'])<=64 and int(row['nsemi'])==0 and int(row['ncontvars'])<=1 and 1<=int(row['ncons'])<=3 and int(row['nlincons'])>=1):continue
 name=row['name'];m=from_nl(str(DATA/'nl'/(name+'.nl')))
 try:
  s=_Source(m,_Budget());s.polynomial(m._objective.expression)
  for cons in m._constraints:s.polynomial(cons.body)
  reason='source polynomial parsed; further row/DP guards apply'
 except _Decline as error:reason=str(error)
 records.append(dict(instance=name,nbin=int(row['nbinvars']),nint=int(row['nintvars']),source_check=reason))
(ROOT/'affected.txt').write_text(''.join(r['instance']+'\n' for r in records))
(ROOT/'affected-structure.json').write_text(json.dumps({'definition':'Pinned full-set metadata superset:2<=nbinvars+nintvars<=64;nsemi=0;ncontvars<=1;1<=ncons<=3;nlincons>=1. All matches retained,including source refusals. No objective/status/time selection.','records':records},indent=2)+'\n')
print(json.dumps(records,indent=2))
