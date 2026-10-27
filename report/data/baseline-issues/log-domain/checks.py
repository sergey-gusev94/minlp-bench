from pathlib import Path
import json,os,subprocess
p=Path('/home/sgusev/work/minlp-campaign/baseline-issues/log-domain')
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
results=[]
for mode in ['debug','release']:
 for name in ['expr-monotonicity','cons-nonlinear-locks','cons-nonlinear-logdomain','expr-log-estimation','cons-nonlinear-logdomain-baseline']:
  exe=p/('build-'+mode)/name
  r=subprocess.run([str(exe),'--verbose'],capture_output=True,text=True,env=env,timeout=60)
  (p/(mode+'-'+name+'.log')).write_text(r.stdout+r.stderr)
  row={'mode':mode,'test':name,'returncode':r.returncode,'summary':[l for l in (r.stdout+r.stderr).splitlines() if 'Synthesis:' in l]};results.append(row);print(row,flush=True)
(p/'tests.json').write_text(json.dumps(results,indent=2)+'\n')
assert all(r['returncode']==(1 if r['test'].endswith('-baseline') else 0) for r in results)
