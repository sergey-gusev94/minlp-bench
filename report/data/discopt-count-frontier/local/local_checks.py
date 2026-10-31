"""Exact-switch activation and repeated deterministic off comparisons."""
from pathlib import Path
import json,os,subprocess
ROOT=Path('/home/sgusev/work/minlp-campaign/count-frontier/discopt')
BASE='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
WORK='/home/sgusev/worktrees/minlp-discopt-count-frontier/python'
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
CASES=[('nvs03',NL/'nvs03.nl',10),('nvs06',NL/'nvs06.nl',10),('path64-count32-epigraph',ROOT/'path64-count32-epigraph.nl',0),('path64-signedfields-epigraph',ROOT/'path64-signedfields-epigraph.nl',0)]
COMMON=dict(DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
records=[]
for name,path,nodes in CASES:
 for mode in ['base1','base2','off1','off2','on']:
  env={**os.environ,**COMMON,'DISCOPT_COUNT_FRONTIER':'1' if mode=='on' else '0'}
  args=[BASE]
  if mode.startswith('base'):
   env.pop('PYTHONPATH',None);args+=['-I']
  else:env['PYTHONPATH']=WORK
  command=args+[str(ROOT/'probe_real.py'),str(path),str(nodes)]
  p=subprocess.run(command,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=240)
  log=ROOT/f'{name}.{mode}.log';log.write_text(p.stdout)
  if p.returncode:raise RuntimeError((command,p.returncode,p.stdout))
  record=json.loads(next(line[7:] for line in p.stdout.splitlines() if line.startswith('RECORD=')))
  record.update(instance=name,arm=mode,command=command,log=str(log))
  records.append(record);print(name,mode,record['status'],record['objective'],record['bound'],record['nodes'],flush=True)
 for row in records:
  if row['instance']==name and row['arm']!='on':assert not row['stats'].get('count_frontier/activated',0)
 group=[r for r in records if r['instance']==name and r['arm']!='on']
 assert len({tuple(r[k] for k in ['status','objective','bound','nodes']) for r in group})==1,group
 if name.startswith('path'):
  on=next(r for r in records if r['instance']==name and r['arm']=='on')
  assert on['stats'].get('count_frontier/activated')==1 and on['status']=='optimal' and on['nodes']==0 and on['point_ok']
  assert on['objective']==on['bound']==(139 if 'signedfields' in name else 64)
(ROOT/'local-results.json').write_text(json.dumps({'baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','cand_opts':'DISCOPT_COUNT_FRONTIER=1','environment':COMMON,'records':records},indent=2)+'\n')
print('PASS: exact switch activation and4cases ×4off repeats; no timing claims.')
