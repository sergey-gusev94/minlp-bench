#!/usr/bin/env python3
"""Read only the contracted corrected native feature data. No solver, test, source or remote action."""
import ast
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-campaign')
B=P/'baseline-transition-20261028'
JOB=json.loads((HERE/'job-contract.json').read_text())
PREP=Path(JOB['preparation'])
ORIGIN=P/'downloads/40779254550/bench-40779254550'
ORIGIN_REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')
DOWNLOAD=Path(JOB['download'])
REPORT=Path(JOB['report'])
REF=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
REPO=Path('/home/sgusev/repo/minlp-bench')
HARNESS='255831890a6a446257916e8f9e2df039976a9456'
OLD='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
NEW=JOB['candidate']

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,data):
 p=HERE/name;text=json.dumps(data,indent=2,allow_nan=False)+'\n'
 if p.exists():assert p.read_text()==text,p
 else:p.write_text(text)
def rawrows(path):
 result={}
 for line,text in enumerate(path.read_text().splitlines(),1):
  rec=json.loads(text);key=rec['name'],rec['arm'];assert key not in result
  result[key]={'raw_line':line,**rec}
 return result
def csvrows(path,delimiter=','):
 return {r['name' if delimiter==';' else 'instance']:r for r in csv.DictReader(path.open(),delimiter=delimiter)}


assert sha(PREP)==JOB['preparation_sha256']
prep=json.loads(PREP.read_text())
for info in prep['roles'].values():assert sha(Path(info['snapshot_path']))==info['sha256']
run=json.loads((REPORT/'run.json').read_text());summary=json.loads((REPORT/'summary.json').read_text())
assert run['solver']=='scip' and run['set']=='full' and run['time_limit']==60 and run['memory_mb']==16000
assert run['workers']==24 and 'cpus' in run and run['cpus'] is None and run['bench_commit']==HARNESS
origin_run=json.loads((ORIGIN_REPORT/'run.json').read_text())
assert run['base_reused_from']['run'].endswith('/40779254550-scip-full')
assert run['base_reused_from']['measured']==origin_run['finished']
assert run['arms']['base']['sha']==OLD and run['arms']['base']['opts']=={}
parameter,value=JOB['cand_opts'].split('=',1)
assert run['arms']['cand']['sha']==NEW and run['arms']['cand']['opts']=={parameter:value}
assert origin_run['base_reused_from'] is None and origin_run['arms']['base']['sha']==origin_run['arms']['cand']['sha']==OLD
assert run['host']==origin_run['host'] and run['platform']==origin_run['platform']
assert all(run[k]==origin_run[k] for k in ['bench_commit','set','time_limit','workers','cpus','memory_mb','results_recipe'])
cohort=Path(prep['roles']['original_cohort']['snapshot_path']).read_text().splitlines()
assert len(cohort)==len(set(cohort))==prep['prospective_cohort']['count']
assert sha(Path(prep['roles']['original_cohort']['snapshot_path']))==prep['prospective_cohort']['sha256']
assert run['results_recipe']=='ec76801e5129'
assert sha(DOWNLOAD/'results.jsonl')==JOB['raw_sha256']
assert sha(REPORT/'run.json')==JOB['run_metadata_sha256']
for name in ['run.json','summary.json','instances.csv','report.md']:assert (REPORT/name).read_bytes()==(DOWNLOAD/name).read_bytes()
gitviews={}
for name in ['bench.py','sets/full.txt','data/minlplib.sha256']:
 content=subprocess.check_output(['git','show',HARNESS+':'+name],cwd=REPO)
 target=HERE/('checker-bench-25583189.py' if name=='bench.py' else name.replace('/','-'))
 if target.exists():assert target.read_bytes()==content
 else:target.write_bytes(content)
 gitviews[name]={'revision':HARNESS,'sha256':hashlib.sha256(content).hexdigest()}
