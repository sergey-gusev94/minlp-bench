"""Independent raw/CSV/ref classification audit; no solver/harness/report imports."""
import argparse,collections,csv,hashlib,json,math
from decimal import Decimal as D,InvalidOperation
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('report_root',type=Path)
parser.add_argument('raw_path',type=Path,help='40558754978 results.jsonl')
parser.add_argument('prior_raw_path',type=Path,help='40555497107 saved results.jsonl for reused-base identity')
parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent.parent/'report-data-review-scip-integer-quadratic-repeat-classification.json')
args=parser.parse_args();repo=args.report_root.resolve()
paths={
 'csv':repo/'report/data/scip-integer-quadratic/40558754978/instances.csv',
 'summary':repo/'report/data/scip-integer-quadratic/40558754978/summary.json',
 'run':repo/'report/data/scip-integer-quadratic/40558754978/run.json',
 'raw':args.raw_path.resolve(),
 'prior_raw':args.prior_raw_path.resolve(),
 'initial_csv':repo/'report/data/scip-integer-quadratic/40530506259/instances.csv',
 'self_csv':repo/'report/data/scip-baseline/40077599340/instances.csv',
 'senses':repo/'report/data/baseline-audit/objective-senses.csv',
 'README':repo/'README.md','review_script':Path(__file__).resolve(),
}
rows_list=list(csv.DictReader(paths['csv'].open()));rows={r['instance']:r for r in rows_list}
self_rows={r['instance']:r for r in csv.DictReader(paths['self_csv'].open())}
initial_rows={r['instance']:r for r in csv.DictReader(paths['initial_csv'].open())}
senses={r['name']:r['objsense'] for r in csv.DictReader(paths['senses'].open(),delimiter=';')}
raw_list=[json.loads(line) for line in paths['raw'].read_text().splitlines()];raw={(r['name'],r['arm']):r for r in raw_list}
summary=json.loads(paths['summary'].read_text())
prior_list=[json.loads(line) for line in paths['prior_raw'].read_text().splitlines()];prior_raw={(r['name'],r['arm']):r for r in prior_list}
raw_lines={(json.loads(line)['name'],json.loads(line)['arm']):line for line in paths['raw'].read_bytes().splitlines(keepends=True)}
prior_lines={(json.loads(line)['name'],json.loads(line)['arm']):line for line in paths['prior_raw'].read_bytes().splitlines(keepends=True)}
assert len(rows_list)==len(rows)==1609 and len(raw_list)==len(raw)==3218
assert set(raw)=={(n,a) for n in rows for a in ('base','cand')}

def finite(value):
 if value is None or value=='':return None
 try:z=D(str(value))
 except InvalidOperation:return None
 return z if z.is_finite() else None

def tolerance(value):return D('0.000001')+D('0.0001')*max(D(1),abs(value))

def classify(record,row):
 status=record.get('status');killed=bool(record.get('killed'))
 if status=='error' or (status is None and not killed) or (record.get('rc',0)!=0 and not killed):return 'error'
 sign=D(-1) if senses[row['instance']]=='max' else D(1)
 pb,db=finite(row['ref_primal']),finite(row['ref_dual']);obj,bound=finite(record.get('objective')),finite(record.get('bound'))
 ref_infeasible=bool(row['ref_dual']) and sign*D(row['ref_dual'])==D('Infinity')
 if status=='infeasible' and pb is not None:return 'wrong'
 if ref_infeasible and obj is not None:return 'wrong'
 if pb is not None and bound is not None and sign*(bound-pb)>tolerance(pb):return 'wrong'
 if db is not None and obj is not None and sign*(db-obj)>tolerance(db):return 'wrong'
 if status=='optimal':
  if pb is None:return 'limit' if killed else 'unverified'
  if obj is None or sign*(obj-pb)>tolerance(pb):return 'wrong'
  return 'limit' if killed else 'solved'
 if status=='infeasible':return 'limit' if killed else 'solved' if ref_infeasible else 'unverified'
 return 'limit'

