"""ROOT exact intake of the second complete whole-actual vote."""
from pathlib import Path
import hashlib,json,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=Path(__file__).parent;P=B/'final-actual-reviews-ot02-jc04-side-correction-r2/a';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/ot02-jc04-side-count-correction-r2'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_bytes())
v=j(P/'receipt.json');m=j(P/'output-manifest.json');assert v['verdict']=='PASS' and v['full_scope'] and v['complete'] and v['final_unconditional_vote']=='PASS' and not v['blocking_findings'] and not v['conditions'] and not v['required_remaining'];ind=v['reviewer']['independence'];assert ind['worked_alone'] and not ind['children'] and not ind['consultation'] and not ind['concurrent_fresh_review_read']
assert v['publication_inputs']['sha256']==sha(N/'publication-inputs.json')=='6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757';assert v['actual_PDF']['sha256']==sha(R/'report/main.pdf')=='cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea';assert v['common_task']['sha256']==sha(N/'ROOT-checks/WHOLE-actual-review-task.txt')=='4ce3be8705e94c1a9f8e5309429adfbc8bda48cb72b10d50bea6873bb29b72b4';assert sha(Path(v['launch_task']['path']))==v['launch_task']['sha256']
assert sha(P/'review.md')==v['review']['sha256']=='644878905bd7c4a85c2094e52b9acad17a4b47bd794dacb921c8a0423bd6f6d5';assert sha(P/'output-manifest.json')==v['output_manifest']['sha256']=='b0dfb01e92685fb5ed9e4d4c247e961b4e3736ac563e6782abc0e7887f553d8e';assert len(m['files'])==v['manifest_payload_files']==330
for x in m['files']:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],x['path']
assert len({x['path'] for x in m['files']})==330;actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()};assert actual=={x['path'] for x in m['files']}|{'output-manifest.json','receipt.json'}
for x in v['independent_checks']:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
assert v['coverage']['required_pages_count']==88 and v['coverage']['all_required_pages_visually_viewed'] and v['coverage']['all_new_scientific_and_composition_sections_complete'];assert set(v['coverage']['required_current_pages'])=={8,*range(12,15),*range(409,414),*range(438,442),*range(449,516),*range(766,774)}
other=j(B/'actual-review-intakes-ot02-jc04-r2/b/receipt.json');assert other['full_scope'] and other['no_blocking_findings_or_conditions'] and other['subject_sha256']==v['publication_inputs']['sha256'] and other['actual_PDF_sha256']==v['actual_PDF']['sha256'] and other['reviewer']!=v['reviewer']['reviewer_id']
subject=j(N/'publication-inputs.json');sc=j(R/subject['staged_active_checker']['path']);expected={}
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:expected.update(subject[group])
expected.update(sc['staged_report_reads']);assert len(expected)==7810
for path,h in expected.items():assert sha(R/path)==h,path
expected[(N/'publication-inputs.json').relative_to(R).as_posix()]=sha(N/'publication-inputs.json')
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for path,h in expected.items():
 proc.stdin.write((':'+path+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().rsplit(' ',2);assert len(header)==3 and header[1]=='blob';data=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n';assert hashlib.sha256(data).hexdigest()==h,path
proc.stdin.close();assert proc.wait()==0
protected=j(B/'preserved-worktree.json')['files'];assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items());staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'));assert not staged&set(protected)
out={'schema':1,'status':'PASS_ROOT_ACCEPTED_SECOND_COMPLETE_A2_WHOLE_ACTUAL_VOTE','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer':v['reviewer']['reviewer_id'],'verdict':'PASS','full_scope':True,'no_blocking_findings_or_conditions':True,'payload_files':330,'physical_output_files':len(actual),'payload_bytes':v['manifest_payload_bytes'],'all_output_members_hashed':True,'working_and_index_bindings_unchanged':len(expected),'protected476_unchanged_unstaged':True,'subject_sha256':sha(N/'publication-inputs.json'),'actual_PDF_sha256':sha(R/'report/main.pdf'),'all88visual_coverage_and_complete_scientific_scope':True,'matching_B3_ROOT_intake':{'path':str(B/'actual-review-intakes-ot02-jc04-r2/b/receipt.json'),'sha256':sha(B/'actual-review-intakes-ot02-jc04-r2/b/receipt.json')},'original_receipt_sha256':sha(P/'receipt.json'),'review_sha256':sha(P/'review.md'),'output_manifest_sha256':sha(P/'output-manifest.json'),'two_identical_subject_complete_votes_verified':True,'publication':False,'official_DATA_or_admission_or_speed_judgment':False,'new_code_release':False,'earlier_failed_votes_not_transferred':True}
(D/'receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
