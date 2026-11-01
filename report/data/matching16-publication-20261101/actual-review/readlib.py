from pathlib import Path
import os,json,hashlib,subprocess,time,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
O=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'
D=O/'review-matching16-01'
R=Path('/home/sgusev/worktrees/minlp-campaign-report'); H=Path('/home/sgusev/repo/minlp-bench')
assert D.is_dir() and D.resolve()==D and not D.is_symlink()
def sha(b): return hashlib.sha256(b).hexdigest()
def write(name,b):
 p=D/name; assert p.is_absolute() and p.is_relative_to(D) and p.parent.resolve().is_relative_to(D)
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f: f.write(b.encode() if isinstance(b,str) else b)
 return p
def save(name,x): return write(name,json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def read(p):
 p=Path(p); assert p.is_absolute(); b=p.read_bytes()
 with (D/'input-reads.jsonl').open('a') as f: f.write(json.dumps({'path':str(p),'resolved':str(p.resolve()),'bytes':len(b),'sha256':sha(b)})+'\n')
 return b
def js(p): return json.loads(read(p))
def run(name,args,cwd=R):
 env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
 start=time.time(); q=subprocess.run([str(a) for a in args],cwd=cwd,env=env,capture_output=True)
 write('commands/'+name+'/stdout',q.stdout);write('commands/'+name+'/stderr',q.stderr)
 save('commands/'+name+'/receipt.json',{'argv':[str(a) for a in args],'cwd':str(cwd),'GIT_overrides_removed':True,'GIT_OPTIONAL_LOCKS':'0','PYTHONDONTWRITEBYTECODE':'1','returncode':q.returncode,'stdout_sha256':sha(q.stdout),'stderr_sha256':sha(q.stderr),'elapsed_seconds':time.time()-start})
 return q
