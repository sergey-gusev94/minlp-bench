from pathlib import Path
import json,hashlib,subprocess,shutil,os,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-three-DATA-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
a=json.loads((D/'composed-application.json').read_text());assert git('rev-parse','HEAD').decode().strip()==a['required_report_HEAD'];assert not git('diff','--cached','--name-only')
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];old=json.loads((R/'report/data/four-family-correction-actual-integration-20261031/locator-correction/actual-input-binding.json').read_text());ops=a['operations'];targets={x['target'] for x in ops};assert len(targets)==len(ops) and not targets.intersection(prot)
for f,x in prot.items():assert h(R/f)==x,f
for f,x in old['source_inputs'].items():assert h(R/f)==x['sha256'],f
links={x['target'] for x in ops if x['kind']=='symlink'}
for x in ops:
 p=R/x['target'];src=D/x['source'];assert not any(str(q.relative_to(R)) in links for q in p.parents if q.is_relative_to(R)),x['target'];assert not any(q.is_symlink() for q in p.parents if q.is_relative_to(R))
 if x['before_sha256'] is None:assert not p.exists() and not p.is_symlink(),p
 else:assert h(p)==x['before_sha256'],p
 raw=os.readlink(src).encode() if x['kind']=='symlink' else src.read_bytes();assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256']
entry={'parent_HEAD':a['required_report_HEAD'],'prior_source_inputs':old['source_inputs'],'prior_pdf_sha256':h(R/'report/main.pdf'),'protected_exact_UNSTAGED':476,'all_operation_guards_checked_before_write':True,'before_files':{x['target']:{'bytes':(R/x['target']).stat().st_size,'sha256':h(R/x['target'])} for x in ops if x['before_sha256']}}
(D/'entry.json').write_text(json.dumps(entry,indent=2)+'\n')
for x in ops:
 p=R/x['target'];p.parent.mkdir(parents=True,exist_ok=True)
 if x['before_sha256'] is not None:
  q=D/'preimages'/x['target'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 if x['kind']=='symlink':p.symlink_to(x['link_target'])
 else:shutil.copy2(D/x['source'],p)
for x in ops:
 p=R/x['target'];raw=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();assert hashlib.sha256(raw).hexdigest()==x['sha256']
for f,x in prot.items():assert h(R/f)==x,f
print('APPLIED',len(ops))
