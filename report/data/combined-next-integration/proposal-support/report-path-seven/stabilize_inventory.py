from common import *
import gzip
p=P/E/'copy-omission-manifest.json';j=load(p);fixed={};changes=[]
for r in j['files']:
 if r['action']=='omit' or sha(P/r['destination'])==r['destination_sha256']:continue
 old=r['destination'];b=Path(r['source']).read_bytes();key=h(b)
 if key in fixed:
  dest,data=fixed[key];r.update(action='reference',encoding='identity')
 else:
  dest=E+'/preserved-originals/'+Path(r['source']).relative_to(C).as_posix();data=b;put(dest,data);fixed[key]=(dest,data);r.update(action='copy');r.pop('encoding',None)
 r.update(destination=dest,destination_bytes=len(data),destination_sha256=h(data),reason='Original reference destination is updated by this proposal; preserve exact original bytes at a stable new publication path.')
 changes.append({'old_destination':old,'preserved_destination':dest})
dump(p,j)
p=P/'report/data/measured-topic-extension/path-r1/normalization.json';j=load(p);j['copy_manifest']=ref(E+'/copy-omission-manifest.json');dump(p,j)
dump(O/'inventory-reference-corrections.json',changes);print('Preserved',len(changes),'mutable references')
