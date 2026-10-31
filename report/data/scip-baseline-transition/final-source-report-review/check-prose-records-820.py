#!/usr/bin/env python3
"""Narrow source/header/publication record binding; no source/test/raw replay."""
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
out={'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer':'/root/local_environment/decision16_check','scope':'Final source/header, saved qualification/impact/publication and recovery-role binding only. Metadata/history final binding remains a separate pending step. No production equivalence, source/kernel/proof, raw, test or operational execution review repeated.','comparison_commit':PARENT,'approved_source':source,'production_proof_basis':basis,'baseline_tag_still':old,'source_approval_and_publication_are_not_tag_self_freeze_or_dispatch':True,'prior_qualification_and_test_only_final_roles_distinguished':True,'approved_fragments_and_separate_scope_restyling_carry':fragments,'process_policy_sections_outside2_unchanged':True,'protocol_normative_review_owned_by_separate_peer':True,'publication_copy_review_sha256':H[str(E/'copy-publication-check-820.json')],'control_roles':{'original_measurement':40644002760,'admin_recovery':40655812264,'extra_observations':0,'new_decision_or_control_verdict_claimed':False},'metadata_and_current_audit_status_not_bound_by_this_partial_review':True,'input_sha256':H,'findings':[]}
(E/'prose-record-review-820.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: final prose and saved record binding; awaiting final metadata/history notice.')
