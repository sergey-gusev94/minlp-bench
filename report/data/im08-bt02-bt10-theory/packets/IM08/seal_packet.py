"""Seal scientific payload; review/readiness metadata deliberately excluded."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
excluded={'payload-manifest.json','ready.json','final-seal.json','review-coordination.json'}
records=[]
for p in sorted(OUT.rglob('*')):
    rel=p.relative_to(OUT)
    if not p.is_file() or rel.parts[0]=='reviews' or '__pycache__' in rel.parts or (len(rel.parts)==1 and p.name in excluded):continue
    b=p.read_bytes();records.append(dict(path=str(rel),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
payload=dict(schema=1,scope='Complete scientific payload including full frozen inputs; excludes only reviews, interpreter cache, and final binding metadata.',family='IM08',ready_for_code=False,report_integration_pending=True,records=records)
(OUT/'payload-manifest.json').write_text(json.dumps(payload,indent=2)+'\n')
print('Scientific payload:',len(records),'files; manifest SHA256',hashlib.sha256((OUT/'payload-manifest.json').read_bytes()).hexdigest())
