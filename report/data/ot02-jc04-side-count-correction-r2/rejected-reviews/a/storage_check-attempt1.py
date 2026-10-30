from pathlib import Path
import json,hashlib,gzip,tarfile,io,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent
D=R/'report/data/three-component-ot02-ot04-jc04-b883';P=R/'report/data/jc04-authentic-post-fixed-b883'
def sha(b):return hashlib.sha256(b).hexdigest()
objects=json.loads((D/'objects.json').read_text());physical=json.loads((D/'physical-files.json').read_text())['files'];local=json.loads((P/'objects.json').read_text());pm=json.loads((P/'physical-recovery-map.json').read_text())['files']
wanted={}
for e in physical:
 if e['root']=='OT04' and (e['path'] in ['checks/exact-results.json','evidence/ab5/nlhdlr_quadratic.c','evidence/ab5/intervalarith.c'] or e['path'].startswith('evidence/paper/')):wanted.setdefault(e['object'],[]).append('OT04/'+e['path'])
for e in pm:
 if e['root']=='P' and (e['path'] in ['observer.c','observer.diff','assessment.json','fixed-controls.json','raw-audit.json','results.json','native/observer1/observer.txt','native/observer2/observer.txt'] or e['path'].startswith('native/') and e['path'].endswith('stdout.log')):wanted.setdefault(e['object'],[]).append('JC04/'+e['path'])
def save(h,b):
 for name in wanted.get(h,[]):
  p=O/'recovered'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
class Parts(io.RawIOBase):
 def __init__(self,paths):self.paths=iter(paths);self.f=None
 def readable(self):return True
 def read(self,n=-1):
  if n<0:return b''.join(iter(lambda:self.read(1024*1024),b''))
  out=bytearray()
  while len(out)<n:
   if self.f is None:
    try:self.f=next(self.paths).open('rb')
    except StopIteration:break
   b=self.f.read(n-len(out))
   if b:out.extend(b)
   else:self.f.close();self.f=None
  return bytes(out)
parts=sorted(D.glob('objects.tar.part*'));members={e['member']:(h,e) for h,e in objects.items() if e['storage']=='bundle'}
seen={};failures=[]
for m in tarfile.open(fileobj=Parts(parts),mode='r|'):
 if not m.isfile() or m.name not in members:failures.append(['unexpected_tar_member',m.name]);continue
 h,e=members[m.name];b=tarfile.ExFileObject if False else None
 # No archive extraction and no archived code execution.
 # The streaming tar object's current member remains readable until advancing.
 # use archive handle through explicit reopen is unnecessary: below uses attached tarfile.
 b=m.tarfile.extractfile(m).read() if hasattr(m,'tarfile') else None
 if b is None:raise RuntimeError('TarInfo has no archive handle')
 decoded=gzip.decompress(b) if e['encoding']=='gzip' else b
 if len(b)!=e['stored_bytes'] or sha(b)!=e['stored_sha256'] or len(decoded)!=e['bytes'] or sha(decoded)!=h:failures.append(['object_mismatch',h])
 seen[h]=len(decoded);save(h,decoded)
for h,e in objects.items():
 if e['storage']=='immutable_git':
  g=e['git'];b=subprocess.check_output(['git','--no-optional-locks','-C',g['repository'],'show',g['commit']+':'+g['path']]);assert sha(b)==h and len(b)==e['bytes'];seen[h]=len(b);save(h,b)
for h,e in local.items():
 if e['storage']=='prior':
  if e['prior_object'] not in seen or h!=e['prior_object'] or seen[h]!=e['bytes']:failures.append(['prior_unbound',h])
 else:
  b=b''.join((P/p['path']).read_bytes() for p in e['parts']);decoded=gzip.decompress(b)
  if sha(b)!=e['stored_sha256'] or len(b)!=e['stored_bytes'] or sha(decoded)!=h or len(decoded)!=e['bytes']:failures.append(['local_mismatch',h])
  seen[h]=len(decoded);save(h,decoded)
for e in physical+pm:
 if e['object'] not in seen or e['sha256']!=e['object'] or e['bytes']!=seen[e['object']]:failures.append(['physical_mismatch',e])
result={'bundle_objects':len(members),'all_prior_objects':len(objects),'local_object_storage_counts':dict(collections.Counter(e['storage'] for e in local.values())),'prior_physical_entries':len(physical),'new_physical_entries':len(pm),'P_physical_entries':sum(e['root']=='P' for e in pm),'P_full_bytes':sum(e['bytes'] for e in pm if e['root']=='P'),'P_without_controls_bytes':sum(e['bytes'] for e in pm if e['root']=='P' and e['path'] not in ['content-manifest.json','seal.json','closure-after.json']),'failures':failures,'retained_selected_files':len(list((O/'recovered').rglob('*')))}
(O/'storage-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