tree=ast.parse((HERE/'checker-bench-25583189.py').read_text());ns={'math':math,'re':re}
for node in tree.body:
 if isinstance(node,ast.Assign) and len(node.targets)==1:
  t=node.targets[0]
  if isinstance(t,ast.Tuple) and [x.id for x in t.elts]==['ATOL','RTOL']:ns['ATOL'],ns['RTOL']=ast.literal_eval(node.value)
  elif isinstance(t,ast.Name) and t.id in ['SHIFT','FINISHED','SCIP_PARSE']:ns[t.id]=ast.literal_eval(node.value)
defs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ['fnum','tol','classify','gap','compare','sgm','parse_scip']]
assert len(defs)==7
exec(compile(ast.Module(body=defs,type_ignores=[]),'recorded255checker-and-parser','exec'),ns)
finite,tol,classify,gap,compare,sgm,parse=[ns[k] for k in ['fnum','tol','classify','gap','compare','sgm','parse_scip']]
assert (ns['ATOL'],ns['RTOL'],ns['SHIFT'],ns['SCIP_PARSE'])==(1e-6,1e-4,1.0,2)
finished=set(ns['FINISHED'])
refs=csvrows(REF,';');pins=dict(line.split()[::-1] for line in (HERE/'data-minlplib.sha256').read_text().splitlines());assert sha(REF)==pins['instancedata.csv']
names=sorted(n.strip() for n in (HERE/'sets-full.txt').read_text().splitlines() if n.strip() and not n.startswith('#'))

raw=rawrows(DOWNLOAD/'results.jsonl');rows=csvrows(REPORT/'instances.csv')
assert len(names)==len(set(names))==len(rows)==1609 and len(raw)==3218
assert set(raw)=={(n,a) for n in names for a in ['base','cand']} and set(rows)==set(names)
assert set(cohort).issubset(names)
originraw=rawrows(ORIGIN/'results.jsonl');orows=csvrows(ORIGIN_REPORT/'instances.csv')
for n in names:
 assert {k:v for k,v in raw[n,'base'].items() if k!='raw_line'}=={k:v for k,v in originraw[n,'base'].items() if k!='raw_line'},n
 for key in rows[n]:
  if key.startswith('base_') or key in ['instance','ref_primal','ref_dual']:assert rows[n][key]==orows[n][key],(n,key)
base_lines=lambda p:[line for line in p.read_bytes().splitlines() if json.loads(line)['arm']=='base']
assert base_lines(DOWNLOAD/'results.jsonl')==base_lines(ORIGIN/'results.jsonl')
classes={};issues=[];tails=[];csvchecks=0
for (n,a),r in raw.items():
 assert 'cpu' in r and r['cpu'] is None
 cls=classify(r,refs[n]);classes[(n,a)]=cls;assert cls==rows[n][a+'_class']
 for key in ['wall','solver_time','objective','bound','nodes']:
  v=r.get(key)
  if v is not None and (not isinstance(v,(int,float)) or not math.isfinite(v)):issues.append([n,a,'invalid numeric',key])
 for key in ['wall','solver_time']:
  if r.get(key) is not None and r[key]<0:issues.append([n,a,'negative time',key])
 if r.get('nodes') is not None and (r['nodes']<0 or not float(r['nodes']).is_integer()):issues.append([n,a,'invalid nodes'])
 if not r['killed'] and r['rc']!=0 and cls!='error':issues.append([n,a,'nonzero return without error class'])
 if r['killed'] and (r['rc']!=-9 or cls in finished):issues.append([n,a,'kill inconsistency'])
 if r.get('objective') is not None and r.get('bound') is not None:
  sign=-1 if refs[n]['objsense']=='max' else 1
  if sign*(r['bound']-r['objective'])>tol(r['objective']):issues.append([n,a,'bound cuts reported incumbent'])
 for field in ['status','objective','bound','nodes']:
  assert rows[n][a+'_'+field]==('' if r.get(field) is None else str(r[field])),(n,a,field)
  csvchecks+=1
 assert rows[n][a+'_time']==str(round(r['wall'],2));csvchecks+=1
 assert rows[n][a+'_gap']==(str(round(gap(finite(r.get('objective')),finite(r.get('bound'))),6)) if cls=='limit' else '');csvchecks+=1
 assert rows[n]['ref_primal']==refs[n]['primalbound'] and rows[n]['ref_dual']==refs[n]['dualbound']
 if r.get('output_tail'):
  parsed=parse(r['output_tail']);matching={k:(parsed[k]==r.get(k)) for k in parsed}
  tails.append({'instance':n,'arm':a,'raw_line':r['raw_line'],'parsed_retained_tail':parsed,'raw_values':{k:r.get(k) for k in parsed},'matching_fields':matching,
                'limit':'Tail is truncated retained text, not necessarily full original output. A missing header in tail can prevent fallback replay.'})
