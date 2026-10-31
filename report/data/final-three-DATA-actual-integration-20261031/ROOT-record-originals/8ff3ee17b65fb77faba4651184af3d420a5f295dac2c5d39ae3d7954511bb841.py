"""New data-only reconstruction: reads bytes/JSON; never imports or executes payloads."""
from pathlib import Path
import os,stat,json,hashlib,sys
O=Path(__file__).resolve().parents[1];idx=O/'custody/index.json';z=json.loads(idx.read_text());dest=O/'validation/fresh-reconstruction';assert not dest.exists();dest.mkdir()
def sha(x):return hashlib.sha256(x).hexdigest()
def path(e):
 r=e['root'];p=Path(e['path']);assert r in z['roots'] and not p.is_absolute() and '..' not in p.parts
 return dest/r/p
aliases={};first={}
for group in z['known_hardlink_alias_groups']:
 for m in group['members']:aliases[(m['root'],m['path'])]=group['id']
for e in sorted(z['entries'],key=lambda e:(len(Path(e['path']).parts),e['root'],e['path'])):
 p=path(e)
 if e['type']=='directory':p.mkdir(parents=True,exist_ok=True);continue
 p.parent.mkdir(parents=True,exist_ok=True)
 if e['type']=='symlink':os.symlink(e['target'],p)
 else:
  data=bytearray();offset=0
  for part in e['parts']:
   loc=Path(part['locator']);assert not loc.is_absolute() and '..' not in loc.parts
   raw=(O/'custody'/loc).read_bytes();assert len(raw)==part['bytes'] and sha(raw)==part['sha256'] and offset==part['offset'];data.extend(raw);offset+=len(raw)
  assert len(data)==e['bytes'] and sha(data)==e['sha256']
  alias=aliases.get((e['root'],e['path']))
  if alias in first:os.link(first[alias],p)
  else:
   p.write_bytes(data)
   if alias:first[alias]=p
for e in sorted(z['entries'],key=lambda e:len(Path(e['path']).parts),reverse=True):
 p=path(e)
 if e['type']!='symlink':os.chmod(p,e['mode'])
 os.utime(p,ns=(e['mtime_ns'],e['mtime_ns']),follow_symlinks=False)
checked=0
for e in z['entries']:
 p=path(e);s=p.lstat();assert stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'],(e,'metadata')
 if e['type']=='directory':assert stat.S_ISDIR(s.st_mode)
 elif e['type']=='symlink':assert stat.S_ISLNK(s.st_mode) and os.readlink(p)==e['target']
 else:assert stat.S_ISREG(s.st_mode) and s.st_size==e['bytes'] and sha(p.read_bytes())==e['sha256']
 checked+=1
for group in z['known_hardlink_alias_groups']:
 loc=[dest/m['root']/m['path'] for m in group['members']];ids={(p.stat().st_dev,p.stat().st_ino) for p in loc};assert len(ids)==1,group
# Closure, every recorded path, and exact agreement with surviving original bytes/fields.
expected={(e['root'],e['path']) for e in z['entries']};actual=set()
for root in z['roots']:
 actual.add((root,'.'))
 for where,ds,fs in os.walk(dest/root,followlinks=False):
  for name in ds+fs:actual.add((root,str((Path(where)/name).relative_to(dest/root))))
assert actual==expected
for e in z['entries']:
 p=Path(z['roots'][e['root']]['original_path'])/e['path'];s=p.lstat();assert stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'],p
 if e['type']=='file':assert sha(p.read_bytes())==e['sha256'],p
 elif e['type']=='symlink':assert os.readlink(p)==e['target']
report={'status':'PASS','index_sha256':sha(idx.read_bytes()),'entries':checked,'files':sum(e['type']=='file' for e in z['entries']),'directories':sum(e['type']=='directory' for e in z['entries']),'symlinks':sum(e['type']=='symlink' for e in z['entries']),'known_alias_groups':len(z['known_hardlink_alias_groups']),'closure_exact':True,'fields_checked':['root/path','type','mode','mtime_ns','file bytes/SHA256','all part offsets/lengths/SHA256/portable locators','symlink target','known alias groups'],'fresh_destination':'validation/fresh-reconstruction','original_included_fields_rechecked':True,'uid_gid_ACL_original_inode_unknown_alias_preservation_claimed':False,'archived_payload_execution_or_import':False}
(O/'validation/reconstruction.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
