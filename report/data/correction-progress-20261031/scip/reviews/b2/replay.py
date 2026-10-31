import json,hashlib,subprocess,os,time,re,datetime
from pathlib import Path
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity'); O=P/'reviews/b2'; S=Path('/home/sgusev/repo/scip-dev'); D=O/'replay-final1'; D.mkdir()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
source=json.loads((P/'source-identity.json').read_text()); sources={str(S/n):sha(S/n) for n in source['sources']}; assert list(sources.values())==list(source['sources'].values())
q=json.loads((P/'qualification.json').read_text()); jobs=[]
for n in q['required_run_results']:
 r=P/n; bef=r.with_name(r.name.replace('-result.json','-before.json')); jobs.append((n.split('/')[0]+'-'+r.name.removesuffix('-run-result.json'),json.loads(bef.read_text())['command'],[bef]))
c=json.loads((P/'cmake-current-final2/before.json').read_text())
for n,v in c['executables'].items(): jobs.append(('cmake-'+n,[v['path'],'--jobs=1'],[P/'cmake-current-final2/before.json',P/'cmake-current-final2/compile-commands-before.json']))
env=os.environ.copy(); env.update({k:'1' for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']})
results=[]
for label,cmd,bindings in jobs:
 exe=Path(cmd[0]); related=list(exe.parent.glob(exe.name+'-*-before.json')) if not label.startswith('cmake-') else []
 if not label.startswith('cmake-'):
  stem=exe.name
  related=[exe.parent/(stem+'-'+stage+'-before.json') for stage in ['compile','link','run']]
  for b in related:
   z=json.loads(b.read_text())
   for n,h in z['inputs'].items(): assert sha(n)==h,n
 ld=subprocess.check_output(['ldd',str(exe)],text=True); paths=re.findall(r'(?:=>\s*)?(/\S+)',ld); runtime={str(Path(x).resolve()):sha(x) for x in paths if Path(x).is_file()}
 before={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':cmd,'cwd':str(D),'binary_sha256':sha(exe),'subject_sha256':sha(P/'subject-manifest.json'),'sources':sources,'build_binding_sha256':sha(P/'complete-build-binding.json'),'binding_files':{str(b):sha(b) for b in [*bindings,*related]},'runtime':runtime,'thread_caps':{k:env[k] for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']},'timeout_seconds':120}
 (D/(label+'-before.json')).write_text(json.dumps(before,indent=2)+'\n')
 start=time.monotonic()
 with (D/(label+'.log')).open('xb') as f:
  try: r=subprocess.run(cmd,cwd=D,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=120); rc=r.returncode
  except subprocess.TimeoutExpired: rc=124
  f.flush(); os.fsync(f.fileno())
 result={'label':label,'returncode':rc,'wall_seconds':time.monotonic()-start,'log_sha256':sha(D/(label+'.log')),'before_sha256':sha(D/(label+'-before.json'))};results.append(result)
 (D/'results.json').write_text(json.dumps(results,indent=2)+'\n'); print(label,rc,flush=True)
print('FINISHED',len(results),'failed',sum(r['returncode']!=0 for r in results),flush=True)
