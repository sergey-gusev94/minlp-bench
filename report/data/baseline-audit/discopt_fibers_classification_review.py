"""Independent raw/CSV classification audit; does not import solver/harness/report tool."""
import argparse,collections,csv,hashlib,json,math
from decimal import Decimal,InvalidOperation
from fractions import Fraction
from pathlib import Path

D=Decimal
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('report_root',type=Path,help='Report repository root containing README.md and report/data')
parser.add_argument('raw_path',type=Path,help='Downloaded decision-run results.jsonl')
parser.add_argument('prior_raw_path',type=Path,help='40544625075 saved results.jsonl for frozen-base identity')
parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent.parent/'report-data-review-discopt-fibers-classification.json')
args=parser.parse_args()
repo=args.report_root.resolve()
paths={
 'csv':repo/'report/data/discopt-finite-fibers/40564946748/instances.csv',
 'summary':repo/'report/data/discopt-finite-fibers/40564946748/summary.json',
 'run':repo/'report/data/discopt-finite-fibers/40564946748/run.json',
 'raw':args.raw_path.resolve(),
 'prior_raw':args.prior_raw_path.resolve(),
 'self_csv':repo/'report/data/discopt-baseline/40441271447/instances.csv',
 'senses':repo/'report/data/baseline-audit/objective-senses.csv',
 'README':repo/'README.md',
 'review_script':Path(__file__).resolve(),
}
rows_list=list(csv.DictReader(paths['csv'].open()));rows={r['instance']:r for r in rows_list}
self_rows={r['instance']:r for r in csv.DictReader(paths['self_csv'].open())}
senses={r['name']:r['objsense'] for r in csv.DictReader(paths['senses'].open(),delimiter=';')}
raw_list=[json.loads(line) for line in paths['raw'].read_text().splitlines()]
raw={(r['name'],r['arm']):r for r in raw_list}
summary=json.loads(paths['summary'].read_text())
prior_raw={(r['name'],r['arm']):r for r in map(json.loads,paths['prior_raw'].read_text().splitlines())}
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
 status=record.get('status'); killed=bool(record.get('killed'))
 if status=='error' or (status is None and not killed) or (record.get('rc',0)!=0 and not killed):return 'error'
 sign=D(-1) if senses[row['instance']]=='max' else D(1)
 pb,db=finite(row['ref_primal']),finite(row['ref_dual'])
 obj,bound=finite(record.get('objective')),finite(record.get('bound'))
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

scalar_mismatch=[];class_mismatch=[];wall_mismatch=[];anomalies=[];classified={a:collections.Counter() for a in ('base','cand')}
for (name,arm),record in raw.items():
 row=rows[name]
 if (record.get('status') or '')!=row[arm+'_status']:scalar_mismatch.append([name,arm,'status',record.get('status'),row[arm+'_status']])
 for field in ('objective','bound','nodes'):
  v=record.get(field);cv=row[arm+'_'+field]
  same=(v is None and cv=='') or (v is not None and cv!='' and D(str(v))==D(cv))
  if not same:scalar_mismatch.append([name,arm,field,v,cv])
 if D(format(record['wall'],'.2f'))!=D(row[arm+'_time']):wall_mismatch.append([name,arm,record['wall'],row[arm+'_time']])
 result=classify(record,row);classified[arm][result]+=1
 if result!=row[arm+'_class']:class_mismatch.append([name,arm,result,row[arm+'_class']])
 for key in ('wall','load_time','solver_time','nodes'):
  if record.get(key) is not None and (not math.isfinite(float(record[key])) or float(record[key])<0):anomalies.append([name,arm,key,record[key]])
 if record.get('rc')!=0 and not record.get('killed'):anomalies.append([name,arm,'nonzero_uncancelled_rc',record.get('rc')])
 if record.get('status') is None and not record.get('killed'):anomalies.append([name,arm,'missing_non_killed_status'])
reference_issues=[];strict_inversions=[]
for (n,a),rr in raw.items():
 sign=D(-1) if senses[n]=='max' else D(1)
 obj,bound=finite(rr.get('objective')),finite(rr.get('bound'));pb,db=finite(rows[n]['ref_primal']),finite(rows[n]['ref_dual'])
 def issue(kind,excess,allowance):
  reference_issues.append({'instance':n,'arm':a,'kind':kind,'objective':rr.get('objective'),'bound':rr.get('bound'),'excess':str(excess),'tolerance':str(allowance)})
 if pb is not None and bound is not None and sign*(bound-pb)>tolerance(pb):issue('bound excludes known feasible',sign*(bound-pb),tolerance(pb))
 if db is not None and obj is not None and sign*(db-obj)>tolerance(db):issue('objective beats known dual',sign*(db-obj),tolerance(db))
 if rr.get('status')=='optimal' and pb is not None and obj is not None and sign*(obj-pb)>tolerance(pb):issue('claimed optimum worse than known feasible',sign*(obj-pb),tolerance(pb))
 if rr.get('status')=='infeasible' and pb is not None:issue('infeasible with known feasible',D(1),D(0))
 if obj is not None and bound is not None and sign*(bound-obj)>0:
  excess=sign*(bound-obj);strict_inversions.append({'instance':n,'arm':a,'objective':rr['objective'],'bound':rr['bound'],'excess':str(excess),'tolerance':str(tolerance(obj)),'material':excess>tolerance(obj)})
