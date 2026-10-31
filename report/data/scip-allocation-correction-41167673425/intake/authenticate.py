"""New stdlib-only intake authenticator. Never executes retained code."""
from pathlib import Path
import hashlib,json,subprocess,zipfile,io
R=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=R/'scip-allocation-correction-DATA-intake-41167673425'
J=R/'benchmarks/scip-allocation-correction-41167673425'
D=R/'scip-allocation-correction-dispatch-20261031'
S=R/'upstream-fixes/scip-lp-allocation-atomicity'
H=Path('/home/sgusev/repo/minlp-bench')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT='255831890a6a446257916e8f9e2df039976a9456'
checks=[];used=[]
def digest(b):return hashlib.sha256(b).hexdigest()
def save(p,b):
 p=O/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,v):save(p,(json.dumps(v,indent=2,sort_keys=True)+'\n').encode())
def check(label,ok,detail=None):checks.append({'check':label,'pass':bool(ok),'detail':detail})
def use(p,dest):
 b=p.read_bytes();save(Path('inputs')/dest,b);used.append({'original':str(p),'copy':str(Path('inputs')/dest),'bytes':len(b),'sha256':digest(b)});return b
def manifest(root,p,expected=None,copy=False):
 raw=p.read_bytes();v=json.loads(raw)
 if expected:check(str(p)+' hash',digest(raw)==expected,digest(raw))
 entries=v['files'];entries=[dict(path=k,**a) for k,a in entries.items()] if isinstance(entries,dict) else entries
 for a in entries:
  q=root/a['path'];b=q.read_bytes() if q.is_file() else b''
  check(str(q),q.is_file() and len(b)==a['bytes'] and digest(b)==a['sha256'],{'bytes':len(b),'sha256':digest(b)})
  if copy and q.is_file():use(q,Path(root.name)/a['path'])
 return entries
check('TASK hash',digest(use(R/'scip-allocation-correction-DATA-intake-task-20261031/TASK.md',Path('TASK.md')))=='6bde8639d6b4b606b6f34882ce0a54e664f6d0a713c465387cb169da1b28e0cb')
check('J seal hash',digest((J/'CAPTURE-SEAL.json').read_bytes())=='bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa')
e=manifest(J,J/'CAPTURE-MANIFEST.json','2d3a3d4e912ba734f69f6bd27541ab1e04a41c83a3023fb31e04158f292fdbe9')
check('J exact closure',{x['path'] for x in e}|{'CAPTURE-MANIFEST.json','CAPTURE-SEAL.json'}=={str(p.relative_to(J)) for p in J.rglob('*') if p.is_file()})
for p in J.rglob('*'):
 if p.is_file():use(p,Path('J')/p.relative_to(J))
for z in (J/'raw').glob('*.zip'):
 members=[]
 with zipfile.ZipFile(z) as a:
  check(z.name+' CRC all members',a.testzip() is None)
  check(z.name+' unique members',len(a.namelist())==len(set(a.namelist())))
  for i in a.infolist():
   b=a.read(i);check('safe ZIP path '+i.filename,not Path(i.filename).is_absolute() and '..' not in Path(i.filename).parts)
   dest=Path('zip-members')/z.stem/i.filename;save(dest,b)
   members.append({'name':i.filename,'bytes':len(b),'sha256':digest(b),'crc':i.CRC,'copy':str(dest)})
   if z.name.startswith('1303'):check('ZIP extraction '+i.filename,b==(J/'extracted/bench-41167673425'/i.filename).read_bytes())
 js(Path('authentication')/(z.stem+'.members.json'),members)
seal=json.loads((D/'ROOT-dispatch-seal.json').read_text())
manifest(D,D/'ROOT-dispatch-manifest.json',seal['manifest_sha256'],True)
for f in ['ROOT-dispatch-seal.json','ROOT-dispatch-manifest.json']:use(D/f,Path(D.name)/f)
check('dispatch independent seal',digest((D/'independent/seal.json').read_bytes())==seal['independent_seal_sha256'])
i=json.loads((D/'independent/seal.json').read_text());manifest(D/'independent',D/'independent/output-manifest.json',i['manifest_sha256'],True)
for f in ['seal.json','output-manifest.json']:use(D/'independent'/f,Path(D.name)/'independent'/f)
ss=json.loads((S/'SEAL.json').read_text());manifest(S,S/'final-manifest.json',ss['manifest_sha256'])
check('source ready binding',digest((S/'ready.json').read_bytes())==ss['ready_sha256'])
check('source subject binding',digest((S/'subject-manifest.json').read_bytes())==ss['subject_sha256'])
for f in ['SEAL.json','ready.json','subject-manifest.json','final-manifest.json','source-identity.json','remaining-boundaries.md','report.md','attempt-history.md','preservation.json','qualification.json','from-ab5.patch','reviews/a2/review.md','reviews/a2/receipt.json','reviews/b2/review.md','reviews/b2/receipt.json']:
 use(S/f,Path('source-authority')/f)
# Source archive/static files retained only when relevant below, no opaque native copies.
for f in ['bench.py','PROTOCOL.md','README.md','.github/workflows/bench.yml','sets/full.txt','data/minlplib.sha256','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh','env/scip-deps.yml','tests/test_classify.py','tests/test_gap.py','tests/test_parse_scip.py']:
 b=subprocess.run(['git','-C',str(H),'show',COMMIT+':'+f],check=True,capture_output=True).stdout
 save(Path('inputs/harness')/f,b);used.append({'git_commit':COMMIT,'git_path':f,'copy':'inputs/harness/'+f,'bytes':len(b),'sha256':digest(b)})
for f in ['PROTOCOL.md','README.md','report/README.md','report/data/README.md','report/chapters/baselines.tex','report/baselines/execution-and-controls.tex']:
 if (W/f).is_file():use(W/f,Path('report-guidance')/f)
p=json.loads(use(R/'preserved-worktree.json',Path('preserved-worktree.json')))
pr=Path(p['root']);staged=subprocess.run(['git','-C',str(pr),'diff','--cached','--name-only','-z'],check=True,capture_output=True).stdout.split(b'\0')
for n,h in p['files'].items():
 check('protected exact '+n,(pr/n).is_file() and digest((pr/n).read_bytes())==h)
 check('protected unstaged '+n,n.encode() not in staged)
js(Path('authentication/checks.json'),checks);js(Path('authentication/used-inputs.json'),used)
js(Path('authentication/result.json'),{'checks':len(checks),'failed':[c for c in checks if not c['pass']],'source_manifest_members':ss['members'],'protected':len(p['files']),'no_saved_or_native_execution':True})
print(json.dumps({'checks':len(checks),'failed':sum(not c['pass'] for c in checks),'protected':len(p['files'])}))
