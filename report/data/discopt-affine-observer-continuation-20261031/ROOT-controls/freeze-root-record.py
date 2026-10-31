from pathlib import Path
from decimal import Decimal
import gzip,hashlib,json,shutil,tarfile,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');X=B/'affine-observer-next-intake-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/discopt-affine-observer-continuation-20261031';out=N/'ROOT-record';out.mkdir(exist_ok=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
for name,mh in [('observer','94c63ca554fd89d7c2e4697a0adaa6e55505dedee20c3a8c03cecdf547d45665'),('report-review','995e115020588c8117fc7b52f2fd2a001197a62af6f756b449a4a212c4cab2e6')]:
 p=X/name;m=json.loads((p/'output-manifest.json').read_text());files=m['files'];pairs=list(files.items()) if isinstance(files,dict) else [(x['path'],x) for x in files]
 for n,v in pairs:assert h(p/n)==v['sha256'] and (p/n).stat().st_size==v['bytes'],n
 if mh:assert h(p/'output-manifest.json')==mh
 rec=json.loads((p/'receipt.json').read_text());assert rec['verdict']=='PASS' and rec['scope_complete'] and not rec['required_findings'] and not rec['conditions']
 for f in p.rglob('*'):
  if f.is_file():q=N/('intake/observer' if name=='observer' else name)/f.relative_to(p);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,q);assert h(f)==h(q)
records=[];arc=out/'application-intake-and-affected-review.tar.gz'
with arc.open('wb') as raw,gzip.GzipFile(fileobj=raw,mode='wb',filename='',mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
 for label in ['root','observer','report-review']:
  root=X/label
  for p in [root]+sorted(root.rglob('*')):
   s=p.lstat();assert stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode);name=str(Path(label)/p.relative_to(root));kind='directory' if p.is_dir() else 'file';rec={'path':name,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns}
   if kind=='file':rec.update(bytes=s.st_size,sha256=h(p))
   records.append(rec);ti=tar.gettarinfo(str(p),arcname=name);ti.pax_headers['mtime']=format(Decimal(s.st_mtime_ns)/Decimal(10**9),'f')
   if ti.isfile():
    with p.open('rb') as f:tar.addfile(ti,f)
   else:tar.addfile(ti)
assert arc.stat().st_size<=32*1024*1024
with tarfile.open(arc,'r:gz') as tar:
 members={t.name:t for t in tar.getmembers()};assert set(members)=={r['path'] for r in records}
 for rec in records:
  ti=members[rec['path']];assert (ti.mode,ti.uid,ti.gid,int(Decimal(ti.pax_headers['mtime'])*10**9))==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
  if rec['kind']=='file':assert ti.size==rec['bytes'] and hashlib.sha256(tar.extractfile(ti).read()).hexdigest()==rec['sha256']
  else:assert ti.isdir()
dump(out/'manifest.json',{'schema':1,'scope':'Complete frozen ROOT application/build/checking, independent observer intake and affected-report review records. Later publication/source-release receipts remain separate. All retained programs read as data only. Portable directory metadata and every byte entry checked from tar; no archived programs executed.','archive':{'path':arc.name,'bytes':arc.stat().st_size,'sha256':h(arc)},'records':records})
dump(out/'readback.json',{'status':'PASS','files':sum(r['kind']=='file' for r in records),'directories':sum(r['kind']=='directory' for r in records),'archive_sha256':h(arc),'manifest_sha256':h(out/'manifest.json'),'archived_programs_executed':False})
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name);print(json.dumps(json.loads((out/'readback.json').read_text())))