counts={a:dict(collections.Counter(classes[(n,a)] for n in names)) for a in ['base','cand']}
for cls in ['solved','unverified','limit','wrong','error']:assert summary['classes'][cls]==[counts[a].get(cls,0) for a in ['base','cand']]
def point(n,a):return {**raw[(n,a)],'class':classes[(n,a)],'objective_present':finite(raw[(n,a)].get('objective')) is not None,'bound_present':finite(raw[(n,a)].get('bound')) is not None}
def ref(n):return {k:refs[n][k] for k in ['objsense','primalbound','dualbound']}
def signed(n,x):
 x=finite(x);return None if x is None else x*(-1 if refs[n]['objsense']=='max' else 1)
def neg(x):return None if x is None else -x
def change(b,c):return 'missing' if b is None and c is None else {1:'better',-1:'worse',0:'same'}[compare(b,c)]
def mean(xs):return sum(xs)/len(xs) if xs else None
gained=[n for n in names if classes[(n,'cand')] in finished and classes[(n,'base')] not in finished]
lost=[n for n in names if classes[(n,'base')] in finished and classes[(n,'cand')] not in finished]
assert gained==summary['gained'] and lost==summary['lost']
flips=[{'instance':n,'direction':'gain' if n in gained else 'loss','base':point(n,'base'),'cand':point(n,'cand'),'reference':ref(n),'in_original_cohort':n in cohort,
        'borderline':any(classes[(n,a)] in finished and raw[(n,a)]['wall']>55 for a in ['base','cand'])} for n in gained+lost]
warnings=[]
for n in names:
 if any(classes[(n,a)] in ['wrong','error'] for a in ['base','cand']):
  warnings.append({'instance':n,'reference':ref(n),'base':point(n,'base'),'cand':point(n,'cand'),
                   'new_wrong':classes[(n,'cand')]=='wrong' and classes[(n,'base')]!='wrong',
                   'new_error':classes[(n,'cand')]=='error' and classes[(n,'base')]!='error'})
wall=[];quality=[]
for n in names:
 b,c=raw[(n,'base')],raw[(n,'cand')];bw,cw=b['wall'],c['wall']
 wall.append({'instance':n,'base':point(n,'base'),'cand':point(n,'cand'),'actual_delta':cw-bw,'actual_ratio':cw/bw,'severe':cw>2*bw and cw-bw>5})
 if classes[(n,'base')]==classes[(n,'cand')]=='limit':
  ob,oc,bb,bc=[signed(n,x) for x in [b.get('objective'),c.get('objective'),b.get('bound'),c.get('bound')]];pb=signed(n,refs[n]['primalbound'])
  quality.append({'instance':n,'reference':ref(n),'base':point(n,'base'),'cand':point(n,'cand'),
                  'incumbent_change':change(ob,oc),'bound_change':change(neg(bb),neg(bc)),
                  'final_gap':[gap(ob,bb),gap(oc,bc)],'primal_gap':None if pb is None else [gap(ob,pb),gap(oc,pb)],
                  'dual_gap':None if pb is None else [gap(bb,pb),gap(bc,pb)]})
known=[q for q in quality if q['primal_gap'] is not None]
qs={'instances':len(quality),'with_reference':len(known),'incumbents':[sum(q[a]['objective_present'] for q in quality) for a in ['base','cand']],
    'final_gap':[mean([q['final_gap'][a] for q in quality]) for a in [0,1]],'primal_gap':[mean([q['primal_gap'][a] for q in known]) for a in [0,1]],
    'dual_gap':[mean([q['dual_gap'][a] for q in known]) for a in [0,1]]}
