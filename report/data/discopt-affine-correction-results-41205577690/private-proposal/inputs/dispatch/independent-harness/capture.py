from pathlib import Path
import subprocess,json,hashlib,datetime
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-correction-dispatch-20261031/independent-harness');B=O.parents[1];P=B/'upstream-fixes/discopt-certified-affine-r2'
H=Path('/home/sgusev/repo/minlp-bench');S=Path('/home/sgusev/repo/discopt-dev');hs='255831890a6a446257916e8f9e2df039976a9456';cs='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c';base='8740242d1688072bd9b444cc106a5b2370ccad86'
def git(repo,*a):return subprocess.check_output(['git','-C',str(repo),*a])
def h(b):return hashlib.sha256(b).hexdigest()
files=[]
def capture(repo,rev,name,scope):
 b=git(repo,'show',rev+':'+name);q=O/'inputs'/scope/name;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(b);oid=git(repo,'rev-parse',rev+':'+name).decode().strip();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid
 files.append({'scope':scope,'revision':rev,'path':name,'bytes':len(b),'sha256':h(b),'Git_blob':oid})
for f in ['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/discopt-constraints.txt','solvers/toolchain.env','.github/workflows/bench.yml','sets/full.txt','README.md']:
 capture(H,hs,f,'harness')
listing=git(S,'ls-tree','-r','--name-only',cs).decode().splitlines();(O/'candidate-tree-paths.json').write_text(json.dumps(listing,indent=2)+'\n')
changed=json.loads((P/'source-review-25/files.json').read_text());extra=['python/discopt/io/nl.py','python/discopt/__init__.py','python/pyproject.toml','Cargo.toml','crates/discopt-py/Cargo.toml','rust-toolchain.toml']
for f in changed:
 if f.endswith('.py') and '/tests/' not in f:capture(S,cs,f,'candidate')
for f in extra:
 if f in listing and not (O/'inputs/candidate'/f).exists():capture(S,cs,f,'candidate')
for f in ['python/discopt/modeling.py','python/discopt/solver.py','python/discopt/io/nl.py']:
 if f in listing:capture(S,base,f,'baseline')
(O/'input-bindings.json').write_text(json.dumps({'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'harness':hs,'candidate':cs,'base':base,'files':files},indent=2)+'\n')
print(json.dumps({'captured':len(files),'candidate_paths':len(listing),'harness':hs,'candidate':cs}))
