"""Seal this bounded audit; no solver or saved program imports."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=B/'jc01-repair-root-predispatch/independent'
P=B/'native-pilots/discopt-jc01-fallback-result-repair'
def metadata(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
audit=json.loads((O/'audit-results.json').read_text())
assert not audit['failures']
inventory=json.loads((O/'input-inventory.json').read_text())
extra=[Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),B/'jc01-fallback-result-repair-release/task.txt',B/'jc01-fallback-result-repair-release/ROOT-release.json',B/'jc01-root-dispatch-preflight/independent/receipt.json',B/'jc01-root-dispatch-preflight/root/ROOT-local-verification.json',B/'jc01-root-dispatch-preflight/root/workflow-inputs.json',Path('/home/sgusev/minlp-bench-data/minlplib/nl/stockcycle.nl')]
for p in extra:inventory[str(p)]=metadata(p)
native=json.loads((P/'native-final.json').read_text())
assert inventory[str(extra[-1])]['sha256']==native['source']['sha256']
(O/'input-inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
receipt={
 'schema':1,'reviewer':'/root/jc01_repair_predispatch_preflight','role':'Independent bounded ROOT pre-dispatch audit','verdict':'PASS','required_findings':[],
 'readiness_only':True,'new_whole_SOURCE_vote':False,'DATA_vote':False,'speed_or_causality_claim':False,'ROOT_owns_source_judgment_release_and_queue':True,
 'source':{'head':'ef302b5661f42f420ff1c9c74d3448ab164ecce5','base':'8740242d1688072bd9b444cc106a5b2370ccad86','branch':'feat/reciprocal-resource-certificate','PR':'https://github.com/sergey-gusev94/discopt-dev/pull/29','option':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','default':'OFF','cohort':['stockcycle']},
 'packet':{name:metadata(P/name)for name in ['ready.json','CONTENT.json','source.json','SEAL.json','qualification.json','native-final.json','publication.json','restoration.json']},
 'gates':{'complete_current_and_original_manifest_custody':'PASS','both_complete_NEW_independent_full_scope_unconditional_identical_bytes_reviews':'PASS','includes_gpt_6_1_sol':'A receipt explicitly records inherited gpt-6.1-sol/settings without overrides; session declaration, not signed attestation','source_bug_repair_within_existing_method':'PASS bounded pre-dispatch assessment; ROOT retains source judgment','final_focused':'228 passed, 7 skipped, 7 warnings','final_smoke':'4051 passed, 50 skipped, 111 warnings','final_adversarial':'19 passed, 5 warnings','all_failures_skips_warnings_preserved':True,'native_activations':2,'original_coordinates_each':480,'original_native_rows_each':97,'native_DAG_nodes_each':1164,'independently_recomputed_dual_inequalities':432,'actual_final_nonbinding_OFF_default_controls':12,'controls_baseline_first_and_six_fields_equal':True,'native_build_inputs_identical':140,'runtime_package_Git_matches':412,'installed_baseline_Python_Git_matches':377,'published_original_Git_inputs':464,'old_dependency_entries':1210,'clean_original_checkout':'90d0dd45e64262ca1977cc7a8eaf3004b34b5200','extension_sha256':'8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224','live_PR_OPEN_unmerged_exact_head_base_main_body':True,'hosted_Actions_disabled_checks_absent':True,'captured_other_solver_refs_tags_unchanged':True,'protected476_exact_UNSTAGED':True,'R_current_staged_paths':3350,'permanent_R_HEAD_PDF_index_freeze_required':False},
 'proposed_workflow':{'harness_main':'255831890a6a446257916e8f9e2df039976a9456','solver':'discopt','candidate':'ef302b5661f42f420ff1c9c74d3448ab164ecce5','source_branch':'feat/reciprocal-resource-certificate','base':'baseline','expected_base_SHA':'8740242d1688072bd9b444cc106a5b2370ccad86','set':'full','instances':1609,'time_limit':60,'workers':24,'cpus':'','memory_mb':16000,'shift':1,'base_opts':'','cand_opts':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','fresh_base':False,'expected_BASE_origin':40616068911,'actual_cache_identity':'PENDING_ACTUAL_REPEAT_ARTIFACTS; no prospective assertion of actual reuse'},
 'historical_limits':{'41125218340':'PRELIMINARY_UNACCEPTED on bd only; preliminary OFF unchanged; no DATA vote','Rb12':'Both terminal FAIL coverage, no approval and no repair authority','theory_authority':'Published b883/b4ca plus separate existing-feature repair release','affine_normalization':'DEFERRED; no diagnostic quota renewal or repair','known_ordinary_baseline_cancellation':'Exact4000 versus ordinary-certified5000 adverse history retained, not a certificate PASS or corpus exemption'},
 'independence':{'children':0,'source_edits':False,'shared_R_harness_index_writes':False,'SCIP_mutable_state_inspected':False,'other_task_polling':False,'tests_native_solver_build_execution':False,'saved_program_scientific_checker_producer_calculator_recovery_execution_import':False,'actions':'New stdlib metadata/hash/rational arithmetic, read-only Git and read-only gh API; own private output only','dispatch_watch_PR_write_merge_default_tag_baseline_mutation':False},
 'limits':['Bounded dispatch preconditions only; no new whole-source vote.','Finite authenticated local evidence, no global correctness/corpus reach/speed/DATA/integration/default/merge claim.','Actual repeat runtime, cache origin/profile/source/build/raw/CSV identities require artifact review.','Authenticated native artifact reuse, no fresh independent transitive-runtime rebuild.','Native/owner calls remain indivisible, no hard preemption or universal RSS theorem.','No reconstructed missing fields, server activation or per-instance causal explanation from old data.'],
 'checks':{'passed':len(audit['checks']),'failed':0,'distinct_inventoried_inputs':len(inventory),'current_raw_NL_identity_matches':True},
 'Report':metadata(O/'Report.md'),'evidence':{name:metadata(O/name)for name in ['audit.py','audit-results.json','input-inventory.json','live-readback.json']},'completed_utc':datetime.now(timezone.utc).isoformat()
}
(O/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
files=[{'path':str(p.relative_to(O)),**metadata(p)}for p in sorted(O.rglob('*'))if p.is_file()and p.name!='output-manifest.json']
manifest={'schema':1,'scope':'Every authored file in this independent directory except this manifest; acyclic receipt/evidence graph.','excluded':['output-manifest.json'],'files':files}
(O/'output-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'verdict':'PASS','receipt':metadata(O/'receipt.json'),'manifest':metadata(O/'output-manifest.json'),'outputs':len(files),'checks':len(audit['checks']),'inputs':len(inventory)},indent=2))
