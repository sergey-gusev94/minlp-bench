"""Fresh stdlib packaging only; never imports or executes an archived program."""
from pathlib import Path
import os,stat,json,hashlib,tarfile,gzip,io
D=Path(__file__).resolve().parent;B=D.parent;C=D/'custody-v2';C.mkdir(exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
# A finite snapshot. Later generated control nodes are deliberately outside its DAG.
exclude={'custody','custody-v2','recovery','recovery-v2','application-manifest.json','outer-manifest.json','seal.json','ready.json','final-verification.json','custody.log','custody-v2.log','application-check.log','finalize.log'}
roots=[('BT11-original',B/'theory/laminar-derivative-screening'),('DC02-original',B/'theory/ordered-scalar-guard-network'),('private-preparation',D)]
items=[];aliases={};links=[]
for prefix,root in roots:
 for p in [root,*sorted(root.rglob('*'))]:
  rel=p.relative_to(root)
  if prefix=='private-preparation' and (rel.parts and (rel.parts[0] in exclude or rel.parts[:4]==('postimages','report','data','bt11-dc02-proposal-support'))):continue
  # rglob descendants of excluded directories must also be excluded.
  s=p.lstat();n=prefix+('/'+rel.as_posix() if rel.parts else '')
  row={'path':n,'origin':str(p),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
  if stat.S_ISDIR(s.st_mode):row['kind']='directory'
  elif stat.S_ISLNK(s.st_mode):row.update(kind='symlink',target=os.readlink(p))
  elif stat.S_ISREG(s.st_mode):
   row.update(kind='file',bytes=s.st_size,sha256=h(p));key=(s.st_dev,s.st_ino)
   if key in aliases:row['hardlink_to']=aliases[key];links.append([aliases[key],n])
   else:aliases[key]=n
  else:raise ValueError('Unsupported physical type '+str(p))
  items.append(row)
index={'schema':1,'status':'INCLUDED','snapshot':'All physical packet originals and finite private preparation before custody/final-control nodes; postimages included before support custody insertion. No arbitrary report/native tree copy.','roots':[{ 'logical':n,'physical':str(p)}for n,p in roots],'portable_metadata':['kind','mode','mtime_ns','symlink target','within-snapshot hardlink aliases'],'not_portable':['uid/gid','ctime/atime','ACL/xattrs','sparse extents','inode numbers','unknown external aliases'],'later_control_exclusions':sorted(exclude),'members':items,'hardlink_alias_pairs':links}
dump(C/'index.json',index)
class Parts:
 def __init__(self):self.i=0;self.f=None;self.n=0;self.parts=[]
 def write(self,b):
  total=len(b)
  while b:
   if self.f is None:
    self.i+=1;self.path=C/f'included.tar.gz.part{self.i:03}';self.f=self.path.open('xb');self.n=0
   take=min(len(b),32*1024*1024-self.n);self.f.write(b[:take]);b=b[take:];self.n+=take
   if self.n==32*1024*1024:self.closepart()
  return total
 def flush(self):
  if self.f:self.f.flush()
 def closepart(self):
  if self.f:self.f.close();self.parts.append({'path':self.path.name,'bytes':self.path.stat().st_size,'sha256':h(self.path)});self.f=None
w=Parts()
with gzip.GzipFile(fileobj=w,mode='wb',mtime=0,filename='') as z:
 with tarfile.open(fileobj=z,mode='w|',format=tarfile.PAX_FORMAT) as tar:
  for r in items:
   info=tarfile.TarInfo(r['path']);info.mode=r['mode'];info.mtime=r['mtime_ns']//10**9;info.pax_headers={'mtime':str(info.mtime)+'.'+str(r['mtime_ns']%10**9).zfill(9)}
   if r['kind']=='directory':info.type=tarfile.DIRTYPE
   elif r['kind']=='symlink':info.type=tarfile.SYMTYPE;info.linkname=r['target']
   elif 'hardlink_to'in r:info.type=tarfile.LNKTYPE;info.linkname=r['hardlink_to']
   else:info.size=r['bytes']
   if r['kind']=='file' and 'hardlink_to'not in r:
    with open(r['origin'],'rb')as f:tar.addfile(info,f)
   else:tar.addfile(info)
w.closepart();dump(C/'parts.json',{'max_part_bytes':32*1024*1024,'parts':w.parts})
# Fresh complete extraction. Read bytes only; no member is executable authority.
recovery=D/'recovery-v2';recovery.mkdir()
compressed=b''.join((C/r['path']).read_bytes()for r in w.parts)
with tarfile.open(fileobj=io.BytesIO(compressed),mode='r:gz')as tar:
 for member in tar:
  assert not Path(member.name).is_absolute()and'..'not in Path(member.name).parts
  tar.extract(member,path=recovery,filter='fully_trusted')
# Restore exact portable timestamp/mode fields (tarfile float timestamps can round).
for r in reversed(items):
 p=recovery/r['path']
 if r['kind']!='symlink':os.chmod(p,r['mode'])
 os.utime(p,ns=(r['mtime_ns'],r['mtime_ns']),follow_symlinks=False)
checks=[]
for r in items:
 p=recovery/r['path'];s=p.lstat();ok=stat.S_IMODE(s.st_mode)==r['mode']and s.st_mtime_ns==r['mtime_ns']
 if r['kind']=='directory':ok=ok and p.is_dir()
 elif r['kind']=='symlink':ok=ok and p.is_symlink()and os.readlink(p)==r['target']
 else:ok=ok and p.is_file()and s.st_size==r['bytes']and h(p)==r['sha256']
 if 'hardlink_to'in r:ok=ok and p.stat().st_ino==(recovery/r['hardlink_to']).stat().st_ino
 checks.append({'path':r['path'],'pass':ok});assert ok,r['path']
assert {str(p.relative_to(recovery))for p in recovery.rglob('*')}=={r['path']for r in items}
for r in w.parts:assert r['bytes']<=32*1024*1024 and h(C/r['path'])==r['sha256']
dump(C/'roundtrip.json',{'status':'PASS','index_sha256':h(C/'index.json'),'parts_manifest_sha256':h(C/'parts.json'),'complete_member_checks':len(checks),'files':sum(r['kind']=='file'for r in items),'directories':sum(r['kind']=='directory'for r in items),'symlinks':sum(r['kind']=='symlink'for r in items),'known_hardlink_aliases':len(links),'complete_exact_member_set':True,'byte_portablemetadata_directory_alias_checks':checks,'saved_programs_run_or_imported':False})
# Exact application support: archive plus its controls; no recursive archive of itself.
support=D/'postimages/report/data/bt11-dc02-proposal-support/final-custody';support.mkdir()
import shutil
for p in C.iterdir():
 if p.is_file():shutil.copy2(p,support/p.name)
(support/'README.md').write_text('Private BT11/DC02 included theory/preparation custody. Reassemble parts in parts.json order, authenticate each, and recover with ordinary tar/gzip tools plus the exact portable metadata and alias records in index.json. roundtrip.json records a fresh complete extraction. No archived scientific/recovery/producer program was run. Later application-manifest/outer-manifest/seal/ready controls are outside this finite archive DAG. Heavy native captures remain separately indexed local-only context; this bundle supplies no full-native-binary replay or SOURCE/DATA authority.\n')
print('PASS custody',len(items),'members',len(w.parts),'parts',[r['bytes']for r in w.parts])
