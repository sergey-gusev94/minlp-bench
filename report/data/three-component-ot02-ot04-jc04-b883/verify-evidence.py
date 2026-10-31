"""Read-only byte/application verifier; no extraction, scientific calculation or input execution.
Default verifies recoverable storage and application. --originals also rechecks original
physical input hashes, Git snapshots and protected work. --recover ROOT/PATH emits ONE
original byte stream to stdout; callers choose a safe output path themselves.
"""
from pathlib import Path,PurePosixPath
import argparse,gzip,hashlib,io,json,re,subprocess,sys,tarfile
O=Path(__file__).resolve().parent;D=O if (O/'physical-files.json').exists() else O/'proposed/report/data/three-component-ot02-ot04-jc04-b883'
def sha(d):return hashlib.sha256(d).hexdigest()
def read(p):return json.loads(p.read_bytes())
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
def valid(p):return not PurePosixPath(p).is_absolute()and'..'not in PurePosixPath(p).parts
class PartReader(io.RawIOBase):
 def __init__(self,ps):self.paths=iter(ps);self.f=None
 def readable(self):return True
 def readinto(self,buffer):
  while True:
   if self.f is None:
    try:self.f=next(self.paths).open('rb')
    except StopIteration:return 0
   n=self.f.readinto(buffer)
   if n:return n
   self.f.close();self.f=None
 def close(self):
  if self.f:self.f.close()
  super().close()
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--originals',action='store_true');parser.add_argument('--recover');a=parser.parse_args()
phys=read(D/'physical-files.json');objects=read(D/'objects.json');bundle=read(D/'bundle.json');membermap={x['path']:x for x in bundle['members']};assert len(membermap)==len(bundle['members']);objectmembers={x['member']:x for x in objects.values()if x['storage']=='bundle'};assert set(membermap)==set(objectmembers)
want=None
if a.recover:
 root,rel=a.recover.split('/',1);matches=[x for x in phys['files']if x['root']==root and x['path']==rel];assert len(matches)==1;assert matches[0]['storage']=='object','Explicit bulk-build omission: no stored recovery claimed';want=matches[0]['object']
parts=[];whole=hashlib.sha256()
for i,x in enumerate(bundle['parts'],1):
 assert x['path']==f'objects.tar.part{i:03}';p=D/x['path'];d=p.read_bytes();assert len(d)==x['bytes']and sha(d)==x['sha256'];assert len(d)<=32*1024*1024
 if i<len(bundle['parts']):assert len(d)==32*1024*1024
 whole.update(d);parts.append(p)
assert whole.hexdigest()==bundle['concatenated_tar_sha256'];assert sum(x.stat().st_size for x in parts)==bundle['tar_bytes']
seen=set();recovered=None
with io.BufferedReader(PartReader(parts))as stream:
 with tarfile.open(fileobj=stream,mode='r|')as tar:
  for m in tar:
   assert m.isfile()and valid(m.name)and re.fullmatch(r'objects/[0-9a-f]{64}\.(raw|gz)',m.name);assert m.name not in seen;seen.add(m.name);expected=membermap[m.name];assert m.size==expected['bytes']and m.size<100_000_000
   stored=tar.extractfile(m).read();assert sha(stored)==expected['sha256'];obj=objectmembers[m.name];assert len(stored)==obj['stored_bytes']and sha(stored)==obj['stored_sha256'];decoded=gzip.decompress(stored)if obj['encoding']=='gzip'else stored;assert sha(decoded)==obj['sha256']and len(decoded)==obj['bytes']
   if obj['sha256']==want:recovered=decoded
assert seen==set(membermap)
for h,obj in objects.items():
 assert h==obj['sha256']
 if obj['storage']=='immutable_git':
  g=obj['git'];d=git(g['repository'],'show',g['commit']+':'+g['path']);assert sha(d)==h and len(d)==obj['bytes'];assert git(g['repository'],'rev-parse',g['commit']+':'+g['path']).decode().strip()==g['blob']
  if h==want:recovered=d
