from pathlib import Path
import json,subprocess,hashlib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');T=B/'bt11-dc02-publication-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
files=json.loads((T/'publication-files.json').read_text())['files'];prot=json.loads((B/'preserved-worktree.json').read_text())['files']
assert not git('diff','--cached','--name-only')
subprocess.run(['git','-C',str(R),'--literal-pathspecs','add','-f','--pathspec-from-file='+str(T/'whitelist.nul'),'--pathspec-file-nul'],check=True)
staged={s.decode() for s in git('diff','--cached','--name-only','-z').split(b'\0') if s};assert staged<=set(files);assert not staged.intersection(prot)
entries=git('ls-files','--stage','-z','--',*files)
got={}
for rec in entries.split(b'\0'):
 if not rec:continue
 info,path=rec.split(b'\t',1);mode,blob,stage=info.split();assert stage==b'0';got[path.decode()]=blob.decode()
for f,x in files.items():assert got[f]==x['Git_blob'],f
for f,h in prot.items():assert hashlib.sha256((R/f).read_bytes()).hexdigest()==h,f
# Whitespace check authored prose/wrappers only; exact imported scientific sources keep their original bytes.
paths=[f for f in files if (f.startswith('report/chapters/') or f in ['report/main.tex','report/README.md']) and '/evidence/bt11-dc02-' not in f]
with (T/'authored-whitespace-check.log').open('wb') as log:subprocess.run(['git','-C',str(R),'diff','--cached','--check','--',*paths],stdout=log,stderr=subprocess.STDOUT,check=True)
(T/'staged-verification.json').write_text(json.dumps({'status':'PASS','whitelist':len(files),'staged_changed_paths':len(staged),'every_whitelist_index_blob_exact':True,'protected_exact_UNSTAGED':476,'only_authored_whitespace_check':True},indent=2)+'\n')
print('STAGED_PASS',len(staged))
