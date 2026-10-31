"""Stdlib custody only. Never execute or import recovered programs."""
from pathlib import Path, PurePosixPath
import argparse, collections, gzip, hashlib, io, json, os, stat, tarfile, zipfile
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def safe(s):return bool(s) and not PurePosixPath(s).is_absolute() and '..' not in PurePosixPath(s).parts
def check(p,x):
 b=p.read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256'],str(p);return b
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--report-root',type=Path,required=True);ap.add_argument('--code-proposal',type=Path);ap.add_argument('--originals',action='store_true');ap.add_argument('--recover',type=Path);a=ap.parse_args()
 code=a.report_root/'report/data/discopt-jc01-qualified-41125218340'
 if not code.exists():
  assert a.code_proposal,'Required prior code proposal is not installed'
  assert sha((a.code_proposal/'seal.json').read_bytes())=='1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'
  for x in load(a.code_proposal/'seal.json')['files']:check(a.code_proposal/x['path'],x)
  code=a.code_proposal/'proposed/report/data/discopt-jc01-qualified-41125218340'
 def report_path(s):
  assert safe(s)
  p=a.report_root/s
  if p.exists():return p
  assert a.code_proposal
  return a.code_proposal/'proposed'/s
 dependency=load(D/'code-proposal-dependency.json')
 for x in dependency['required_files_after_code_application']+dependency['required_existing_files']:
  check(report_path(x['path']),x)
 if a.recover:
  assert not a.recover.exists() and not a.recover.is_symlink(),'Fresh recovery directory required'
  a.recover.mkdir(parents=True)
 summaries=[]
 for name,base in [('diagnostics',D),('required-code-evidence',code)]:
  m=load(base/'physical-recovery-map.json');objects=load(base/'objects.json');refs=collections.defaultdict(list)
  for rec in m['files']:
   assert rec['root'] in m['roots'] and safe(rec['root']) and safe(rec['path'])
   if rec['physical_type']=='regular':refs[rec['object']].append(rec)
   else:assert rec['physical_type']=='symlink'
  assert set(refs)==set(objects)
  dest=a.recover/name if a.recover else None;links={}
  if dest:
   dest.mkdir()
   for root in m['roots']:(dest/root).mkdir()
   for x in m['directories']:
    assert safe(x['path']);(dest/x['root']/x['path']).mkdir(parents=True,exist_ok=True)
  containers={x['physical_object']:x for x in load(base/'container-identities.json')}
  for h,x in objects.items():
   if x['storage']=='report_file':raw=check(report_path(x['path']),x)
   else:
    assert x['storage'] in ('local_gzip_parts','report_gzip_parts')
    pieces=[]
    for part in x['parts']:
     assert safe(part['path']);p=base/part['path'] if x['storage']=='local_gzip_parts' else report_path(part['path'])
     pieces.append(check(p,part))
    packed=b''.join(pieces);assert len(packed)==x['stored_bytes'] and sha(packed)==x['stored_sha256'];raw=gzip.decompress(packed)
   assert len(raw)==x['bytes'] and sha(raw)==h
   if h in containers:
    c=containers[h];payload=raw
    if 'gzip_decoded' in c:payload=gzip.decompress(raw);assert len(payload)==c['gzip_decoded']['bytes'] and sha(payload)==c['gzip_decoded']['sha256']
    if 'tar_members' in c:
     rows=[]
     with tarfile.open(fileobj=io.BytesIO(payload),mode='r:') as t:
      for z in t:
       row={'path':z.name,'type':z.type.decode('ascii'),'mode':z.mode,'bytes':z.size,'linkname':z.linkname}
       if z.isfile():row['sha256']=sha(t.extractfile(z).read())
       rows.append(row)
     assert rows==c['tar_members']
    if 'zip_members' in c:
     with zipfile.ZipFile(io.BytesIO(raw)) as z:rows=[{'path':i.filename,'mode':i.external_attr>>16,'bytes':i.file_size,'sha256':sha(z.read(i))} for i in z.infolist()]
     assert rows==c['zip_members']
   for rec in refs[h]:
    assert rec['bytes']==len(raw) and rec['sha256']==h
    if a.originals:
     p=Path(m['roots'][rec['root']])/rec['path'];check(p,rec);s=p.lstat();assert stat.S_IMODE(s.st_mode)==rec['mode'] and s.st_mtime_ns==rec['mtime_ns'];assert (s.st_dev,s.st_ino)==(rec['original_device'],rec['original_inode'])
    if dest:
     p=dest/rec['root']/rec['path'];p.parent.mkdir(parents=True,exist_ok=True);key=(rec['original_device'],rec['original_inode'])
     if key in links:os.link(links[key],p)
     else:p.write_bytes(raw);links[key]=p
     p.chmod(rec['mode']);os.utime(p,ns=(rec['mtime_ns'],rec['mtime_ns']))
  for rec in m['files']:
   if rec['physical_type']!='symlink':continue
   assert sha(os.fsencode(rec['target']))==rec['link_text_sha256']
   if a.originals:assert os.readlink(Path(m['roots'][rec['root']])/rec['path'])==rec['target']
   if dest:os.symlink(rec['target'],dest/rec['root']/rec['path'])
  if a.originals:
   for root,p in m['roots'].items():
    assert {q.relative_to(p).as_posix() for q in Path(p).rglob('*') if q.is_file() or q.is_symlink()}=={x['path'] for x in m['files'] if x['root']==root}
    assert {q.relative_to(p).as_posix() for q in Path(p).rglob('*') if q.is_dir() and not q.is_symlink()}=={x['path'] for x in m['directories'] if x['root']==root}
  if dest:
   for x in m['files']:
    p=dest/x['root']/x['path']
    if x['physical_type']=='regular':
     check(p,x);assert stat.S_IMODE(p.stat().st_mode)==x['mode'] and p.stat().st_mtime_ns==x['mtime_ns'];assert p.stat().st_ino==links[x['original_device'],x['original_inode']].stat().st_ino
    else:assert os.readlink(p)==x['target']
   for x in sorted(m['directories'],key=lambda x:len(PurePosixPath(x['path']).parts),reverse=True):
    p=dest/x['root']/x['path'];p.chmod(x['mode']);os.utime(p,ns=(x['mtime_ns'],x['mtime_ns']));assert stat.S_IMODE(p.stat().st_mode)==x['mode'] and p.stat().st_mtime_ns==x['mtime_ns']
   checks=[('theory','SUBJECT.json'),('theory','MANIFEST.json'),('native','SUBJECT.json'),('native','MANIFEST.json'),('native','history/review-round1/SUBJECT.json')] if name=='diagnostics' else [('source','CONTENT.json'),('source','SEAL.json'),('source','reviews/round1/frozen/CONTENT.json'),('source','reviews/round2/frozen/CONTENT.json')]
   for root,rel in checks:
    p=dest/root/rel
    for x in load(p)['files']:check(p.parent/x['path'],x)
   if name=='required-code-evidence':
    for x in load(dest/'source/test-dependency-inventory.json'):check(dest/'source'/x['path'],x)
    for x in load(dest/'dispatch/ROOT-dispatch-seal.json')['files']:
     original=Path(x['absolute_path']);matches=[(k,original.relative_to(v)) for k,v in m['roots'].items() if original.is_relative_to(v)];assert len(matches)==1
     root,rel=matches[0];check(dest/root/rel,x)
  counts=collections.Counter((x['original_device'],x['original_inode']) for x in m['files'] if x['physical_type']=='regular')
  summaries.append({'name':name,'physical_files':len(m['files']),'directories':len(m['directories']),'unique_objects':len(objects),'containers':len(containers),'hardlink_groups':sum(n>1 for n in counts.values()),'full_roundtrip':bool(dest),'originals_compared':a.originals})
 print(json.dumps({'status':'PASS_CUSTODY_ONLY','summaries':summaries,'closure_missing':[],'scientific_native_checker_producer_execution':0},indent=2,sort_keys=True))
if __name__=='__main__':main()