base_issues={(r['instance'],r['kind'],str(r['objective']),str(r['bound'])) for r in reference_issues if r['arm']=='base'}
new_reference_issues=[r for r in reference_issues if r['arm']=='cand' and (r['instance'],r['kind'],str(r['objective']),str(r['bound'])) not in base_issues]
base_inversions={(r['instance'],str(r['objective']),str(r['bound'])) for r in strict_inversions if r['arm']=='base'}
new_strict_inversions=[r for r in strict_inversions if r['arm']=='cand' and (r['instance'],str(r['objective']),str(r['bound'])) not in base_inversions]
slow_csv=[r for r in rows_list if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
slow_raw=[{'instance':n,'base':raw[n,'base'],'cand':raw[n,'cand']} for n in rows if Fraction(str(raw[n,'cand']['wall']))>2*Fraction(str(raw[n,'base']['wall'])) and Fraction(str(raw[n,'cand']['wall']))-Fraction(str(raw[n,'base']['wall']))>5]
finished={'solved','unverified'}
gains=[r for r in rows_list if r['cand_class'] in finished and r['base_class'] not in finished]
losses=[r for r in rows_list if r['base_class'] in finished and r['cand_class'] not in finished]
borderline=[r['instance'] for r in gains+losses if any(r[a+'_class'] in finished and D(r[a+'_time'])>55 for a in ('base','cand'))]
killed={arm:[r for r in raw_list if r['arm']==arm and r.get('killed')] for arm in ('base','cand')}
result={
 'scope':'Independent raw-record/CSV classification only, using README rules and pinned CSV references/objective senses. No solver, harness/source imports, report calculator, actual SGM or paired-limit recomputation.',
 'sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in paths.items()},
 'base_raw_json_exact_prior':all(raw[n,'base']==prior_raw[n,'base'] for n in rows),
 'base_raw_line_bytes_exact_prior':all(raw_lines[n,'base']==prior_lines[n,'base'] for n in rows),
 'reference_issues':reference_issues,'new_reference_issues':new_reference_issues,'strict_primal_dual_inversions':strict_inversions,'new_strict_inversions':new_strict_inversions,
 'large_slowdowns_all_classes_csv':slow_csv,'large_slowdowns_all_classes_raw_wall':slow_raw,
 'raw_records':len(raw_list),'unique_instances':len(rows),'scalar_mismatches':scalar_mismatch,'rounded_wall_mismatches':wall_mismatch,'classification_mismatches':class_mismatch,
 'classes':{a:dict(classified[a]) for a in ('base','cand')},
 'statuses':{a:dict(collections.Counter(str(r.get('status')) for r in raw_list if r['arm']==a)) for a in ('base','cand')},
 'rc':{a:dict(collections.Counter(str(r.get('rc')) for r in raw_list if r['arm']==a)) for a in ('base','cand')},
 'killed':killed,'gained':gains,'lost':losses,'borderline_flips':borderline,
 'unverified':{a:[r for r in rows_list if r[a+'_class']=='unverified'] for a in ('base','cand')},
 'process_or_scalar_shape_anomalies':anomalies,
 'base_fields_exactly_match_self':all(all(r[k]==self_rows[n][k] for k in r if k.startswith('base_')) for n,r in rows.items()),
 'refs_exactly_match_self':all(all(r[k]==self_rows[n][k] for k in ('ref_primal','ref_dual')) for n,r in rows.items()),
 'same_baseline_unverified_names':all({r['instance'] for r in rows_list if r[a+'_class']=='unverified'}=={n for n,r in self_rows.items() if r['base_class']=='unverified'} for a in ('base','cand')),
}
assert result['base_raw_json_exact_prior'] and result['base_raw_line_bytes_exact_prior']
assert not new_reference_issues and not any(r['material'] for r in strict_inversions)
assert not scalar_mismatch and not class_mismatch and not wall_mismatch and not anomalies
assert all(classified[a]['wrong']==classified[a]['error']==0 for a in ('base','cand'))
assert not gains and not losses and not borderline
assert all(len(killed[a])==4 for a in ('base','cand'))
assert all({r['name'] for r in killed[a]}=={r['name'] for r in killed['base']} for a in ('base','cand'))
for a in ('base','cand'):
 assert all(r['rc']==-9 and r.get('status') is None and all(r.get(k) is None for k in ('objective','bound','nodes')) for r in killed[a])
 assert classified[a]==collections.Counter({k:v[0 if a=='base' else 1] for k,v in summary['classes'].items() if v[0 if a=='base' else 1]})
out=args.out;out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'output':str(out),'raw_records':len(raw_list),'scalar_class_wall_mismatch_counts':[len(scalar_mismatch),len(class_mismatch),len(wall_mismatch)],'classes':result['classes'],'gains':len(gains),'losses':len(losses),'borderlines':borderline,'killed':{a:len(killed[a]) for a in ('base','cand')},'process_anomalies':anomalies,'base_exactly_reused':result['base_fields_exactly_match_self'],'same_unverified':result['same_baseline_unverified_names']},indent=2))
