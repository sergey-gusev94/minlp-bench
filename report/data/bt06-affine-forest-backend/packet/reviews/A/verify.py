from pathlib import Path
import hashlib,json,shutil,subprocess
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
m=P/'content-manifest.json';expected='28a71196a4cfc4df4f30c0b0b119d481727a7807ff7eab83b1132621292f558f'
assert hashlib.sha256(m.read_bytes()).hexdigest()==expected
entries=json.loads(m.read_text())['files'];bad=[]
for x in entries:
 p=P/x['path'];data=p.read_bytes()
 if len(data)!=x['bytes'] or hashlib.sha256(data).hexdigest()!=x['sha256']:bad.append(x['path'])
assert not bad,bad
ix=json.loads((P/'inputs/index.json').read_text());blobs=[]
for x in ix:
 p=P/x['path'];data=p.read_bytes();assert hashlib.sha256(data).hexdigest()==x['sha256']
 if 'git_blob' in x:
  h=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();assert h==x['git_blob'];blobs.append(dict(path=x['path'],blob=h))
shutil.copyfile(P/'checker/exact_check.py',A/'run/exact_check.py')
r=subprocess.run(['python',str(A/'run/exact_check.py')],capture_output=True,text=True)
(A/'checker-rerun.log').write_text(r.stdout+r.stderr);assert r.returncode==0
same={}
for f in ['fixtures.json','chain-fixtures.json','results.json']:
 same[f]=(P/'checker'/f).read_bytes()==(A/'run'/f).read_bytes();assert same[f],f
out=dict(manifest_sha256=expected,manifest_files_verified=len(entries),input_files_verified=len(ix),git_blobs_verified=blobs,new_checker_exit=r.returncode,reproduced_outputs=same)
(A/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='git_blobs_verified'},indent=2))
