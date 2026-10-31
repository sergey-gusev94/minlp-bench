from pathlib import Path
import json,hashlib,stat,os,datetime,difflib,shutil
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031');R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=O.parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
pre=json.loads((O/'controls/preflight.json').read_text());G=Path((R/'.git').read_text().strip().split(': ',1)[1]);C=(G/(G/'commondir').read_text().strip()).resolve();ref=(G/'HEAD').read_text().strip()[5:]
assert (C/ref).read_text().strip()==pre['HEAD'];assert sha(G/'index')==pre['index_sha256']
for p,h in pre['bindings'].items():assert sha(Path(p))==h,p
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for name,h in prot.items():assert sha(R/name)==h,name
bound=json.loads((B/'four-family-correction-locator-delta-20261031/actual-input-binding.json').read_text())
for name,x in bound['source_inputs'].items():assert sha(R/name)==x['sha256'] and (R/name).stat().st_size==x['bytes'],name
idx=json.loads((O/'custody/index.json').read_text())
directory_drift=[]
for e in idx['entries']:
 p=Path(idx['roots'][e['root']]['original_path'])/e['path'];s=p.lstat()
 if e['type']=='directory':
  if stat.S_IMODE(s.st_mode)!=e['mode'] or s.st_mtime_ns!=e['mtime_ns']:directory_drift.append({'path':str(p),'captured_mode':e['mode'],'current_mode':stat.S_IMODE(s.st_mode),'captured_mtime_ns':e['mtime_ns'],'current_mtime_ns':s.st_mtime_ns})
 else:assert stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'],p
 if e['type']=='file':assert sha(p)==e['sha256'],p
 if e['type']=='symlink':assert os.readlink(p)==e['target']
dump(O/'validation/directory-metadata-drift.json',{'scope':'Late comparison with original directory metadata; capture-time custody and fresh reconstruction remain unchanged','directory_drift':directory_drift,'regular_file_metadata_and_bytes_unchanged':True})
# The handoff does not run scientific, source-capture, ROOT or intake programs.
for f,x in json.loads((O/'controls/body-bindings.json').read_text()).items():
 p=O/'proposal/report/chapters/evidence'/(f+'-complete-body.tex');assert sha(p)==x['body_sha256'] and p.stat().st_size==x['body_bytes']
 env=O/'proposal/report/data/final-three-jc10-dc05-dc09-20261031'/f
 raw=(env/'article-prefix.tex').read_bytes()+p.read_bytes()+(env/'article-suffix.tex').read_bytes();assert hashlib.sha256(raw).hexdigest()==x['original_sha256']
# Retain the first guidance versions before improving only their locators/hunk positions.
for name in ['application-UNAPPLIED.json','proposal/main-includes-UNAPPLIED.patch']:
 p=O/name;(O/'history'/(p.name+'.v1')).write_bytes(p.read_bytes())
text=(R/'report/main.tex').read_text();insert=(O/'proposal/includes-before-appendix.tex').read_text();assert text.count('\\appendix\n')==1
proposed=text.replace('\\appendix\n',insert+'\\appendix\n')
patch=''.join(difflib.unified_diff(text.splitlines(True),proposed.splitlines(True),fromfile='a/report/main.tex',tofile='b/report/main.tex'))
(O/'proposal/main-includes-UNAPPLIED.patch').write_text(patch)
assert proposed.replace(insert+'\\appendix\n','\\appendix\n')==text
D=O/'proposal/report/data/final-three-jc10-dc05-dc09-20261031'
shutil.copyfile(O/'incidents.md',D/'history-limits.md');shutil.copyfile(O/'validation/final-evidence-bindings.json',D/'final-evidence-bindings.json')
app=json.loads((O/'application-UNAPPLIED.json').read_text())
for p in [D/'history-limits.md',D/'final-evidence-bindings.json']:
 app['operations'].append({'operation':'add_new_file_only','source':str(p.relative_to(O)),'target':str(p.relative_to(O/'proposal')),'bytes':p.stat().st_size,'sha256':sha(p),'require_target_absent':True})
for op in app['operations']:
 p=O/op['source'];assert sha(p)==op['sha256'] and p.stat().st_size==op['bytes'];assert not (R/op['target']).exists()
