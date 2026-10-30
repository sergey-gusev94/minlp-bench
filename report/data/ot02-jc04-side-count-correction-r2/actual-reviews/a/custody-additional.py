import pathlib,json,hashlib,gzip,tarfile,io,subprocess,collections
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');O=pathlib.Path(__file__).parent;A=R/'report/data/three-component-ot02-ot04-jc04-b883';B=R/'report/data/jc04-authentic-post-fixed-b883';H=lambda b:hashlib.sha256(b).hexdigest();load=lambda p:json.loads(p.read_text())
a=load(A/'objects.json');b=load(B/'objects.json');pa=load(A/'physical-files.json')['files'];pb=load(B/'physical-recovery-map.json')['files'];bundle=load(A/'bundle.json');nested=load(B/'nested-historical-map.json');ns=collections.defaultdict(list)
for x in nested: ns[x['container_sha256']].append(x)
selected=collections.defaultdict(list)
def want(root,p):
 if root in ('next-step-audit','ROOT-intake'):return p.endswith(('.md','.json','.txt'))
 if root=='P':return p in ('results.json','source-map.json','raw-audit.json','fixed-controls.json','assessment.json','offline-policies.json','observer.c','observer.diff','waterno2_06.nl','seal.json','content-manifest.json','invocations.json','controls.json','ordinary-controls.json') or p.startswith('reviews/') and p.endswith(('review.md','receipt.json')) or p.startswith('native/') and p.endswith(('observer.txt','stdout.log','all-settings.set')) or p.startswith('source8cb/') and p.endswith(('sepa_sharedscalar.c','sepa_sharedscalar.h'))
 if root=='JC04':return p in ('results.json','source-map.json','raw-audit.json','summary.json','policy.json','seal.json','read-scopes.md','costs.md','implication-controls.json') or p.startswith('reviews/') and p.endswith(('review.md','receipt.json'))
 if root=='OT04':return (p.startswith('evidence/') and p.endswith(('.json','.gz','.py','.txt','.md'))) or p in ('checks/exact-results.json','checks/summary.json','seal.json','source-read-scopes.json') or p.startswith('evidence/paper/') or p.startswith('reviews/') and p.endswith(('.md','receipt.json')) or p.startswith('evidence/ab5/') and p.endswith(('nlhdlr_quadratic.c','intervalarith.c'))
 if root=='OT02':return p in ('seal.json','ready.json','review-target.json','doc/OT02-NATIVE.md') or p.startswith('reviews/') and p.endswith(('review.md','receipt.json')) or p.endswith('presol_nuclear.c')
 return False
for prefix,arr in [('old',pa),('new',pb)]:
 for x in arr:
  if want(x['root'],x['path']):selected[x['sha256']].append(f"{prefix}/{x['root']}/{x['path']}")
counts=collections.Counter();sizes={}
def consume(h,d):
 assert H(d)==h,(h,'decoded');sizes[h]=len(d);counts['objects']+=1
 if h in ns:
  z=gzip.decompress(d)
  for x in ns[h]:assert H(z)==x['decoded_sha256'] and len(z)==x['decoded_bytes'];counts['nested_paths']+=1
 for name in selected[h]:
  p=O/'recovered'/name;assert '..' not in p.parts;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(d);counts['recovered_files']+=1
parts=bundle['parts'];print('parts',len(parts),flush=True)
class Stream:
 def __init__(self):self.i=0;self.f=None;self.hash=hashlib.sha256()
 def read(self,n=-1):
  assert n>=0
  out=bytearray()
  while len(out)<n:
   if self.f is None:
    if self.i==len(parts):break
    x=parts[self.i];data=(A/x['path']).read_bytes();assert len(data)==x['bytes'] and H(data)==x['sha256'];self.hash.update(data);self.f=io.BytesIO(data);self.i+=1
   v=self.f.read(n-len(out));out.extend(v)
   if not v:self.f=None
  return bytes(out)
s=Stream();bm={x['path']:x for x in bundle['members']};seen=set()
with tarfile.open(fileobj=s,mode='r|') as tf:
 for m in tf:
  assert m.isfile() and m.name in bm and m.name not in seen and '..' not in pathlib.PurePosixPath(m.name).parts
  seen.add(m.name);v=tf.extractfile(m).read();x=bm[m.name];assert H(v)==x['sha256'] and len(v)==x['bytes'];h=pathlib.PurePosixPath(m.name).name.split('.')[0];obj=a[h];d=gzip.decompress(v) if obj['encoding']=='gzip' else v;assert len(d)==obj['bytes'];consume(h,d)
while s.read(65536):pass
assert s.hash.hexdigest()==bundle['concatenated_tar_sha256'];assert seen==set(bm)
for h,x in a.items():
 if x['storage']!='bundle':
  print('git schema',x,flush=True);d=subprocess.check_output(['git','show',x['git']['commit']+':'+x['git']['path']],cwd=R);consume(h,d)
for h,x in b.items():
 if x['storage']=='prior':assert h in sizes and sizes[h]==x['bytes'];counts['reused']+=1
 else:
  z=b''
  for part in x['parts']:
   v=(B/part['path']).read_bytes();assert H(v)==part['sha256'] and len(v)==part['bytes'];z+=v
  assert H(z)==x['stored_sha256'] and len(z)==x['stored_bytes'];d=gzip.decompress(z);assert len(d)==x['bytes'];consume(h,d);counts['local_objects']+=1
for x in pa+pb:
 if x.get('storage')=='omitted_reproducible_bulk_build':counts['explicit_old_omissions']+=1;continue
 assert sizes[x['sha256']]==x['bytes']
res={'counts':dict(counts),'old_physical':len(pa),'new_physical':len(pb),'new_P':sum(x['root']=='P' for x in pb),'new_P_bytes':sum(x['bytes'] for x in pb if x['root']=='P'),'safe_members':len(seen),'errors':[]};(O/'custody.json').write_text(json.dumps(res,indent=2)+'\n');print(res)
