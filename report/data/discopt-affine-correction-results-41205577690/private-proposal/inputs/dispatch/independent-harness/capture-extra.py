from pathlib import Path
import subprocess,json,hashlib,datetime
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-correction-dispatch-20261031/independent-harness');S=Path('/home/sgusev/repo/discopt-dev'); rev='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
files=[]
for name in ['pyproject.toml','python/discopt/modeling/__init__.py']:
 b=subprocess.check_output(['git','-C',str(S),'show',rev+':'+name]);q=O/'inputs/candidate'/name;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(b)
 oid=subprocess.check_output(['git','-C',str(S),'rev-parse',rev+':'+name]).decode().strip();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid
 files.append({'revision':rev,'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'Git_blob':oid})
(O/'extra-input-bindings.json').write_text(json.dumps({'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files},indent=2)+'\n');print(json.dumps(files))
