"""New stdlib metadata/transport only; never execute or import evidence programs."""
from pathlib import Path
import collections, gzip, hashlib, io, json, os, stat, subprocess, tarfile, zipfile
O=Path(__file__).resolve().parent; B=O.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=B/'report-jc01-code-proposal-41125218340'
ROOTS={'theory':B/'diagnostics/discopt-affine-cancellation','native':B/'diagnostics/discopt-affine-native-acquisition','root-theory-intake':B/'diagnostic-root-intakes/discopt-affine-cancellation'}
NS='report/data/jc01-affine-cancellation-b4ca'; D=O/'proposed'/NS
S=O/'support'; S.mkdir(); D.mkdir(parents=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def info(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
def load(p):return json.loads(p.read_bytes())
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def git(p,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(p),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
pins={'theory':{'ready.json':'dccbcb6e44406035f56b8f8e0c75136f5ac8a0cb9e9e441c6b7f400882bb6fb4','SUBJECT.json':'0fccca1c5463f5ff33c71c3b5dbe3a13ba659ec6b91f076d919bbc865dc9b980','SEAL.json':'08499cdaa4dfc2aa3ecbd3c68dbaf7b7df29481a6de6847ee9b6a76448866fcc'},'native':{'ready.json':'899cd2d042d5e4af68c3675f5958597175c89645c906bd2422e0af5427edcbaf','SUBJECT.json':'8f78498a5482f8c26de872c820e7aa7a442a7caa83a5b6026559286c8c879dcd','SEAL.json':'5ee181777d56c203312d355900cd1b055821da4e357ce79697a51c3539a47bed'}}
authentication=[]
for root,p in ROOTS.items():
 if root not in pins:continue
 for rel,h in pins[root].items():assert info(p/rel)['sha256']==h,(root,rel)
 for rel in ['SUBJECT.json','MANIFEST.json']:
  m=load(p/rel)
  for x in m['files']:assert info(p/x['path'])=={k:x[k] for k in ('bytes','sha256')},(root,x['path'])
  authentication.append({'root':root,'manifest':rel,'members':len(m['files']),**info(p/rel)})
 physical={q.relative_to(p).as_posix() for q in p.rglob('*') if q.is_file()}
 assert physical=={x['path'] for x in load(p/'MANIFEST.json')['files']}|{'MANIFEST.json','SEAL.json','ready.json'}
 assert info(p/'MANIFEST.json')=={k:load(p/'SEAL.json')['manifest'][k] for k in ('bytes','sha256')}
 for x in load(p/'source-manifest.json'):
  raw=git(Path('/home/sgusev/repo/discopt-dev'),'show',x['commit']+':'+x['path']);assert sha(raw)==x['sha256'];assert raw==(p/x['copy']).read_bytes()
 assert load(p/'ready.json')['ready_for_code'] is False
 for review in load(p/'ready.json')['reviews']:
  for k,x in review.items():assert info(p/x['path'])=={a:x[a] for a in ('bytes','sha256')}
assert info(C/'seal.json')['sha256']=='1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'
for x in load(C/'seal.json')['files']:assert info(C/x['path'])=={k:x[k] for k in ('bytes','sha256')},x['path']
write(S/'input-authentication.json',{'status':'PASS_METADATA_ONLY','packets':authentication,'code_proposal_seal':info(C/'seal.json'),'code_proposal_files':len(load(C/'seal.json')['files']),'source_snapshots_against_Git':55,'prior_votes_transferred':False})
owner='report/chapters/jc01-cardinality-anchors.tex';pre=(C/'proposed'/owner).read_bytes()
assert sha(pre)=='6f0fcc9a39456c32dfa3d0a8235ff0c3f5356b6d7d88002c1a9d815a6ab390ff'
assert (R/owner).read_bytes()==(C/'support/owner-preimage.tex').read_bytes()
(S/'required-future-owner-preimage.tex').write_bytes(pre)
(S/'published-owner-at-entry.tex').write_bytes((R/owner).read_bytes())
protected=load(B/'preserved-worktree.json');assert len(protected['files'])==476
for p,h in protected['files'].items():assert info(R/p)['sha256']==h,p
assert not set(git(R,'diff','--cached','--name-only','-z').decode().split('\0')).intersection(protected['files'])
write(S/'protected-before.json',protected)
anchors={'published_git':'b4ca89ba883060ac8eca0db0fc93c4c606ad006e','reportgate':{'path':'report/data/ot02-jc04-side-count-correction-r2/root-integration.json','sha256':'d89a66f82b26d78b5b566e10124910d849ddf05a9e6b27170b6c50455cb36770'},'source_manifest':{'path':'report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json','sha256':'6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757'},'PDF':{'path':'report/main.pdf','sha256':'cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'}}
for k in ('reportgate','source_manifest','PDF'):
 x=anchors[k];assert sha(git(R,'show',anchors['published_git']+':'+x['path']))==x['sha256'];assert info(R/x['path'])['sha256']==x['sha256']
write(S/'published-anchors.json',anchors)
for rel in ['PROTOCOL.md','report/README.md','report/main.tex','report/preamble/ot05-calibration.tex','report/data/ot02-jc04-side-count-correction-r2/root-integration.json','report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json']:
 p=S/'context'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/rel).read_bytes())
state={}
for repo in [R,Path('/home/sgusev/repo/minlp-bench'),Path('/home/sgusev/repo/discopt-dev'),Path('/home/sgusev/repo/scip-dev'),Path('/home/sgusev/repo/minlp-notes')]:
 idx=Path(git(repo,'rev-parse','--path-format=absolute','--git-path','index').decode().strip())
 state[str(repo)]={'head':git(repo,'rev-parse','HEAD').decode().strip(),'refs':git(repo,'show-ref').decode(),'index_path':str(idx),'index':info(idx),'status_hex':git(repo,'status','--porcelain=v1','-z').hex()}
write(S/'git-before.json',state)
records=[];dirs=[];first={}
for root,base in ROOTS.items():
 for dp,dns,fns in os.walk(base,followlinks=False):
  for name in sorted(dns+fns):
   p=Path(dp)/name;st=p.lstat();x={'root':root,'path':p.relative_to(base).as_posix(),'mode':stat.S_IMODE(st.st_mode),'mtime_ns':st.st_mtime_ns,'original_device':st.st_dev,'original_inode':st.st_ino}
   if stat.S_ISDIR(st.st_mode):x['physical_type']='directory';dirs.append(x);continue
   if stat.S_ISLNK(st.st_mode):x.update(physical_type='symlink',target=os.readlink(p),link_text_sha256=sha(os.fsencode(os.readlink(p))))
   else:
    assert stat.S_ISREG(st.st_mode);x.update(physical_type='regular',**info(p));x['object']=x['sha256'];first.setdefault(x['sha256'],p)
   records.append(x)
write(D/'physical-recovery-map.json',{'roots':{k:str(v) for k,v in ROOTS.items()},'files':records,'directories':dirs,'no_basename_exclusions':True,'dependency':'Complete P/source/dispatch/preflight closure is required through exact immutable prior code proposal and its own recovery map, not duplicated here.'})
# Reuse published report hash objects and exact required-future proposal objects.
maps=[(R,m,'published_report') for m in sorted((R/'report/data').glob('*/objects.json'))]+[(C/'proposed',C/'proposed/report/data/discopt-jc01-qualified-41125218340/objects.json','required_future_code_proposal')]
reuse={}
for base,mp,authority in maps:
 for h,x in load(mp).items():
  if h not in first or h in reuse or x['storage']!='local_gzip_parts':continue
  parts=[]
  for z in x['parts']:
   p=mp.parent/z['path'];assert info(p)=={k:z[k] for k in ('bytes','sha256')};parts.append({**z,'path':p.relative_to(base).as_posix()})
  packed=b''.join((base/z['path']).read_bytes() for z in parts);raw=gzip.decompress(packed);assert sha(raw)==h
  reuse[h]={'storage':'report_gzip_parts','authority':authority,'bytes':len(raw),'sha256':h,'parts':parts,'stored_bytes':len(packed),'stored_sha256':sha(packed)}
objects={}
for h,p in first.items():
 if h in reuse:objects[h]=reuse[h];continue
 raw=p.read_bytes();packed=gzip.compress(raw,compresslevel=6,mtime=0);parts=[]
 for i,start in enumerate(range(0,len(packed),32*1024*1024),1):
  z=packed[start:start+32*1024*1024];rel=f'objects/{h}.gz.part{i:03}';q=D/rel;q.parent.mkdir(exist_ok=True);q.write_bytes(z);parts.append({'path':rel,**info(q)})
 objects[h]={'storage':'local_gzip_parts','bytes':len(raw),'sha256':h,'parts':parts,'stored_bytes':len(packed),'stored_sha256':sha(packed)}
write(D/'objects.json',objects)
containers=[]
for h,p in first.items():
 raw=p.read_bytes()
 if not (raw[:2]==b'\x1f\x8b' or raw[:4]==b'PK\x03\x04' or p.name.endswith('.tar')):continue
 x={'physical_object':h,'example_path':str(p),'physical':info(p)};payload=raw
 if raw[:2]==b'\x1f\x8b':payload=gzip.decompress(raw);x['gzip_decoded']={'bytes':len(payload),'sha256':sha(payload)}
 if p.name.endswith(('.tar','.tgz','.tar.gz')):
  with tarfile.open(fileobj=io.BytesIO(payload),mode='r:') as t:
   rows=[]
   for m in t:
    row={'path':m.name,'type':m.type.decode('ascii'),'mode':m.mode,'bytes':m.size,'linkname':m.linkname}
    if m.isfile():row['sha256']=sha(t.extractfile(m).read())
    rows.append(row)
   x['tar_members']=rows
 if raw[:4]==b'PK\x03\x04':
  with zipfile.ZipFile(io.BytesIO(raw)) as z:x['zip_members']=[{'path':m.filename,'mode':m.external_attr>>16,'bytes':m.file_size,'sha256':sha(z.read(m))} for m in z.infolist()]
 containers.append(x)
write(D/'container-identities.json',containers)
ext=load(C/'proposed/report/data/discopt-jc01-qualified-41125218340/external-symlink-identities.json')
write(D/'external-symlink-identities.json',{'inherited_required_dependency':ext,'scope':'Exact identity record; no new runtime installation or post-native continuity qualification.'})
transform=[]
for root,leaf in [('theory','jc01-affine-cancellation-theory'),('native','jc01-affine-cancellation-native')]:
 raw=(ROOTS[root]/'report-ready.tex').read_bytes();start=raw.index(b'\\begin{document}')+len(b'\\begin{document}');end=raw.rindex(b'\\end{document}')
 body=raw[start:end];p=O/'proposed/report/chapters/evidence'/f'{leaf}.tex';p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body)
 orig=D/'originals'/root/'report-ready.tex';orig.parent.mkdir(parents=True,exist_ok=True);orig.write_bytes(raw)
 transform.append({'root':root,'original_path':orig.relative_to(O/'proposed').as_posix(),'original':info(orig),'component_path':p.relative_to(O/'proposed').as_posix(),'component':info(p),'body_byte_start_inclusive':start,'body_byte_end_exclusive':end,'preamble':{'bytes':start,'sha256':sha(raw[:start])},'trailer':{'bytes':len(raw)-end,'sha256':sha(raw[end:])},'transformation':'Exact byte slice strictly between standalone document markers; every body byte, formula, word, heading and label unchanged. Preamble is not executed by report; wrapper supplies formatting support.'})
write(D/'source-body-transformations.json',transform)
summary={'physical_files':len(records),'directories':len(dirs),'regular_files':sum(x['physical_type']=='regular' for x in records),'symlinks':sum(x['physical_type']=='symlink' for x in records),'hardlink_groups':sum(n>1 for n in collections.Counter((x['original_device'],x['original_inode']) for x in records if x['physical_type']=='regular').values()),'logical_bytes':sum(x.get('bytes',0) for x in records),'unique_objects':len(objects),'reused_objects':len(reuse),'new_stored_bytes':sum(x['stored_bytes'] for x in objects.values() if x['storage']=='local_gzip_parts'),'container_objects':len(containers),'roots':{r:sum(x['root']==r for x in records) for r in ROOTS},'closure_missing':[]}
write(D/'custody-summary.json',summary);print(json.dumps(summary,indent=2))
