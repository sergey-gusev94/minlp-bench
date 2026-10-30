"""Read-only lossless custody verification. Executes no captured code and extracts no archive.
Default: authenticate all storage, complete P and audit bindings and nested gzip identities.
--report-root supplies the report repository containing the pinned prior archive (default original R).
--originals additionally hash all original packet files and frozen shared/protected/index/ref snapshots.
--recover ROOT/PATH emits one exact original file to stdout, after full verification.
--historical PATH emits one decoded nested historical file after container and decoded authentication.
"""
from pathlib import Path,PurePosixPath
import argparse,gzip,hashlib,io,json,os,re,subprocess,sys,tarfile
D=Path(__file__).resolve().parent
DEFAULT_R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(d):return hashlib.sha256(d).hexdigest()
def j(p):return json.loads(p.read_bytes())
def safe(p):return bool(p) and not PurePosixPath(p).is_absolute() and '..' not in PurePosixPath(p).parts
# A file reader that never extracts or joins an archive-provided path to the filesystem.
class PartReader(io.RawIOBase):
 def __init__(self,paths):self.it=iter(paths);self.f=None
 def readable(self):return True
 def readinto(self,b):
  while True:
   if self.f is None:
    try:self.f=next(self.it).open('rb')
    except StopIteration:return 0
   n=self.f.readinto(b)
   if n:return n
   self.f.close();self.f=None
 def close(self):
  if self.f:self.f.close()
  super().close()
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
def checked(p,x):
 d=p.read_bytes();assert len(d)==x['bytes'] and sha(d)==x['sha256'],str(p);return d
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--report-root',type=Path,default=DEFAULT_R);ap.add_argument('--originals',action='store_true');g=ap.add_mutually_exclusive_group();g.add_argument('--recover');g.add_argument('--historical');args=ap.parse_args()
phys=j(D/'physical-recovery-map.json');objects=j(D/'objects.json');prior=j(D/'prior-storage.json');nested=j(D/'nested-historical-map.json')
bykey={};uses={}
for x in phys['files']:
 assert safe(x['path']);key=x['root']+'/'+x['path'];assert key not in bykey;bykey[key]=x
 assert x['object']==x['sha256'] and objects[x['object']]['bytes']==x['bytes'];uses.setdefault(x['object'],[]).append(key)
assert {x['root'] for x in phys['files']}==set(phys['roots'])
assert sum(x['root']=='P' for x in phys['files'])==20128
wanted=None;historical=None
if args.recover:assert args.recover in bykey;wanted=bykey[args.recover]['object']
if args.historical:
 matches=[x for x in nested if x['logical_path']==args.historical];assert matches
 assert len({(x['container_sha256'],x['decoded_sha256']) for x in matches})==1
 historical=matches[0];wanted=historical['container_sha256']
# Retain only small control bytes needed for cross-bindings; stream all large artifacts.
controlkeys=['P/seal.json','P/content-manifest.json','P/closure-after.json','P/reviews/a/receipt.json','P/reviews/b/receipt.json','P/prior/inputs/index.json','P/source8cb.tar','P/source-manifest.json','next-step-audit/receipt.json','next-step-audit/output-manifest.json']
controls={};controlhash={bykey[k]['object']:k for k in controlkeys};nestedexpect={}
for x in nested:
 assert safe(x['logical_path']) and safe(x['container_path'])
 c=bykey[x['container_root']+'/'+x['container_path']];assert c['bytes']==x['container_bytes'] and c['sha256']==x['container_sha256']
 pair=(x['decoded_bytes'],x['decoded_sha256']);h=x['container_sha256'];assert h not in nestedexpect or nestedexpect[h]==pair;nestedexpect[h]=pair
verified=set();nestedseen=set();recovered=None
archive=[]
def accept(h,d):
 global recovered
 x=objects[h];assert len(d)==x['bytes'] and sha(d)==h
 assert h not in verified;verified.add(h)
 if h in controlhash:controls[controlhash[h]]=d
 if h in nestedexpect:
  raw=gzip.decompress(d);size,dh=nestedexpect[h];assert len(raw)==size and sha(raw)==dh;nestedseen.add(h)
 if h==wanted:recovered=d
