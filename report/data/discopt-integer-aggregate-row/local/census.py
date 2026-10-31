"""Read relevant NL sources and run bounded row recognition; no solves."""
from pathlib import Path
import json,traceback,gc
from discopt.modeling import from_nl
from discopt._integer_aggregate_row import derive_rows
ROOT=Path(__file__).resolve().parent
NAMES=(ROOT.parent/'scip'/'census-input.txt').read_text().splitlines()
LIB=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
records=[]
with (ROOT/'source-census.jsonl').open('w') as stream:
 for i,name in enumerate(NAMES):
  record={'name':name}
  try:
   model=from_nl(str(LIB/(name+'.nl')))
   cuts,stats=derive_rows(model)
   record.update(stats)
   record['matched']=bool(cuts)
   record['cut_intervals']=[{'weights':list(c.weights),'lower':c.lower,'upper':c.upper} for c in cuts]
   del model,cuts
  except Exception as error:
   record['error']=repr(error)
  stream.write(json.dumps(record)+'\n');stream.flush();records.append(record)
  if i%10==0:gc.collect()
matched=[r['name'] for r in records if r.get('matched')]
(ROOT/'affected.txt').write_text(''.join(n+'\n' for n in matched))
(ROOT/'affected.json').write_text(json.dumps({'definition':'Original normalized scalar constraint rows in declared integer coordinates within 128 variables and bounded polynomial grammar/bit/work limits, whose convex upper or concave lower side is an exact rank-one quadratic in a primitive integer weighted aggregate. Other model structure is unrestricted. Header screen covers every MINLPLib source with a nonlinear row and at least one declared integer coordinate; sources are read and recognized, never solved.','scanned':len(records),'matched':matched,'errors':[r for r in records if 'error' in r]},indent=2)+'\n')
print(json.dumps({'scanned':len(records),'matches':matched,'errors':[r for r in records if 'error' in r]}))
