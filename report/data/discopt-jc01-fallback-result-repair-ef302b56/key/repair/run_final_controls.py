import datetime,json,os,subprocess,time
from pathlib import Path
O=Path(__file__).parent;C=O/'controls-final';C.mkdir()
plan=[(source,mode,case,repeat) for source,mode in [('baseline','default'),('candidate','default'),('candidate','zero')] for case in ('continuous','nvs13') for repeat in (1,2)]
(C/'plan.json').write_text(json.dumps({'observations':plan,'qualification_grant':1e9,'deterministic':True,'threads':1,'max_nodes':1,'crossover':0,'scope':'Predeclared historical pair; baseline repetitions first; no speed comparison; workaround only, no clock repair.'},indent=2)+'\n')
receipts=[]
for source,mode,case,repeat in plan:
 stem=f'{source}-{mode}-{case}-{repeat}';cache=C/(stem+'-empty-cache');cache.mkdir()
 env={k:v for k,v in os.environ.items() if not k.startswith(('DISCOPT_','PYTHONPATH'))};env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONPYCACHEPREFIX=str(cache),DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
 if source=='candidate':env['PYTHONPATH']=str(O/'runtime-final')
 if mode=='zero':env['DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE']='0'
 argv=['/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','-B',str(O/'control_observation.py'),str(C/(stem+'.json')),case]
 record={'id':stem,'argv':argv,'started':datetime.datetime.now(datetime.timezone.utc).isoformat(),'env':{k:v for k,v in env.items() if k.startswith(('PYTHON','DISCOPT_'))}};t=time.perf_counter()
 with (C/(stem+'.stdout')).open('x') as out,(C/(stem+'.stderr')).open('x') as err:r=subprocess.run(argv,env=env,cwd=C,stdout=out,stderr=err,timeout=90)
 record.update(code=r.returncode,wall=time.perf_counter()-t);receipts.append(record);(C/'processes.json').write_text(json.dumps(receipts,indent=2)+'\n');assert not r.returncode,stem;assert not list(cache.rglob('*'));print(stem,flush=True)
for case in ('continuous','nvs13'):
 rows=[json.loads((C/f'{s}-{m}-{case}-{r}.json').read_text()) for s,m in [('baseline','default'),('candidate','default'),('candidate','zero')] for r in (1,2)]
 assert all(row['fields']==rows[0]['fields'] and all(row['checks'].values()) for row in rows)
(C/'summary.json').write_text(json.dumps({'status':'PASS','observations':12,'fields_equal':6,'all_actual_clocks_nonbinding':True,'speed_claim':False},indent=2)+'\n')
