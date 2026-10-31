from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).resolve().parent;L=Path('/home/sgusev/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/libm-0.2.16')
for n in ['compile.stdout','compile.stderr','observer-build.json']:(D/n).rename(D/'history'/('first-'+n))
commands=[['rustc','--edition=2021','--crate-name','libm','--crate-type','rlib','-C','opt-level=2',str(L/'src/lib.rs'),'-o',str(D/'liblibm.rlib')],['rustc','--edition=2021','-C','opt-level=2','--extern','libm='+str(D/'liblibm.rlib'),str(D/'observer/main.rs'),'-o',str(D/'native-observer')]]
r=[]
for i,cmd in enumerate(commands):
 with (D/f'compile-{i}.stdout').open('wb') as out,(D/f'compile-{i}.stderr').open('wb') as err:code=subprocess.run(cmd,cwd=D,stdout=out,stderr=err).returncode
 r.append(dict(command=cmd,returncode=code));assert code==0
files=[dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(L.rglob('*')) if p.is_file()]
record=json.loads((D/'history/first-observer-build.json').read_text());record.update(commands=r,libm_sources=files,libm_config='rustc direct rlib, no feature cfg enabled, build script not executed; erf code unreachable on admitted captured model',binary_sha256=hashlib.sha256((D/'native-observer').read_bytes()).hexdigest(),libm_rlib_sha256=hashlib.sha256((D/'liblibm.rlib').read_bytes()).hexdigest(),returncode=0)
(D/'observer-build.json').write_text(json.dumps(record,indent=2)+'\n')
# Host dynamic dependencies are read without running the diagnostic.
with (D/'observer-elf.txt').open('wb') as f:subprocess.run(['readelf','-a',str(D/'native-observer')],stdout=f,check=True)
print('built six-unit observer and offline libm in fresh output')
