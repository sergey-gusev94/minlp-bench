from pathlib import Path
import hashlib,json,os,subprocess,difflib,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
U=Path(__file__).parent.parent; O=Path(__file__).parent/'attempt03'; O.mkdir(); (O/'streams').mkdir(); P=B/'ROOT-bt11-dc07-adoptions-and-followups-20261101/dc07-private-report'; R=Path('/home/sgusev/worktrees/minlp-campaign-report'); H=Path('/home/sgusev/repo/minlp-bench')
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; ENV['GIT_OPTIONAL_LOCKS']='0'
records=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def put(n,x):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:f.write(json.dumps(x,indent=2,ensure_ascii=False,default=str)+'\n')
def read(p):
 p=Path(p); assert p.is_absolute() and p.resolve(strict=True)==p,p
 b=p.read_bytes();records.append(dict(path=str(p),bytes=len(b),sha256=sha(b)))
 return b
def J(p):return json.loads(read(p))
def cmd(n,args,cwd=R):
 p=subprocess.run(args,cwd=cwd,env=ENV,capture_output=True)
 for ext,v in [('stdout',p.stdout),('stderr',p.stderr)]:
  with (O/'streams'/f'{n}.{ext}').open('xb') as f:f.write(v)
 put('streams/'+n+'.receipt.json',dict(args=args,cwd=cwd,returncode=p.returncode));return p
try:
 task=read(U.parent/'TASK.md');assert sha(task)=='dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'
 m=J(P/'MANIFEST.json');assert sha((P/'MANIFEST.json').read_bytes())=='d11629a3a67b2dfed14476987cc3b77d620c24e4b1dbca5505d183c8b67fbc99'
 checks=[]
 for e in m['files']:
  p=P/e['path'];b=read(p);assert len(b)==e['bytes'] and sha(b)==e['sha256'],p
  checks.append(dict(absolute_path=p,**e))
 put('proposal-387-exact.json',checks)
 a=J(P/'application-map-complete.json');rec=J(P/'recovery-map-complete.json');assert len(a['files_create_only'])==129
 applied=J(U/'dc07-report-application-01/applied.json');prepared=J(U/'dc07-report-application-01/prepared.json');c=[]
 for e in a['files_create_only']:
  target=e['target'];source=read(P/e['source']);post=read(U/'dc07-report-application-01/postimages'/target);live=read(R/target)
  assert sha(source)==e['sha256']==sha(post)==applied[target] and prepared[target]['before'] is None
  assert prepared[target]['after']['sha256']==e['sha256']
  if live!=source:assert target=='report/chapters/dc07-scflp-affine-residual-obstruction-complete.tex'
  recovery=next(x for x in rec['payload_recovery'] if x['target']==target);assert recovery['sha256']==e['sha256']
  c.append(dict(target=target,proposal_sha=sha(source),live_sha=sha(live),exact=live==source,preimage=prepared[target]['before']))
 put('129-application-recovery-live.json',c)
 for e in a['immutable_science_guards']:assert sha(read(Path(e['path'])))==e['sha256']
 put('four-immutable-old-science-guards.json',a['immutable_science_guards'])
 edits=[]
 for target in ['report/main.tex','report/chapters/development-status.tex','report/chapters/dc07-scflp-affine-residual-obstruction-complete.tex']:
  before=read(U/'dc07-report-edit-01/preimages'/target).decode();after=read(U/'dc07-report-edit-01/postimages'/target).decode();live=read(R/target).decode()
  assert after==live or (target=='report/main.tex' and after.replace('data/bt11-publication-20261101/current-final-conclusion-status','data/dc07-publication-20261101/current-final-conclusion-status')==live)
  diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='preimage/'+target,tofile='postimage/'+target))
  edits.append(dict(path=target,before_sha=sha(before.encode()),after_sha=sha(after.encode()),diff=diff))
  if target.endswith('main.tex'):assert after==before.replace(a['edits'][0]['anchor'],a['edits'][0]['anchor']+a['edits'][0]['insert'])
  if target.endswith('development-status.tex'):assert after==before.replace(a['edits'][1]['anchor'],a['edits'][1]['anchor']+a['edits'][1]['insert'])
  if 'obstruction-complete' in target:assert after==before.replace('/tex-v2/editorial}', '/tex-v2/editorial-current}')
 put('exact-semantic-edit-diffs.json',edits)
 subject=J(U/'dc07-actual-review-subject-01.json');owned=J(U/'dc07-owned-with-build.json');subject_checks=[]
 assert set(subject['files'])==set(owned)
 for n,e in subject['files'].items():
  b=read(R/n);assert sha(b)==e['sha256'] and len(b)==e['bytes'],n
  subject_checks.append(dict(path=n,**e))
 put('subject-authentication.json',subject_checks)
 for n in ['report/main.pdf',str(U/'final-main-build-06/pass-03/main.pdf')]:
  p=R/n if not n.startswith('/') else Path(n);assert sha(read(p))=='e87ae8e04150cd138023c41fb04a5d319c1151e84f0b897ec1697fee61e21fbf'
 prot=J(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'));orig=[]
 for n,h in prot['files'].items():
  b=read(R/n);assert sha(b)==h,n;orig.append(dict(path=n,bytes=len(b),sha256=h))
 assert len(orig)==476
 put('initial-originals476.json',orig)
 graph=J(P/'bindings/input-dependency-graph-v1.json');put('dependency-shapes.json',{k:(len(v),str(v)[:1700]) for k,v in graph.items()})
 for d in ['dc07-report-application-01','dc07-report-edit-01','final-main-build-06']:
  for q in sorted((U/d).rglob('*')):
   if q.is_file():read(q)
 for q in [B/'ROOT-dc07-report-and-bt11-audit-intake-20261101/ROOT-intake-verification.json',P/'HANDOFF.md',P/'execution-and-recovery.md',P/'failures-and-limits.json']:read(q)
 cmd('qpdf-check',['qpdf','--check',str(R/'report/main.pdf')]);cmd('pdfinfo',['pdfinfo',str(R/'report/main.pdf')])
 cmd('fresh-main-text',['pdftotext','-layout',str(R/'report/main.pdf'),str(O/'main-layout.txt')])
 print('Authenticated 387 proposal members,129 creates,4 science guards,subject,476 originals. No loader necessary.')
finally:put('reader01-inputs.json',records)
