"""Preserve changed-report preparation evidence as opaque, deduplicated bytes."""
from pathlib import Path
import os,json,hashlib,tarfile,io,shutil,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'combined-report-publication-20261031';DEST=R/'report/data/combined-report-review-20261031'
ROOTS=['combined-jc01-ot02-root-integration-20261031','combined-jc01-ot02-integration-custody','combined-jc01-ot02-active-metadata-check','combined-jc01-ot02-actual-readback-r2','combined-jc01-ot02-actual-readback-r4','official-data-reviews/discopt-jc01-41142523410-a','official-data-reviews/discopt-jc01-41142523410-b','jc01-r2-first-admission-delta','jc01-first-admission-affected-check']
def digest(data):return hashlib.sha256(data).hexdigest()
def sha(p):return digest(p.read_bytes())
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def meta(s):return dict(mode=stat.S_IMODE(s.st_mode),uid=s.st_uid,gid=s.st_gid,mtime_ns=s.st_mtime_ns)
def concat(parts):
 out=io.BytesIO()
 for p in parts:out.write(p.read_bytes())
 return out.getvalue()
assert not DEST.exists();DEST.mkdir()
records=[];directories=[];objects={};aliases={};aliasno=0
for root in ROOTS:
 base=B/root;assert base.is_dir()
 for parent,ds,fs in os.walk(base,followlinks=False):
  pp=Path(parent);directories.append(dict(root=root,path=str(pp.relative_to(base)),**meta(pp.lstat())))
  for dirname in list(ds):
   dp=pp/dirname
   if dp.is_symlink():
    records.append(dict(root=root,path=str(dp.relative_to(base)),type='symlink',target=os.readlink(dp),**meta(dp.lstat())));ds.remove(dirname)
  for name in sorted(fs):
   p=pp/name;rel=str(p.relative_to(base));s=p.lstat();row=dict(root=root,path=rel,**meta(s))
   if p.is_symlink():row.update(type='symlink',target=os.readlink(p));records.append(row);continue
   assert p.is_file(),str(p)
   data=p.read_bytes();h=digest(data);row.update(type='file',bytes=len(data),sha256=h)
   key=(s.st_dev,s.st_ino)
   if s.st_nlink>1:
    if key not in aliases:aliases[key]=len(aliases)+1
    row['hardlink_group']=aliases[key]
   storage=None
   if root=='combined-jc01-ot02-integration-custody' and rel.startswith('proposed/report/data/'):
    existing=R/rel.removeprefix('proposed/')
    if existing.is_file() and existing.read_bytes()==data:storage={'kind':'immutable_report_file','path':str(existing.relative_to(R))}
   partdir=None;pattern=None
   if root=='combined-jc01-ot02-integration-custody' and rel=='new-unique-objects.tar.gz':partdir=R/'report/data/jc01-ot02-integration-20261031';pattern='new-unique-objects.tar.gz.part-*'
   if root=='combined-jc01-ot02-root-integration-20261031' and rel=='R2-private-originals.tar.gz':partdir=R/'report/data/jc01-r2-private-proposal-41142523410';pattern='private-originals.tar.gz.part-*'
   if partdir:
    parts=sorted(partdir.glob(pattern));assert parts and concat(parts)==data
    storage={'kind':'ordered_identity_parts','parts':[{'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':sha(p)} for p in parts]}
   if storage is None:storage={'kind':'object','member':'objects/'+h};objects.setdefault(h,p)
   row['storage']=storage;records.append(row)
archive=O/'review-objects.tar.gz'
with tarfile.open(archive,'w:gz',compresslevel=6,format=tarfile.PAX_FORMAT) as tf:
 for h,p in sorted(objects.items()):
  data=p.read_bytes();assert digest(data)==h
  ti=tarfile.TarInfo('objects/'+h);ti.size=len(data);ti.mode=0o444;ti.mtime=0;tf.addfile(ti,io.BytesIO(data))
with tarfile.open(archive,'r:gz') as tf:
 seen=set()
 for member in tf:
  assert member.isfile();h=member.name.removeprefix('objects/');data=tf.extractfile(member).read();assert digest(data)==h and h in objects;seen.add(h)
 assert seen==set(objects)
parts=[]
with archive.open('rb') as f:
 i=0
 while True:
  data=f.read(32*1024*1024)
  if not data:break
  name=f'review-objects.tar.gz.part-{i:03d}';(DEST/name).write_bytes(data);parts.append({'path':str((DEST/name).relative_to(R)),'bytes':len(data),'sha256':digest(data)});i+=1
for row in records:
 p=B/row['root']/row['path']
 if row['type']=='file':assert p.stat().st_size==row['bytes'] and sha(p)==row['sha256'],str(p)
 else:assert os.readlink(p)==row['target']
physical={'schema':1,'scope':'Complete physical preparation and scoped-review originals for the final report update. Saved programs are opaque evidence, not execution authority.','roots':ROOTS,'directories':directories,'files':records,'object_archive':{'sha256':sha(archive),'bytes':archive.stat().st_size,'parts':parts},'file_objects':len(objects),'physical_originals':len(records),'no_recursive_basename_exclusions':True}
dump(DEST/'physical-originals.json',physical)
shutil.copy2(Path(__file__),DEST/'preserve-review-evidence.py')
receipt={'schema':1,'status':'COMPLETE_OPAQUE_CUSTODY','physical_originals':len(records),'directories':len(directories),'unique_stored_objects':len(objects),'new_parts':len(parts),'all_original_bytes_stable':True,'all_objects_read_back':True,'ordered_reference_streams_verified':True,'physical_map_sha256':sha(DEST/'physical-originals.json'),'source_program_sha256':sha(Path(__file__)),'scientific_program_or_saved_recovery_execution':False}
dump(DEST/'custody-receipt.json',receipt);dump(O/'custody-receipt.json',receipt);print(json.dumps(receipt))