# Authenticate original storage maps locally against exact pinned map identities.
for name,x in prior['maps'].items():checked(D/'prior-maps'/name,x)
oldobj=j(D/'prior-maps/objects.json');bundle=j(D/'prior-maps/bundle.json');oldphys=j(D/'prior-maps/physical-files.json');old= args.report_root/prior['report_relative_directory']
assert bundle['parts']==prior['parts'] and bundle['tar_bytes']==prior['tar_bytes'] and bundle['concatenated_tar_sha256']==prior['concatenated_tar_sha256']
# Also authenticate the installed copies, so mutable paths never supply authority.
for name,x in prior['maps'].items():checked(old/name,x)
partpaths=[];total=0;whole=hashlib.sha256()
for i,x in enumerate(prior['parts'],1):
 assert x['path']==f'objects.tar.part{i:03}' and 0<x['bytes']<=32*1024*1024
 raw=checked(old/x['path'],x);whole.update(raw);total+=len(raw);partpaths.append(old/x['path'])
assert whole.hexdigest()==prior['concatenated_tar_sha256'] and total==prior['tar_bytes']
membermap={x['path']:x for x in bundle['members']};assert len(membermap)==len(bundle['members']);om={x['member']:(h,x) for h,x in oldobj.items() if x['storage']=='bundle'};assert set(om)==set(membermap)
for h,x in objects.items():
 assert h==x['sha256']
 if x['storage']=='prior':assert h==x['prior_object'] and oldobj[h]['bytes']==x['bytes']
seen=set()
with io.BufferedReader(PartReader(partpaths)) as stream:
 with tarfile.open(fileobj=stream,mode='r|') as tar:
  for m in tar:
   assert m.isfile() and safe(m.name) and re.fullmatch(r'objects/[0-9a-f]{64}\.(raw|gz)',m.name)
   assert m.name not in seen;seen.add(m.name);x=membermap[m.name];assert m.size==x['bytes'] and m.size<100_000_000
   raw=tar.extractfile(m).read();assert len(raw)==x['bytes'] and sha(raw)==x['sha256'];h,obj=om[m.name];assert obj['stored_bytes']==len(raw) and obj['stored_sha256']==sha(raw)
   if h in objects and objects[h]['storage']=='prior':
    assert obj['encoding'] in ['gzip','identity'];accept(h,gzip.decompress(raw) if obj['encoding']=='gzip' else raw)
assert seen==set(membermap)
# Check each physical old alias that can supply reused bytes; preserve omissions in unrelated OT02 only.
oldseen=set()
for x in oldphys['files']:
 key=(x['root'],x['path']);assert key not in oldseen and safe(x['path']);oldseen.add(key)
 if x['storage']=='object':assert x['object']==x['sha256'] and oldobj[x['object']]['bytes']==x['bytes']
 else:assert x['root']=='OT02' and x['path'].startswith('cmake-build/') and x['reason']
for h,x in objects.items():
 if x['storage']=='prior':
  oldx=oldobj[h]
  if oldx['storage']=='immutable_git':
   v=oldx['git'];raw=git(v['repository'],'show',v['commit']+':'+v['path']);assert git(v['repository'],'rev-parse',v['commit']+':'+v['path']).decode().strip()==v['blob'];accept(h,raw)
  else:assert oldx['storage']=='bundle'
 else:
  assert x['storage']=='local_gzip_parts';parts=[]
  for i,p in enumerate(x['parts'],1):
   assert p['path']==f'objects/{h}.gz.part{i:03}' and 0<p['bytes']<=32_000_000;parts.append(checked(D/p['path'],p))
  raw=b''.join(parts);assert len(raw)==x['stored_bytes'] and sha(raw)==x['stored_sha256'];accept(h,gzip.decompress(raw))
assert verified==set(objects) and nestedseen==set(nestedexpect)
# Packet exact membership: payload + all reviews + only the three declared controls.
s=json.loads(controls['P/seal.json']);m=json.loads(controls['P/content-manifest.json']);assert sha(controls['P/seal.json'])=='f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'
assert sha(controls['P/content-manifest.json'])==s['manifest_sha256']=='03086dcda97daf2a7451bb89ab3fddcb9819100dde00af60af11fd85bddcbf23'
assert len(m)==20049 and len(s['review_members'])==76
expected=m+s['review_members'];names=[x['path'] for x in expected];assert len(set(names))==len(names)
assert {k[2:] for k in bykey if k.startswith('P/')}==set(names)|{'seal.json','content-manifest.json','closure-after.json'}
for x in expected:
 p=bykey['P/'+x['path']];assert (p['bytes'],p['sha256'])==(x['bytes'],x['sha256'])
assert sha(controls['P/closure-after.json'])==s['closure_after_sha256']
for ref in s['reviews']:
 raw=controls['P/'+ref['path']];assert sha(raw)==ref['sha256'];v=json.loads(raw);assert v['status']=='PASS' and v['whole_final'] and v['manifest_sha256']==s['manifest_sha256'] and not v['blocking_findings'] and not v.get('conditions',[]) and v['identity']==ref['identity'] and not v['ready_for_code']