for key in ['incumbent_change','bound_change']:qs[key]={kind:sum(q[key]==kind for q in quality) for kind in ['better','worse','same','missing']}
assert qs==summary['limits']
def metric(selected):
 common=[n for n in selected if all(classes[(n,a)] in finished for a in ['base','cand'])]
 scores=[sgm([float(rows[n][a+'_time']) if classes[(n,a)] in finished else 60 for n in selected]) for a in ['base','cand']]
 both=[sgm([float(rows[n][a+'_time']) for n in common]) for a in ['base','cand']]
 return {'names':len(selected),'classes':{cls:[sum(classes[(n,a)]==cls for n in selected) for a in ['base','cand']] for cls in ['solved','unverified','limit','wrong','error']},
         'finished':[sum(classes[(n,a)] in finished for n in selected) for a in ['base','cand']],
         'sgm_csv':scores,'ratio_csv':scores[1]/scores[0],'common_count':len(common),'common_sgm_csv':[finite(x) for x in both],
         'common_ratio_csv':both[1]/both[0] if common else None}

accepted_points={n:{**originraw[n,'base'],'class':classify(originraw[n,'base'],refs[n])} for n in names}
origin_CAND_points={n:{**originraw[n,'cand'],'class':classify(originraw[n,'cand'],refs[n])} for n in names}
expected_wrong={n for n,r in accepted_points.items() if r['class']=='wrong'}
expected_error={n for n,r in accepted_points.items() if r['class']=='error'}
expected_kills={n for n in names if originraw[n,'base']['killed'] or originraw[n,'cand']['killed']}
assert len(expected_wrong)==4 and len(expected_error)==7 and len(expected_kills)==6
new_failures={a:{'wrong':[n for n in names if classes[n,a]=='wrong' and n not in expected_wrong],
                 'error':[n for n in names if classes[n,a]=='error' and n not in expected_error],
                 'kills':[n for n in names if raw[n,a]['killed'] and n not in expected_kills]} for a in ['base','cand']}
known_case_frames=[];signature_issues=[]
for n in sorted(expected_wrong|expected_error):
 prior=accepted_points[n];now={a:point(n,a) for a in ['base','cand']}
 check={a:{k:prior.get(k)==now[a].get(k) for k in ['class','status','objective','bound','nodes','rc','killed']} for a in ['base','cand']}
 if n in expected_error:
  signature='unsupported: tanh' if n.startswith('ann_') else 'unsupported: vararg expression' if n=='fuzzy' else '(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with' if n=='batchs201210m' else '(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with'
  for a in ['base','cand']:
   if signature not in now[a].get('output_tail',''):signature_issues.append([n,a,signature])
 known_case_frames.append({'instance':n,'reference':ref(n),'frozen_AB5_self_BASE':prior,**now,'all_nonclock_fields_equal_prior':check})
kill_frames=[{'instance':n,'frozen_AB5_self_BASE':accepted_points[n],'base':point(n,'base'),'cand':point(n,'cand')} for n in sorted(expected_kills|{n for n in names if raw[n,'base']['killed'] or raw[n,'cand']['killed']})]
warning_frames=[]
for (n,a),record in raw.items():
 text=record.get('output_tail','')
 if 'violation:' in text or 'solutions given by solution candidate storage are infeasible' in text:
  prior=accepted_points[n].get('output_tail','')+'\n'+origin_CAND_points[n].get('output_tail','')
  warning_frames.append({'instance':n,'arm':a,'raw_line':record['raw_line'],'current_class':classes[n,a],
    'retained_warning_lines':[x for x in text.splitlines() if 'violation:' in x or 'solutions given by solution candidate storage' in x],
    'prior_AB5_tail_has_same_warning_category':('violation:' in prior or 'solutions given by solution candidate storage are infeasible' in prior),
    'interpretation':'Retained initial solution-candidate rejection before presolving in a limited/killed model; not a reported final feasible incumbent or infeasibility certificate.'})
blockers={'scalar_process':issues,'new_failure_names_against_accepted_AB5':new_failures,'changed_known_error_signatures':signature_issues,
 'unmatched_retained_warning_categories':[x for x in warning_frames if not x['prior_AB5_tail_has_same_warning_category']]}
