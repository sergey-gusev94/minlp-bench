#!/usr/bin/env python3
"""Audit the preserved new Discopt aliases follow-up; no source or solver action."""
import ast
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
CAMPAIGN=Path('/home/sgusev/work/minlp-campaign')
FEATURE=CAMPAIGN/'no-port-followup-20261029/discopt-aliases/revision-707e3597'
PREP=FEATURE/'decision-audit-preparation/40966498449/preparation-binding-v1.json'
RUN=CAMPAIGN/'downloads/40966498449/bench-40966498449'
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-aliases/40966498449')
ORIGIN=CAMPAIGN/'downloads/40616068911/bench-40616068911'
ORIGIN_REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-count-frontier/40616068911')
REF=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
REPO=Path('/home/sgusev/repo/minlp-bench')
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
CAND='707e35972e940c53ed439eb907aa02fabc95d846'
HARNESS='255831890a6a446257916e8f9e2df039976a9456'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_once(name,data):
 p=HERE/name;s=json.dumps(data,indent=2,allow_nan=False)+'\n'
 if p.exists():assert p.read_text()==s,p
 else:p.write_text(s)
def rawrows(path):
 out={}
 for line,text in enumerate(path.read_text().splitlines(),1):
  r=json.loads(text);key=r['name'],r['arm'];assert key not in out
  out[key]={'raw_line':line,**r}
 return out
def csvrows(path,delimiter=','):
 return {r['name' if delimiter==';' else 'instance']:r for r in csv.DictReader(path.open(),delimiter=delimiter)}

assert sha(PREP)=='ee34f142d465894d9ca37d687061d44ba7a1e9835e89b8b49f99bb34da5a6ba9'
prep=json.loads(PREP.read_text())
for group in ['roles','shared_immutable_metadata_roles']:
 for info in prep[group].values():assert sha(Path(info['snapshot_path']))==info['sha256']
cohort=Path(prep['roles']['original147_structural_cohort']['snapshot_path']).read_text().split();assert len(cohort)==len(set(cohort))==147
run=json.loads((REPORT/'run.json').read_text());origin_run=json.loads((ORIGIN_REPORT/'run.json').read_text());summary=json.loads((REPORT/'summary.json').read_text())
for m in [run,origin_run]:
 assert m['solver']=='discopt' and m['set']=='full' and m['time_limit']==60 and m['memory_mb']==16000
 assert m['bench_commit']==HARNESS and m['workers']==24 and m['cpus'] is None
 assert m['arms']['base']['sha']==BASE and m['arms']['base']['opts']=={}
assert run['arms']['cand']['sha']==CAND and run['arms']['cand']['opts']=={'DISCOPT_BINARY_ALIASES':'1'}
assert origin_run['base_reused_from'] is None
assert run['base_reused_from']['run'].endswith('/40616068911-discopt-full')
assert run['base_reused_from']['measured']==origin_run['finished']
assert run['results_recipe']==origin_run['results_recipe']=='ef1da1dff85c'
assert run['host']==origin_run['host'] and run['platform']==origin_run['platform']
assert sha(RUN/'results.jsonl')=='57f1ef81524b49f6921153735855715531914817a2c05e117441b112982391d9'
assert sha(REPORT/'run.json')=='55a9887df3bc3bc8904980831b640df7fc6b1955b7e91440d5bdff68666ff432'
for name in ['run.json','summary.json','instances.csv','report.md']:assert (RUN/name).read_bytes()==(REPORT/name).read_bytes()

gitviews={}
for name in ['bench.py','sets/full.txt','data/minlplib.sha256','solvers/discopt_worker.py']:
 content=subprocess.check_output(['git','show',HARNESS+':'+name],cwd=REPO)
 p=HERE/('checker-bench-25583189.py' if name=='bench.py' else name.replace('/','-'))
 if p.exists():assert p.read_bytes()==content
 else:p.write_bytes(content)
 gitviews[name]={'revision':HARNESS,'sha256':hashlib.sha256(content).hexdigest()}
