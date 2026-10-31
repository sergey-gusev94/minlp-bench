"""Independent assignment-flow run 40606733637 raw classification; stdlib only.
Run only after parent confirms complete artifacts. No report/harness imports.
"""
import collections
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import json
import re
from pathlib import Path

D=Decimal
RUN='40606733637'
CANDIDATE='eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f'
campaign=Path('/home/sgusev/work/minlp-campaign')
report=Path('/home/sgusev/worktrees/minlp-campaign-report')
download=campaign/f'downloads/{RUN}/bench-{RUN}'
paths={
 'raw':download/'results.jsonl',
 'csv':report/f'report/data/scip-assignment-flow/{RUN}/instances.csv',
 'summary':report/f'report/data/scip-assignment-flow/{RUN}/summary.json',
 'run':report/f'report/data/scip-assignment-flow/{RUN}/run.json',
 'frozen_csv':report/'report/data/scip-baseline/40077599340/instances.csv',
 'reference':Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),
 'affected':campaign/'assignment-flow/scip/affected.txt',
 'control_raw':campaign/'downloads/40555497107/bench-40555497107/results.jsonl',
 'control_csv':report/'report/data/scip-baseline-diagnostic/40555497107/instances.csv',
 'control_run':report/'report/data/scip-baseline-diagnostic/40555497107/run.json',
 'script':Path(__file__),
}
def read_csv(p,delimiter=','):
 return list(csv.DictReader(p.open(),delimiter=delimiter))
def finite(value):
 if value in ('',None):return None
 try:x=D(str(value))
 except InvalidOperation:return None
 return x if x.is_finite() else None
def tolerance(value):return D('0.000001')+D('0.0001')*max(D(1),abs(value))
def classify(record,ref):
 status,killed=record.get('status'),record['killed']
 if status=='error' or (status is None and not killed):return 'error'
 sign=D(-1) if ref['objsense']=='max' else D(1)
 primal,dual=finite(ref['primalbound']),finite(ref['dualbound'])
 obj,bound=finite(record['objective']),finite(record['bound'])
 try:infeasible=sign*D(ref['dualbound'])==D('Infinity')
 except InvalidOperation:infeasible=False
 if status=='infeasible' and primal is not None or infeasible and obj is not None:return 'wrong'
 if primal is not None and bound is not None and sign*(bound-primal)>tolerance(primal):return 'wrong'
 if dual is not None and obj is not None and sign*(dual-obj)>tolerance(dual):return 'wrong'
 if status=='optimal':
  if primal is None:return 'limit' if killed else 'unverified'
  if obj is None or sign*(obj-primal)>tolerance(primal):return 'wrong'
  return 'limit' if killed else 'solved'
 if status=='infeasible':return 'limit' if killed else 'solved' if infeasible else 'unverified'
 return 'limit'
def load_raw(p):
 lines=p.read_text().splitlines()
 records=[json.loads(x) for x in lines]
 precise=[json.loads(x,parse_float=D) for x in lines]
 objects={(x['name'],x['arm']):x for x in records}
 walls={(x['name'],x['arm']):D(x['wall']) for x in precise}
 assert len(records)==len(objects)==3218
 return records,objects,walls
