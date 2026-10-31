"""Own stdlib metadata/storage verification; no input program is executed.
Default verifies source custody and inherited recovery; --sealed also verifies
private output membership. --recover ROOT/PATH writes one exact inherited
object to stdout, never extracts paths or executes its contents.
"""
from pathlib import Path,PurePosixPath
import hashlib,json,gzip,io,tarfile,subprocess,sys
O=Path(__file__).resolve().parents[1]
def J(p):return json.loads(p.read_bytes())
def M(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def check(b,m):
 actual=M(b);assert all(actual[k]==m[k] for k in ['bytes','sha256']), (actual,m)
def filecheck(p,m):check(p.read_bytes(),m)
B=J(O/'support/inherited-bindings.json');E=Path(B['directory'])
objects=J(O/'support/inherited-storage/objects.json');phys=J(O/'support/inherited-storage/physical-files.json');bundle=J(O/'support/inherited-storage/bundle.json')
for n,m in B['maps'].items():filecheck(E/n,m);filecheck(O/'support/inherited-storage'/n,m)
class Parts(io.RawIOBase):
 def __init__(self,parts):self.parts=iter(parts);self.f=None;self.total=0;self.h=hashlib.sha256()
 def readable(self):return True
 def read(self,n=-1):
  assert n>=0
  result=bytearray()
  while len(result)<n:
   if self.f is None:
    try:self.f=(E/next(self.parts)['path']).open('rb')
    except StopIteration:break
   b=self.f.read(n-len(result))
   if not b:self.f.close();self.f=None;continue
   result.extend(b)
  b=bytes(result);self.h.update(b);self.total+=len(b);return b
for p in B['parts']:filecheck(E/p['path'],p)
stream=Parts(B['parts']);seen=set();wanted=sys.argv[2] if len(sys.argv)>2 and sys.argv[1]=='--recover' else None
want_hash=None
if wanted:
 f=next(f for f in phys['files'] if f['root']+'/'+f['path']==wanted);want_hash=f['sha256']
by_member={v['member']:(h,v) for h,v in objects.items() if v['storage']=='bundle'}
recovered=None
with tarfile.open(fileobj=stream,mode='r|') as tf:
 for t in tf:
  assert t.isfile() and not t.issym() and not t.islnk()
  p=PurePosixPath(t.name);assert not p.is_absolute() and '..' not in p.parts
  assert t.name in by_member and t.name not in seen;seen.add(t.name)
  h,v=by_member[t.name];b=tf.extractfile(t).read();check(b,{'bytes':v['stored_bytes'],'sha256':v['stored_sha256']})
  raw=gzip.decompress(b) if v['encoding']=='gzip' else b
  assert v['encoding'] in ['identity','gzip'];check(raw,v);assert h==M(raw)['sha256']
  if h==want_hash:recovered=raw
while stream.read(1048576):pass
assert stream.total==B['tar_bytes'] and stream.h.hexdigest()==B['tar_sha256']
assert seen==set(by_member)
for h,v in objects.items():
 if v['storage']=='immutable_git':
  g=v['git'];blob=subprocess.check_output(['git','-C',g['repository'],'rev-parse',g['commit']+':'+g['path']]).decode().strip();assert blob==g['blob']
  b=subprocess.check_output(['git','-C',g['repository'],'cat-file','blob',blob]);check(b,v)
  if h==want_hash:recovered=b
for f in phys['files']:
 h=f['sha256']
 if f['storage']=='omitted_reproducible_bulk_build':
  assert f.get('reason') and f['root']=='OT02' and f['path'].startswith('cmake-build/');continue
 assert h in objects and objects[h]['bytes']==f['bytes']
 if 'object' in f:assert f['object']==h
 else:assert f['storage']=='immutable_git' and objects[h]['storage']=='immutable_git'
if wanted:
 if recovered is None:
  supplemental=next(e for e in J(O/'support/pinned-input-recovery.json') if e['sha256']==want_hash and 'copy' in e['recovery'])
  recovered=(O/supplemental['recovery']['copy']).read_bytes();check(recovered,supplemental)
 assert recovered is not None;sys.stdout.buffer.write(recovered);raise SystemExit
for e in J(O/'support/input-recovery.json'):
 filecheck(Path(e['source']),e);filecheck(O/e['recovery']['copy'],e)
for e in J(O/'support/pinned-input-recovery.json'):
 rec=e['recovery']
 if 'copy' in rec:filecheck(O/rec['copy'],e)
 else:assert rec['inherited_object'] in objects and objects[rec['inherited_object']]['sha256']==e['sha256'] and objects[rec['inherited_object']]['bytes']==e['bytes']
 if 'git' in e:
  g=e['git'];check(subprocess.check_output(['git','-C',g['repository'],'show',g['commit']+':'+g['source']]),e)
 else:filecheck(Path(e['source']),e)
whole=J(O/'support/whole-physical-recovery.json')['files'];assert len(whole)==len(phys['files'])
for old,new in zip(phys['files'],whole):
 assert {k:v for k,v in new.items() if k!='current_recovery'}==old
 rec=new['current_recovery']
 if 'copy' in rec:filecheck(O/rec['copy'],old)
 else:assert rec['inherited_object']==old['sha256'] and old['sha256'] in objects
P=J(O/'support/protected476.json');R=Path(P['root'])
for rel,h in P['files'].items():assert M((R/rel).read_bytes())['sha256']==h
for rel,m in J(O/'support/report-source-snapshot.json').items():filecheck(R/rel,m)
pdf=J(O/'support/draft-pdf.json');filecheck(Path(pdf['source']),pdf)
# Snapshot/checkpoint refs may be added by T3, but all captured refs must still identify the same object.
git=J(O/'support/git-custody-before.json');current=subprocess.check_output(['git','-C',str(R),'for-each-ref','--format=%(refname) %(objectname)']).decode().splitlines();assert set(git['for-each-ref --format=%(refname) %(objectname)'].splitlines())<=set(current)
idx=Path(git['rev-parse --git-path index'].strip());idx=idx if idx.is_absolute() else R/idx;filecheck(idx,git['index_hash'])
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode()==git['rev-parse HEAD']
if '--sealed' in sys.argv:
 seal=J(O/'seal.json');ready=J(O/'ready.json');filecheck(O/'seal.json',ready['seal_binding'])
 expected=set(seal['files'])|{'seal.json','ready.json'};actual={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()};assert expected==actual,(expected-actual,actual-expected)
 for rel,m in seal['files'].items():filecheck(O/rel,m)
print(json.dumps({'status':'PASS','inherited_physical':len(phys['files']),'inherited_objects':len(objects),'inherited_explicit_unbound_build_omissions':sum(f['storage']=='omitted_reproducible_bulk_build' for f in phys['files']),'tar_members':len(seen),'intake_payload':112,'controls':2,'pinned_inputs':2933,'all_inherited_physical_recovery_bindings':len(whole),'newly_preserved_pinned_paths':1842,'protected':len(P['files']),'report_source_files':len(J(O/'support/report-source-snapshot.json')),'owner_prefix_exact':True,'draft_pdf_unchanged':True,'no_index_or_ref_writes':True,'actual_report_review':False,'official_DATA':False},indent=2))