tree=ast.parse((HERE/'checker-bench-25583189.py').read_text());ns={'math':math}
for n in tree.body:
 if isinstance(n,ast.Assign) and len(n.targets)==1:
  t=n.targets[0]
  if isinstance(t,ast.Tuple) and [x.id for x in t.elts]==['ATOL','RTOL']:ns['ATOL'],ns['RTOL']=ast.literal_eval(n.value)
  elif isinstance(t,ast.Name) and t.id in ['SHIFT','FINISHED']:ns[t.id]=ast.literal_eval(n.value)
defs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ['fnum','tol','classify','gap','compare','sgm']]
assert len(defs)==6
exec(compile(ast.Module(body=defs,type_ignores=[]),'recorded255-checker','exec'),ns)
finite,tol,classify,gap,compare,sgm=[ns[x] for x in ['fnum','tol','classify','gap','compare','sgm']]
assert (ns['ATOL'],ns['RTOL'],ns['SHIFT'])==(1e-6,1e-4,1.0)
finished=set(ns['FINISHED']);refs=csvrows(REF,';');pins=dict(line.split()[::-1] for line in (HERE/'data-minlplib.sha256').read_text().splitlines());assert sha(REF)==pins['instancedata.csv']
names=sorted(x.strip() for x in (HERE/'sets-full.txt').read_text().splitlines() if x.strip() and not x.startswith('#'))
raw=rawrows(RUN/'results.jsonl');originraw=rawrows(ORIGIN/'results.jsonl');rows=csvrows(REPORT/'instances.csv');orows=csvrows(ORIGIN_REPORT/'instances.csv')
assert len(names)==len(set(names))==len(rows)==1609 and len(raw)==3218
assert set(cohort)<=set(names)
assert set(rows)==set(names) and set(raw)=={(n,a) for n in names for a in ['base','cand']}
for n in names:
 assert {k:v for k,v in raw[(n,'base')].items() if k!='raw_line'}=={k:v for k,v in originraw[(n,'base')].items() if k!='raw_line'}
 for key in rows[n]:
  if key.startswith('base_') or key in ['instance','ref_primal','ref_dual']:assert rows[n][key]==orows[n][key],(n,key)
