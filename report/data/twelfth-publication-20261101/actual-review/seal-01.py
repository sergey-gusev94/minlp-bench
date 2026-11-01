from reader import *
sealed=False
try:
 custody=js(R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/CUSTODY.json');original_manifests={}
 for row in custody['verified_manifests']:
  n=manifest(row['manifest']['path']);assert n==row['members_verified'];original_manifests[row['manifest']['path']]=n
 app=js(F/'ROOT-legacy-layer-consumer-repair-20261101/APPLICATION-twelfth-after-consumer-repair.json')
 protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']
 for rel,row in {**app['files'],**app['creates']}.items():
  assert rel not in protected;guard(R/rel)
  for key in ['before','after']:
   ref=row[key]
   if ref:
    p=Path(ref['path']);assert not any(q.is_symlink() for q in [p,*p.parents]),str(p);bind(ref)
  assert sha(read(R/rel))==row['after']['sha256']
 for p in (R/'report/tools').glob('*.py'):
  if p.name in ['measured_extension.py','source_history.py','check_topic_report.py']:read(p)
 # Entry was the first saved protection guard, after read-only discovery. Compare exact local state, without claiming unchanged shared refs.
 entry=js(O/'v3-R-entry-status.json')
 head=run('terminal-R-head',['git','rev-parse','HEAD']).stdout.decode().strip()
 status=run('terminal-R-status',['git','status','--porcelain=v1','--untracked-files=all']).stdout.decode()
 index=run('terminal-R-staged',['git','diff','--cached','--name-only','-z']).stdout.decode()
 assert head==entry['HEAD'] and status==entry['status'] and index==entry['staged']==''
 staged=set(index.split('\0'));assert len(protected)==476
 for rel,h in protected.items():assert sha(read(R/rel))==h and rel not in staged
 hh=run('terminal-H-head',['git','rev-parse','HEAD'],H).stdout.decode().strip();hs=run('terminal-H-status',['git','status','--porcelain=v1','--untracked-files=all'],H).stdout
 assert hh=='255831890a6a446257916e8f9e2df039976a9456' and not hs
 assert sha(read(R/'report/main.pdf'))=='77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2'
 put('terminal-results.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'R_HEAD':head,'R_local_HEAD_status_index_unchanged':True,'all476_originals_exact_unstaged':True,'H_clean_HEAD':hh,'all_inherited_GIT_variables_removed':True,'GIT_OPTIONAL_LOCKS':'0 explicitly set after inherited GIT removal','no_global_shared_ref_unchanged_claim':True,'canonical_destination_source_ancestor_symlinks_absent':True,'canonical_and_protected_paths_disjoint':True,'original_manifest_members_verified':original_manifests})
 finish('seal-01')
 all_inputs={};observations={}
 for logfile in sorted(O.glob('*-inputs.json')):
  for name,desc in json.loads(logfile.read_bytes()).items():
   p=Path(name)
   if p.is_relative_to(O):continue
   if name in all_inputs:assert all_inputs[name]==desc,('different observed input versions',name)
   all_inputs[name]=desc;observations.setdefault(name,[]).append(logfile.name)
 # Rehash every external input at terminal closure; retained programs are read as bytes, never imported/executed.
 drift=[]
 for name,desc in all_inputs.items():
  b=Path(name).read_bytes()
  if sha(b)!=desc['sha256'] or len(b)!=desc['bytes']:drift.append(name)
 put('input-stability-results.json',{'external_inputs_rehashed':len(all_inputs),'drift':drift,'method':'fresh standard-library byte hashing; no saved programs executed'})
 assert not drift
 put('INPUT-MANIFEST.json',{'schema':1,'scope':'Every external byte input recorded by fresh review readers; command-backed Git/loader/PDF observations are separately exhaustively retained under commands. Initial discovery probes are described in attempts.json.','files':all_inputs,'observation_logs':observations,'all_rehashed_at_closure':True})
 failures=sorted(p.name for p in O.glob('*failure.json'));assert len(failures)==7
 def local(n):
  p=O/n;b=p.read_bytes();return {'path':n,'bytes':len(b),'sha256':sha(b)}
 proofnames=['audit-results.json','s5-source-results.json','pdf-proof-results.json','provenance-results.json','preclose-02-results.json','terminal-results.json','input-stability-results.json','attempts.json','INPUT-MANIFEST.json','scoped-layout-note.json']
 receipt={'schema':1,'completed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'one actual installed twelfth metadata/current-advice/source/layout/link review','verdict':'PASS','unconditional':True,'complete_assigned_scope':True,'findings':[],'objections':[],'R':str(R),'R_access':'READ ONLY','R_HEAD':head,'H_clean_HEAD':hh,'all476_originals_exact_unstaged':True,'writes_only':str(O),'review_artifacts_private_until_parent_scoped_capture':True,'counts':[81,94,51,2],'actual_SOURCE_sha256':'7182fbbdaa069ba53d48337faf8b38701b6c6d596297e88979ae9a35bc779bdb','retained_caller_sha256':'0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58','installed_replacements':5,'installed_canonical_creates':54,'owned_paths':71,'new_owned_paths_absent_HEAD':62,'fresh_loader':'actual installed measured_extension.load_campaign with absolute R/report, no overrides; complete projection exact parent; both successful executions retained','actual_preview_pages':14,'advice_pages_read_and_viewed':[13,14],'additional_private_bridge_table_layout_pages_read_and_viewed':[1,2,3,4,5],'unchanged_scientific_and_main_coverage':'reused exact original12page science and earlier2175page main coverage; no new whole SOURCE/DATA/admin/math/scientific review','historical_main':{'pages':2175,'sha256':'77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2','current_twelfth_source_match_claim':False,'final_full_main_build_required_in_this_review':False,'final_full_main_review_deferred_by_user_until_separate_forest_energy_update':True},'SOURCE_original_complete_votes':['REQUEST_CHANGES','REQUEST_CHANGES'],'SOURCE_precise_caller_application_closures':['PASS_AFFECTED_ONLY','PASS_AFFECTED_ONLY'],'SOURCE_ROOT_explicit_identical_A_B_mapping_preserved':True,'no_narrow_closure_replaces_full_B':True,'DATA_original_complete_votes':['REQUEST_CHANGES','REQUEST_CHANGES'],'DATA_precise_cache_key_closures':['PASS_AFFECTED_ONLY','PASS_AFFECTED_ONLY'],'DATA_acceptance_UTC':'2026-11-01T11:33:03.298137+00:00','review_times_models_and_flags':'exact fields bound in provenance-results.json; none rewritten or expanded','adverse_quality_cases':102,'SCIP_PARSE':2,'local_cache_digest':'e8e8b327e3606675','physical_cache_attestation':False,'scientific_judgment':'OFF','override':False,'losses_explained':False,'finish_change':False,'whole_report_check':'actual inherited FAIL on unchanged7duplicate-label groups; retained failed receipt; no broad workflow rerun or waiver','other_inherited_limits':['old paragraph anchor','missing first-success grid receipt','lost failed synthetic fixture inventory','old stale build','physical runtime/native/raw/missing/clock/noise/retention limitations'],'parent_admin_incidents':'original retained parent12byte placeholder write/recovery/unlink, PR23 link-call timing, Potts readback and fresh-reader incidents bound under parent output; no strict parent permission-compliance claim','later13_14':'pending and outside scope','failed_fresh_reader_attempts':failures,'all_failed_attempts_retained':True,'external_inputs_rehashed':len(all_inputs),'external_input_drift':[],'proofs':{n:local(n) for n in proofnames},'cleanup':{'performed':False,'deleted_paths':[],'freed_bytes':0},'prohibited_actions_performed':[],'children':0,'network':False,'PR_or_watch_actions':False,'saved_parent_ROOT_scientific_test_workflows_executed':False,'permitted_executions':['fresh standard-library readers','actual installed loader','LaTeX/PDF inspection and scoped private layout build'],'global_shared_refs_unchanged_claim':False,'recovery':'All exact parent pre/postimages and twelfth-application-01 journal remain. This reviewer changed no shared bytes. Keep this complete directory, including failures, logs and renders; restore nothing and run no retained workflow.','cycle_free_seal_design':'output manifest covers all retained payloads including receipt and input manifest, excludes itself and terminal SEAL; terminal SEAL binds output manifest and key payloads; no artifact hashes itself.'}
 put('receipt.json',receipt)
 payload={}
 for p in sorted(O.rglob('*')):
  if p.is_file():
   assert not p.is_symlink();rel=p.relative_to(O).as_posix();assert rel not in ['MANIFEST.json','SEAL.json'];bb=p.read_bytes();payload[rel]={'bytes':len(bb),'sha256':sha(bb)}
 put('MANIFEST.json',{'schema':1,'root':str(O),'status':'SEALED_COMPLETE_ASSIGNED_SCOPE_PASS','files':payload,'exhaustive_payload_count':len(payload),'excluded_terminal_records':['MANIFEST.json','SEAL.json'],'cycle_free':True})
 # Validate exhaustive manifest before writing the final terminal artifact.
 assert set(payload)=={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json']}
 for name,desc in payload.items():assert sha((O/name).read_bytes())==desc['sha256']
 put('SEAL.json',{'schema':1,'status':'SEALED','verdict':'PASS','unconditional':True,'complete_assigned_scope':True,'findings':[],'objections':[],'sealed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bindings':{n:local(n) for n in ['MANIFEST.json','review.md','receipt.json','INPUT-MANIFEST.json']},'cycle_free':True,'terminal':'STOP SEALED; no further work or writes; private until parent chooses scoped publication capture'})
 sealed=True
 print(json.dumps({'status':'SEALED','verdict':'PASS','complete_assigned_scope':True,'payload_files':len(payload),'external_inputs':len(all_inputs),'manifest_sha256':sha((O/'MANIFEST.json').read_bytes()),'seal_sha256':sha((O/'SEAL.json').read_bytes())}))
except Exception as e:
 if not sealed:
  put('seal-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});finish('seal-01-failure')
 raise
