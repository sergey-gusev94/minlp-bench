import pathlib,json,hashlib,os,subprocess,datetime,zipfile,tarfile
O=pathlib.Path(__file__).parent
P=O.parent.parent/'DATA-intake-quadratic-path-cuts'
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 return h.hexdigest()
def write(n,a):
 with (O/n).open('x') as f: json.dump(a,f,indent=2);f.write('\n')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def git(p,*a):
 r=subprocess.run(['git','-C',str(p),*a],env=env,capture_output=True)
 if r.returncode: raise RuntimeError(r.stderr.decode())
 return r.stdout
pr=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');prot=json.loads(pr.read_text());R=pathlib.Path(prot['root']);H=pathlib.Path('/home/sgusev/repo/minlp-bench')
staged=git(R,'diff','--cached','--name-only','-z').decode().split('\0')
write('protection-before.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_count':len(prot['files']),'changed':[n for n,h in prot['files'].items() if digest(R/n)!=h],'staged':[n for n in prot['files'] if n in staged],'H_head':git(H,'rev-parse','HEAD').decode().strip(),'H_status':git(H,'status','--porcelain=v1','--untracked-files=all').decode(),'H_tracked':{n.decode():digest(H/n.decode()) for n in git(H,'ls-files','-z').split(b'\0') if n and (H/n.decode()).is_file()},'GIT_overrides_removed':True,'literal_H_absent':not pathlib.Path('/home/sgusev/repo/minlp-bench25583189').exists()})
m=json.loads((P/'MANIFEST.json').read_text());bad=[]
for n,a in m.items():
 if not (P/n).is_file() or digest(P/n)!=a['sha256'] or (P/n).stat().st_size!=a['bytes']:bad.append(n)
write('subject-manifest-check.json',{'manifest_sha256':digest(P/'MANIFEST.json'),'entries':len(m),'differences':bad,'seal_sha256':digest(P/'SEAL.json'),'seal_sidecar':(P/'SEAL.sha256').read_text()})
deps=json.loads((P/'attempt-015-finalization/DEPENDENCIES.json').read_text());checks=[]
for n,a in deps.items():
 p=pathlib.Path(n);h=digest(p) if p.is_file() else None
 checks.append({'path':n,'expected':a,'actual_sha256':h,'exact':h==a.get('sha256')})
write('dependency-check.json',checks)
archive=[]
for file,sub in [('attempt-005-benchmark-zip/body','benchmark'),('attempt-004-workflow-logs/body','logs')]:
 with zipfile.ZipFile(P/file) as z:
  assert z.testzip() is None
  names=z.namelist();assert len(names)==len(set(names))
  for i in z.infolist():
   pp=pathlib.PurePosixPath(i.filename);assert not pp.is_absolute() and '..' not in pp.parts and (i.external_attr>>16)&0o170000!=0o120000
   b=z.read(i);q=P/'attempt-006-safe-extraction'/sub/i.filename
   archive.append({'archive':file,'member':i.filename,'CRC':i.CRC,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'extracted_exact':q.read_bytes()==b,'date_tuple':i.date_time})
write('archive-verification.json',archive)
with tarfile.open(P/'attempt-015-finalization/private-data-recovery.tar.gz') as t:
 inv=json.loads((P/'attempt-015-finalization/RECOVERY-INVENTORY.json').read_text());members=t.getmembers();rr=[]
 for i in members:
  assert i.isfile() and not i.name.startswith('/') and '..' not in pathlib.PurePosixPath(i.name).parts
  b=t.extractfile(i).read();rr.append({'name':i.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'live_exact':(P/i.name).is_file() and (P/i.name).read_bytes()==b})
write('recovery-check.json',{'members':rr,'original_inventory':inv})
print('manifest',len(m),bad,'dependencies',len(checks),'nonexact',[a['path'] for a in checks if not a['exact']],'archive',archive)
