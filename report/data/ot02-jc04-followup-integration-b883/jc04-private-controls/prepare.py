"""Private metadata/custody and document preparation only; never import input programs."""
from pathlib import Path, PurePosixPath
import gzip, hashlib, io, json, os, stat, subprocess, tarfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report'); O=B/'report-jc04-post-fixed-proposal-b883'; P=B/'diagnostics/jc04-post-fixed-native-checkpoint'; A=B/'diagnostics/jc04-post-fixed-next-step-audit'; OLD=R/'report/data/three-component-ot02-ot04-jc04-b883'; NS='report/data/jc04-authentic-post-fixed-b883'; D=O/'proposed'/NS
S=O/'support'; S.mkdir(); D.mkdir(parents=True)
def sha(d):return hashlib.sha256(d).hexdigest()
def load(p):return json.loads(p.read_bytes())
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def info(p):d=p.read_bytes();return {'bytes':len(d),'sha256':sha(d)}
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
def safe(p):return bool(p) and not PurePosixPath(p).is_absolute() and '..' not in PurePosixPath(p).parts
assert info(R/'report/chapters/shared-scalar-graphs.tex')=={'bytes':14282,'sha256':'27b9c63a3a99b6362c667ec5db592012679030a213c9eb295cf3550eeffde962'}
for path,h in [(B/'jc04-post-fixed-root-intake/TASK-report-proposal.txt','c9cc1c68f410c60e2e7b446d984f6355667d6e3c745c31b184de6eddf8d531a7'),(B/'jc04-post-fixed-root-intake/ROOT-private-report-release.json','0231490c71262529bbe2e603defeabd22c9cef5cee10273a9b9ca55ce928c9df'),(P/'seal.json','f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'),(A/'receipt.json','bc03692a5cd157eb606aaa3fdbd11530312d8baa4ee8ba80c6e3f0594418a444')]:assert info(path)['sha256']==h
checkpoint=R/'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json'; assert info(checkpoint)['sha256']=='5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670'
current=load(checkpoint)
for p,x in current['owned_files_except_this_control'].items():assert info(R/p)==x,p
protected=load(B/'preserved-worktree.json');assert len(protected['files'])==476
for p,h in protected['files'].items():assert info(R/p)['sha256']==h,p
write(S/'protected-before.json',protected)
# Freeze all current report source plus every checkpoint-bound byte and protected byte.
paths=set(current['owned_files_except_this_control'])|set(protected['files'])|{'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json','report/main.pdf'}
paths|={p.relative_to(R).as_posix() for p in (R/'report').rglob('*') if p.is_file() and p.suffix in ('.tex','.sty','.cls')}
write(S/'shared-before.json',{p:info(R/p) for p in sorted(paths)})
repos=[R,Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-7712fd54')]
# Discover no checkouts: record existing repositories named in archived immutable references too.
oldobjects=load(OLD/'objects.json')
repos+= [Path(x['git']['repository']) for x in oldobjects.values() if x['storage']=='immutable_git']
gitbefore={}
for repo in sorted(set(repos)):
 idx=Path(git(repo,'rev-parse','--path-format=absolute','--git-path','index').decode().strip())
 gitbefore[str(repo)]={'head':git(repo,'rev-parse','HEAD').decode().strip(),'refs':git(repo,'show-ref').decode(),'status':git(repo,'status','--porcelain=v1','--untracked-files=all').decode(),'index_path':str(idx),'index':info(idx)}
write(S/'git-before.json',gitbefore)
(S/'owner-preimage.tex').write_bytes((R/'report/chapters/shared-scalar-graphs.tex').read_bytes())
(S/'main-preimage.tex').write_bytes((R/'report/main.tex').read_bytes())
(S/'draft-checkpoint.json').write_bytes(checkpoint.read_bytes())
(S/'inspection-failure.txt').write_text('Read-only exploratory schema inspection failed with KeyError: slice(None, 2, None) when treating the static audit output-manifest object as a list. No input/output mutation occurred. Subsequent preparation reads the actual schema. Earlier first rg returned exit 1 with no AGENTS.md matches. These were inspection failures, not scientific checks.\n')
seal=load(P/'seal.json'); manifest=load(P/'content-manifest.json');assert len(manifest)==20049
expected={x['path']:x for x in manifest+seal['review_members']};assert len(expected)==20125
for p in ['seal.json','content-manifest.json','closure-after.json']:expected[p]={'path':p,**info(P/p)}
assert {p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()}==set(expected)
assert info(P/'closure-after.json')['sha256']==seal['closure_after_sha256']
for x in seal['reviews']:
 assert info(P/x['path'])['sha256']==x['sha256'];v=load(P/x['path']);assert v['status']=='PASS' and v['whole_final'] and v['manifest_sha256']==seal['manifest_sha256'] and not v['blocking_findings'] and not v.get('conditions',[])
# Preserve old recovery maps in new namespace, but never duplicate their huge TAR parts.
for name in ['objects.json','bundle.json','physical-files.json']:(D/'prior-maps').mkdir(exist_ok=True);(D/'prior-maps'/name).write_bytes((OLD/name).read_bytes())
prior={'report_relative_directory':'report/data/three-component-ot02-ot04-jc04-b883','maps':{n:info(OLD/n) for n in ['objects.json','bundle.json','physical-files.json']},'parts':load(OLD/'bundle.json')['parts'],'tar_bytes':load(OLD/'bundle.json')['tar_bytes'],'concatenated_tar_sha256':load(OLD/'bundle.json')['concatenated_tar_sha256']}
write(D/'prior-storage.json',prior)
roots={'P':P,'next-step-audit':A,'ROOT-intake':B/'jc04-post-fixed-root-intake'}
records=[];objects={};jsonreads=[];readbytes=0
for root,base in roots.items():
 for p in sorted(base.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(base).as_posix();assert safe(rel);raw=p.read_bytes();h=sha(raw);readbytes+=len(raw)
  x={'root':root,'path':rel,'bytes':len(raw),'sha256':h,'object':h,'mode':stat.S_IMODE(p.lstat().st_mode),'physical_type':'symlink' if p.is_symlink() else 'regular'}
  if p.is_symlink():x['symlink_target']=os.readlink(p)
  if root=='P':assert expected[rel]['bytes']==len(raw) and expected[rel]['sha256']==h,rel
  records.append(x)
  if p.suffix=='.json':
   try:z=json.loads(raw);jsonreads.append({'root':root,'path':rel,'sha256':h,'status':'parsed_entire','type':type(z).__name__,'items':len(z) if hasattr(z,'__len__') else None})
   except (ValueError,UnicodeDecodeError) as e:jsonreads.append({'root':root,'path':rel,'sha256':h,'status':'preserved_parse_failure','error':str(e)})
  if h in objects:continue
  if h in oldobjects:
   old=oldobjects[h];assert len(raw)==old['bytes'];objects[h]={'bytes':len(raw),'sha256':h,'storage':'prior','prior_object':h}
  else:
   stored=gzip.compress(raw,compresslevel=9,mtime=0);parts=[]
   for i,start in enumerate(range(0,len(stored),32_000_000),1):
    chunk=stored[start:start+32_000_000];relobj=f'objects/{h}.gz.part{i:03}';q=D/relobj;q.parent.mkdir(exist_ok=True);q.write_bytes(chunk);parts.append({'path':relobj,'bytes':len(chunk),'sha256':sha(chunk)})
   objects[h]={'bytes':len(raw),'sha256':h,'storage':'local_gzip_parts','stored_bytes':len(stored),'stored_sha256':sha(stored),'parts':parts}
# Keep original ROOT verification code/log as exact extra custody inputs.
for name in ['jc04-post-fixed-root-intake.py','jc04-post-fixed-root-intake.log']:
 p=B/name;raw=p.read_bytes();h=sha(raw);records.append({'root':'ROOT-verification','path':name,'bytes':len(raw),'sha256':h,'object':h,'physical_type':'regular','mode':stat.S_IMODE(p.stat().st_mode)})
 if h not in objects:
  rel=f'objects/{h}.gz.part001';s=gzip.compress(raw,mtime=0);(D/rel).write_bytes(s);objects[h]={'bytes':len(raw),'sha256':h,'storage':'local_gzip_parts','stored_bytes':len(s),'stored_sha256':sha(s),'parts':[{'path':rel,'bytes':len(s),'sha256':sha(s)}]}
write(D/'physical-recovery-map.json',{'roots':{k:str(v) for k,v in roots.items()}|{'ROOT-verification':str(B)},'files':records,'no_omissions':True,'P_physical_members':20128,'P_logical_bytes':sum(x['bytes'] for x in records if x['root']=='P')})
write(D/'objects.json',objects);write(S/'json-read-inventory.json',jsonreads)
# Full nested logical history map with physical gzip CONTAINER identity as a separate link.
nested=[];physical={(x['root'],x['path']):x for x in records}
for x in load(P/'prior/inputs/index.json'):
 container='prior/'+x['object'];c=physical['P',container];assert c['sha256']==x['object_sha256']
 nested.append({'logical_path':x['path'],'container_root':'P','container_path':container,'container_bytes':c['bytes'],'container_sha256':c['sha256'],'decoded_bytes':x['bytes'],'decoded_sha256':x['sha256']})
write(D/'nested-historical-map.json',nested)
# Archive inventory keeps symlink identities without extraction or code execution.
archive=[]
with tarfile.open(P/'source8cb.tar','r:') as t:
 for m in t:
  assert safe(m.name)
  assert m.isdir() or m.isfile() or m.issym(),m.name
  a={'path':m.name,'type':'directory' if m.isdir() else 'symlink' if m.issym() else 'regular','mode':m.mode,'bytes':m.size}
  if m.issym():a['target']=m.linkname
  if m.isfile():a['sha256']=sha(t.extractfile(m).read())
  archive.append(a)
write(D/'source-archive-identities.json',archive)
leaf=O/'proposed/report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex';leaf.parent.mkdir(parents=True,exist_ok=True);leaf.write_bytes((P/'report.tex').read_bytes());assert info(leaf)=={'bytes':26529,'sha256':'d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64'}
write(S/'input-closure.json',{'scope':'Metadata/custody, not scientific replay or new vote','P_files':20128,'P_payload':20049,'P_reviews':76,'P_controls':3,'P_logical_bytes':sum(x['bytes'] for x in records if x['root']=='P'),'all_physical_inputs':len(records),'unique_objects':len(objects),'reused_prior_objects':sum(x['storage']=='prior' for x in objects.values()),'local_objects':sum(x['storage']=='local_gzip_parts' for x in objects.values()),'nested_paths':len(nested),'nested_distinct_containers':len({x['container_sha256'] for x in nested}),'scientific_leaf':info(leaf),'current_checkpoint':info(checkpoint),'packet_seal':info(P/'seal.json'),'audit_receipt':info(A/'receipt.json'),'shared_snapshot_files':len(paths),'children':0,'scientific_native_runs':0,'private_document_build_only':True})
print(json.dumps(load(S/'input-closure.json'),indent=2))
