from pathlib import Path
from decimal import Decimal
import base64,gzip,hashlib,json,os,shutil,stat,subprocess,tarfile,traceback,time
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=B/'affine-observer-next-intake-20261031/custody'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
ROOTS=[('discopt-certified-affine-correction', B/'theory/discopt-certified-affine-correction'),('discopt-root-transaction-observer', B/'diagnostics/discopt-root-transaction-observer')]
LIMIT=32*1024*1024

def dump(name,value):
 (O/name).write_text(json.dumps(value,indent=2)+'\n')
def sha(path):
 d=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):d.update(block)
 return d.hexdigest()
def protected_check():
 m=json.loads((B/'preserved-worktree.json').read_text())['files']
 staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
 for p,h in m.items():assert sha(R/p)==h and p not in staged,p
 return {'files':len(m),'exact':True,'all_UNSTAGED':True}
def stamp(path):
 s=path.lstat()
 return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_gid,s.st_size,s.st_mtime_ns)

class PartWriter:
 def __init__(self):self.file=None;self.index=0;self.size=0;self.offset=0;self.digest=hashlib.sha256();self.paths=[]
 def write(self,data):
  self.digest.update(data);n=len(data);view=memoryview(data)
  while view:
   if self.file is None or self.size==LIMIT:
    if self.file:self.file.close()
    self.index+=1;p=O/('evidence.tar.gz.part%03d'%self.index);self.paths.append(p);self.file=p.open('wb');self.size=0
   take=min(len(view),LIMIT-self.size);self.file.write(view[:take]);view=view[take:];self.size+=take
  self.offset+=n;return n
 def tell(self):return self.offset
 def flush(self):
  if self.file:self.file.flush()
 def close(self):
  if self.file:self.file.close();self.file=None
class PartReader:
 def __init__(self,paths):self.paths=iter(paths);self.file=None
 def read(self,n):
  assert n>=0
  out=bytearray()
  while len(out)<n:
   if self.file is None:
    try:self.file=next(self.paths).open('rb')
    except StopIteration:break
   data=self.file.read(n-len(out))
   if data:out.extend(data)
   else:self.file.close();self.file=None
  return bytes(out)
 def close(self):
  if self.file:self.file.close();self.file=None

