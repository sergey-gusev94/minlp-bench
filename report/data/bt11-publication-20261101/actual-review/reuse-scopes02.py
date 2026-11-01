from reader import *
import re,collections
reuse=[]
for p in sorted(P.glob('review-*/review.md')):
 if p.parent==O:continue
 d=read(p,'full prior affected review exact scoped reuse').decode();receipt=js(p.parent/'receipt.json');manifest=js(p.parent/'MANIFEST.json');sealpath=p.parent/'SEAL.json'
 if not sealpath.exists():sealpath=p.parent/'seal.json'
 seal=js(sealpath);rr={'review':{'path':str(p),'bytes':len(d.encode()),'sha256':hashlib.sha256(d.encode()).hexdigest()},'receipt':str(p.parent/'receipt.json'),'original_verdict':d.splitlines()[0:3],'complete_original_retained':True,'reuse_scope':'original exact reviewed scope only; no new whole or science vote','manifest':str(p.parent/'MANIFEST.json'),'seal':str(sealpath)};reuse.append(rr)
put('exact-prior-actual-reuse-map.json',reuse)
# Read exact ROOT decisions already hash-bound by accepted latest review, not moving author outputs.
bind=js(P/'review-matching16-01/reuse-bindings.json');rootdocs=[]
for path,rec in bind['exact_bounds'].items():
 if Path(path).name.startswith('ROOT-') and Path(path).suffix in ['.json','.md']:
  d=read(Path(path),'bound ROOT adoption and retention decision');assert hashlib.sha256(d).hexdigest()==rec['sha256'];rootdocs.append({'path':path,'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest(),'content':json.loads(d) if Path(path).suffix=='.json' else d.decode()})
put('bound-ROOT-decisions.json',rootdocs)
for n in ['13-application-incidents.json','PR33-link-timing-disclosure.json','administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','administrative-incidents-05.json','administrative-errors-01.txt','administrative-incidents-02.json','continuation-reader-disclosures-01.json','native-build-sequencing-01.json','audit-later-scope-state-01.json','bt11-later-authority-preparation-01.json']:
 d=read(P/n,'preserved parent incidents/recovery and report-scope status');put('incident-reading/'+n,d)
# Exact old2122 coverage is reused via retained handoff and its original accepted actual reviews.
old=F/'delegated/finish-IQ-and-seventh';print('OLDTOP',[p.name for p in old.iterdir() if p.name in ['HANDOFF.md','SEAL.json','seal.json','MANIFEST.json']])
for p in sorted(old.iterdir()):
 if p.name in ['HANDOFF.md','SEAL.json','seal.json','MANIFEST.json']:
  d=read(p,'old2122 publication/coverage reuse boundary');put('old2122-reuse/'+p.name,d)
  if p.name=='HANDOFF.md':print(d.decode())
print('ROOTDOCS',len(rootdocs),'PRIORS',len(reuse));print('INCIDENT PR36')
for p in (O/'incident-reading').glob('*'):
 s=p.read_text()
 if '36' in s or 'yieldguard' in s:print(p.name,s[:3500])
