import os,subprocess,json,pathlib,hashlib
ROOT=pathlib.Path(__file__).parent
PY='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
CHECK='/home/sgusev/repo/discopt-dev';env0=dict(os.environ)
for k in list(env0):
 if k.startswith('DISCOPT_') or k=='PYTHONPATH':env0.pop(k)
env0['DISCOPT_MILP_CONCURRENT_CROSS']='0';env0['PYTHONDONTWRITEBYTECODE']='1'
(ROOT/'checks').mkdir(exist_ok=True)
for mode,names in [('activation',['nvs13','nvs18','st_iqpbk1']),('baseline',['nvs13','nvs03','nvs04','gear']),('candidate-off',['nvs13','nvs03','nvs04','gear'])]:
 for name in names:
  for rep in range(1 if mode=='activation' else 2):
   env=dict(env0)
   if mode!='baseline':env['PYTHONPATH']=CHECK+'/python'
   if mode=='activation':env['DISCOPT_BOOK_CUTS']='1'
   dest=ROOT/'checks'/f'{mode}-{name}-{rep}.json'
   with dest.with_suffix('.log').open('w') as log:
    command=[PY,'-B',str(ROOT/'check_one.py'),name,str(dest)]
    subprocess.run(command,env=env,cwd=CHECK,stdout=log,stderr=subprocess.STDOUT,timeout=660,check=True)
   rec=json.loads(dest.read_text());print(mode,name,rep,rec.get('outcome',rec.get('error')),flush=True)
keys=('status','objective','bound','node_count')
summary={}
for name in ['nvs13','nvs03','nvs04','gear']:
 rr=[json.loads((ROOT/'checks'/f'{mode}-{name}-{rep}.json').read_text()) for mode in ['baseline','candidate-off'] for rep in range(2)]
 vals=[tuple(r.get('outcome',{}).get(k) for k in keys) for r in rr]
 summary[name]={'values':vals,'identical':len(set(vals))==1,'no_feature_import':all(not r.get('feature_imported',True) for r in rr),'errors':[r.get('error') for r in rr if 'error' in r]}
(ROOT/'off-summary.json').write_text(json.dumps(summary,indent=2));assert all(r['identical'] and r['no_feature_import'] and not r['errors'] for r in summary.values())
