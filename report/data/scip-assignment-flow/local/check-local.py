from pathlib import Path
import json, os, re, subprocess
ROOT=Path('/home/sgusev/work/minlp-campaign/assignment-flow/scip')
BASE='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
CAND='/home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow/bin/scip'
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
TARGET=ROOT.parent/'discopt'
ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1',LC_ALL='C')
(ROOT/'on.set').write_text('presolving/assignmentflow/enabled = TRUE\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 100\nlimits/time = 1000\n')
(ROOT/'off.set').write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n')
def run(binary,path,settings,label):
 out=subprocess.run([binary,'-s',str(ROOT/settings),'-c',f'read {path} optimize display statistics quit'],env=ENV,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120)
 (ROOT/(path.stem+'.'+label+'.log')).write_text(out.stdout)
 assert out.returncode==0 and 'ERROR:'not in out.stdout and 'not available'not in out.stdout
 def number(label):
  m=re.search(rf'^{label}\s*:\s*([-+]?\S+)',out.stdout,re.M)
  assert m,(path,label)
  return m[1]
 r=dict(status=re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]',out.stdout,re.M)[1],objective=number('Primal Bound'),bound=number('Dual Bound'),nodes=number('Solving Nodes'))
 r['lp_iterations']=dict(re.findall(r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)\s*:\s+\S+\s+\d+\s+(\d+)',out.stdout,re.M))
 r['activated']='assignmentflow: certified variable-objective optimum'in out.stdout
 return r
activation={}
for i,value in enumerate((-15,-11,-55),1):
 path=TARGET/f'assignment-target-{i}.nl'
 r=run(CAND,path,'on.set','on')
 assert r['activated'] and r['status']=='optimal solution found' and float(r['objective'])==value and float(r['bound'])==value,(i,r,value)
 activation[path.stem]=r
 print(path.stem,r,flush=True)
off={}
for name in ('nvs01','nvs02','nvs03','nvs04','graphpart_clique-20'):
 path=NL/(name+'.nl')
 records=[run(binary,path,'off.set',f'{label}{rep}')for label,binary in [('base',BASE),('cand',CAND)]for rep in range(2)]
 assert all(r==records[0]for r in records),(name,records)
 off[name]=records
 print('off',name,records[0],flush=True)
(ROOT/'local-results.json').write_text(json.dumps(dict(activation=activation,off_check=off,thread_environment={k:ENV[k]for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS']}),indent=2)+'\n')
