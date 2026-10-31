from pathlib import Path
import hashlib,json
from fractions import Fraction as Q
from checker import check,encode,gasbox
P=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
target='702b530b9a849d81939662a61d87a6968857ebc8c4cd1980cce83b187951398e'
assert sha(P/'review-target.json')==target
m=json.loads((P/'content-manifest.json').read_text());t=json.loads((P/'review-target.json').read_text())
assert sha(P/'content-manifest.json')==t['content_manifest_sha256']
for r in m['files']:
 q=P/r['path'];assert q.stat().st_size==r['bytes'] and sha(q)==r['sha256'],r['path']
inputs=json.loads((P/'inputs/receipts.json').read_text());blobs=0
for r in inputs:
 b=(P/r['copy']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
 if 'blob' in r:
  oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert oid==r['blob'];blobs+=1
  kind=r['copy'].split('/')[2];path=r['copy'].split('/',3)[3]
  tree=(P/('inputs/context/'+kind+'-git-tree.txt')).read_text()
  assert any(line.endswith('\t'+path) and line.split()[2]==oid for line in tree.splitlines())
for rel in ['results/checker.json','results/constructed-states.json']:
 assert (D/rel).read_bytes()==(P/rel).read_bytes(),rel
alias=dict(id='conflicting-port-alias',n=1,ports={'0':'0','00':'1'},injections={},potential_boxes=[['0','1']],edges=[],mode='comparison',lower=['1'],upper=['1'],bits=24)
z=check(alias)
(D/'alias-reproducer.json').write_text(json.dumps(dict(input=alias,observed=encode(z),required='REFUSE malformed map rather than discard original port row'),indent=2)+'\n')
# Independent exact secant inequality: use rational flows so no radicals or floating points.
cases=0
for beta in [Q(1,7),Q(1),Q(13,2)]:
 for x in [Q(i,3) for i in range(-12,13)]:
  for y in [Q(i,3) for i in range(-12,13)]:
   M=max(Q(1),abs(x),abs(y))
   a=beta*x*abs(x);b=beta*y*abs(y)
   assert abs(a-b)<=2*beta*M*abs(x-y)
   cases+=1
(D/'authentication.json').write_text(json.dumps(dict(status='PASS',review_target_sha256=target,content_files=len(m['files']),source_receipts=len(inputs),git_blobs=blobs,replay_bytes_identical=True,independent_secant_cases=cases,alias_status=z['status']),indent=2)+'\n')
print(json.dumps(dict(authenticated=True,exact_replay=True,secants=cases,alias_status=z['status'])))
