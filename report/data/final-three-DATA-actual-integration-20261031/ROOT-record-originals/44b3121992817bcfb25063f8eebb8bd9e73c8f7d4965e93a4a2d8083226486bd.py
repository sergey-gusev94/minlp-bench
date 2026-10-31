from pathlib import Path
import json,hashlib
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031');D=O/'validation/fresh-reconstruction';out=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root,filename,key):
 base=D/root;z=json.loads((base/filename).read_text());items=z[key];items=items.items() if isinstance(items,dict) else [(x['path'],x) for x in items]
 count=0
 for name,x in items:
  p=base/name;assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],p;count+=1
 out.append({'root':root,'manifest':filename,'manifest_sha256':sha(base/filename),'verified_members':count})
verify('packet-jc10','MANIFEST.json','payloads')
for root in ['intake-jc10','intake-dc05','intake-dc09']:verify(root,'output-manifest.json','files')
for root,manifest,key in [('packet-dc05','seal.json','files'),('packet-dc05','content-manifest.json','files'),('packet-dc09','manifest.json','files'),('packet-dc09','candidate-manifest.json','files')]:verify(root,manifest,key)
s=json.loads((D/'packet-jc10/FINAL-SEAL.json').read_text());assert s['manifest_sha256']==sha(D/'packet-jc10/MANIFEST.json') and s['checksums_sha256']==sha(D/'packet-jc10/SHA256SUMS')
checks=0
for line in (D/'packet-jc10/SHA256SUMS').read_text().splitlines():
 h,name=line.split('  ',1);assert sha(D/'packet-jc10'/name)==h;checks+=1
assert checks==303
for f in ['jc10','dc05','dc09']:
 z=json.loads((D/('intake-'+f)/'SEAL.json').read_text());assert z['manifest_sha256']==sha(D/('intake-'+f)/'output-manifest.json')
# Exact final review subjects are reused, only their byte bindings are checked.
j=D/'packet-jc10'
verify('packet-jc10','review-target.json','files') if 'files' in json.loads((j/'review-target.json').read_text()) else verify('packet-jc10','review-target.json','payloads')
a=json.loads((j/'review-target.json').read_text());assert sha(j/'review-target.json')==sha(j/'reviews/math/review-target-final.json')==sha(j/'reviews/contract/final-payload-bindings.json')
d=D/'packet-dc05';target=sha(d/'content-manifest.json')
for r in ['A','B']:assert json.loads((d/'reviews'/r/'final-binding.json').read_text())['content_manifest_sha256']==target
q=D/'packet-dc09';target=sha(q/'candidate-manifest.json')
for r in ['A','B']:assert json.loads((q/'reviews'/r/'review.json').read_text())['candidate_manifest_sha256']==target
(O/'validation/final-evidence-bindings.json').write_text(json.dumps({'status':'PASS_METADATA_ONLY','manifests':out,'JC10_checksum_members':checks,'all_six_final_scoped_review_subjects_bound':True,'new_scientific_check_or_proof_vote':False},indent=2)+'\n')
print('PASS metadata-only existing manifests, checksum list, intake seals and six final review subject bindings.')
