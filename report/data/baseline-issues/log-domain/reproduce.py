from pathlib import Path
import json,os,re,subprocess
p=Path('/home/sgusev/work/minlp-campaign/baseline-issues/log-domain')
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
rows=[]
for mode,baseline in [('debug','/home/sgusev/build-scip/fix-244-245/debug/bin/scip'),('release','/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')]:
 for arm,exe in [('baseline',baseline),('fixed',str(p/('build-'+mode)/'scip'))]:
  for heuristic in ['default','no-trivial']:
   cmd=[exe,'-c','read '+str(p/'endpoint-domain.cip')]
   if heuristic=='no-trivial':cmd+=['-c','set heuristics trivial freq -1']
   cmd+=['-c','set limits time 30','-c','optimize','-c','display solution','-c','quit']
   r=subprocess.run(cmd,capture_output=True,text=True,env=env,timeout=45)
   log=r.stdout+r.stderr;path=p/(mode+'-'+arm+'-'+heuristic+'.log');path.write_text(log)
   match=lambda key:next((s.split(':',1)[1].strip() for s in log.splitlines() if s.startswith(key)),None)
   row={'mode':mode,'arm':arm,'heuristic':heuristic,'command':cmd,'returncode':r.returncode,'status':match('SCIP Status'),'primal':match('Primal Bound'),'dual':match('Dual Bound'),'log':str(path)}
   rows.append(row);print(row,flush=True)
(p/'reproduction.json').write_text(json.dumps(rows,indent=2)+'\n')
assert all(r['returncode']==0 for r in rows)
assert all('optimal' in r['status'] and abs(float(r['primal'].split()[0]))<1e-6 for r in rows if r['arm']=='fixed')
assert all('optimal' in r['status'] and float(r['primal'].split()[0])==200 for r in rows if r['arm']=='baseline' and r['heuristic']=='default')
assert all('infeasible' in r['status'] for r in rows if r['arm']=='baseline' and r['heuristic']=='no-trivial')
