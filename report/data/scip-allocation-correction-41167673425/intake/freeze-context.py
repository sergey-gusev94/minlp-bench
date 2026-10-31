"""New data-only context freezer; no retained program execution."""
from pathlib import Path
import json,hashlib,zipfile
O=Path(__file__).resolve().parent
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-campaign')
N=Path('/home/sgusev/repo/minlp-notes/research-20260929')
D=Path('/home/sgusev/minlp-bench-data/minlplib')
used=[];checks=[]
def h(b):return hashlib.sha256(b).hexdigest()
def copy(p,q,expected=None):
 b=p.read_bytes();q=O/'inputs'/q;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);used.append({'original':str(p),'copy':str(q.relative_to(O)),'bytes':len(b),'sha256':h(b),'expected_sha256':expected});
 if expected:checks.append({'check':str(p),'pass':h(b)==expected})
 return b
for p in (C/'downloads/40779254550/bench-40779254550').iterdir():
 copy(p,Path('AB5-self')/p.name,'5a8a9cbdce99acb0ea915b946d2f70aec6e1312ea93ae8bc6f59e7856601f364' if p.name=='results.jsonl' else None)
F=W/'report/data/scip-baseline-transition/frozen-ab5-self'
idx=json.loads((F/'evidence-index.json').read_text())['sha256']
for f in ['evidence-index.json','results.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','authority/52f64e9fcc81c046-actual-own-BASE-reference-v1.json','authority/adb60d28526d2320-all-correctness-canaries.md','authority/e3314d0f98539e2b-retained-warning-reconciliation-v1.json','actual-self-freeze-receipt.json','transition-status.json']:
 copy(F/f,Path('AB5-authority')/f,idx.get(f))
for f in ['bound-audit/audit-report.md','bound-audit/results.csv','bound-audit/logs/cert_socp_emfl050_5_5.json','reviews/bound-audit-recheck.md']:
 if (N/f).is_file():copy(N/f,Path('reference-history')/f)
wrong=['emfl050_5_5','ex7_3_5','hybriddynamic_fixedcc','hybriddynamic_varcc']
for p in (N/'bound-audit/logs').rglob('*'):
 if p.is_file() and any(p.name.startswith(n+'.') for n in wrong):copy(p,Path('reference-history/bound-audit/logs')/p.relative_to(N/'bound-audit/logs'))
pins={a[1]:a[0] for line in (O/'inputs/harness/data/minlplib.sha256').read_text().splitlines() if (a:=line.split())}
copy(D/'instancedata.csv',Path('reference/instancedata.csv'),pins['instancedata.csv'])
zp=D/'minlplib_nl.zip';zh=hashlib.sha256()
with zp.open('rb') as f:
 for b in iter(lambda:f.read(1048576),b''):zh.update(b)
checks.append({'check':'local NL archive pinned','pass':zh.hexdigest()==pins['minlplib_nl.zip'],'sha256':zh.hexdigest(),'bytes':zp.stat().st_size,'path':str(zp),'copied':False})
names=[n for l in (O/'inputs/harness/sets/full.txt').read_text().splitlines() if (n:=l.strip()) and not n.startswith('#')]
models=[]
with zipfile.ZipFile(zp) as z:
 member={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
 for n in names:
  b=z.read(member[n]);local=D/'nl'/(n+'.nl')
  models.append({'name':n,'zip_member':member[n],'bytes':len(b),'sha256':h(b),'local_extraction_matches':local.read_bytes()==b})
  if n in wrong:copy(local,Path('models')/(n+'.nl'),h(b))
(O/'authentication/context-inputs.json').write_text(json.dumps(used,indent=2)+'\n')
(O/'authentication/context-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
(O/'authentication/full-model-index.json').write_text(json.dumps(models,indent=2)+'\n')
print(json.dumps({'inputs':len(used),'checks':len(checks),'failed':sum(not x['pass'] for x in checks),'models':len(models),'model_mismatches':sum(not x['local_extraction_matches'] for x in models)}))
