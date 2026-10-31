import hashlib,json,subprocess,shutil
from pathlib import Path
O=Path(__file__).parent;D=Path('/home/sgusev/repo/discopt-dev')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=D).decode().strip()
base='8740242d1688072bd9b444cc106a5b2370ccad86'
def git(*a):return subprocess.check_output(['git',*a],cwd=D)
def sha(b):return hashlib.sha256(b).hexdigest()
assert not git('status','--porcelain')
package=[];native=[]
for name in git('ls-tree','-r','--name-only',head).decode().splitlines():
 if name.startswith('python/discopt/'):
  b=git('show',head+':'+name);q=O/'runtime-final'/Path(name).relative_to('python');q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
  package.append({'path':name,'sha256':sha(b),'bytes':len(b)})
  if name.endswith('.py'):compile(b,name,'exec')
 elif name.endswith(('.rs','.toml','.lock')) or name.startswith('.cargo/'):
  b=git('show',head+':'+name);assert b==git('show',base+':'+name);native.append({'path':name,'sha256':sha(b)})
ext=D/'python/discopt/_rust.abi3.so';shutil.copyfile(ext,O/'runtime-final/discopt/_rust.abi3.so')
changed=[]
for name in git('diff','--name-only',base,head).decode().splitlines():
 b=git('show',head+':'+name);q=O/'final-source'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);changed.append({'path':name,'sha256':sha(b)})
(O/'repair.patch').write_bytes(git('diff','bd5948af',head));(O/'full-feature.patch').write_bytes(git('diff',base,head))
d={'head':head,'base':base,'previous_measured_head':'bd5948afd2051bf44833dd07fbbbf405dbbea83c','package':package,'unchanged_native_build_inputs':native,'changed':changed,'extension':{'target':str(ext.readlink()),'sha256':sha(ext.read_bytes())},'runtime':'Exact Git package files plus unchanged authenticated native artifact; no checkout or install, no independent transitive-runtime rebuild.'}
(O/'source.json').write_text(json.dumps(d,indent=2)+'\n');print(head,len(package),len(native))
