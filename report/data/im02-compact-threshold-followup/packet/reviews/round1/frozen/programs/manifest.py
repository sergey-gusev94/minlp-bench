"""Freeze whole payload before independent reviews. Do not rerun after reviews start."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parents[1]
files=[]
for f in sorted(P.rglob('*')):
 rel=f.relative_to(P)
 if not f.is_file() or rel.parts[0]=='reviews' or str(rel) in ['content-manifest.json','seal.json']:continue
 b=f.read_bytes();files.append({'path':str(rel),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
m={'schema':1,'family':'IM02','scope':'WHOLE final theory/report/source/numerical/ownership/LPstrength/cost/improvement packet','exclusions':['content-manifest.json','seal.json','reviews/**'],'files':files}
f=P/'content-manifest.json';f.write_text(json.dumps(m,indent=2)+'\n');print(json.dumps({'files':len(files),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}))
