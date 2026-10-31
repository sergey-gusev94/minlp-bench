from pathlib import Path
from decimal import Decimal
import gzip,hashlib,json,shutil,stat,tarfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'native-followup-integration-20261031';N=R/'report/data/native-followup-integration-20261031';O=N/'custody'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
rev=D/'review';m=json.loads((rev/'output-manifest.json').read_text());print('review_manifest_schema',list(m))
files=m['files']
if isinstance(files,dict):pairs=list(files.items())
else:pairs=[(x['path'],x) for x in files]
for n,v in pairs:
 expected=v['sha256'] if isinstance(v,dict) else v
 assert h(rev/n)==expected,n
assert h(rev/'output-manifest.json')=='5ae410f793f07344dac0bf932bb5142da2dc1799baf6f8052ba89b17fa6e1966'
r=json.loads((rev/'receipt.json').read_text());assert r['verdict']=='PASS' and r['scope_complete'] and not r['required_findings'] and not r['conditions']
for p in sorted(rev.rglob('*')):
 if p.is_file():q=N/'review'/p.relative_to(rev);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert h(q)==h(p)
records=[]
arc=O/'root-application-and-review.tar.gz'
with arc.open('wb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
 for p in [D]+sorted(D.rglob('*')):
  s=p.lstat();assert stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode);name=str(Path('ROOT-integration')/p.relative_to(D));kind='directory' if p.is_dir() else 'file'
  rec={'path':name,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns}
  if kind=='file':rec.update(bytes=s.st_size,sha256=h(p))
  records.append(rec);ti=tar.gettarinfo(str(p),arcname=name);ti.pax_headers['mtime']=format(Decimal(s.st_mtime_ns)/Decimal(10**9),'f')
  if ti.isfile():
   with p.open('rb') as f:tar.addfile(ti,f)
  else:tar.addfile(ti)
assert arc.stat().st_size<32*1024*1024
with tarfile.open(arc,'r:gz') as tar:
 ts={t.name:t for t in tar.getmembers()};assert set(ts)=={r['path'] for r in records}
 for rec in records:
  ti=ts[rec['path']];assert (ti.mode,ti.uid,ti.gid,int(Decimal(ti.pax_headers['mtime'])*10**9))==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
  if rec['kind']=='file':assert ti.size==rec['bytes'] and hashlib.sha256(tar.extractfile(ti).read()).hexdigest()==rec['sha256']
  else:assert ti.isdir()
dump(O/'root-record-manifest.json',{'schema':1,'scope':'Complete frozen ROOT application/build/checking and independent scoped-review directory at this capture. Read as data only; no archived programs executed. All byte entries, portable metadata and directory entries independently read back from the archive. Subsequent commit/push receipts live outside this frozen capture.','archive':{'path':arc.name,'bytes':arc.stat().st_size,'sha256':h(arc)},'records':records})
dump(O/'root-record-check.json',{'status':'PASS','files':sum(r['kind']=='file' for r in records),'directories':sum(r['kind']=='directory' for r in records),'archive_sha256':h(arc),'manifest_sha256':h(O/'root-record-manifest.json'),'review_manifest_sha256':h(rev/'output-manifest.json'),'review_receipt_sha256':h(rev/'receipt.json'),'archived_programs_executed':False})
shutil.copy2(Path(__file__),N/Path(__file__).name)
print(json.dumps(json.loads((O/'root-record-check.json').read_text())))
