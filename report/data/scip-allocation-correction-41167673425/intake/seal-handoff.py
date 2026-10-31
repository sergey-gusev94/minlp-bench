"""New standard-library acyclic handoff sealer. Writes only inside this output root."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
O=Path(__file__).resolve().parent
EXCLUDED={'output-manifest.json','SEAL.json'}
def h(b):return hashlib.sha256(b).hexdigest()
def rd(n):return json.loads((O/n).read_text())
def put(n,v):(O/n).write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
assert rd('tables/handoff-validation.json')['status']=='PASS'
assert not rd('authentication/result.json')['failed']
assert not rd('tables/result.json')['failures']
assert not rd('tables/binding-result.json')['failures']
assert all(x['pass'] for x in rd('authentication/context-checks.json'))
flags={'official_DATA_accepted':False,'actual_report_integration_reviewed':False,'baseline_transition_approved':False,'both_feature_holds':True,'no_new_native_runs':True}
put('ready.json',{'schema':1,'status':'READY_PRELIMINARY_UNACCEPTED_PRIVATE_DATA_INTAKE','run':41167673425,'base':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','candidate':'b4a481d944097755c652877421d4d40ba043f3fa','harness':'255831890a6a446257916e8f9e2df039976a9456',**flags,'ready_for_separate_report_proposal':True,'ready_for_two_official_NEW_run_DATA_reviews':True,'official_NEW_run_DATA_reviews_in_this_task':0,'new_SOURCE_vote':False,'underlying_evidence_has_declared_limits':True,'report_proposal_applied':False,'new_native_runs':0,'new_BASE_runs':0,'remote_actions':0,'children':0,'PR_writes':0,'merges':0,'tag_default_ref_ledger_moves':0,'report':'REPORT.md','brief':'BRIEF.md','rendered_report':'REPORT.html','complete_pairs':'tables/pairs.jsonl','complete_csv':'tables/complete.csv','exception_register':'tables/exception-register.json','validation':'tables/handoff-validation.json','validation_sha256':h((O/'tables/handoff-validation.json').read_bytes()),'J_immutable':True,'protected_originals_exact_and_UNSTAGED':476,'source_ready_meaning_retained':True,'historical_missing_fixture_binary_limitation_retained':True,'server_binary_identity_proven':False,'current_point_feasibility_proven':False,'performance_causality_proven':False,'next_steps':['ROOT prepares a separately scoped actual report proposal from these sealed bytes.','Obtain two official independent DATA reviews of the NEW run and affected contracts; transfer no old vote.','Keep correctness qualification, performance observation, transition proposal and exact user authorization separate.','No transition or subsequent fixed-source self/freeze/feature work is released by this packet.'],'stop':'Sealed private handoff; no further action in this task.'})
entries=[]
for p in sorted(O.rglob('*')):
 if not p.is_file():continue
 n=str(p.relative_to(O))
 if n in EXCLUDED:continue
 assert not p.is_symlink(),str(p)
 b=p.read_bytes();entries.append({'path':n,'bytes':len(b),'sha256':h(b)})
put('output-manifest.json',{'schema':1,'scope':'Complete private preliminary intake output closure; only output-manifest.json and SEAL.json excluded as acyclic controls. Native build captures are not copied; existing local-only hashes/limits remain in input source manifests.','files':entries,'excluded_controls':sorted(EXCLUDED),'all_outputs_only':str(O)})
seal={'schema':1,'status':'SEALED_PRELIMINARY_DATA_UNACCEPTED','recorded_utc':datetime.now(timezone.utc).isoformat(),'run':41167673425,'manifest':'output-manifest.json','manifest_sha256':h((O/'output-manifest.json').read_bytes()),'manifest_members':len(entries),'ready_sha256':h((O/'ready.json').read_bytes()),'report_sha256':h((O/'REPORT.md').read_bytes()),'brief_sha256':h((O/'BRIEF.md').read_bytes()),'source_J_seal_sha256':'bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa','self_controls':sorted(EXCLUDED),'acyclic':True,**flags}
put('SEAL.json',seal)
# Verify every sealed member and exact closure before handing back. No post-seal file writes.
assert {str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()}=={x['path'] for x in entries}|EXCLUDED
for x in entries:
 b=(O/x['path']).read_bytes();assert len(b)==x['bytes'] and h(b)==x['sha256'],x['path']
assert rd('SEAL.json')['manifest_sha256']==h((O/'output-manifest.json').read_bytes())
print(json.dumps({'status':seal['status'],'members':len(entries),'manifest_sha256':seal['manifest_sha256'],'SEAL_sha256':h((O/'SEAL.json').read_bytes()),'total_manifest_bytes':sum(x['bytes'] for x in entries),'all_manifest_members_verified':True,**flags},indent=2))
