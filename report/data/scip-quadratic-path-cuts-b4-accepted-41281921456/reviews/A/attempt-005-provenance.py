from pathlib import Path
import json,hashlib,subprocess,os,tarfile,datetime
O=Path(__file__).parent;S=O.parent/'DATA-intake-quadratic-path-cuts';F=O.parent.parent;D=O/'attempt-005-provenance';D.mkdir(exist_ok=False)
def h(b):return hashlib.sha256(b).hexdigest()
def save(n,j):
 with (D/n).open('x') as f:json.dump(j,f,indent=2);f.write('\n')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
def git(root,*args):
 p=subprocess.run(['git','--no-optional-locks','-C',str(root),*args],env=env,capture_output=True)
 if p.returncode:raise RuntimeError(p.stderr.decode())
 return p.stdout
allbindings={}
for f in ['attempt-008-custody/INPUT-MANIFEST.json','attempt-010-supplement/INPUT-MANIFEST.json','attempt-015-finalization/DEPENDENCIES.json','attempt-015-finalization/INPUT-MANIFEST.json']:
 j=json.loads((S/f).read_bytes())
 for path,v in j.items():
  allbindings.setdefault(path,[]).append({'manifest':f,'binding':v})
results=[];exceptions=[]
for path,vv in allbindings.items():
 p=Path(path)
 for entry in vv:
  v=entry['binding']
  if not isinstance(v,dict) or 'sha256' not in v:exceptions.append({'path':path,'entry':entry,'reason':'nonstandard metadata'});continue
  try:
   b=p.read_bytes();actual=h(b);equal=actual==v['sha256'] and ('bytes' not in v or len(b)==v['bytes'])
   r={'path':path,'manifest':entry['manifest'],'expected':v,'actual_sha256':actual,'bytes':len(b),'equal':equal}
  except OSError as e:r={'path':path,'manifest':entry['manifest'],'expected':v,'equal':False,'error':str(e)}
  results.append(r)
save('dependency-rehash.json',{'unique_paths':len(allbindings),'checks':len(results),'mismatches':[r for r in results if not r['equal']],'exceptions':exceptions,'results':results})
# Explicit current SOURCE/release/build authority, seven exact bindings.
release=json.loads((F/'ROOT-two-more-SCIP-release.json').read_bytes());rec=next(x for x in release['records'] if x['feature']=='quadratic-path-cuts');auth=[]
for v in rec['SOURCE_reviews_reused']:
 for a,b in [('review','review_sha256'),('receipt','receipt_sha256'),('full_review_json','review_json_sha256')]:auth.append({'path':v[a],'expected':v[b],'actual':h(Path(v[a]).read_bytes())})
v=rec['ordinary_manifest'];auth.append({'path':v['path'],'expected':v['sha256'],'actual':h(Path(v['path']).read_bytes())})
inventory=Path(v['path']);ordinary=[]
for line in inventory.read_text().splitlines():
 digest,n=line.split(maxsplit=1);p=inventory.parent/n.lstrip('*');b=p.read_bytes();ordinary.append({'path':str(p),'expected':digest,'actual':h(b)})
save('source-build-authority.json',{'release_sha256':h((F/'ROOT-two-more-SCIP-release.json').read_bytes()),'bindings':auth,'ordinary_files':len(ordinary),'ordinary_mismatches':[v for v in ordinary if v['expected']!=v['actual']],'ROOT_accepts_source_build':rec['ROOT_accepts_source_and_ordinary_build'],'new_SOURCE_vote':False,'ordinary_inventory':ordinary})
# Match pinned harness and source blobs to exact immutable local Git objects, never a worktree selection.
blobs=[]
for p in sorted((S/'attempt-007-inputs/pinned').rglob('*')):
 if p.is_file():
  n=p.relative_to(S/'attempt-007-inputs/pinned');b=git('/home/sgusev/repo/minlp-bench','show','255831890a6a446257916e8f9e2df039976a9456:'+str(n));blobs.append({'path':str(p),'git_sha256':h(b),'equal':b==p.read_bytes()})
for p in sorted((S/'attempt-008-custody/source-blobs').rglob('*')):
 if p.is_file():
  n=p.relative_to(S/'attempt-008-custody/source-blobs');b=git('/home/sgusev/worktrees/minlp-scip-domain-zero-regression','show','15e2f70100d06a7789e16d08263f157efb90b3d9:'+str(n));blobs.append({'path':str(p),'git_sha256':h(b),'equal':b==p.read_bytes()})
save('immutable-git-blobs.json',blobs)
# Data-only recovery, no extraction/import/execution.
archive=S/'attempt-015-finalization/private-data-recovery.tar.gz';recover=[]
with tarfile.open(archive,'r:gz') as t:
 for m in t.getmembers():
  if not m.isfile():continue
  b=t.extractfile(m).read();recover.append({'name':m.name,'bytes':len(b),'sha256':h(b)})
save('recovery-members.json',{'archive_sha256':h(archive.read_bytes()),'members':recover})
print(json.dumps({'dependency_paths':len(allbindings),'checks':len(results),'dependency_mismatches':[{'path':r['path'],'manifest':r['manifest'],'expected':r['expected'],'actual':r.get('actual_sha256'),'error':r.get('error')} for r in results if not r['equal']],'nonstandard':exceptions,'authority_bad':[v for v in auth+ordinary if v['expected']!=v['actual']],'git_blob_bad':[v for v in blobs if not v['equal']],'recovery_members':len(recover)},indent=2))
