from pathlib import Path
import ast, hashlib, json, subprocess
OUT=Path(__file__).resolve().parent
REPO=Path('/home/sgusev/repo/discopt-dev')
OLD=OUT.parent/'discopt-seed-deadline'
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*args): return subprocess.check_output(['git',*args],cwd=REPO)
def write(name,data): (OUT/name).write_text(json.dumps(data,indent=2)+'\n')
head=git('rev-parse','HEAD').decode().strip()
changed=git('diff','--name-only',BASE,head).decode().splitlines()
assert set(changed)=={'python/discopt/solver.py','python/tests/test_912_wall_budget_inventory.py','python/tests/test_native_seed_deadline.py','python/tests/test_continuous_multistart_deadline.py','python/tests/test_1153_budget_monotonicity.py'}
paths=git('ls-files','python/discopt/*.py').decode().splitlines()
source={'head':head,'base':BASE,'tree':git('rev-parse','HEAD^{tree}').decode().strip(),'prior_qualified_head':'fd23b5645440da93167f5a6f8bbbabe432548ac6','changed_files':{},'package_python':{}}
for p in set(paths+changed):
 b=git('show',head+':'+p); assert b==(REPO/p).read_bytes()
 if p in paths: source['package_python'][p]=sha(b)
 if p in changed:
  source['changed_files'][p]=sha(b)
  target=OUT/'final-source'/p; target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
write('source.json',source)
(OUT/'final.patch').write_bytes(git('diff','--binary',BASE,head))
(OUT/'followup.patch').write_bytes(git('diff','fd23b5645440da93167f5a6f8bbbabe432548ac6',head))
(OUT/'git-history.txt').write_bytes(git('log','--format=fuller',BASE+'..'+head))
for name in ['PROTOCOL.md','README.md']:
 p=OUT/'published-inputs'/name;p.parent.mkdir(exist_ok=True)
 p.write_bytes(subprocess.check_output(['git','show','3dbdf186668e3c7b9817c269116f9a3c5b1e0b79:'+name],cwd='/home/sgusev/worktrees/minlp-campaign-report'))
reuse=json.loads((OLD/'build-reuse.json').read_text())
buildsrc=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/src')
for rel,v in reuse['candidate_build_inputs'].items():
 for b in [(REPO/rel).read_bytes(),(buildsrc/rel).read_bytes(),git('show',BASE+':'+rel),git('show',head+':'+rel)]: assert sha(b)==v['sha256'],rel
 assert git('rev-parse',head+':'+rel).decode().strip()==v['git_blob']
assert sha(Path(reuse['artifact']['path']).read_bytes())==reuse['artifact']['sha256']
reuse['head']=head; reuse['verified_against_build_source']=str(buildsrc); write('build-reuse.json',reuse)
prior=json.loads((OLD/'before.json').read_text())
site=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
for rel,v in json.loads((OLD/'source.json').read_text())['package_python'].items():
 assert sha((site/Path(rel).relative_to('python')).read_bytes())==sha(git('show',BASE+':'+rel))
write('baseline-environment-readback.json',{'status':'PASS','installed_baseline_python_matches_frozen':len(paths),'native_sha256':reuse['artifact']['sha256'],'baseline_venv_unmodified':True,'new_build':False})
# Package-wide helper inventory, complete expressions plus source context.
callers=[]
for rel in paths:
 b=(REPO/rel).read_text(); t=ast.parse(b)
 for n in ast.walk(t):
  if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in {'_role2_horizon','_role2_deadline'}:
   callers.append({'path':rel,'line':n.lineno,'helper':n.func.id,'expression':ast.get_source_segment(b,n),'context':'\n'.join(b.splitlines()[max(0,n.lineno-4):n.end_lineno+3])})
write('callers.json',callers)
# The original seed bytes/tests stay identical after fd23.
old=json.loads((OLD/'source.json').read_text())
for rel in ['python/tests/test_native_seed_deadline.py','python/tests/test_912_wall_budget_inventory.py']:
 assert source['changed_files'][rel]==old['changed_files'][rel]
print(json.dumps({'head':head,'package_python':len(paths),'build_inputs':len(reuse['candidate_build_inputs']),'helper_calls':len(callers)}))
