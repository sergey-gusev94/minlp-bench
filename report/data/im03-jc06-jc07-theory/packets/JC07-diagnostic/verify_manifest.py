"""Read-only final scientific-manifest verifier."""
from pathlib import Path
import hashlib,json,sys
R=Path(__file__).resolve().parent
p=R/'content-manifest.json';h=hashlib.sha256(p.read_bytes()).hexdigest()
if len(sys.argv)>1:assert h==sys.argv[1],(h,sys.argv[1])
d=json.loads(p.read_text())
for e in d['files']:
 q=R/e['path'];assert q.is_file() and q.stat().st_size==e['bytes']
 assert hashlib.sha256(q.read_bytes()).hexdigest()==e['sha256'],e['path']
print('PASS',len(d['files']),'files; content-manifest SHA256',h)
