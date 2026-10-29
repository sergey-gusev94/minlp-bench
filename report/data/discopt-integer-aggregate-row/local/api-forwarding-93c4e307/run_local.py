"""Protocol activation/off-check runner; does not compare local solve times."""
from pathlib import Path
import json,os,subprocess
ROOT=Path(__file__).resolve().parent
PY='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
BRANCH='/home/sgusev/worktrees/minlp-discopt-integer-aggregate-row/python'
LIB=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
TARGET=Path('/home/sgusev/work/minlp-campaign/integer-aggregate-row/scip/targets')
runner='''from discopt.modeling import from_nl
import json,sys
m=from_nl(sys.argv[1]);rows=tuple(m._constraints)
r=m.solve(time_limit=1000,threads=1,deterministic=True,max_nodes=int(sys.argv[2]))
assert len(m._constraints)==len(rows) and all(a is b for a,b in zip(m._constraints,rows))
print("RECORD "+json.dumps({"status":r.status,"objective":r.objective,"bound":r.bound,"nodes":r.node_count,"stats":{k:v for k,v in (r.solver_stats or {}).items() if k.startswith("integer_aggregate_row/")}}))
'''
(ROOT/'worker.py').write_text(runner)
def run(path,label,feature,nodes,baseline=False):
 env=dict(os.environ);env.update(DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',DISCOPT_INTEGER_AGGREGATE_ROW=str(feature))
 env.pop('PYTHONPATH',None)
 if baseline:cmd=[PY,'-I',str(ROOT/'worker.py'),str(path),str(nodes)]
 else:
  env['PYTHONPATH']=BRANCH
  cmd=[PY,str(ROOT/'worker.py'),str(path),str(nodes)]
 cp=subprocess.run(cmd,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180)
 (ROOT/(label+'.log')).write_text(cp.stdout)
 if cp.returncode:raise RuntimeError((label,cp.returncode,cp.stdout[-2000:]))
 lines=[line.removeprefix('RECORD ') for line in cp.stdout.splitlines() if line.startswith('RECORD ')]
 result=json.loads(lines[-1]);result['command']=cmd;return result
out={'candidate':'93c4e3070c02f75ccd2cb9a5f4b3563e9b8629b5','cand_opts':'DISCOPT_INTEGER_AGGREGATE_ROW=1','settings':{'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1000,'DISCOPT_MILP_CONCURRENT_CROSS':'0'},'offcheck':{},'activation':{}}
for name in ['nvs04','gear','autocorr_bern20-03','nvs09']:
 results={label:run(LIB/(name+'.nl'),'off-'+name+'-'+label,0,1,base) for label,base in [('base1',True),('base2',True),('candidate1',False),('candidate2',False)]}
 comparable=[{k:r[k] for k in ['status','objective','bound','nodes']} for r in results.values()]
 assert all(row==comparable[0] for row in comparable),(name,comparable)
 out['offcheck'][name]=results
refs=json.loads((TARGET/'references.json').read_text())
for name,reference in refs.items():
 r=run(TARGET/(name+'.nl'),'on-'+name,1,100000)
 assert r['stats'].get('integer_aggregate_row/cuts')==1,(name,r)
 assert r['status']=='optimal' and abs(r['objective']-reference['expected_objective'])<1e-6,(name,r)
 out['activation'][name]=r
(ROOT/'local-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
