#!/usr/bin/env python3
"""Saved constrained-counts data and append-only report review; no raw/formulas."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-constrained');A=Path('report/data/discopt-constrained-counts/local/decision-evidence');PARENT='9c626107f91f436bbde2dac8045a1075f01d9782';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==34 and len(m)==35 and m[:-1]==prior
oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv');assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())));priorrows=list(csv.DictReader(io.StringIO(oldledger.decode())));assert len(priorrows)==40 and len(rows)==41 and rows[:-1]==priorrows
perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']]
assert len(perf)==36 and len(scope)==1 and scope[0]['name']=='functional-repair' and len([r for r in rows if r['kind']=='baseline'])==4
latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==35
mapping=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json');docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};active=[v for v in m if docs[v['feature']]=='main']
assert len(active)==34 and collections.Counter(v['accepted_recommendation'] for v in active)=={'on':16,'off':18} and collections.Counter(v['accepted_recommendation'] for v in m)=={'on':16,'off':19}
for v in m:
 solver=v.get('solver',v['feature'].split('-',1)[0]);r=latest[solver,v['feature'].removeprefix(solver+'-')]
 assert r['commit']==v['candidate'] and r['outcome']==v['accepted_recommendation'] and r['runs'].split()==v.get('runs',[v['run']])
 assert v['merged'] is False and v['branch_switch_default']==('simplex' if v['feature']=='discopt-highs-node-lp-v2' else 'off')
x=m[-1];assert x['feature']=='discopt-constrained-counts';root=js(x['root_receipt']);assert H[x['root_receipt']]==x['root_receipt_sha256']=='d740d0b5ce173ece0c07ca35716343150254c55aeebe77b37050f766ecd7de04'
assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='on' and x['judgment_override'] is root['explicit_default_override'] is True
assert x['run']==str(root['run'])=='40757300992' and x['candidate']==root['candidate']=='62ac2b239f6f87a777f9c692ee2725b371fd8377'
assert x['runs']==[str(v) for v in root['used_runs']]==['40644002760','40757300992'] and x['feature_runs']==['40757300992'] and x['temporal_control_runs']==['40644002760']
assert x['diagnostic_runs']==[] and x['administrative_recovery_runs']==['40655812264'] and x['used_run_roles']==root['used_run_roles']
assert set(x['used_run_roles'])=={'40757300992','40644002760','40655812264','40616068911','40441271447'}
index=js(A/'evidence-index.json')
for p,h in index['sha256'].items():assert hashlib.sha256(rd(A/p)).hexdigest()==h,p
expected={'authority/root-predecision.json':'5201475dbf6b93f634ffc89bfcbfd6e4a1aa78cf85c053bdfa8f55ac2cc32c6c','authority/root-quality.json':'48a31c05c99b7b3b29440a5b7bca88962a5286d811a8323511c06c963b20485b','authority/root-data-audit.json':'772d3d5389ca2cb903b0b2aede5486d8b57f2a6d85ee73442f68e4eeaa889c27','authority/author-facts.md':'6417f7faac873ff365b5f5c88565b78974d62b962b237d8179ac15d9872a2d88','authority/source-budget-diagnosis.json':'cd389a0ca540cdb26f20d53539b9454ad188730990bf74cf002aaf54e40ea85b','authority/source-budget-diagnosis-receipt.json':'30a18d9d0dd33ab2240c345f72d704d87ab0dcbb25d9a7c543f3e17a1b477e34'}
for p,h in expected.items():assert hashlib.sha256(rd(A/p)).hexdigest()==h,p
assert rd(root['prejudgment_frozen_source']['path'])==rd(A/'authority/root-predecision.json') and root['prejudgment_frozen_source']['sha256']==expected['authority/root-predecision.json']
an=js('report/features/generated/discopt-constrained-counts/analysis.json');run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
for mk,ak in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[mk]==an[ak],mk
assert an['full']==root['full'] and an['affected']==root['prospective_cohort']['metrics'] and x['affected_aggregate_meaningful'] is False
assert an['full']['instances']==1609 and an['affected']['instances']==0 and root['prospective_cohort']['selector']['names']==[] and root['prospective_cohort']['all_rows']==[]
assert Path(an['affected_declaration']).read_bytes()==rd('report/data/discopt-constrained-counts/declaration/affected.txt')==old('report/data/discopt-constrained-counts/declaration/affected.txt')==b''
assert root['prospective_cohort']['selector']['list_sha256']==hashlib.sha256(b'').hexdigest()
for scope in ['affected','self_comparison_affected']:
 assert an[scope]['sgm']=={'base':None,'cand':None} and an[scope]['sgm_ratio'] is None and an[scope]['both_finished_sgm']=={'base':None,'cand':None} and an[scope]['both_finished_sgm_ratio'] is None
csvrows=list(csv.DictReader(io.StringIO(rd(x['artifacts']+'/instances.csv').decode())));assert len(csvrows)==1609 and len({r['instance'] for r in csvrows})==1609
assert run['arms']==an['arms'] and run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert run['arms']['base']['opts']==noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={} and run['arms']['cand']['opts']==x['candidate_options']=={'DISCOPT_CONSTRAINED_COUNTS':'1'} and run['arms']['cand']['sha']==x['candidate']
assert run['solver']==noise['solver']=='discopt' and run['set']=='full' and run['time_limit']==noise['time_limit']==60 and run['memory_mb']==noise['memory_mb']==16000 and run['host']==noise['host'] and run['shift']==noise['shift']==1
assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert x['base_reused_from']==an['base_reused_from']==run['base_reused_from']
keys=['workers','cpus','results_recipe','bench_commit'];profile={k:run.get(k) for k in keys};refprofile={k:noise.get(k) for k in keys};note=an['historical_noise_reference'];assert x['execution_profile']==profile and x['historical_noise_reference']==note and note['measured_profile']==profile and note['reference_profile']==refprofile
assert note['differences']=={k:{'measured':profile[k],'reference':refprofile[k]} for k in keys if profile[k]!=refprofile[k]}
assert refprofile['workers']==48 and refprofile['cpus']==list(range(48)) and 'not a current-profile noise estimate or current base identity' in note['interpretation']
q=js(A/'authority/root-quality.json');assert x['paired_limit_quality']==root['paired_limit_quality']==q['summary'] and x['adverse_retention']==root['adverse_retention']
assert len(q['all_worse_incumbents'])==4 and len(q['all_weaker_bounds'])==44 and len(q['all_adverse_rows'])==47
for stem in ['summary','quality','affected']:
 token='\\input{features/generated/discopt-constrained-counts/'+stem+'}'
 found=[str(p.relative_to(W)) for directory in ['report/chapters','report/results','report/topics','report/provenance','report/features'] for p in (W/directory).rglob('*.tex') if token in p.read_text()]
 assert found==([] if stem=='affected' else ['report/results/discopt-constrained-counts.tex']),(stem,found)
sm=js('report/data/campaign-execution/current-source-chapters.json');osm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
bodies=sorted({v[k] for v in sm['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for p in bodies:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf']:assert rd(p)==old(p),p
oldfiles=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines();oldroots=sorted({v['root_receipt'] for v in prior if 'root_receipt' in v}|{p for p in oldfiles if 'decision-root-independent' in p})
for p in oldroots:assert rd(p)==old(p),p
wf=js('report/data/campaign-execution/workflow-status.json');cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==34 and d['accepted_on']==16 and d['accepted_off']==18 and d['root_accepted_current_features_known']==35 and d['root_accepted_on_known']==16 and d['root_accepted_off_known']==19
 assert d['chronological_performance_decision_events']==36 and d['chronological_feature_decision_events']==37
 assert d['current_discopt_recommendations']==19 and d['current_discopt_on']==8 and d['current_discopt_off']==11
 assert d['historical_scip_recommendations_pending_validation']==15 and d['historical_scip_on_pending_validation']==8 and d['historical_scip_off_pending_validation']==7
 assert d['corrected_baseline_tag_moved'] is False and d['corrected_baseline_frozen'] is False
 assert d['remaining_benchmark_job_plan']=={'total':28,'first_decisions':8,'historical_scip_repeats':15,'replacement_comparison':1,'new_source_self':1,'remaining_controls':3,'includes_running_replacement_and_queued_discopt_control2':True}
assert cv['total_ledger_rows']==41 and cv['baseline_ledger_events']==4 and cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
for new,previous in zip(sm['features'],osm['features']):
 for k in ['solver','feature','candidate','pr','implementation','implementation_sha256','theory','theory_sha256','document']:assert new[k]==previous[k]
 assert hashlib.sha256(rd(new['implementation'])).hexdigest()==new['implementation_sha256']
features=rd('report/chapters/features.tex').decode();assert '34 recorded performance recommendations: 16 on and eighteen off' in features and 'Of these 34 recorded recommendations, 19 concern Discopt' in features
for p in ['report/results/discopt-constrained-counts.tex','report/topics/discussion/constrained-counts.tex','report/provenance/discopt-constrained-counts.tex']:rd(p)
selected={k:cv[k] for k in ['accepted_current_features','accepted_on','accepted_off','root_accepted_current_features_known','chronological_performance_decision_events','chronological_feature_decision_events','total_ledger_rows','baseline_ledger_events','current_discopt_recommendations','current_discopt_on','current_discopt_off','measured_matrix_sha256','decision_ledger_sha256','remaining_benchmark_job_plan']}
state={'status':'DATA CORE PASS; printed/status child attachments pending','comparison_commit':PARENT,'prior_master_records_exact':34,'prior_ledger_rows_and_byte_prefix_exact':40,'current_master_records':35,'current_active_main_records':34,'current_main_on':16,'current_main_off':18,'archived_records':1,'ledger_rows':41,'performance_events':36,'scope_events':1,'baseline_events':4,'final_root_sha256':H[x['root_receipt']],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,'chronological_used_measurements':['40644002760','40757300992'],'admin_cache_historical_self_are_role_only':['40655812264','40616068911','40441271447'],'actual_profile':profile,'historical_reference_profile':refprofile,'base_origin':40616068911,'declared_cohort_count':0,'affected_and_reference_ratios_null':True,'all1609_execution_not_a_new_cohort':True,'MAXCSP_outside_original_cohort':True,'quality_directional_entries':48,'quality_distinct_instances':47,'old_copied_root_files_unchanged':len(oldroots),'method_conservation':{'literal_unchanged':65,'archive_unchanged':True},'selected_current_data_metadata':selected,'input_sha256':H,'findings':[]}
(E/'core-checks.json').write_text(json.dumps(state,indent=2)+'\n');print('PASS:data root/tool/profile/emptycohort/exact34-40prefix/65methods.')
pq=js(str(E/'quality-table-review.json'));assert pq['status'].upper()=='PASS' and pq['blocking_findings']==[] and pq['printed_entries']==48 and pq['distinct_instances']==47 and pq['verified_cells']==384 and pq['all_eight_cells_match'] is True
for p,h in pq['inputs_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
elapsed=js(str(E/'elapsed-and-scope-review.json'));assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for p,h in elapsed['input_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
status=js(str(E/'qualified-ab5-status-review.json'));assert status['status']==status['verdict']=='PASS' and status['findings']==[]
status_metadata_refreshes={}
for p,h in status['input_sha256'].items():
 rel=str(Path(p).relative_to(W)) if Path(p).is_relative_to(W) else None
 if rel in status['selected_current_status_metadata']:
  current=json.loads(Path(p).read_bytes());saved=status['selected_current_status_metadata'][rel]
  assert {k:current[k] for k in saved}==saved,p
  actual=hashlib.sha256(Path(p).read_bytes()).hexdigest()
  if actual!=h:status_metadata_refreshes[rel]={'reviewed_whole_sha256':h,'current_whole_sha256':actual,'selected_reviewed_status_fields_unchanged':True,'excluded_scope':'PDF/build/index-count/review-pointer bookkeeping; current data fields independently checked above.'}
 else:assert hashlib.sha256(rd(p)).hexdigest()==h,p
assert sm['approved_corrected_scip_source']==wf['approved_corrected_scip_source']==cv['approved_corrected_scip_source']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert sm['baseline_comparison_run']==wf['baseline_comparison_run']==cv['baseline_comparison_run']==40771432260
assert all('pending' in d['baseline_comparison_state'].lower() for d in [sm,wf,cv])
assert sm['baseline_transition_status']=='report/data/scip-baseline-transition/qualified-ab5-status/status-binding.json'
state.update({'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Independent saved root/tool/profile/cohort/source-binding, printed adverse/cost/context values, exact append-only history and status-only AB5 fidelity review. No raw3218 reclassification, metric/gap formulas, source/kernel/mathematical reproof, tests or solves. Repaired mathematical derivation reviews remain separate. PDF/visual/build/index-count bookkeeping is outside this check.','quality_printed_entries':48,'quality_printed_cells':384,'quality_display_rule':'Combined8-column table; original-sense scalar/reference primal10 significant digits and saved gaps6. Unprinted reference dual context remains retained; finite0 and missing remain distinct.','quality_missing_printed_cells':len(pq['missing_printed_cells']),'quality_review_sha256':H[str(E/'quality-table-review.json')],'elapsed_and_scope_review_sha256':H[str(E/'elapsed-and-scope-review.json')],'raw_elapsed_costs_retained':3,'summary_and_quality_once_in_result':True,'empty_affected_table_not_rendered':True,'qualified_ab5_status_review_sha256':H[str(E/'qualified-ab5-status-review.json')],'qualified_source_status_scope':'AB5 source-qualified/published only; comparison40771432260 pending at recorded cutoff. Source qualification, feature qualifications and server validation remain separate. No tag, self-comparison, freeze, new baseline/performance event or native result is inferred. Rejected820 history and four inherited numerical diagnostics remain. All20 checks/15historical reruns remain required.','status_records_indexed':21,'status_metadata_bookkeeping_refreshes':status_metadata_refreshes,'status_resolved_findings_retained':status['resolved_findings'],'metadata_pdf_build_fields_excluded':True,'input_sha256':H,'findings':[]})
(E/'printed-prefix-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('FINAL PASS:Dcounts35master/34main16ON18OFF/41ledger;48entries384cells/47cases;3costs;emptycohortnull;65methods exact;qualifiedAB5status only/pending407714/no baselineevent.')
