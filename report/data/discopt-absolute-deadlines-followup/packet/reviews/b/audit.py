from pathlib import Path
import ast,collections,hashlib,json,subprocess,sys
OUT=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-absolute-deadlines-followup')
REVIEW=OUT/'reviews/b'; REPO=Path('/home/sgusev/repo/discopt-dev'); OLD=OUT.parent/'discopt-seed-deadline'
def sha(b):return hashlib.sha256(b).hexdigest()
def filehash(p):return sha(p.read_bytes())
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
source=json.loads((OUT/'source.json').read_text()); head=source['head']; base=source['base']
assert head=='784f986e92b6b76f45c915d3fd928ce80c923100'
assert git('rev-parse','HEAD').decode().strip()==head
assert git('rev-parse',head+'^{tree}').decode().strip()==source['tree']
assert git('merge-base',base,head).decode().strip()==base
subprocess.run(['git','merge-base','--is-ancestor',source['prior_qualified_head'],head],cwd=REPO,check=True)
assert git('diff','--binary',base,head)==(OUT/'final.patch').read_bytes()
assert git('diff',source['prior_qualified_head'],head)==(OUT/'followup.patch').read_bytes()
actual_changed=set(git('diff','--name-only',base,head).decode().splitlines()); assert actual_changed==set(source['changed_files'])
assert not git('status','--porcelain')
for group in ['package_python','changed_files']:
 for rel,h in source[group].items():
  b=git('show',head+':'+rel);assert sha(b)==h and (REPO/rel).read_bytes()==b,rel
  if group=='package_python':compile(b,rel,'exec')
  else:assert (OUT/'final-source'/rel).read_bytes()==b,rel
s=(REPO/'python/discopt/solver.py').read_text(); b=git('show',base+':python/discopt/solver.py').decode();ts=ast.parse(s);tb=ast.parse(b)
def function(src,t,name):return ast.get_source_segment(src,next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name==name))
def stage(src,t):
 n=[n for n in ast.walk(t) if isinstance(n,ast.If) and any(isinstance(x,ast.Attribute) and x.attr=='continuous_multistart' for x in ast.walk(n.test))]
 assert len(n)==1;return ast.get_source_segment(src,n[0])
assert b.replace(function(b,tb,'_native_kernel_seed'),function(s,ts,'_native_kernel_seed'),1).replace(stage(b,tb),stage(s,ts),1)==s
for name in ['_role2_horizon','_role2_deadline','_role2_budget','_role1_remaining','_role1_deadline']:
 assert function(s,ts,name)==function(b,tb,name)
oldsource=json.loads((OLD/'source.json').read_text())
for rel in ['python/tests/test_native_seed_deadline.py','python/tests/test_912_wall_budget_inventory.py']:assert source['changed_files'][rel]==oldsource['changed_files'][rel]
assert function(s,ts,'_native_kernel_seed')==function(git('show',source['prior_qualified_head']+':python/discopt/solver.py').decode(),ast.parse(git('show',source['prior_qualified_head']+':python/discopt/solver.py')), '_native_kernel_seed')
# Independently reconstruct package-wide AST inventory.
observed=[]
for rel in source['package_python']:
 text=(REPO/rel).read_text(); tree=ast.parse(text)
 for n in ast.walk(tree):
  if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in {'_role2_horizon','_role2_deadline'}:observed.append((rel,n.lineno,n.func.id,ast.get_source_segment(text,n)))
recorded=[(v['path'],v['line'],v['helper'],v['expression']) for v in json.loads((OUT/'callers.json').read_text())]
assert sorted(observed)==sorted(recorded)
# Build inputs, export and artifact reuse.
reuse=json.loads((OUT/'build-reuse.json').read_text());buildsrc=Path(reuse['verified_against_build_source'])
for rel,v in reuse['candidate_build_inputs'].items():
 for data in [git('show',head+':'+rel),git('show',base+':'+rel),(REPO/rel).read_bytes(),(buildsrc/rel).read_bytes()]:assert sha(data)==v['sha256'],rel
 assert git('rev-parse',head+':'+rel).decode().strip()==v['git_blob']
