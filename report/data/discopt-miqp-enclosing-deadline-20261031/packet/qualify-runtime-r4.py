import hashlib,importlib,importlib.metadata,inspect,json,pathlib,platform,subprocess,sys,zipfile,shutil
out=pathlib.Path(__file__).parent
repo=pathlib.Path('/home/sgusev/worktrees/minlp-singleton-repair')
base='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()
assert head=='b8c685459b693ee67a720fa1a120145a91cde758'
def sha(data):return hashlib.sha256(data).hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=repo)
changed=git('diff','--name-only',base,head).decode().splitlines()
wheel=next((out/'wheels-r4').glob('*.whl'));z=zipfile.ZipFile(wheel)
source={}
for path in changed:
 data=git('show',head+':'+path);assert (repo/path).read_bytes()==data
 dest=out/'source-final-r4'/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 old=git('ls-tree',base,'--',path).decode().strip()
 row={'head_blob':git('rev-parse',head+':'+path).decode().strip(),'head_sha256':sha(data),'bytes':len(data),'base_tree_entry':old or None}
 if old:row['base_sha256']=sha(git('show',base+':'+path))
 if path.startswith('python/discopt/'):
  rel=path.removeprefix('python/');assert z.read(rel)==data
  rt=out/'runtime'/rel;assert rt.read_bytes()==data
  module=importlib.import_module(rel.removesuffix('.py').replace('/','.'))
  loaded=pathlib.Path(module.__file__);assert loaded.read_bytes()==data
  row.update(loaded_path=str(loaded),runtime_path=str(rt),wheel_matches=True)
 source[path]=row
import discopt._rust as native
from discopt.solvers._deadline import enclosing_deadline
assert 'min(child, deadline)' in inspect.getsource(enclosing_deadline)
ns=pathlib.Path(native.__file__);ndata=ns.read_bytes();assert z.read('discopt/'+ns.name)==ndata
assert (out/'runtime/discopt'/ns.name).read_bytes()==ndata
binary=[]
for p in (out/'cargo-target/release').glob('*.so'):
 binary.append({'path':str(p),'sha256':sha(p.read_bytes()),'matches_loaded':p.read_bytes()==ndata})
assert any(x['matches_loaded'] for x in binary)
modules={}
for name in ['discopt','discopt._rust','pounce','highspy']:
 m=importlib.import_module(name);p=pathlib.Path(m.__file__);modules[name]={'path':str(p),'sha256':sha(p.read_bytes())}
for pkg in ['pounce','highspy']:
 p=pathlib.Path(importlib.import_module(pkg).__file__).parent
 modules[pkg]['shared_objects']=[{'path':str(f),'sha256':sha(f.read_bytes())} for f in sorted(p.rglob('*.so'))]
source_inputs={}
for path in git('ls-tree','-r','--name-only',head,'--','crates','Cargo.toml','Cargo.lock','.cargo/config.toml','pyproject.toml').decode().splitlines():
 data=git('show',head+':'+path);source_inputs[path]={'sha256':sha(data),'blob':git('rev-parse',head+':'+path).decode().strip()}
record={'base':base,'head':head,'git_tree':git('rev-parse',head+'^{tree}').decode().strip(),'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'packages':{n:importlib.metadata.version(n) for n in ['discopt','numpy','scipy','highspy','pounce-solver','pytest','maturin']},'source':source,'modules':modules,'wheel':{'path':str(wheel),'sha256':sha(wheel.read_bytes())},'native_source':'unchanged Rust/Cargo source at ef4; final Python source at head','native_build_outputs':binary,'cargo_inputs':source_inputs,'limitations':['Linux x86_64 abi3 wheel; external backend wheels/platform portability not qualified','module/binding qualification, Model MIQP remains suspended','no source/result sibling composition or performance qualification']}
(out/'runtime-map-r4.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'head':head,'changed_files':len(changed),'source_runtime_wheel_exact':True,'native_path':str(ns),'native_sha256':sha(ndata)}))
