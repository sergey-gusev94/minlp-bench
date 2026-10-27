from pathlib import Path
import importlib.util, json, math, os, re, subprocess
root=Path('/home/sgusev/work/minlp-campaign/finite-log/scip')
spec=importlib.util.spec_from_file_location('bench','/home/sgusev/repo/minlp-bench/bench.py');bench=importlib.util.module_from_spec(spec);spec.loader.exec_module(bench)
base='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
cand=str(root/'build/scip');nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
# Same K=V option parsing and settings serialization used for the decision run.
cand_opts='presolving/finitelog/enabled=TRUE'
opts=dict(item.split('=',1) for item in cand_opts.split())
common={'lp/threads':1,'parallel/maxnthreads':1,'limits/nodes':20,'limits/time':300}
records=[]
for name in ['nvs09','nvs18','nvs24','alan']:
 for arm,binary in [('base',base),('cand',cand)]:
  for repeat in [1,2]:
   work=root/'off'/f'{name}-{arm}-{repeat}';work.mkdir(parents=True,exist_ok=True)
   settings=work/'scip.set';settings.write_text(''.join(f'{k} = {v}\n' for k,v in common.items()))
   result=subprocess.run([binary,'-s',str(settings),'-c',f'read {nl/name}.nl','-c','optimize','-c','display statistics','-c','quit'],cwd=work,capture_output=True,text=True,timeout=60,env=bench.clean_env({'LD_LIBRARY_PATH':'/home/sgusev/minlp-bench-data/conda/scip-deps/lib','BLIS_NUM_THREADS':'1'}))
   output=result.stdout+result.stderr;(work/'out.txt').write_text(output)
   rec=bench.parse_scip(output)
   # The LP total reports primal, dual, barrier, strong-branching etc separately;
   # preserve all integer iteration/count columns, omitting clock seconds.
   lp=[]
   for line in output.splitlines():
    if re.match(r'\s+(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|strong branching|strongbranching)\s*:',line):
     fields=line.split(':',1)[1].split();lp.append((line.split(':',1)[0].strip(),fields[1:3]))
   rec.update(name=name,arm=arm,repeat=repeat,lp=lp,rc=result.returncode)
   records.append(rec)
 for key in ['status','objective','bound','nodes','lp']:
  vals=[r[key] for r in records if r['name']==name]
  if not all(v==vals[0] for v in vals): raise AssertionError((name,key,vals))
for name,path in [('nvs09-refusal',nl/'nvs09.nl'),('synthetic',root/'target-positive.cip'),('synthetic-negative-weights',root/'target-negative-weights.cip')]:
 work=root/'on'/name;work.mkdir(parents=True,exist_ok=True)
 settings=work/'scip.set';settings.write_text(''.join(f'{k} = {v}\n' for k,v in {**common,**opts}.items()))
 result=subprocess.run([cand,'-s',str(settings),'-c',f'read {path}','-c','optimize','-c','display statistics','-c','quit'],cwd=work,capture_output=True,text=True,timeout=60,env=bench.clean_env({'LD_LIBRARY_PATH':'/home/sgusev/minlp-bench-data/conda/scip-deps/lib','BLIS_NUM_THREADS':'1'}))
 output=result.stdout+result.stderr;(work/'out.txt').write_text(output)
 rec=bench.parse_scip(output);rec.update(name=name,arm='on',activated='finite log images: added' in output,rc=result.returncode);records.append(rec)
 if rec['activated'] != (name != 'nvs09-refusal'):raise AssertionError(('activation contract',name))
 if name != 'nvs09-refusal':
  expected=3-3*math.log(10) if name=='synthetic' else 0
  if rec['status']!='optimal' or abs(rec['objective']-expected)>1e-6:raise AssertionError(('target correctness',rec,expected))
(root/'local-results.json').write_text(json.dumps({'cand_opts':cand_opts,'records':records},indent=2)+'\n')
print('Four repeated baseline/feature-off comparisons identical; two synthetic targets activate; nvs09 outside grammar refuses.')
