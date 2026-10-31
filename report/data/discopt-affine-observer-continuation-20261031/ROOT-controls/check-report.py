from pathlib import Path
import hashlib,json,shutil,subprocess,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'affine-observer-next-intake-20261031/root';N=R/'report/data/discopt-affine-observer-continuation-20261031';F=D/'build-r1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((D/'application.json').read_text());affected={x['path'] for x in a['changes']}
for x in a['changes']:assert h(R/x['path'])==x['after_sha256']
for x in a['new_files']:assert h(R/x['path'])==x['sha256']
old=json.loads((R/'report/data/native-followup-integration-20261031/source-inputs.json').read_text())
for n,v in old.items():
 if n not in affected:assert h(R/n)==v['sha256'],n
inputs={}
for line in (F/'main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
  if p.is_relative_to(R) and p.suffix in {'.tex','.sty','.cls','.bib','.bst'}:inputs[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
assert len(inputs)==len(old)+3,(len(inputs),len(old))
guards=json.loads((B/'report-discopt-native-followups-20261031/unchanged-authority-guards.json').read_text())['files']
for n,v in guards.items():assert h(R/n)==v['sha256'],n
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
assert h(R/'report/main.pdf')==h(F/'main.pdf')
build=json.loads((F/'build-receipt.json').read_text());assert not build['bad_log_lines']
prior=R/'report/data/native-followup-integration-20261031/root-integration.json';assert h(prior)=='eb30c89528b655ef3dbdd62cdf03b9e0b76878d5a53e87a2d2561526a59b03b6'
# Complete bounded intake is copied after final closure verification, never executed.
I=B/'affine-observer-next-intake-20261031/observer';m=json.loads((I/'output-manifest.json').read_text());files=m['files'];pairs=list(files.items()) if isinstance(files,dict) else [(x['path'],x) for x in files]
for n,v in pairs:assert h(I/n)==v['sha256'] and (I/n).stat().st_size==v['bytes']
assert h(I/'output-manifest.json')=='94c63ca554fd89d7c2e4697a0adaa6e55505dedee20c3a8c03cecdf547d45665'
for p in I.rglob('*'):
 if p.is_file():q=N/'intake/observer'/p.relative_to(I);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert h(q)==h(p)
receipt={'schema':1,'status':'PASS','scope':'Only the six changed report owners/context/summaries, three new display leaves and complete new evidence custody. Reuse prior math/source/DATA/report scope for unchanged material.','application_sha256':h(D/'application.json'),'new_postimages':len(a['new_files']),'changed_owners':len(a['changes']),'unchanged_prior_TeX_inputs':len(old)-len(set(old)&affected),'actual_project_TeX_inputs':len(inputs),'frozen_authorities':len(guards),'protected_exact_UNSTAGED':len(pro),'actual_build':build,'prior_published_head':a['antecedent'],'prior_actual_gate_sha256':h(prior),'observer_intake_receipt_sha256':h(I/'receipt.json'),'whole_report_rereview_required':False,'new_SOURCE_DATA_or_speed_vote':False,'solver_source_baselines_tags_defaults_or_merges_changed':False,'archived_programs_executed':False}
for p in [D/'source-inputs.json',N/'ROOT-controls/source-inputs.json']:dump(p,inputs)
for p in [D/'report-check.json',N/'ROOT-controls/report-check.json']:dump(p,receipt)
for p in F.iterdir():
 if p.is_file():q=N/'build-r1'/p.name;q.parent.mkdir(exist_ok=True);shutil.copy2(p,q)
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name)
print(json.dumps({'status':'PASS','TeX_inputs':len(inputs),'unchanged_prior':receipt['unchanged_prior_TeX_inputs'],'protected':len(pro),'source_binding_sha256':h(D/'source-inputs.json')}))
