from pathlib import Path
import hashlib,json,os,subprocess,datetime
F=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
P=F/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'
O=P/'review-bt11-01'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
H=Path('/home/sgusev/repo/minlp-bench')
def safe(p):
 p=Path(p); assert p.is_absolute(),p
 for a in [p,*p.parents]: assert not a.is_symlink(),a
 return p
def read(p,purpose='review'):
 p=safe(p); d=p.read_bytes()
 with (O/'inputs.jsonl').open('a') as f: f.write(json.dumps({'path':str(p),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest(),'purpose':purpose})+'\n')
 return d
def js(p,purpose='review'):return json.loads(read(p,purpose))
def put(name,data):
 p=safe(O/name); assert O in p.parents,p
 p.parent.mkdir(parents=True,exist_ok=True)
 if not isinstance(data,(str,bytes)):data=json.dumps(data,indent=2)+'\n'
 with p.open('xb') as f:f.write(data.encode() if isinstance(data,str) else data)
def run(name,args,cwd=None):
 env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1'
 x=subprocess.run(args,cwd=cwd,env=env,capture_output=True)
 put(name+'.stdout',x.stdout);put(name+'.stderr',x.stderr)
 put(name+'.receipt.json',{'args':args,'cwd':str(cwd) if cwd else None,'returncode':x.returncode,'GIT_overrides_removed':True,'GIT_OPTIONAL_LOCKS':'0'})
 return x
