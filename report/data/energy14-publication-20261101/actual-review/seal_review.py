from common_reader import *
# All mutations below are confined to this assigned review directory. No saved workflow is used.
assert not (D/'SEAL.json').exists()
assert not (D/'final-checks.stderr').read_bytes(),(D/'final-checks.stderr').read_text()
assert git('R-terminal-head','rev-parse','HEAD')==(D/'commands/R-entry-head/stdout').read_bytes()
assert not git('R-terminal-index','diff','--cached','--name-only')
assert git('R-terminal-status','status','--porcelain=v1','--untracked-files=all')==(D/'commands/R-entry-status/stdout').read_bytes()
assert git('H-terminal-head','rev-parse','HEAD',root=H).decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
assert not git('H-terminal-status','status','--porcelain=v1','--untracked-files=all',root=H)
protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']
for p,h in protected.items():assert digest(read(R/p))==h,p
before=js(D/'R-entry-inventory.json');after={}
for p in sorted((R/'report').rglob('*')):
 if p.is_file() and '__pycache__'not in p.parts:after[str(p.relative_to(R))]={'sha256':digest(p.read_bytes()),'bytes':p.stat().st_size}
assert before==after,'actual report inventory changed during review'
save('R-terminal-inventory.json',after)
inputs={}
for line in (D/'input-reads.jsonl').read_text().splitlines():
 ref=json.loads(line);p=Path(ref.pop('path'))
 if p.is_relative_to(D):continue
 if str(p)in inputs:assert inputs[str(p)]==ref,('changing input',p)
 inputs[str(p)]=ref
for p,ref in before.items():
 key=str(R/p)
 if key in inputs:assert inputs[key]==ref,key
 inputs[key]=ref
for p,ref in inputs.items():
 b=Path(p).read_bytes();assert digest(b)==ref['sha256']and len(b)==ref['bytes'],p
save('INPUT_MANIFEST.json',{'schema':1,'files':inputs,'count':len(inputs),'all_exact_at_terminal':True,'scope':'Every registered external read plus the entire actual report byte inventory, excluding preexisting __pycache__. Same-host dependencies remain necessary.'})
save('terminal-guards.json',{'R_HEAD':'f01aa5a6968aafc25bbe1f8a016044e27a0fc392','R_index_empty':True,'R_status_unchanged':True,'R_report_inventory_unchanged':True,'report_inventory_files':len(after),'protected476_exact_unstaged':True,'H_HEAD':'255831890a6a446257916e8f9e2df039976a9456','H_clean':True,'all_inherited_GIT_variables_removed':True,'GIT_OPTIONAL_LOCKS':0,'external_input_files':len(inputs),'external_input_bytes':sum(x['bytes']for x in inputs.values()),'all_external_inputs_exact':True,'reviewer_R_writes':0,'reviewer_deletions':0,'reviewer_freed_bytes':0})
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def ref(n):
 b=(D/n).read_bytes();return {'path':str(D/n),'sha256':digest(b),'bytes':len(b)}