base_lines=lambda p:[line for line in p.read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base']
assert base_lines(RUN/'results.jsonl')==base_lines(ORIGIN/'results.jsonl')
assert len(json.loads(Path(prep['roles']['unchanged_source_admission_prefix_diagnostic']['snapshot_path']).read_text())['source_admissions'])==13
classes={};issues=[];csvchecks=0
for (n,a),r in raw.items():
 assert 'cpu' in r and r['cpu'] is None
 cls=classify(r,refs[n]);classes[(n,a)]=cls;assert cls==rows[n][a+'_class']
 for key in ['wall','load_time','solver_time','objective','bound','nodes']:
  v=r.get(key)
  if v is not None and (not isinstance(v,(int,float)) or isinstance(v,bool) or not math.isfinite(v)):issues.append([n,a,'invalid scalar',key])
 for key in ['wall','load_time','solver_time']:
  if r.get(key) is not None and r[key]<0:issues.append([n,a,'negative time',key])
 if r.get('nodes') is not None and (r['nodes']<0 or not float(r['nodes']).is_integer()):issues.append([n,a,'invalid nodes'])
 if not r['killed'] and r['rc']!=0:issues.append([n,a,'nonkilled nonzero return'])
 if r['killed'] and (r['rc']!=-9 or cls in finished):issues.append([n,a,'kill/class inconsistency'])
 if r.get('objective') is not None and r.get('bound') is not None:
  sign=-1 if refs[n]['objsense']=='max' else 1
  if sign*(r['bound']-r['objective'])>tol(r['objective']):issues.append([n,a,'bound cuts reported incumbent'])
 for key in ['status','objective','bound','nodes']:
  assert rows[n][a+'_'+key]==('' if r.get(key) is None else str(r[key]));csvchecks+=1
 assert rows[n][a+'_time']==str(round(r['wall'],2));csvchecks+=1
 assert rows[n][a+'_gap']==(str(round(gap(finite(r.get('objective')),finite(r.get('bound'))),6)) if cls=='limit' else '');csvchecks+=1
 assert rows[n]['ref_primal']==refs[n]['primalbound'] and rows[n]['ref_dual']==refs[n]['dualbound']
 if not r['killed'] and (r.get('discopt_version'),r.get('milp_concurrent_cross'))!=('0.9.1.dev0','0'):issues.append([n,a,'unexpected version/cross marker'])
assert issues==[]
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
lost=[n for n in names if classes[(n,'base')] in finished and classes[(n,'cand')] not in finished];assert gained==summary['gained'] and lost==summary['lost']
flips=[{'instance':n,'direction':'gain' if n in gained else 'loss','base':point(n,'base'),'cand':point(n,'cand'),'reference':ref(n),
        'in_original_cohort':n in cohort,'borderline':any(classes[(n,a)] in finished and raw[(n,a)]['wall']>55 for a in ['base','cand'])} for n in gained+lost]
wall=[];quality=[]
for n in names:
 b,c=raw[(n,'base')],raw[(n,'cand')];bw,cw=b['wall'],c['wall']
 wall.append({'instance':n,'base':point(n,'base'),'cand':point(n,'cand'),'delta':cw-bw,'ratio':cw/bw,'severe':cw>2*bw and cw-bw>5})
 if classes[(n,'base')]==classes[(n,'cand')]=='limit':
  ob,oc,bb,bc=[signed(n,x) for x in [b.get('objective'),c.get('objective'),b.get('bound'),c.get('bound')]];pb=signed(n,refs[n]['primalbound'])
  quality.append({'instance':n,'reference':ref(n),'base':point(n,'base'),'cand':point(n,'cand'),
                  'incumbent_change':change(ob,oc),'bound_change':change(neg(bb),neg(bc)),
                  'final_gap':[gap(ob,bb),gap(oc,bc)],'primal_gap':None if pb is None else [gap(ob,pb),gap(oc,pb)],
                  'dual_gap':None if pb is None else [gap(bb,pb),gap(bc,pb)]})
known=[x for x in quality if x['primal_gap'] is not None]
qs={'instances':len(quality),'with_reference':len(known),'incumbents':[sum(q[a]['objective_present'] for q in quality) for a in ['base','cand']],
    'final_gap':[mean([q['final_gap'][i] for q in quality]) for i in [0,1]],'primal_gap':[mean([q['primal_gap'][i] for q in known]) for i in [0,1]],'dual_gap':[mean([q['dual_gap'][i] for q in known]) for i in [0,1]]}
for key in ['incumbent_change','bound_change']:qs[key]={kind:sum(x[key]==kind for x in quality) for kind in ['better','worse','same','missing']}
assert qs==summary['limits']
def metric(selected):
 if not selected:return {'instances':0,'counts':{cls:[0,0] for cls in ['solved','unverified','limit','wrong','error']},'finished':[0,0],'sgm_csv':[None,None],'ratio_csv':None,'common_finished':0,'common_sgm_csv':[None,None],'common_ratio_csv':None,'noise_ratio':None,'interpretation':'Empty original prospective cohort; ratios are N/A, all1609 full rows remain mandatory.'}
 common=[n for n in selected if all(classes[(n,a)] in finished for a in ['base','cand'])]
 scores=[sgm([float(rows[n][a+'_time']) if classes[(n,a)] in finished else 60 for n in selected]) for a in ['base','cand']]
 both=[sgm([float(rows[n][a+'_time']) for n in common]) for a in ['base','cand']]
 return {'instances':len(selected),'counts':{cls:[sum(classes[(n,a)]==cls for n in selected) for a in ['base','cand']] for cls in ['solved','unverified','limit','wrong','error']},
         'finished':[sum(classes[(n,a)] in finished for n in selected) for a in ['base','cand']],
         'sgm_csv':scores,'ratio_csv':scores[1]/scores[0],'common_finished':len(common),'common_sgm_csv':[finite(x) for x in both],
         'common_ratio_csv':both[1]/both[0] if common else None}
control=CAMPAIGN/'downloads/40644002760/recovered-by-40655812264/original/results.jsonl';controlraw=rawrows(control)
control2=CAMPAIGN/'downloads/40771856920/bench-40771856920/results.jsonl';control2raw=rawrows(control2)
source_failures={arm:{kind:[n for n in names if classes[(n,arm)]==kind] for kind in ['wrong','error']} for arm in ['base','cand']}
newkill={arm:[n for n in names if raw[(n,arm)]['killed'] and not originraw[(n,'base')]['killed']] for arm in ['base','cand']}
process_context=[{'instance':n,'current':{arm:point(n,arm) for arm in ['base','cand']},'origin_both_arms':{arm:originraw[(n,arm)] for arm in ['base','cand']}} for n in sorted(set(n for arm in newkill for n in newkill[arm]))]
retained_tails=[{'instance':n,'arm':arm,'raw_line':r['raw_line'],'record':point(n,arm)} for (n,arm),r in raw.items() if 'output_tail' in r]
inputs=[PREP,REF,control,control2,ORIGIN/'results.jsonl',ORIGIN_REPORT/'run.json',ORIGIN_REPORT/'instances.csv',RUN/'results.jsonl',HERE/'actual-input-hashes-v1.json']+[REPORT/n for n in ['run.json','summary.json','instances.csv','report.md']]
result={'scope':'Read-only full preserved data audit; no feature recommendation, source cause or operation.',
        'run_id':40966498449,'candidate':CAND,'baseline':BASE,'cand_opts':{'DISCOPT_BINARY_ALIASES':'1'},'metadata':run,
        'data_audit_gate':'UNRESOLVED' if any(newkill.values()) else 'PASS','initial_mechanical_screen':{'newkill_vs_fixed_origin_BASE874':newkill,'scalar_process_issues':issues},'new_wrong_error_names':source_failures,'current_new_process_context':process_context,'all_retained_output_tails':retained_tails,'all_3218_classes_match_recorded_checker':True,'all_1609_BASE_raw_objects_and_all_BASE_CSV_fields_exact_origin':True,
        'all_raw_CPU_explicitly_null':True,'all_CSV_reference_pairs_match':True,'raw_CSV_scalar_fields_checked_excluding_class':csvchecks,
        'counts':counts,'scalar_process_issues':issues,'checker_git_views':gitviews,
        'process_counts':{a:[{'rc':rc,'killed':k,'count':n} for (rc,k),n in sorted(collections.Counter((raw[(name,a)]['rc'],raw[(name,a)]['killed']) for name in names).items())] for a in ['base','cand']},
        'all_kills':{a:[point(n,a) for n in names if raw[(n,a)]['killed']] for a in ['base','cand']},
        'unverified':[{'instance':n,'reference':ref(n),'base':point(n,'base'),'cand':point(n,'cand')} for n in names if any(classes[(n,a)]=='unverified' for a in ['base','cand'])],
        'gains_losses':flips,'all_1609_actual_wall_pairs':wall,'severe_actual_wall_all_classes':[x for x in wall if x['severe']],
        'largest_actual_wall_increases':sorted(wall,key=lambda x:x['delta'],reverse=True)[:15],
        'actual_wall_increases_over5':[x for x in sorted(wall,key=lambda x:x['delta'],reverse=True) if x['delta']>5],
        'paired_limit_summary':qs,'all_paired_limit_rows':quality,'all_adverse_rows':[q for q in quality if q['incumbent_change']=='worse' or q['bound_change']=='worse'],
        'full_CSV_crosscheck':metric(names),'original_cohort_CSV_crosscheck':metric(cohort),'original_cohort':prep['prospective_cohort'],
        'source_qualification_scope':'The original147 structural exposure screen remains distinct from13 clock-disabled source-admission diagnostics. Full1609 is primary. Current exact707 reviews/activation/OFF qualifications are reused as metadata only. The oldafc source withdrawal and measurement are retained separately, with no outcome/cure or process-waiver transfer. Own Discopt alias/private-model/original-publication/fallback rules apply; no native SCIP policy is imported. Raw records contain no complete feature activation or original point trace; no global inactivity, zero overhead or unique timing cause is inferred.',
        'input_hashes':{str(p):sha(p) for p in inputs}}
write_once('audit-data.json',result)
print(json.dumps({k:result[k] for k in ['data_audit_gate','counts','process_counts','full_CSV_crosscheck','original_cohort_CSV_crosscheck','paired_limit_summary']},indent=2))
print('severe',[(x['instance'],x['delta'],x['ratio']) for x in result['severe_actual_wall_all_classes']]);print('adverse',len(result['all_adverse_rows']))
print('newkill',newkill);print('gains_losses',[(x['instance'],x['direction'],x['in_original_cohort'],x['borderline']) for x in flips])
