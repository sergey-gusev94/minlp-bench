"""Fresh stdlib data-only custody/authentication. Never imports saved code."""
from pathlib import Path
import json,hashlib,shutil,zipfile,subprocess
O=Path(__file__).resolve().parent; B=O.parent; I=B/'discopt-affine-correction-run-identity-20261031'; D=B/'discopt-affine-correction-dispatch-20261031'; R=Path('/home/sgusev/worktrees/minlp-campaign-report'); H=Path('/home/sgusev/repo/minlp-bench')
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
def cp(p,q):q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
checks=[];bindings={}
def bind(p,q):
 b=p.read_bytes();cp(p,O/'inputs'/q);bindings[str(q)]={'original':str(p),'bytes':len(b),'sha256':sha(b)}
expected={'RESULTS-TASK.md':'04963e9f4d7598a0885b16d7d053dee8be2637f8cc442c51da0b96cb5f373d28','IDENTITY-SEAL.json':'25ba2433eacf166a3e0faf4937065f1cc1b097aad92d97f3fc2ffce866cabdf1','IDENTITY-MANIFEST.json':'797718c9f81e1e246e229516b9aa0826b53b1d36f428b0bb58b31c71bbb60e2d'}
for n,s in expected.items():assert sha((I/n).read_bytes())==s
m=json.loads((I/'IDENTITY-MANIFEST.json').read_text())
for n,v in m['files'].items():
 b=(I/n).read_bytes();assert len(b)==v['bytes'] and sha(b)==v['sha256'];checks.append('identity/'+n)
for p in sorted(I.rglob('*')):
 if p.is_file():bind(p,Path('identity')/p.relative_to(I))
for p in sorted(D.rglob('*')):
 if p.is_file():bind(p,Path('dispatch')/p.relative_to(D))
S=B/'upstream-fixes/discopt-certified-affine-r2'
for n in ['ready.json','MANIFEST.json','SEAL.json','integration-contract.md','qualification-report.md','failures.json','qualification/final-review-gates.json']:
 if (S/n).is_file():bind(S/n,Path('source')/n)
for v in ('a','b'):
 for p in (S/f'reviews/source25-{v}').glob('*'):
  if p.is_file():bind(p,Path('source/reviews')/f'source25-{v}'/p.name)
acc=json.loads((D/'ROOT-source-acceptance.json').read_text())
for v in ('a','b'):
 for f in ('review','receipt'):
  p=S/f'reviews/source25-{v}/{f}.{ "md" if f=="review" else "json"}'
  assert sha(p.read_bytes())==acc['two_existing_complete_SOURCE_reviews'][f'source25-{v}'][f'{f}_sha256']
zipmembers={}
for fn in ('benchmark-artifact.zip','workflow-logs.zip'):
 with zipfile.ZipFile(I/fn) as z:
  assert z.testzip() is None
  names=z.namelist();assert len(names)==len(set(names))
  zipmembers[fn]=[]
  for inf in z.infolist():
   if inf.is_dir():continue
   assert not Path(inf.filename).is_absolute() and '..' not in Path(inf.filename).parts
   b=z.read(inf);zipmembers[fn].append({'name':inf.filename,'bytes':len(b),'sha256':sha(b),'crc32':inf.CRC})
   if fn=='benchmark-artifact.zip':assert b==(I/'artifact'/Path(inf.filename).name).read_bytes()
   else:
    p=O/'inputs/workflow-members'/inf.filename;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
assert len(zipmembers['benchmark-artifact.zip'])==5
# Exact frozen harness blobs via local read-only git object access.
for n in ['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/discopt-constraints.txt','env/setup.sh','sets/full.txt','.github/workflows/bench.yml']:
 r=subprocess.run(['git','-C',str(H),'show',f'255831890a6a446257916e8f9e2df039976a9456:{n}'],capture_output=True)
 if r.returncode:checks.append({'missing_optional_git_path':n,'stderr':r.stderr.decode()});continue
 p=O/'inputs/harness'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(r.stdout);bindings[str(p.relative_to(O/'inputs'))]={'original':f'git:255831890a6a446257916e8f9e2df039976a9456:{n}','bytes':len(r.stdout),'sha256':sha(r.stdout)}
for n in ['PROTOCOL.md','README.md','report/README.md','report/main.tex','report/chapters/discopt-affine-correction-qualified.tex','report/chapters/evidence/root-adoption-context-20261031.tex','report/data/discopt-affine-correction-qualified-20261031/root-integration.json','report/data/discopt-affine-correction-qualified-20261031/RECOVERY-ALIASES.json','report/preamble/ot05-calibration.tex']:
 bind(R/n,Path('report-context')/n)
for p in sorted((B/'discopt-affine-report-publication-20261031').glob('*.json')):bind(p,Path('publication')/p.name)
bind(B/'preserved-worktree.json',Path('preservation/preserved-worktree.json'))
preserved=json.loads((B/'preserved-worktree.json').read_text())
staged=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0')
protected={n:sha((R/n).read_bytes()) for n in preserved['files']}
assert protected==preserved['files'] and not any(n.encode() in staged for n in protected)
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='bb08f46b14ae03dd134935096647ebac8d2bcd99'
save(O/'protected-initial.json',{'files':protected,'count':len(protected),'all_exact_unstaged':True,'index_empty':not any(staged)})
save(O/'inputs.json',bindings);save(O/'zip-members.json',zipmembers);save(O/'authentication.json',{'identity_checks':checks,'all_manifest_files_exact':True,'zip_members_all_read_crc_and_sha256':True,'source_review_texts_and_receipts_exact':True})
print(json.dumps({'input_files':len(bindings),'zip_members':{k:len(v) for k,v in zipmembers.items()},'protected':len(protected)}))