findings=[{'id':'R1','priority':'P2','path':'report/data/energy14-publication-20261101/current-conclusion-status.tex','lines':[20,23],'problem':'Current energy paragraph identifies comparison13; earlier82/95 checkpoint still uses unqualified present-tense actual-loader wording.','required':'Identify energy as14; explicitly identify prefix13 and82/95 as earlier checkpoint; preserve historical originals.'},{'id':'R2','priority':'P2','path':'report/data/energy14-publication-20261101/INDEX.md','lines':[1],'problem':'Current advice points to inactive failed canonical14 source instead of active spacing successor; advertised evidence/custody index has no working downstream navigation links.','required':'Point to active canonical14-spacing advice and provide exact working evidence/custody navigation. Preserve failed source/logs.'}]
receipt={'schema':1,'verdict':'REQUEST_CHANGES','full_scope':True,'complete_assigned_scope':True,'scope':'ONE NEW complete bounded actual affected energy14 metadata/pins/current-advice/status/overview/layout/link/source review. No new whole SOURCE/DATA/science/native/admin qualification vote.','completed_UTC':now,'reviewer':{'agent':'Codex','model':'gpt-6.1-sol','reasoning_effort':'ultra','children':0},'R':'READ_ONLY solely parent owned','findings':findings,'other_subject_objections':[],'inherited_objections_unwaived':['Seven duplicate-label groups and old paragraph-anchor debt','Missing grid receipt, failed fixture, forest linker-stream and protocol gaps','Original SOURCE REQUEST_CHANGES plus precisely bounded later closures, original native/scientific failures','Admin six entries, original returned12/13 serializer failures and missing exact full fresh graphs','Both recovered12-byte placeholder/unlink incidents, PR23 and PR33 link timing, Potts early OPEN/readers','Physical runtime/cache/lock/native-output/points/activation/noise/clock/retention limits'],'reviewer_limitations':{'strict_complete_all_session_command_output_retention':False,'discarded_stderr':'ATTEMPTS D4 records exact mistyped nonexistent-path launch and observed exit2; stderr went to /dev/null and is not reconstructed.','preliminary_truncated_displays':True},'actual_loader':{'completed_calls':1,'absolute_report':'/home/sgusev/worktrees/minlp-campaign-report/report','no_overrides':True,'counts':[83,96,51,2],'complete_return':ref('full-return.pickle'),'typed_reference_graph':ref('full-return-typed-graph.json'),'complete_five_field_projection':ref('five-field-projection.json'),'matches_parent_projection':True,'prior82matrix95ledger_exact':True,'ledger_byte_prefix_exact':True,'immutable51maps_and_other50selections_exact':True,'baseline_events':2},'application':{'exact_replacements':5,'exact_creates':63,'all_HEAD_preimages_and_absent_creates_verified':True,'all_postimages_exact':True,'owned_paths':80,'source_sha256':'b73cfda98f3ee689a31b3caac343dac7ae5872b71ff27e839a0d0a89fb4acf5d','source_delta':'Two descriptor literals only','caller_sha256':'0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'},'reused_admin_verdict':'Exact complete PASS with unwaived N1/N2, no new qualification','forest13_composition':{'full_review':'REQUEST_CHANGES preserved','closure':'R1 PASS_AFFECTED_ONLY preserved','publication':'Local retained PR34 MERGED readback, HEADf01aa5a6968aafc25bbe1f8a016044e27a0fc392'},'advice_pdf':{'path':str(O/'energy14-spacing-report-preview-01/pass-02/wrapper.pdf'),'sha256':'8632aa6aaa7286144f249ff9b67cdecace3c248072860cbab84d71c29c8c67a2','pages':17,'new_pages_personally_inspected':[16,17],'original15_exact_streams_order_geometry_scale_fonts':True,'no_raster_or_resource_byte_identity_claim':True,'annotation_loss_qualification':True},'overview':{'rows':47,'both_tables_exact_render':True,'only_table_label_differs':True,'presentation_copy_only':True,'borderline_is_not_loss_explanation':True},'scoped_preview':{'passes':2,'pages':39,'personally_inspected':[1,34,35,36,37,38,39],'only_deliberately_omitted_source_target_warnings':True,'whole_main_certification':False},'historical_main_pdf':{'pages':2204,'sha256':'3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909','later_final16_build_review_pending':True},'terminal_guards':ref('terminal-guards.json'),'review':ref('review.md'),'attempts':ref('ATTEMPTS.json'),'input_manifest':ref('INPUT_MANIFEST.json'),'no_children_network_PR_watch_solver_native_science_tests_benchmark_defaults_baselines_runtime_experiments_cleanup_saved_workflows':True,'reviewer_R_mutations':0,'reviewer_deletions':0,'freed_bytes':0,'private_until_parent_capture':True,'stop_sealed':True}
save('receipt.json',receipt)
# Acyclic sealing: sums bind payloads; manifest additionally binds sums; seal binds manifest. None bind themselves.
files={}
for p in sorted(D.rglob('*')):
 if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json','SHA256SUMS']:
  b=p.read_bytes();files[str(p.relative_to(D))]={'sha256':digest(b),'bytes':len(b)}
(D/'SHA256SUMS').write_text(''.join(v['sha256']+'  '+p+'\n'for p,v in files.items()))
b=(D/'SHA256SUMS').read_bytes();files['SHA256SUMS']={'sha256':digest(b),'bytes':len(b)}
save('MANIFEST.json',{'schema':1,'root':str(D),'verdict':'REQUEST_CHANGES','complete_assigned_scope':True,'files':files,'count':len(files),'bytes':sum(v['bytes']for v in files.values()),'excludes':['MANIFEST.json','SEAL.json'],'cycle_free':True})
# Re-read every sealed payload before creating terminal detached seal.
for name,v in files.items():
 b=(D/name).read_bytes();assert digest(b)==v['sha256']and len(b)==v['bytes'],name
assert {str(p.relative_to(D))for p in D.rglob('*')if p.is_file()}==set(files)|{'MANIFEST.json'}
save('SEAL.json',{'schema':1,'status':'SEALED_COMPLETE_ASSIGNED_SCOPE_REQUEST_CHANGES','verdict':'REQUEST_CHANGES','full_scope':True,'sealed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':ref('MANIFEST.json'),'review':ref('review.md'),'receipt':ref('receipt.json'),'input_manifest':ref('INPUT_MANIFEST.json'),'findings':['R1','R2'],'payload_files':len(files),'payload_bytes':sum(v['bytes']for v in files.values()),'cycle_free':True,'strict_complete_command_output_retention':False,'R_read_only':True,'private_until_parent_capture':True,'stop_sealed':True})
print(json.dumps({'status':'STOP SEALED','verdict':'REQUEST_CHANGES','findings':['R1','R2'],'output':str(D),'manifest_sha256':ref('MANIFEST.json')['sha256'],'seal_sha256':ref('SEAL.json')['sha256'],'payload_files':len(files),'external_inputs':len(inputs)}))
