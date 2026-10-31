from pathlib import Path
from decimal import Decimal
import hashlib,json,os,re,stat,subprocess,tarfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt06-bt09-actual-integration-20261031';O=B/'bt06-bt09-actual-review-20261031';N=R/'report/data/bt06-bt09-actual-integration-20261031';F=D/'build-r1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(ok,label,detail=None):checks.append({'label':label,'ok':bool(ok),'detail':detail});assert ok,(label,detail)
ck(h(F/'main.pdf')=='26b1da6c643f7b9a0ff648d042d33b646105ba79be678fedfb070f0ff3e6da41','frozen actual PDF')
ck(h(R/'report/main.pdf')==h(F/'main.pdf'),'actual working PDF unchanged')
inputs={}
for line in (F/'main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
  if p.is_relative_to(R) and p.suffix in {'.tex','.sty','.cls','.bib','.bst'}:inputs[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
ck(len(inputs)==822,'822 reconstructed project compiler inputs')
ck(h(D/'source-inputs.json')=='25e0b73ab871f42baed654c21a89e2c55324fd47f0538d00e4dbbcd4eeaa3546','Root source binding digest')
rootinputs=json.loads((D/'source-inputs.json').read_text());ck(inputs==rootinputs,'independently reconstructed source binding equals Root')
for n,v in inputs.items():ck(h(R/n)==v['sha256'] and (R/n).stat().st_size==v['bytes'],'actual source input stable',n)
log=(F/'main.log').read_text(errors='replace');bad=[l for l in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|Missing character|destination with the same identifier|duplicate destination',l)];ck(not bad,'final log clean',bad)
# Public references are read as auxiliary data, no TeX execution.
aux='\n'.join(p.read_text(errors='replace') for p in (R/'report/chapters').rglob('*.aux'))
labels={'ch:bt06-affine-forest-backend':('64','1157'),'ch:bt09-series-parallel-flow-endpoints':('65','1168'),'sec:root-bt06-bt09-adoption-20261031':('2.17','57'),'sec:current-work-remaining':('35.4','440')}
for label,(number,page) in labels.items():
 pat=r'\\newlabel\{'+re.escape(label)+r'\}\{\{'+re.escape(number)+r'\}\{'+re.escape(page)+r'\}'
 ck(bool(re.search(pat,aux)),'resolved label/printed page',(label,number,page))
# Authenticate complete preparation custody as data; do not extract/execute programs.
C=N/'preparation-custody';m=json.loads((C/'manifest.json').read_text());rt=json.loads((C/'roundtrip.json').read_text());ck(h(C/'manifest.json')==rt['manifest_sha256'],'preparation manifest digest')
parts=m['archive']['parts'];hasher=hashlib.sha256()
for part in parts:
 p=C/part['path'];ck(h(p)==part['sha256'] and p.stat().st_size==part['bytes'] and p.stat().st_size<=32*1024*1024,'bounded preparation archive part',part['path']);hasher.update(p.read_bytes())
ck(hasher.hexdigest()==m['archive']['sha256']==rt['archive_sha256'],'complete preparation archive digest')
ck(rt['status']=='PASS' and rt['files']==527 and rt['directories']==139 and rt['original_hardlink_aliases']==0,'complete recorded physical recovery')
ck(len(parts)==1,'single current archive part')
with tarfile.open(C/parts[0]['path'],'r:gz') as tar:
 members={t.name:t for t in tar.getmembers()};ck(set(members)=={r['path'] for r in m['records']},'archive full exact entry set')
 for rec in m['records']:
  t=members[rec['path']];ck((t.mode,t.uid,t.gid,int(Decimal(t.pax_headers['mtime'])*10**9))==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns']),'archived portable metadata',rec['path'])
  if rec['kind']=='file':ck(t.isfile() and t.size==rec['bytes'] and hashlib.sha256(tar.extractfile(t).read()).hexdigest()==rec['sha256'],'archived original bytes',rec['path'])
  else:ck(t.isdir(),'archived original directory',rec['path'])
# Final core context bindings and current protected state.
app=json.loads((D/'application.json').read_text())
for x in app['changes']:ck(h(R/x['path'])==x['after_sha256'],'final changed source stable',x['path'])
for x in app['new_files']:ck(h(R/x['path'])==x['sha256'],'final initial postimage stable',x['path'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():ck(h(R/n)==v and n not in staged,'final protected exact UNSTAGED',n)
(O/'actual-input-binding.json').write_text(json.dumps(inputs,indent=2)+'\n')
(O/'final-audit.json').write_text(json.dumps({'status':'PASS','checks':checks,'passed':len(checks),'PDF_sha256':h(F/'main.pdf'),'Root_source_binding_sha256':h(D/'source-inputs.json'),'application_sha256':h(D/'application.json'),'integration_check_sha256':h(D/'integration-check.json'),'preparation_manifest_sha256':h(C/'manifest.json'),'preparation_roundtrip_sha256':h(C/'roundtrip.json'),'public_labels':labels},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks)}))
