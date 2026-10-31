#!/usr/bin/env python3
"""Final saved-record/status/history binding; no source/test/raw replay."""
from pathlib import Path
import json,hashlib,subprocess,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
E=Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/final-source-report-review')
B=Path('report/data/scip-baseline-transition/source-82044840')
PARENT='ffdf763e91b1a27958c4b1688d35a28aafa8f4d4'
H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
source='820448400fca8c211672399974035ce8f2b3eeac';basis='15634418c7c877fdf94502beed302c31db68bbfe';old='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
expected={'root-source-approval.json':'83ac47c8ae4ae7ce82c31db93fd3c526e205a167674ca53670dbe10037ac4bb5','qualification.json':'68a219843328a612ac1a56d679aa25133bcc4be759f899943f3f6f94698105a4','final-impact-rebind.json':'b8f3372c53475e91e0dc80b07fd7158fcdcfbbc779873e930c54089cc1a19e35','source-publication.json':'8ce9961d1b59e60c50535a266136c88f2fc4ad2fffd2384050b0fc30a417b88d','recovery/transport-validation.json':'8aeb723b6c170d7b24878abff24384cd3ea1c269dd6477f153f71a97dc438314','recovery/preservation.json':'c7872416d79cb3d7f9a716393ea7d280004e6f5e0ef348b0dd67f2fcd986c31a'}
for p,h in expected.items():assert hashlib.sha256(rd(B/p)).hexdigest()==h,p
approval=js(B/'root-source-approval.json');pub=js(B/'source-publication.json');qual=js(B/'qualification.json');impact=js(B/'final-impact-rebind.json')
assert approval['approved_source']==pub['commit']==qual['candidate']==impact['final_source']==source
assert approval['production_reviewed_source']==qual['parent_source']==impact['production_reviewed_source']==basis
assert approval['old_baseline']==qual['original_baseline']==old
assert approval['status']=='approved final source; test-only successor of fully reviewed production' and qual['changed_since156']==['tests/src/expr/entropy/entropy.c']
assert pub['tag_move'] is pub['main_or_pr_merge'] is pub['benchmark_dispatch'] is False
for ref in ['refs/heads/fix/campaign-baseline-correctness','refs/heads/baseline/corrected-20261028']:assert pub['remote_after'][ref]==source
assert pub['remote_after']['refs/tags/baseline^{}']==old and pub['remote_after']['refs/tags/baseline']=='0ed6eb2014a2cd6733f27f6ff7b8f10f3dc3fa4b'
assert impact['dispatch_authorized'] is impact['baseline_frozen'] is False
assert impact['counts']=={'instances':1609,'semantic_potential':503,'semantic_exclusions':1101,'reader_unknown':5,'retained_scip_features_rebase_requalify':20,'historical_scip_full_comparisons_repeat':15,'first_scip_decisions':5,'whole_experiment_exemptions':0,'retained_discopt_heads_bounded_backend_audit':22,'discopt_reruns_required_solely_for_native_scip_fixes':0}
fidelity=js('report/data/scip-baseline-transition/baseline-method-fidelity/assembled-method-fidelity-review.json')
assert H['report/data/scip-baseline-transition/baseline-method-fidelity/assembled-method-fidelity-review.json']=='75f903dec7adb3f20adab962f3afef7db8edb326abe7ff3ae7c09074459f672a'
restyle=js('/home/sgusev/work/minlp-campaign/scip-baseline-transition/baseline-report-fidelity/scope-prose-restyling-addendum.json')
assert H['/home/sgusev/work/minlp-campaign/scip-baseline-transition/baseline-report-fidelity/scope-prose-restyling-addendum.json']=='ac802bae17dbc36ebce3f236f0dcf52a6c1576c0fbdc2c32981d6026c28c01b4'
fragments={}
for name,v in fidelity['approved_stable_fragments'].items():
 text=rd(v['path']).decode()
 if name=='mathematical_and_numerical_scope':
  a=text.index(restyle['new_sentence_exact_text']);z=text.index(v['end_anchor_exclusive'],a);fragment=text[a:z];reconstructed=fragment.replace(restyle['new_sentence_exact_text'],restyle['old_sentence_exact_text'],1)
  assert hashlib.sha256(fragment.encode()).hexdigest()==restyle['new_scope_sha256'] and hashlib.sha256(reconstructed.encode()).hexdigest()==v['sha256']
  fragments[name]={'prior':v['sha256'],'current':restyle['new_scope_sha256'],'narrow_presentation_addendum':H['/home/sgusev/work/minlp-campaign/scip-baseline-transition/baseline-report-fidelity/scope-prose-restyling-addendum.json']}
 else:
  a=text.index(v['start_anchor']);z=text.index(v['end_anchor_exclusive'],a);fragment=text[a:z].encode();assert hashlib.sha256(fragment).hexdigest()==v['sha256'] and len(fragment)==v['bytes'];fragments[name]={'prior':v['sha256'],'current':v['sha256']}
