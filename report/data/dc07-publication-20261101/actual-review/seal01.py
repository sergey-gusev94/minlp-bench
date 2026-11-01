from pathlib import Path
import json,hashlib,os,subprocess
O=Path(__file__).parent;U=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
def sha(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 with (O/n).open('x') as f:f.write(json.dumps(v,indent=2,default=str)+'\n')
assert O.resolve(strict=True)==O and not (O/'MANIFEST.json').exists() and not (O/'SEAL.json').exists()
subject=json.loads((U/'dc07-actual-review-subject-01.json').read_text())
for p,e in subject['files'].items():assert sha((R/p).read_bytes())==e['sha256'],p
assert sha((R/'report/main.pdf').read_bytes())=='e87ae8e04150cd138023c41fb04a5d319c1151e84f0b897ec1697fee61e21fbf'
inputs=json.loads((O/'INPUT-MANIFEST.json').read_text())['files']
for e in inputs:
 p=Path(e['path']);assert p.is_absolute() and p.resolve(strict=True)==p,p;b=p.read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256'],p
# Final frozen-state read is a completion guard, not a status wait or poll.
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';states=[]
for name,p in [('R',R),('H',H)]:
 for i,args in enumerate([['rev-parse','HEAD'],['status','--porcelain=v1','--untracked-files=all'],['diff','--cached','--raw'],['diff','--raw']]):
  r=subprocess.run(['git','-C',str(p),*args],env=env,capture_output=True);assert r.returncode==0 and r.stdout==(O/'streams'/f'initial-{name}-{i}.stdout').read_bytes() and r.stderr==(O/'streams'/f'initial-{name}-{i}.stderr').read_bytes()
  for ext,b in [('stdout',r.stdout),('stderr',r.stderr)]:
   with (O/'streams'/f'seal-{name}-{i}.{ext}').open('xb') as f:f.write(b)
  states.append(dict(repository=str(p),args=args,returncode=r.returncode,unchanged=True))
put('seal-final-guards.json',dict(input_identities_verified=len(inputs),subject_unchanged=True,git=states,all_inherited_GIT_removed=True,GIT_OPTIONAL_LOCKS=0))
files=[];directories=[]
for current,dirs,names in os.walk(O,followlinks=False):
 for d in dirs:
  q=Path(current)/d;assert not q.is_symlink() and q.resolve(strict=True).is_relative_to(O);directories.append(str(q.relative_to(O)))
 for n in names:
  q=Path(current)/n;assert q.is_file() and not q.is_symlink() and q.resolve(strict=True).is_relative_to(O)
  if n in ['MANIFEST.json','SEAL.json'] and q.parent==O:continue
  b=q.read_bytes();files.append(dict(path=str(q.relative_to(O)),bytes=len(b),sha256=sha(b)))
files.sort(key=lambda x:x['path']);put('MANIFEST.json',dict(schema=1,scope='Complete one actual affected DC07 native-conversion/main-context review; no repair, children or new science vote',convention='Every regular assigned output except root MANIFEST.json and SEAL.json; directories included separately. Seal binds manifest; no hash cycle.',directories=sorted(directories),files=files,total_payload_bytes=sum(e['bytes'] for e in files)))
for e in files:assert sha((O/e['path']).read_bytes())==e['sha256']
put('SEAL.json',dict(schema=1,status='SEALED_COMPLETE_ASSIGNED_ACTUAL_SCOPE_PASS',verdict='PASS',manifest_sha256=sha((O/'MANIFEST.json').read_bytes()),manifest_files=len(files),review_sha256=sha((O/'review.md').read_bytes()),receipt_sha256=sha((O/'receipt.json').read_bytes()),input_manifest_sha256=sha((O/'INPUT-MANIFEST.json').read_bytes()),actual_pdf_sha256='e87ae8e04150cd138023c41fb04a5d319c1151e84f0b897ec1697fee61e21fbf',new_body_physical_pages=[1501,1532],all_new_actual_pages_viewed=True,historical_objections_unwaived=True,source_math_DATA_admin_votes_created=False,publication_parent_owned=True,seal_self_hash_omitted=True,writes_after_seal=False))
print(json.dumps(dict(status='SEALED_COMPLETE_ASSIGNED_ACTUAL_SCOPE_PASS',files=len(files),manifest_sha256=sha((O/'MANIFEST.json').read_bytes()),seal_sha256=sha((O/'SEAL.json').read_bytes()))))
