from pathlib import Path
import subprocess,os,json
O=Path(__file__).parent / "candidate3-controls"
O.mkdir(exist_ok=False)
plan=[(source,case,rep) for source in ('baseline','candidate') for case in ('continuous','nvs13') for rep in (1,2)]
(O/'control-plan.json').write_text(json.dumps({'plan':plan,'time_limit':1e9,'deterministic':True,'threads':1,'max_nodes':1,'external_watchdog':90,'selection':'Published corrected control pair fixed before current outcomes; baseline repetitions first.'},indent=2)+'\n')
processes=[]
for source,case,rep in plan:
 stem=f'{source}-{case}-{rep}';cache=O/(stem+'-empty-pycache');cache.mkdir(exist_ok=False);env={k:v for k,v in os.environ.items() if not k.startswith('DISCOPT_')}
 env.update(PYTHONPYCACHEPREFIX=str(cache),DISCOPT_MILP_CONCURRENT_CROSS='0',PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
 if source=='candidate':env['PYTHONPATH']=str(O.parent/"runtime-sealed")
 else:env.pop('PYTHONPATH',None)
 argv=['/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','-B',str(O.parent/'controls.py'),str(O/(stem+'.json')),case]
 with (O/(stem+'.stdout')).open('w') as out,(O/(stem+'.stderr')).open('w') as err:
  r=subprocess.run(argv,cwd=O,env=env,stdout=out,stderr=err,timeout=90)
 processes.append({'id':stem,'argv':argv,'code':r.returncode});(O/'control-processes.json').write_text(json.dumps(processes,indent=2)+'\n')
 assert not list(cache.rglob('*'))
 print(stem,r.returncode,flush=True)
 if r.returncode:raise RuntimeError(stem)
 if source=='baseline' and rep==2:
  assert json.loads((O/f'baseline-{case}-1.json').read_text())['result']==json.loads((O/f'baseline-{case}-2.json').read_text())['result']
for case in ('continuous','nvs13'):
 rows=[json.loads((O/f'{source}-{case}-{rep}.json').read_text()) for source in ('baseline','candidate') for rep in (1,2)]
 assert all(r['result']==rows[0]['result'] and all(r['checks'].values()) for r in rows)
(O/'control-summary.json').write_text(json.dumps({'status':'PASS','observations':8,'exact_fields_equal':6,'all_actual_clocks_nonbinding':True,'speed_claim':False},indent=2)+'\n')
