from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((P/'content-manifest.json').read_text())
for r in m['files']:
 p=P/r['path'];assert p.is_file();assert p.stat().st_size==r['bytes'];assert H(p)==r['sha256'],r['path']
seal=P/'sealed-manifest.json'
if seal.exists():
 s=json.loads(seal.read_text());assert s['content_manifest_sha256']==H(P/'content-manifest.json')
 assert len(s['fresh_whole_final_reviews'])==2
 for r in s['fresh_whole_final_reviews']:
  p=P/r['receipt'];assert H(p)==r['sha256'];d=json.loads(p.read_text());assert d['verdict']=='PASS';assert d['content_manifest_sha256']==s['content_manifest_sha256']
 assert s['theory_ready'] and not s['ready_for_code']
print('PASS content hashes'+(' and two sealed final review bindings' if seal.exists() else '; not yet sealed'))