prose=['PROTOCOL.md','report/README.md','report/chapters/introduction.tex','report/chapters/baselines.tex','report/chapters/baseline-correctness.tex']
for p in prose:rd(p)
protocol=rd('PROTOCOL.md').decode();prior=subprocess.check_output(['git','show',PARENT+':PROTOCOL.md'],cwd=W).decode()
assert protocol.split('## 2. Baselines',1)[0]==prior.split('## 2. Baselines',1)[0]
assert protocol.split('## 3. Feature lifecycle',1)[1]==prior.split('## 3. Feature lifecycle',1)[1]
assert source in protocol and 'No corrected SCIP baseline tag or freeze is asserted here.' in protocol
# Existing reviewers own process correctness and publication bodies. Bind their saved output only.
copy=js(str(E/'copy-publication-check-820.json'));assert copy['verdict'].startswith('PASS')
trans=js(B/'recovery/transport-validation.json');pres=js(B/'recovery/preservation.json');run=js(B/'recovery/original-run.json');copied=js(B/'recovery/original-file-copy-receipt.json')
assert str(trans['original_measurement_run_id'])==str(pres['original_measurement_run_id'])==str(copied['original_run_id'])=='40644002760'
assert trans['recovery_workflow_run_id']==pres['recovery_admin_workflow_run_id']==40655812264
assert trans['new_measurement_or_control_slot'] is False and pres['new_measurements_or_control_slots']==0 and copied['benchmark_invoked'] is copied['originals_or_cache_written'] is False
assert run==trans['original_run_metadata']==copied['original_run_metadata']
assert run['solver']=='discopt' and run['set']=='full' and run['workers']==24 and run['cpus'] is None and run['time_limit']==60 and run['memory_mb']==16000
assert run['arms']['base']['sha']==run['arms']['cand']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['base']['opts']==run['arms']['cand']['opts']=={}
assert run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert pres['original_solver_step_conclusion']=='success' and 'upload only' in pres['original_workflow_conclusion']
assert pres['global_hold_unchanged'] is trans['global_hold_unchanged'] is True
# Final index coverage is now bound independently of the earlier copy review's pending snapshot.
index_records=0
for directory in ['source-15634418','source-82044840']:
 base=Path('report/data/scip-baseline-transition')/directory;index=js(base/'evidence-index.json')
 for path,h in index['sha256'].items():assert hashlib.sha256(rd(base/path)).hexdigest()==h,(directory,path)
 actual={str(p.relative_to(W/base)) for p in (W/base).rglob('*') if p.is_file() and p.name!='evidence-index.json'}
 assert actual==set(index['sha256']),(directory,actual-set(index['sha256']))
 index_records+=len(index['sha256'])
