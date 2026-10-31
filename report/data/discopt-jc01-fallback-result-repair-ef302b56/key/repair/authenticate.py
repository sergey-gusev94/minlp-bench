"""Read-only custody verification; never executes saved programs."""
import hashlib,json,subprocess
from pathlib import Path
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=Path(__file__).parent
D=Path('/home/sgusev/repo/discopt-dev')
def sha(b):return hashlib.sha256(b).hexdigest()
def manifest(root,name):
 p=root/name;data=json.loads(p.read_bytes());entries=data['files'];bad=[]
 for e in entries:
  q=root/e['path'];b=q.read_bytes()
  if sha(b)!=e['sha256'] or len(b)!=e['bytes']:bad.append(str(q))
 assert not bad,bad
 return {'manifest':str(p),'sha256':sha(p.read_bytes()),'entries':len(entries)}
results={}
release=B/'jc01-fallback-result-repair-release'
results['release']=manifest(release,'SEAL.json')
assert sha((release/'task.txt').read_bytes())=='53d1da8ed7ea188a4fcc851718ed8407103cb68572a73036a5bd4bcc38f7ea36'
assert sha((release/'ROOT-release.json').read_bytes())=='6d0eb0a4f726efefc601da4c80a24d58104b120490a7c5faad243160d4bf38f6'
old=B/'native-pilots/discopt-jc01-source-certificate'
results['old_seal']=manifest(old,'SEAL.json');results['old_subject']=manifest(old,'CONTENT.json')
for r in ('round1','round2'):results[r]=manifest(old/'reviews'/r/'frozen','CONTENT.json')
intake=B/'benchmarks/discopt-jc01-41125218340/intake/independent-20261030'
for n,h in [('receipt.json','64935d50f38eaf28b366029fc0e0cdbe51c6b63137d4309dab33c7e5262af843'),('output-manifest.json','6a3b9e15b1df8cb731f8baefb31e0d55befb9c4f3b4240715f6865cce712f445')]:assert sha((intake/n).read_bytes())==h
# Output manifests use their original schemas; preserve and authenticate all intake bytes.
results['intake']={str(p.relative_to(intake)):{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size} for p in sorted(intake.rglob('*')) if p.is_file()}
protected=json.loads((B/'preserved-worktree.json').read_text());R=Path(protected['root'])
assert len(protected['files'])==476
for p,h in protected['files'].items():assert sha((R/p).read_bytes())==h,p
unstaged=subprocess.check_output(['git','diff','--name-only','-z'],cwd=R).decode().split('\0')
# "UNSTAGED" means none of the protected edits is staged; they may be modified in working tree.
staged=subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0')
assert not set(staged)&protected['files'].keys()
results['protected']={'count':476,'all_hashes_match':True,'none_staged':True,'ROOT_staging_allowed':True}
link=D/'python/discopt/_rust.abi3.so'
results['extension']={'symlink':str(link),'target':str(link.readlink()),'resolved':str(link.resolve()),'sha256':sha(link.read_bytes())}
assert results['extension']['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
results['refs']=subprocess.check_output(['git','show-ref'],cwd=D).decode()
results['report_anchors']={}
for commit,path in [('b88359fc660a6f595e92334c5240b6a87ca0bff8','report/data/jc01-certificate-integration-636ec01/root-integration.json'),('b4ca89ba883060ac8eca0db0fc93c4c606ad006e','PROTOCOL.md')]:
 b=subprocess.check_output(['git','show',commit+':'+path],cwd=R);results['report_anchors'][commit+':'+path]={'sha256':sha(b),'bytes':len(b)}
(O/'authentication.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:v if k not in ('refs','intake') else len(v) for k,v in results.items()}))
