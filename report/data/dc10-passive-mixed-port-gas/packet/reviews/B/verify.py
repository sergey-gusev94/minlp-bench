from pathlib import Path
import json,hashlib,shutil,subprocess,sys
P=Path(__file__).resolve().parents[2]
B=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
target='02b4a03e1d2932a0bd6b9bafec9d18d641432e21122971fcadcba487c3c6ad50'
assert sha(P/'review-target.json')==target
r=json.loads((P/'review-target.json').read_text());assert sha(P/'content-manifest.json')==r['content_manifest_sha256']
manifest=json.loads((P/'content-manifest.json').read_text())
for f in manifest['files']:
 p=P/f['path'];assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256'],f['path']
receipts=json.loads((P/'inputs/receipts.json').read_text())
blobs=[]
for r in receipts:
 p=P/r['copy'];data=p.read_bytes();assert len(data)==r['bytes'] and sha(p)==r['sha256']
 if 'blob' in r:
  blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();assert blob==r['blob']
  solver=r['copy'].split('/')[2];path=r['copy'].split('/',3)[3]
  lines=(P/('inputs/context/'+solver+'-git-tree.txt')).read_text().splitlines()
  assert any(line=='100644 blob '+blob+'\t'+path for line in lines)
  blobs.append(dict(path=r['copy'],blob=blob))
for name in ['checker.py','fixtures.json','validate_theorems.py']:
 shutil.copyfile(P/name,B/name)
for name in ['checker','validate_theorems']:
 with (B/(name+'.log')).open('w') as f:
  result=subprocess.run([sys.executable,str(B/(name+'.py'))],env={'PYTHONDONTWRITEBYTECODE':'1'},stdout=f,stderr=subprocess.STDOUT)
 assert result.returncode==0
assert (B/'results/checker.json').read_bytes()==(P/'results/checker.json').read_bytes()
assert (B/'results/constructed-states.json').read_bytes()==(P/'results/constructed-states.json').read_bytes()
(B/'verification.json').write_text(json.dumps(dict(status='PASS',review_target_sha256=target,content_files=len(manifest['files']),input_receipts=len(receipts),authenticated_blobs=blobs,rerun_outputs_byte_identical=True),indent=2)+'\n')
print('PASS',len(manifest['files']),'content files;',len(blobs),'Git blobs; bounded new-checker outputs byte-identical')
