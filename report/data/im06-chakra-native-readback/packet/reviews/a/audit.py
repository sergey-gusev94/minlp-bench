"""Independent reviewer audit; standard-library only, no solver import/run."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,zipfile,subprocess,math,runpy
R=Path(__file__).resolve().parents[2]; O=Path(__file__).resolve().parent
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/nonsteady-growth-chains')
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((R/'payload-manifest.json').read_text()); expected='c16f2c04749e804c5b7d6c4964c4f124efd0ac5ccf67a4af5f0afef083add4f7'
assert H(R/'payload-manifest.json')==expected
# Read every final payload byte, including binary artifacts and preserved attempts.
for e in manifest['files']:
 p=R/e['path'];assert p.stat().st_size==e['bytes'] and H(p)==e['sha256'],str(p)
for e in json.loads((R/'external-inputs.json').read_text()):assert H(Path(e['path']))==e['sha256']==H(R/e['copy'])
closure=json.loads((T/'closure.json').read_text());assert H(T/closure['payload_manifest'])==closure['payload_manifest_sha256']
for e in json.loads((T/closure['payload_manifest']).read_text())['files']:assert H(T/e['path'])==e['sha256']
for e in json.loads((R/'theory-inventory.json').read_text()):assert H(Path(e['path']))==e['sha256']
auth=json.loads((R/'authentication.json').read_text());G='/home/sgusev/repo/discopt-dev';REV=auth['baseline']
tree={line.split('\t')[1]:line.split('\t')[0].split()[2] for line in subprocess.check_output(['git','-C',G,'ls-tree','-r',REV],text=True).splitlines()}
for e in auth['python_files']:
 p=Path(e['path']);d=p.read_bytes();assert H(p)==e['sha256'];assert hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()==e['git_blob'];rel='python/discopt/'+str(p).split('/site-packages/discopt/',1)[1];assert tree[rel]==e['git_blob']
assert H(Path(auth['native']['path']))==auth['native']['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
assert H(Path(auth['wheel']['path']))==auth['wheel']['sha256']
with zipfile.ZipFile(auth['wheel']['path']) as z:
 for e in auth['wheel']['members']:
  assert hashlib.sha256(z.read(e['path'])).hexdigest()==e['sha256']
source_build=json.loads((R/'build-source-verification.json').read_text());assert not source_build['missing'] and not source_build['different'];assert len(source_build['files'])==3711
for e in source_build['files']:
 p=Path(e['path']);d=p.read_bytes();assert H(p)==e['sha256'];assert hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()==e['git_blob']
for f in ['imports-before.json','imports-after.json']:
 im=json.loads((R/f).read_text());assert '/home/sgusev/repo/discopt-dev' not in im['path'];assert im['pycache_prefix']==str(R/'unused-cache');assert H(Path(im['executable']))==im['executable_sha256']
 for e in im['modules']+im['mapped_files']:assert H(Path(e['path']))==e['sha256'],e['path']
 for e in im['modules']:
  if e.get('module','').startswith('discopt'):assert '/discopt-baseline/venv/lib/python3.12/site-packages/discopt/' in e['path']
for e in auth['sources']+json.loads((R/'consumer-sources.json').read_text()):assert H(R/e['path'])==e['sha256'];d=(R/e['path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()==e['git_blob']
# Explicit independent entire-model comparison to the audited exact NL representation.
frozen=runpy.run_path(str(T/'check_packet.py'));nl=frozen['NL']((R/'chakra.nl').read_bytes());ad=frozen['audit_chakra'](nl)
m=json.loads((R/'original-model.json').read_text());assert len(m['domains'])==62 and len(m['rows'])==41 and not m['builder_present'];assert m['sense']=='ObjectiveSense.MINIMIZE'
for j,v in enumerate(m['domains']):
 l,u=nl.bounds[j];assert F(v['lb'])==l and (math.isinf(v['ub']) if u is None else F(v['ub'])==u)
for t,row in enumerate(m['rows']):
 k=row['body'];assert row['source']==t and row['sense']=='==' and k[0]=='sum' and k[2]==0
 terms={json.dumps(child,separators=(',',':')):F(c) for c,child in k[1]}
 if t<=20:ex={json.dumps(['pow',['var',t],0.75],separators=(',',':')):-ad['a'][t],json.dumps(['var',41+t],separators=(',',':')):F(1)}
 else:
  s=t-21;ex={json.dumps(['var',j],separators=(',',':')):c for j,c in [(s,-ad['delta']),(s+1,F(1)),(21+s,F(1)),(41+s,F(-1))]}
 assert terms==ex,t
assert m['objective'][0]=='sum' and m['objective'][2]==0 and len(m['objective'][1])==20
for t,(w,k) in enumerate(m['objective'][1]):assert F(w)==-ad['weights'][t] and k[:2]==['pow',['var',21+t]] and F(k[2])==ad['utility_exponent']
h=json.loads((T/'checks/run-03/hulls.json').read_text());assert len(h['root_receipts'])==227
for r in h['root_receipts']:
 a=[F(c) for c in r['coeff']];l,u,s=F(r['lo']),F(r['hi']),F(r['target']);assert a[0]==0 and min(a)>=0 and any(a[1:]) and 0<=l<=u and sum(c*l**i for i,c in enumerate(a))<=s<=sum(c*u**i for i,c in enumerate(a))
prop=h['state_outer']+h['control_outer']+h['production_outer'];events=[json.loads(x) for x in (R/'events.jsonl').read_text().splitlines()];snapshot_count=0;box={}
for e in events:
 if 'model' in e:
  mm=e['model'];assert mm['rows']==m['rows'] and mm['objective']==m['objective'] and mm['domains']==m['domains'];snapshot_count+=1
 if e['function']=='run_root_presolve' and e['event']=='return':s=e['result'][1];assert len(s['bounds_lo'])==len(s['bounds_hi'])==62;box['presolve_repr']=(s['bounds_lo'],s['bounds_hi']);assert s['terminated_by']=='NoProgress' and s['iterations']==2;assert [a['bounds_tightened'] for a in s['deltas'] if a['pass_name']=='fbbt']==[81,0]
 if e['function']=='solve_at_node' and e['event']=='call' and 'node_lb' in e:assert len(e['node_lb'])==len(e['node_ub'])==62 and all(math.isfinite(x) for x in e['node_lb']+e['node_ub']);box['lp_call_'+str(e['call'])]=(e['node_lb'],e['node_ub'])
assert snapshot_count==24
cmp=json.loads((R/'offline-verified/bound-comparisons.json').read_text());summary={}
for label,(lo,hi) in box.items():
 gains=[]
 for i,((pl,pu),l,u) in enumerate(zip(prop,lo,hi)):
  dl=F(pl)-F(l);du=F(u)-F(pu);assert F(cmp[label][i]['lower_gain'])==dl and F(cmp[label][i]['upper_gain'])==du;gains.extend([dl,du])
 summary[label]={'max_positive_gain':float(max(F(0),max(gains))),'positive_gains_gt_1e_6':sum(g>F(1,10**6) for g in gains)}
assert max(F(cmp['lp_call_3'][i][k]) for i in range(62) for k in ['lower_gain','upper_gain'])<F(1,10**9)
for f in ['complete-source-map.json','bound-comparisons.json','outward-exports.json']:assert (O/'replay'/f).read_bytes()==(R/'offline-verified'/f).read_bytes()
for f in ['decoded-nl.json','hulls.json','exact-checks.json','baseline-observations.json']:assert (R/'theory-replay'/f).read_bytes()==(T/'checks/run-03'/f).read_bytes()
obs=json.loads((R/'observation.json').read_text());res=obs['result'];assert obs['status']=='returned' and res['algorithm_route']=='spatial-bb: discopt spatial branch and bound (Python tree)' and res['termination']=='time_limit' and res['status']=='feasible';assert res['bound']<=res['objective'];assert not res['gap_certified'] and res['bound_valid'];assert res['node_count']==131
ext=json.loads((R/'external-process.json').read_text());assert ext['returncode']==0 and not ext['timeout'] and not ext['killed']
assert json.loads((R/'tuning.json').read_text())['deterministic'] is False
assert H(R/'payload-manifest.json')==expected
out=dict(manifest=expected,payload_files=len(manifest['files']),theory_payload_files=111,installed_python_files=len(auth['python_files']),build_source_files=len(source_build['files']),all_module_native_hashes_current=True,model_snapshots=snapshot_count,root_brackets=227,independent_gain_summary=summary,verdict='PASS_BOUNDED_DIAGNOSTIC',ready_for_code=False)
(O/'audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
