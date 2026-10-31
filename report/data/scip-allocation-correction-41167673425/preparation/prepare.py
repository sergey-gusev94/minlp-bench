"""New stdlib data/custody preparation; never imports retained programs."""
from pathlib import Path
import hashlib,json,os,shutil,stat,gzip,tarfile,struct,zlib
O=Path(__file__).resolve().parent
B=O.parent; R=Path('/home/sgusev/worktrees/minlp-campaign-report')
I=B/'scip-allocation-correction-DATA-intake-41167673425'
D=O/'proposed/report/data/scip-allocation-correction-41167673425'
def h(b):return hashlib.sha256(b).hexdigest()
def dump(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def load(p):return json.loads(p.read_bytes())
assert h((B/'scip-correction-results-report-task-20261031/TASK.md').read_bytes())=='eef10fd2f21188d809269272d2148b8927c7dbd95d0fce954cdeceeaf3b38892'
assert h((I/'output-manifest.json').read_bytes())=='f4423dfac9285489f815c7c757c47b2e28c6f3d476154b9edf4d0fc93c977470'
root=load(B/'scip-correction-report-intake-20261031/ROOT-intake.json');seal=load(I/'SEAL.json')
assert h((I/'SEAL.json').read_bytes())==root['intake_seal_sha256']
assert h((I/'ready.json').read_bytes())==seal['ready_sha256']
assert h((I/'REPORT.md').read_bytes())==seal['report_sha256']==root['report_sha256']
members=load(I/'output-manifest.json')['files']
assert len(members)==256
assert {x['path'] for x in members}|{'SEAL.json','output-manifest.json'}=={str(p.relative_to(I)) for p in I.rglob('*') if p.is_file()}
for x in members:
 b=(I/x['path']).read_bytes();assert len(b)==x['bytes'] and h(b)==x['sha256'],x['path']
assert h((I/'inputs/J/CAPTURE-SEAL.json').read_bytes())=='bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa'
ss=load(I/'inputs/source-authority/SEAL.json')
for f,k in [('final-manifest.json','manifest_sha256'),('ready.json','ready_sha256'),('subject-manifest.json','subject_sha256')]:
 assert h((I/'inputs/source-authority'/f).read_bytes())==ss[k]
records=[];dirs=[]
def copy(p,q,logical=None):
 s=p.lstat();q.parent.mkdir(parents=True,exist_ok=True)
 if stat.S_ISLNK(s.st_mode):
  target=os.readlink(p);q.symlink_to(target);b=target.encode()
 else:
  assert stat.S_ISREG(s.st_mode),p
  b=p.read_bytes();shutil.copy2(p,q)
 assert len(b)<=32*1024*1024,(p,len(b))
 records.append({'original':str(p),'logical_original':logical or str(p),'copy':str(q.relative_to(O)),
   'type':'symlink' if stat.S_ISLNK(s.st_mode) else 'file','link_target':os.readlink(p) if stat.S_ISLNK(s.st_mode) else None,
   'bytes':len(b),'sha256':h(b),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns,'device':s.st_dev,'inode':s.st_ino,'nlink':s.st_nlink})
for p in sorted(I.rglob('*')):
 if p.is_dir() and not p.is_symlink():
  s=p.stat();dirs.append({'original':str(p),'copy':str((D/'intake'/p.relative_to(I)).relative_to(O)),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns})
 else:copy(p,D/'intake'/p.relative_to(I))
for rel in ['scip-correction-results-report-task-20261031/TASK.md','scip-correction-report-intake-20261031/ROOT-intake.json','im09-ot03-publication-20261031/remote-publication.json','preserved-worktree.json']:
 copy(B/rel,D/'authority'/Path(rel).name)
for rel in ['report/main.tex','report/preamble/ot05-calibration.tex','report/chapters/evidence/shared-core-correction-progress-20261031.tex','report/chapters/evidence/scip-allocation-correction-original-body-20261031.tex','report/data/correction-dc10-actual-integration-20261031/local-heavy-captures.json']:
 copy(R/rel,D/'report-context'/Path(rel).name)
# Raw tracked source, without native build archives, as a lossless gzip split.
src=B/'upstream-fixes/scip-lp-allocation-atomicity/source-final.tar'
raw=src.read_bytes();assert h(raw)==load(I/'inputs/source-authority/source-identity.json')['archive_sha256']
packed=gzip.compress(raw,mtime=0);parts=[]
for n,pos in enumerate(range(0,len(packed),16*1024*1024)):
 q=D/'source-archive'/f'source-final.tar.gz.part{n:03d}';q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(packed[pos:pos+16*1024*1024]);parts.append({'path':str(q.relative_to(D)),'bytes':q.stat().st_size,'sha256':h(q.read_bytes())})
source_members=[]
with tarfile.open(fileobj=__import__('io').BytesIO(raw)) as t:
 for m in t.getmembers():
  row={'path':m.name,'type':m.type.decode(),'mode':m.mode,'mtime_seconds':m.mtime,'link_target':m.linkname,'bytes':m.size}
  if m.isfile():row['sha256']=h(t.extractfile(m).read())
  source_members.append(row)
dump(D/'source-archive/index.json',{'original':str(src),'bytes':len(raw),'sha256':h(raw),'original_mode':stat.S_IMODE(src.stat().st_mode),'original_mtime_ns':src.stat().st_mtime_ns,'gzip_sha256':h(packed),'parts':parts,'members':source_members,'execution':False})
# Resolve known logical originals through included intake bytes, never local paths.
aliases=[]
for f in ['authentication/used-inputs.json','authentication/context-inputs.json']:
 for x in load(I/f):
  q=D/'intake'/x['copy'];assert q.is_file() and h(q.read_bytes())==x['sha256']
  logical=x.get('original') or x.get('source') or x.get('git') or json.dumps({k:v for k,v in x.items() if k not in {'copy','bytes','sha256'}},sort_keys=True)
  a={'logical_original':logical,'original_record':x,'copy':str(q.relative_to(D)),'sha256':x['sha256']}
  if x.get('original') and Path(x['original']).is_file():
   ps=Path(x['original']).lstat();a.update(original_mode=stat.S_IMODE(ps.st_mode),original_mtime_ns=ps.st_mtime_ns,original_link_target=os.readlink(x['original']) if stat.S_ISLNK(ps.st_mode) else None)
   a['current_original_sha256']=h(Path(x['original']).read_bytes())
   a['current_original_equals_frozen_intake']=a['current_original_sha256']==x['sha256']
   a['authority']='Frozen intake bytes remain authoritative; ROOT may change unrelated current report/index.'
  aliases.append(a)
dump(D/'logical-path-resolver.json',{'intake_aliases':aliases,'source_root':'scip-lp-allocation-atomicity/source-final.tar','source_archive_index':'source-archive/index.json','source_members_resolve_by_exact_tar_name':True,'limits':'Native build captures referenced by historical manifests are local-only and excluded. Missing old overwritten executables remain missing. No resolution or reproduction of those bytes is promised.'})
groups={}
for x in records:groups.setdefault((x['device'],x['inode']),[]).append(x['original'])
dump(O/'custody/input-index.json',{'files':records,'directories':dirs,'observed_hardlink_alias_groups':[v for v in groups.values() if len(v)>1],
 'portable_limits':'Byte hashes, recorded modes, symlink targets and ns mtimes are portable data. Filesystem support controls restored ns precision/modes/links. UID/GID, ctime, atime, ACLs, xattrs, sparse layout, device/inode and aliases outside the captured set are not reconstructed. Archive members retain only the precision originally recorded in the tar; no ns times are invented.'})
dump(O/'validation/authentication.json',{'task_hash':True,'intake_manifest_members':256,'intake_closure':258,'seal_ready_report_hashes':True,'source_seal_ready_manifest':True,'source_archive_sha256':h(raw),'no_archived_program_execution':True})
print('Authenticated and copied 258 intake files; retained source archive',len(raw),'bytes in',len(parts),'portable parts.')
