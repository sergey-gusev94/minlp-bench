"""ROOT accepts one complete exact-input whole-report vote, without publication."""
from pathlib import Path,PurePosixPath
import datetime,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=Path(__file__).parent;P=B/'final-actual-reviews-ot02-jc04-side-correction-r2/b';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/ot02-jc04-side-count-correction-r2'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_bytes())
def dump(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
v=j(P/'receipt.json');m=j(P/'output-manifest.json');assert v['verdict']=='PASS' and v['full_scope'] and v['coverage_complete'] and not v['blocking_findings'] and not v['conditions'];assert v['work_alone'] and not v['children'] and not v['consultation'] and not v['concurrent_fresh_review_read']
assert v['publication_inputs']['sha256']==sha(N/'publication-inputs.json')=='6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757'
assert v['actual_PDF']['sha256']==sha(R/'report/main.pdf')=='cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'
assert v['common_task']['sha256']==sha(N/'ROOT-checks/WHOLE-actual-review-task.txt')=='4ce3be8705e94c1a9f8e5309429adfbc8bda48cb72b10d50bea6873bb29b72b4'
assert v['launch_task']['sha256']==sha(Path(v['launch_task']['path'])) and v['common_task']['entire_task_read'] and v['launch_task']['entire_task_read']
assert v['report']['sha256']==sha(P/'review.md')=='992faa9a5d1483d842753eb9803b0c04b3d7b1576d98c42caf58e409bd923319'
assert v['output_manifest']['sha256']==sha(P/'output-manifest.json')=='ff583e50a620d98667e82239e5193f817a753647c424166e69933cf836b8957b'
assert len(m['files'])==v['output_manifest']['payload_files']==1334 and set(m['excluded_exact_top_level'])=={'output-manifest.json','receipt.json'}
names=[];total=0
for x in m['files']:
 name=x['path'];path=PurePosixPath(name);assert not path.is_absolute() and '..' not in path.parts;names.append(name);p=P/name;assert p.is_file() and p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],name;total+=x['bytes']
assert len(set(names))==len(names)
actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()};assert actual==set(names)|set(m['excluded_exact_top_level'])
assert v['coverage']['sha256']==sha(P/'coverage.json')
c=j(P/'coverage.json');assert v['coverage']['all_88_current_affected_pages_visually_viewed'] and v['coverage']['all_new_scientific_and_composition_scope_assessed'];assert not any(v['conduct'][k] for k in ['shared_mutations','source_index_ref_PR_workflow_default_tag_baseline_actions','native_executions','retained_scientific_executions'])
subject=j(N/'publication-inputs.json');sc=j(R/subject['staged_active_checker']['path']);expected={}
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:expected.update(subject[group])
expected.update(sc['staged_report_reads']);assert len(expected)==7810
for name,h in expected.items():assert sha(R/name)==h,name
expected[(N/'publication-inputs.json').relative_to(R).as_posix()]=sha(N/'publication-inputs.json')
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,h in expected.items():
 proc.stdin.write((':'+name+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().rsplit(' ',2);assert len(header)==3 and header[1]=='blob',(name,header);data=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n';assert hashlib.sha256(data).hexdigest()==h,name
proc.stdin.close();assert proc.wait()==0
protected=j(B/'preserved-worktree.json')['files'];assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items());staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))-{''};assert not staged&set(protected)
files=[{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)} for p in [P/'review.md',P/'output-manifest.json',P/'receipt.json',P/'coverage.json']]
out={'schema':1,'status':'PASS_ROOT_ACCEPTED_ONE_COMPLETE_B3_WHOLE_ACTUAL_VOTE','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer':v['reviewer_id'],'verdict':'PASS','full_scope':True,'no_blocking_findings_or_conditions':True,'payload_files':1334,'physical_output_files':len(actual),'payload_bytes':total,'all_output_members_hashed':True,'working_and_index_bindings_unchanged':len(expected),'protected476_unchanged_unstaged':True,'subject_sha256':sha(N/'publication-inputs.json'),'actual_PDF_sha256':sha(R/'report/main.pdf'),'all88visual_coverage_and_complete_scientific_scope':True,'files':files,'second_identical_subject_complete_vote':'PENDING_NOTIFICATION_AND_ROOT_INTAKE','publication':False,'official_DATA_or_admission_or_speed_judgment':False,'new_code_release':False,'merge_or_default_tag_baseline_change':False,'earlier_failed_votes_not_transferred':True}
dump(D/'receipt.json',out);print(json.dumps(out,indent=2))
