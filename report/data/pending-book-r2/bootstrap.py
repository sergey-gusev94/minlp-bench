from pathlib import Path
import hashlib,json,subprocess,sys,platform,datetime
P=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report'); B=P.parent
H='255831890a6a446257916e8f9e2df039976a9456'; C='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,b):
 p=P/p;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists(): assert p.read_bytes()==b, str(p)+' existing differs'
 else:p.write_bytes(b)
def git(repo,c,p):return subprocess.check_output(['git','-C',str(repo),'show',f'{c}:{p}'])
inv=json.loads((B/'review-preparation/inventory.json').read_text())
checks={}; mismatches=[]
for s,v in inv['file_inventory'].items():
 p=Path(s); b=p.read_bytes(); checks[s]={'sha256':sha(b),'bytes':len(b),'matches_preparation':sha(b)==v['sha256'] and len(b)==v['bytes']}
 if not checks[s]['matches_preparation']:mismatches.append(s)
objects=[]
for v in inv['immutable_git_objects']:
 b=git(v['repository'],v['commit'],v['path']);assert sha(b)==v['sha256'];objects.append(v)
 if v['repository']==str(R):put(Path('inputs/git')/v['commit']/v['path'],b)
protected={}
# User explicitly forbids changes to existing six layers and all acceptance/history metadata; snapshot tracked publication tree.
for s in subprocess.check_output(['git','-C',str(R),'ls-tree','-r','--name-only',C,'report'],text=True).splitlines():
 b=git(R,C,s);p=R/s;protected[s]={'sha256':sha(b),'current_matches_commit':p.exists() and sha(p.read_bytes())==sha(b)}
print('concurrent published/current differences:', [s for s,v in protected.items() if not v['current_matches_commit']])
put(Path('protected-preimages.json'),(json.dumps({'commit':C,'files':protected},indent=2)+'\n').encode())
put(Path('input-authentication.json'),(json.dumps({'preparation':checks,'mismatches':mismatches,'git_objects':objects,'note':'No source code execution, solver/native/build or remote action.'},indent=2)+'\n').encode())
put(Path('environment.json'),(json.dumps({'python':sys.version,'platform':platform.platform(),'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'report_commit':C,'commands':['bootstrap.py: verifies all preparation files and 19 Git objects; snapshots published preimages','All subsequent executable commands and failures retained in commands.jsonl and logs.'],'initial_read_attempts':['ls report-proposal: ENOENT before creating empty authorized directory','Inventory inspection initially used files key; corrected to file_inventory; no scientific computation affected'],'preparation_mismatches':mismatches},indent=2)+'\n').encode())
print('authenticated',len(checks),'files;',len(objects),'Git objects;',len(protected),'tracked report preimages; mismatches',mismatches)
