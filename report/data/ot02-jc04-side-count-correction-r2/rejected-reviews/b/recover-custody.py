import pathlib,json,hashlib,gzip,io,tarfile,subprocess,bisect,os
O=pathlib.Path(__file__).parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/jc04-authentic-post-fixed-b883';S=json.loads((D/'prior-storage.json').read_text());P=R/S['report_relative_directory'];objects=json.loads((D/'objects.json').read_text());prior=json.loads((D/'prior-maps/objects.json').read_text());physical=json.loads((D/'physical-recovery-map.json').read_text())['files'];nested=json.loads((D/'nested-historical-map.json').read_text());bundle=json.loads((P/'bundle.json').read_text());errors=[]
def check(b,h,n):
 assert len(b)==n,(len(b),n);assert hashlib.sha256(b).hexdigest()==h,h
class Parts(io.RawIOBase):
 def __init__(self,paths):self.fs=[p.open('rb') for p in paths];self.ends=[];s=0;self.pos=0
 def setup(self):
  self.starts=[];s=0
  for f in self.fs:self.starts.append(s);s+=os.fstat(f.fileno()).st_size
  self.size=s;return self
 def seekable(self):return True
 def readable(self):return True
 def tell(self):return self.pos
 def seek(self,p,w=0):self.pos=p if w==0 else self.pos+p if w==1 else self.size+p;return self.pos
 def read(self,n=-1):
  if n<0:n=self.size-self.pos
  out=[]
  while n>0 and self.pos<self.size:
   i=bisect.bisect_right(self.starts,self.pos)-1;f=self.fs[i];f.seek(self.pos-self.starts[i]);b=f.read(n);out.append(b);self.pos+=len(b);n-=len(b)
  return b''.join(out)
for name,v in S['maps'].items():
 for base in [P,D/'prior-maps']:check((base/name).read_bytes(),v['sha256'],v['bytes'])
h=hashlib.sha256();total=0
for v in S['parts']:
 b=(P/v['path']).read_bytes();check(b,v['sha256'],v['bytes']);h.update(b);total+=len(b)
assert h.hexdigest()==S['concatenated_tar_sha256'] and total==S['tar_bytes']
stream=Parts([P/v['path'] for v in S['parts']]).setup();tar=tarfile.open(fileobj=stream,mode='r:');members={};expected={v['path']:v for v in bundle['members']}
for m in tar:
 assert m.isfile() and not m.name.startswith('/') and '..' not in pathlib.PurePosixPath(m.name).parts and m.name not in members
 b=tar.extractfile(m).read();v=expected[m.name];check(b,v['sha256'],v['bytes']);members[m.name]=m
assert set(members)==set(expected)
by_object={}
for v in physical:by_object.setdefault(v['object'],[]).append((v['root'],v['path']))
by_container={}
for v in nested:by_container.setdefault(v['container_sha256'],[]).append(v)
keep={'assessment.json','results.json','fixed-controls.json','offline-policies.json','source-map.json','raw-audit.json','controls.json','ordinary-controls.json','invocations.json','observer.c','observer.diff','waterno2_06.nl','content-manifest.json','seal.json'}
saved={};verified={};nested_checks=0;archive_checks=0
for key,v in objects.items():
 if v['storage']=='prior':
  q=prior[v['prior_object']]
  if q['storage']=='bundle':
   b=tar.extractfile(members[q['member']]).read();check(b,q['stored_sha256'],q['stored_bytes']);b=gzip.decompress(b) if q['encoding']=='gzip' else b
  else:
   g=q['git'];b=subprocess.check_output(['git','--no-optional-locks','-C',g['repository'],'show',g['commit']+':'+g['path']]);assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==g['blob']
  check(b,q['sha256'],q['bytes'])
 else:
  chunks=[]
  for part in v['parts']:
   b=(D/part['path']).read_bytes();check(b,part['sha256'],part['bytes']);chunks.append(b)
  b=b''.join(chunks);check(b,v['stored_sha256'],v['stored_bytes']);b=gzip.decompress(b)
 check(b,key,v['bytes']);verified[key]=len(b)
 if key in by_container:
  z=gzip.decompress(b)
  for w in by_container[key]:check(b,w['container_sha256'],w['container_bytes']);check(z,w['decoded_sha256'],w['decoded_bytes']);nested_checks+=1
 for root,path in by_object.get(key,[]):
  wanted=(root=='P' and (path in keep or path.startswith('native/') or path in ['source8cb/src/scip/sepa_sharedscalar.c','source8cb/src/scip/sepa_sharedscalar.h'])) or (root=='next-step-audit' and path in ['report.md','CONDITIONAL-TASK.md','receipt.json','output-manifest.json'])
  if wanted:
   dest=O/'recovered'/root/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);saved[root+'/'+path]=key
  if root=='P' and path=='source8cb.tar':
   with tarfile.open(fileobj=io.BytesIO(b),mode='r:') as a:
    facts=[]
    for m in a:
     fact={'bytes':m.size,'mode':m.mode,'path':m.name,'type':'regular' if m.isfile() else 'directory' if m.isdir() else 'symlink' if m.issym() else 'other'}
     if m.isfile():fact['sha256']=hashlib.sha256(a.extractfile(m).read()).hexdigest()
     if m.issym():fact['target']=m.linkname
     facts.append(fact)
    expected_archive=json.loads((D/'source-archive-identities.json').read_text())
    assert facts==expected_archive,(facts[:1],expected_archive[:1]);archive_checks=len(facts)
for v in physical:assert verified[v['object']]==v['bytes'] and v['object']==v['sha256']
assert nested_checks==len(nested)
res={'status':'PASS','distinct_objects':len(verified),'physical_bindings':len(physical),'P_files':sum(v['root']=='P' for v in physical),'P_bytes':sum(v['bytes'] for v in physical if v['root']=='P'),'nested_history_bindings':nested_checks,'archive_entries':archive_checks,'tar_members':len(members),'prior_tar_bytes':total,'selected_recoveries':saved,'scope':'metadata and byte recovery only; no captured code imported or executed'}
(O/'custody-results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({k:v for k,v in res.items() if k!='selected_recoveries'},indent=2))
