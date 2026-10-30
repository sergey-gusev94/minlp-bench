"""Custody/seal helpers, never invoke a native solver."""
from pathlib import Path
import json,hashlib,subprocess
P=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(n,d):(P/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def seal():
 paths=[p for p in P.rglob('*') if p.is_file() and '__pycache__' not in p.parts and 'reviews' not in p.relative_to(P).parts and p.name not in ['payload-manifest.json','ready.json']]
 save('payload-manifest.json',dict(schema=1,files={str(p.relative_to(P)):dict(sha256=sha(p),bytes=p.stat().st_size) for p in sorted(paths)},scope='Bounded diagnostic payload; reviews and ready bind this exact manifest without a circular self-hash.'))
if __name__=='__main__':seal()
