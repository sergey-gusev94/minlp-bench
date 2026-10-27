"""Inspect every predeclared official cohort member with the exact enabled option."""
from pathlib import Path
import json,os,re,subprocess
root=Path(__file__).resolve().parent
out=root/'census';out.mkdir(exist_ok=True)
settings=out/'enabled.set'
settings.write_text('presolving/countfrontier/enabled = TRUE\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 0\nlimits/time = 3600\n')
rows=[]
for name in (root/'affected.txt').read_text().split():
 command=[str(root/'build/bin/scip'),'-s',str(settings),'-c',f'read /home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl','-c','optimize','-c','display statistics','-c','quit']
 env={**os.environ,**{k:'1' for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS']}}
 result=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env=env,timeout=120)
 path=out/(name+'.log');path.write_text(result.stdout)
 assert result.returncode==0 and 'ERROR' not in result.stdout,(name,result.stdout)
 activated='countfrontier: exact count-conditioned' in result.stdout
 rows.append({'instance':name,'activated':activated,'returncode':result.returncode,'log':str(path),'command':command,'status':re.search(r'^SCIP Status\s*:\s*(.+)$',result.stdout,re.M).group(1),'version':result.stdout.splitlines()[0]})
(out/'source-census.json').write_text(json.dumps({'cand_opts':'presolving/countfrontier/enabled=TRUE','node_limit':0,'scope':'All predeclared official members, no timing conclusions.','instances':rows},indent=2)+'\n')
print('Predeclared members:',len(rows),'activations:',sum(row['activated'] for row in rows))
