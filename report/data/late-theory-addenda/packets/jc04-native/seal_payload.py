"""Manifest writer for this diagnostic only; excludes review outputs and final seal."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
files={str(p.relative_to(R)):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted(R.rglob('*')) if p.is_file() and 'reviews' not in p.relative_to(R).parts and p.name not in ['content-manifest.json','seal.json'] and '__pycache__' not in p.parts}
(R/'content-manifest.json').write_text(json.dumps({'schema':'JC04 diagnostic final payload v1','files':files,'exclusions':['content-manifest.json','seal.json','reviews/**','__pycache__/**'],'ready_for_code':False},indent=2)+'\n')
print(hashlib.sha256((R/'content-manifest.json').read_bytes()).hexdigest(),len(files))
