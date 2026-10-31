from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).resolve().parent;p=D/'observer/main.rs';(D/'history/observer-main-first.rs').write_bytes(p.read_bytes());(D/'native-observer').rename(D/'history/native-observer-first');(D/'observer-build.json').rename(D/'history/observer-build-first-success.json')
s=p.read_text().replace(' let model=input::captured_model();',' std::fs::write(std::path::Path::new(&std::env::var("DIAG_FOLDER").unwrap()).join("maps"),std::fs::read("/proc/self/maps").unwrap()).unwrap();\n let model=input::captured_model();');p.write_text(s)
cmd=['rustc','--edition=2021','-C','opt-level=2','--extern','libm='+str(D/'liblibm.rlib'),str(p),'-o',str(D/'native-observer')]
with (D/'compile-runtime.stdout').open('wb') as out,(D/'compile-runtime.stderr').open('wb') as err:code=subprocess.run(cmd,stdout=out,stderr=err).returncode
assert code==0
r=json.loads((D/'history/observer-build-first-success.json').read_text());r.update(final_command=cmd,final_main_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),binary_sha256=hashlib.sha256((D/'native-observer').read_bytes()).hexdigest(),reason_for_second_observer='Bind actual mapped runtime dependencies; first observer did not capture maps. Same input, collector and inference unchanged.')
(D/'observer-build.json').write_text(json.dumps(r,indent=2)+'\n')
