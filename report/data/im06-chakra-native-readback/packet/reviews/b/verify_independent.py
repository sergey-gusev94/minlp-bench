from pathlib import Path
from fractions import Fraction as F
import json,hashlib,subprocess,zipfile,ast,math
R=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/im06-chakra-native-readback');O=R/'reviews/b';T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/nonsteady-growth-chains')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
M=json.loads((R/'payload-manifest.json').read_text());assert sha(R/'payload-manifest.json')=='c16f2c04749e804c5b7d6c4964c4f124efd0ac5ccf67a4af5f0afef083add4f7'
read=[]
for e in M['files']:
 p=R/e['path'];b=p.read_bytes();assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']; rec=dict(path=e['path'],bytes=len(b),sha256=e['sha256'])
 if p.suffix=='.json':json.loads(b);rec['parsed']='json'
 if p.suffix=='.py':ast.parse(b);rec['parsed']='python_ast'
 read.append(rec)
inv=json.loads((R/'theory-inventory.json').read_text());assert len(inv)>111
for e in inv:assert sha(Path(e['path']))==e['sha256']
closure=json.loads((T/'closure.json').read_text());assert sha(T/closure['payload_manifest'])==closure['payload_manifest_sha256']
for e in json.loads((T/closure['payload_manifest']).read_text())['files']:assert sha(T/e['path'])==e['sha256']
# Independently bind files to the immutable tree, with no checkout/import.
REV='8740242d1688072bd9b444cc106a5b2370ccad86';repo='/home/sgusev/repo/discopt-dev'
tree={}
for line in subprocess.check_output(['git','-C',repo,'ls-tree','-r',REV],text=True).splitlines():
 meta,n=line.split('\t');mode,kind,blob=meta.split();
 if kind=='blob':tree[n]=blob
A=json.loads((R/'authentication.json').read_text());v=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline');root=v/'venv/lib/python3.12/site-packages/discopt'
for e in A['python_files']:
 p=Path(e['path']);b=p.read_bytes();n='python/discopt/'+str(p.relative_to(root));assert tree[n]==e['git_blob']==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert sha(p)==e['sha256']
B=json.loads((R/'build-source-verification.json').read_text());assert not B['missing'] and not B['different'] and len(B['files'])==3711
for e in B['files']:
 p=Path(e['path']);b=p.read_bytes();n=str(p.relative_to(v/'src'));assert tree[n]==e['git_blob']==e['actual_git_blob']==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert sha(p)==e['sha256']
assert sha(Path(A['native']['path']))=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
with zipfile.ZipFile(A['wheel']['path']) as z:
 for e in A['wheel']['members']:assert hashlib.sha256(z.read(e['path'])).hexdigest()==e['sha256']==sha(root.parent/e['path'])
imports={}
for n in ['imports-before.json','imports-after.json']:
 i=json.loads((R/n).read_text());assert sha(Path(i['executable']))==i['executable_sha256'];assert not any('/repo/discopt-dev' in p for p in i['path']);assert i['pycache_prefix']==str(R/'unused-cache')
 for e in i['modules']+i['mapped_files']:assert sha(Path(e['path']))==e['sha256']
 imports[n]=dict(modules=len(i['modules']),mapped_files=len(i['mapped_files']))
# All saved scientific reruns agree; receipts can differ in runtime/command.
for n in ['decoded-nl.json','hulls.json','exact-checks.json','baseline-observations.json']:
 assert (O/'theory-replay'/n).read_bytes()==(T/'checks/run-03'/n).read_bytes()==(R/'theory-replay'/n).read_bytes()
for n in ['complete-source-map.json','bound-comparisons.json','outward-exports.json']:
 assert (O/'replay'/n).read_bytes()==(R/'offline-verified'/n).read_bytes()==(R/'offline-check-final'/n).read_bytes()
h=json.loads((T/'checks/run-03/hulls.json').read_text());assert len(h['root_receipts'])==227
for x in h['root_receipts']:
 l,u,s=map(F,[x['lo'],x['hi'],x['target']]);co=list(map(F,x['coeff']));assert l>=0 and l<=u and all(a>=0 for a in co) and co[0]==0 and any(co[1:]);assert sum(a*l**j for j,a in enumerate(co))<=s<=sum(a*u**j for j,a in enumerate(co))
# Independent comparisons from raw event arrays, preserving all 124 sides.
events=[json.loads(s) for s in (R/'events.jsonl').read_text().splitlines()];model=json.loads((R/'original-model.json').read_text());snapshots=[e['model'] for e in events if 'model' in e];assert len(snapshots)==24
for s in snapshots:assert s==model
hull=list(map(lambda p:tuple(map(F,p)),h['state_outer']+h['control_outer']+h['production_outer']));saved=json.loads((R/'offline-verified/bound-comparisons.json').read_text());ind=[]
for e in events:
 if e['function']=='run_root_presolve' and e['event']=='return':key='presolve_repr';lo=e['result'][1]['bounds_lo'];hi=e['result'][1]['bounds_hi']
 elif e['function']=='solve_at_node' and e['event']=='call' and 'node_lb' in e:key='lp_call_'+str(e['call']);lo=e['node_lb'];hi=e['node_ub']
 else:continue
 assert len(lo)==len(hi)==62
 rows=saved[key];assert len(rows)==62
 for j,((pl,pu),l,u,z) in enumerate(zip(hull,lo,hi,rows)):
  l,u=F(l),F(u);assert l<=u
  assert z['index']==j and F(z['lower_gain'])==pl-l and F(z['upper_gain'])==u-pu
 ind.append(dict(box=key,finite_bounds=all(math.isfinite(x) for x in lo+hi),max_lower_gain=float(max(F(0),max(p[0]-F(x) for p,x in zip(hull,lo)))),max_upper_gain=float(max(F(0),max(F(x)-p[1] for p,x in zip(hull,hi))))) )
plan=json.loads((R/'predeclared-plan.json').read_text());assert plan['observations']==1 and not plan['repeat_authorized'] and plan['observer_sha256']==sha(R/'observe.py')
obs=json.loads((R/'observation.json').read_text());res=obs['result'];assert obs['status']=='returned' and res['status']=='feasible' and res['termination']=='time_limit' and not res['gap_certified'] and res['bound_valid'];assert res['objective']==-179.13355786483527 and res['bound']==-183.82434143969056 and res['node_count']==131
proc=json.loads((R/'external-process.json').read_text());assert not proc['timeout'] and not proc['killed'] and proc['returncode']==0
assert not (R/'unused-cache').exists()
(O/'independent-verification.json').write_text(json.dumps(dict(payload_sha256=sha(R/'payload-manifest.json'),payload_files_read=read,theory_files_read=len(inv),python_files_git_verified=len(A['python_files']),build_files_git_verified=len(B['files']),imports=imports,complete_model_snapshots_equal=24,root_sign_checks=227,independent_bound_summary=ind,native_runs_by_reviewer=0,all_PASS=True),indent=2)+'\n')
print('PASS',len(read),'payload files,',len(inv),'theory files, 377 Python/3711 build files,227 roots,24 snapshots and all62x2 bound sides per box')
