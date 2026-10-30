"""Independent read-only source/evidence audit; writes only its own result."""
from pathlib import Path
import ast, collections, hashlib, json, subprocess, sys
OUT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
REPO=Path('/home/sgusev/repo/discopt-dev'); OLD=OUT.parent/'discopt-seed-deadline'
def sha(b):return hashlib.sha256(b).hexdigest()
def fsha(p):return sha(Path(p).read_bytes())
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def write(n,d):(HERE/n).write_text(json.dumps(d,indent=2)+'\n')
src=json.loads((OUT/'source.json').read_text());base=src['base'];head=src['head']
assert head=='784f986e92b6b76f45c915d3fd928ce80c923100'
assert git('rev-parse','HEAD').decode().strip()==head
assert git('rev-parse','HEAD^{tree}').decode().strip()==src['tree']
assert git('merge-base',base,head).decode().strip()==base
assert subprocess.run(['git','merge-base','--is-ancestor',src['prior_qualified_head'],head],cwd=REPO).returncode==0
assert not git('status','--porcelain')
changes=git('diff','--name-only',base,head).decode().splitlines();assert set(changes)==set(src['changed_files'])
for rel,h in src['changed_files'].items():
 b=git('show',head+':'+rel);assert sha(b)==h
 assert b==(REPO/rel).read_bytes()==(OUT/'final-source'/rel).read_bytes()
assert git('diff','--binary',base,head)==(OUT/'final.patch').read_bytes()
assert git('diff',src['prior_qualified_head'],head)==(OUT/'followup.patch').read_bytes()
assert set(git('ls-files','python/discopt/*.py').decode().splitlines())==set(src['package_python'])
for rel,h in src['package_python'].items():
 b=git('show',head+':'+rel);assert sha(b)==h and b==(REPO/rel).read_bytes();compile(b,rel,'exec')
oldsolver=git('show',base+':python/discopt/solver.py').decode();solver=(REPO/'python/discopt/solver.py').read_text()
oldtree=ast.parse(oldsolver);newtree=ast.parse(solver)
def fn(t,n):return next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name==n)
def segment(s,t,n):return ast.get_source_segment(s,fn(t,n))
def stage(s,t):
 a=[n for n in ast.walk(t) if isinstance(n,ast.If) and any(isinstance(x,ast.Attribute) and x.attr=='continuous_multistart' for x in ast.walk(n.test))];assert len(a)==1
 return ast.get_source_segment(s,a[0])
reconstructed=oldsolver.replace(segment(oldsolver,oldtree,'_native_kernel_seed'),segment(solver,newtree,'_native_kernel_seed'),1).replace(stage(oldsolver,oldtree),stage(solver,newtree),1)
assert reconstructed==solver
for n in ['_role2_horizon','_role2_deadline','_role2_budget','_role1_remaining','_role1_deadline']:
 assert segment(oldsolver,oldtree,n)==segment(solver,newtree,n)
oldsrc=json.loads((OLD/'source.json').read_text())
for p in ['python/tests/test_native_seed_deadline.py','python/tests/test_912_wall_budget_inventory.py']:assert src['changed_files'][p]==oldsrc['changed_files'][p]
priorseed=git('show',src['prior_qualified_head']+':python/discopt/solver.py').decode();assert segment(priorseed,ast.parse(priorseed),'_native_kernel_seed')==segment(solver,newtree,'_native_kernel_seed')
# Complete direct helper calls, with textual search independently read in review.
found=[]
for p in src['package_python']:
 s=(REPO/p).read_text();t=ast.parse(s)
 for n in ast.walk(t):
  if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in {'_role2_deadline','_role2_horizon'}:found.append((p,n.lineno,n.func.id,ast.get_source_segment(s,n)))
inv=json.loads((OUT/'callers.json').read_text());assert sorted(found)==sorted((x['path'],x['line'],x['helper'],x['expression']) for x in inv)
assert len(found)==20
reuse=json.loads((OUT/'build-reuse.json').read_text());assert reuse['head']==head
for p,r in reuse['candidate_build_inputs'].items():
 for b in [git('show',base+':'+p),git('show',head+':'+p),(REPO/p).read_bytes(),(Path(reuse['verified_against_build_source'])/p).read_bytes()]:assert sha(b)==r['sha256'],p
 assert git('rev-parse',head+':'+p).decode().strip()==r['git_blob']
assert len(reuse['candidate_build_inputs'])==140
link=REPO/'python/discopt/_rust.abi3.so';before=json.loads((OUT/'before.json').read_text())
assert str(link.readlink())==before['extension']['link']
assert fsha(link)==reuse['artifact']['sha256']==before['extension']['target_sha256']
for rel in src['package_python']:
 p=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')/Path(rel).relative_to('python')
 assert fsha(p)==sha(git('show',base+':'+rel))
