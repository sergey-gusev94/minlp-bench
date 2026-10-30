"""Own stdlib byte preservation only. Never imports or executes an input program."""
from pathlib import Path
import collections,gzip,hashlib,io,json,os,subprocess,tarfile
O=Path(__file__).resolve().parent; B=O.parent; R=Path('/home/sgusev/worktrees/minlp-campaign-report'); C='b88359fc660a6f595e92334c5240b6a87ca0bff8'
D=O/'proposed/report/data/three-component-ot02-ot04-jc04-b883';D.mkdir(parents=True,exist_ok=True)
def sha(d):return hashlib.sha256(d).hexdigest()
def write(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
assert git(R,'rev-parse','HEAD').decode().strip()==C
protected=json.loads((B/'preserved-worktree.json').read_bytes());assert len(protected['files'])==476
for p,h in protected['files'].items():assert sha((R/p).read_bytes())==h,p
write(O/'support/protected-before.json',protected)
write(O/'support/git-before.json',{str(p):{'head':git(p,'rev-parse','HEAD').decode().strip(),'refs':git(p,'show-ref').decode(),'status':git(p,'status','--porcelain=v1','--untracked-files=all').decode(),'index_sha256':sha(Path(git(p,'rev-parse','--path-format=absolute','--git-path','index').decode().strip()).read_bytes())}for p in [R,Path('/home/sgusev/repo/scip-dev'),Path('/home/sgusev/repo/minlp-bench')]})
roots={'OT02':B/'native-pilots/scip-ot02-source-r2','dispatch':B/'native-pilots/scip-ot02-source-r2-root-dispatch','preflight':B/'native-pilots/scip-ot02-source-r2-root-preflight','OT04':B/'theory/quadratic-intersection-ray-normalization','JC04':B/'diagnostics/jc04-centered-cost-strength','release':B/'ot02-qualified-report-proposal-release'}
expected={'release/ROOT-release.json':'ca4c889ed340747f846387dbcd0de368bca4b2e8d3294f44d4a5e3c1d980bd4b','release/task.txt':'34573f5c4e555434370712ab498503de8d2e5b4069b21ce919ae218ddf69d27d','OT02/ready.json':'e94c41a2c9dadbbd11dd2b72fc7159fdee776b849ee46521585ca9060448b29b','dispatch/ROOT-dispatch-seal.json':'4cc2c31c08e7b8548ec26741cf32ad9634ff5098b9dca4d65e49a4a346539056','OT04/seal.json':'11405e5f437292b177c9ed43c93736f4b9c96cc5f2ef31954316bec08c6230e4','JC04/seal.json':'692e2c1467d4c48abcf1c5d2400c1f87ee4c122c1670fe97128fc9b1fa1bfe61','JC04/content-manifest.json':'8f607eebe84a9264be1750be45397394db69fd54f52d1642caed5de5ca0eaf1d'}
for p,h in expected.items():a,c=p.split('/',1);assert sha((roots[a]/c).read_bytes())==h,p
# Exact Git blob candidates, checked again by SHA256 below. No refs are updated.
blobpaths={}
for x in git(R,'ls-tree','-rz','--full-tree',C).split(b'\0'):
 if not x:continue
 meta,p=x.split(b'\t',1);mode,typ,oid=meta.split()
 if typ==b'blob':blobpaths.setdefault(oid.decode(),p.decode())
target=json.loads((roots['OT02']/'review-target.json').read_bytes());ready=json.loads((roots['OT02']/'ready.json').read_bytes());bound=set(target['payload'])|set(ready['final_files'])|{'ready.json','review-target.json'}
class Parts:
 def __init__(self):self.i=0;self.f=None;self.n=0;self.h=hashlib.sha256();self.parts=[]
 def write(self,b):
  self.h.update(b)
  while b:
   if self.f is None:self.i+=1;self.p=D/f'objects.tar.part{self.i:03}';self.f=self.p.open('wb');self.n=0
   k=min(len(b),32*1024*1024-self.n);self.f.write(b[:k]);self.n+=k;b=b[k:]
   if self.n==32*1024*1024:self.closepart()
  return None
 def closepart(self):
  if self.f:self.f.close();self.parts.append({'path':self.p.name,'bytes':self.n,'sha256':sha(self.p.read_bytes())});self.f=None
 def finish(self):self.closepart();return {'parts':self.parts,'part_bytes':32*1024*1024,'concatenated_tar_sha256':self.h.hexdigest(),'tar_bytes':sum(x['bytes']for x in self.parts)}
stream=Parts(); archive=tarfile.open(fileobj=stream,mode='w|',format=tarfile.USTAR_FORMAT);members=[];physical=[];objects={};parsed=[];gitrefs={}
for key,root in roots.items():
 for p in sorted(root.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(root).as_posix();data=p.read_bytes();h=sha(data);e={'root':key,'path':rel,'bytes':len(data),'sha256':h}
  if p.is_symlink():e['symlink']=os.readlink(p)
  if key=='OT02' and rel.startswith('cmake-build/') and rel not in bound:
   e.update(storage='omitted_reproducible_bulk_build',reason='Unbound normal CMake intermediate/generated build artifact; all bound executable/object/config/flags/link/log controls are retained. Reproduction needs source.tar.gz, cmake-build.json, cmake_build.py, build-recipe.json and external dependencies; no independent runtime reproduction is claimed.');physical.append(e);continue
  if h not in objects:
   oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
   if oid in blobpaths:
    reference={'repository':str(R),'commit':C,'path':blobpaths[oid],'blob':oid};assert sha(git(R,'cat-file','blob',oid))==h
    objects[h]={'bytes':len(data),'sha256':h,'storage':'immutable_git','git':reference};gitrefs[h]=reference
   else:
    raw=data.startswith(b'\x1f\x8b');stored=data if raw else gzip.compress(data,mtime=0);name='objects/'+h+('.raw' if raw else '.gz');info=tarfile.TarInfo(name);info.size=len(stored);info.mode=0o444;info.mtime=0;archive.addfile(info,io.BytesIO(stored));
    obj={'bytes':len(data),'sha256':h,'storage':'bundle','member':name,'encoding':'identity'if raw else 'gzip','stored_bytes':len(stored),'stored_sha256':sha(stored)};objects[h]=obj;members.append({'path':name,'bytes':len(stored),'sha256':sha(stored)})
  e['storage']='object';e['object']=h;physical.append(e)
  if p.suffix=='.json':
   try:
    d=json.loads(data);parsed.append({'root':key,'path':rel,'kind':type(d).__name__,'entries':len(d)if isinstance(d,(dict,list))else None})
   except (ValueError,UnicodeError) as ex:parsed.append({'root':key,'path':rel,'retained_parse_failure':str(ex)})
 print(key,'read complete physical files',sum(e['root']==key for e in physical),flush=True)
archive.close();bundle=stream.finish();bundle['members']=members
write(D/'physical-files.json',{'roots':{k:str(v)for k,v in roots.items()},'files':physical});write(D/'objects.json',objects);write(D/'bundle.json',bundle);write(D/'json-read-inventory.json',parsed)
# Every declared seal member, including nested receipt.json names, is checked.
checks=[]
def checkmap(root,mapping):
 n=0
 for p,v in mapping.items():
  d=(root/p).read_bytes();hh=v if isinstance(v,str)else v['sha256'];assert sha(d)==hh,(root,p)
  if isinstance(v,dict)and'bytes'in v:assert len(d)==v['bytes']
  n+=1
 return n
checks.append({'name':'OT02 target','members':checkmap(roots['OT02'],target['payload'])});checks.append({'name':'OT02 final','members':checkmap(roots['OT02'],ready['final_files'])})
for key,f in [('dispatch','ROOT-dispatch-seal.json'),('OT04','seal.json'),('JC04','content-manifest.json')]:
 j=json.loads((roots[key]/f).read_bytes());ls=j.get('files',j.get('entries'));mapping=ls if isinstance(ls,dict)else{x['path']:x for x in ls};checks.append({'name':key+'/'+f,'members':checkmap(roots[key],mapping)})
j=json.loads((roots['JC04']/'seal.json').read_bytes());checks.append({'name':'JC04 all review artifacts','members':checkmap(roots['JC04'],{x['path']:x for x in j['all_review_artifacts']})})
# Original output map omission is preserved and repaired only by ROOT's additive closure.
j=json.loads((roots['dispatch']/'preflight-complete-closure.json').read_bytes())
for x in j['additional_immutable_inputs']:
 d=(roots['preflight']/x['path']).read_bytes();assert len(d)==x['bytes']and sha(d)==x['sha256'];assert git(R,'show',x['immutable_commit']+':'+x['immutable_path'])==d
# Complete original JC04 input object bytes and all 26,422 logical originals.
j=json.loads((roots['JC04']/'inputs/index.json').read_bytes());decoded={}
for x in j:
 if x['object']not in decoded:
  raw=(roots['JC04']/x['object']).read_bytes();d=gzip.decompress(raw);decoded[x['object']]=(sha(raw),sha(d),len(d))
 assert decoded[x['object']]==(x['object_sha256'],x['sha256'],x['bytes'])
checks.append({'name':'JC04 original inputs','logical_files':len(j),'distinct_gzip_objects':len(decoded),'stored_and_decoded_hashes_verified':True})
# Full source manifest scope and complete source archive are separate authorities.
j=json.loads((roots['OT02']/'source-manifest.json').read_bytes());scip=Path('/home/sgusev/repo/scip-dev');proc=subprocess.Popen(['git','--no-optional-locks','-C',str(scip),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for p,x in j['files'].items():
 proc.stdin.write((x['git_blob']+'\n').encode());proc.stdin.flush();head=proc.stdout.readline().split();n=int(head[2]);data=proc.stdout.read(n);assert proc.stdout.read(1)==b'\n';assert sha(data)==x['sha256'];assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==x['git_blob']
proc.stdin.close();assert proc.wait()==0
checks.append({'name':'candidate source manifest','members':len(j['files']),'scope':'doc/nuclear-root-bounds.md, src/** and tests/nuclear/**; not the whole Git repository','head':j['head']})
archives=[]
for key,rel in [('OT02','source.tar.gz'),('OT04','reviews/round1-payload.tar.gz')]:
 entries=[]
 with tarfile.open(roots[key]/rel,'r:gz') as t:
  for m in t:
   if m.isfile():d=t.extractfile(m).read();entries.append({'path':m.name,'bytes':len(d),'sha256':sha(d)})
 archives.append({'root':key,'path':rel,'files':entries})
write(D/'embedded-archive-members.json',archives);write(O/'support/input-verification.json',{'status':'PASS','checks':checks,'expected_seals':expected,'physical_files':len(physical),'objects':len(objects),'immutable_git_objects':len(gitrefs),'omitted_bulk_files':sum(e['storage'].startswith('omitted')for e in physical),'bundle_parts':len(bundle['parts'])})
print(json.dumps(json.loads((O/'support/input-verification.json').read_text()),indent=2),flush=True)
