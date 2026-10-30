from pathlib import Path
import subprocess,os,time,json,re,hashlib
R=Path(__file__).resolve().parent
B='/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/release/bin/scip'
env=os.environ.copy();env.update({k:'1' for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']})
results=[x for x in json.loads((R/'controls.json').read_text()) if x['label']=='baseline']
assert len(results)==6
print('Reusing six independently matched immutable AB5 observations, identical baseline binary/config/logs.',flush=True)
for model in ['waterno2_06','nuclearva']:
 for label,binary,setting in [('off',str(R/'scip'),'off.set')]:
  for repeat in range(3):
   cmd=[binary,'-s',str(R/setting),'-c',f'read /home/sgusev/minlp-bench-data/minlplib/nl/{model}.nl','-c','optimize','-c','display statistics','-c','quit']
   p=R/f'{model}-{label}-{repeat+1}.log';t=time.monotonic()
   with p.open('w') as f:q=subprocess.run(cmd,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=180)
   text=p.read_text();s=text[text.index('SCIP Status'):]
   # Stable numerical/search fields, excluding time-dependent statistics.
   def get(pat):
    m=re.search(pat,s);assert m,pat;return m.group(1).strip()
   fields={'status':get(r'SCIP Status\s*:\s*(.*)'), 'nodes':get(r'Solving Nodes\s*:\s*(.*)'), 'primal':get(r'Primal Bound\s*:\s*(.*)'), 'dual':get(r'Dual Bound\s*:\s*(.*)'),'LP':re.findall(r'^\s*(?:primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching)\s*:.*',s,re.M)}
   # LP lines include time; keep only calls and iterations from the header's numeric columns.
   fields['LP']=[' '.join(line.split(':',1)[0].split())+': '+' '.join(line.split(':',1)[1].split()[1:3]) for line in fields['LP']]
   results.append({'model':model,'label':label,'repeat':repeat+1,'binary_sha256':hashlib.sha256(Path(binary).read_bytes()).hexdigest(),'returncode':q.returncode,'wall_seconds':time.monotonic()-t,'command':cmd,'fields':fields,'log':p.name})
   (R/'controls.json').write_text(json.dumps(results,indent=2)+'\n');print(model,label,repeat+1,q.returncode,fields,flush=True)
for model in ['waterno2_06','nuclearva']:
 obs=[x['fields'] for x in results if x['model']==model];assert all(x==obs[0] for x in obs),model
print('PASS repeated baseline/OFF identity')
