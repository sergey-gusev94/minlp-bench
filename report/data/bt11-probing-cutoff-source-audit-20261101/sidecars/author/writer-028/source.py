import sys,os,json,pathlib,hashlib,datetime,traceback
out=pathlib.Path.cwd(); log=out/'writer-028'; log.mkdir()
def create(path,text):
 with (out/path).open('x',encoding='utf-8') as f: f.write(text)
create('writer-028/source.py',SOURCE)
create('writer-028/version.json',json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2))
create('writer-028/input.json',json.dumps({'task':'TASK.md','required_receipts':['protected-before.json','protected-after.json','custody-final.json'],'seal_scope':'only complete own output inventory; no programs executed from retained files'},indent=2))
try:
 flags={k:False for k in ['ready_for_code','observer_ready','actual_report_integration_reviewed','performance_qualified','native_qualification','native_numeric_transfer_qualified','observer_or_native_implementation_authorized','optional_native_output_loss_accepted','actual_report_application','actual_report_publication','new_native_SOURCE_or_DATA_vote','new_math_vote','current_snapshot_acquired','payoff_established','solver_baseline_default_runtime_experiment_change']}
 before=json.loads((out/'protected-before.json').read_bytes()); after=json.loads((out/'protected-after.json').read_bytes())
 for r in [before,after]:
  assert r['protected_count']==476 and r['all_exact'] and not r['protected_staged'] and not r['H_status'] and r['H_head']=='255831890a6a446257916e8f9e2df039976a9456'
 custody=json.loads((out/'custody-final.json').read_bytes()); assert custody['status']=='PASS_BOUNDED_CUSTODY_ONLY'
 source=json.loads((out/'source-bindings.json').read_bytes()); assert len(source['files'])==18
 receipt={'status':'PRIVATE_BOUNDED_SOURCE_AUDIT_COMPLETE_STOP_SEALED_FOR_ROOT','production_disposition':'DEFER','classification':{'established':'Exact direct source control flow, owners/fields, stored-column/pricer predicate, affine economic conversions, cutoff policies and actual-row construction cases.','conditional':'Completion through named event/constraint/certificate/LPI/numeric/other transitive implementations; no universal rollback or native-state equivalence.','held':'Complete authentic pre-solve capture stream; numeric/adapter/anchor/export/output-policy/native-qualification/payoff and independent affected review.'},**flags,'attempts':{'fresh_reader_bodies':23,'fresh_writer_bodies':5,'failed_processes':1,'failure':'reader-002 logging wrapper, after successful body; raw process error retained; no waived source/native failure','bootstrap_task_commands':2,'source_objects':18,'extra_source_files':0,'children':0,'native_solver_build_test_calls':0,'retained_program_executions':0,'network_actions':0,'shared_production_source_writes':0,'report_PDF_actions':0,'checkout_ref_index_link_PR_actions':0,'runtime_baseline_default_experiment_dispatch_publication_actions':0,'poll_watch_sleep_external_messages':0},'historical_limits':'Accepted author/reviewer receipts and BT06/theory negative evidence reused only at original scope; no old checkers/scans rerun or historical retention exception waived.','displays':'Truncated administrative/index displays retained; complete material docs and focused source ranges read. See COST-LIMITS-RECOVERY.md.','remaining_held':'HELD-DEPENDENCIES.md','findings':'Findings.json; no accepted prose correction, no patch, no demonstrated native reproduction','cleanup':{'deleted_files':[],'net_freed_bytes':0,'all_unique_evidence_retained':True}}
 create('failures-refusals-limits.json',json.dumps(receipt,indent=2)+'\n')
 create('cost.json',json.dumps({'source_objects_hashed':18,'complete_source_bytes':sum(d['bytes'] for d in source['files']),'focused_range_entries':len(json.loads((out/'semantic-bindings.json').read_bytes())['exact_selected_ranges']),'native_timings':'not measured','native_memory':'not measured','qualified_avoided_solves':'unknown','net_benefit':'unknown','research_storage':'Exact logical bytes per file and payload total in MANIFEST.json; includes retained duplicate stdout/source copies. Manifest and terminal seal overhead excluded from that payload total.','cleanup_deleted_count':0,'actual_net_freed_bytes':0,'research_wall_CPU_peak_cost':'not measured as a complete experiment; individual command wall outputs appear only in original tool transcript','later_cost_policy':'COST-LIMITS-RECOVERY.md; all attempted epochs, anchor/replay, bit/history, failure/refusal and downstream native-state costs paid.'},indent=2)+'\n')
 create('recovery.json',json.dumps({'policy':'LOSSLESS_RETAIN_ALL_NO_CLEANUP','exact_inventory':'MANIFEST.json excludes only itself and seal.json; seal.json binds manifest and itself is terminal. Every payload has exact byte length and SHA256.','external_recovery':'input-bindings.json contains required external absolute paths/sizes/SHA256; source-bindings.json contains exact Git repository/revision/path/blob/size/SHA256.','local_source_recovery':'sources/<basename> and reader-005/<ordinal>/stdout.bin are complete authenticated DATA ONLY copies.','reader_recovery':'source.py, input.json, version.json, stdout/stderr/status and subprocess argv/bytes are retained. Initial task commands/bootstrap source reconstruction and reader-002 wrapper failure are explicitly labeled in COST-LIMITS-RECOVERY.md. No retained script is authorized to run.','files_deleted':[],'net_freed_bytes':0,'unique_evidence_removed':False},indent=2)+'\n')
 summary='SEALED: MANIFEST.json and seal.json; all readiness flags false; protection checks passed.\n'
 create('writer-028/stdout.txt',summary); create('writer-028/stderr.txt',''); create('writer-028/status.json',json.dumps({'exit_code':0,'scope':'private sealing only'}))
 files=[]
 for p in sorted(out.rglob('*')):
  if p.is_file():
   assert not p.is_symlink()
   data=p.read_bytes(); files.append({'path':str(p.relative_to(out)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
 assert not (out/'MANIFEST.json').exists() and not (out/'seal.json').exists()
 manifest={'schema':1,'status':'SEALED_PRIVATE_SOURCE_CONTRACT_PACKET','root':str(out),'revision':source['revision'],'task_sha256':'c9087e69b47ba10724634b21b790a4a895eecb756e5b1a2d1d1132c4391253d8','inventory_excludes':['MANIFEST.json','seal.json'],'payload_file_count':len(files),'payload_bytes':sum(d['bytes'] for d in files),'files':files,'all_retained_programs':'DATA ONLY','flags':flags}
 create('MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
 for d in files:
  data=(out/d['path']).read_bytes(); assert len(data)==d['bytes'] and hashlib.sha256(data).hexdigest()==d['sha256']
 data=(out/'MANIFEST.json').read_bytes()
 seal={'schema':1,'status':'STOP_SEALED_FOR_ROOT','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':{'path':'MANIFEST.json','bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()},'payload_file_count':len(files),'complete_inventory':True,'source_file_count':18,'protected_files_before_after_exact_unstaged':476,'H_clean_before_after_at':'255831890a6a446257916e8f9e2df039976a9456','classification':'Direct source contracts established; named transitive guarantees conditional; complete capture/numeric/native/performance gates held.','new_SOURCE_math_DATA_vote':False,**flags,'net_freed_bytes':0,'next_owner':'ROOT: independent affected source review and any later report/observer/code/experiment release.'}
 create('seal.json',json.dumps(seal,indent=2)+'\n')
 print(summary,end='')
except BaseException:
 err=traceback.format_exc()
 create('writer-028/failure-retained.txt',err)
 print(err,file=sys.stderr)
 raise
