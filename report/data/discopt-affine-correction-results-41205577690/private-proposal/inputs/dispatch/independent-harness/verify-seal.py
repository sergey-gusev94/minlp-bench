from pathlib import Path
import hashlib,json
O=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
s=json.loads((O/'SEAL.json').read_text());p=O/s['payload_manifest']['path'];raw=p.read_bytes();assert sha(raw)==s['payload_manifest']['sha256'];m=json.loads(raw)
files={str(q.relative_to(O)) for q in O.rglob('*') if q.is_file() and str(q.relative_to(O)) not in {'output-manifest.json','SEAL.json'}}
assert files=={x['path'] for x in m['files']}
assert not any(q.is_symlink() for q in O.rglob('*'))
for f in m['files']:
 b=(O/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],f['path']
assert len(m['files'])==s['payload_manifest']['file_count']
r=json.loads((O/'receipt.json').read_text());assert r['report_sha256']==sha((O/'report.md').read_bytes())
print(json.dumps({'seal':'PASS','files':len(files),'manifest_sha256':sha(raw),'seal_sha256':sha((O/'SEAL.json').read_bytes()),'writes':0}))
