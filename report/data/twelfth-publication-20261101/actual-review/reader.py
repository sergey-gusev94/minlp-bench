from pathlib import Path
import json,hashlib,subprocess,os,datetime,traceback
F=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
P=F/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'
O=P/'review-twelfth-01';R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
inputs={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p); b=p.read_bytes();inputs[str(p)]={'bytes':len(b),'sha256':sha(b)};return b
def js(p):return json.loads(read(p))
def put(n,v):
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(v,f,indent=2,ensure_ascii=False);f.write('\n')
def run(n,args,cwd=R):
 d=O/'commands'/n;d.mkdir(parents=True)
 env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1'
 put('commands/'+n+'/command.json',{'args':args,'cwd':str(cwd),'inherited_GIT_removed':True,'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 q=subprocess.run(args,cwd=cwd,env=env,capture_output=True)
 (d/'stdout').write_bytes(q.stdout);(d/'stderr').write_bytes(q.stderr);put('commands/'+n+'/result.json',{'exit_code':q.returncode,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 return q

def bind(ref,base=None):
 p=Path(ref['path']);p=p if p.is_absolute() else base/p
 b=read(p);assert sha(b)==ref['sha256'],str(p)
 if 'bytes' in ref:assert len(b)==ref['bytes'],str(p)
 return b

def refs(obj,base=None):
 n=0
 if isinstance(obj,dict):
  if {'path','sha256'}<=obj.keys():bind(obj,base);n+=1
  else:
   for v in obj.values():n+=refs(v,base)
 elif isinstance(obj,list):
  for v in obj:n+=refs(v,base)
 return n

def manifest(p):
 p=Path(p);j=js(p); items=j.get('files',j.get('entries',j.get('outputs'))); assert items is not None,str(p)
 if isinstance(items,dict):
  for k,v in items.items():
   if isinstance(v,str):v={'sha256':v}
   bind(dict(v,path=v.get('path',str(p.parent/k))),p.parent)
 elif isinstance(items,list):
  for v in items:bind(v,p.parent)
 return len(items)

def guard(p):
 p=Path(p);assert p.is_absolute();assert not any(x.is_symlink() for x in [p,*p.parents]),str(p)
 assert p.resolve().is_relative_to(R.resolve()),str(p)

def finish(n):put(n+'-inputs.json',inputs)
