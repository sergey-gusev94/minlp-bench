"""Add independent publication audit and verify final exact commit inputs."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/ot02-jc04-side-count-correction-r2';A=D/'independent';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_bytes())
def dump(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
assert sha(A/'receipt.json')=='aea821272c36272cff6a9e8c50efd6621d14250017cdb2da330fc8184e0cd36e';v=j(A/'receipt.json');m=j(A/'output-manifest.json');assert v['verdict']=='PASS' and v['complete'] and not v['blocking_findings'] and not v['conditions'] and v['independent_checks']==61
assert sha(A/'output-manifest.json')==v['output_manifest']['sha256']=='5fa11709d07c306243d7fc24f59c206626b31bd323d8f27a884dab625f8c1a9b';assert sha(A/'review.md')==v['review']['sha256']
for x in m['files']:assert (A/x['path']).stat().st_size==x['bytes'] and sha(A/x['path'])==x['sha256']
actual={p.relative_to(A).as_posix() for p in A.rglob('*') if p.is_file()};assert actual=={x['path'] for x in m['files']}|{'receipt.json','output-manifest.json'}
owned=set(j(D/'publication-paths.json'));transport=[]
for p in sorted(A.rglob('*')):
 if not p.is_file():continue
 q=N/'publication-preflight'/p.relative_to(A);q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();shutil.copyfile(p,q);owned.add(q.relative_to(R).as_posix());transport.append({'original':str(p),'path':q.relative_to(R).as_posix(),'bytes':q.stat().st_size,'sha256':sha(q)})
p=N/'publication-preflight/transport.json';dump(p,{'scope':'Entire independent61check final publication audit; not a new whole-actual/source/DATA vote.','files':transport});owned.add(p.relative_to(R).as_posix())
p=N/'post-review-controls/finalize-staging.py';assert not p.exists();shutil.copyfile(D/'finalize-staging.py',p);owned.add(p.relative_to(R).as_posix())
closeout={'status':'PASS_ROOT_ACCEPTED_TWO_WHOLE_ACTUAL_AND_INDEPENDENT_PUBLICATION_PREFLIGHT','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'gate_sha256':sha(N/'root-integration.json'),'subject_sha256':sha(N/'publication-inputs.json'),'PDF_sha256':sha(R/'report/main.pdf'),'independent_preflight_receipt_sha256':sha(A/'receipt.json'),'independent_preflight_manifest_sha256':sha(A/'output-manifest.json'),'independent_preflight_original_files':len(actual),'all_fresh_review_original_files':1668,'original_review_transport_records':len(j(N/'actual-reviews/transport.json')['files']),'transport_count_note':'prepare-2.log reports1694copies including four later ROOT preparation-history/script copies; the serialized original transport has1690records. Those four additional controls are separately verified in the final owned-index whitelist and independent preflight. No fresh review output is missing.','source_registry_counts_canonical_PDF_unchanged':True,'old_failed_and_interrupted_votes_preserved_not_transferred':True,'source_epoch_cutoff':'Later JC01 source/measurement proposal and cancellation diagnostic remain outside frozen report science.','official_DATA_performance_or_admission':False,'new_code_release':False,'publication_state':'Accepted for commit/push; post-push Git/remote verification is outside this noncircular precommit record.'}
p=N/'publication-closeout.json';dump(p,closeout);owned.add(p.relative_to(R).as_posix())
protected=j(B/'preserved-worktree.json')['files'];assert not owned&set(protected) and all(sha(R/p)==h for p,h in protected.items());assert sha(N/'root-integration.json')=='d89a66f82b26d78b5b566e10124910d849ddf05a9e6b27170b6c50455cb36770'
path=D/'final-stage.nul';path.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(owned)));subprocess.run(['git','--literal-pathspecs','-C',str(R),'add','-f','--pathspec-from-file='+str(path),'--pathspec-file-nul'],check=True)
staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))-{''};assert staged==owned and not staged&set(protected)
expected={name:sha(R/name) for name in owned};subject=j(N/'publication-inputs.json');sc=j(R/subject['staged_active_checker']['path'])
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for name,h in subject[group].items():assert name not in expected or expected[name]==h;expected[name]=h
for name,h in sc['staged_report_reads'].items():assert name not in expected or expected[name]==h;expected[name]=h
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,h in sorted(expected.items()):
 proc.stdin.write((':'+name+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().rsplit(' ',2);assert len(header)==3 and header[1]=='blob';raw=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n';assert hashlib.sha256(raw).hexdigest()==h==sha(R/name),name
proc.stdin.close();assert proc.wait()==0
assert all((R/name).stat().st_size<100*1024*1024 for name in owned);assert git('rev-parse','HEAD').decode().strip()=='b88359fc660a6f595e92334c5240b6a87ca0bff8'
dump(D/'publication-paths.json',sorted(owned));dump(D/'final-stage-check.json',{'status':'PASS_FINAL_EXACT_PUBLICATION_INDEX','owned_staged_changed_paths':len(owned),'working_index_bindings_verified':len(expected),'protected476_unchanged_unstaged':True,'gate_sha256':sha(N/'root-integration.json'),'subject_sha256':sha(N/'publication-inputs.json'),'PDF_sha256':sha(R/'report/main.pdf'),'publication_complete':False});print((D/'final-stage-check.json').read_text())
