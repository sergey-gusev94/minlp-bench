import json,os,pathlib,re,subprocess
root=pathlib.Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/scip')
baseline='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
candidate='/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-energy-cover/bin/scip'
minlplib=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
cand_opts='presolving/finiteenergycover/enabled=TRUE'
thread_keys=('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')
env=os.environ.copy();env.update({key:'1' for key in thread_keys})
settings={'lp/threads':'1','parallel/maxnthreads':'1','limits/nodes':'10','limits/time':'600'}
(root/'off.set').write_text(''.join(f'{k} = {v}\n' for k,v in settings.items()))
on=dict(settings)
for option in cand_opts.split():
 key,value=option.split('=',1);on[key]=value
on['limits/nodes']='100'
(root/'on.set').write_text(''.join(f'{k} = {v}\n' for k,v in on.items()))

def solve(binary,path,label,enabled=False):
 command=[binary,'-s',str(root/('on.set' if enabled else 'off.set')),'-c',f'read {path}','-c','optimize','-c','display statistics','-c','quit']
 p=subprocess.run(command,env=env,text=True,capture_output=True,timeout=120)
 log=p.stdout+p.stderr
 (root/f'{path.stem}.{label}.log').write_text(log)
 assert p.returncode==0 and 'ERROR:' not in log and 'command <' not in log,(path,label,log[-1000:])
 def field(pattern):
  match=re.search(pattern,log,re.M);assert match,(path,label,pattern);return match.group(1).strip()
 result={'status':field(r'^SCIP Status\s*:\s*(.*)$'),'objective':field(r'^Primal Bound\s*:\s*([^\s]+)'),'bound':field(r'^Dual Bound\s*:\s*([^\s]+)'),'nodes':int(field(r'^Solving Nodes\s*:\s*(\d+)'))}
 block=log.split('LP                 :',1)[1].split('NLP relaxation',1)[0]
 result['lp_iterations']={}
 for category in ('primal LP','dual LP','lex dual LP','barrier LP','resolve instable','diving/probing LP','strong branching','conflict analysis'):
  match=re.search(r'^  '+re.escape(category)+r'\s*:\s*(.*)$',block,re.M);assert match,(path,label,category)
  result['lp_iterations'][category]=match.group(1).split()[2]
 assert 'time limit' not in result['status'],result
 mechanism=re.search(r'^finiteenergycover: exact (.+) cover fixes (\d+) variables at a global optimum$',log,re.M)
 return {'command':command,'result':result,'activated':bool(mechanism),'route':mechanism.group(1) if mechanism else None,'fixed':int(mechanism.group(2)) if mechanism else 0}

evidence={'cand_opts':cand_opts,'thread_environment':{k:env[k] for k in thread_keys},'off_settings':settings,'on_settings':on,'targets':{},'off_check':{}}
references=json.loads((root/'targets/references.json').read_text())
paths=[(root/'targets'/(name+'.cip'),value) for name,value in references.items()]+[(minlplib/(name+'.nl'),0) for name in ('ball_mk2_10','ball_mk2_30')]
for path,expected in paths:
 record=solve(candidate,path,'on',True)
 assert record['activated'] and record['result']['status']=='problem is solved [optimal solution found]',record
 assert abs(float(record['result']['objective'])-expected)<1e-9,(path,record,expected)
 evidence['targets'][path.stem]=record
 print('target',path.stem,record['route'],'objective',expected,'fixed',record['fixed'],flush=True)
for name in ('ball_mk2_10','ball_mk2_30','nvs01','nvs18','nvs23'):
 path=minlplib/(name+'.nl')
 records=[solve(binary,path,label) for binary,label in ((baseline,'base1'),(baseline,'base2'),(candidate,'off1'),(candidate,'off2'))]
 assert all(r['result']==records[0]['result'] for r in records),{name:[r['result'] for r in records]}
 assert all(not r['activated'] for r in records),name
 evidence['off_check'][name]=records
 print('off',name,'four identical solves',flush=True)
(root/'local-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