def main():
 initial=protected_check();dump('protected-before.json',initial)
 records=[];physical=[];seen={}
 for label,root in ROOTS:
  for p in [root]+sorted(root.rglob('*')):
   s=p.lstat();assert stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode),str(p)
   rel=str(Path(label)/p.relative_to(root));kind='directory' if stat.S_ISDIR(s.st_mode) else 'file'
   rec={'path':rel,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'atime_ns_observed':s.st_atime_ns,'ctime_ns_observed':s.st_ctime_ns,'device_observed':s.st_dev,'inode_observed':s.st_ino,'nlink_observed':s.st_nlink,'xattrs':{k:base64.b64encode(os.getxattr(p,k)).decode() for k in sorted(os.listxattr(p))}}
   before=stamp(p)
   if kind=='file':
    rec.update(bytes=s.st_size,sha256=sha(p));key=(s.st_dev,s.st_ino)
    if key in seen:rec['hardlink_alias_of']=seen[key]
    else:seen[key]=rel
   assert stamp(p)==before,rel
   records.append(rec);physical.append((p,before))
 inventory={'schema':1,'roots':[{'label':label,'source':str(root)} for label,root in ROOTS],'scope':'All physical regular files and directories, no exclusions. Original mode, owner/group, ns-mtime, xattrs, exact empty directories and internal original hardlink aliases are recoverable. atime/ctime/device/inode/nlink are observations, not portable preservation claims. Equal bytes alone never imply an original hardlink. No source program is run or imported.','records':records}
 dump('original-inventory.json',inventory)
 print(json.dumps({'stage':'inventory','files':sum(r['kind']=='file' for r in records),'directories':sum(r['kind']=='directory' for r in records),'logical_bytes':sum(r.get('bytes',0) for r in records),'hardlink_aliases':sum('hardlink_alias_of' in r for r in records)}),flush=True)
 writer=PartWriter()
 with gzip.GzipFile(filename='',fileobj=writer,mode='wb',mtime=0,compresslevel=6) as gz:
  with tarfile.open(fileobj=gz,mode='w|',format=tarfile.PAX_FORMAT) as tar:
   for rec,(p,before) in zip(records,physical):
    assert stamp(p)==before,rec['path']
    ti=tarfile.TarInfo(rec['path']);ti.mode=rec['mode'];ti.uid=rec['uid'];ti.gid=rec['gid'];ti.mtime=rec['mtime_ns']//10**9;ti.pax_headers={'mtime':format(Decimal(rec['mtime_ns'])/Decimal(10**9),'f')}
    if rec['kind']=='directory':ti.type=tarfile.DIRTYPE;tar.addfile(ti)
    elif 'hardlink_alias_of' in rec:ti.type=tarfile.LNKTYPE;ti.linkname=rec['hardlink_alias_of'];tar.addfile(ti)
    else:
     ti.size=rec['bytes']
     with p.open('rb') as f:tar.addfile(ti,f)
    assert stamp(p)==before,rec['path']
 writer.close()
 parts=[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p)} for p in writer.paths]
 dump('archive.json',{'schema':1,'format':'PAX tar wrapped in one gzip stream; ordered parts are literal byte concatenation','uncompressed_logical_file_bytes':sum(r.get('bytes',0) for r in records),'gzip_stream_sha256':writer.digest.hexdigest(),'gzip_stream_bytes':writer.offset,'maximum_part_bytes':LIMIT,'parts':parts,'inventory_sha256':sha(O/'original-inventory.json')})
 print(json.dumps({'stage':'archive','parts':len(parts),'gzip_bytes':writer.offset}),flush=True)
 recovery=O/'temporary-roundtrip-recovery';assert not recovery.exists();recovery.mkdir()
 reader=PartReader(writer.paths);by={r['path']:r for r in records};extracted=set()
 with tarfile.open(fileobj=reader,mode='r|gz') as tar:
  for ti in tar:
   name=ti.name;pname=Path(name);assert not pname.is_absolute() and '..' not in pname.parts and name in by and name not in extracted,name
   rec=by[name];p=recovery/name
   assert (ti.mode,ti.uid,ti.gid,int(Decimal(ti.pax_headers['mtime'])*10**9))==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns']),name
   if rec['kind']=='directory':assert ti.isdir();p.mkdir(parents=True,exist_ok=True)
   elif 'hardlink_alias_of' in rec:
    assert ti.islnk() and ti.linkname==rec['hardlink_alias_of'];assert ti.linkname in extracted;p.parent.mkdir(parents=True,exist_ok=True);os.link(recovery/ti.linkname,p)
   else:
    assert ti.isfile() and ti.size==rec['bytes'];p.parent.mkdir(parents=True,exist_ok=True);d=hashlib.sha256()
    with tar.extractfile(ti) as src,p.open('wb') as dst:
     for block in iter(lambda:src.read(1024*1024),b''):dst.write(block);d.update(block)
    assert d.hexdigest()==rec['sha256'],name
   extracted.add(name)
 reader.close();assert extracted==set(by)
 for rec in sorted(records,key=lambda x:len(Path(x['path']).parts),reverse=True):
  p=recovery/rec['path'];s=p.stat();assert (s.st_uid,s.st_gid)==(rec['uid'],rec['gid']);os.chmod(p,rec['mode'])
  for k,v in rec['xattrs'].items():os.setxattr(p,k,base64.b64decode(v))
  os.utime(p,ns=(rec['atime_ns_observed'],rec['mtime_ns']))
 actual={str(p.relative_to(recovery)) for p in recovery.rglob('*')};assert actual==set(by)
 for rec,(source,before) in zip(records,physical):
  p=recovery/rec['path'];s=p.stat();assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns']),rec['path']
  assert {k:base64.b64encode(os.getxattr(p,k)).decode() for k in os.listxattr(p)}==rec['xattrs']
  if rec['kind']=='file':assert s.st_size==rec['bytes'] and sha(p)==rec['sha256'];assert sha(source)==rec['sha256']
  if 'hardlink_alias_of' in rec:assert s.st_ino==(recovery/rec['hardlink_alias_of']).stat().st_ino
  assert stamp(source)==before,rec['path']
 stream=hashlib.sha256()
 for part in writer.paths:
  with part.open('rb') as f:
   for block in iter(lambda:f.read(1024*1024),b''):stream.update(block)
 assert stream.hexdigest()==writer.digest.hexdigest()
 final=protected_check();assert final==initial;dump('protected-after.json',final)
 dump('roundtrip.json',{'schema':1,'status':'PASS','files':sum(r['kind']=='file' for r in records),'directories':sum(r['kind']=='directory' for r in records),'hardlink_aliases':sum('hardlink_alias_of' in r for r in records),'all_physical_entries_exact':True,'all_file_bytes_verified_twice':True,'mode_uid_gid_ns_mtime_xattrs_exact':True,'source_bytes_and_portable_metadata_still_exact':True,'all476_protected_exact_UNSTAGED':True,'archive_sha256':writer.digest.hexdigest(),'parts':len(parts),'archive_bytes':writer.offset,'inventory_sha256':sha(O/'original-inventory.json'),'archive_description_sha256':sha(O/'archive.json'),'recovered_programs_executed_or_imported':False,'recovery_directory_removed_after_check':True})
 shutil.rmtree(recovery)
 print(json.dumps({'stage':'roundtrip','status':'PASS','parts':len(parts),'bytes':writer.offset}),flush=True)

if __name__=='__main__':
 try:main()
 except BaseException:
  (O/'package-failure.txt').write_text(traceback.format_exc());raise
