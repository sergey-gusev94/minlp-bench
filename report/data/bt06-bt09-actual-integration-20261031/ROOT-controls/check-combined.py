from pathlib import Path
import hashlib,json,subprocess,shutil,collections,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt06-bt09-actual-integration-20261031';N=R/'report/data/bt06-bt09-actual-integration-20261031';F=D/'build-r1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((D/'application.json').read_text());changed={x['path'] for x in a['changes']}
for x in a['changes']:assert h(R/x['path'])==x['after_sha256']
for x in a['new_files']:assert h(R/x['path'])==x['sha256'] and (R/x['path']).stat().st_size==x['bytes'],x['path']
old=json.loads((R/'report/data/discopt-affine-observer-continuation-20261031/ROOT-controls/source-inputs.json').read_text())
for n,v in old.items():
 if n not in changed:assert h(R/n)==v['sha256'],n
inputs={}
for line in (F/'main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
  if p.is_relative_to(R) and p.suffix in {'.tex','.sty','.cls','.bib','.bst'}:inputs[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
assert len(inputs)==822 and len(set(inputs)-set(old))==5,(len(inputs),set(inputs)-set(old))
g=json.loads((B/'report-discopt-native-followups-20261031/unchanged-authority-guards.json').read_text())['files']
for n,v in g.items():
 if n!='report/main.tex':assert h(R/n)==v['sha256'],n
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
snap=json.loads((N/'work-remaining.json').read_text());fs=snap['families'];assert len(fs)==45 and len({x['family'] for x in fs})==45 and sum(x['full_report_theory_packet'] for x in fs)==29
binding=snap['current_accepted_input_binding'];assert h(R/binding['path'])==binding['sha256'];accepted=json.loads((R/binding['path']).read_text())['admissions'];assert len(accepted)==7
for sol,want in [('discopt',[4,0,25,16]),('scip',[3,0,26,16])]:
 c=collections.Counter(x['ports'][sol] for x in fs);actual=[c['accepted_measured_OFF'],c['separate_authorized_investigation_without_accepted_measurement'],c['reviewed_family_without_accepted_measurement'],c['family_theory_source_packet_not_completed_here']];assert actual==want and sum(actual)==45
for f in fs:
 for ref in [f.get('report_leaf')]+f.get('report_followups',[]):
  if ref:assert h(R/ref['path'])==ref['sha256'],ref['path']
assert h(R/snap['parent_checkpoint']['path'])==snap['parent_checkpoint']['sha256']
for fid in ['BT06','BT09']:
 f=next(x for x in fs if x['family']==fid);assert f['full_report_theory_packet'] and f['ports']=={'discopt':'reviewed_family_without_accepted_measurement','scip':'reviewed_family_without_accepted_measurement'}
f=next(x for x in fs if x['family']=='BT06');assert f['ready_for_code'] is False and f['source_cost_dispositions']=={'discopt':'DEFERRED','scip':'DEFERRED'}
bt09seal=json.loads((B/'theory/series-parallel-flow-endpoints/seal.json').read_text());assert bt09seal['ready_for_code'] is False and bt09seal['native_speed_established'] is False
build=json.loads((F/'build-receipt.json').read_text());assert not build['bad_log_lines'] and h(R/'report/main.pdf')==build['PDF_sha256']
prior=R/'report/data/discopt-affine-observer-continuation-20261031/root-integration.json';assert h(prior)=='3b2ebf14f6e37c0b47dca9a22c241031118a623842fdea0f0abf8753606afc21'
rec={'schema':1,'status':'PASS','scope':'Two new complete mathematical chapters, current planning/count snapshot and affected summaries/context. Unchanged science/source/DATA/report review scopes retained.','application_sha256':h(D/'application.json'),'new_postimages_verified':len(a['new_files']),'changed_owners_verified':len(changed),'actual_project_TeX_inputs':len(inputs),'unchanged_prior_TeX_inputs':len(set(old)-changed),'unchanged_non_main_authorities':37,'protected_exact_UNSTAGED':476,'actual_build':build,'counts':snap['counts'],'measured_counts_unchanged':snap['measured_metadata_unchanged'],'prepared_custody_roundtrip_sha256':h(N/'preparation-custody/roundtrip.json'),'prior_report_head':a['antecedent'],'prior_actual_gate_sha256':h(prior),'new_measured_SOURCE_DATA_or_speed_vote':False,'whole_report_review_repeated':False,'solver_baselines_defaults_tags_or_merges_changed':False,'archived_programs_executed':False}
for q in [D/'source-inputs.json',N/'ROOT-controls/source-inputs.json']:dump(q,inputs)
for q in [D/'integration-check.json',N/'ROOT-controls/integration-check.json']:dump(q,rec)
for p in F.iterdir():
 if p.is_file():q=N/'build-r1'/p.name;q.parent.mkdir(exist_ok=True);shutil.copy2(p,q)
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name);print(json.dumps({'status':'PASS','source_inputs':len(inputs),'unchanged_prior':rec['unchanged_prior_TeX_inputs'],'source_binding_sha256':h(D/'source-inputs.json'),'protected':476}))
