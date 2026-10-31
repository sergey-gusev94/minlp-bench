import concurrent.futures,json,os,pathlib,subprocess
out=pathlib.Path(__file__).parent
python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
feature='/home/sgusev/worktrees/minlp-discopt-potts/python'
base_env={k:v for k,v in os.environ.items() if not k.startswith('DISCOPT_')}
base_env.update(DISCOPT_POTTS_ELIMINATION='0',DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
def check(name):
 records=[]
 for arm in ['base','candidate']:
  for repeat in [1,2]:
   path=out/f'{arm}-{name}-{repeat}.json'
   env=dict(base_env)
   args=[python]
   if arm=='base':args+=['-I']
   else:env['PYTHONPATH']=feature
   args +=[str(out/'solve_check.py'),name,str(path)]
   run=subprocess.run(args,env=env,cwd=out,text=True,capture_output=True,check=True)
   (out/f'{arm}-{name}-{repeat}.log').write_text(run.stdout+run.stderr)
   records.append(json.loads(path.read_text()))
 keys=('status','objective','bound','nodes')
 signatures=[tuple(record[k] for k in keys) for record in records]
 return {'instance':name,'identical':len(set(signatures))==1,'signatures':signatures}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 checks=list(pool.map(check,['nvs03','nvs09','graphpart_2pm-0044-0044']))
(out/'off-check.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
assert all(check['identical'] for check in checks)
for name in ['graphpart_2g-0044-1601','graphpart_2pm-0044-0044','graphpart_2pm-0055-0055']:
 env=dict(base_env,PYTHONPATH=feature,DISCOPT_POTTS_ELIMINATION='1')
 path=out/f'on-{name}.json'
 run=subprocess.run([python,str(out/'solve_check.py'),name,str(path)],env=env,cwd=out,text=True,capture_output=True,check=True)
 (out/f'on-{name}.log').write_text(run.stdout+run.stderr)
 record=json.loads(path.read_text())
 print(json.dumps(record))
 assert record['status']=='optimal' and record['activated']==1
