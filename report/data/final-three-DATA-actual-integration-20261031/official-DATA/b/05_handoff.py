from pathlib import Path
import json,hashlib,datetime,os,struct
O=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
def load(p):return json.loads(p.read_text())
def h(p):return hashlib.sha256(os.readlink(p).encode() if p.is_symlink() else p.read_bytes()).hexdigest()
def save(n,d):
    with (O/n).open('x') as f:json.dump(d,f,indent=2,allow_nan=False);f.write('\n')
V=O/'data-v6';entry=load(O/'entry-custody.json');auth=load(O/'authentication.json');rec=load(V/'reconciliation.json');metrics=load(V/'metrics.json')
assert rec['raw_CSV_fields_verified']==22526 and rec['pairs']==1609 and rec['raw_arms']==3218 and rec['limit_supplement_rows_joined']==800
for name in ['01b_custody.stderr','02f_data.stderr','03b_authentication.stderr','04_tables.stderr']:assert (O/name).stat().st_size==0
assert 'All 22,526 raw-derived' in (O/'review.md').read_text()
assert not (O/'review.json').exists()
report={'schema':1,'reviewer':'independent official reviewer B','run':41167673425,'verdict':'PASS','DATA_verdict':'PASS','affected_report_accuracy_verdict':'PASS','unconditional':True,'full_scope':True,'scope':'Complete NEW-run DATA, frozen harness/reference/classification/arithmetic/custody, all adverse cases and affected published report accuracy. Existing scoped presentation approval reused.','required_findings':[],'conditions':[],'other_official_NEW_run_vote_read':False,'old_DATA_vote_transferred':False,'source_reapproval':False,'new_proof_or_whole_report_vote':False,'publication_head':entry['publication']['head'],'publication_receipt_sha256':entry['expected_hashes'][str(B/'four-family-correction-publication-20261031/remote-publication.json')],'root_gate_sha256':entry['publication']['gate_sha256'],'work_snapshot_sha256':entry['publication']['current_work_sha256'],'PDF_sha256':entry['publication']['PDF_sha256'],'frozen_PDF_subject':str(B/'four-family-correction-locator-delta-20261031/actual-report.pdf'),'PDF_pages':1930,'chapter_physical_pages':[1338,1431],'chapter_pages':94,'chapter_raw_text_sha256':h(O/'chapter-raw.txt'),'source_input_binding_sha256':'005222b141af7aaf9e4181dac336492e21263ba31024ccc8de7fd363de93c7a1','base':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','candidate':'b4a481d944097755c652877421d4d40ba043f3fa','bench_commit':'255831890a6a446257916e8f9e2df039976a9456','data_bindings':{str(p.relative_to(R)):h(p) for p in sorted((R/'report/data/scip-allocation-correction-41167673425/41167673425').iterdir()) if p.is_file()},'source_tar_sha256':auth['source_tar_sha256'],'BASE_ordered_lines_sha256':'4a03d611c4b21b86acc48695b6db24a9356b8ab090ceeec14893bca818b18abf','BASE_canonical_raw_objects_sha256':auth['base_canonical_objects_sha256'],'cache_key':auth['cache_key_reconstructed'],'physical_server_binary_lock_cache_or_runtime_data_hashes_authenticated':False,'complete_reconciliation':rec,'metrics':metrics,'full_quality_memberships':'data-v6/quality-memberships.json','all_800_quality_values':'data-v6/all-limit-quality.json','all_adverse_scalar_identities_and_values':'all-adverse-quality.md','all_gap_changes':'all-gap-changes.json','all_clock_rankings':'both-clock-rankings.json','all_exact_threshold_margins':'data-v6/all-pairs.json','all_boundary_lists':'data-v6/thresholds.json','wrong_error_kill_records':'data-v6/adverse-records.json','all_available_tails':'data-v6/all-tails.json','all_tail_differences':'diagnostic-differences.json','source_qualification_reused_not_repeated':True,'presentation_approval':{'path':'report/data/four-family-correction-actual-integration-20261031/actual-reviews/scip/receipt.json','receipt_sha256':'66f934b6d9368e3afd9ef3390d6ba4d2e45acbbe6bfb6a313bd7685b8d2dd7ac','manifest_sha256':'67a01d2de372c7f183072442aa8e174f00d63e59edc51302d9c09ef8c34c51bd','verified_members':445,'affected_pages':164,'all_chapter_pages_covered':94,'own_new_raster_views':0,'full_chapter_text_exact':True},'limitations':['Four historical wrong flags retained; current original points and complete wrong-case logs missing; no current-point waiver or exact cause.','Seven errors, five BASE and six CAND kills retained; partial tail coverage cannot establish warning absence.','Recipe, source and record identity do not certify physical server binaries, cache files, lock/build records or runtime model/reference hashes.','AB5 self and two controls concern the old source; cached BASE copies count once; no fixed-source self/noise/freeze or causal distribution.','Finite source qualification does not prove global allocator/solver correctness or which repaired path executed.','Historical overwritten fixture binaries remain missing, native-heavy captures local-only, completion-file placement exception retained.','Whole scientific book and unchanged proofs not re-reviewed; existing scoped visual approval reused.'],'recommendation':'Accept this as complete and accurate old-to-fixed observational DATA for ROOT consideration, preserving all adverse outcomes. No speed gain, causal diagnosis, global correctness or current feasibility waiver follows.','optional_feature_ON_OFF_vote':None,'exact_transition_vote':None,'baseline_transition_approved':False,'ROOT_outcome_judgment_supplied':False,'user_exact_authorization_required_later':True,'fixed_source_fresh_self_freeze_and_feature_requalification_remain_separate':True,'both_feature_comparison_holds_remain':True,'current_work_subject_counts_unchanged_by_this_DATA':{'families_integrated':42,'families_remaining':3,'first_admissions':7},'protected_exact_UNSTAGED':476,'children':0,'saved_programs_executed_or_imported':0,'native_runs_builds_solves':0,'Git_commands':0,'shared_mutations':0,'remote_server_status_experiment_actions':0,'watch_or_merge':False,'outputs_only':str(O),'review_sha256':h(O/'review.md'),'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
save('review.json',report)
# Verify frozen relevant inputs, permitting unrelated future ROOT updates outside this entry inventory.
inputs=load(O/'entry-inputs.json');changed=[]
for path,x in inputs.items():
    p=Path(path)
    if not (p.exists() or p.is_symlink()) or h(p)!=x['sha256']:changed.append(path)
assert changed==[],changed
controls=load(O/'historical-control-lineage.json')
for control in controls:
    for path,expected in control['input_hashes'].items():assert h(Path(path))==expected
prot=load(B/'preserved-worktree.json')['files'];assert len(prot)==476
for path,expected in prot.items():assert h(R/path)==expected,path
gitdir=Path((R/'.git').read_text().strip().split(': ',1)[1]);index=(gitdir/'index').read_bytes();assert index[:4]==b'DIRC'
version,count=struct.unpack('>II',index[4:12]);assert version in (2,3);at=12;entries={}
for _ in range(count):
    start=at;sha=index[at+40:at+60].hex();flags=struct.unpack('>H',index[at+60:at+62])[0];at+=62
    if flags&0x4000:at+=2
    end=index.index(0,at);entries[index[at:end].decode()]=sha;at=start+((end-start+1+7)//8)*8
untracked=0;tracked_modified=0
for path in prot:
    data=(R/path).read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert path not in entries or entries[path]!=blob
    if path not in entries:untracked+=1
    else:tracked_modified+=1
save('exit-custody.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'frozen_relevant_files_verified_unchanged':len(inputs),'changed_relevant_inputs':changed,'additional_historical_control_files_verified':sum(len(x['input_hashes']) for x in controls),'protected_exact_UNSTAGED':476,'protected_tracked_worktree_different_from_index':tracked_modified,'protected_untracked':untracked,'index_sha256':hashlib.sha256(index).hexdigest(),'index_changed_since_entry':hashlib.sha256(index).hexdigest()!=entry['index_sha256'],'global_report_freeze_imposed':False,'all_writes_confined_to':str(O),'no_Git_command_or_mutation':True})
# Acyclic closure: manifest hashes all payload files; receipt hashes manifest;
# seal hashes receipt and manifest. Only those three controls are excluded.
excluded={'output-manifest.json','receipt.json','SEAL.json'}
files=[]
for p in sorted(O.rglob('*')):
    if p.is_file() and str(p.relative_to(O)) not in excluded:files.append({'path':str(p.relative_to(O)),'bytes':p.stat().st_size,'sha256':h(p)})
save('output-manifest.json',{'schema':1,'scope':'All reviewer B authored payloads, original program versions, stdout/stderr, failed partial outputs and final outputs','acyclic':True,'exact_excluded_controls':sorted(excluded),'files':files})
save('receipt.json',{'schema':1,'reviewer':'independent official reviewer B','run':41167673425,'verdict':'PASS','DATA_verdict':'PASS','affected_report_accuracy_verdict':'PASS','full_scope':True,'unconditional':True,'required_findings':[],'conditions':[],'manifest_sha256':h(O/'output-manifest.json'),'manifest_members':len(files),'review_sha256':h(O/'review.md'),'review_json_sha256':h(O/'review.json'),'entry_custody_sha256':h(O/'entry-custody.json'),'exit_custody_sha256':h(O/'exit-custody.json'),'final_arithmetic_program':'02f_data.py','final_arithmetic_outputs':'data-v6/','final_authentication_program':'03b_authentication.py','optional_feature_vote':None,'exact_transition_vote':None,'both_feature_holds_remain':True,'no_watch_or_merge':True,'all_outputs_only':str(O)})
save('SEAL.json',{'schema':1,'status':'SEALED_OFFICIAL_DATA_AND_AFFECTED_REPORT_ACCURACY_PASS','reviewer':'B','run':41167673425,'full_scope':True,'unconditional':True,'manifest':'output-manifest.json','manifest_sha256':h(O/'output-manifest.json'),'receipt':'receipt.json','receipt_sha256':h(O/'receipt.json'),'manifest_members':len(files),'exact_self_controls':sorted(excluded),'acyclic':True,'no_transition_or_optional_feature_vote':True,'both_feature_holds_remain':True,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
for x in files:
    p=O/x['path'];assert p.stat().st_size==x['bytes'] and h(p)==x['sha256']
assert load(O/'SEAL.json')['receipt_sha256']==h(O/'receipt.json')
assert load(O/'receipt.json')['manifest_sha256']==h(O/'output-manifest.json')
assert {str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()}=={x['path'] for x in files}|excluded
