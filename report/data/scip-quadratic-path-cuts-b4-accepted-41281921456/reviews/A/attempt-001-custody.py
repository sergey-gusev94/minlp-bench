from pathlib import Path
import hashlib, json, os, subprocess, datetime, zipfile, stat

O=Path(__file__).parent
S=O.parent/'DATA-intake-quadratic-path-cuts'
F=O.parent.parent
D=O/'attempt-001-custody'
D.mkdir(exist_ok=False)
def h(b): return hashlib.sha256(b).hexdigest()
def save(n,j): (D/n).write_text(json.dumps(j,indent=2)+'\n')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
def git(root,*a):
 p=subprocess.run(['git','--no-optional-locks','-C',str(root),*a],env=env,capture_output=True)
 return {'args':a,'rc':p.returncode,'stdout':p.stdout.decode(),'stderr':p.stderr.decode()}
pres=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
j=json.loads(pres.read_bytes());r=Path(j['root'])
protected=[]
for n,v in j['files'].items():
 p=r/n; b=p.read_bytes();protected.append({'path':str(p),'expected':v,'sha256':h(b),'bytes':len(b)})
staged=git(r,'diff','--cached','--name-only','-z')
save('protection.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'count':len(protected),'files':protected,'mismatches':[x for x in protected if x['expected']!=x['sha256']],'staged_protected':sorted(set(staged['stdout'].split('\0'))&set(j['files'])),'git_environment':'all GIT_* removed'})
save('H-state.json',{'head':git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD'),'status':git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','--untracked-files=all'),'tracked_diff':git('/home/sgusev/repo/minlp-bench','diff','--binary','HEAD'),'index':git('/home/sgusev/repo/minlp-bench','ls-files','--stage')})
manifest=json.loads((S/'MANIFEST.json').read_bytes());bad=[]
for n,v in manifest.items():
 b=(S/n).read_bytes()
 if h(b)!=v['sha256'] or len(b)!=v['bytes']:bad.append(n)
save('subject-manifest.json',{'sha256':h((S/'MANIFEST.json').read_bytes()),'entries':len(manifest),'bad':bad,'seal':json.loads((S/'SEAL.json').read_bytes()),'seal_sha256':h((S/'SEAL.json').read_bytes()),'seal_sha256_file':(S/'SEAL.sha256').read_text()})
archives=[]
for folder,extracted in [('attempt-005-benchmark-zip','benchmark'),('attempt-004-workflow-logs','logs')]:
 p=S/folder/'body';members=[]
 with zipfile.ZipFile(p) as z:
  names=z.namelist(); assert len(names)==len(set(names))
  for i in z.infolist():
   assert not Path(i.filename).is_absolute() and '..' not in Path(i.filename).parts and not stat.S_ISLNK(i.external_attr>>16)
   b=z.read(i);q=S/'attempt-006-safe-extraction'/extracted/i.filename
   members.append({'name':i.filename,'CRC32':i.CRC,'bytes':len(b),'sha256':h(b),'extracted_equal':q.read_bytes()==b,'zip_clock':i.date_time})
 archives.append({'path':str(p),'sha256':h(p.read_bytes()),'bytes':p.stat().st_size,'members':members})
save('archives.json',archives)
print(json.dumps({'protected':len(protected),'protected_bad':sum(x['expected']!=x['sha256'] for x in protected),'staged':sorted(set(staged['stdout'].split('\0'))&set(j['files'])),'subject_bad':bad,'archives':archives},indent=2))
