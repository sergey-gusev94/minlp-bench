from pathlib import Path
from fractions import Fraction as F
import json,hashlib,subprocess
P=Path(__file__).resolve().parent.parent;OLD=P.parent/'release-35233f68';S=Path('/home/sgusev/repo/scip-dev');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest=json.loads((OLD/'final-investigation-manifest.json').read_text());assert sha(OLD/'final-investigation-manifest.json')=='daf6d30c5c31bae11737ad98a389dacc1e4fe7fcc3ad91e42b4434420969e853'
for n,r in manifest['files'].items():assert sha(OLD/n)==r['sha256'],n
for n,h in manifest['external_bindings'].items():assert sha(n)==h,n
for n,h in manifest['baseline_source_sha256'].items():assert hashlib.sha256(subprocess.check_output(['git','show','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf:'+n],cwd=S)).hexdigest()==h
res=json.loads((OLD/'lp-advice/extended/offline-rows.results.json').read_text());maximum_row=F(0);maximum_bound=F(0);maximum_added=F(0);maximum_obj=F(0);npoints=0;maxdelta=0
for record in res['results']:
 name=record['name'];visit=10 if name=='nvs24' else 3;cols={};rows={};entries={}
 for line in (OLD/f'lp-advice/extended/{name}-point{visit}.tsv').read_text().splitlines():
  t=line.split('\t')
  if t[0]=='COL':cols[int(t[1])]={'id':int(t[2]),'obj':F(float.fromhex(t[4])),'lb':F(float.fromhex(t[5])),'ub':F(float.fromhex(t[6]))}
  elif t[0]=='ROW':rows[int(t[1])]={'lhs':F(float.fromhex(t[3])),'rhs':F(float.fromhex(t[4])),'constant':F(float.fromhex(t[5]))};entries[int(t[1])]=[]
  elif t[0]=='ENTRY':entries[int(t[1])].append((int(t[2]),F(float.fromhex(t[3]))))
 position={v['id']:i for i,v in cols.items()}
 def check(point,added):
  global maximum_row,maximum_bound,maximum_added,maximum_obj,npoints
  assert point['status']=='HighsModelStatus.kOptimal';x=list(map(lambda z:F(float.fromhex(z)),point['column_values_hex']));assert len(x)==len(cols);npoints+=1
  for j,v in cols.items():maximum_bound=max(maximum_bound,v['lb']-x[j],x[j]-v['ub'])
  for j,v in rows.items():
   value=sum(c*x[i] for i,c in entries[j])+v['constant'];maximum_row=max(maximum_row,v['lhs']-value,value-v['rhs'])
  objective=sum(v['obj']*x[j] for j,v in cols.items());maximum_obj=max(maximum_obj,abs(objective-F(point['objective'])))
  for row in added:
   value=sum(F(float.fromhex(t['exported_hex']))*x[position[t['column']]] for t in row['terms']);lhs=F(float.fromhex(row['rhs_export_hex']));maximum_added=max(maximum_added,lhs-value)
 for single in record['individual']:
  row=next(x for x in record['rows'] if x['selection']['label']==single['label'])
  for trial in single['trials']:
   check(trial['baseline'],[]);check(trial['warm'],[row]);check(trial['cold'],[row]);maxdelta=max(maxdelta,abs(trial['warm_objective_delta']),abs(trial['cold_objective_delta']))
 if 'combined' in record:
  trial=record['combined'];check(trial['baseline'],[]);check(trial['warm'],record['rows']);check(trial['cold'],record['rows']);maxdelta=max(maxdelta,abs(trial['warm_objective_delta']),abs(trial['cold_objective_delta']))
assert npoints==57 and maximum_bound==0 and maximum_row<F(2,10**9) and maximum_added<F(3,10**9) and maxdelta<4e-12
out={'immutable_original_files_verified':len(manifest['files']),'external_bindings_verified':len(manifest['external_bindings']),'AB5_source_bindings_verified':len(manifest['baseline_source_sha256']),'original_ready_sha256':sha(OLD/'ready.json'),'old_counterfactual_points_rechecked':npoints,'max_exact_stored_row_violation_float':float(maximum_row),'max_exact_stored_bound_violation_float':float(maximum_bound),'max_exact_stored_added_row_violation_float':float(maximum_added),'max_stored_objective_consistency_error_float':float(maximum_obj),'max_original_counterfactual_objective_delta':maxdelta,'interpretation':'Six individual and joint numerical copied-LP no-material-objective-gain observations are preserved. This neither blocks the bounded native pilot nor proves redundancy or speed.'}
(P/'review-a/preservation-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
