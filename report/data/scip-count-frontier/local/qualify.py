"""Exact-option target activation and deterministic repeated feature-off qualification."""
from pathlib import Path
import json,os,re,subprocess
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'qualification';OUT.mkdir(exist_ok=True)
CUSTOM=ROOT.parent/'discopt'
LIB=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
BIN={'base':'/home/sgusev/build-scip/fix-244-245/release/build/bin/scip','cand':str(ROOT/'build/bin/scip')}
OPTS='presolving/countfrontier/enabled=TRUE'
ENV={key:'1' for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS']}
def run(arm,name,on,repeat,custom=False):
 settings={'lp/threads':'1','parallel/maxnthreads':'1','limits/nodes':'1','limits/time':'3600'}
 if on:settings.update(piece.split('=',1) for piece in OPTS.split())
 stem=f'{name}.{arm}.{"on" if on else "off"}.{repeat}'
 sp=OUT/(stem+'.set');sp.write_text(''.join(f'{k} = {v}\n' for k,v in settings.items()))
 path=(CUSTOM if custom else LIB)/(name+'.nl')
 command=[BIN[arm],'-s',str(sp),'-c',f'read {path}','-c','optimize','-c','display statistics','-c','quit']
 process=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env={**os.environ,**ENV},timeout=120)
 log=process.stdout; lp=OUT/(stem+'.log');lp.write_text(log)
 assert process.returncode==0 and 'unknown parameter' not in log and 'ERROR' not in log,(stem,log)
 def match(pattern):
  result=re.search(pattern,log,re.M)
  assert result,(stem,pattern)
  return result.group(1).strip()
 table={}
 for i,line in enumerate(log[log.index('LP                 :'):].splitlines()):
  if not i:continue
  if not line.startswith('  '):break
  result=re.match(r'\s+(.+?)\s*:\s*\S+\s+(\d+)\s+(\d+)',line)
  assert result,(stem,line)
  table[result[1].strip()]={'calls':int(result[2]),'iterations':int(result[3])}
 return {'status':match(r'^SCIP Status\s*:\s*(.+)$'),'objective':match(r'^Primal Bound\s*:\s*(\S+)'),'bound':match(r'^Dual Bound\s*:\s*(\S+)'),'nodes':int(match(r'^Solving Nodes\s*:\s*(\d+)')),'lp_rows':table,'activated':'countfrontier: exact count-conditioned' in log,'command':command,'log':str(lp),'version':log.splitlines()[0]}
results={'cand_opts':OPTS,'environment':ENV,'activation':{},'offcheck':{},'local_timing_claims':False}
for name,value in [('path64-count32-epigraph',64),('path64-signedfields-epigraph',139)]:
 row=run('cand',name,True,1,True)
 assert row['activated'] and 'optimal solution found' in row['status'] and float(row['objective'])==float(row['bound'])==value and row['nodes']==0,row
 results['activation'][name]=row
for name,custom in [('nvs03',False),('nvs06',False),('path64-count32-epigraph',True),('path64-signedfields-epigraph',True)]:
 rows=[run(arm,name,False,repeat,custom) for arm in ['base','cand'] for repeat in [1,2]]
 def signature(row):return json.dumps({k:row[k] for k in ['status','objective','bound','nodes','lp_rows']},sort_keys=True)
 assert len({signature(row) for row in rows})==1,(name,rows)
 assert not any(row['activated'] for row in rows)
 results['offcheck'][name]=rows
(OUT/'local-results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
