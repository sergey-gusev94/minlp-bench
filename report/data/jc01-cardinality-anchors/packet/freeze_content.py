"""Author-owned byte inventory. Read/write only this packet; no native execution."""
from pathlib import Path
import json,hashlib,sys
P=Path(__file__).resolve().parent
files=[]
for p in sorted(P.rglob('*')):
 if not p.is_file() or p.relative_to(P).parts[0]=='reviews' or p.name in {'FINAL-CONTENT.json','SEAL.json','SHA256SUMS'}:continue
 data=p.read_bytes();files.append({'path':str(p.relative_to(P)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
obj={'schema':1,'scope':'all final scientific/source/report/check bytes; reviews and outer integrity seals excluded to avoid self-reference','ready_for_code':False,'report_integration_pending':True,'files':files}
b=(json.dumps(obj,indent=2)+'\n').encode()
if '--verify' in sys.argv:
 assert b==(P/'FINAL-CONTENT.json').read_bytes(),'CONTENT DRIFT'
else:(P/'FINAL-CONTENT.json').write_bytes(b)
print(hashlib.sha256(b).hexdigest(),len(files),'files')
