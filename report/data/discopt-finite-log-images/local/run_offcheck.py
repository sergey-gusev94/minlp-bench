import json, os, pathlib, subprocess
py='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
runner='/home/sgusev/work/minlp-campaign/finite-log/discopt/offcheck.py'
wt='/home/sgusev/worktrees/minlp-discopt-finite-log/python'
records=[]
for name in ['chance','nvs03','prob03']:
 for arm in ['base','base','off','off']:
  env=os.environ.copy()
  env.update(DISCOPT_FINITE_LOG_IMAGES='0', DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
  env.pop('PYTHONPATH',None)
  if arm=='off': env['PYTHONPATH']=wt
  p=subprocess.run([py,runner,name],env=env,text=True,capture_output=True,timeout=700,check=True)
  row=json.loads(p.stdout.splitlines()[-1]);row['arm']=arm;records.append(row)
  print(json.dumps(row),flush=True)
p=pathlib.Path('/home/sgusev/work/minlp-campaign/finite-log/discopt/offcheck.json')
p.write_text(json.dumps(records,indent=2)+'\n')
for name in ['chance','nvs03','prob03']:
 rows=[{k:v for k,v in r.items() if k!='arm'} for r in records if r['instance']==name]
 assert all(r==rows[0] for r in rows), (name,rows)
print('all four observations identical on every instance')
