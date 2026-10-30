from pathlib import Path
import hashlib,json,subprocess,shutil,zipfile
OUT=Path(__file__).parent; REPO=Path('/home/sgusev/repo/discopt-dev'); SHA='8740242d1688072bd9b444cc106a5b2370ccad86'
BASE=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline'); INST=BASE/'venv/lib/python3.12/site-packages/discopt'; DEST=OUT/'runtime/discopt'
files=subprocess.check_output(['git','-C',str(REPO),'ls-tree','-rz',SHA,'python/discopt','crates','Cargo.lock','Cargo.toml','pyproject.toml']).split(b'\0')
verified=[]; failures=[]
for item in files:
 if not item:continue
 head,path=item.split(b'\t'); path=path.decode();data=subprocess.check_output(['git','-C',str(REPO),'show',SHA+':'+path])
 targets=[BASE/'src'/path]
 if path.startswith('python/discopt/') and path.endswith('.py'):targets.append(INST/path[len('python/discopt/'):])
 for p in targets:
  if not p.is_file() or p.read_bytes()!=data:failures.append(str(p))
 verified.append({'path':path,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'targets':[str(p) for p in targets]})
assert not failures,failures
wheel=next((BASE/'wheels').glob('*.whl'));ext=INST/'_rust.abi3.so';expected='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224';assert hashlib.sha256(ext.read_bytes()).hexdigest()==expected
with zipfile.ZipFile(wheel) as z:assert z.read('discopt/_rust.abi3.so')==ext.read_bytes()
shutil.copytree(INST,DEST,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for p in DEST.rglob('*'):
 if p.is_file():p.chmod(0o444)
manifest={'baseline':SHA,'verified_files':verified,'mismatches':failures,'extension_sha256':expected,'wheel':str(wheel),'wheel_sha256':hashlib.sha256(wheel.read_bytes()).hexdigest(),'extension_matches_wheel':True,'isolated_runtime':str(DEST),'scope':'source snapshot all tracked crates and package plus Cargo/pyproject; installed tracked Python source exact; native binary artifact binding to existing baseline wheel, no independent rebuild','runtime_files':{str(p.relative_to(OUT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in DEST.rglob('*') if p.is_file()}}
(OUT/'runtime-provenance.json').write_text(json.dumps(manifest,indent=2)+'\n');print('verified',len(verified),'files; isolated runtime',DEST)
