"""Structural census only: exact source recognition, no flow or optimization."""
import csv,json,time
from pathlib import Path
from discopt.modeling import from_nl
from discopt.solvers.assignment_flow import _recognize,_Work,_Refusal
root=Path(__file__).parent
library=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
records=[];attempted=[];refusals=[]
for row in csv.DictReader(open(library.parent/'instancedata.csv'),delimiter=';'):
 name=row['name']
 if name not in full or not 4<=int(row['nvars'])<=512 or int(row['ncontvars'])!=0 or not 2<=int(row['ncons'])<=100:
  continue
 attempted.append(name)
 try:
  model=from_nl(str(library/(name+'.nl')))
  data=_recognize(model,_Work(time.perf_counter()+1))
  records.append(dict(instance=name,variables=len(model._variables),items=len(data.rows),groups=len(data.curvature)))
  print(name,flush=True)
 except _Refusal as exc:refusals.append(dict(instance=name,reason=str(exc)))
 except Exception as exc:refusals.append(dict(instance=name,reader_error=type(exc).__name__+':'+str(exc)))
(root/'affected.json').write_text(json.dumps(records,indent=2)+'\n')
(root/'affected.txt').write_text(''.join(r['instance']+'\n' for r in records))
(root/'census-refusals.json').write_text(json.dumps(refusals,indent=2)+'\n')
(root/'census-summary.json').write_text(json.dumps(dict(metadata_candidates=len(attempted),admitted=len(records),attempted=attempted),indent=2)+'\n')
print('Affected structural subset',len(records),'from',len(attempted),'metadata candidates')
