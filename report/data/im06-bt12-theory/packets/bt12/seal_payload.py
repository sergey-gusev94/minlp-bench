from pathlib import Path
import json,hashlib,datetime
O=Path(__file__).resolve().parent
excluded={'PAYLOAD-MANIFEST.json','PAYLOAD.sha256','FINAL-RECEIPT.json'}
rows=[]
for p in sorted(O.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(O)
 if rel.parts[0]=='reviews' or str(rel) in excluded:continue
 data=p.read_bytes();rows.append({'path':str(rel),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
obj={'schema':1,'topic':'BT12','ready_for_code':False,'ready_for_implementation':False,'decision':'bounded-deferral-stable-demand-source-cost-gate','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'excluded_envelope':['reviews/**','FINAL-RECEIPT.json'],'files':rows}
data=(json.dumps(obj,indent=2)+'\n').encode()
with (O/'PAYLOAD-MANIFEST.json').open('xb') as f:f.write(data)
with (O/'PAYLOAD.sha256').open('x') as f:f.write(hashlib.sha256(data).hexdigest()+'  PAYLOAD-MANIFEST.json\n')
print(hashlib.sha256(data).hexdigest(),len(rows),'files',sum(r['bytes'] for r in rows),'bytes')
