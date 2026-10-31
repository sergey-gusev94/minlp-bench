"""NEW data-only recovery exercise. No retained program is imported or run."""
from pathlib import Path,PurePosixPath
import gzip,hashlib,io,json,os,shutil,stat,tarfile
O=Path(__file__).resolve().parent
D=O/'proposed/report/data/scip-allocation-correction-41167673425'
T=O/'validation/fresh-data-recovery'
assert not T.exists(),'Fresh empty destination required; never overwrites a recovery.'
T.mkdir(parents=True)
h=lambda b:hashlib.sha256(b).hexdigest()
ix=json.loads((O/'custody/input-index.json').read_bytes());results=[]
for r in ix['files']:
 p=O/r['copy'];rel=Path(r['copy']).relative_to('proposed/report/data/scip-allocation-correction-41167673425');q=T/rel
 q.parent.mkdir(parents=True,exist_ok=True)
 if r['type']=='symlink':q.symlink_to(r['link_target']);data=os.readlink(q).encode()
 else:
  data=p.read_bytes();assert h(data)==r['sha256'];q.write_bytes(data);q.chmod(r['mode']);os.utime(q,ns=(r['mtime_ns'],r['mtime_ns']))
 assert h(data)==r['sha256'] and len(data)==r['bytes']
 assert stat.S_IMODE(q.lstat().st_mode)==r['mode'] and q.lstat().st_mtime_ns==r['mtime_ns']
 results.append({'copy':r['copy'],'recovered':str(q.relative_to(O)),'bytes_mode_nsmtime_exact':True})
for r in sorted(ix['directories'],key=lambda r:len(Path(r['copy']).parts),reverse=True):
 q=T/Path(r['copy']).relative_to('proposed/report/data/scip-allocation-correction-41167673425');q.mkdir(parents=True,exist_ok=True);q.chmod(r['mode']);os.utime(q,ns=(r['mtime_ns'],r['mtime_ns']))
idx=json.loads((D/'source-archive/index.json').read_bytes());packed=b''
for r in idx['parts']:
 data=(D/r['path']).read_bytes();assert h(data)==r['sha256'];packed+=data
assert h(packed)==idx['gzip_sha256'];data=gzip.decompress(packed);assert h(data)==idx['sha256'] and len(data)==idx['bytes']
source=T/'tracked-source';source.mkdir();tarrows=[]
with tarfile.open(fileobj=io.BytesIO(data)) as tf:
 ms=tf.getmembers();assert len(ms)==len(idx['members'])
 for m,r in zip(ms,idx['members']):
  path=PurePosixPath(m.name);assert not path.is_absolute() and '..' not in path.parts
  q=source/str(path);q.parent.mkdir(parents=True,exist_ok=True)
  if m.isdir():q.mkdir(exist_ok=True)
  elif m.isfile():
   b=tf.extractfile(m).read();assert h(b)==r['sha256'];q.write_bytes(b);q.chmod(m.mode);os.utime(q,(m.mtime,m.mtime))
  elif m.issym():
   link=PurePosixPath(m.linkname);assert not link.is_absolute()
   # Tracked relative links may ascend within the authenticated source root.
   assert (q.parent/m.linkname).resolve().is_relative_to(source.resolve())
   q.symlink_to(m.linkname)
   os.utime(q,(m.mtime,m.mtime),follow_symlinks=False)
  else:raise AssertionError(('unsupported safe data member',m.name,m.type))
  tarrows.append({'path':m.name,'type':m.type.decode(),'data_exact':True})
 for m in reversed(ms):
  if m.isdir():q=source/m.name;q.chmod(m.mode);os.utime(q,(m.mtime,m.mtime))
out={'fresh_destination':str(T),'included_copy_files':len(results),'source_members':len(tarrows),'source_archive_original_bytes_and_sha256_exact':True,'files':results,'source':tarrows,'executed_retained_programs':0,'native_build_archives_copied':0,'portable_limit':'This host preserves modes and ns times for copied files. Tar source members have only recorded seconds; UID/GID/ctime/atime/ACL/xattrs and unknown outside aliases are not reconstructed.'}
(O/'validation/recovery.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('Fresh data-only recovery passed:',len(results),'included files and',len(tarrows),'tracked-source members.')
