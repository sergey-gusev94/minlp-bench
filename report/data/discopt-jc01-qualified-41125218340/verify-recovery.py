"""Stdlib custody only. Never import or execute any recovered evidence program."""
from pathlib import Path, PurePosixPath
import argparse, collections, gzip, hashlib, io, json, os, shutil, stat, tarfile, zipfile

D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def safe(s):return s and not PurePosixPath(s).is_absolute() and '..' not in PurePosixPath(s).parts
def check(p,x):
 b=p.read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256'],str(p);return b
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--report-root',type=Path,required=True);ap.add_argument('--originals',action='store_true');ap.add_argument('--recover',type=Path);ap.add_argument('--roundtrip-and-remove',action='store_true');a=ap.parse_args()
 assert not a.roundtrip_and_remove or a.recover
 objects=load(D/'objects.json');m=load(D/'physical-recovery-map.json');records=m['files'];refs=collections.defaultdict(list)
 for x in records:
  assert x['root'] in m['roots'] and safe(x['path'])
  if x['physical_type']=='regular':refs[x['object']].append(x)
  else:assert x['physical_type']=='symlink'
 assert set(refs)==set(objects)
 if a.recover:
  assert not a.recover.exists(),'Recovery requires a fresh destination'
  a.recover.mkdir(parents=True)
  for root in m['roots']:(a.recover/root).mkdir()
  for x in m['directories']:
   assert safe(x['path']);(a.recover/x['root']/x['path']).mkdir(parents=True,exist_ok=True)
 hardlinks={};containers={x['physical_object']:x for x in load(D/'container-identities.json')};container_count=0
 for h,x in objects.items():
  assert x['sha256']==h
  if x['storage']=='report_file':
   assert safe(x['path']);raw=check(a.report_root/x['path'],x)
  else:
   assert x['storage'] in ('local_gzip_parts','report_gzip_parts')
   base=D if x['storage']=='local_gzip_parts' else a.report_root
   pieces=[]
   for part in x['parts']:
    assert safe(part['path']);data=check(base/part['path'],part)
    if x['storage']=='local_gzip_parts':assert len(data)<=40*1024*1024
    pieces.append(data)
   packed=b''.join(pieces);assert len(packed)==x['stored_bytes'] and sha(packed)==x['stored_sha256']
   raw=gzip.decompress(packed)
  assert len(raw)==x['bytes'] and sha(raw)==h,h
  if h in containers:
   c=containers[h];payload=raw
   if 'gzip_decoded' in c:
    payload=gzip.decompress(raw);assert len(payload)==c['gzip_decoded']['bytes'] and sha(payload)==c['gzip_decoded']['sha256']
   if 'tar_members' in c:
    got=[]
    with tarfile.open(fileobj=io.BytesIO(payload),mode='r:') as t:
     for z in t:
      row={'path':z.name,'type':z.type.decode('ascii'),'mode':z.mode,'bytes':z.size,'linkname':z.linkname}
      if z.isfile():row['sha256']=sha(t.extractfile(z).read())
      got.append(row)
    assert got==c['tar_members']
   if 'zip_members' in c:
    with zipfile.ZipFile(io.BytesIO(raw)) as z:got=[{'path':i.filename,'mode':i.external_attr>>16,'bytes':i.file_size,'sha256':sha(z.read(i))} for i in z.infolist()]
    assert got==c['zip_members']
   container_count+=1
  for rec in refs[h]:
   assert rec['bytes']==len(raw) and rec['sha256']==h
   if a.originals:
    original=Path(m['roots'][rec['root']])/rec['path'];check(original,rec);st=original.lstat()
    assert stat.S_IMODE(st.st_mode)==rec['mode'] and st.st_mtime_ns==rec['mtime_ns']
    assert (st.st_dev,st.st_ino)==(rec['original_device'],rec['original_inode'])
   if a.recover:
    p=a.recover/rec['root']/rec['path'];p.parent.mkdir(parents=True,exist_ok=True)
    identity=(rec['original_device'],rec['original_inode'])
    if identity in hardlinks:os.link(hardlinks[identity],p)
    else:p.write_bytes(raw);hardlinks[identity]=p
    p.chmod(rec['mode']);os.utime(p,ns=(rec['mtime_ns'],rec['mtime_ns']))
 for x in records:
  if x['physical_type']!='symlink':continue
  assert sha(os.fsencode(x['target']))==x['link_text_sha256']
  if a.originals:assert os.readlink(Path(m['roots'][x['root']])/x['path'])==x['target']
  if a.recover:os.symlink(x['target'],a.recover/x['root']/x['path'])
 if a.originals:
  for root,base in m['roots'].items():
   actual={p.relative_to(base).as_posix() for p in Path(base).rglob('*') if p.is_file() or p.is_symlink()}
   assert actual=={x['path'] for x in records if x['root']==root},root
   actualdirs={p.relative_to(base).as_posix() for p in Path(base).rglob('*') if p.is_dir() and not p.is_symlink()}
   assert actualdirs=={x['path'] for x in m['directories'] if x['root']==root}
 if a.recover:
  for x in records:
   p=a.recover/x['root']/x['path']
   if x['physical_type']=='regular':
    check(p,x);assert stat.S_IMODE(p.stat().st_mode)==x['mode'] and p.stat().st_mtime_ns==x['mtime_ns']
    peer=hardlinks[x['original_device'],x['original_inode']];assert p.stat().st_ino==peer.stat().st_ino
   else:assert os.readlink(p)==x['target']
  for x in sorted(m['directories'],key=lambda x:len(PurePosixPath(x['path']).parts),reverse=True):
   p=a.recover/x['root']/x['path'];p.chmod(x['mode']);os.utime(p,ns=(x['mtime_ns'],x['mtime_ns']))
   assert stat.S_IMODE(p.stat().st_mode)==x['mode'] and p.stat().st_mtime_ns==x['mtime_ns']
  # Explicit closure of all three source gate layers and nested rejected subjects.
  src=a.recover/'source'
  for rel in ['CONTENT.json','SEAL.json','reviews/round1/frozen/CONTENT.json','reviews/round2/frozen/CONTENT.json']:
   p=src/rel
   for x in load(p)['files']:check(p.parent/x['path'],x)
  for x in load(src/'test-dependency-inventory.json'):check(src/x['path'],x)
  dispatch=load(a.recover/'dispatch/ROOT-dispatch-seal.json')
  roots=m['roots']
  for x in dispatch['files']:
   original=Path(x['absolute_path']);matches=[(k,original.relative_to(v)) for k,v in roots.items() if original.is_relative_to(v)]
   assert len(matches)==1;root,rel=matches[0];check(a.recover/root/rel,x)
 aliases=collections.Counter((x['original_device'],x['original_inode']) for x in records if x['physical_type']=='regular')
 result={'status':'PASS_CUSTODY_ONLY','physical_files':len(records),'directories':len(m['directories']),'unique_objects':len(objects),'container_objects_verified':container_count,'hardlink_groups':sum(n>1 for n in aliases.values()),'hardlink_relations_restored_and_verified':bool(a.recover),'originals_compared':a.originals,'complete_recovery_roundtrip':bool(a.recover),'roundtrip_removed_after_success':a.roundtrip_and_remove,'scientific_native_checker_producer_execution':0,'closure_missing':[]}
 if a.roundtrip_and_remove:shutil.rmtree(a.recover)
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
