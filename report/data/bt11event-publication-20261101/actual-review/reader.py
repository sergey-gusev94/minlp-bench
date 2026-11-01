from pathlib import Path
import os, json, hashlib, subprocess, stat, datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
Q=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'
O=Q/'review-bt11event-01'
P=B/'ROOT-bt11-event-adoption-20261101/report'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
H=Path('/home/sgusev/repo/minlp-bench')
assert O.is_absolute() and O.resolve()==O
def dump(name,obj):
 p=O/name
 assert p.is_relative_to(O) and not p.exists()
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def read(p):
 p=Path(p); assert p.is_absolute()
 data=p.read_bytes()
 with (O/'inputs.jsonl').open('a') as f:
  f.write(json.dumps({'path':str(p),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})+'\n')
 return data
def j(p):return json.loads(read(p))
def run(name,argv,cwd=R):
 env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
 env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(O))
 t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 p=subprocess.run(argv,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 for s,d in [('stdout',p.stdout),('stderr',p.stderr)]:
  path=O/(name+'.'+s);assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(d)
 dump(name+'.receipt.json',{'argv':argv,'cwd':str(cwd),'start_utc':t,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':p.returncode,'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr),'all_inherited_GIT_removed':True,'GIT_OPTIONAL_LOCKS':'0'})
 return p
def bound(p,expected):
 data=read(p);actual={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
 return {'path':str(p),**actual,'expected':expected,'match':all(actual.get(k)==v for k,v in expected.items() if k in actual),'regular':stat.S_ISREG(Path(p).lstat().st_mode)}
