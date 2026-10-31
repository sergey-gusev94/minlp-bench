"""New stdlib static integrity check for final OT03 scoped review A."""
from pathlib import Path
import hashlib,json,subprocess,sys
r=Path(__file__).resolve().parents[2]
a=Path(__file__).resolve().parent/'revision2'
a.mkdir(exist_ok=False)
sha=lambda x:hashlib.sha256(x).hexdigest()
expected='47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b'
assert sha((r/'core-sha256.json').read_bytes())==expected
counts={}
for name in ('core-sha256.json','evidence-manifest.json'):
 d=json.loads((r/name).read_text())
 for entry in d['files']:
  p=r/entry['path']; raw=p.read_bytes()
  assert len(raw)==entry['bytes'] and sha(raw)==entry['sha256'],str(p)
 counts[name]=len(d['files'])
blobchecks=[]
for entry in json.loads((r/'inputs/source-map.json').read_text()):
 raw=(r/'inputs/source'/entry['solver']/entry['path']).read_bytes()
 blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 assert blob==entry['blob']
 tree=(r/'inputs/source'/entry['solver']/'tree.txt').read_text()
 assert 'blob '+blob+'\t'+entry['path']+'\n' in tree
 blobchecks.append(blob)
for entry in json.loads((r/'reviews/B/capture-log.json').read_text()):
 raw=(r/'reviews/B'/entry['stdout']).read_bytes()
 assert sha(raw)==entry['sha256']
 if 'blob' in entry:
  blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  assert blob==entry['blob']; blobchecks.append(blob)
# Reauthenticate tree lists directly against immutable git objects, no checkout reads.
for solver,commit in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 repo='/home/sgusev/repo/'+solver+'-dev/.git'
 cmd=['git','--git-dir='+repo,'ls-tree','-r',commit]
 run=subprocess.run(cmd,capture_output=True)
 (a/(solver+'-tree-verification.stdout')).write_bytes(run.stdout)
 (a/(solver+'-tree-verification.stderr')).write_bytes(run.stderr)
 assert run.returncode==0 and run.stdout==(r/'inputs/source'/solver/'tree.txt').read_bytes()
 assert run.stdout==(r/'reviews/B'/(solver+'-tree.txt')).read_bytes()
# Complete retained historical record maps are identities, never benchmark rescores.
archive=json.loads((r/'history-map.json').read_text())
assert len(archive['records'])==3848 and not archive['parse_errors']
for entry in archive['records']:
 raw=(r/entry['retained']).read_bytes(); value=json.loads(raw)
 assert sha(raw)==entry['sha256'] and value.get('name')==entry['name']
 assert value.get('discopt_file')==entry['discopt_file']
 assert value.get('solve_opts')==entry['solve_opts'] and value.get('env')==entry['env']
# Run the new checker only, with output in the authorized review area.
run=subprocess.run([sys.executable,str(r/'check_exact.py'),str(a/'final-exact-results.json')],capture_output=True)
(a/'final-checker.stdout').write_bytes(run.stdout);(a/'final-checker.stderr').write_bytes(run.stderr)
assert run.returncode==0
assert (a/'final-exact-results.json').read_bytes()==(r/'exact-results.json').read_bytes()
result=dict(status='PASS',core_sha256=expected,verified_manifest_entries=counts,git_blobs_checked=len(blobchecks),immutable_trees_reauthenticated=2,archival_identity_records_checked=3848,new_exact_checker_checks=42,limits='No archived/native solver programs or scientific rescoring. No mutable solver checkout reads.')
(a/'final-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
