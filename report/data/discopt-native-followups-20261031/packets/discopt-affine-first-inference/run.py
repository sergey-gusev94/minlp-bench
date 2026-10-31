"""New stdlib supervisor. Reserves process and solve counts before launching."""
from pathlib import Path
import sys,os,json,subprocess,time,resource,signal,hashlib
D=Path(__file__).resolve().parent;name,kind=sys.argv[1:];F=D/'raw'/name;F.mkdir(parents=True,exist_ok=False)
ledger=D/'processes.jsonl';prior=[json.loads(s) for s in ledger.read_text().splitlines()] if ledger.exists() else [];assert len(prior)<6;assert kind!='ordinary' or sum(r['kind']=='ordinary' for r in prior)<2
cmd=[str(D/'native-observer')] if kind=='observer' else ['/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','-B','-u',str(D/'observe.py'),kind]
env={k:v for k,v in os.environ.items() if not k.startswith(('PYTHON','DISCOPT_','POUNCE_'))}
env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1',DISCOPT_MILP_CONCURRENT_CROSS='0',DIAG_FOLDER=str(F),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
for k in ['HOME','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR','JAX_COMPILATION_CACHE_DIR']:
 p=F/k.lower();p.mkdir();env[k]=str(p)
rec=dict(name=name,kind=kind,number=len(prior)+1,command=cmd,program_sha256=hashlib.sha256(Path(cmd[0] if kind=='observer' else D/'observe.py').read_bytes()).hexdigest(),status='reserved_before_launch',watchdog_seconds=120,start_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
with ledger.open('a') as f:f.write(json.dumps(rec)+'\n');f.flush();os.fsync(f.fileno())
if kind=='observer':
 calls=D/'calls.jsonl';n=len(calls.read_text().splitlines()) if calls.exists() else 0;assert n<16
 with calls.open('a') as f:f.write(json.dumps(dict(number=n+1,process=name,label='observer_propagate_implied_bounds',status='attempt_before_call'))+'\n');f.flush();os.fsync(f.fileno())
rec['environment']={k:v for k,v in env.items() if k in ['HOME','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR','JAX_COMPILATION_CACHE_DIR','DIAG_FOLDER','DISCOPT_MILP_CONCURRENT_CROSS','PYTHONDONTWRITEBYTECODE','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']}
start=time.monotonic();cpu=resource.getrusage(resource.RUSAGE_CHILDREN)
with (F/'stdout').open('wb',buffering=0) as out,(F/'stderr').open('wb',buffering=0) as err:
 p=subprocess.Popen(cmd,cwd=F,env=env,stdout=out,stderr=err,start_new_session=True);rec['pid']=p.pid
 try:rec.update(returncode=p.wait(timeout=120),status='exited')
 except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait();rec.update(returncode=p.returncode,status='watchdog_killed')
 os.fsync(out.fileno());os.fsync(err.fileno())
after=resource.getrusage(resource.RUSAGE_CHILDREN);rec.update(wall_seconds=time.monotonic()-start,user_seconds=after.ru_utime-cpu.ru_utime,system_seconds=after.ru_stime-cpu.ru_stime,maxrss_kib=after.ru_maxrss)
(F/'process.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec))
