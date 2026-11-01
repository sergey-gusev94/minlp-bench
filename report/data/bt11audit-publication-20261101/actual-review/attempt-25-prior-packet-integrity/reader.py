import pathlib,json,hashlib
O=pathlib.Path.cwd();P=O.parent;records=[]
def identity(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
for p in sorted(P.glob('review-*')):
 if p==O or not (p/'MANIFEST.json').is_file():continue
 m=json.loads((p/'MANIFEST.json').read_text());fs=m.get('files',m.get('payloads',[]));entries=([dict(v,path=k) if isinstance(v,dict) else {'path':k,'sha256':v} for k,v in fs.items()] if isinstance(fs,dict) else fs);verified=[]
 for z in entries:
  path=p/z['path']
  if path.is_symlink():continue
  if not path.is_file():continue
  actual=identity(path);assert actual['sha256']==z['sha256'],path
  if 'bytes' in z:assert actual['bytes']==z['bytes']
  verified.append(actual)
 record={'root':str(p),'manifest':identity(p/'MANIFEST.json'),'members_verified':len(verified),'files':verified}
 for n in ['SEAL.json','seal.json','review.md']:
  if (p/n).is_file():record[n]=identity(p/n)
 records.append(record)
(O/'exact-prior-review-reuse-map.json').write_text(json.dumps(records,indent=2)+'\n');print('PRIOR PACKETS',len(records),[pathlib.Path(x['root']).name for x in records]);print('VERIFIED MEMBERS',sum(x['members_verified'] for x in records))
# Bind 2122 historical handoff and seal, without expanding its reused scientific scopes.
F=P.parents[2];z=F/'delegated/finish-IQ-and-seventh';print('HISTORICAL',[(n,identity(z/n)['sha256']) for n in ['HANDOFF.md','SEAL.json','MANIFEST.json']])
