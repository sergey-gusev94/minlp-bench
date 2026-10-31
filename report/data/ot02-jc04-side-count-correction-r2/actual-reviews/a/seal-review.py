"""Own stdlib closeout: frozen metadata checks and an acyclic output seal only."""
import datetime, hashlib, json, pathlib, subprocess
O=pathlib.Path(__file__).resolve().parent
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
N=R/'report/data/ot02-jc04-side-count-correction-r2'
L=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/report-ot02-jc04-side-correction-r2/launch-a2.txt')
H=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_text())
write=lambda name,obj:(O/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def record(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':H(b)}
def payload_record(name):
 q=record(O/name);q['path']=name;return q
expected_subject='6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757'
expected_pdf='cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'
expected_common='4ce3be8705e94c1a9f8e5309429adfbc8bda48cb72b10d50bea6873bb29b72b4'
subject=record(N/'publication-inputs.json');pdf=record(R/'report/main.pdf');common=record(N/'ROOT-checks/WHOLE-actual-review-task.txt');launch=record(L)
assert subject['sha256']==expected_subject and pdf['sha256']==expected_pdf and common['sha256']==expected_common
for n,r in [('publication-inputs.json',subject),('common-task.txt',common),('launch-task.txt',launch)]:
 assert H((O/n).read_bytes())==r['sha256']
J=load(N/'publication-inputs.json');bind={}
for key in ('publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts'):
 for name,digest in J[key].items():
  assert name not in bind or bind[name]==digest;bind[name]=digest
bind[J['PDF']['path']]=J['PDF']['sha256']
for name,digest in load(N/'staged-check.json')['staged_report_reads'].items():
 assert name not in bind or bind[name]==digest;bind[name]=digest
index_bytes=subprocess.check_output(['git','ls-files','--stage','-z'],cwd=R)
entries={}
for e in index_bytes.split(b'\0'):
 if not e:continue
 fields,name=e.split(b'\t');mode,oid,stage=fields.decode().split();entries[name.decode()]=(oid,stage)
errors=[]
p=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,digest in bind.items():
 if H((R/name).read_bytes())!=digest:errors.append(['working',name])
 if name not in entries:errors.append(['index_missing',name]);continue
 oid,stage=entries[name];p.stdin.write((oid+'\n').encode());p.stdin.flush();header=p.stdout.readline().decode().split();b=p.stdout.read(int(header[2]));assert p.stdout.read(1)==b'\n'
 if H(b)!=digest or stage!='0':errors.append(['index',name])
p.stdin.close();assert p.wait()==0
protected=load(pathlib.Path(J['protected_files']['inventory_path']))['files']
staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().strip('\0').split('\0'))
for name,digest in protected.items():
 if H((R/name).read_bytes())!=digest or name in staged:errors.append(['protected',name])
assert len(bind)==7810 and len(protected)==476 and not errors,errors
pdfinfo=subprocess.check_output(['pdfinfo',str(R/'report/main.pdf')]).decode()
assert any(line.split()==['Pages:','1427'] for line in pdfinfo.splitlines())
coverage=load(O/'page-coverage.json')
required=[8,12,13,14]+list(range(409,414))+list(range(438,442))+list(range(449,516))+list(range(766,774))
assert coverage['PDF']==expected_pdf and coverage['complete'] is True
assert coverage['required_pages']==required and coverage['viewed_pages']==required
assert [x['physical_page'] for x in coverage['per_page']]==required and len(required)==88
assert all(x['viewed'] is True and (O/x['render']).is_file() for x in coverage['per_page'])
assert load(O/'scope.json')['full_scope'] is True
assert not load(O/'bindings.json')['binding_errors'] and not load(O/'bindings.json')['private_errors'] and not load(O/'bindings.json')['rejected_errors']
assert not load(O/'metadata-final.json')['errors'] and not load(O/'custody.json')['errors']
assert not load(O/'ot02-display.json')['source_display_mismatches'] and not load(O/'ot04-exact.json')['errors']
assert load(O/'jc04-exact.json')['counts']['old_cases']==1560 and load(O/'jc04-exact.json')['counts']['new_cases']==780
assert load(O/'normal-report-check.json')['current_scientific_data_or_metric_replay'] is False
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
write('endstate.json',{'utc':now,'launch':launch,'common_task':common,'subject':subject,'PDF':dict(pdf,pages=1427),'distinct_working_and_index_bindings':len(bind),'index_listing_sha256':H(index_bytes),'protected_unchanged_unstaged':len(protected),'errors':errors,'required_pages':len(required),'all_visual_records_complete':True,'normal_checker_and_own_fixture_outputs_present':True})
exclude={'output-manifest.json','receipt.json'}
files=[]
for path in sorted(O.rglob('*')):
 assert not path.is_symlink(),path
 if path.is_file():
  name=path.relative_to(O).as_posix()
  if name not in exclude:files.append(payload_record(name))
manifest={'schema':'whole-actual-review-output-manifest-v1','created_utc':now,'root':str(O),'hash_algorithm':'sha256','exhaustive':True,'excluded_final_files':['output-manifest.json','receipt.json'],'acyclic_rule':'Hash every payload file recursively. The final receipt binds this manifest and the review; neither final seal hashes itself.','file_count':len(files),'total_payload_bytes':sum(x['bytes'] for x in files),'files':files}
write('output-manifest.json',manifest)
identity=load(O/'identity.json');scope=load(O/'scope.json')
check_names=['bindings.json','metadata-final.json','normal-report-check.json','custody.json','ot02-display.json','jc04-exact.json','supplement.json','ot04-exact.json','fidelity-final.json','page-coverage.json','scope.json','endstate.json','failed-attempts.md']
receipt={
 'schema':'whole-actual-report-review-receipt-v1','completed_utc':now,
 'verdict':'PASS','full_scope':True,'final_unconditional_vote':'PASS','complete':True,
 'blocking_findings':[],'conditions':[],'required_remaining':[],
 'reviewer':identity,
 'launch_task':launch,'common_task':common,'publication_inputs':subject,'actual_PDF':dict(pdf,pages=1427),
 'launch_task_sha256':launch['sha256'],'common_task_sha256':expected_common,'publication_inputs_sha256':expected_subject,'pdf_sha256':expected_pdf,
 'review':payload_record('review.md'),'review_sha256':H((O/'review.md').read_bytes()),
 'output_manifest':payload_record('output-manifest.json'),'output_manifest_sha256':H((O/'output-manifest.json').read_bytes()),
 'manifest_payload_files':len(files),'manifest_payload_bytes':manifest['total_payload_bytes'],
 'independent_checks':[payload_record(name) for name in check_names],
 'coverage':{'scientific_populations':scope['scientific_population_coverage'],'working_and_index_bindings':7810,'canonical_artifacts':35,'private_originals':5625,'superseded_bindings':7602,'protected_files_unchanged_unstaged':476,'required_current_pages':required,'required_pages_count':88,'all_required_pages_visually_viewed':True,'all_new_scientific_and_composition_sections_complete':True,'unchanged_history':scope['unchanged_history_method']},
 'actions':{'writes_only':str(O),'children':0,'consultation':False,'concurrent_fresh_review_read':False,'shared_report_source_index_ref_mutation':False,'native_or_source_builds':False,'native_tests_solvers_or_benchmarks':False,'saved_scientific_producer_checker_or_captured_calculator_execution':False,'ordinary_report_source_checker_executed':True,'own_stdlib_metadata_and_exact_fixture_execution':True,'ordinary_PDF_tools_and_visual_inspection':True,'publication_DATA_admission_or_code_release_action':False},
 'limits':['Supplied inherited runtime identity is not a provider-signed attestation.','Unchanged historical publication/source authority is authenticated and assessed in its current role; this is not a new global dependency or bug-free qualification.','No missing actual-server activation, runtime, optimum, native-cut or full-family implication evidence is inferred.','All 88 required affected current pages were visually inspected; no claim to visual inspection of all 1427 pages.','Own reader failures and transient exploration limits are disclosed in failed-attempts.md.'],
 'authority_boundary':'This is only the complete unconditional A2 whole-actual-report review vote for the exact corrected R2 subject. ROOT retains the second matching whole vote, publication, official OT02 DATA/admission and separate code release.',
 'self_hash':None,'acyclic_note':'No self-hash. output-manifest.json excludes only itself and this final receipt.',
 'stop':'Review complete; STOP.'}
write('receipt.json',receipt)
print(json.dumps({'verdict':'PASS','full_scope':True,'reviewer_id':identity['reviewer_id'],'payload_files':len(files),'payload_bytes':manifest['total_payload_bytes'],'review_sha256':receipt['review_sha256'],'output_manifest_sha256':receipt['output_manifest_sha256'],'receipt_sha256':H((O/'receipt.json').read_bytes())},indent=2))
