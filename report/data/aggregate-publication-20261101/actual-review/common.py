from pathlib import Path
import os, sys, json, hashlib, subprocess, re, collections, datetime
O=Path(__file__).resolve().parent
P=O.parent
F=P.parent.parent.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
H=Path('/home/sgusev/repo/minlp-bench')
A=F/'delegated/aggregate-accepted-private-report'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
ENV['PYTHONDONTWRITEBYTECODE']='1'
def digest(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p); b=p.read_bytes()
 with (O/'read-bindings.jsonl').open('a') as f: f.write(json.dumps({'path':str(p),'bytes':len(b),'sha256':digest(b)})+'\n')
 return b
def J(p): return json.loads(read(p))
def W(n,obj):
 p=O/n; p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f: f.write(json.dumps(obj,indent=2,default=str)+'\n')
def cmd(n,args,cwd=R):
 d=O/'commands'/n;d.mkdir(parents=True)
 W(str(d.relative_to(O)/'command.json'),{'args':args,'cwd':str(cwd),'GIT_overrides_removed':True})
 z=subprocess.run(args,cwd=cwd,env=ENV,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (d/'stdout').write_bytes(z.stdout);(d/'stderr').write_bytes(z.stderr)
 W(str(d.relative_to(O)/'result.json'),{'exit':z.returncode})
 return z
def checkbound(p,e):
 b=read(p);assert digest(b)==e['sha256'],str(p)
 if 'bytes' in e: assert len(b)==e['bytes'],str(p)
 return b
def safety(tag):
 v=J('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
 for n,h in v['files'].items(): assert digest(read(R/n))==h,n
 staged=cmd(tag+'-R-staged',['git','diff','--cached','--name-only','-z']).stdout.decode().split('\0')
 assert not set(staged)&set(v['files'])
 hh=cmd(tag+'-H-head',['git','rev-parse','HEAD'],H);assert hh.stdout.decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
 hs=cmd(tag+'-H-status',['git','status','--porcelain=v1','--untracked-files=all'],H);assert not hs.stdout
 W(tag+'-safety.json',{'protected_exact_unstaged':len(v['files']),'H_head':hh.stdout.decode().strip(),'H_clean':True})
