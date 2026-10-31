"""New stdlib custody check. Executes no archived program or solver."""
import hashlib,json,os,pathlib,subprocess,collections
O=pathlib.Path(__file__).resolve().parent
B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
T=B/'theory/native-cheap-quadratic-strengthening'
D=pathlib.Path('/home/sgusev/repo/discopt-dev')
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
I=pathlib.Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline')
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def h(b): return hashlib.sha256(b).hexdigest()
def ref(p):
 b=p.read_bytes(); return dict(sha256=h(b),bytes=len(b))
def dump(n,d): (O/n).write_text(json.dumps(d,indent=2)+'\n')
def git(repo,*args): return subprocess.check_output(['git','-C',str(repo),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
def check(p,rec):
 a=ref(p); assert a['sha256']==rec['sha256'],str(p)
 if 'bytes' in rec: assert a['bytes']==rec['bytes'],str(p)
 return a
release=json.loads((B/'discopt-cheap-quadratic-native-preparation/ROOT-release.json').read_text())
check(B/'discopt-cheap-quadratic-native-preparation/TASK.md',{'sha256':release['task_sha256']})
check(T/'completion.json',release['completion'])
check(T/'review-target.json',{'sha256':release['review_target_sha256']})
target=json.loads((T/'review-target.json').read_text())
for n,r in target['files'].items(): check(T/n,r)
completion=json.loads((T/'completion.json').read_text())
for n,r in completion['review_files'].items(): check(T/n,r)
inputs=json.loads((T/'input-manifest.json').read_text())
origins={}; original_mismatch=[]
for n,r in inputs['inputs'].items():
 check(T/n,r)
 p=pathlib.Path(r['origin'])
 # All are preserved packet/input files, never mutable SCIP source inspection.
 if p.exists():
  a=ref(p); origins[str(p)]=a
  if a['sha256']!=r['sha256']: original_mismatch.append(str(p))
 else: original_mismatch.append(str(p))
objects={}
for n,r in inputs['objects'].items():
 check(T/n,r)
 if '/scip-dev' in r['repo']:
  objects[n]={'copied_hash_verified':True,'git_read':False,'reason':'no mutable SCIP access'};continue
 b=git(r['repo'],'show',r['commit']+':'+r['path']); assert h(b)==r['sha256']
 assert git(r['repo'],'rev-parse',r['commit']+':'+r['path']).decode().strip()==r['blob']
 objects[n]={'git_blob_verified':r['blob']}
# Source/runtime identity: every installed Python source against immutable baseline.
installed=I/'venv/lib/python3.12/site-packages/discopt'
pyfiles={}; mismatch=[]
for p in installed.rglob('*.py'):
 n='python/discopt/'+p.relative_to(installed).as_posix()
 b=git(D,'show',BASE+':'+n)
 a=ref(p);pyfiles[str(p)]=a
 if a['sha256']!=h(b):mismatch.append(n)
assert not mismatch,mismatch
extension=installed/'_rust.abi3.so'
br=B/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5/build-receipt.json'
receipt=json.loads(br.read_text()); check(extension,receipt['baseline_extension'])
# Snapshot all checkout files including existing caches; exclude only .git internals.
checkout={}
for root,dirs,files in os.walk(D):
 dirs[:]=[d for d in dirs if d!='.git']
 for f in files:
  p=pathlib.Path(root)/f
  if p.is_symlink():checkout[str(p)]={'symlink':os.readlink(p),'target':str(p.resolve()),**ref(p)}
  elif p.is_file():checkout[str(p)]=ref(p)
status=git(R,'status','--porcelain=v1','-z').split(b'\0')
protected={}
for s in status:
 if not s:continue
 code=s[:2].decode();n=os.fsdecode(s[3:]);
 if code==' M':protected[n]={'status':code,**ref(R/n)}
assert len(protected)==476,len(protected)
# Historical preserved original inventory supplies an independent protection anchor.
preserved=json.loads((B/'preserved-worktree.json').read_text())
dump('preserved-worktree-schema.json',{'keys':list(preserved) if isinstance(preserved,dict) else 'list'})
source_paths=['crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-core/src/bnb/spatial_kernel.rs','crates/discopt-core/src/bnb/convex_quad_cuts.rs','crates/discopt-python/src/spatial_bindings.rs','python/discopt/solver.py','python/discopt/_relax/spatial_producer.py','python/discopt/_relax/uniform_relax.py']
source={}
for n in source_paths:
 p=O/'source'/n;p.parent.mkdir(parents=True,exist_ok=True)
 b=git(D,'show',BASE+':'+n);p.write_bytes(b)
 source[n]={'baseline':ref(p),'current':ref(D/n),'same':b==(D/n).read_bytes()}
# Complete old certificate inventory, not a re-execution or proof re-review.
res=json.loads((T/'results.json').read_text()); states=[]
for s in res['states']:
 hist=collections.Counter()
 for a in s['attempts']: hist[str(a.get('export',a.get('accepted','unspecified')))]+=1
 states.append({'label':s['label'],'attempts':len(s['attempts']),'categories':dict(hist),'summary':s['summary']})
assert sum(s['attempts'] for s in states)==322
for p in [T/'completion.json',T/'review-target.json',T/'results.json',T/'development.md',T/'report-theory.tex',T/'source-map.md',T/'decision.json',T/'improvements.csv',T/'check-results.json',T/'cost-results.json',T/'failed-attempts.json',T/'reviews/a/review.md',T/'reviews/b/review.md',br,B/'discopt-cheap-quadratic-native-preparation/TASK.md',B/'discopt-cheap-quadratic-native-preparation/ROOT-release.json',B/'combined-report-publication-20261031/remote-publication.json',R/'PROTOCOL.md',B/'preserved-worktree.json']:
 dest=O/'inputs'/p.relative_to('/');dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes());origins[str(p)]=ref(p)
for n in ['nvs13','nvs18']:
 for p in [B/f'quadratic-path-cuts/discopt/release-35233f68/diagnostics/{n}-default.json',pathlib.Path(f'/home/sgusev/minlp-bench-data/minlplib/nl/{n}.nl')]:
  dest=O/'inputs'/p.relative_to('/');dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes());origins[str(p)]=ref(p)
dump('before.json',{'checkout':checkout,'installed_python':pyfiles,'extension':{str(extension):ref(extension)},'origins':origins,'protected':protected,'discopt_HEAD':git(D,'rev-parse','HEAD').decode().strip(),'discopt_status':git(D,'status','--porcelain=v1','-uno').decode(),'extension_link':os.readlink(D/'python/discopt/_rust.abi3.so'),'report_HEAD':git(R,'rev-parse','HEAD').decode().strip()})
dump('authentication.json',{'sealed_files_verified':len(target['files']),'review_files_verified':len(completion['review_files']),'copied_inputs_verified':len(inputs['inputs']),'original_mismatches':original_mismatch,'objects':objects,'installed_python_files_baseline_exact':len(pyfiles),'source':source,'extension':ref(extension),'states':states,'ready_for_code':False})
assert not original_mismatch,original_mismatch
print('PASS sealed',len(target['files']),'inputs',len(inputs['inputs']),'installed python',len(pyfiles),'protected',len(protected))
