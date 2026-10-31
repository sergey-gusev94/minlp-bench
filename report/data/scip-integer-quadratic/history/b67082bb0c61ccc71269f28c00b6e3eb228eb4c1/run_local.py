import subprocess,json,re,os
from pathlib import Path
out=Path(__file__).resolve().parent
baseline='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
candidate='/home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-quadratic/build/bin/scip'
head=subprocess.check_output(['git','-C','/home/sgusev/worktrees/minlp-scip-integer-quadratic','rev-parse','HEAD'],text=True).strip()
thread_options={'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1'}
environment=dict(os.environ,**thread_options)
planned='presolving/integerquadratic/enabled=TRUE'
common='lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 600\n'
(out/'on.set').write_text(planned.replace('=',' = ')+'\n'+common+'limits/nodes = 1000\n')
(out/'off.set').write_text(common+'limits/nodes = 5\n')
def solve(name,arm,repeat,enabled):
 binary=candidate if arm=='candidate' else baseline
 settings=out/('on.set' if enabled else 'off.set')
 command=[binary,'-c',f'set load {settings} read /home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl optimize display statistics quit']
 run=subprocess.run(command,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True,timeout=600,env=environment)
 (out/f'{name}-{arm}-{"on" if enabled else "off"}-{repeat}.log').write_text(run.stdout)
 record={'instance':name,'arm':arm,'repeat':repeat,'command':command,'environment':thread_options,'candidate_commit':head}
 for k,pat in [('status',r'^SCIP Status\s*:\s*(.+)'),('objective',r'^Primal Bound\s*:\s*(\S+)'),('bound',r'^Dual Bound\s*:\s*(\S+)'),('nodes',r'^Solving Nodes\s*:\s*(\S+)')]:
  match=re.search(pat,run.stdout,re.M)
  if match is None:raise RuntimeError(f'missing {k} in {name}')
  record[k]=match.group(1).strip()
 lprows=[];inside=False
 for line in run.stdout.splitlines():
  if line.startswith('LP                 :'):inside=True;continue
  if inside:
   if not line.startswith('  '):break
   match=re.match(r'\s+(.+?)\s+:\s+\S+\s+(\d+)\s+(\d+)',line)
   if match:lprows.append([match.group(1),int(match.group(2)),int(match.group(3))])
 record['lp_counts']=lprows
 record['activated']='integerquadratic: exact optimum certified' in run.stdout
 return record
activation=[solve(name,'candidate',0,True) for name in ['nvs18','nvs23','nvs24']]
assert all(r['activated'] and r['nodes']=='0' and 'optimal' in r['status'] for r in activation)
(out/'activation.json').write_text(json.dumps(activation,indent=2)+'\n')
names=['nvs03','nvs15','nvs18','nvs23','nvs24']
records=[solve(name,arm,repeat,False) for name in names for arm in ['base','candidate'] for repeat in range(2)]
keys=['status','objective','bound','nodes','lp_counts']
checks=[]
for name in names:
 rows=[r for r in records if r['instance']==name]
 checks.append({'instance':name,'identical':all(all(r[k]==rows[0][k] for k in keys) for r in rows)})
assert all(r['identical'] for r in checks)
(out/'offcheck.json').write_text(json.dumps({'candidate_commit':head,'environment':thread_options,'records':records,'checks':checks},indent=2)+'\n')
print(json.dumps({'commit':head,'activation':[r['instance'] for r in activation],'offcheck':checks},indent=2))
