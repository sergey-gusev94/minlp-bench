from pathlib import Path
import hashlib, json, subprocess
R=Path(__file__).resolve().parent
W=R.parents[1]
S=Path('/home/sgusev/repo/scip-dev')
B='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
release=W/'next-launch-briefs/released-scip-jc04.json'
assert sha(release)=='8ef01f31b7b9cec6440d39d5de3bf9ba38acf7754369e2d5bf9eafc058ba84c3'
x=json.loads(release.read_text()); gate=Path(x['theory_and_diagnostic_actual_report_gate']);assert sha(gate)==x['gate_sha256']
report=Path('/home/sgusev/worktrees/minlp-campaign-report')
for f,h in x['components_sha256'].items():
 data=subprocess.check_output(['git','-C',str(report),'show',x['published_report_commit']+':'+f]); assert hashlib.sha256(data).hexdigest()==h
prior={}
for d in ['theory/shared-scalar-graphs','diagnostics/jc04-native-checkpoint','native-pilots/scip-ot02']:
 for p in (W/d).rglob('*'):
  if p.is_file(): prior[str(p)]=sha(p)
for d in ['theory/shared-scalar-graphs','diagnostics/jc04-native-checkpoint']:
 for f,h in json.loads((W/d/'content-manifest.json').read_text())['files'].items():
  assert sha(W/d/f)==(h if isinstance(h,str) else h['sha256']),f
records=[]
for line in subprocess.check_output(['git','-C',str(S),'ls-tree','-rz',B]).split(b'\0'):
 if not line: continue
 meta,f=line.split(b'\t'); mode,typ,blob=meta.split(); p=F/'source'/f.decode()
 data=p.readlink().as_posix().encode() if mode==b'120000' else p.read_bytes()
 original=subprocess.check_output(['git','-C',str(S),'cat-file','blob',blob.decode()]);assert data==original, f
 records.append({'path':f.decode(),'blob':blob.decode(),'sha256':hashlib.sha256(data).hexdigest()})
receipt=json.loads((F/'snapshot-receipt.json').read_text()); count=0
for e in receipt['files']:
 if e.get('mode')=='release': assert sha(Path(e['snapshot']))==e['sha256'];count+=1
(R/'upstream-before.json').write_text(json.dumps(prior,indent=2)+'\n')
(R/'baseline-source-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
(R/'authentication.json').write_text(json.dumps({'status':'PASS','base':B,'release_sha256':sha(release),'actual_report_gate_sha256':sha(gate),'published_report':x['published_report_commit'],'git_files':len(records),'release_inputs':count,'prior_files':len(prior),'baseline_binary_sha256':sha(F/'release/bin/scip'),'scope':'immutable Git source and authenticated release objects; no fresh full rebuild or transitive runtime attestation'},indent=2)+'\n')
print('PASS',len(records),count,len(prior))
