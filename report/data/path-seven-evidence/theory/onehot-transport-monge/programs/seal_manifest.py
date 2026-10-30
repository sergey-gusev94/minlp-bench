"""Content manifest excludes only review/seal outputs to avoid circular hashes."""
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parents[1]
rows=[]
for p in sorted(D.rglob('*')):
 if not p.is_file() or p.relative_to(D).parts[0]=='reviews' or p.name in ('content-manifest.json','seal.json') or '__pycache__' in p.parts:continue
 b=p.read_bytes();rows.append(dict(path=str(p.relative_to(D)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
manifest=dict(topic='IM02',scope='entire frozen content, including all authored exposition/programs, exact captured inputs, failures and actual results; reviews/seal excluded to avoid self-reference',files=rows)
encoded=(json.dumps(manifest,indent=2)+'\n').encode();(D/'content-manifest.json').write_bytes(encoded);print(hashlib.sha256(encoded).hexdigest(),len(rows),'files')