def diagnostic(record):
 return {**{k:record.get(k) for k in ('rc','killed','status','objective','bound','nodes')},'error_lines':[line for line in record.get('output_tail','').splitlines() if 'ERROR:' in line or 'SCIP Error' in line or 'no problem exists' in line]}

mismatch=[];wall_mismatch=[];class_mismatch=[];scalar_shape_anomalies=[];new_process_anomalies=[];counts={a:collections.Counter() for a in ('base','cand')}
for (n,a),rr in raw.items():
 row=rows[n]
 if (rr.get('status') or '')!=row[a+'_status']:mismatch.append([n,a,'status',rr.get('status'),row[a+'_status']])
 for k in ('objective','bound','nodes'):
  rv,cv=rr.get(k),row[a+'_'+k]
  if not((rv is None and cv=='') or (rv is not None and cv!='' and D(str(rv))==D(cv))):mismatch.append([n,a,k,rv,cv])
 if D(format(rr['wall'],'.2f'))!=D(row[a+'_time']):wall_mismatch.append([n,a,rr['wall'],row[a+'_time']])
 kind=classify(rr,row);counts[a][kind]+=1
 if kind!=row[a+'_class']:class_mismatch.append([n,a,kind,row[a+'_class']])
 for k in ('wall','load_time','solver_time','nodes'):
  if rr.get(k) is not None and (not math.isfinite(float(rr[k])) or float(rr[k])<0):scalar_shape_anomalies.append([n,a,k,rr[k]])
 if (rr.get('rc')!=0 and not rr.get('killed')) or (rr.get('status') is None and not rr.get('killed')):
  if row[a+'_class']!='error' or diagnostic(rr)!=diagnostic(raw[n,'base']):new_process_anomalies.append([n,a,diagnostic(rr)])

fields=['class','status','objective','bound','nodes'];inherited=[]
for n,r in rows.items():
 if not any(r[a+'_class'] in ('wrong','error') for a in ('base','cand')):continue
 z={'instance':n,'records':{}}
 for label,source,a in [('base',rows,'base'),('candidate',rows,'cand'),('self_base',self_rows,'base'),('self_candidate',self_rows,'cand'),('initial_candidate',initial_rows,'cand')]:z['records'][label]={k:source[n][a+'_'+k] for k in fields}
 z['exact_csv_scalar_identity']=all(v==z['records']['base'] for v in z['records'].values())
 if r['cand_class']=='error':
  z['diagnostics']={'base':diagnostic(raw[n,'base']),'candidate':diagnostic(raw[n,'cand'])}
  z['exact_diagnostic_identity']=all(v==z['diagnostics']['base'] for v in z['diagnostics'].values())
 inherited.append(z)
reference_issues=[];strict_inversions=[]
for (n,a),rr in raw.items():
 sign=D(-1) if senses[n]=='max' else D(1)
 obj,bound=finite(rr.get('objective')),finite(rr.get('bound'))
 pb,db=finite(rows[n]['ref_primal']),finite(rows[n]['ref_dual'])
 def issue(kind,excess,allowance):
  reference_issues.append({'instance':n,'arm':a,'kind':kind,'objective':rr.get('objective'),'bound':rr.get('bound'),'excess':str(excess),'tolerance':str(allowance)})
 if pb is not None and bound is not None and sign*(bound-pb)>tolerance(pb):issue('bound excludes known feasible',sign*(bound-pb),tolerance(pb))
 if db is not None and obj is not None and sign*(db-obj)>tolerance(db):issue('objective beats known dual',sign*(db-obj),tolerance(db))
 if rr.get('status')=='optimal' and pb is not None and obj is not None and sign*(obj-pb)>tolerance(pb):issue('claimed optimum worse than known feasible',sign*(obj-pb),tolerance(pb))
 if rr.get('status')=='infeasible' and pb is not None:issue('infeasible with known feasible',D(1),D(0))
 if obj is not None and bound is not None and sign*(bound-obj)>0:
  delta=sign*(bound-obj);strict_inversions.append({'instance':n,'arm':a,'objective':rr['objective'],'bound':rr['bound'],'excess':str(delta),'tolerance':str(tolerance(obj)),'material':delta>tolerance(obj)})
