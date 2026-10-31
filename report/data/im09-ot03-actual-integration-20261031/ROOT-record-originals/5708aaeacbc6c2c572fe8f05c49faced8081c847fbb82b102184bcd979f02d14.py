from pathlib import Path
import json,hashlib,subprocess,shutil,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'bt11-dc02-integration-20261031';T=B/'bt11-dc02-publication-20261031';N=R/'report/data/bt11-dc02-actual-integration-20261031';C=B/'bt11-dc02-ROOT-record-preservation-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.write_text(json.dumps(z,indent=2)+'\n')
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
assert git('rev-parse','HEAD').decode().strip()=='2f11576658e1530b344c488e4b1d0f5e78abfb66'
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(protected)==476
assert not git('diff','--cached','--name-only')
for f,x in protected.items():assert h(R/f)==x,f
# Fresh data-only copy, never execute the stored producer/recovery scripts.
ready=json.loads((C/'ready.json').read_text());assert ready['ready_for_root_apply']
m=json.loads((C/'MANIFEST.json').read_text());assert h(C/'MANIFEST.json')==ready['manifest_sha256']
for f,x in m['files'].items():assert (C/f).stat().st_size==x['bytes'] and h(C/f)==x['sha256'],f
ap=json.loads((C/'APPLICATION-MANIFEST.json').read_text());assert h(C/'APPLICATION-MANIFEST.json')==ready['application_manifest_sha256']
for op in ap['operations']:
 src=C/op['source'];dst=R/op['target'];assert not dst.exists(),op['target'];assert src.stat().st_size==op['bytes'] and h(src)==op['sha256'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
for f,target in ap['controls_copied_separately'].items():
 dst=R/target;assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(C/f,dst)
for op in ap['operations']:assert h(R/op['target'])==op['sha256']
for f,x in ap['referenced_existing_immutable_files'].items():
 assert (R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'],f
storage=json.loads((C/'storage-map.json').read_text())
for original,x in storage['files'].items():
 assert (R/x['target']).stat().st_size==x['bytes'] and h(R/x['target'])==x['sha256'],original
assert len(storage['files'])==1086
pub=N/'ROOT-publication';pub.mkdir(exist_ok=True)
shutil.copy2(T/'finalize.py',pub/'finalize.py')
shutil.copy2(T/'PR-body.md',pub/'PR-body.md')
(pub/'incident-notes.md').write_text('ROOT retained prior frozen preparation/readback incidents in the complete ROOT record. Later publication preparation had one failed metadata display: a dictionary of immutable references was sliced as a list. This was read-only, discovered before application, and corrected after inspecting its exact shape. OT06 multi-file display was truncated and the omitted reviewer/source-cost passage was read separately. Neither display is an authentication or coverage basis. No scientific, native or saved recovery program was run. The raw SCIP capture completed separately and stays unaccepted.\n')
receipt=json.loads((N/'actual-review/receipt.json').read_text());assert receipt['status']=='PASS' and receipt['full_scope']
manifest=json.loads((N/'actual-review/output-manifest.json').read_text())
for f,x in manifest['files'].items():assert (N/'actual-review'/f).stat().st_size==x['bytes'] and h(N/'actual-review'/f)==x['sha256'],f
assert h(N/'actual-review/receipt.json')=='d29dad6a85e76a176b64487af6a321c7b88663c97f0462c770965671150d197e'
binding=json.loads((D/'actual-input-binding.json').read_text())
assert h(R/'report/main.pdf')==binding['actual_report_pdf_sha256']
for f,x in binding['source_inputs'].items():assert h(R/f)==x['sha256'],f
composed=json.loads((D/'composed-application.json').read_text())
for op in composed['operations']:assert (R/op['target']).stat().st_size==op['bytes'] and h(R/op['target'])==op['sha256'],op['target']
work=json.loads((N/'work-remaining.json').read_text());assert work['counts']['completed_report_theory_packets']==32
oldgate=R/'report/data/correction-dc10-actual-integration-20261031/root-integration.json'
gate={'schema':1,'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'BT11_DC02_ACTUAL_AFFECTED_ADOPTION_ACCEPTED_PENDING_PUBLICATION','actual_report_integration_reviewed':True,'publication_antecedent':'2f11576658e1530b344c488e4b1d0f5e78abfb66','prior_actual_gate':{'path':str(oldgate.relative_to(R)),'sha256':h(oldgate)},'new_reviewed_families':['BT11','DC02'],'native_implementation_and_source_cost':{k:{'discopt':'DEFERRED','scip':'DEFERRED','ready_for_code':False} for k in ['BT11','DC02']},'composed_application_sha256':h(D/'composed-application.json'),'source_input_binding_sha256':h(D/'actual-input-binding.json'),'integration_checks_sha256':h(D/'integration-checks.json'),'actual_inputs':{'count':834,'prior_count':828,'unchanged_prior':820,'intentional_changed_prior':8,'new':6,'includes_complete_Verbatim_model_map':True},'independent_affected_review':{'receipt':'actual-review/receipt.json','receipt_sha256':h(N/'actual-review/receipt.json'),'manifest_sha256':h(N/'actual-review/output-manifest.json'),'seal_sha256':h(N/'actual-review/SEAL.json'),'verdict':'PASS','full_affected_scope':True,'pages_personally_read_and_viewed':42,'fresh_metadata_checks':8277},'actual_PDF':{'pages':1728,'bytes':(R/'report/main.pdf').stat().st_size,'sha256':h(R/'report/main.pdf')},'current_work_snapshot':{'path':'work-remaining.json','sha256':h(N/'work-remaining.json'),'counts':work['counts']},'complete_preparation_preservation':{'manifest_sha256':h(N/'preparation-preservation/MANIFEST.json'),'ready':'preparation-preservation/ready.json','logical_files':3532,'directories':1037,'full_declared_metadata_reconstruction':True},'complete_ROOT_record':{'manifest_sha256':h(N/'ROOT-record/MANIFEST.json'),'ready':'ROOT-record/ready.json','scope':'Complete frozen ROOT integration/preparation history plus actual affected review, data-only lossless indexed storage; derived reconstructions excluded.'},'presentation_disposition':{'unused_redundant_custom_aliases_on_preceding_page':4,'ordinary_refs_and_TOC_correct':True,'body_alias_references':0,'retain_bound_PDF_source_unchanged':True},'prior_local_only_heavy_native_retention_limit_unchanged':True,'old_measured_data_history_pins_algorithms_other43family_records_and_seven_admissions_unchanged':True,'new_SOURCE_DATA_measurement_speed_or_global_correctness_vote':False,'both_production_feature_comparison_holds_remain':True,'whole_report_review_repeated':False,'baselines_tags_defaults_merge_or_dispatch_changed':False,'protected_exact_UNSTAGED':476,'SCIP_comparison_status_in_PDF':'Dated prior saved observation only; later completed raw artifact intake is separate and unaccepted.'}
dump(N/'root-integration.json',gate)
whitelist={q['target'] for q in composed['operations']}|{str(p.relative_to(R)) for p in N.rglob('*') if p.is_file()}|{'report/main.pdf'}
assert not whitelist.intersection(protected)
for f in whitelist:
 assert (R/f).is_file(),f
 assert (R/f).stat().st_size<=32*1024*1024,f
existing_changed=set(x.decode() for x in git('diff','--name-only','-z').split(b'\0') if x)
assert existing_changed<=whitelist|set(protected),sorted(existing_changed-whitelist-set(protected))
for f,x in protected.items():assert h(R/f)==x,f
(T/'whitelist.nul').write_bytes(b''.join(f.encode()+b'\0' for f in sorted(whitelist)))
files={f:{'bytes':(R/f).stat().st_size,'sha256':h(R/f),'Git_blob':hashlib.sha1(b'blob '+str((R/f).stat().st_size).encode()+b'\0'+(R/f).read_bytes()).hexdigest()} for f in sorted(whitelist)}
dump(T/'publication-files.json',{'files':files,'gate_sha256':h(N/'root-integration.json'),'prior_HEAD':git('rev-parse','HEAD').decode().strip(),'protected_exact_UNSTAGED':476,'actual_reviewed':True})
print(json.dumps({'ready_to_stage':True,'whitelist':len(whitelist),'gate_sha256':h(N/'root-integration.json'),'work_sha256':h(N/'work-remaining.json'),'PDF_sha256':h(R/'report/main.pdf')}))