assert len(s['reviews'])==2
# Static audit exact output closure including its separate original controls.
a=json.loads(controls['next-step-audit/receipt.json']);am=json.loads(controls['next-step-audit/output-manifest.json']);assert sha(controls['next-step-audit/receipt.json'])=='bc03692a5cd157eb606aaa3fdbd11530312d8baa4ee8ba80c6e3f0594418a444'
assert len(am['files'])==40 and sha(controls['next-step-audit/output-manifest.json'])==a['output_manifest_sha256']
for p,x in am['files'].items():v=bykey['next-step-audit/'+p];assert (v['bytes'],v['sha256'])==(x['bytes'],x['sha256'])
assert {k.split('/',1)[1] for k in bykey if k.startswith('next-step-audit/')}==set(am['files'])|{'receipt.json','output-manifest.json','inputs/packet/reviews/a/receipt.json','inputs/packet/reviews/b/receipt.json'}
for role in ['a','b']:
 assert bykey[f'next-step-audit/inputs/packet/reviews/{role}/receipt.json']['object']==bykey[f'P/reviews/{role}/receipt.json']['object']
# Inventory original archive without extracting, preserving symbolic targets and regular member hashes.
with tarfile.open(fileobj=io.BytesIO(controls['P/source8cb.tar']),mode='r:') as t:
 for e in t:
  assert safe(e.name) and (e.isdir() or e.isfile() or e.issym())
  x={'path':e.name,'type':'directory' if e.isdir() else 'symlink' if e.issym() else 'regular','mode':e.mode,'bytes':e.size}
  if e.issym():x['target']=e.linkname
  if e.isfile():x['sha256']=sha(t.extractfile(e).read())
  archive.append(x)
assert archive==j(D/'source-archive-identities.json')
# Optional original and frozen shared preimages; default installed recovery does not need original packets.
proposal=D.parents[3]
if args.originals:
 for root,base in phys['roots'].items():
  expected={x['path'] for x in phys['files'] if x['root']==root}
  if root!='ROOT-verification':assert {p.relative_to(base).as_posix() for p in Path(base).rglob('*') if p.is_file()}==expected
  for rel in expected:
   p=Path(base)/rel;x=bykey[root+'/'+rel];checked(p,x)
   assert ('symlink' if p.is_symlink() else 'regular')==x['physical_type']
   if p.is_symlink():assert os.readlink(p)==x['symlink_target']
 for rel,x in j(proposal/'support/shared-before.json').items():checked(args.report_root/rel,x)
 prot=j(proposal/'support/protected-before.json');assert len(prot['files'])==476
 for p,h in prot['files'].items():assert sha((args.report_root/p).read_bytes())==h
 additions={}
 for repo,before in j(proposal/'support/git-before.json').items():
  assert git(repo,'rev-parse','HEAD').decode().strip()==before['head'];checked(Path(before['index_path']),before['index'])
  assert git(repo,'status','--porcelain=v1','--untracked-files=all').decode()==before['status']
  def refs(text):return {r:h for h,r in (line.split(' ',1) for line in text.splitlines())}
  oldr=refs(before['refs']);newr=refs(git(repo,'show-ref').decode());assert all(newr.get(r)==h for r,h in oldr.items())
  added={r:h for r,h in newr.items() if r not in oldr};assert all(r.startswith('refs/t3/orchestration-v2/checkpoints/') for r in added);additions[repo]=added
else:additions=None
if args.historical:recovered=gzip.decompress(recovered);assert sha(recovered)==historical['decoded_sha256'] and len(recovered)==historical['decoded_bytes']
result={'status':'PASS_LOSSLESS_CUSTODY_ONLY','physical_inputs':len(bykey),'P_files':20128,'P_payload_review_bytes':sum(x['bytes'] for x in m+s['review_members']),'P_all_physical_bytes':sum(x['bytes'] for x in phys['files'] if x['root']=='P'),'objects_verified':len(verified),'prior_reused_objects':sum(x['storage']=='prior' for x in objects.values()),'prior_TAR_parts':len(partpaths),'prior_TAR_members_stored_verified':len(seen),'nested_logical_paths':len(nested),'nested_gzip_containers_decoded_verified':len(nestedseen),'source_archive_members':len(archive),'source_archive_symlinks':sum(x['type']=='symlink' for x in archive),'audit_outputs':40,'originals_and_frozen_shared_verified':args.originals,'administrative_ref_additions':additions,'scientific_or_native_execution':False}
if args.recover or args.historical:assert recovered is not None;sys.stdout.buffer.write(recovered)
else:print(json.dumps(result,indent=2,sort_keys=True))
