import hashlib,json,subprocess,tarfile
from pathlib import Path
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity'); O=P/'reviews/b2'; S=Path('/home/sgusev/repo/scip-dev'); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def git(*a): return subprocess.check_output(['git',*a],cwd=S).decode()
def save(n,d): (O/n).write_text(json.dumps(d,indent=2)+'\n')
m=json.loads((P/'subject-manifest.json').read_text()); errors=[]
assert digest(P/'subject-manifest.json')=='bfe8b9c8ef6baa992693732baa2ccd48b8f89110577bade8747508e149c1c7bf'
for x in m['files']:
 assert not x['path'].startswith(('reviews/a2/','reviews/b2/'))
 q=P/x['path']
 if not q.is_file() or q.stat().st_size!=x['bytes'] or digest(q)!=x['sha256']: errors.append(x['path'])
save('subject-verification.json',{'sha256':digest(P/'subject-manifest.json'),'members':len(m['files']),'mismatches':errors})
source=json.loads((P/'source-identity.json').read_text()); se=[]
for n,h in source['sources'].items():
 if digest(S/n)!=h: se.append(n)
 if hashlib.sha256(subprocess.check_output(['git','show',m['head']+':'+n],cwd=S)).hexdigest()!=h: se.append('git:'+n)
b=json.loads((P/'complete-build-binding.json').read_text()); de=[]
for n,h in b['actual_dependency_files'].items():
 if digest(n)!=h: de.append(n)
anc=json.loads((P/'antecedent-preservation.json').read_text()); ae=[]
for x in anc['members']:
 q=Path(anc['original_packet'])/x['path']
 if not q.is_file() or q.stat().st_size!=x['bytes'] or digest(q)!=x['sha256']: ae.append(x['path'])
p=json.loads((P/'protected-originals.json').read_text()); pe=[n for n,h in p.items() if digest(R/n)!=h]
staged=subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0'); ps=sorted(set(staged)&set(p))
refs=git('show-ref'); index=S/'.git/index'
if not index.exists(): index=Path(git('rev-parse','--git-path','index').strip()); index=S/index if not index.is_absolute() else index
save('integrity.json',{'head':git('rev-parse','HEAD').strip(),'status':git('status','--porcelain=v1'),'index_sha256':digest(index),'refs_sha256':hashlib.sha256(refs.encode()).hexdigest(),'githash_sha256':digest(S/'src/scip/githash.c'),'source_mismatches':se,'dependencies':len(b['actual_dependency_files']),'dependency_mismatches':de,'production_sha256':digest(P/'build-attempt8/scip'),'antecedent_members':len(anc['members']),'antecedent_mismatches':ae,'protected_members':len(p),'protected_mismatches':pe,'protected_staged':ps})
print(json.dumps({'subject_members':len(m['files']),'subject_errors':errors,'source_errors':se,'dependency_errors':de,'antecedent_errors':ae,'protected_errors':pe,'protected_staged':ps}))
