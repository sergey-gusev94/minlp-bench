#!/usr/bin/env python3
"""Read-only verification of the sealed report proposal; no native execution."""
import gzip,hashlib,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def j(p):return json.loads(p.read_bytes())
m=j(P/'packet-manifest.json')
for f in m['files']:
 b=(P/f['path']).read_bytes();assert sha(b)==f['sha256'] and len(b)==f['bytes'],f['path']
a=j(P/'application-manifest.json')
for f in a['files']:
 b=(P/f['source']).read_bytes();assert sha(b)==f['sha256'] and len(b)==f['bytes'],f['source']
old=subprocess.check_output(['git','show',a['base_commit']+':'+a['owner_append']['destination']],cwd=a['reference_repository'])
assert sha(old)==a['owner_append']['preimage_sha256']
new=(P/a['owner_append']['prepared_wrapper']).read_bytes();append=(P/'owner-append.tex').read_bytes();assert new==old+append
copy=j(P/'proposed/report/data/discopt-onehot-transport-floor/41036228871/provenance/copy-omission-manifest.json')
assert len(copy['files'])==111 and len({x['relative_path'] for x in copy['files']})==111
for f in copy['files']:
 if f['action']=='immutable-git-reference':
  r=f['reference'];b=subprocess.check_output(['git','show',r['commit']+':'+r['path']],cwd=r['repository'])
 else:b=(P/'proposed'/f['destination']).read_bytes()
 if f['encoding']=='gzip':b=gzip.decompress(b)
 assert sha(b)==f['sha256'] and len(b)==f['bytes'],f['relative_path']
c=j(P/'custody/preserved-worktree.json');assert len(c['files'])==476
for path,h in c['files'].items():assert sha((pathlib.Path(c['root'])/path).read_bytes())==h,path
for n,v in j(P/'inputs-check.json')['original_five_verified_unchanged'].items():
 for p in [pathlib.Path(v['path']),P/'proposed/report/data/discopt-onehot-transport-floor/41036228871'/n]:assert sha(p.read_bytes())==v['sha256']
r=j(P/'receipt.json');assert sha((P/'packet-manifest.json').read_bytes())==r['packet_manifest']['sha256'];assert sha((P/'application-manifest.json').read_bytes())==r['application_manifest']['sha256'];assert sha((P/'component.pdf').read_bytes())==r['PDF']['sha256']
print(json.dumps({'status':'PASS','packet_files':len(m['files']),'planned_report_files':len(a['files']),'preparation_payloads':109,'current_local_protected':476,'original_five_unchanged':True,'owner_append_exact':True,'native_execution':False}))
