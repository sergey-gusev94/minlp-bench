from pathlib import Path
import json,hashlib,subprocess,shutil,datetime,os,stat,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt07-ot06-integration-20261031';T=B/'bt07-ot06-publication-20261031';N=R/'report/data/bt07-ot06-actual-integration-20261031';C=B/'bt07-ot06-ROOT-record-preservation-20261031';A=B/'bt07-ot06-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
assert git('rev-parse','HEAD').decode().strip()=='5ede77e8a2be6f6df97e00109628b0e11da4b613';assert not git('diff','--cached','--name-only')
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for f,x in prot.items():assert h(R/f)==x,f
# Complete frozen ROOT/proposal/preflight preservation, all stored programs inert.
assert h(C/'MANIFEST.json')=='0e3ae08fcb695d4cc7b8a61004c2fe73d55422c12aef5bf4353b026bda6ff5c7'
assert h(C/'SEAL.json')=='e0ef32b77c827a62b492b481d4bdaae90be710d9416a04002af55d44e8208406'
assert h(A/'output-manifest.json')=='0bfe6110a1d1b54486c0ecd5dc8a284198a618b22b4ad85752077821e408610a'
aseal=json.loads((A/'SEAL.json').read_text())
assert aseal['manifest_sha256']==h(A/'output-manifest.json')
assert aseal['receipt_sha256']==h(A/'receipt.json')
ready=json.loads((C/'ready.json').read_text());assert ready['ready_for_root_apply'];assert h(C/'MANIFEST.json')==ready['manifest_sha256']
for f,x in json.loads((C/'MANIFEST.json').read_text())['files'].items():assert (C/f).stat().st_size==x['bytes'] and h(C/f)==x['sha256'],f
ap=json.loads((C/'APPLICATION-MANIFEST.json').read_text());assert h(C/'APPLICATION-MANIFEST.json')==ready['application_manifest_sha256']
for op in ap['operations']:
 src=C/op['source'];dst=R/op['target'];assert not dst.exists(),op['target'];assert src.stat().st_size==op['bytes'] and h(src)==op['sha256'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
for f,target in ap['controls_copied_separately'].items():
 dst=R/target;assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(C/f,dst)
for f,x in ap['referenced_existing_immutable_files'].items():assert (R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'],f
storage=json.loads((C/'storage-map.json').read_text())
for logical,x in storage['files'].items():assert (R/x['target']).stat().st_size==x['bytes'] and h(R/x['target'])==x['sha256'],logical
# A was still running during that preservation. Preserve its final exact complete tree separately.
rec=json.loads((A/'receipt.json').read_text());assert rec.get('verdict',rec.get('status'))=='PASS' and rec['full_scope']
man=json.loads((A/'output-manifest.json').read_text());items=man['files'].items() if isinstance(man['files'],dict) else ((x['path'],x) for x in man['files'])
for f,x in items:assert (A/f).stat().st_size==x['bytes'] and h(A/f)==x['sha256'],f
assert not (N/'actual-review').exists();shutil.copytree(A,N/'actual-review',copy_function=shutil.copy2)
entries=[];groups=collections.defaultdict(list)
for p in [A,*sorted(A.rglob('*'))]:
 assert not p.is_symlink(),'Unexpected review symlink; preserve explicitly before proceeding.'
 rel=str(p.relative_to(A));s=p.stat();x={'path':rel,'kind':'directory' if p.is_dir() else 'file','mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
 if p.is_file():x.update(bytes=s.st_size,sha256=h(p),target=str((N/'actual-review'/p.relative_to(A)).relative_to(R)));groups[(s.st_dev,s.st_ino)].append(rel);assert h(R/x['target'])==x['sha256']
 entries.append(x)
aliases=[v for v in groups.values() if len(v)>1];recovery=T/'actual-review-reconstruction';assert not recovery.exists();recovery.mkdir()
for x in entries:
 p=recovery/x['path']
 if x['kind']=='directory':p.mkdir(parents=True,exist_ok=True)
 else:p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/x['target'],p)
for group in aliases:
 for rel in group[1:]:(recovery/rel).unlink();os.link(recovery/group[0],recovery/rel)
for x in sorted(entries,key=lambda x:len(Path(x['path']).parts),reverse=True):
 p=recovery/x['path'];os.chmod(p,x['mode']);os.utime(p,ns=(x['mtime_ns'],x['mtime_ns']))
for x in entries:
 p=recovery/x['path'];s=p.stat();assert stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns']
 if x['kind']=='file':assert p.stat().st_size==x['bytes'] and h(p)==x['sha256']
for group in aliases:assert len({(recovery/rel).stat().st_ino for rel in group})==1
inventory={'schema':1,'scope':'Complete final actual-review originals, captured after the parallel ROOT-record preservation; no missing BT07 originals reconstructed.','entries':entries,'known_alias_groups':aliases,'fresh_complete_data_only_reconstruction':True,'reconstruction_tree_not_an_additional_original':True,'portable_limits':'No uid/gid, atime/ctime, ACL/xattr, original inode, sparse extent or unknown external-alias promise.'}
dump(N/'actual-review-originals-inventory.json',inventory)
pub=N/'ROOT-publication';pub.mkdir(exist_ok=True);shutil.copy2(T/'finalize.py',pub/'finalize.py');shutil.copy2(T/'PR-body.md',pub/'PR-body.md');shutil.copy2(T/'ROOT-disposition.md',pub/'ROOT-disposition.md');shutil.copy2(T/'stage_verify.py',pub/'stage_verify.py');shutil.copy2(T/'remote_verify.py',pub/'remote_verify.py');shutil.copytree(T/'history',pub/'history');shutil.copy2(T/'incidents.md',pub/'incidents.md')
binding=json.loads((D/'actual-input-binding.json').read_text());assert h(R/'report/main.pdf')==binding['actual_report_pdf_sha256']=='027ce31493e0a3b5edfcf4df4cd7d2a391faeccce8e6721d442cd805502642c4'
for f,x in binding['source_inputs'].items():assert h(R/f)==x['sha256'],f
app=json.loads((D/'composed-application.json').read_text())
for op in app['operations']:assert (R/op['target']).stat().st_size==op['bytes'] and h(R/op['target'])==op['sha256'],op['target']
work=json.loads((N/'work-remaining.json').read_text());oldgate=R/'report/data/bt11-dc02-actual-integration-20261031/root-integration.json'
gate={'schema':1,'ROOT':'/root','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'BT07_OT06_ACTUAL_AFFECTED_ADOPTION_ACCEPTED_PENDING_PUBLICATION','actual_report_integration_reviewed':True,'publication_antecedent':'5ede77e8a2be6f6df97e00109628b0e11da4b613','prior_actual_gate':{'path':str(oldgate.relative_to(R)),'sha256':h(oldgate)},'new_reviewed_families':['BT07','OT06'],'both_native_ports_each_family':'DEFERRED','ready_for_code':False,'BT07_strict_complete_intermediate_original_retention_met_or_waived':False,'BT07_retention_exception':'r3/r4 generated intermediate originals overwritten; labeled reconstructions cannot authenticate them. Final reviewed math/source/input/checker/results remain bound.','OT06_historical_certificate_scope':{'full_certificates':1,'additional_summary_only_records':9,'both_authentic_native_gas_models_fail_admission':True},'composed_application_sha256':h(D/'composed-application.json'),'actual_input_binding_sha256':h(D/'actual-input-binding.json'),'integration_checks_sha256':h(D/'integration-checks.json'),'actual_inputs':{'count':839,'prior':834,'unchanged_prior':827,'intentional_changed_prior':7,'new':5},'independent_affected_review':{'receipt':'actual-review/receipt.json','receipt_sha256':h(A/'receipt.json'),'manifest_sha256':h(A/'output-manifest.json'),'verdict':'PASS','full_affected_scope':True,'selected_required_pages':60},'actual_PDF':{'pages':1750,'bytes':(R/'report/main.pdf').stat().st_size,'sha256':h(R/'report/main.pdf')},'current_work_snapshot':{'path':'work-remaining.json','sha256':h(N/'work-remaining.json'),'counts':work['counts']},'ROOT_proposal_preflight_record_preservation':{'manifest_sha256':h(C/'MANIFEST.json'),'ready':'ROOT-record/ready.json','all_included_logical_files':len(storage['files']),'actual_review_not_in_this_earlier_parallel_capture':True},'separate_actual_review_preservation':{'inventory':'actual-review-originals-inventory.json','sha256':h(N/'actual-review-originals-inventory.json'),'all_originals':sum(x['kind']=='file' for x in entries),'fresh_complete_declared_metadata_reconstruction':True},'old_measured_data_history_pins_algorithms_other43_family_records_and_seven_admissions_unchanged':True,'both_feature_comparison_holds_remain':True,'prior_local_only_heavy_native_retention_limit_unchanged':True,'new_SOURCE_DATA_measurement_speed_or_global_correctness_vote':False,'presentation_disposition':{'unused_custom_aliases_on_prior_page':2,'ordinary_ref_TOC_destinations_correct':True,'body_alias_references':0,'retain_bound_source_PDF_without_rebuild':True},'whole_report_review_repeated':False,'baseline_tag_default_merge_dispatch_change':False,'protected_exact_UNSTAGED':476}
dump(N/'root-integration.json',gate)
whitelist={x['target'] for x in app['operations']}|{str(p.relative_to(R)) for p in N.rglob('*') if p.is_file()}|{'report/main.pdf'}
assert not whitelist.intersection(prot)
for f in whitelist:assert (R/f).is_file() and (R/f).stat().st_size<=32*1024*1024,f
changed={q.decode() for q in git('diff','--name-only','-z').split(b'\0') if q};assert changed<=whitelist|set(prot)
for f,x in prot.items():assert h(R/f)==x
(T/'whitelist.nul').write_bytes(b''.join(f.encode()+b'\0' for f in sorted(whitelist)))
files={f:{'bytes':(R/f).stat().st_size,'sha256':h(R/f),'Git_blob':hashlib.sha1(b'blob '+str((R/f).stat().st_size).encode()+b'\0'+(R/f).read_bytes()).hexdigest()} for f in sorted(whitelist)}
dump(T/'publication-files.json',{'files':files,'gate_sha256':h(N/'root-integration.json'),'prior_HEAD':git('rev-parse','HEAD').decode().strip(),'protected_exact_UNSTAGED':476,'actual_reviewed':True})
print(json.dumps({'ready_to_stage':True,'whitelist':len(whitelist),'gate_sha256':h(N/'root-integration.json'),'work_sha256':h(N/'work-remaining.json'),'PDF_sha256':h(R/'report/main.pdf')}))
