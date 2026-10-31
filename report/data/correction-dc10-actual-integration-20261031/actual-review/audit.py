from pathlib import Path
import hashlib,json,subprocess,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'correction-dc10-integration-20261031';O=B/'correction-dc10-actual-review-20261031';N=R/'report/data/correction-dc10-actual-integration-20261031';checks=[]
def h(p):
 z=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(4194304),b''):z.update(c)
 return z.hexdigest()
def ck(n,v):
 checks.append({'check':n,'pass':bool(v)})
 if not v:raise AssertionError(n)
def save(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
try:
 binding=json.loads((D/'actual-input-binding.json').read_text());app=json.loads((D/'composed-application.json').read_text());entry=json.loads((D/'entry.json').read_text())
 ck('frozen actual PDF',h(D/'actual-report.pdf')==binding['actual_report_pdf_sha256']==h(R/'report/main.pdf'))
 ck('application binding',h(D/'composed-application.json')==binding['composed_application_sha256'])
 for n,v in binding['source_inputs'].items():ck('actual source '+n,(R/n).stat().st_size==v['bytes'] and h(R/n)==v['sha256'])
 for x in app['operations']:ck('application postimage '+x['target'],(R/x['target']).stat().st_size==x['bytes'] and h(R/x['target'])==x['sha256'])
 old=entry['old_project_TeX_inputs'];changed=set(binding['changed_old_inputs']);ck('old815unchanged',len(old)==822 and len(changed)==7)
 for n,v in old.items():
  if n not in changed:ck('prior unchanged TeX '+n,h(R/n)==v['sha256'])
 policy=json.loads((N/'local-heavy-captures.json').read_text());local=policy['retained_locally_not_in_Git'];ck('16local4.356GB',len(local)==16 and sum(x['bytes'] for x in local)==4356937042)
 for x in local:
  p=Path(x['retained_local_source']);ck('local original '+x['logical_original_target'],p.stat().st_size==x['bytes'] and h(p)==x['sha256']);ck('not claimed installed '+x['logical_original_target'],not (R/x['logical_original_target']).exists() and x['included_in_Git'] is False)
 orig=json.loads((B/'report-correction-progress-proposal-20261031/application-manifest.json').read_text());ck('original322manifest preserved',len(orig['operations'])==322 and h(B/'report-correction-progress-proposal-20261031/application-manifest.json')==policy['original_application_manifest_sha256'])
 skipped={x['logical_original_target'] for x in local};ck('local policy exactly original heavy subset',skipped=={x['target'] for x in orig['operations'] if x['bytes']>32*1024*1024})
 for x in orig['operations']:
  if x['target'] not in skipped and x['before_sha256'] is None:ck('unchanged ordinary correction evidence '+x['target'],h(R/x['target'])==x['sha256'] or x['target'].endswith('shared-core-correction-progress-20261031.tex'))
 v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text());ck('parent checkpoint exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256']);ck('45families',[x['family'] for x in v['families']]==[x['family'] for x in parent['families']] and len(v['families'])==45);ck('other44same',[x for x in v['families'] if x['family']!='DC10']==[x for x in parent['families'] if x['family']!='DC10']);ck('30completed15remaining',sum(x['full_report_theory_packet'] for x in v['families'])==30 and v['counts']['remaining_family_theory_source_packets']==15)
 categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
 for solver,expected in [('discopt',[4,0,26,15]),('scip',[3,0,27,15])]:
  actual=collections.Counter(x['ports'][solver] for x in v['families']);ck('derived categories '+solver,[actual[k] for k in categories]==expected and list(v['counts']['per_solver'][solver].values())==expected)
 ck('7acceptednames unchanged',v['accepted_first_admissions']==parent['accepted_first_admissions'] and len(v['accepted_first_admissions'])==7);ck('measuredmetadata unchanged',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged']);ck('sameacceptedinputbinding',v['current_accepted_input_binding']==parent['current_accepted_input_binding']);ck('bothholdsretained',v['both_feature_comparison_holds_retained'] is True)
 for f in v['families']:
  if 'report_leaf' in f:ck('family leaf '+f['family'],h(R/f['report_leaf']['path'])==f['report_leaf']['sha256'])
 body=R/'report/chapters/evidence/dc10-passive-mixed-port-gas-body.tex';ck('sealed36549body',body.stat().st_size==36549 and h(body)=='a91d6567148457f97b9c2d2a96e33fba011b07d5244caf82b15e19ec8f9a5f6b')
 s=body.read_text();ck('16namespaces needed',s.count('\\label{')==16 and s.count('\\hypertarget{')==16)
 wrappers=(R/'report/chapters/dc10-passive-mixed-port-gas.tex').read_text();ck('localnamespace wrappers','\\dcTenOriginalLabel{dc10:#1}' in wrappers and '\\dcTenOriginalHypertarget{dc10:#1}{#2}' in wrappers)
 staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
 for n,sha in json.loads((B/'preserved-worktree.json').read_text())['files'].items():ck('protected exactUNSTAGED '+n,h(R/n)==sha and n not in staged)
 ck('PDFstill frozen',h(R/'report/main.pdf')==binding['actual_report_pdf_sha256'])
 save('audit-summary.json',{'status':'PASS','checks':len(checks),'actual_pdf_sha256':binding['actual_report_pdf_sha256'],'source_inputs':len(binding['source_inputs']),'composed_ops':len(app['operations']),'local_originals_verified':16,'protected_exact_UNSTAGED':476})
finally:save('checks.json',checks)
