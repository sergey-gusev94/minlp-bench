from pathlib import Path
import json,hashlib,os,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
P=B/'delegated/publish-tooling-ninth-and-two-evidence-reports'; O=P/'output'; D=O/'review-eleventh-final-01'; R=Path('/home/sgusev/worktrees/minlp-campaign-report'); H=Path('/home/sgusev/repo/minlp-bench')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
def sha(b):return hashlib.sha256(b).hexdigest()
def desc(b):return {'bytes':len(b),'sha256':sha(b)}
def read(p):
 p=Path(p);b=p.read_bytes()
 with (D/'read-bindings.jsonl').open('a') as f:f.write(json.dumps({'path':str(p),**desc(b)})+'\n')
 return b
def js(p):return json.loads(read(p))
def write(n,x):
 f=D/n;f.parent.mkdir(parents=True,exist_ok=True)
 with f.open('x') as q:json.dump(x,q,indent=2);q.write('\n')
def run(n,args,cwd=R,expect=0):
 d=D/n;d.mkdir();write(n+'/command.json',{'args':list(map(str,args)),'cwd':str(cwd),'GIT_overrides_stripped':True})
 c=subprocess.run(list(map(str,args)),cwd=cwd,env=env,capture_output=True)
 for k,v in [('stdout',c.stdout),('stderr',c.stderr)]:
  with (d/k).open('xb') as f:f.write(v)
 write(n+'/result.json',{'exit_code':c.returncode});assert c.returncode==expect,(n,c.returncode,c.stderr[-1000:]);return c.stdout

def git(args,cwd=R):
 c=subprocess.run(['git',*args],cwd=cwd,env=env,capture_output=True);assert c.returncode==0,c.stderr;return c.stdout

def safety(name):
 protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files'];assert len(protected)==476
 for n,h in protected.items():assert sha(read(R/n))==h,n
 staged=git(['diff','--cached','--name-only']).decode().splitlines();assert not set(staged)&set(protected)
 hs=git(['status','--porcelain=v1','--untracked-files=all'],H);hh=git(['rev-parse','HEAD'],H).decode().strip();assert not hs and hh=='255831890a6a446257916e8f9e2df039976a9456'
 result={'protected_originals':476,'all_exact':True,'none_staged':True,'R_head':git(['rev-parse','HEAD']).decode().strip(),'R_status':git(['status','--porcelain=v1','--untracked-files=all']).decode(),'R_index':sha(git(['diff','--cached','--binary'])),'H_head':hh,'H_clean':True,'GIT_overrides_stripped':True}
 assert result['R_head']=='83a953d7744455b3d2aa6d3e94156d9cea918187';write(name,result);return result

def verify_descriptor(d):
 b=read(d['path']); assert desc(b)=={k:d[k] for k in ('bytes','sha256')},d['path'];return b

def verify_manifest(f):
 m=js(f); members=m['files']; members={d['path']:d for d in members} if isinstance(members,list) else members
 for n,d in members.items():
  path=Path(n) if Path(n).is_absolute() else Path(m.get('root',f.parent))/n
  b=read(path);assert sha(b)==(d if isinstance(d,str) else d['sha256']),str(path)
  if isinstance(d,dict) and 'bytes' in d:assert len(b)==d['bytes']
 return len(members)
