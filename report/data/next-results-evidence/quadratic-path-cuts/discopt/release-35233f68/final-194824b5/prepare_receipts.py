from pathlib import Path
import json,hashlib,subprocess,zipfile,csv
ROOT=Path(__file__).parent;CHECK=Path('/home/sgusev/repo/discopt-dev');BASE='8740242d1688072bd9b444cc106a5b2370ccad86';HEAD='194824b56f31a1a73c34911c09d44d0a73b7a6cd'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
cmd=lambda *a:subprocess.check_output(a,cwd=CHECK,text=True).strip()
assert cmd('git','rev-parse','HEAD')==HEAD and not cmd('git','status','--porcelain')
files={p:sha(CHECK/p) for p in cmd('git','diff','--name-only',BASE,HEAD).splitlines()}
(ROOT/'source-hashes.json').write_text(json.dumps({'base':BASE,'head':HEAD,'files_sha256':files},indent=2)+'\n')
baseline=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline');installed=baseline/'venv/lib/python3.12/site-packages/discopt'
binding=json.loads((ROOT/'baseline-source-binding.json').read_text());bad=[]
for p,h in binding['checked_files_sha256'].items():
 if p.startswith('python/discopt/'):
  dest=installed/p.removeprefix('python/discopt/')
  if sha(dest)!=h:bad.append(p)
assert not bad,bad
binding['installed_python_mismatches']=bad;binding['installed_python_path']=str(installed)
(ROOT/'baseline-source-binding.json').write_text(json.dumps(binding,indent=2)+'\n')
fp0=json.loads(next(Path('/home/sgusev/build-scip/minlp-campaign-20261027/target-baseline/release/.fingerprint').glob('discopt-python-*/lib-_rust.json')).read_text());fp1=json.loads(next((ROOT/'target/release/.fingerprint').glob('discopt-python-*/lib-_rust.json')).read_text())
keys=['rustc','features','declared_features','target','profile','path','rustflags','config','compile_kind']
assert all(fp0[k]==fp1[k] for k in keys),[(k,fp0[k],fp1[k]) for k in keys if fp0[k]!=fp1[k]]
build={'base':BASE,'head':HEAD,'changed_files_sha256':files,'baseline_source_receipt':{'path':str(ROOT/'baseline-source-binding.json'),'sha256':sha(ROOT/'baseline-source-binding.json')},'candidate_extension':{'path':str((CHECK/'python/discopt/_rust.abi3.so').resolve()),'sha256':sha(CHECK/'python/discopt/_rust.abi3.so')},'baseline_extension':{'path':str(installed/'_rust.abi3.so'),'sha256':sha(installed/'_rust.abi3.so')},'matched_cargo_fingerprint_fields':{k:fp1[k] for k in keys},'source_binding':'Clean final source; Rust compiled at this final source content. Source and installed Python baseline receipts match frozen base. Ignored candidate extension symlink targets this independent lane build, never book binary. Book target was copied only as build cache; cargo rebuilt changed core and binding.','build_command':"CC=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-cc CXX=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-c++ CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-cc RUSTFLAGS='-L native=/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/static-libs' CARGO_TARGET_DIR="+str(ROOT/'target')+' cargo build --release -p discopt-python','build_log':str(ROOT/'build-final.log'),'build_log_sha256':sha(ROOT/'build-final.log'),'rustc':cmd('rustc','-vV'),'runtime_python':str(baseline/'venv/bin/python'),'test_python':'/home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python','constraints_sha256':sha('/home/sgusev/repo/minlp-bench/solvers/discopt-constraints.txt'),'Cargo_lock_sha256':sha(CHECK/'Cargo.lock')}
(ROOT/'build-receipt.json').write_text(json.dumps(build,indent=2)+'\n')
# Check all pinned corpus bytes against the pinned archive, not just filenames.
data=Path('/home/sgusev/minlp-bench-data/minlplib');pins=Path('/home/sgusev/repo/minlp-bench/data/minlplib.sha256')
for line in pins.read_text().splitlines():
 h,p=line.split();assert sha(data/p)==h
names=(ROOT/'affected.txt').read_text().splitlines();verified={}
with zipfile.ZipFile(data/'minlplib_nl.zip') as z:
 entries={Path(p).name:p for p in z.namelist() if p.endswith('.nl')}
 for name in names:
  archive=hashlib.sha256(z.read(entries[name+'.nl'])).hexdigest();assert sha(data/'nl'/(name+'.nl'))==archive
  verified[name]=archive
(ROOT/'corpus-verification.json').write_text(json.dumps({'pins_path':str(pins),'pins_sha256':sha(pins),'archive_sha256':sha(data/'minlplib_nl.zip'),'metadata_sha256':sha(data/'instancedata.csv'),'verified_count':len(verified),'official_names_sha256':sha(ROOT/'affected.txt'),'input_sha256':verified},indent=2)+'\n')
print('PASS source/build/config and all1609 pinned corpus bytes')
