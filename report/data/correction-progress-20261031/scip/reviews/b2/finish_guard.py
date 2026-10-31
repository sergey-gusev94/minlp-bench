import json,hashlib,subprocess,datetime,tarfile
from pathlib import Path
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity');O=P/'reviews/b2';S=Path('/home/sgusev/repo/scip-dev');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=S).decode()
old=json.loads((O/'integrity.json').read_text());m=json.loads((P/'subject-manifest.json').read_text()); errors=[]
for e in m['files']:
 q=P/e['path']
 if q.stat().st_size!=e['bytes'] or sha(q)!=e['sha256']: errors.append(e['path'])
assert not errors,errors
assert git('rev-parse','HEAD').strip()==old['head'] and git('status','--porcelain=v1')==old['status']==''
index=Path(git('rev-parse','--git-path','index').strip());index=S/index if not index.is_absolute() else index
assert sha(index)==old['index_sha256'] and hashlib.sha256(git('show-ref').encode()).hexdigest()==old['refs_sha256'] and sha(S/'src/scip/githash.c')==old['githash_sha256']
p=json.loads((P/'protected-originals.json').read_text());assert len(p)==476
for n,h in p.items():assert sha(R/n)==h,n
staged=subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0');assert not set(staged)&set(p)
assert sha(P/'publication/original-generated-githash.c')=='2cc1e5eb0b7c7f2631c1b10d1fe3267bad67293271f72c1e3d83c1ffa4ece02a'
with tarfile.open(P/'history/rejected-round1/subject.tar') as t:
 d=json.load(t.extractfile('complete-build-binding.json'));assert d['actual_dependency_files']['/home/sgusev/repo/scip-dev/src/scip/githash.c']==sha(P/'publication/original-generated-githash.c')
r=json.loads((O/'replay-final1/results.json').read_text());assert len(r)==21 and all(e['returncode']==0 for e in r)
d={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'frozen_members':len(m['files']),'frozen_changed':errors,'head':old['head'],'index_refs_status_githash_unchanged':True,'protected_exact_unstaged':len(p),'original_generated_metadata_bound_to_prechange_dependency_hash':True,'native_replay_passes':len(r),'source_mutations':False,'report_mutations':False,'PR_ref_dispatch_watch_merge_mutations':False}
(O/'final-guard.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d))
