from pathlib import Path
import json,hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
m=json.loads((A/'MANIFEST.json').read_text());bad=[]
for r in m['files']:
 b=(A/r['path']).read_bytes()
 if len(b)!=r['bytes'] or hashlib.sha256(b).hexdigest()!=r['sha256']:bad.append(r['path'])
print('PAYLOAD AUTH',len(m['files']),'bytes',sum(x['bytes'] for x in m['files']),'bad',bad)
refs=json.loads((A/'input-bindings.json').read_text())['references']
for r in refs:
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],r
print('INPUT AUTH',len(refs),'all match')
for r in refs:
 if Path(r['path']).name in ['ROOT-BT11-contract-adoption.json','ROOT-named-source-bindings.json']:
  print('FILE',r['path']);print(Path(r['path']).read_text())
print('SEMANTIC BINDINGS');print((A/'semantic-bindings.json').read_text())
