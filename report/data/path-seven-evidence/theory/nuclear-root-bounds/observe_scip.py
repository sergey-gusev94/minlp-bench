"""Bounded read-only AB5 original/presolved model observer. No feature or added row/bound."""
from pathlib import Path
import hashlib,json,subprocess,os,time
P=Path(__file__).resolve().parent
receipt=json.loads((P/'baseline/scip/snapshot-receipt.json').read_text())
binary=Path(receipt['modes']['release']['baseline_binary'])
actual=hashlib.sha256(binary.read_bytes()).hexdigest();assert actual==receipt['modes']['release']['baseline_binary_sha256']
assert receipt['core_source']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
out=P/'scip-observations';out.mkdir(exist_ok=True)
settings=out/'observer.set';settings.write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 5\n')
env={k:os.environ[k] for k in ['HOME','USER','LANG','PATH'] if k in os.environ}
env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',LD_LIBRARY_PATH='/home/sgusev/minlp-bench-data/conda/scip-deps/lib')
records=[]
for name in ['nuclearva','nuclear14a','nuclear14b','nuclear104']:
 cmd=[str(binary),'-s',str(settings),'-c',f'read {P}/inputs/nl/{name}.nl','-c',f'write problem {out}/{name}-original.cip','-c','presolve','-c',f'write transproblem {out}/{name}-presolved.cip','-c','display statistics','-c','quit']
 t=time.monotonic()
 with (out/(name+'.log')).open('w') as f:
  try:r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,env=env,cwd=P,timeout=20);rc=r.returncode;timeout=False
  except subprocess.TimeoutExpired:rc=None;timeout=True
 records.append(dict(name=name,command=cmd,returncode=rc,external_timeout=timeout,observer_wall_seconds=time.monotonic()-t,default_presolve_settings_except_thread_and_5sec_limit=True,solve_run=False))
 (P/'scip-observer.json').write_text(json.dumps(dict(binary=str(binary),binary_sha256=actual,source=receipt['core_source'],settings_sha256=hashlib.sha256(settings.read_bytes()).hexdigest(),environment=env,records=records),indent=2)+'\n')
 print(name,rc,'timeout',timeout,flush=True)
