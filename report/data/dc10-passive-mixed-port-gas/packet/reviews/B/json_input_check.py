"""Check authored physical fixture JSON tokens for duplicate names; not a parser feature."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parents[2];B=Path(__file__).resolve().parent
count=0

def unique(pairs):
 global count
 ans={}
 for k,v in pairs:
  assert k not in ans,('duplicate',k)
  ans[k]=v
 count+=1
 return ans
rows=[]
for path in ['fixtures.json','results/constructed-states.json']:
 data=(P/path).read_bytes();obj=json.loads(data,object_pairs_hook=unique)
 rows.append(dict(path=path,sha256=hashlib.sha256(data).hexdigest()))
(B/'json-input-check.json').write_text(json.dumps(dict(status='PASS',object_maps_checked=count,inputs=rows,scope='retained authored fixture/maps only; check(f) receives in-memory model maps, no untrusted external JSON parser claimed'),indent=2)+'\n')
print('PASS',count,'authored object maps; no duplicate names')