base_issues={(r['instance'],r['kind'],str(r['objective']),str(r['bound'])) for r in reference_issues if r['arm']=='base'}
new_reference_issues=[r for r in reference_issues if r['arm']=='cand' and (r['instance'],r['kind'],str(r['objective']),str(r['bound'])) not in base_issues]
finished={'solved','unverified'}
gains=[r for r in rows_list if r['cand_class'] in finished and r['base_class'] not in finished]
losses=[r for r in rows_list if r['base_class'] in finished and r['cand_class'] not in finished]
border=[r['instance'] for r in gains+losses if any(r[a+'_class'] in finished and D(r[a+'_time'])>55 for a in ('base','cand'))]
killed={a:[r for r in raw_list if r['arm']==a and r.get('killed')] for a in ('base','cand')}
result={
 'scope':'Independent saved raw/CSV classification and inherited-process audit only; no solver/harness/report imports or aggregate statistics recomputation.',
 'sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in paths.items()},
 'base_raw_json_exact_prior':all(raw[n,'base']==prior_raw[n,'base'] for n in rows),
 'base_raw_line_bytes_exact_prior':all(raw_lines[n,'base']==prior_lines[n,'base'] for n in rows),
 'reference_issues':reference_issues,'new_reference_issues':new_reference_issues,'strict_primal_dual_inversions':strict_inversions,
 'raw_records':len(raw_list),'unique_instances':len(rows),'scalar_mismatches':mismatch,'rounded_wall_mismatches':wall_mismatch,'classification_mismatches':class_mismatch,
 'classes':{a:dict(counts[a]) for a in ('base','cand')},
 'statuses':{a:dict(collections.Counter(str(r.get('status')) for r in raw_list if r['arm']==a)) for a in ('base','cand')},
 'rc':{a:dict(collections.Counter(str(r.get('rc')) for r in raw_list if r['arm']==a)) for a in ('base','cand')},
 'killed':killed,'gained':gains,'lost':losses,'borderline_flips':border,'inherited_wrong_error':inherited,
 'new_wrong_or_error_names':sorted({n for n,r in rows.items() if r['cand_class'] in ('wrong','error')}-{n for n,r in self_rows.items() if r['base_class'] in ('wrong','error')}),
 'scalar_shape_anomalies':scalar_shape_anomalies,'new_process_anomalies':new_process_anomalies,
 'base_fields_exactly_match_self':all(all(r[k]==self_rows[n][k] for k in r if k.startswith('base_')) for n,r in rows.items()),
 'refs_exactly_match_self':all(all(r[k]==self_rows[n][k] for k in ('ref_primal','ref_dual')) for n,r in rows.items()),
}
assert not new_reference_issues and not any(r['material'] for r in strict_inversions)
assert result['base_raw_json_exact_prior'] and result['base_raw_line_bytes_exact_prior']
assert not mismatch and not wall_mismatch and not class_mismatch and not scalar_shape_anomalies and not new_process_anomalies
assert not result['new_wrong_or_error_names'] and len(inherited)==12 and all(z['exact_csv_scalar_identity'] and z.get('exact_diagnostic_identity',True) for z in inherited)
assert not gains and len(losses)==1 and set(border)=={r['instance'] for r in losses}
assert all(len(killed[a])==6 for a in ('base','cand'))
assert all({r['name'] for r in killed[a]}=={r['name'] for r in killed['base']} for a in ('base','cand'))
for a in ('base','cand'):
 assert all(r['rc']==-9 and r.get('status') is None and all(r.get(k) is None for k in ('objective','bound','nodes')) for r in killed[a])
 assert counts[a]==collections.Counter({k:v[0 if a=='base' else 1] for k,v in summary['classes'].items() if v[0 if a=='base' else 1]})
args.out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'output':str(args.out),'records':len(raw_list),'mismatch_counts':[len(mismatch),len(wall_mismatch),len(class_mismatch)],'classes':result['classes'],'gain_loss':[len(gains),len(losses)],'borderline':border,'inherited12exact':True,'killed':{a:len(killed[a]) for a in ('base','cand')},'new_process_anomalies':new_process_anomalies,'base_exactly_reused':result['base_fields_exactly_match_self']},indent=2))