isblocked=bool(issues or signature_issues or blockers['unmatched_retained_warning_categories'] or any(v for a in new_failures.values() for v in a.values()))
inputs=[HERE/'job-contract.json',PREP,REF,ORIGIN/'results.jsonl',ORIGIN_REPORT/'run.json',ORIGIN_REPORT/'instances.csv',DOWNLOAD/'results.jsonl',HERE/'actual-input-hashes-v1.json']+[REPORT/n for n in ['run.json','summary.json','instances.csv','report.md']]
result={'kind':'Corrected-epoch native '+JOB['feature']+' complete preserved-data audit','run_id':JOB['run_id'],'feature':JOB['feature'],'source_epoch':'scip-corrected-ab5d7f0d','candidate':NEW,'baseline':OLD,'cand_opts':JOB['cand_opts'],
 'data_provenance_gate':'PASS','correctness_gate':'UNRESOLVED' if isblocked else 'PASS within the recorded native/reference/process canary contract; inherited individual limitations remain explicit.',
 'both_arms_compared_to_frozen_AB5_self_failure_history':True,'findings_requiring_resolution':blockers,
 'actual_metadata':run,'all3218_recorded_classes_CSV_reference_scalar_process_checks':True,'all_BASE_objects_lines_and_reference_CSV_exact_frozen407792':True,
 'all_raw_CPU_explicitly_null':True,'raw_CSV_scalar_fields_verified_excluding_class':csvchecks,'counts':counts,
 'git_checker_and_native_parser':gitviews,'full_CSV_crosscheck':metric(names),'original_cohort_CSV_crosscheck':metric(cohort),'original_cohort':prep['prospective_cohort'],
 'all_gains_losses':flips,'all_wrong_error_cases':warnings,
 'known_AB5_wrong_error_frames_both_current_arms':known_case_frames,'new_failure_names_in_either_fresh_arm':new_failures,
 'all_kill_case_frames_including_recovered_BASE':kill_frames,'retained_original_point_warning_frames':warning_frames,
 'process_counts':{a:[{'rc':rc,'killed':k,'count':count} for (rc,k),count in sorted(collections.Counter((raw[n,a]['rc'],raw[n,a]['killed']) for n in names).items())] for a in ['base','cand']},
 'all_killed':{a:[point(n,a) for n in names if raw[n,a]['killed']] for a in ['base','cand']},
 'all_1609_precise_wall_pairs':wall,'severe_actual_wall_all_classes':[x for x in wall if x['severe']],
 'all_actual_wall_increases_over5':[x for x in sorted(wall,key=lambda x:x['actual_delta'],reverse=True) if x['actual_delta']>5],
 'paired_limit_summary':qs,'all_paired_limit_rows':quality,'all_adverse_rows':[x for x in quality if x['incumbent_change']=='worse' or x['bound_change']=='worse'],
 'retained_output_tail_parser_replay':tails,
 'scope_limits':['This corrected feature uses only frozen407792 BASE and current candidate data. Olda767/rejected820 data and old noise are not substituted.','Known self wrong/error/kill and startup warning frames serve individual data qualifications, never a blanket waiver.','Partial retained-tail replay is not every normal native stdout or an original final-point replay. DATA PASS is not global solver correctness.','Every outside-cohort loss, actual cost and quality deficit remains primary. The original declared cohort and matching-source self calibration remain fixed. Each feature owns its reviewed source/copy policy; no other feature policy is imported.','No source, proof, census, test, solve, variant, remote, tag, cache, default, hold, freeze or merge action is performed.'],
 'input_hashes':{str(p):sha(p) for p in inputs}}
save('audit-data.json',result)
print(json.dumps({k:result[k] for k in ['data_provenance_gate','correctness_gate','findings_requiring_resolution','counts','process_counts','full_CSV_crosscheck','paired_limit_summary']},indent=2))
print('actual_severe',len(result['severe_actual_wall_all_classes']),'over5',[(x['instance'],x['actual_delta'],x['actual_ratio']) for x in result['all_actual_wall_increases_over5']]);print('adverse',len(result['all_adverse_rows']))