seenphys=set();omitted=0
for x in phys['files']:
 k=(x['root'],x['path']);assert k not in seenphys and valid(x['path']);seenphys.add(k)
 if x['storage']=='object':assert x['object']==x['sha256']and objects[x['object']]['bytes']==x['bytes']
 else:assert x['root']=='OT02'and x['path'].startswith('cmake-build/')and x['reason'];omitted+=1
 if a.originals:
  p=Path(phys['roots'][x['root']])/x['path'];assert sha(p.read_bytes())==x['sha256']and p.stat().st_size==x['bytes'],str(p)
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
if (O/'application-manifest.json').exists():
 app=read(O/'application-manifest.json');paths=set()
 for e in app['files']:
  assert valid(e['path'])and e['path']not in paths;paths.add(e['path']);d=(O/'proposed'/e['path']).read_bytes();assert sha(d)==e['sha256']and len(d)==e['bytes']
  if e['action']=='append_existing_owner_at_eof':
   old=(O/'support/preimages'/e['path']).read_bytes();suffix=(O/e['append_path']).read_bytes();assert sha(old)==e['preimage_sha256']and len(old)==e['preimage_bytes'];assert d==old+suffix
   if a.originals:assert (R/e['path']).read_bytes()==old
  else:
   assert e['action']=='new_file'and e['preimage']=='ABSENT'
   if a.originals:assert not(R/e['path']).exists(),e['path']
 assert paths=={p.relative_to(O/'proposed').as_posix()for p in(O/'proposed').rglob('*')if p.is_file()}
 for x in read(O/'support/leaf-identity.json').values():assert sha((O/'proposed'/x['destination']).read_bytes())==x['sha256']
if a.originals:
 for root,origin in phys['roots'].items():
  expected={x['path']for x in phys['files']if x['root']==root};actual={p.relative_to(origin).as_posix()for p in Path(origin).rglob('*')if p.is_file()};assert actual==expected,root
 protected=read(O/'support/protected-before.json');assert len(protected['files'])==476
 for p,h in protected['files'].items():assert sha((R/p).read_bytes())==h
 for repo,before in read(O/'support/git-before.json').items():
  assert git(repo,'rev-parse','HEAD').decode().strip()==before['head'];assert git(repo,'show-ref').decode()==before['refs'];assert git(repo,'status','--porcelain=v1','--untracked-files=all').decode()==before['status'];assert sha(Path(git(repo,'rev-parse','--path-format=absolute','--git-path','index').decode().strip()).read_bytes())==before['index_sha256']
 for x in read(O/'support/context-preimages.json'):assert sha(git(R,'show',x['commit']+':'+x['path']))==x['sha256']and sha((R/x['path']).read_bytes())==x['sha256']
sealed=False
if (O/'seal.json').exists():
 seal=read(O/'seal.json');assert seal['ready_for_root_inspection']is True and seal['actual_report_integration_reviewed']is False;files=seal['files'];assert len(files)==len({x['path']for x in files});assert {x['path']for x in files}=={p.relative_to(O).as_posix()for p in O.rglob('*')if p.is_file()and p.relative_to(O).as_posix()not in ['seal.json','SEAL.sha256']}
 for x in files:d=(O/x['path']).read_bytes();assert len(d)==x['bytes']and sha(d)==x['sha256'],x['path']
 assert (O/'SEAL.sha256').read_text()==sha((O/'seal.json').read_bytes())+'  seal.json\n';sealed=True
if a.recover:
 assert recovered is not None;sys.stdout.buffer.write(recovered)
else:print(json.dumps({'status':'PASS','sealed':sealed,'physical_input_files':len(phys['files']),'recoverable_objects':len(objects),'bundle_members':len(seen),'parts':len(parts),'explicit_bulk_build_omissions':omitted,'originals_and_protected476_checked':a.originals,'application_checked':(O/'application-manifest.json').exists(),'scientific_or_native_execution':False},indent=2))