assert index_records==114
fidelity_base=Path('report/data/scip-baseline-transition/baseline-method-fidelity');fi=js(fidelity_base/'evidence-index.json')
for path,h in fi['sha256'].items():assert hashlib.sha256(rd(fidelity_base/path)).hexdigest()==h
assert hashlib.sha256(rd(fidelity_base/'scope-prose-restyling-addendum.json')).hexdigest()=='ac802bae17dbc36ebce3f236f0dcf52a6c1576c0fbdc2c32981d6026c28c01b4'
# Bind the prior normative-policy review and its narrow final-status carry; do not repeat it.
proto_rebind=js(B/'protocol-status-rebind.json')
assert H[str(B/'protocol-status-rebind.json')]=='ce2a4b09a4f5d98d78c012df215feb926a8e89384ebef6628aac4cbbb9a73e57'
assert proto_rebind['new_protocol_sha256']==H['PROTOCOL.md']=='86070b83c5bcc6ed7b5eca01445ae841bf09d2d7aed2c7e7380c20dc4012e69c'
assert proto_rebind['prior_process_receipt']['sha256']=='0181720ca63d839380ad684b06e6c5534d58beae0715495b284fb351a9df8d21'
assert rd(B/'PROTOCOL-reviewed-86070b83.md')==rd('PROTOCOL.md')
oldproto=Path('report/data/scip-baseline-transition/source-15634418/PROTOCOL-reviewed-cc1a9762.md')
assert hashlib.sha256(rd(oldproto)).hexdigest()==proto_rebind['old_protocol_sha256']=='cc1a9762d8c35fa151582d1037baed7de155b54b7a7eba1c0d33337603d85933'
provenance=js(oldproto.parent/'protocol-text-provenance.json');assert 'reconstructed' in provenance['role'] and 'does not claim preservation of original file timestamps' in provenance['role']
# Preserve old measurements, judgments, sources and document membership byte for byte.
def prior_bytes(p):return subprocess.check_output(['git','show',PARENT+':'+p],cwd=W)
def unchanged(p):assert rd(p)==prior_bytes(p),p
for p in ['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json','report/data/campaign-execution/topic-map.json','report/features/generated/decision-impact.tex','report/heuristics.tex','report/heuristics.pdf']:unchanged(p)
m=js('report/data/campaign-decisions/measured-decisions.json');assert len(m)==31
import csv,io,collections
ledger=list(csv.DictReader(io.StringIO(rd('report/decisions.csv').decode())));assert len(ledger)==37
oldfiles=subprocess.check_output(['git','ls-tree','-r','--name-only',PARENT,'report/data'],cwd=W,text=True).splitlines()
root_files=sorted({x['root_receipt'] for x in m if 'root_receipt' in x}|{p for p in oldfiles if p.endswith('decision-root-independent.json') or p.endswith('root-decision.json')})
for p in root_files:unchanged(p)
for p in oldfiles:
 if p.startswith('report/data/scip-baseline-transition/status-8d82/') or p.startswith('report/data/supplementary-baseline-controls/'):unchanged(p)
