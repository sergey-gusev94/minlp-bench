from pathlib import Path
import json,re,subprocess,os
OUT=Path('/home/sgusev/work/minlp-campaign/scip-boolean/ownership-review/qualification')
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
BIN={'base':'/home/sgusev/build-scip/fix-244-245/release/build/bin/scip','cand':'/home/sgusev/work/minlp-campaign/scip-boolean/build/bin/scip'}
CAND_OPTS='presolving/booleanlowreach/enabled=TRUE'
THREAD_ENV={'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1'}
def solve(arm,name,enabled,repeat):
 params={'lp/threads':'1','parallel/maxnthreads':'1','limits/nodes':'50','limits/time':'3600'}
 if enabled:
  params.update(token.split('=',1) for token in CAND_OPTS.split())
 stem=f'{name}.{arm}.{"on" if enabled else "off"}.{repeat}'
 settings=OUT/(stem+'.set');settings.write_text(''.join(f'{k} = {v}\n' for k,v in params.items()))
 command=[BIN[arm],'-s',str(settings),'-c',f'read {NL/(name+".nl")}','-c','optimize','-c','display statistics','-c','quit']
 p=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=300,env={**os.environ,**THREAD_ENV})
 log=p.stdout;(OUT/(stem+'.log')).write_text(log)
 if p.returncode or '[paramset.c:' in log or 'unknown parameter' in log:raise RuntimeError(stem+' solve error')
 def match(pattern):
  m=re.search(pattern,log,re.M)
  if not m:raise RuntimeError(stem+' missing '+pattern)
  return m.group(1).strip()
 status=match(r'^SCIP Status\s*:\s*(.+)$')
 primal=match(r'^Primal Bound\s*:\s*(\S+)')
 dual=match(r'^Dual Bound\s*:\s*(\S+)')
 nodes=match(r'^Solving Nodes\s*:\s*(\d+)')
 # The LP table's total line records total simplex iterations in column 3.
 lpblock=log[log.index('LP                 :'):]
 totaliters=0
 for line in lpblock.splitlines()[1:]:
  if not line.startswith('  '):break
  m=re.match(r'  (?:primal LP|dual LP|lex dual LP|barrier LP|diving/probing LP)\s*:\s*\S+\s+\S+\s+(\d+)',line)
  if m:totaliters+=int(m.group(1))
 result={'status':status,'objective':primal,'bound':dual,'nodes':int(nodes),'lp_iterations':totaliters,'activated':'booleanlowreach: exact objective' in log,'command':command,'log':str(OUT/(stem+'.log'))}
 return result
results={'environment':THREAD_ENV,'cand_opts':CAND_OPTS,'activation':{},'offcheck':{}}
for name in ['autocorr_bern20-05','autocorr_bern25-06','autocorr_bern30-08']:
 r=solve('cand',name,True,1)
 assert r['activated'] and 'optimal solution found' in r['status'],r
 results['activation'][name]=r
for name in ['nvs03','nvs06','autocorr_bern20-03','autocorr_bern25-06']:
 rows=[solve(arm,name,False,i) for arm in ['base','cand'] for i in [1,2]]
 fields=['status','objective','bound','nodes','lp_iterations']
 assert len({tuple(r[k] for k in fields) for r in rows})==1,(name,rows)
 assert not any(r['activated'] for r in rows)
 results['offcheck'][name]=rows
(OUT/'local-results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
