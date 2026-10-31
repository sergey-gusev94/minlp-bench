import json, os, pathlib, re, subprocess
root=pathlib.Path('/home/sgusev/work/minlp-campaign/integer-energy/scip')
base='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
cand='/home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-energy/build/bin/scip'
nl=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
cand_opts='presolving/integerenergy/enabled=TRUE'
env=os.environ.copy()
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
 env[key]='1'
settings={'lp/threads':'1','parallel/maxnthreads':'1','limits/nodes':'10','limits/time':'600'}
(root/'off.set').write_text(''.join(f'{key} = {value}\n' for key,value in settings.items()))
on=dict(settings)
for option in cand_opts.split():
 key,value=option.split('=',1);on[key]=value
(root/'feature.set').write_text(''.join(f'{key} = {value}\n' for key,value in on.items()))

def solve(binary,name,label,enabled=False):
 cmd=[binary,'-s',str(root/('feature.set' if enabled else 'off.set')),'-c',f'read {nl/name}.nl','-c','optimize','-c','display statistics','-c','quit']
 p=subprocess.run(cmd,env=env,text=True,capture_output=True,timeout=120)
 log=p.stdout+p.stderr
 (root/f'{name}.{label}.log').write_text(log)
 assert p.returncode==0,(name,label,p.returncode)
 def field(pattern):
  found=re.search(pattern,log,re.M)
  assert found,(name,label,pattern)
  return found.group(1).strip()
 values={'status':field(r'^SCIP Status\s*:\s*(.*)$'),'objective':field(r'^Primal Bound\s*:\s*([^\s]+)'),'bound':field(r'^Dual Bound\s*:\s*([^\s]+)'),'nodes':int(field(r'^Solving Nodes\s*:\s*(\d+)'))}
 lp={}
 lpblock=log.split('LP                 :',1)[1].split('NLP relaxation',1)[0]
 for category in ('primal LP','dual LP','lex dual LP','barrier LP','resolve instable','diving/probing LP','strong branching','conflict analysis'):
  line=re.search(r'^  '+re.escape(category)+r'\s*:\s*(.*)$',lpblock,re.M)
  assert line,(name,label,category)
  lp[category]=line.group(1).split()[2]
 values['lp_iterations']=lp
 assert 'time limit' not in values['status'],values
 return {'command':cmd,'result':values,'activated':'integerenergy: exact graph-square certificate proves' in log}

evidence={'cand_opts':cand_opts,'thread_env':{key:env[key] for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')},'settings':settings,'targets':{},'off_check':{}}
for name in ('ball_mk3_10','ball_mk3_20','ball_mk3_30','ball_mk4_05','ball_mk4_10','ball_mk4_15'):
 record=solve(cand,name,'on',True)
 assert record['activated'] and record['result']['status']=='problem is solved [infeasible]',record
 evidence['targets'][name]=record
 print('target',name,'activated infeasible',flush=True)
for name in ('ball_mk3_10','ball_mk4_05','nvs01','nvs18','nvs23'):
 records=[solve(binary,name,label) for binary,label in ((base,'base1'),(base,'base2'),(cand,'off1'),(cand,'off2'))]
 results=[r['result'] for r in records]
 assert all(r==results[0] for r in results),{name:results}
 assert all(not r['activated'] for r in records),name
 evidence['off_check'][name]=records
 print('off',name,'four identical solves',flush=True)
(root/'local-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
