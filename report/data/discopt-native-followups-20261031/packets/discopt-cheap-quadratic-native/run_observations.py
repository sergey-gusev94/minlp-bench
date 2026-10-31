"""Metadata driver: four predeclared processes, no retries and no hidden native loop."""
import datetime,hashlib,json,os,pathlib,subprocess,time
O=pathlib.Path(__file__).resolve().parent
PY='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
plan=[('nvs13','0'),('nvs18','0'),('nvs13','1'),('nvs18','1')]
env={k:v for k,v in os.environ.items() if not k.startswith(('DISCOPT_','PYTHONPATH','JAX_','XLA_'))}
for p in ['tmp','runtime-cache']:(O/p).mkdir(exist_ok=True)
env.update({'PYTHONDONTWRITEBYTECODE':'1','PYTHONNOUSERSITE':'1','DISCOPT_MILP_CONCURRENT_CROSS':'0','DISCOPT_DETERMINISTIC':'1','DISCOPT_DISABLE_JAX_CACHE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','RAYON_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','XDG_CACHE_HOME':str(O/'runtime-cache'),'TMPDIR':str(O/'tmp')})
for i,(name,rep) in enumerate(plan,1):
 label=f'{name}-{rep}';cmd=[PY,'-B',str(O/'observe.py'),name,rep]
 with (O/'journal.jsonl').open('a') as f:
  f.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'event':'before_process_launch','label':label,'native_process_reserved':i,'ordinary_solve_reserved':i,'extra_explicit_reserved':3*i,'cmd':cmd,'timeout_s':900,'program_sha256':hashlib.sha256((O/'observe.py').read_bytes()).hexdigest()})+'\n');f.flush();os.fsync(f.fileno())
 t=time.perf_counter()
 with (O/(label+'.stdout')).open('wb') as out,(O/(label+'.stderr')).open('wb') as err:
  try:r=subprocess.run(cmd,cwd=O,env=env,stdout=out,stderr=err,timeout=900);status={'returncode':r.returncode}
  except subprocess.TimeoutExpired:status={'timeout':True}
 (O/(label+'-process.json')).write_text(json.dumps({'cmd':cmd,'wall_s':time.perf_counter()-t,**status},indent=2)+'\n')
 print(label,status,flush=True)
 if status.get('returncode')!=0: break
