"""Stage only the explicit ROOT publication whitelist; keep476 originals unstaged."""
from pathlib import Path
import hashlib,json,subprocess,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/ot02-jc04-side-count-correction-r2';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_bytes())
def dump(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
owned=set(j(D/'publication-paths.json'));protected=j(B/'preserved-worktree.json')['files'];assert not owned&set(protected)
oldstaged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))-{''};assert oldstaged<=owned
for name in owned:assert (R/name).is_file() and (R/name).stat().st_size<100*1024*1024,name
tracked=set(git('diff','--name-only','b88359fc660a6f595e92334c5240b6a87ca0bff8','-z').decode().split('\0'))-{''};untracked=set(git('ls-files','--others','--exclude-standard','-z').decode().split('\0'))-{''};assert not tracked-owned-set(protected) and not untracked-owned-set(protected)
assert all(sha(R/p)==h for p,h in protected.items())
def stage(names):
 path=D/'stage.nul';path.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(names)));subprocess.run(['git','--literal-pathspecs','-C',str(R),'add','-f','--pathspec-from-file='+str(path),'--pathspec-file-nul'],check=True)
stage(owned)
# Copy the fully inspected prior checker, changing only output directory via __file__.
shutil.copyfile(B/'report-ot02-jc04-side-correction-r2/check-staged.py',D/'check-staged.py');r=subprocess.run(['python3','-B',str(D/'check-staged.py')],capture_output=True,text=True,cwd=R);(D/'staged-check.stdout').write_text(r.stdout);(D/'staged-check.stderr').write_text(r.stderr);r.check_returncode();v=j(D/'staged-check.json');assert v['status']=='PASS'
for name in ['stage-publication.py','check-staged.py','staged-check.json','staged-check.stdout','staged-check.stderr','prepare-2.log']:
 p=N/'post-review-controls/ROOT-publication'/name;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();shutil.copyfile(D/name,p);owned.add(p.relative_to(R).as_posix())
stage(owned);staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))-{''};assert staged<=owned and not staged&set(protected) and all(sha(R/p)==h for p,h in protected.items())
# Bind current index to every owned file, including all new administrative controls.
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name in sorted(owned):
 proc.stdin.write((':'+name+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().rsplit(' ',2);assert len(header)==3 and header[1]=='blob';raw=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n';assert hashlib.sha256(raw).hexdigest()==sha(R/name),name
proc.stdin.close();assert proc.wait()==0
dump(D/'publication-paths.json',sorted(owned));dump(D/'staged-publication.json',{'status':'PASS_ROOT_STAGED_PUBLICATION','owned_paths':len(owned),'staged_changed_paths':len(staged),'every_owned_working_and_index_byte_compared':True,'source_subject_sha256':sha(N/'publication-inputs.json'),'PDF_sha256':sha(R/'report/main.pdf'),'ROOT_gate_sha256':sha(N/'root-integration.json'),'protected476_unchanged_unstaged':True,'normal_staged_checker_PASS':True,'staged_checker_reads':len(v['staged_report_reads']),'new_official_DATA_or_admission_or_code_release':False,'publication_complete':False})
print((D/'staged-publication.json').read_text())
