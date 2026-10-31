from pathlib import Path
import json,hashlib,subprocess,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');T=B/'final-three-DATA-publication-20261031';N=R/'report/data/final-three-DATA-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
def dump(p,z):p.write_text(json.dumps(z,indent=2)+'\n')
old=json.loads((T/'publication-files.json').read_text());files=old['files'];prot=json.loads((B/'preserved-worktree.json').read_text())['files'];raw=git('diff','--cached','--name-only','-z');staged={q.decode() for q in raw.split(b'\0') if q};assert staged<=set(files) and not staged.intersection(prot)
# Preserve already-approved exact body bytes. The only whitespace finding is a source trailing blank line.
assert (T/'authored-whitespace-check.log').read_text()=='report/chapters/evidence/dc05-complete-body.tex:810: new blank line at EOF.\n'
bodies={'report/chapters/evidence/jc10-complete-body.tex':'846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49','report/chapters/evidence/dc05-complete-body.tex':'2aa82d12c780f6f16c77636c3c0ba65be24b54ff6d8d4fc42980769baf9b717b','report/chapters/evidence/dc09-complete-body.tex':'fce2e6e81e47bc568746a1355a079693d09edf3070c51670d197b52ab862b396'}
for f,x in bodies.items():assert h(R/f)==x
paths=[f for f in files if f not in bodies and (f.startswith('report/chapters/') or f in ['report/main.tex','report/README.md'])]
with (T/'authored-whitespace-final.log').open('wb') as log:subprocess.run(['git','-C',str(R),'diff','--cached','--check','--',*paths],stdout=log,stderr=subprocess.STDOUT,check=True)
O=N/'ROOT-publication/stage-scope';assert not O.exists();O.mkdir(parents=True)
for name in ['stage_verify.py','stage.log','authored-whitespace-check.log','finish_stage.py','authored-whitespace-final.log']:shutil.copy2(T/name,O/name)
shutil.copy2(N/'root-integration.json',O/'root-integration-before-stage-scope.json');shutil.copy2(T/'publication-files.json',O/'publication-files-before-stage-scope.json')
explanation={'scope':'Only authored report text receives whitespace normalization checks; frozen complete scientific bodies retain exact reviewed bytes.','original_finding':'DC05 exact body has a trailing blank line.','body_sha256':bodies,'all_authored_whitespace_checks_pass':True,'no_source_PDF_math_DATA_or_review_change':True,'failed_stage_program_log_retained':True}
dump(O/'explanation.json',explanation);gate=json.loads((N/'root-integration.json').read_text());gate['staging_whitespace_scope']=explanation;dump(N/'root-integration.json',gate)
whitelist=set(files)|{str(p.relative_to(R)) for p in O.rglob('*') if p.is_file()};(T/'whitelist.nul').write_bytes(b''.join(f.encode()+b'\0' for f in sorted(whitelist)))
# Stage only the small inert additions and updated ROOT gate; prior exact index entries remain intact.
newpaths={str(p.relative_to(R)) for p in O.rglob('*') if p.is_file()}|{str((N/'root-integration.json').relative_to(R))};(T/'stage-metadata.nul').write_bytes(b''.join(f.encode()+b'\0' for f in sorted(newpaths)));subprocess.run(['git','-C',str(R),'--literal-pathspecs','add','-f','--pathspec-from-file='+str(T/'stage-metadata.nul'),'--pathspec-file-nul'],check=True)
newfiles={}
for f in sorted(whitelist):
 p=R/f;b=p.read_bytes();newfiles[f]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'Git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),'kind':'file'}
got={}
for rec in git('ls-files','--stage','-z','--',*newfiles).split(b'\0'):
 if rec:
  info,path=rec.split(b'\t',1);mode,blob,stage=info.split();assert stage==b'0';got[path.decode()]=(mode.decode(),blob.decode())
for f,x in newfiles.items():assert got[f][1]==x['Git_blob'] and got[f][0]==('100755' if (R/f).stat().st_mode&0o111 else '100644'),f
staged={q.decode() for q in git('diff','--cached','--name-only','-z').split(b'\0') if q};assert staged<=whitelist and not staged.intersection(prot)
for f,x in prot.items():assert h(R/f)==x
old.update(files=newfiles,gate_sha256=h(N/'root-integration.json'));dump(T/'publication-files.json',old)
dump(T/'staged-verification.json',{'status':'PASS_EXACT_INDEX_AND_AUTHORED_WHITESPACE','whitelist':len(newfiles),'staged_changed_paths':len(staged),'all_index_blobs_and_modes_exact':True,'protected_exact_UNSTAGED':476,'scientific_body_EOF_preserved':True,'authored_whitespace_pass':True})
print('FINAL_STAGED_PASS',len(staged),h(N/'root-integration.json'))
