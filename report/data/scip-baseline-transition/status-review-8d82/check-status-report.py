#!/usr/bin/env python3
"""Status-only saved-record review; no raw/source/proof/test work."""
from pathlib import Path
import subprocess,json,csv,io,hashlib,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
E=Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/status-report-review')
B=Path('report/data/scip-baseline-transition/status-8d82')
PARENT='8d82c908c3e5667e7e589267bc0ab1bc0eb76480'
H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def prior(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
def unchanged(p):assert rd(p)==prior(p),p
idx=js(B/'evidence-index.json')
for p,h in idx['sha256'].items():assert hashlib.sha256(rd(B/p)).hexdigest()==h,p
status=js(B/'status.json');assert status['parent_report_commit']==PARENT
assert {k:status[k] for k in ['historical_main_recommendations','historical_scip_recommendations','historical_scip_on','historical_scip_off','unchanged_discopt_recommendations','all_scip_rebase_requalify','historical_scip_full_reruns','scip_first_decisions_on_new_source','whole_experiment_exemptions']}=={'historical_main_recommendations':30,'historical_scip_recommendations':15,'historical_scip_on':8,'historical_scip_off':7,'unchanged_discopt_recommendations':15,'all_scip_rebase_requalify':20,'historical_scip_full_reruns':15,'scip_first_decisions_on_new_source':5,'whole_experiment_exemptions':0}
assert status['new_baseline_approved'] is status['tag_moved'] is status['new_freeze_recorded'] is False
assert status['provisional_source_candidate']=='67d9b6a112f5ed0bbebf13928c00b47aaae62aab' and 'PROVISIONAL' in status['provisional_source_status']
assert status['remaining_job_plan']=={'total':32,'first_feature_decisions':11,'scip_full_repeats':15,'mandatory_baseline_validation_jobs':2,'supplementary_controls':4,'includes_running_control':True}
logical=js(B/'logical-plan-receipt.json');assert H[str(B/'logical-plan-receipt.json')]=='bcd373e0ec2d685d6253be3f953a610001755646316a4b60388b13cfecc0bde6'
assert logical['counts']=={'feature_prs':20,'historical_measured':15,'historical_on':8,'historical_off':7,'unmeasured':5,'rebase_and_requalify':20,'new_baseline_reruns':15,'new_baseline_first_runs':5,'whole_experiment_unaffected_exemptions':0}
assert logical['new_actions_authorized_by_this_receipt'] is False
assert 'not a final-source approval or dispatch authorization' in logical['verdict']
assert logical['independent_consolidation']['sha256']==idx['sha256']['independent-consolidation.json']=='225febd4698b021b98ae66d992ca69ba7066e6f2f388581b3fe86533ca2b7f84'
# Compare retained historical objects, not their mathematics or classifications.
for p in ['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json','report/data/campaign-execution/topic-map.json','report/features/generated/decision-impact.tex','report/heuristics.tex','report/heuristics.pdf']:
 unchanged(p)
m=js('report/data/campaign-decisions/measured-decisions.json');assert len(m)==31
prior_data_paths=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines()
root_paths=sorted({v['root_receipt'] for v in m if 'root_receipt' in v}|{p for p in prior_data_paths if p.endswith('decision-root-independent.json') or p.endswith('root-decision.json')})
for p in root_paths:unchanged(p)
topics=js('report/data/campaign-execution/topic-map.json');docs={f['id']:t['document'] for t in topics['topics'] for f in t['features']}
active=[v for v in m if docs[v['feature']]=='main'];scip=[v for v in active if v.get('solver',v['feature'].split('-',1)[0])=='scip'];disc=[v for v in active if v not in scip]
assert len(active)==30 and len(scip)==len(disc)==15 and collections.Counter(v['accepted_recommendation'] for v in scip)=={'on':8,'off':7}
source=js('report/data/campaign-execution/current-source-chapters.json');oldsource=json.loads(prior('report/data/campaign-execution/current-source-chapters.json'))
assert len(source['features'])==len(oldsource['features'])==43
changed_status=0
for new,old in zip(source['features'],oldsource['features']):
 if old['solver']=='scip':
  assert {k:v for k,v in new.items() if k!='current_status'}=={k:v for k,v in old.items() if k!='current_status'}
  assert 'historical a767' in new['current_status'] and 'rebase, requalification' in new['current_status'] and new['current_status']!=old['current_status'];changed_status+=1
 else:assert new==old
assert changed_status==20
assert {k:v for k,v in source.items() if k not in ['snapshot_utc','features','baseline_transition_status','baseline_transition_status_sha256']}=={k:v for k,v in oldsource.items() if k not in ['snapshot_utc','features']}
assert source['baseline_transition_status']==str(B/'status.json') and source['baseline_transition_status_sha256']==H[str(B/'status.json')]
bodies=sorted({v[k] for v in source['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for p in bodies:unchanged(p)
# The old approved controls are immutable history; current disposition is a separate field.
workflow=js('report/data/campaign-execution/workflow-status.json');oldworkflow=json.loads(prior('report/data/campaign-execution/workflow-status.json'))
assert workflow['supplementary_baseline_controls']['historical_original_plan']==oldworkflow['supplementary_baseline_controls']
for p in subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data/supplementary-baseline-controls'],cwd=W,text=True).splitlines():unchanged(p)
control=status['discopt_control1'];assert control['run']==40644002760 and control['logical_slot']=='discopt-1' and control['one_of_total_controls']==4
assert control['source']=='8740242d1688072bd9b444cc106a5b2370ccad86' and control['expected_workers']==24 and control['expected_cpus'] is None and control['expected_time_limit']==60 and control['expected_set']=='full' and control['expected_memory_mb']==16000 and control['expected_options']==[] and control['fresh_base'] is False and control['expected_comparison_base_origin']==40616068911
assert control['authorization_sha256']==idx['sha256']['discopt-control1-root-authorization.json']=='97aea8d9c658b074edc486dc8c37919fdb44d70152a756fdfc8ed55abb172a39'
assert 'dispatch receipt captured queued' in control['state'] and 'No completed artifacts or actual profile/base verification' in control['state'] and 'ancillary proposal-state string' in control['authority_chronology']
assert workflow['supplementary_baseline_controls']['current_disposition']['discopt_1']==control
assert status['remaining_control_slots_held']==['discopt-2','scip-1','scip-2'] and status['global_feature_hold'] is True
assert workflow['global_feature_dispatch_hold'] is True and workflow['supplementary_baseline_controls']['current_disposition']['global_hold_release'] is False
cancel=status['cancelled_native_aggregate'];assert cancel['run']==40632366251 and cancel['zero_job_steps'] is True and cancel['solver_executed'] is cancel['measurement'] is False
assert 'Administrative' in cancel['artifact_download_errors']
assert workflow['active_submissions']==[] and 40623523333 in workflow['completed_successful_feature_runs'] and 40632366251 not in workflow['completed_successful_feature_runs']
assert workflow['completed_successful_runs']==oldworkflow['completed_successful_runs']+[40623523333]
assert 'current_queued_24_worker_runs' not in workflow['execution_epoch_transition']
assert workflow['execution_epoch_transition']['historical_24_worker_transition_runs']==[40616061160,40616068911]
# Exact copies are bound to retained authority files. No helper execution or remote polling.
external={'active-transition-snapshot.md':'/home/sgusev/work/minlp-campaign/ACTIVE-BASELINE-TRANSITION.md','logical-plan-receipt.json':'/home/sgusev/work/minlp-campaign/baseline-transition-20261028/pr-impact/logical-plan-receipt.json','discopt-control1-root-authorization.json':'/home/sgusev/work/minlp-campaign/baseline-transition-20261028/discopt-control-now-v1/root-authorization.json','discopt-control1-dispatch.json':'/home/sgusev/work/minlp-campaign/baseline-transition-20261028/discopt-control-now-v1/dispatch-receipt.json','cancelled-native-aggregate.json':'/home/sgusev/work/minlp-campaign/baseline-transition-20261028/cancelled-native-aggregate/cancellation.json'}
for copied,original in external.items():assert rd(B/copied)==rd(original),copied
prose=['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/baselines.tex','report/chapters/baseline-correctness.tex']
for p in prose:rd(p)
baseline=' '.join(rd('report/chapters/baselines.tex').decode().split());correctness=' '.join(rd('report/chapters/baseline-correctness.tex').decode().split())
assert 'a historical-noise flag cannot bridge a change of solver source.' in baseline
assert 'does not prove avoidance of every shared-core logarithm path' in correctness and 'fallback reference of 0.1' in correctness and 'was therefore unsupported' in correctness
assert 'all15' not in correctness # New reader-facing prose uses normal spacing.
peer=js(str(E/'authority-check.json'));assert peer['verdict']=='PASS_WITH_SAVED_STATUS_CAVEATS'
# Review only stable status fields of build/checkpoint metadata; PDF/hashes may refresh.
cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
ck=['accepted_counts_scope','baseline_transition_status','baseline_transition_status_sha256','historical_scip_recommendations_pending_validation','historical_scip_on_pending_validation','historical_scip_off_pending_validation','scip_corrected_baseline_validation_pending','global_feature_dispatch_hold','supplementary_controls_current_state','supplementary_controls_executed_in_this_checkpoint','supplementary_controls_running_in_this_checkpoint','supplementary_controls_completed_in_this_checkpoint']
selected_checkpoint={k:cv[k] for k in ck}
assert cv['baseline_transition_status']==str(B/'status.json') and cv['baseline_transition_status_sha256']==H[str(B/'status.json')]
assert cv['historical_scip_recommendations_pending_validation']==15 and cv['historical_scip_on_pending_validation']==8 and cv['historical_scip_off_pending_validation']==7 and cv['scip_corrected_baseline_validation_pending']==20 and cv['global_feature_dispatch_hold'] is True
assert cv['supplementary_controls_executed_in_this_checkpoint']==cv['supplementary_controls_running_in_this_checkpoint']==1 and cv['supplementary_controls_completed_in_this_checkpoint']==0
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['total_ledger_rows']==37
assert 'Historical recorded judgments' in cv['accepted_counts_scope']
out={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'comparison_commit':PARENT,'scope':'Read-only status prose, retained authority bindings and history/body conservation. No raw classification, formulas, source/kernel/math, tests/solves, remote/operational code, build/PDF or final source approval review.','source_transition_status':'All 20 SCIP branches need rebase/requalification; 15 historical full comparisons (8 ON/7 OFF) need repeats; 5 first decisions use the corrected baseline; 0 whole-experiment exemptions. Core 67d9 remains provisional only.','recorded_counts_not_new_source_advice':{'active_main':30,'scip_historical':15,'scip_on':8,'scip_off':7,'discopt_unchanged_source':15,'master_including_archive':31},'remaining32_is_plan_not_dispatch_authority':True,'history_preserved':{'matrix_bytes':True,'ledger_bytes':True,'canonical_root_files':len(root_paths),'main_method_bodies':65,'heuristic_archive':True,'generated_impact':True,'original_control_packet':True},'source_map_status_only_changes':20,'source_map_candidate_PR_and_file_hash_tuples_unchanged':True,'finite_log_blanket_path_avoidance_claim_corrected':True,'control_role':{'existing_slot':'discopt-1','run':40644002760,'other_slots_held':3,'actual_artifact_profile_base_verification_pending':True,'global_hold_released':False},'cancelled_native_aggregate':{'run':40632366251,'zero_steps':True,'measurement':False},'resolved_metadata_clarity_item':'Inherited current_queued_24_worker_runs label was renamed historical_24_worker_transition_runs with values preserved; these completed observations are not current queue entries.','concurrent_operational_declaration_updates_outside_review':True,'chronology_caveats':['Immutable authorization ancillary state says pending, while approved:true and later approved plan/dispatch bind actual one-slot submission.','Dispatch receipt snapshots queued; later root handoff states running. Actual artifacts and source/profile/base identity remain unverified.'],'independent_authority_review_sha256':H[str(E/'authority-check.json')],'selected_checkpoint_validation_fields':selected_checkpoint,'selected_checkpoint_validation_fields_sha256':hashlib.sha256(json.dumps(selected_checkpoint,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'pdf_build_and_final_hash_metadata_fields_outside_review':True,'input_sha256':H,'findings':[]}
(E/'status-report-review.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: status authority/prose and unchanged history/body checks. No source approval, new result or event implied.')
