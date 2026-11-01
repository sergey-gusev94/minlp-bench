from common_reader import *
import re
checks={}
def verify_manifest(p):
 m=js(p);files=m['files'];n=0;total=0
 for name,ref in files.items():
  q=Path(name) if Path(name).is_absolute() else p.parent/name
  b=read(q);assert digest(b)==ref['sha256']and len(b)==ref['bytes'],q;n+=1;total+=len(b)
 return {'files':n,'bytes':total,'sha256':digest(read(p))}
for p in [F/'ROOT-four-admissions-and-two-reports-intake-20261101/four-admissions-admin-review/MANIFEST.json',O/'review-energy-final-01/MANIFEST.json',O/'review-forest13-01/MANIFEST.json',O/'review-forest13-gates-closure-01/MANIFEST.json']:
 checks[str(p)]=verify_manifest(p)
 # All seal schema bindings that directly name local artifacts independently checked.
 seal=js(p.parent/'SEAL.json')
 for k,v in seal.get('bindings',{}).items():
  if isinstance(v,dict)and 'sha256'in v:assert digest(read(p.parent/k))==v['sha256']
 for n in ['review.md','receipt.json']:
  b=read(p.parent/n);(D/('reused-'+p.parent.name+'-'+n)).write_bytes(b)
# Read full retained source stages, DATA narratives/structured verdicts and genuine decision as data.
prefix=R/'report/data/private-14-finite-energy-cover-normalization-20261101';stage_records={}
for p in sorted((prefix/'originals').rglob('*')):
 if p.is_file() and (p.suffix in ['.md','.json'] or p.name=='pdf'):
  b=read(p)
  if p.name in ['review.md','release-bound-review.md']:
   text=b.decode();stage_records[str(p.relative_to(prefix))]={'sha256':digest(b),'bytes':len(b),'opening':text[:1600],'scope_lines':[s for s in text.splitlines()if any(w in s.lower() for w in ['request_changes','pass_affected','verdict','scope','completion','write-tree','f2'])]}
for n in ['SOURCE-1.json','SOURCE-2.json','DATA-1.json','DATA-2.json','ROOT-normalization.json','acceptance.json']:
 b=read(prefix/n);stage_records[n]={'sha256':digest(b),'keys':list(json.loads(b))}
save('reused-stage-scope-records.json',stage_records)
# Retained network readback is DATA only.
r=js(O/'commands/forest13-readback/stdout');assert r['state']=='MERGED'and r['url'].endswith('/34')and r['mergeCommit']['oid']=='f01aa5a6968aafc25bbe1f8a016044e27a0fc392';save('retained-forest13-readback.json',r)
# Exact parent-created incident evidence; don't execute scripts or repeat their actions.
incidents={}
for n in ['PR33-link-timing-disclosure.json','accidental-placeholder-remediation.json','accidental-placeholder-02-remediation.json','accidental-placeholder-recovery.bin','accidental-placeholder-02-recovery.bin','13-application-incidents.json','forest13-placement-repair-01','energy14-latex-spacing-fix-01/incident.json','overview_adapter.py']:
 p=O/n
 if p.is_dir():
  for q in p.rglob('*'):
   if q.is_file():read(q)
 else:
  b=read(p);incidents[n]={'bytes':len(b),'sha256':digest(b),'text':b.decode(errors='replace')if p.suffix!='.bin'else None}
assert len(read(O/'accidental-placeholder-recovery.bin'))==len(read(O/'accidental-placeholder-02-recovery.bin'))==12
for n in ['commands/forest13-real-loader/stderr','commands/forest13-overview/stderr']:
 b=read(O/n);incidents[n]={'text':b.decode()}
save('inherited-incident-evidence.json',incidents);save('reused-integrity.json',checks)
print('Bounded admin, original energy integration and complete forest13 review/precise closure manifests verified. Original SOURCE/DATA stages and all listed historical incidents read as data.')
