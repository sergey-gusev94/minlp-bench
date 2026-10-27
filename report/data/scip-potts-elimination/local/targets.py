import csv,json,re,subprocess,os
from pathlib import Path
out=Path(__file__).parent
refs={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
rows=[]
for name in ['graphpart_2pm-0044-0044','graphpart_2g-0044-1601','graphpart_2pm-0055-0055','graphpart_3pm-0234-0234','nvs01']:
 path=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl')
 run=subprocess.run([str(out/'build/bin/scip'),'-s',str(out/'targets.set'),'-c','read '+str(path),'-c','optimize','-c','display statistics','-c','quit'],capture_output=True,text=True,timeout=60,env={**os.environ,**{k:'1' for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS']}})
 (out/(name+'.on.log')).write_text(run.stdout+run.stderr)
 field=lambda key:re.search(r'^\s*'+key+r'\s*:\s*([^\n]+)',run.stdout,re.M).group(1)
 row={'name':name,'status':field('SCIP Status'),'objective':float(field('Primal Bound').split()[0]),'bound':float(field('Dual Bound').split()[0]),'activation':re.findall(r'^pottselimination:.*',run.stdout,re.M),'reference':{k:refs[name][k] for k in ['primalbound','dualbound','objsense']}}
 if name.startswith('graphpart'):
  assert row['objective']==float(row['reference']['primalbound'])
  assert row['bound']==float(row['reference']['dualbound'])
  assert row['activation'],row
 else: assert abs(row['objective']-float(row['reference']['primalbound']))<1e-6
 rows.append(row);print(row)
(out/'target-results.json').write_text(json.dumps(rows,indent=2))
