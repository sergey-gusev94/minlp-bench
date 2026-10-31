"""New stdlib acyclic handoff sealing and complete byte/metadata verification."""
from pathlib import Path
import datetime,hashlib,json,os,stat
O=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
flags={'official_DATA_accepted':False,'actual_report_integration_reviewed':False,'baseline_transition_approved':False,'both_feature_holds':True,'no_new_native_runs':True}
validation=load(O/'validation/final-validation.json');recovery=load(O/'validation/reconstruction-recovered.json');readback=load(O/'validation/readback.json')
assert validation['operations']==672 and recovery['pairs']==1609 and recovery['raw_arms']==3218 and readback['pages']==94
guards=sorted((O/'validation').glob('protected-guard-*.json'));guard=load(guards[-1]);assert guard['protected']==476 and guard['protected_exact_UNSTAGED']
assert load(O/'validation/reconstruction-original.json')==recovery
bindings={p:h((O/p).read_bytes()) for p in ['ROOT-APPLY.json','ROOT-APPLY.md','HANDOFF.md','READBACK.md','component/component.pdf','component/component.txt','component/append-component.pdf','validation/final-validation.json','validation/reconstruction-recovered.json',str(guards[-1].relative_to(O))]}
ready={'schema':1,'status':'PRIVATE_COMPLETE_UNACCEPTED_REPORT_PROPOSAL_READY','run':41167673425,'base':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','candidate':'b4a481d944097755c652877421d4d40ba043f3fa','harness':'255831890a6a446257916e8f9e2df039976a9456','report_context_head':'b458640466936c2764738b2d2366c9ae372c155a','task_sha256':'eef10fd2f21188d809269272d2148b8927c7dbd95d0fce954cdeceeaf3b38892','intake_manifest_sha256':'f4423dfac9285489f815c7c757c47b2e28c6f3d476154b9edf4d0fc93c977470','source_J_seal_sha256':'bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa','bindings':bindings,'proposal_operations':672,'existing_files_in_plan':2,'actual_shared_report_writes':0,'pairs':1609,'raw_arms':3218,'limit_pairs':800,'finite_reference_denominator':757,'component_pages_personally_viewed_and_read':94,'separate_append_pages_personally_viewed_and_read':1,'all_primary_rendered_fields_joined':True,'fresh_complete_recovery_and_reconstruction':True,'protected_originals_exact_UNSTAGED':476,'new_SOURCE_votes':0,'new_DATA_votes':0,'new_math_or_whole_report_or_baseline_votes':0,'children':0,'native_runs':0,'server_or_remote_actions':0,'PR_writes_or_merges':0,'tag_default_ref_ledger_moves':0,'feature_dispatch_or_rebases':0,'current_point_feasibility_proven':False,'server_binary_identity_proven':False,'performance_causality_proven':False,'demonstrated_speed_improvement':False,'historical_missing_fixtures_and_local_only_heavy_capture_limits_retained':True,'next':'ROOT applies only after all guards match, reviews actual affected integration and obtains TWO official independent NEW-run DATA reviews before any judgment or exact transition proposal. No further action here.','stop':'Complete sealed private handoff; no approval question.',**flags}
dump(O/'ready.json',ready)
controls={'output-manifest.json','SEAL.json'};files=[];dirs=[]
for p in sorted(O.rglob('*')):
 rel=str(p.relative_to(O));s=p.lstat()
 if stat.S_ISDIR(s.st_mode):dirs.append({'path':rel,'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns});continue
 if rel in controls:continue
 link=stat.S_ISLNK(s.st_mode);b=os.readlink(p).encode() if link else p.read_bytes();assert len(b)<=32*1024*1024,(rel,len(b))
 files.append({'path':rel,'type':'symlink' if link else 'file','link_target':os.readlink(p) if link else None,'bytes':len(b),'sha256':h(b),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns})
manifest={'schema':1,'root':str(O),'exact_top_level_excluded_controls':sorted(controls),'nested_controls_all_included':True,'files':files,'directories':dirs,'max_file_bytes':max(r['bytes'] for r in files),'portable_limits':'Paths, bytes, modes, recorded ns mtimes and link targets are authenticated data. Device/inode relationships and known source aliases are separately indexed. UID/GID, ctime/atime, ACL/xattrs, sparse layout and unknown outside aliases are not promised. Tar members preserve only originally recorded precision. Root-directory mtime and the two self-control file metadata are intentionally outside the acyclic payload.'}
dump(O/'output-manifest.json',manifest)
seal={'schema':1,'status':'SEALED_PRIVATE_COMPLETE_UNACCEPTED_REPORT_PROPOSAL','run':41167673425,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':'output-manifest.json','manifest_sha256':h((O/'output-manifest.json').read_bytes()),'manifest_members':len(files),'ready_sha256':h((O/'ready.json').read_bytes()),'root_apply_sha256':h((O/'ROOT-APPLY.json').read_bytes()),'component_pdf_sha256':h((O/'component/component.pdf').read_bytes()),'append_pdf_sha256':h((O/'component/append-component.pdf').read_bytes()),'source_J_seal_sha256':ready['source_J_seal_sha256'],'exact_self_controls':sorted(controls),'acyclic':True,'no_remaining_private_task':True,**flags}
dump(O/'SEAL.json',seal)
# No payload file is changed after manifest creation.
assert {str(p.relative_to(O)) for p in O.rglob('*') if (p.is_file() or p.is_symlink()) and str(p.relative_to(O)) not in controls}=={r['path'] for r in files}
for r in files:
 p=O/r['path'];s=p.lstat();b=os.readlink(p).encode() if p.is_symlink() else p.read_bytes()
 assert h(b)==r['sha256'] and len(b)==r['bytes'] and stat.S_IMODE(s.st_mode)==r['mode'] and s.st_mtime_ns==r['mtime_ns'],r['path']
for r in dirs:
 s=(O/r['path']).stat();assert stat.S_IMODE(s.st_mode)==r['mode'] and s.st_mtime_ns==r['mtime_ns'],r['path']
assert h((O/'output-manifest.json').read_bytes())==seal['manifest_sha256'] and h((O/'ready.json').read_bytes())==seal['ready_sha256']
print(json.dumps({'status':seal['status'],'manifest_members':len(files),'manifest_sha256':seal['manifest_sha256'],'seal_sha256':h((O/'SEAL.json').read_bytes()),'component_pdf_sha256':seal['component_pdf_sha256'],'max_file_bytes':manifest['max_file_bytes'],'all_members_bytes_modes_nsmtime_verified':True,**flags},indent=2))
