from pathlib import Path
import os,json,hashlib,subprocess,datetime
D=Path(__file__).resolve().parent;O=D.parent;F=O.parents[2];R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
def digest(b):return hashlib.sha256(b).hexdigest()
def save(n,v):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def read(p):
 p=Path(p);b=p.read_bytes()
 with (D/'input-reads.jsonl').open('a') as s:s.write(json.dumps({'path':str(p),'sha256':digest(b),'bytes':len(b)})+'\n')
 return b
def js(p):return json.loads(read(p))
def env():return dict({k:v for k,v in os.environ.items() if not k.startswith('GIT_')},GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(D))
def run(n,args,cwd=R):
 p=D/'commands'/n;p.mkdir(parents=True,exist_ok=False);save(str(p.relative_to(D)/'command.json'),{'args':list(map(str,args)),'cwd':str(cwd),'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'git_overrides_removed':True,'optional_locks':0})
 with (p/'stdout').open('wb') as out,(p/'stderr').open('wb') as err:
  r=subprocess.run(list(map(str,args)),cwd=cwd,env=env(),stdout=out,stderr=err)
 save(str(p.relative_to(D)/'receipt.json'),{'exit':r.returncode,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 return r.returncode,(p/'stdout').read_bytes()
def git(n,*a,root=R):
 rc,b=run(n,['git','-C',root,*a]);assert rc==0,(n,rc);return b
