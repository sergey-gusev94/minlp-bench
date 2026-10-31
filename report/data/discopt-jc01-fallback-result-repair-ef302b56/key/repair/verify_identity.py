import hashlib,json,subprocess
from pathlib import Path
O=Path(__file__).parent;D=Path('/home/sgusev/repo/discopt-dev');old=O.parent/'discopt-jc01-source-certificate'
def git(*a):return subprocess.check_output(['git',*a],cwd=D)
def sha(b):return hashlib.sha256(b).hexdigest()
s=json.loads((O/'source.json').read_text());head=s['head'];base=s['base']
assert git('rev-parse','HEAD').decode().strip()==head and not git('status','--porcelain')
for e in s['package']:
 b=git('show',head+':'+e['path']);assert sha(b)==e['sha256'] and (O/'runtime-final'/Path(e['path']).relative_to('python')).read_bytes()==b
for e in s['changed']:assert sha(git('show',head+':'+e['path']))==e['sha256']
prior=json.loads((old/'source.json').read_text())
for e in prior['native_build_inputs_equal']:
 assert git('rev-parse',head+':'+e['path']).decode().strip()==e['git_blob']
 assert git('rev-parse',base+':'+e['path']).decode().strip()==e['git_blob']
installed=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
pyfiles=git('ls-tree','-r','--name-only',base,'python/discopt').decode().splitlines();pyfiles=[p for p in pyfiles if p.endswith('.py')]
for p in pyfiles:assert (installed/Path(p).relative_to('python')).read_bytes()==git('show',base+':'+p)
counts={}
for name in ('controls','controls-final'):
 observations=[]
 for p in sorted((O/name).glob('*.json')):
  d=json.loads(p.read_text())
  if 'modules' not in d:continue
  source=base if p.name.startswith('baseline') else ('ac13a2d4ef8338eae02a91065524d7c4e2630784' if name=='controls' else head)
  for module,e in d['modules'].items():
   if not module.startswith('discopt'):continue
   q=Path(e['path'])
   if q.suffix=='.so':assert e['sha256']==s['extension']['sha256'];continue
   tail=q.as_posix().split('/discopt/',1)[1];assert e['sha256']==sha(git('show',source+':python/discopt/'+tail)),(p,module)
  assert all(d['checks'].values());observations.append(p.name)
 counts[name]=len(observations);assert len(observations)==12
out={'status':'PASS','head':head,'package_files':len(s['package']),'baseline_installed_python':len(pyfiles),'native_build_inputs_equal':len(prior['native_build_inputs_equal']),'fresh_OFF_per_source_subject':counts,'extension_unchanged':s['extension'],'limitations':'Authenticated artifact reuse; no full independent transitive-runtime rebuild.'}
(O/'identity-final.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
