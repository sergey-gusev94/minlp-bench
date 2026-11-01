from pathlib import Path
import json,hashlib,subprocess,os
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); d=json.loads(p.read_text()); root=Path(d['root'])
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def git(root,*args):
 r=subprocess.run(['git','-C',str(root),*args],capture_output=True,env=env);assert r.returncode==0,(args,r.stderr);return r.stdout
staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0');bad=[];rows=[]
for rel,expected in d['files'].items():
 f=root/rel;got=hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None
 row={'path':rel,'expected':expected,'actual':got,'unstaged':rel not in staged};rows.append(row)
 if got!=expected or rel in staged:bad.append(row)
h=Path('/home/sgusev/repo/minlp-bench');head=git(h,'rev-parse','HEAD').decode().strip();status=git(h,'status','--porcelain=v1','--untracked-files=all').decode()
result={'manifest':str(p),'manifest_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'protected_count':len(rows),'protected_bad':bad,'H':str(h),'H_head':head,'H_status':status,'pass':len(rows)==476 and not bad and head=='255831890a6a446257916e8f9e2df039976a9456' and not status,'files':rows}
with open('protected-before.json','x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='files'},indent=2))
a=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
for name in ['MANIFEST.json','seal.json','source-bindings.json','input-bindings.json']:
 b=(a/name).read_bytes();print('FILE',name,'sha256',hashlib.sha256(b).hexdigest());obj=json.loads(b)
 if name=='MANIFEST.json':print(json.dumps(obj,indent=2)[:2500])
 else:print(b.decode())
