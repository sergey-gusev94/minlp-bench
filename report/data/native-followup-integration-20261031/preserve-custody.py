from pathlib import Path
from decimal import Decimal
import base64,gzip,hashlib,json,os,shutil,stat,tarfile,tempfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'native-followup-integration-20261031';N=R/'report/data/native-followup-integration-20261031';O=N/'custody';O.mkdir(exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
roots=[('private-proposal',B/'report-discopt-native-followups-20261031')]
base=R/'report/data/discopt-native-followups-20261031/packets'
roots += [('installed-packets/'+p.name,p) for p in sorted(base.iterdir())]
records=[];seen={}
for label,root in roots:
 for p in [root]+sorted(root.rglob('*')):
  s=p.lstat();assert stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode),str(p)
  rel=Path(label)/p.relative_to(root);kind='directory' if p.is_dir() else 'file'
  rec={'path':str(rel),'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'atime_ns_observed':s.st_atime_ns,'ctime_ns_observed':s.st_ctime_ns,'inode_observed':s.st_ino,'device_observed':s.st_dev,'nlink_observed':s.st_nlink,'xattrs':{k:base64.b64encode(os.getxattr(p,k)).decode() for k in sorted(os.listxattr(p))}}
  if kind=='file':
   rec.update(bytes=s.st_size,sha256=h(p));key=(s.st_dev,s.st_ino)
   if key in seen:rec['hardlink_alias_of']=seen[key]
   else:seen[key]=str(rel)
  records.append((rec,p))
arc=O/'proposal-and-installed-packets.tar.gz'
with arc.open('wb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
 for rec,p in records:
  ti=tar.gettarinfo(str(p),arcname=rec['path']);ti.pax_headers['mtime']=format(Decimal(rec['mtime_ns'])/Decimal(10**9),'f')
  if 'hardlink_alias_of' in rec:ti.type=tarfile.LNKTYPE;ti.linkname=rec['hardlink_alias_of'];ti.size=0
  if ti.isfile():
   with p.open('rb') as f:tar.addfile(ti,f)
  else:tar.addfile(ti)
assert arc.stat().st_size<32*1024*1024
manifest={'schema':1,'scope':'Complete private proposal and both installed physical diagnostic directories. No program is executed. atime/ctime/inode/device/nlink are observations; portable recovery preserves bytes, directory entries, modes, owner/group, nanosecond mtime, xattrs and internal hardlink aliases. Git itself does not preserve empty directories or these filesystem metadata.','archive':{'path':arc.name,'bytes':arc.stat().st_size,'sha256':h(arc)},'records':[r for r,p in records]}
(O/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
with tempfile.TemporaryDirectory(prefix='native-followup-custody-',dir=str(B)) as tmp:
 dest=Path(tmp)
 with tarfile.open(arc,'r:gz') as tar:
  members=tar.getmembers();assert {t.name for t in members}=={r['path'] for r,p in records}
  for ti in members:
   rp=Path(ti.name);assert not rp.is_absolute() and '..' not in rp.parts;out=dest/rp
   if ti.isdir():out.mkdir(parents=True,exist_ok=True)
   elif ti.isfile():
    out.parent.mkdir(parents=True,exist_ok=True)
    with tar.extractfile(ti) as src,out.open('wb') as f:shutil.copyfileobj(src,f)
   elif ti.islnk():
    target=Path(ti.linkname);assert not target.is_absolute() and '..' not in target.parts
    out.parent.mkdir(parents=True,exist_ok=True);os.link(dest/target,out)
   else:raise AssertionError(ti.name)
 for rec,_ in sorted(records,key=lambda x:len(Path(x[0]['path']).parts),reverse=True):
  p=dest/rec['path'];os.chmod(p,rec['mode']);s=p.stat();assert (s.st_uid,s.st_gid)==(rec['uid'],rec['gid'])
  for k,v in rec['xattrs'].items():os.setxattr(p,k,base64.b64decode(v))
  os.utime(p,ns=(rec['atime_ns_observed'],rec['mtime_ns']))
 for rec,_ in records:
  p=dest/rec['path'];s=p.stat();assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
  assert {k:base64.b64encode(os.getxattr(p,k)).decode() for k in os.listxattr(p)}==rec['xattrs']
  if rec['kind']=='file':assert h(p)==rec['sha256'] and s.st_size==rec['bytes']
  if 'hardlink_alias_of' in rec:assert s.st_ino==(dest/rec['hardlink_alias_of']).stat().st_ino
 expected={r['path'] for r,p in records};actual={str(p.relative_to(dest)) for p in dest.rglob('*')}
 # Parent container names between the separately labelled roots have no source metadata.
 assert expected<=actual and all(p=='installed-packets' for p in actual-expected)
receipt={'schema':1,'status':'PASS','archive_sha256':h(arc),'manifest_sha256':h(O/'manifest.json'),'files':sum(r['kind']=='file' for r,p in records),'directories':sum(r['kind']=='directory' for r,p in records),'hardlink_aliases':sum('hardlink_alias_of' in r for r,p in records),'roundtrip':'All file bytes, exact source directory sets, modes, uid/gid, ns-mtime, xattrs and recorded internal aliases verified. Data-only fresh stdlib extraction; no archived program imported/executed.','archive_bytes':arc.stat().st_size}
(O/'roundtrip.json').write_text(json.dumps(receipt,indent=2)+'\n');shutil.copy2(Path(__file__),N/Path(__file__).name);print(json.dumps(receipt))
