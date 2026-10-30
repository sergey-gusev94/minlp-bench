from pathlib import Path
import ast,collections,hashlib,json,subprocess
OUT=Path(__file__).resolve().parent;REPO=Path('/home/sgusev/repo/discopt-dev')
def sha(b):return hashlib.sha256(b).hexdigest()
def write(n,d):(OUT/n).write_text(json.dumps(d,indent=2)+'\n')
src=json.loads((OUT/'source.json').read_text())
imports={}
for path in sorted((OUT/'checks').glob('*/identity.json')):
 d=json.loads(path.read_text());m=[]
 for name,v in d['imports'].items():
  if v['path'].endswith('.py'):
   rel=str(Path(v['path']).relative_to(REPO));assert v['sha256']==src['package_python'][rel],(path,name)
   assert str(REPO/'python') in v['path']
  elif name=='discopt._rust': assert v['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
 imports[path.parent.name]={'git_head':d['git_head'],'imports':len(d['imports']),'package_python_matches_final':True,'legacy_seed_override':d['legacy_seed_override'],'legacy_root_stage_override':d['legacy_root_stage_override'],'pycache_exists':d['pycache_exists']}
write('import-verification.json',imports)
f=json.loads((OUT/'checks/focused-final-v2/identity.json').read_text())
assert f['git_head']==src['head']
assert all(x['outcome']=='passed' for x in f['test_results'])
counts=collections.Counter(x['nodeid'].split('::')[0] for x in f['test_results'])
old=json.loads((OUT.parent/'discopt-seed-deadline/checks/focused-final/identity.json').read_text())
old_files=[a for a in old['argv'] if a.endswith('.py')]
assert sum(counts[p] for p in old_files)==112
assert counts['python/tests/test_native_seed_deadline.py']==32
assert counts['python/tests/test_continuous_multistart_deadline.py']==32
write('checks.json',{'status':'PASS','head':src['head'],'focused_final_passes':len(f['test_results']),'deselected':16,'by_file':dict(counts),'original_distinct_qualified_tests_rerun':112,'original_seed_regressions_rerun':32,'new_multistart_regressions':32,'negative_controls':{'root_stage':{'failed':8,'passed':24,'log':'legacy-root-stage-final.log','mode':'exact fd23 full guarded stage executed instead of final stage; all other Python final'},'seed':{'failed':10,'passed':22,'log':'legacy-seed-final.log','mode':'exact frozen seed function restored in memory; all other Python final'}},'retained_failed_first_followup':{'failed':2,'passed':169,'deselected':16,'log':'focused-final.log','cause':'stale source-prefix inventory after call expression moved to local assignment','resolution':'update recorded prefix without changing scan semantics'},'ruff':'0.14.6 lint and format pass all five changed files','compile':'377 package Python files pass in Python3.12.13','full_or_slow_suite':False,'new_native_build':False,'speed_claim':False})
# An exact whole-file audit confines production changes to the two released sites.
base=subprocess.check_output(['git','show',src['base']+':python/discopt/solver.py'],cwd=REPO).decode()
final=(REPO/'python/discopt/solver.py').read_text()
def seed(s):return ast.get_source_segment(s,next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='_native_kernel_seed'))
def stage(s):
 nodes=[n for n in ast.walk(ast.parse(s)) if isinstance(n,ast.If) and any(isinstance(t,ast.Attribute) and t.attr=='continuous_multistart' for t in ast.walk(n.test))]
 assert len(nodes)==1
 return ast.get_source_segment(s,nodes[0])
rebuilt=base.replace(seed(base),seed(final),1).replace(stage(base),stage(final),1)
assert rebuilt==final
for name in ['_role2_horizon','_role2_deadline','_role2_budget','_role1_remaining','_role1_deadline']:
 def func(s):return ast.get_source_segment(s,next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name==name))
 assert func(base)==func(final)
write('production-scope-audit.json',{'status':'PASS','head':src['head'],'full_file_equal_after_only_two_block_replacements':True,'all_five_clock_helpers_byte_identical_to_frozen':True,'package_wide_absolute_and_duration_helper_calls':len(json.loads((OUT/'callers.json').read_text()))})
print(json.dumps({'status':'PASS','focused_tests':len(f['test_results']),'original_distinct':112,'new_stage':32,'production_scope':'two blocks only'}))