sm=js('report/data/campaign-execution/current-source-chapters.json');osm=json.loads(prior_bytes('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==len(osm['features'])==43
for new,oldrecord in zip(sm['features'],osm['features']):
 assert {k:v for k,v in new.items() if k!='current_status'}=={k:v for k,v in oldrecord.items() if k!='current_status'}
 if new['solver']=='discopt':assert new==oldrecord
 else:assert 'historical a767' in new['current_status'] and 'pending' in new['current_status']
bodies=sorted({x[k] for x in sm['features'] if x['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for p in bodies:unchanged(p)
# Actual final source status does not imply actual tag, baseline result or frozen epoch.
status=js(B/'transition-status.json');assert status['approved_source']==sm['approved_corrected_scip_source']==source and status['production_reviewed_source']==basis
assert status['source_approved'] is status['source_branches_published'] is True
assert status['baseline_tag_peeled']==old and status['baseline_tag_moved'] is status['solver_main_or_pr_merged'] is status['new_freeze'] is False
assert status['old_to_fixed_comparison_result'] is status['new_self_comparison_result'] is None
assert status['historical_main_recommendations']==30 and status['historical_scip_recommendations']==15 and status['historical_scip_on']==8 and status['historical_scip_off']==7
assert status['all_scip_rebase_requalify']==20 and status['historical_scip_full_reruns']==15 and status['scip_first_decisions']==5 and status['whole_experiment_exemptions']==0
assert status['remaining_benchmark_plan']=={'total':31,'first_decisions':11,'scip_repeats':15,'mandatory_baseline_validation':2,'remaining_controls':3}
assert status['global_feature_hold'] is True
control=status['control1'];assert control['measurement_run']==40644002760 and control['administrative_recovery_run']==40655812264 and control['new_measurement_from_recovery'] is False and control['controls_remaining']==3 and control['control_or_aggregate_final_judgment'] is None
assert 'complete' in control['full_raw_base_identity_audit'] and 'not incorporated' in control['full_raw_base_identity_audit'] and 'status only' in control['assigned_audit']['role'].lower()
wf=js('report/data/campaign-execution/workflow-status.json');owf=json.loads(prior_bytes('report/data/campaign-execution/workflow-status.json'))
assert wf['supplementary_baseline_controls']['historical_original_plan']==owf['supplementary_baseline_controls']['historical_original_plan']
cd=wf['supplementary_baseline_controls']['current_disposition'];assert cd['discopt_1']==control and cd['logical_slots']==4 and cd['remaining_logical_slots']==3 and cd['global_hold_release'] is False
assert cd['other_slots_held']==['discopt-2','scip-1','scip-2'] and '82044840 is approved and published' in cd['future_scip_origin'] and 'actual cache origin remain pending' in cd['future_scip_origin']
assert wf['approved_corrected_scip_source']==source and wf['corrected_source_production_review_basis']==basis and wf['corrected_source_branches_published'] is True and wf['corrected_baseline_tag_moved'] is wf['corrected_baseline_frozen'] is False and wf['global_feature_dispatch_hold'] is True
assert wf['remaining_benchmark_job_plan']==status['remaining_benchmark_plan']
for metadata in [sm,wf]:assert metadata['baseline_transition_status']==str(B/'transition-status.json') and metadata['baseline_transition_status_sha256']==H[str(B/'transition-status.json')]
# Bind only stable status fields of checkpoint metadata, not final PDF/build bookkeeping.
cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
keys=['approved_corrected_scip_source','corrected_source_production_review_basis','corrected_source_branches_published','corrected_baseline_tag_moved','corrected_baseline_frozen','baseline_transition_status','baseline_transition_status_sha256','remaining_benchmark_job_plan','baseline_source_approval_sha256','baseline_source_publication_sha256','baseline_method_fidelity_sha256','baseline_scope_prose_addendum_sha256','protocol_current_status_rebind_sha256','protocol_process_review_sha256','baseline_source_evidence_hashes_checked','supplementary_controls_executed_in_this_checkpoint','supplementary_controls_running_in_this_checkpoint','supplementary_controls_completed_in_this_checkpoint','supplementary_controls_current_state']
selected_cv={k:cv[k] for k in keys}
assert cv['approved_corrected_scip_source']==source and cv['corrected_source_production_review_basis']==basis and cv['corrected_source_branches_published'] is True and cv['corrected_baseline_tag_moved'] is cv['corrected_baseline_frozen'] is False
assert cv['baseline_source_evidence_hashes_checked']==114 and cv['supplementary_controls_executed_in_this_checkpoint']==cv['supplementary_controls_completed_in_this_checkpoint']==1 and cv['supplementary_controls_running_in_this_checkpoint']==0
assert cv['baseline_transition_status_sha256']==H[str(B/'transition-status.json')] and cv['baseline_source_approval_sha256']==expected['root-source-approval.json'] and cv['baseline_source_publication_sha256']==expected['source-publication.json']
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['total_ledger_rows']==37
out={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'comparison_commit':PARENT,'scope':'Final source/header, saved qualification/impact/publication/recovery, index/status consistency and history preservation. No source/kernel or production-equivalence verification, mathematical reproof, test/solve, raw/data-statistic replay, runtime review or remote action. PDF/build bookkeeping and concurrent declarations/artifacts outside scope.','approved_source':source,'production_reviewed_basis':basis,'source_approval_sha256':expected['root-source-approval.json'],'qualification_sha256':expected['qualification.json'],'unified_impact_sha256':expected['final-impact-rebind.json'],'actual_source_publication_sha256':expected['source-publication.json'],'source_approved_published_not_baseline_tag_or_result':True,'actual_baseline_tag_still':old,'comparison_self_and_freeze_pending':True,'source_packet_indexed_records':114,'fidelity_packet_indexed_records':len(fi['sha256']),'approved_method_fragments_and_scope_restyling':fragments,'protocol_status_rebind_sha256':H[str(B/'protocol-status-rebind.json')],'protocol_prior_review_scope_retained':True,'historical_conservation':{'master_records':31,'ledger_rows':37,'copied_root_files':len(root_files),'main_method_bodies':65,'archive':True,'generated_impact':True,'old_status_and_control_packets':True,'all_bytes_unchanged':True},'source_map_candidate_PR_content_bindings_unchanged':True,'workload_plan_not_dispatch_authority':status['remaining_benchmark_plan'],'historical_scip_scope':{'features':15,'on':8,'off':7,'rebases_requalifications':20,'repeats':15,'first_decisions':5,'exemptions':0},'control_preservation':{'measurement_run':40644002760,'administrative_recovery':40655812264,'extra_measurements_or_slots':0,'assigned_audit_complete_status_only':True,'numerical_result_and_judgment_not_integrated':True,'remaining_slots':3,'global_hold_released':False},'publication_copy_peer_sha256':H[str(E/'copy-publication-check-820.json')],'earlier_copy_index_refresh_pending_items_resolved':True,'selected_checkpoint_status_fields':selected_cv,'selected_checkpoint_status_fields_sha256':hashlib.sha256(json.dumps(selected_cv,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'pdf_and_final_hash_bookkeeping_excluded':True,'resolved_current_metadata_item':'future_scip_origin now states approved/published820; only new self run/cache origin remain pending. Historical plan unchanged.','input_sha256':H,'findings':[]}
(E/'final-source-report-review-820.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: final820 records/status/index114; old31/37/26roots/65bodies/archive preserved; no new baseline/control numerical result implied.')