assert len({x['target'] for x in app['operations']})==len(app['operations'])
dump(O/'application-UNAPPLIED.json',app)
receipt={'status':'ready_for_root_inspection','sealed_private_handoff':True,'applied':False,'actual_report_integration_reviewed':False,'ready_for_code':False,'native_speed_established':False,'official_SCIP_DATA_accepted':False,'ROOT_outcome_judgment_pending':True,'baseline_transition_approved':False,'both_feature_holds_remain':True,'six_native_ports':'DEFERRED','new_math_SOURCE_DATA_native_speed_or_release_vote':False,'existing_six_scoped_reviews_reused':True,'component_pages_personally_read_as_text_and_viewed':29,'component_overfull_or_reference_warnings':0,'complete_input_custody_entries':2884,'complete_input_custody_regular_files':2389,'fresh_full_data_only_reconstruction':'PASS','historical_complete_retention_met_or_waived':False,'preparation_first_pass_PDF_aux_log_originals_missing_disclosed':True,'protected_exact_UNSTAGED':476,'actual_current_source_bindings_rechecked':865,'Git_index_unchanged':True,'only_assigned_directory_written':True,'new_approvals_requested':0,'children':0,'Git_commands':0,'remote_status_server_native_solver_archived_program_actions':0,'full_current_report_build':False,'merge_watch_or_correction_polling':False,'application_sha256':sha(O/'application-UNAPPLIED.json'),'preflight_sha256':sha(O/'controls/preflight.json'),'body_bindings_sha256':sha(O/'controls/body-bindings.json'),'custody_index_sha256':sha(O/'custody/index.json'),'reconstruction_receipt_sha256':sha(O/'validation/reconstruction.json'),'component_readback_sha256':sha(O/'validation/component-readback.json'),'incidents_sha256':sha(O/'incidents.md')}
dump(O/'receipt.json',receipt)
# Exhaustive outer file controls. No generated output is placed under the seal afterwards.
files={}
for p in sorted(O.rglob('*')):
 if p.name in ['output-manifest.json','SEAL.json'] and p.parent==O:continue
 if p.is_file():
  s=p.stat();assert s.st_size<=32*1024*1024,p
  files[str(p.relative_to(O))]={'type':'file','bytes':s.st_size,'sha256':sha(p),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
manifest={'schema':1,'scope':'All surviving private output files, including complete reconstructed originals and preparation/failure versions; enclosing controls self-excluded','excluded_enclosing_controls':['output-manifest.json','SEAL.json'],'files':files,'file_limit_bytes':32*1024*1024,'historical_missing_originals_authenticated_or_waived':False}
dump(O/'output-manifest.json',manifest)
seal={'schema':1,'status':'SEALED_READY_FOR_ROOT_INSPECTION_ONLY','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'output_manifest_sha256':sha(O/'output-manifest.json'),'receipt_sha256':sha(O/'receipt.json'),'handoff_sha256':sha(O/'HANDOFF.md'),'application_sha256':sha(O/'application-UNAPPLIED.json'),'custody_index_sha256':sha(O/'custody/index.json'),'payload_files':len(files),'payload_bytes':sum(x['bytes'] for x in files.values()),'max_file_bytes':max(x['bytes'] for x in files.values()),'ready_for_code':False,'actual_report_integration_reviewed':False,'official_SCIP_DATA_accepted':False,'native_speed_established':False,'both_feature_holds_remain':True,'historical_retention_complete_or_waived':False,'no_subsequent_work_authorized_here':True}
dump(O/'SEAL.json',seal)
# Read both controls independently, check closure and every listed field after sealing.
actual={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()};assert actual==set(files)|{'output-manifest.json','SEAL.json'}
for name,x in files.items():
 p=O/name;s=p.stat();assert sha(p)==x['sha256'] and s.st_size==x['bytes'] and stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'],p
assert json.loads((O/'SEAL.json').read_text())['output_manifest_sha256']==sha(O/'output-manifest.json')
print(json.dumps({'status':seal['status'],'seal_sha256':sha(O/'SEAL.json'),'manifest_sha256':sha(O/'output-manifest.json'),'payload_files':len(files),'max_file_bytes':seal['max_file_bytes'],'protected_exact_UNSTAGED':476,'output_directory':str(O)}))