link=REPO/'python/discopt/_rust.abi3.so';assert filehash(link)==reuse['artifact']['sha256']
before=json.loads((OUT/'before.json').read_text());assert str(link.readlink())==before['extension']['link']
# Every saved imported Python is candidate source, native hash remains explicit.
runs={}
for p in sorted((OUT/'checks').glob('*/identity.json')):
 d=json.loads(p.read_text()); count=0
 for name,v in d['imports'].items():
  if v['path'].endswith('.py'):
   rel=str(Path(v['path']).relative_to(REPO));assert v['sha256']==source['package_python'][rel];count+=1
  if name=='discopt._rust':assert v['sha256']==reuse['artifact']['sha256']
 assert not d['pycache_exists']
 counts=collections.Counter(v['outcome'] for v in d.get('test_results',[]) if v['when']=='call')
 runs[p.parent.name]={'git_head':d['git_head'],'package_python_imports':count,'outcomes':dict(counts),'legacy_seed_override':d['legacy_seed_override'],'legacy_root_stage_override':d['legacy_root_stage_override']}
 for rel,h in d.get('input_files',{}).items():
  if p.parent.name in ['focused-final-v2','legacy-root-stage-final','legacy-seed-final']:assert filehash(REPO/rel)==h
f=json.loads((OUT/'checks/focused-final-v2/identity.json').read_text());assert f['git_head']==head
assert f['runner_sha256']==filehash(OUT/'run_checks.py')
ids=[x['nodeid'] for x in f['test_results'] if x['outcome']=='passed' and x['when']=='call'];assert len(ids)==len(set(ids))==171
assert all(v['outcome']=='passed' for v in f['test_results'])
oldargs=json.loads((OLD/'checks/focused-final/identity.json').read_text())['argv']; oldfiles={a for a in oldargs if a.endswith('.py')}
assert sum(i.split('::')[0] in oldfiles for i in ids)==112
assert runs['legacy-root-stage-final']['outcomes']=={'failed':8,'passed':24}
assert runs['legacy-seed-final']['outcomes']=={'failed':10,'passed':22}
assert runs['focused-final']['outcomes']=={'failed':2,'passed':169}
root=json.loads((OUT/'root-release.json').read_text())
assert filehash(OLD/'ready.json')==root['clock_followup']['prior_qualified_ready']['sha256']
oldmanifest=json.loads((OLD/'payload-manifest.json').read_text())
for rel,v in oldmanifest['files'].items():assert filehash(OLD/rel)==v['sha256'] and (OLD/rel).stat().st_size==v['bytes'],rel
for name in ['actual_report_gate','actual_report_inputs','actual_report_PDF','published_verification']:
 v=root[name];assert filehash(Path(v['path']))==v['sha256']
for review in root['actual_report_gate']['two_fresh_whole_actual_reviews']:
 for name in ['review','receipt']:
  v=review[name];assert filehash(Path('/home/sgusev/worktrees/minlp-campaign-report')/v['path'])==v['sha256']
for rel in ['PROTOCOL.md','README.md']:
 expected=subprocess.check_output(['git','show',root['published_report_commit']+':'+rel],cwd='/home/sgusev/worktrees/minlp-campaign-report');assert (OUT/'published-inputs'/rel).read_bytes()==expected
assert json.loads((OUT/'private-environment-packages.json').read_text())==json.loads((OLD/'private-environment-packages.json').read_text())
subprocess.run(['git','diff','--check',base,head],cwd=REPO,check=True)
code=['prepare_evidence.py','run_checks.py','finish_checks.py','summarize_checks.py','verify_packet.py']
for rel in code:compile((OUT/rel).read_bytes(),rel,'exec')
audit={'status':'PASS','head':head,'base':base,'tree':source['tree'],'changed_files':source['changed_files'],'source_json_sha256':filehash(OUT/'source.json'),'package_python':len(source['package_python']),'whole_file_reconstruction_two_blocks_only':True,'clock_helpers_unchanged':True,'helper_calls':len(observed),'build_inputs':len(reuse['candidate_build_inputs']),'native_artifact_sha256':filehash(link),'private_package_list_matches_prior':True,'prior_packet_payload_files_preserved':len(oldmanifest['files']),'runs':runs,'reviewed_packet_code':{rel:filehash(OUT/rel) for rel in code},'reviewed_prose':{rel:filehash(OUT/rel) for rel in ['README.md','author-audit.md','attempt-history.md','report-ready.tex','pr-body.md']},'runtime_tests_or_solver_imports':False,'python':sys.executable}
(REVIEW/'audit.json').write_text(json.dumps(audit,indent=2)+'\n');print(json.dumps({'status':'PASS','head':head,'source_files':377,'native_build_inputs':140,'focused_passes':171}))
