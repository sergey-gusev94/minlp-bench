from pathlib import Path
import hashlib,json,os,subprocess,shutil,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report'); D=B/'report-bt11-dc02-proposal-20261031'
HEAD='2f11576658e1530b344c488e4b1d0f5e78abfb66'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,j):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
def copy(p,n):
 q=D/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
def git(*args): return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args])
checks=[]
def check(n,v):
 checks.append({'check':n,'pass':bool(v)});dump('intake/checks.json',checks);assert v,n
T=B/'bt11-dc02-report-proposal-task-20261031/TASK.md';check('task',h(T)=='48d3984ca766c992e48e7b594ded9c326c784ee48eefd97df284b49b90450fc8');copy(T,'context/TASK.md')
pub=B/'correction-dc10-publication-20261031/remote-publication.json';j=json.loads(pub.read_text());check('publication',j['status']=='PUBLISHED_UNMERGED' and j['head']==HEAD);copy(pub,'context/remote-publication.json');check('HEAD',git('rev-parse','HEAD').decode().strip()==HEAD)
C=R/'report/data/correction-dc10-actual-integration-20261031'
check('gate',h(C/'root-integration.json')=='75b48e6cc98eabd8465fc9537be8e15770fd5a61bd0605489943a18b83bc2e44');check('PDF',h(R/'report/main.pdf')=='a341f49adc3e0eeff1dde4201761c2698ff2d71ce2a918b348a5945ab021aa89')
for p,n in [(R/'PROTOCOL.md','PROTOCOL.md'),(R/'report/main.tex','main.tex'),(R/'report/preamble/ot05-calibration.tex','preamble/ot05-calibration.tex'),(C/'root-integration.json','root-integration.json'),(C/'work-remaining.json','work-remaining.json'),(C/'local-heavy-captures.json','local-heavy-captures.json'),(B/'preserved-worktree.json','preserved-worktree.json')]: copy(p,'context/'+n)
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];check('476 protected',len(pro)==476)
for n,v in pro.items():check('protected '+n,h(R/n)==v)
staged=git('diff','--cached','--name-only','-z');check('index empty',staged==b'')
idx=Path(git('rev-parse','--git-path','index').decode().strip());idx=idx if idx.is_absolute() else R/idx
state={'HEAD':HEAD,'index_path':str(idx),'index_sha256':h(idx),'status_hex':git('status','--porcelain=v1','-z','--untracked-files=all').hex(),'protected':pro,'authorities':{}}
for n in ['PROTOCOL.md','README.md','report/main.tex','report/main.pdf','report/README.md','report/decisions.csv','report/data/correction-dc10-actual-integration-20261031/work-remaining.json','report/data/correction-dc10-actual-integration-20261031/root-integration.json']:
 state['authorities'][n]=h(R/n)
dump('guards/before.json',state)
for family,name,manifests in [('BT11','laminar-derivative-screening',{'core-manifest.json':'b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983','seal.json':None}),('DC02','ordered-scalar-guard-network',{'content-manifest.json':'4eb026fbc607781278438204bc79475fadf32a7d5fc4ee2adc1f9f6785263bdc','packet-manifest.json':'81bf75633813dee3c7789f68545297439d749506d350a846b182e7b55af22530'})]:
 root=B/'theory'/name
 physical=[p for p in root.rglob('*') if p.is_file()];dump('intake/'+family+'-physical.json',[{'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':h(p)} for p in sorted(physical)])
 for m,expected in manifests.items():
  if expected:check(family+' '+m,h(root/m)==expected)
  j=json.loads((root/m).read_text());rows=j['files'];check(family+' '+m+' unique',len({r['path'] for r in rows})==len(rows))
  for r in rows:check(family+' '+m+' '+r['path'],(root/r['path']).stat().st_size==r['bytes'] and h(root/r['path'])==r['sha256'])
  if family=='BT11' and m=='seal.json':check('BT11 208 sealed and control separately',len(rows)==208 and {r['path'] for r in rows}=={str(p.relative_to(root)) for p in physical}-{'seal.json'})
 if family=='DC02':check('DC02 complete packet coverage',{r['path'] for r in rows}=={str(p.relative_to(root)) for p in physical}-{'packet-manifest.json','seal.json'})
 for who in ['A','B']:
  binding='reviews/'+who+('/binding.json' if family=='BT11' else '/final-review.json');review='reviews/'+who+('/final.md' if family=='BT11' else '/final-review.md');j=json.loads((root/binding).read_text());key='core_manifest_sha256' if family=='BT11' else 'content_manifest_sha256';check(family+' '+who+' final subject',j[key]==manifests['core-manifest.json' if family=='BT11' else 'content-manifest.json']);check(family+' '+who+' PASS',j.get('status',j.get('disposition'))=='PASS')
  if family=='BT11':check(family+' '+who+' review hash',h(root/review)==j['review_sha256'])
  else:
   seal=json.loads((root/'seal.json').read_text());check(family+' '+who+' review prose hash',h(root/review)==seal['reviews'][who]['markdown_sha256']);check(family+' '+who+' binding hash',h(root/binding)==seal['reviews'][who]['json_sha256'])
 receipts=['inputs/origins.json','inputs/additional-origins.json'] if family=='BT11' else ['inputs/capture-index.json','inputs/source-index.json']
 origins=[]
 for rec in receipts:
  for r in json.loads((root/rec).read_text()):
   n=r.get('copy',r.get('path'));p=root/n;check(family+' receipt '+n,p.stat().st_size==r['bytes'] and h(p)==r['sha256']);origin=r.get('original',r.get('origin'));entry={'receipt':rec,'path':n,'sha256':h(p),'origin':origin}
   if r.get('git_blob') or r.get('blob'):
    blob=r.get('git_blob',r.get('blob'));b=p.read_bytes();check(family+' blob '+n,hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob)
    repo=r.get('repo',origin.split('@')[0] if origin else None);ob=subprocess.check_output(['git','--no-optional-locks','-C',repo,'cat-file','blob',blob]);check(family+' immutable object '+n,ob==b);entry['immutable_blob_verified']=True
   elif origin and origin.startswith('/') and '@' not in origin:
    check(family+' physical original '+n,Path(origin).is_file() and h(Path(origin))==r['sha256']);entry['physical_original_verified']=True
   else:entry['scope']='Captured receipt authenticated; provenance command is not executed.'
   origins.append(entry)
 dump('intake/'+family+'-origins.json',origins)
dump('intake/result.json',{'status':'PASS','checks':len(checks),'fresh_stdlib_metadata_only':True,'saved_scientific_programs_executed_or_imported':False,'new_SOURCE_DATA_native_authority':False,'whole_report_review':False})
print('PASS',len(checks),'metadata checks')
