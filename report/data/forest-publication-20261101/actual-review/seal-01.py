from pathlib import Path
import os,sys,json,hashlib,datetime,subprocess,time
D=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(name,x):
 p=D/name
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
try:
 assert not (D/'SEAL.json').exists() and not (D/'MANIFEST.json').exists()
 start=now();env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
 commands=[]
 def git(repo,*args):
  argv=['git','-C',str(repo),*args]
  r=subprocess.run(argv,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  commands.append({'argv':argv,'exit_code':r.returncode,'stdout':r.stdout.decode(),'stderr':r.stderr.decode()})
  assert r.returncode==0
  return r.stdout
 inputs=json.loads((D/'INPUT_MANIFEST.json').read_text())['files']
 for path,info in inputs.items():
  p=Path(path);assert p.stat().st_size==info['bytes'] and sha(p)==info['sha256'],path
 preserved=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
 for rel,digest in preserved.items():assert sha(R/rel)==digest,rel
 assert len(preserved)==476
 assert git(H,'rev-parse','HEAD').decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
 assert git(H,'status','--porcelain=v1','--untracked-files=all')==b''
 assert git(R,'diff','--cached','--name-only','-z')==b''
 state=json.loads((D/'source-ownership.json').read_text())
 assert git(R,'rev-parse','HEAD').decode().strip()==state['R_HEAD']
 status=git(R,'status','--porcelain=v1','--untracked-files=all')
 assert status==(D/'commands/git-initial/stdout').read_bytes()
 assert json.loads((D/'commands/fresh-loader-04/receipt.json').read_text())['exit_code']==0
 write('final-guard.json',{'verified_UTC':now(),'external_inputs_rehashed':len(inputs),'all_476_originals_exact_and_unstaged':True,'H_clean':True,'H_HEAD':'255831890a6a446257916e8f9e2df039976a9456','R_HEAD':state['R_HEAD'],'R_status_equals_initial_local_observation':True,'R_index_empty':True,'removed_inherited_GIT_keys':sorted(k for k in os.environ if k.startswith('GIT_')),'GIT_OPTIONAL_LOCKS':'0','commands':commands,'claim_boundary':'Scoped local observations; no global shared-ref unchanged claim.'})
 write('receipt.json',{'schema':1,'verdict':'PASS','full_scope':True,'scope':'Complete assigned actual binary-count-forest accepted-evidence report integration review','reviewer':{'agent':'Codex','model':'gpt-6.1-sol','reasoning_effort':'ultra','runtime':'T3 Code Codex harness','children':0},'first_saved_command_UTC':datetime.datetime.fromtimestamp(json.loads((D/'commands/inventory/command.json').read_text())['start_ns']/1e9,datetime.timezone.utc).isoformat(),'start_timestamp_caveat':'Initial instruction reads preceded the first saved command timestamp; no conversation-start UTC is inferred.','completed_UTC':now(),'actual_integration_reviewed':True,'new_scientific_vote':False,'accepted_DATA_authority':'5d5eef546da0f6022bb407461299841f856289cfb9b56dc491416146a2edf536','report_application_authority':'6aea1838a878ee2bb633ce5d92d901d6f62f6b6bcba992eda472e664528b2c1d','proposal_manifest_sha256':'29003bfde04b52729f0717e5b86d57dc9e64804a4b16bed767e9a6a6e5444e4c','judgment':'OFF','numerical_ON_predicate':False,'override':False,'finish_gains':0,'finish_losses':0,'losses_explained':False,'scientific_authority_reused':True,'original_flags_and_clocks_unchanged':True,'canonical_admission':False,'canonical_13_14':'Pending; not adopted or applied','publication_candidate':True,'actual_PR_or_publication_action_by_reviewer':False,'full_main_build_performed':False,'historical_main_pdf_sha256':'77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2','preview_sha256':'c629184083c4d21fb1f78cd875275b4af993fd3ec46a0fa74fbdc0c684e7ad87','original_scientific_PDF_sha256':'dd693359102468fced4b2e3ff67ee507b974315c252996da4554d5afc11004bc','exact_initial_creates':37,'current_owned_paths':47,'active_tex_paths':922,'actual_loader_counts':{'matrix':81,'ledger':94,'sources':51,'baseline_events':2},'complete_loader_projection_equals_both_parent_results':True,'fresh_reader_failures_retained':5,'material_findings':[],'subject_objections':[],'inherited_objections':['seven duplicate-label groups remain whole-check FAIL','old paragraph-anchor discrepancy','missing grid receipt, lost fixture, forest linker stream and old protocol evidence','parent PR23 link timing deviation, recovered out-of-scope placeholder/unlink, failed readers and early Potts OPEN readback'],'deferred_authorized_gates':['canonical admission requires separate adoption','parent topic PR/publication/readback','final full-main batch build/review after energy'],'private_until_parent_capture':True,'shared_mutations':0,'network':0,'PR_actions':0,'solver_native_test_benchmark_experiment_default_baseline_actions':0,'saved_author_ROOT_program_execution_or_import':0,'cleanup':False,'deleted_paths':[],'freed_bytes':0,'review_path':'review.md','input_manifest':'INPUT_MANIFEST.json','attempts':'attempts.json','protection':'final-guard.json','stops_sealed':True})
 write('final-sealing-command.json',{'argv':[sys.executable,str(Path(__file__).resolve())],'cwd':str(D),'preseal_checks_started_UTC':start,'preseal_checks_completed_UTC':now(),'status':'All input and protection checks passed; create manifest then terminal seal.','terminal_protocol':'MANIFEST inventories every file except MANIFEST.json and SEAL.json; SEAL binds MANIFEST/review/receipt/input manifest and has no self-reference. No output is written after the seal.'})
 files={}
 for p in sorted(D.rglob('*')):
  assert not p.is_symlink(),p
  if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json']:
   files[str(p.relative_to(D))]={'sha256':sha(p),'bytes':p.stat().st_size,'mode':oct(p.stat().st_mode&0o777)}
 write('MANIFEST.json',{'schema':1,'root':str(D),'files':files,'excluded_terminal_files':['MANIFEST.json','SEAL.json'],'exclusion_reason':'Cycle-free terminal indexes. SEAL hashes MANIFEST; neither hashes itself.','payload_file_count':len(files),'payload_bytes':sum(x['bytes'] for x in files.values()),'exhaustive':True})
 # Verify exact complete output membership and every digest before the final seal.
 actual={str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()}
 assert actual==set(files)|{'MANIFEST.json'}
 for rel,info in files.items():assert sha(D/rel)==info['sha256'] and (D/rel).stat().st_size==info['bytes']
 terminal={'schema':1,'status':'SEALED_COMPLETE_ASSIGNED_SCOPE_PASS','sealed_UTC':now(),'verdict':'PASS','full_scope':True,'manifest_sha256':sha(D/'MANIFEST.json'),'review_sha256':sha(D/'review.md'),'receipt_sha256':sha(D/'receipt.json'),'input_manifest_sha256':sha(D/'INPUT_MANIFEST.json'),'payload_files':len(files),'payload_bytes':sum(x['bytes'] for x in files.values()),'no_self_hash_cycle':True,'private_until_parent_capture':True,'stop_sealed':True}
 write('SEAL.json',terminal)
 print(json.dumps({'verdict':'PASS','full_scope':True,'review':str(D/'review.md'),'manifest_sha256':terminal['manifest_sha256'],'seal_sha256':sha(D/'SEAL.json'),'payload_files':len(files),'external_input_files':len(inputs),'stopped_sealed':True}))
except Exception:
 import traceback
 with (D/'finalizer-failure.txt').open('x') as f:traceback.print_exc(file=f)
 raise