assert json.loads((OUT/'private-environment-packages.json').read_text())==json.loads((OLD/'private-environment-packages.json').read_text())
# Verify saved test receipts, including selected inputs and partial overrides.
runs={}
for path in sorted((OUT/'checks').glob('*/identity.json')):
 d=json.loads(path.read_text()); counts=collections.Counter(x['outcome'] for x in d.get('test_results',[]))
 for name,v in d['imports'].items():
  if v['path'].endswith('.py'):
   rel=str(Path(v['path']).relative_to(REPO));assert v['sha256']==src['package_python'][rel]
  elif name=='discopt._rust':assert v['sha256']==fsha(link)
 if path.parent.name in {'focused-final-v2','legacy-root-stage-final','legacy-seed-final'}:
  assert d['git_head']==head
  assert d['runner_sha256']==fsha(OUT/'run_checks.py')
  for rel,h in d['input_files'].items():assert fsha(REPO/rel)==h
 runs[path.parent.name]={'head':d['git_head'],'counts':dict(counts),'imports':len(d['imports']),'no_pycache':not d['pycache_exists']}
f=json.loads((OUT/'checks/focused-final-v2/identity.json').read_text());ids=[x['nodeid'] for x in f['test_results']]
assert len(ids)==len(set(ids))==171 and all(x['outcome']=='passed' for x in f['test_results'])
oldfiles=[p for p in json.loads((OLD/'checks/focused-final/identity.json').read_text())['argv'] if p.endswith('.py')]
assert sum(x.split('::')[0] in oldfiles for x in ids)==112
for name,expected in [('legacy-root-stage-final',{'failed':8,'passed':24}),('legacy-seed-final',{'failed':10,'passed':22}),('focused-final',{'failed':2,'passed':169})]:assert runs[name]['counts']==expected,(name,runs[name])
r=json.loads((OUT/'checks/legacy-root-stage-final/identity.json').read_text());assert r['legacy_root_stage_source_sha256']==sha(git('show',src['prior_qualified_head']+':python/discopt/solver.py'))
r=json.loads((OUT/'checks/legacy-seed-final/identity.json').read_text());assert r['legacy_seed_sha256']==sha(segment(oldsolver,oldtree,'_native_kernel_seed').encode())
# Release, published documents, prior full packet and final review inputs.
release=json.loads((OUT/'root-release.json').read_text())
for name in ['actual_report_gate','actual_report_inputs','actual_report_PDF','published_verification']:
 r=release[name];assert fsha(r['path'])==r['sha256']
assert fsha(OLD/'ready.json')==release['clock_followup']['prior_qualified_ready']['sha256']
for rel,r in json.loads((OLD/'payload-manifest.json').read_text())['files'].items():assert fsha(OLD/rel)==r['sha256']
for name in ['PROTOCOL.md','README.md']:
 b=subprocess.check_output(['git','show',release['published_report_commit']+':'+name],cwd='/home/sgusev/worktrees/minlp-campaign-report');assert b==(OUT/'published-inputs'/name).read_bytes()
ri=json.loads((OUT/'review-inputs.json').read_text())
for rel,r in ri['files'].items():assert fsha(OUT/rel)==r['sha256'] and (OUT/rel).stat().st_size==r['bytes'],rel
assert fsha(OUT/'review-inputs.json')=='ff5637e498210b5e3aa9f960bcb13dbf8cb45131129c638f1891a8513d036fdf'
subprocess.run(['git','diff','--check',base,head],cwd=REPO,check=True)
write('audit.json',{'status':'PASS','head':head,'base':base,'tree':src['tree'],'source_json_sha256':fsha(OUT/'source.json'),'review_inputs_sha256':fsha(OUT/'review-inputs.json'),'review_inputs_files':len(ri['files']),'changed_files':src['changed_files'],'package_python':377,'build_inputs':140,'helper_calls':20,'helper_counts':dict(collections.Counter(x[2] for x in found)),'tests':runs,'whole_file_scope':'only seed function and guarded multistart stage differ','original_seed_and_inventory_test_bytes_unchanged_from_fd23':True,'prior_packet_manifest_verified':True,'runtime_tests_run_by_reviewer':False,'solver_imports_by_reviewer':False,'interpreter':sys.version,'support_hashes':{p:fsha(OUT/p) for p in ['prepare_evidence.py','run_checks.py','finish_checks.py','summarize_checks.py','verify_packet.py','author-audit.md','README.md','attempt-history.md','report-ready.tex','pr-body.md']}})
print(json.dumps({'status':'PASS','head':head,'package_python':377,'build_inputs':140,'focused_tests':171,'review_inputs_files':len(ri['files'])}))
