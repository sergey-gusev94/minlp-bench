"""Fresh metadata-only custody archive creation; no retained program is executed."""
from pathlib import Path
import os,json,stat,hashlib,base64,tarfile
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im09-ot03-proposal-20261031')
def dump(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def excluded(p):
 n=str(p.relative_to(O));return n.split('/')[0]=='recovery' or n in ['MANIFEST.json','SEAL.json','ready.json','custody/preparation-inventory.json','custody/archive-index.json','custody/roundtrip-receipt.json','custody/archive-stream.tmp'] or n.startswith('custody/preparation-part-')
paths=[p for p in sorted(O.rglob('*')) if not excluded(p)]
records=[];aliases={}
for p in paths:
 s=p.lstat();kind='symlink' if p.is_symlink() else 'directory' if p.is_dir() else 'file';n=str(p.relative_to(O))
 r={'path':n,'type':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'atime_ns':s.st_atime_ns,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'device':s.st_dev,'inode':s.st_ino,'nlink':s.st_nlink,'xattrs':{k:base64.b64encode(os.getxattr(p,k,follow_symlinks=False)).decode() for k in os.listxattr(p,follow_symlinks=False)}}
 if kind=='file':r.update(bytes=s.st_size,sha256=h(p));aliases.setdefault((s.st_dev,s.st_ino),[]).append(n)
 if kind=='symlink':r['target']=os.readlink(p)
 records.append(r)
dump(O/'custody/preparation-inventory.json',{'schema':1,'records':records,'known_physical_alias_groups':[v for v in aliases.values() if len(v)>1],'identity_only_metadata':['device','inode','ctime_ns','nlink except as determined by included aliases'],'excluded':'Exact outer-control and derived reconstruction exclusions documented in custody/README.md.'})
tmp=O/'custody/archive-stream.tmp'
with tarfile.open(tmp,'w:gz',dereference=False) as t:
 for p in paths:t.add(p,arcname=str(p.relative_to(O)),recursive=False)
parts=[]
with tmp.open('rb') as f:
 i=1
 while data:=f.read(32*1024*1024):
  p=O/f'custody/preparation-part-{i:03d}.tar.gz';p.write_bytes(data);parts.append({'path':str(p.relative_to(O)),'bytes':len(data),'sha256':h(p)});i+=1
stream_bytes=tmp.stat().st_size;stream_hash=h(tmp);tmp.unlink()
dump(O/'custody/archive-index.json',{'ordered_byte_chunks_of_one_gzip_tar_stream':True,'max_part_bytes':32*1024*1024,'parts':parts,'stream_bytes':stream_bytes,'stream_sha256':stream_hash,'inventory_sha256':h(O/'custody/preparation-inventory.json'),'files':sum(x['type']=='file' for x in records),'directories':sum(x['type']=='directory' for x in records),'symlinks':sum(x['type']=='symlink' for x in records),'fresh_full_data_only_recovery_required':True})
print(json.dumps({'archive_parts':len(parts),'stream_bytes':stream_bytes,'inventory_records':len(records)}))
