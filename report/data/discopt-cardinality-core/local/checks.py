"""Fresh-process exact-option activation and deterministic off equivalence."""
import json,os,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
source='/home/sgusev/worktrees/minlp-discopt-cardinality-core/python'
env={k:v for k,v in os.environ.items() if not k.startswith('DISCOPT_') and k!='PYTHONPATH'}
env.update(DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',RAYON_NUM_THREADS='1')
records={'activation':{},'offcheck':{}}
for name in ('core20','core32','core50'):
 local=env|{'PYTHONPATH':source,'DISCOPT_CARDINALITY_CORE':'1'}
 stem=name+'.on'
 with (root/(stem+'.log')).open('w') as log:
  subprocess.run([python,str(root/'worker.py'),name,str(root/(stem+'.json')),'--on'],env=local,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=120)
 records['activation'][name]=json.loads((root/(stem+'.json')).read_text())
 print(stem,records['activation'][name]['objective'],flush=True)
for name in ('nvs03','nvs06','cardqp_iqp'):
 values=[]
 for arm in ('base','cand'):
  for repetition in (1,2):
   local=env|{'DISCOPT_CARDINALITY_CORE':'0'}
   if arm=='cand':local['PYTHONPATH']=source
   stem=f'{name}.{arm}.off.{repetition}'
   with (root/(stem+'.log')).open('w') as log:
    subprocess.run([python,str(root/'worker.py'),name,str(root/(stem+'.json'))],env=local,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=300)
   item=json.loads((root/(stem+'.json')).read_text());values.append(item)
   print(stem,tuple(item[k] for k in ('status','objective','bound','nodes')),flush=True)
 reference=tuple(values[0][k] for k in ('status','objective','bound','nodes'))
 assert all(tuple(item[k] for k in ('status','objective','bound','nodes'))==reference for item in values),(name,values)
 records['offcheck'][name]=values
(root/'local-results.json').write_text(json.dumps(records,indent=2)+'\n')
print('all activation and numerical off contracts passed',flush=True)
