from pathlib import Path
from decimal import Decimal
import gzip,hashlib,json,shutil,stat,tarfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'bt06-bt09-actual-integration-20261031';V=B/'bt06-bt09-actual-review-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/bt06-bt09-actual-integration-20261031';O=N/'ROOT-record';O.mkdir(exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
assert h(V/'output-manifest.json')=='fb831868be98e805ce577eb9603c6f18f0dea1f7bd9881f433bfc09bb30030a3'
m=json.loads((V/'output-manifest.json').read_text());fs=m['files'];pairs=list(fs.items()) if isinstance(fs,dict) else [(x['path'],x) for x in fs]
for n,v in pairs:assert h(V/n)==v['sha256'] and (V/n).stat().st_size==v['bytes']
receipt=json.loads((V/'receipt.json').read_text());assert receipt['verdict']=='PASS' and receipt['scope_complete'] and receipt['full_affected_scope'] and not receipt['required_findings'] and not receipt['conditions']
for p in V.rglob('*'):
 if p.is_file():q=N/'actual-review'/p.relative_to(V);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert h(q)==h(p)
records=[];arc=O/'Root-application-and-affected-review.tar.gz'
with arc.open('wb') as raw,gzip.GzipFile(fileobj=raw,filename='',mode='wb',mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
 for label,root in [('ROOT-application',D),('affected-review',V)]:
  for p in [root]+sorted(root.rglob('*')):
   s=p.lstat();assert stat.S_ISDIR(s.st_mode) or stat.S_ISREG(s.st_mode);n=str(Path(label)/p.relative_to(root));kind='directory' if p.is_dir() else 'file';rec={'path':n,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns}
   if kind=='file':rec.update(bytes=s.st_size,sha256=h(p))
   records.append(rec);ti=tar.gettarinfo(str(p),arcname=n);ti.pax_headers['mtime']=format(Decimal(s.st_mtime_ns)/Decimal(10**9),'f')
   if ti.isfile():
    with p.open('rb') as f:tar.addfile(ti,f)
   else:tar.addfile(ti)
assert arc.stat().st_size<=32*1024*1024
with tarfile.open(arc,'r:gz') as tar:
 ts={t.name:t for t in tar.getmembers()};assert set(ts)=={r['path'] for r in records}
 for rec in records:
  ti=ts[rec['path']];assert (ti.mode,ti.uid,ti.gid,int(Decimal(ti.pax_headers['mtime'])*10**9))==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
  if rec['kind']=='file':assert ti.size==rec['bytes'] and hashlib.sha256(tar.extractfile(ti).read()).hexdigest()==rec['sha256']
  else:assert ti.isdir()
dump(O/'manifest.json',{'schema':1,'scope':'Complete frozen ROOT application/checking/build, failed metadata helpers and independent affected-report review. Later publication and separate source-continuation receipts are outside this capture. Every archive byte/member and portable metadata checked by fresh data-only readback; no archived program executed.','archive':{'path':arc.name,'bytes':arc.stat().st_size,'sha256':h(arc)},'records':records})
dump(O/'readback.json',{'status':'PASS','files':sum(r['kind']=='file' for r in records),'directories':sum(r['kind']=='directory' for r in records),'archive_sha256':h(arc),'manifest_sha256':h(O/'manifest.json'),'review_manifest_sha256':h(V/'output-manifest.json'),'review_receipt_sha256':h(V/'receipt.json'),'archived_programs_executed':False})
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name);print(json.dumps(json.loads((O/'readback.json').read_text())))
