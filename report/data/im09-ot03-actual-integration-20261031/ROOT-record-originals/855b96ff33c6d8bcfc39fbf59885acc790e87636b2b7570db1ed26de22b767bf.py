"""New independent stdlib data-only recovery. Never imports/executes retained programs."""
from pathlib import Path
import os,json,hashlib,tarfile,io,stat,base64
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im09-ot03-proposal-20261031');D=O/'recovery'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ensure(v,n):
 if not v:raise ValueError(n)
ensure(not D.exists(),'fresh absent recovery target');j=json.loads((O/'custody/archive-index.json').read_text());ensure(h(O/'custody/preparation-inventory.json')==j['inventory_sha256'],'index binding');stream=bytearray()
for e in j['parts']:
 p=O/e['path'];ensure(p.stat().st_size==e['bytes']<=32*1024*1024 and h(p)==e['sha256'],'part exact');stream.extend(p.read_bytes())
ensure(len(stream)==j['stream_bytes'] and hashlib.sha256(stream).hexdigest()==j['stream_sha256'],'stream exact');inv=json.loads((O/'custody/preparation-inventory.json').read_text());records={e['path']:e for e in inv['records']};D.mkdir();links=[]
with tarfile.open(fileobj=io.BytesIO(stream),mode='r:gz') as t:
 entries=t.getmembers();ensure(len(entries)==len(records) and {e.name for e in entries}==set(records),'complete unique archive inventory')
 for m in entries:
  n=Path(m.name);ensure(not n.is_absolute() and '..' not in n.parts,'safe archive member');p=D/n;p.parent.mkdir(parents=True,exist_ok=True)
  if m.isdir():p.mkdir(exist_ok=True)
  elif m.isfile():
   data=t.extractfile(m).read();ensure(len(data)==records[m.name]['bytes'] and hashlib.sha256(data).hexdigest()==records[m.name]['sha256'],'member exact');p.write_bytes(data)
  elif m.issym() or m.islnk():links.append(m)
  else:raise ValueError('unsupported archive type')
 for m in links:
  p=D/m.name
  if m.issym():
   target=Path(m.linkname);ensure(not target.is_absolute() and (p.parent/target).resolve().is_relative_to(D.resolve()),'contained symlink');p.symlink_to(m.linkname)
  else:
   target=D/m.linkname;ensure(target.resolve().is_relative_to(D.resolve()) and target.is_file(),'safe hardlink');os.link(target,p)
ensure({str(p.relative_to(D)) for p in D.rglob('*')}==set(records),'recovered complete directories/files/symlinks')
for n,e in records.items():
 p=D/n
 if e['type']=='file':ensure(p.is_file() and h(p)==e['sha256'] and p.stat().st_size==e['bytes'],'full recovered file')
 elif e['type']=='directory':ensure(p.is_dir() and not p.is_symlink(),'recovered directory')
 else:ensure(p.is_symlink() and os.readlink(p)==e['target'],'recovered symlink')
# The complete original mapping authenticates using only included recovery bytes.
source=json.loads((D/'custody/source-inventory.json').read_text());originals=0
for e in source['records']:
 p=D/e['included']
 if e['type']=='file':ensure(h(p)==e['sha256'] and p.stat().st_size==e['bytes'],'included original exact');originals+=1
 elif e['type']=='directory':ensure(p.is_dir(),'original directory preserved')
for group in inv['known_physical_alias_groups']:
 ensure(len({(D/n).stat().st_ino for n in group})==1,'physical alias relationships')
# Restore restorable metadata after all byte reads; identity-only fields remain in the index.
for n,e in sorted(records.items(),key=lambda x:len(Path(x[0]).parts),reverse=True):
 p=D/n;s=p.lstat()
 if (s.st_uid,s.st_gid)!=(e['uid'],e['gid']):os.chown(p,e['uid'],e['gid'],follow_symlinks=False)
 if e['type']!='symlink':os.chmod(p,e['mode'])
 desired={k:base64.b64decode(v) for k,v in e['xattrs'].items()}
 for k in os.listxattr(p,follow_symlinks=False):
  if k not in desired:os.removexattr(p,k,follow_symlinks=False)
 for k,v in desired.items():os.setxattr(p,k,v,follow_symlinks=False)
 os.utime(p,ns=(e['atime_ns'],e['mtime_ns']),follow_symlinks=False)
for n,e in records.items():
 p=D/n;s=p.lstat();ensure(stat.S_IMODE(s.st_mode)==e['mode'] and s.st_uid==e['uid'] and s.st_gid==e['gid'] and s.st_atime_ns==e['atime_ns'] and s.st_mtime_ns==e['mtime_ns'],'restored mode/ownership/timestamps');ensure({k:base64.b64encode(os.getxattr(p,k,follow_symlinks=False)).decode() for k in os.listxattr(p,follow_symlinks=False)}==e['xattrs'],'restored xattrs')
receipt={'status':'PASS','fresh_full_included_data_only_recovery':True,'archive_index_sha256':h(O/'custody/archive-index.json'),'preparation_inventory_sha256':j['inventory_sha256'],'logical_files':j['files'],'directories':j['directories'],'symlinks':j['symlinks'],'source_original_files_authenticated_from_recovery':originals,'all_bytes_paths_directories_symlinks_physical_aliases_and_restorable_metadata_exact':True,'device_inode_ctime_are_recorded_identities_not_restorable':True,'retained_programs_executed_or_imported':False,'reconstruction':'recovery/','scope_exclusions':'Outer controls and recovery derived tree as explicitly indexed; all frozen private preparation payload recovered.'}
(O/'custody/roundtrip-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
