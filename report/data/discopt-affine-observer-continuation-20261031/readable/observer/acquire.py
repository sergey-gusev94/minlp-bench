"""New quota owner. Each acquisition is reserved durably before subprocess creation."""
import json,os,pathlib,subprocess,sys,hashlib,time,datetime
B=pathlib.Path(__file__).resolve().parent
PY='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def event(**kw):
 with (B/'journal.jsonl').open('a') as f:f.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),**kw})+'\n');f.flush();os.fsync(f.fileno())
label,artifact,mode=sys.argv[1:]
ledger=B/'budget.json';x=json.loads(ledger.read_text()) if ledger.exists() else {'processes':0,'solves':0,'extra':0,'limits':{'processes':12,'solves':8,'extra':32}}
charge={'processes':1,'solves':0 if mode=='test' else 1,'extra':1 if mode=='test' else (4 if mode=='probe' else 3)}
for k,v in charge.items():x[k]+=v;assert x[k]<=x['limits'][k],x
ledger.write_text(json.dumps(x,indent=2)+'\n')
assert not (B/(label+'.stdout')).exists(),label
cmd=([artifact,'--exact','bnb::diagnostic_root::tests::diagnostic_contracts','--nocapture'] if mode=='test' else [PY,'-B',str(B/'observe.py'),label,artifact,mode])
env={k:v for k,v in os.environ.items() if not k.startswith(('DISCOPT_','PYTHONPATH','JAX_','XLA_'))}
for p in ('tmp','runtime-cache'):(B/p).mkdir(exist_ok=True)
env.update({'PYTHONDONTWRITEBYTECODE':'1','PYTHONNOUSERSITE':'1','DISCOPT_MILP_CONCURRENT_CROSS':'0','DISCOPT_DETERMINISTIC':'1','DISCOPT_DISABLE_JAX_CACHE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','RAYON_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','XDG_CACHE_HOME':str(B/'runtime-cache'),'TMPDIR':str(B/'tmp')})
event(event='reserve_before_launch',label=label,cmd=cmd,charge=charge,cumulative=x,artifact=ref(artifact),program=ref(B/'observe.py'),build_receipt=ref(B/('test-build-receipt.json' if mode=='test' else ('reference-build-receipt.json' if 'build-reference' in artifact else 'observer-build-receipt.json'))),source={str(p.relative_to(B/'source')):ref(p) for p in (B/'source').rglob('*') if p.is_file()},env={k:v for k,v in env.items() if k.startswith(('DISCOPT','OMP','OPENBLAS','MKL','RAYON','NUMEXPR','XDG','TMP','PYTHON'))},timeout_s=900)
t=time.perf_counter()
with (B/(label+'.stdout')).open('wb') as out,(B/(label+'.stderr')).open('wb') as err:
 try:r=subprocess.run(cmd,cwd=B,env=env,stdout=out,stderr=err,timeout=900);status={'returncode':r.returncode}
 except subprocess.TimeoutExpired:status={'timeout':True}
(B/(label+'-process.json')).write_text(json.dumps({'cmd':cmd,'wall_s':time.perf_counter()-t,**status},indent=2)+'\n')
event(event='process_finished',label=label,**status);print(label,status,flush=True)
if status.get('returncode')!=0:sys.exit(1)
