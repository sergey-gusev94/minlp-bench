"""Validate the immutable review content manifest; no file writes."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1]
p=R/'content-manifest.json';d=json.loads(p.read_text())
for e in d['files']:
 q=R/e['path'];assert q.is_file(),str(q)
 assert hashlib.sha256(q.read_bytes()).hexdigest()==e['sha256'],e['path']
 assert q.stat().st_size==e['bytes'],e['path']
print('PASS:',len(d['files']),'review content files; manifest SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
