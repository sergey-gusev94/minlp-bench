from pathlib import Path
from decimal import Decimal
import base64,gzip,hashlib,json,os,shutil,stat,tarfile,tempfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'bt06-bt09-actual-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/bt06-bt09-actual-integration-20261031';O=N/'preparation-custody';O.mkdir(exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
roots=[('BT06-private-proposal',B/'report-bt06-proposal-20261031'),('BT09-private-proposal',B/'report-bt09-proposal-20261031'),('BT06-independent-preflight',B/'bt06-root-preflight-20261031')]
records=[];seen={}
for label,root in roots:
 for p in [root]+sorted(root.rglob('*')):
  s=p.lstat();assert stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode),p;kind='directory' if p.is_dir() else 'file';n=str(Path(label)/p.relative_to(root))
  rec={'path':n,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'atime_ns_observed':s.st_atime_ns,'ctime_ns_observed':s.st_ctime_ns,'inode_observed':s.st_ino,'device_observed':s.st_dev,'nlink_observed':s.st_nlink,'xattrs':{k:base64.b64encode(os.getxattr(p,k)).decode() for k in sorted(os.listxattr(p))}}
  if kind=='file':
   rec.update(bytes=s.st_size,sha256=h(p));key=(s.st_dev,s.st_ino)
   if key in seen:rec['hardlink_alias_of']=seen[key]
   else:seen[key]=n
  records.append((rec,p))
arc=B/'bt06-bt09-preparation-stream-20261031.tar.gz';assert not arc.exists()
with arc.open('wb') as raw,gzip.GzipFile(fileobj=raw,filename='',mode='wb',mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
 for rec,p in records:
  ti=tar.gettarinfo(str(p),arcname=rec['path']);ti.pax_headers['mtime']=format(Decimal(rec['mtime_ns'])/Decimal(10**9),'f')
  if 'hardlink_alias_of' in rec:ti.type=tarfile.LNKTYPE;ti.linkname=rec['hardlink_alias_of'];ti.size=0
  if ti.isfile():
   with p.open('rb') as f:tar.addfile(ti,f)
  else:tar.addfile(ti)
parts=[]
with arc.open('rb') as f:
 while block:=f.read(32*1024*1024):
  p=O/('preparations.tar.gz.part%03d'%(len(parts)+1));p.write_bytes(block);parts.append({'path':p.name,'bytes':len(block),'sha256':h(p)})
stream_h=h(arc);stream_size=arc.stat().st_size
assert hashlib.sha256(b''.join((O/x['path']).read_bytes() for x in parts)).hexdigest()==stream_h
with tempfile.TemporaryDirectory(prefix='bt06-bt09-custody-',dir=str(B)) as tmp:
 target=Path(tmp)
 with tarfile.open(arc,'r:gz') as tar:
  ts=tar.getmembers();assert {t.name for t in ts}=={r['path'] for r,p in records}
  for ti in ts:
   rel=Path(ti.name);assert not rel.is_absolute() and '..' not in rel.parts;out=target/rel
   if ti.isdir():out.mkdir(parents=True,exist_ok=True)
   elif ti.isfile():
    out.parent.mkdir(parents=True,exist_ok=True)
    with tar.extractfile(ti) as src,out.open('wb') as f:shutil.copyfileobj(src,f)
   elif ti.islnk():
    link=Path(ti.linkname);assert not link.is_absolute() and '..' not in link.parts;out.parent.mkdir(parents=True,exist_ok=True);os.link(target/link,out)
   else:raise AssertionError(ti.name)
 for rec,p in sorted(records,key=lambda x:len(Path(x[0]['path']).parts),reverse=True):
  out=target/rec['path'];os.chmod(out,rec['mode']);assert (out.stat().st_uid,out.stat().st_gid)==(rec['uid'],rec['gid'])
  for k,v in rec['xattrs'].items():os.setxattr(out,k,base64.b64decode(v))
  os.utime(out,ns=(rec['atime_ns_observed'],rec['mtime_ns']))
 assert {str(p.relative_to(target)) for p in target.rglob('*')}=={r['path'] for r,p in records}
 for rec,p in records:
  out=target/rec['path'];s=out.stat();assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
  assert {k:base64.b64encode(os.getxattr(out,k)).decode() for k in os.listxattr(out)}==rec['xattrs']
  if rec['kind']=='file':assert h(out)==rec['sha256'] and s.st_size==rec['bytes']
  if 'hardlink_alias_of' in rec:assert s.st_ino==(target/rec['hardlink_alias_of']).stat().st_ino
manifest={'schema':1,'scope':'Complete both private report proposals and independent BT06 preflight, including all input scientific packets, complete ROOT BT09 intake, task, preparation/review histories and build/render products. Data-only full physical recovery verified. Portable modes, owner/group, ns-mtime, xattrs, directories and internal aliases are preserved. atime/ctime/inode/device/nlink are observations. No archived program executed.','archive':{'parts':parts,'bytes':stream_size,'sha256':stream_h},'records':[r for r,p in records]};dump(O/'manifest.json',manifest)
rec={'status':'PASS','files':sum(r['kind']=='file' for r,p in records),'directories':sum(r['kind']=='directory' for r,p in records),'original_hardlink_aliases':sum('hardlink_alias_of' in r for r,p in records),'archive_parts':len(parts),'archive_bytes':stream_size,'archive_sha256':stream_h,'manifest_sha256':h(O/'manifest.json'),'full_data_only_recovery':'All byte/file/dir sets, portable metadata/xattrs and declared aliases exact; no archived programs imported/executed.'};dump(O/'roundtrip.json',rec);arc.unlink();shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name);print(json.dumps(rec))