refs={x['name']:x for x in read_csv(paths['reference'],';')}
affected=paths['affected'].read_text().split()
assert len(affected)==len(set(affected))
meta=json.loads(paths['run'].read_text())
assert meta['solver']=='scip' and meta['arms']['cand']['sha']==CANDIDATE
assert meta['set']=='full' and meta['time_limit']==60 and meta['workers']==48
assert meta['cpus']==list(range(48)) and meta['bench_commit']=='e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
assert paths['affected'].read_bytes()==b'' and affected==[]
assert meta['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert meta['arms']['cand']['opts']=={'presolving/assignmentflow/enabled':'TRUE'}
raw_list,raw,walls=load_raw(paths['raw'])
row_list=read_csv(paths['csv']);rows={x['instance']:x for x in row_list}
frozen={x['instance']:x for x in read_csv(paths['frozen_csv'])}
assert len(row_list)==len(rows)==1609
assert set(raw)=={(n,a) for n in rows for a in ('base','cand')}
classes={a:collections.Counter() for a in ('base','cand')};classification={};mismatches=[]
def reconcile(objects,walls,csv_rows,with_refs=True):
 errors=[];classified={}
 for (name,arm),record in objects.items():
  row=csv_rows[name];result=classify(record,refs[name]);classified[name,arm]=result
  if result!=row[arm+'_class']:errors.append([name,arm,'class',result,row[arm+'_class']])
  if (record.get('status') or '')!=row[arm+'_status']:errors.append([name,arm,'status'])
  for field in ('objective','bound','nodes'):
   value,reported=record[field],row[arm+'_'+field]
   if not (value is None and reported=='' or value is not None and reported!='' and D(str(value))==D(reported)):
    errors.append([name,arm,field,value,reported])
  if D(format(record['wall'],'.2f'))!=D(row[arm+'_time']):errors.append([name,arm,'rounded_wall'])
  if with_refs:
   for field,reference in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
    if finite(row[field])!=finite(refs[name][reference]):errors.append([name,arm,field])
 return classified,errors
classification,mismatches=reconcile(raw,walls,rows)
for (n,a),x in classification.items():classes[a][x]+=1
assert set(affected).issubset(rows)
shape_signals=[]
for (n,a),record in raw.items():
 for field in ['wall','solver_time','nodes']:
  value=record.get(field)
  if value is not None and (finite(value) is None or finite(value)<0):shape_signals.append([n,a,field,value])
 if record.get('rc')!=0 and not record.get('killed') and classification[n,a]!='error':
  shape_signals.append([n,a,'nonzero non-killed returncode outside error class',record.get('rc')])

recorded_process_gates={}
for a in ['base','cand']:
 members=[r for (n,z),r in raw.items() if z==a]
 normal=[r for r in members if classification[r['name'],a]!='error' and not r['killed']]
 recorded_process_gates[a]={
  'normal_nonerror_nonkilled_records':len(normal),
  'normal_records_all_rc0_with_status':all(r.get('rc')==0 and r.get('status') is not None for r in normal),
  'all_recorded_cpu_values_in_pinned_list':all(r.get('cpu') in meta['cpus'] for r in members),
  'recorded_cpu_coverage':sorted({r.get('cpu') for r in members}),
 }
killed_shape_nonconforming=[n+':'+a for (n,a),r in raw.items() if r['killed'] and not(r['rc']==-9 and r.get('status') is None and all(r.get(k) is None for k in ['objective','bound','nodes']))]
finished={'solved','unverified'}
gains=sorted(n for n in rows if classification[n,'cand'] in finished and classification[n,'base'] not in finished)
losses=sorted(n for n in rows if classification[n,'base'] in finished and classification[n,'cand'] not in finished)
borderline=sorted(n for n in gains+losses if any(classification[n,a] in finished and walls[n,a]>55 for a in ('base','cand')))
all_severe=sorted(n for n in rows if walls[n,'cand']>2*walls[n,'base'] and walls[n,'cand']-walls[n,'base']>5)
csv_severe=sorted(n for n in rows if D(rows[n]['cand_time'])>2*D(rows[n]['base_time']) and D(rows[n]['cand_time'])-D(rows[n]['base_time'])>5)
wrong={a:sorted(n for n in rows if classification[n,a]=='wrong') for a in ('base','cand')}
errors={a:sorted(n for n in rows if classification[n,a]=='error') for a in ('base','cand')}
killed={a:sorted(n for n in rows if raw[n,a]['killed']) for a in ('base','cand')}
error_reasons={}
for n in sorted(set(errors['base']+errors['cand'])):
 byarm={}
 for a in ('base','cand'):
  record=raw[n,a];tail=record.get('output_tail','')
  if 'unsupported: tanh' in tail:reason='unsupported tanh NL reader expression'
  elif 'unsupported: vararg expression' in tail:reason='unsupported vararg NL reader expression'
  elif 'unresolved numerical troubles' in tail and 'SCIP Error (-6)' in tail:reason='unresolved LP numerical trouble, SCIP error -6'
  else:reason='unclassified; inspect retained output tail'
  position=re.search(r'\(node (\d+)\) unresolved numerical troubles in LP (\d+)',tail)
  byarm[a]={'reason':reason,'rc':record['rc'],'killed':record['killed'],'status':record.get('status'),'objective':record['objective'],'bound':record['bound'],'nodes':record['nodes'],'lp_error_position':{'node':int(position.group(1)),'lp':int(position.group(2))} if position else None,'output_tail':tail}
 error_reasons[n]=byarm
base_diff=sorted(n for n in rows if any(rows[n][k]!=frozen[n][k] for k in rows[n] if k.startswith('base_')))
ref_diff=sorted(n for n in rows if any(rows[n][k]!=frozen[n][k] for k in ('ref_primal','ref_dual')))
summary=json.loads(paths['summary'].read_text())
summary_diff={a:{'raw':dict(classes[a]),'summary':{k:v[i] for k,v in summary['classes'].items() if v[i]}} for i,a in enumerate(('base','cand')) if classes[a]!=collections.Counter({k:v[i] for k,v in summary['classes'].items() if v[i]})}
control_list,control,control_walls=load_raw(paths['control_raw'])
control_rows={x['instance']:x for x in read_csv(paths['control_csv'])}
assert set(control)==set(raw)
control_classes,control_mismatches=reconcile(control,control_walls,control_rows)
control_class_diff=sorted(n for n in rows if classification[n,'cand']!=control_classes[n,'cand'])
semantic_fields=('class','status','objective','bound','nodes')
wrong_error_semantics={n:{a:tuple(rows[n][a+'_'+k] for k in semantic_fields) for a in ('base','cand')} for n in sorted(set(wrong['base']+wrong['cand']+errors['base']+errors['cand']))}
records=lambda names:{n:{a:raw[n,a] for a in ('base','cand')} for n in names}
result={
 'scope':'Independent stdlib raw classification/scalar/reference reconciliation and actual-wall slowdown review; no solver/harness/report imports, no source/test/server actions. Paired-limit quality is intentionally owned by parent.',
 'placement_epoch':'Old pinned 48-worker CPU epoch/e884; later automatic-placement epoch remains separate; no refreshed baseline/noise inference.',
 'run':RUN,'candidate':CANDIDATE,'input_sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in paths.items()},
 'raw_records':len(raw_list),'instances':len(rows),'mismatches':mismatches,'summary_count_mismatches':summary_diff,
 'classes':{a:dict(x) for a,x in classes.items()},'gains':gains,'losses':losses,'borderline_flips':borderline,
 'affected_instances':affected,'all_affected_rows':{n:rows[n] for n in affected},'affected_counts':{a:dict(collections.Counter(classification[n,a] for n in affected)) for a in ['base','cand']},
 'scalar_process_shape_signals':shape_signals,
 'recorded_process_gates':recorded_process_gates,'killed_shape_nonconforming':killed_shape_nonconforming,
 'returncodes':{a:dict(collections.Counter(str(raw[n,a].get('rc')) for n in rows)) for a in ['base','cand']},
 'statuses':{a:dict(collections.Counter(str(raw[n,a].get('status')) for n in rows)) for a in ['base','cand']},
 'clear_gains':sorted(set(gains)-set(borderline)),'clear_losses':sorted(set(losses)-set(borderline)),
 'all_row_actual_raw_wall_severe':all_severe,'all_row_actual_csv_wall_severe':csv_severe,
 'severe_raw_records':records(all_severe),'wall_threshold_convention':'Strict >2x AND >5 seconds using every raw row, compared with Decimal from serialized raw wall numbers. CSV-rounded wall check is recorded separately; no 60-second penalty used.',
 'wrong':wrong,'errors':errors,'killed':killed,'error_reasons':error_reasons,
 'new_wrong':sorted(set(wrong['cand'])-set(wrong['base'])),'new_errors':sorted(set(errors['cand'])-set(errors['base'])),
 'new_killed':sorted(set(killed['cand'])-set(killed['base'])),'removed_killed':sorted(set(killed['base'])-set(killed['cand'])),
 'wrong_error_semantic_csv_tuples':wrong_error_semantics,
 'wrong_error_semantic_changed':[n for n,x in wrong_error_semantics.items() if x['base']!=x['cand']],
 'gain_raw_records':records(gains),'loss_raw_records':records(losses),
 'frozen_baseline_field_differences':base_diff,'frozen_reference_differences':ref_diff,
 'control_comparison':{'run':'40555497107','raw_csv_mismatches':control_mismatches,'candidate_class_differences':control_class_diff,'every_candidate_class_matches_control':not control_class_diff,'gain_loss_candidate_control_records':{n:control[n,'cand'] for n in sorted(set(gains+losses))},'all_differing_class_records':{n:{'candidate':raw[n,'cand'],'control':control[n,'cand']} for n in control_class_diff}},
 'candidate_process_outcomes':dict(collections.Counter((str(raw[n,'cand']['rc'])+':killed='+str(raw[n,'cand']['killed'])+':status='+str(raw[n,'cand'].get('status'))) for n in rows)),
 'interpretation_limit':'Control provides recurring class-pattern context only. No unique hardware cause, zero marginal overhead, refreshed noise distribution, rebaseline, source correctness or final decision inference.',
}
assert not mismatches and not summary_diff and not shape_signals and not base_diff and not ref_diff and not control_mismatches
assert not killed_shape_nonconforming
assert all(v['normal_records_all_rc0_with_status'] and v['all_recorded_cpu_values_in_pinned_list'] for v in recorded_process_gates.values())
out=campaign/'assignment-flow/scip/raw-classification-review.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('run','raw_records','mismatches','summary_count_mismatches','classes','gains','losses','borderline_flips','all_row_actual_raw_wall_severe','all_row_actual_csv_wall_severe','new_wrong','new_errors','wrong_error_semantic_changed')},indent=2))
print('receipt',out,'sha256',hashlib.sha256(out.read_bytes()).hexdigest())
