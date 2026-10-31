"""Read-only stdlib byte-custody verification. Never imports or runs recovered code.
Usage: python3 verify-custody.py [report-root]. No application or recovery writes.
The caller may redirect stdout to a private receipt.
"""
from pathlib import Path
import json,hashlib,gzip,collections,sys,zipfile,io,os
HERE=Path(__file__).resolve().parent
O=HERE if (HERE/'proposed').exists() else None
R=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/home/sgusev/worktrees/minlp-campaign-report')
NS=Path('report/data/discopt-jc01-complete-results-41125218340');N=O/'proposed'/NS if O else HERE
h=lambda b:hashlib.sha256(b).hexdigest()
def jd(p):return json.loads(p.read_bytes())
def resolve(p):
 q=O/'proposed'/p if O else R/p
 return q if q.exists() else R/p
checks=[]
def check(b,label):
 if not b:raise ValueError(label)
 checks.append(label)
def readexact(p,meta):
 b=p.read_bytes();check(len(b)==meta['bytes'] and h(b)==meta['sha256'],str(p));return b
for p,m in jd(N/'required-dependencies.json')['files'].items():readexact(resolve(p),m)
objects=jd(N/'objects.json');cache={}
def decode_new(sha):
 if sha not in cache:
  obj=objects[sha];packed=b''.join(readexact(resolve(x['path']),x) for x in obj['parts']);check(h(packed)==obj['stored_sha256'],'compressed '+sha);b=gzip.decompress(packed);check(h(b)==sha and len(b)==obj['bytes'],'decoded '+sha);cache[sha]=b
 return cache[sha]
rec=jd(N/'physical-recovery-map.json');group=collections.defaultdict(list)
for f in rec['files']:
 b=decode_new(f['object']) if f['storage']=='new_gzip_parts' else readexact(resolve(f['path']),f)
 check(h(b)==f['sha256'] and len(b)==f['bytes'],'original roundtrip '+f['original'])
 if f['alias']:group[tuple(f['alias'])].append(f['original'])
inherited=[]
for desc in jd(N/'inherited-custody-maps.json'):
 base=Path(desc['base']);objs=jd(resolve(desc['map']));rmap=jd(resolve(desc['recovery']));recovered={};containers=0
 cmap={x['physical_object']:x for x in jd(resolve(str(base/'container-identities.json')))}
 for sha,obj in objs.items():
  if obj['storage']=='report_file':b=readexact(resolve(obj['path']),obj)
  else:
   parts=[{**p,'path':str(base/p['path'])} for p in obj['parts']] if obj['storage']=='local_gzip_parts' else obj['parts']
   packed=b''.join(readexact(resolve(p['path']),p) for p in parts);check(h(packed)==obj['stored_sha256'],'inherited compressed '+sha);b=gzip.decompress(packed)
  check(h(b)==sha and len(b)==obj['bytes'],'inherited decoded '+sha);recovered[sha]=len(b)
  if sha in cmap:
   inner=gzip.decompress(b);meta=cmap[sha]['gzip_decoded'];check(h(inner)==meta['sha256'] and len(inner)==meta['bytes'],'inherited inner gzip '+sha);containers+=1
 for f in rmap['files']:
  if f.get('physical_type')=='symlink':continue
  check(f['object']==f['sha256'] and recovered[f['object']]==f['bytes'],'inherited physical '+f['root']+'/'+f['path'])
 aliases=collections.defaultdict(list)
 for f in rmap['files']:
  if 'original_device' in f and 'original_inode' in f:aliases[(f['original_device'],f['original_inode'])].append(f)
 for fs in aliases.values():
  if len(fs)>1:check(len({f.get('sha256') for f in fs})==1,'hardlink-group content identity')
 inherited.append({'base':str(base),'objects':len(objs),'originals':len(rmap['files']),'directories':len(rmap['directories']),'inner_gzip_containers':containers,'alias_groups':sum(len(fs)>1 for fs in aliases.values())})
private=jd(N/'inherited-private-proposals.json')
for f in private['files']:readexact(resolve(f['path']),f)
for c in jd(N/'container-identities.json'):
 f=next(x for x in rec['files'] if x['original']==c['original']);b=decode_new(f['object']) if f['storage']=='new_gzip_parts' else resolve(f['path']).read_bytes()
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  check(len(z.infolist())==len(c['members']),'container count')
  for m in c['members']:check(h(z.read(m['name']))==m['sha256'] and len(z.read(m['name']))==m['bytes'],'container '+m['name'])
if O:
 old=(O/'support/owner-preimage.tex').read_bytes();app=(O/'owner-append.tex').read_bytes();new=(O/'proposed/report/chapters/jc01-cardinality-anchors.tex').read_bytes();check(new==old+app,'owner exact prefix plus EOF append')
 for f in jd(O/'support/source-body-map.json'):
  if 'role' in f:check(h((O/'standalone'/f['path'].removeprefix('report/')).read_bytes())==f['sha256'] if f['path']!='report/chapters/jc01-cardinality-anchors.tex' else new.startswith(old),'old scientific body '+f['path'])
print(json.dumps({'status':'PASS_READONLY_CUSTODY_FULL_ROUNDTRIP','checks':len(checks),'new_original_aliases':len(rec['files']),'new_objects':len(objects),'alias_groups':len([x for x in group.values() if len(x)>1]),'inherited':inherited,'private_proposal_originals':len(private['files']),'new_containers':len(jd(N/'container-identities.json')),'saved_program_execution':False,'DATA_vote':False,'actual_report_integration_reviewed':False},indent=2))
