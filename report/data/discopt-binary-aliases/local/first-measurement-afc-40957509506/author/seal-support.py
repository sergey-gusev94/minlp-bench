"""Index the completed historical afc DATA and additive supporting facts."""
from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent;P=Path('/home/sgusev/work/minlp-campaign');F=P/'no-port-followup-20261029/discopt-aliases';I=H.parent/'independent-reader';R=F/'independent-root-metrics-40957509506';J=json.loads((H/'job-contract.json').read_text());D=json.loads((H/'data-audit-receipt-v1.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(H/'data-audit-receipt-v1.json')=='0c91e7e3778605035463a94066b22d9a2c72dd5aeb8d6361e7b202f546ba908d'
assert sha(I/'supporting-facts-review-v1.json')=='f69f2d25d8c0f13b286414a2eda56fa972ac739ee4431dfd2d99716ffba9ce0c'
assert json.loads((I/'supporting-facts-review-v1.json').read_text())['result'].startswith('PASS')
assert sha(R/'root-data-audit-receipt-v1.json')=='dad0b138d5961fc40c829ca1ce7f7bee1bb12361a324acc4db1727a5edb10144'
roles={
 'final_author_recorded_DATA':H/'data-audit-receipt-v1.json',
 'initial_mechanical_UNRESOLVED_preserved':H/'audit-data.json',
 'preferred_current_process_disposition':H/'current-process-diagnostic-disposition-v2.json',
 'archived_process_disposition_with_origin_source_label_error':H/'current-process-diagnostic-disposition-v1.json',
 'origin_source_role_correction':H/'origin-source-role-correction-v1.json',
 'current_source_qualification_WITHDRAWN':H/'post-run-source-qualification-status-v1.json',
 'sourcelead_API_defect_current_afc_not_approved':F/'postrun-diagnosis/confirmed-api-defect-afc-v1.json',
 'independent_complete_DATA':I/'data-receipt-v1.json',
 'independent_current_process_disposition':I/'process-disposition-v1.json',
 'independent_additive_supporting_facts_review':I/'supporting-facts-review-v1.json',
 'initial_actual_input_hashes':H/'actual-input-hashes-v1.json','job_contract':H/'job-contract.json',
 'original_per_run_preparation':Path(J['preparation']),
 'final_metadata_preparation_binding':F/'decision-audit-preparation/40957509506/final-preparation-binding-v1.json',
 'old_first_facts_preserved':H/'facts.md','preferred_readable_facts':H/'facts-v2.md','preferred_facts_role_addendum':H/'preferred-facts-role-addendum-v1.json',
 'all191_adverse_rows':H/'all-adverse.md','all147_exposure_rows_including_refusals':H/'all-cohort-rows.md',
 'ROOT_author_numeric_crosscheck':H/'root-data-crosscheck.json','additive_predecision_binding':H/'predecision-binding.json',
 'actual_profile_full_BASE_identity':P/'scheduling-transition/review-discopt-aliases-actual-40957509506.json',
 'operational_preservation':Path(J['OP_receipt']),
 'immutable_ROOT_metrics':R/'root-metrics-prejudgment-v1.json','independent_ROOT_quality':R/'root-paired-limit-quality-v1.json','final_ROOT_recorded_DATA':R/'root-data-audit-receipt-v1.json',
 'executed_raw_audit':H/'audit.py','executed_DATA_sealer':H/'seal-data.py','executed_facts_renderer':H/'write-facts.py','executed_numeric_crosscheck':H/'bind-root.py','executed_support_sealer':H/'seal-support.py',
 'recorded255_checker':H/'checker-bench-25583189.py','recorded255_worker_JSON_contract':H/'solvers-discopt_worker.py','recorded255_fullset':H/'sets-full.txt','recorded255_reference_pin':H/'data-minlplib.sha256'}
e={role:{'path':str(p),'sha256':sha(p),'bytes':p.stat().st_size} for role,p in roles.items()}
for x in D['inputs'].values():assert sha(Path(x['path']))==x['sha256']
index={'kind':'Immutable completed historical afc aliases DATA and supporting facts','run_id':40957509506,'candidate':J['candidate'],'baseline':J['baseline'],'recorded_DATA_consistency':'PASS','current_source_qualification':'WITHDRAWN_NOT_APPROVED','no_current_afc_recommendation':True,'new_parabol_p_kill_unknown_cause_retained':True,'original_structural_exposure':147,'source_admission13_not_selector':True,'all1609_primary':True,'roles':e,'history':'All initial raw/metrics/quality/mechanical UNRESOLVED and superseded prose/source-review roles remain unchanged. Preferred process/facts versions and known source-defect withdrawal are explicit additive records. No revised source outcome is credited; no DATA/prose/intake/source-fix or scheduling gate is added.'}
p=H/'evidence-index.json';assert not p.exists();p.write_text(json.dumps(index,indent=2)+'\n')
r={'kind':'Final additive supporting receipt for historical afc aliases DATA','run_id':40957509506,'candidate':J['candidate'],'baseline':J['baseline'],'result':'PASS_RECORDED_DATA_ONLY_SOURCE_QUALIFICATION_WITHDRAWN','final_author_DATA':e['final_author_recorded_DATA'],'independent_complete_DATA':e['independent_complete_DATA'],'independent_current_process_disposition':e['independent_current_process_disposition'],'independent_supporting_review':e['independent_additive_supporting_facts_review'],'final_ROOT_DATA':e['final_ROOT_recorded_DATA'],'preferred_facts':e['preferred_readable_facts'],'evidence_index':{'path':str(p),'sha256':sha(p)},'retained_results':D['retained_results'],'source_qualification':'WITHDRAWN_NOT_APPROVED','new_process_risk_unknown':True,'no_current_afc_recommendation_or_revision_credit':True,'no_new_DATA_or_operator_gate':True,'no_source_code_test_solve_remote_default_cache_tag_PR_or_report_action_by_this_audit':True}
p2=H/'audit-receipt.json';assert not p2.exists();p2.write_text(json.dumps(r,indent=2)+'\n')
for x in e.values():assert sha(Path(x['path']))==x['sha256']
print('index',sha(p),'roles',len(e),'support',sha(p2))
