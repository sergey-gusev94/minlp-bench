"""Independent preserved Discopt binary-aliases scalar audit. No solver or remote calls."""
from pathlib import Path
import collections,csv,hashlib,importlib.util,json,math,subprocess
OUT=Path(__file__).resolve().parent
REPO=Path('/home/sgusev/worktrees/minlp-campaign-report')
REPORT=REPO/'report/data/discopt-binary-aliases/40966498449'
DOWNLOAD=Path('/home/sgusev/work/minlp-campaign/downloads/40966498449/bench-40966498449')
ORIGIN=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
PREP=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/decision-audit-preparation/40966498449/preparation-binding-v1.json')
REFERENCE=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
BENCH='255831890a6a446257916e8f9e2df039976a9456'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def gitblob(path):return subprocess.check_output(['git','-C',str(REPO),'show',BENCH+':'+path])
def write(name,value):
 p=OUT/name;text=json.dumps(value,indent=2,allow_nan=False)+'\n'
 if p.exists():assert p.read_text()==text,('immutable output mismatch',p)
 else:p.write_text(text)
assert sha(PREP)=='ee34f142d465894d9ca37d687061d44ba7a1e9835e89b8b49f99bb34da5a6ba9'
assert sha(DOWNLOAD/'results.jsonl')=='57f1ef81524b49f6921153735855715531914817a2c05e117441b112982391d9'
assert sha(REPORT/'run.json')=='55a9887df3bc3bc8904980831b640df7fc6b1955b7e91440d5bdff68666ff432'
write('initial-input-bindings.json',{'run':40966498449,'sha256':{str(p):sha(p) for p in [REPORT/n for n in ('run.json','summary.json','instances.csv','report.md')]+[DOWNLOAD/'results.jsonl']}})
prep=json.loads(PREP.read_text());run=json.loads((REPORT/'run.json').read_text());summary=json.loads((REPORT/'summary.json').read_text());checks={}
for label,role in {**prep['roles'],**prep['shared_immutable_metadata_roles']}.items():checks['preparation_role:'+label]=sha(role['snapshot_path'])==role['sha256']
for name in ('summary.json','instances.csv','report.md','run.json'):checks['report_download_bytes:'+name]=(REPORT/name).read_bytes()==(DOWNLOAD/name).read_bytes()
for label,path in (('checker-bench-25583189.py','bench.py'),('discopt-worker-25583189.py','solvers/discopt_worker.py')):
 p=OUT/label;blob=gitblob(path)
 if p.exists():assert p.read_bytes()==blob
 else:p.write_bytes(blob)
spec=importlib.util.spec_from_file_location('recorded_separable_checker',OUT/'checker-bench-25583189.py');bench=importlib.util.module_from_spec(spec);spec.loader.exec_module(bench)
assert (bench.ATOL,bench.RTOL,bench.SHIFT)==(1e-6,1e-4,1)
names=gitblob('sets/full.txt').decode().split();checks['pinned1609_unique_names']=len(names)==len(set(names))==1609
refpin=next(line.split()[0] for line in gitblob('data/minlplib.sha256').decode().splitlines() if line.split()[-1]=='instancedata.csv');checks['reference_matches_Git_pin']=sha(REFERENCE)==refpin
with REFERENCE.open() as f:reference={r['name']:r for r in csv.DictReader(f,delimiter=';')}
checks['all_set_references_present']=set(names)<=reference.keys()
rows=[];records={};duplicate=[];lines={}
for line,text in enumerate((DOWNLOAD/'results.jsonl').read_text().splitlines(),1):
 r=json.loads(text);key=(r['name'],r['arm'])
 if key in records:duplicate.append(key)
 records[key]=r;lines[key]=line;rows.append(r)
checks['exact3218_unique_twoarm_records']=len(rows)==len(records)==3218 and not duplicate and set(records)=={(n,a) for n in names for a in ('base','cand')}
checks['cpu_explicit_null_all3218']=all('cpu' in r and r['cpu'] is None for r in rows)
checks['actual_profile_matches_preparation']=all(run.get(k)==v for k,v in {'solver':'discopt','set':'full','time_limit':60.0,'workers':24,'cpus':None,'memory_mb':16000,'bench_commit':BENCH,'shift':1.0}.items())
checks['actual_source_options_exact']=run['arms']['base']['sha']==prep['baseline'] and run['arms']['base']['opts']=={} and run['arms']['cand']['sha']==prep['candidate'] and run['arms']['cand']['opts']=={'DISCOPT_BINARY_ALIASES':'1'}
originrun=json.loads((ORIGIN/'run.json').read_text());originbase={r['name']:r for r in map(json.loads,(ORIGIN/'results.jsonl').read_text().splitlines()) if r['arm']=='base'}
checks['origin_same_profile_source_options']=all(run.get(k)==originrun.get(k) for k in ('solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit')) and originrun['arms']['base']['sha']==run['arms']['base']['sha'] and originrun['arms']['base']['opts']=={}
checks['actual_reuse_origin_matches']=run['base_reused_from']=={'run':originrun['dir'],'measured':originrun['finished']} and originrun.get('base_reused_from') is None
base_raw_diff=[n for n in names if records[n,'base']!=originbase.get(n)];checks['all1609_BASE_raw_objects_exact_origin']=not base_raw_diff
actual_base_lines={json.loads(line)['name']:line for line in (DOWNLOAD/'results.jsonl').read_text().splitlines() if json.loads(line)['arm']=='base'};origin_base_lines={json.loads(line)['name']:line for line in (ORIGIN/'results.jsonl').read_text().splitlines() if json.loads(line)['arm']=='base'};base_line_diff=[n for n in names if actual_base_lines[n]!=origin_base_lines[n]];checks['all1609_BASE_raw_lines_exact_origin']=not base_line_diff
actual_base_byte_lines={json.loads(line)['name']:line for line in (DOWNLOAD/'results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base'}
origin_base_byte_lines={json.loads(line)['name']:line for line in (ORIGIN/'results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base'}
base_byte_diff=[n for n in names if actual_base_byte_lines[n]!=origin_base_byte_lines[n]]
checks['all1609_BASE_ORIGINAL_BYTES_including_terminators_exact_origin']=not base_byte_diff

with (REPORT/'instances.csv').open(newline='') as f:csvrows=list(csv.DictReader(f))
with (ORIGIN/'instances.csv').open(newline='') as f:origincsv={r['instance']:r for r in csv.DictReader(f)}
csvmap={r['instance']:r for r in csvrows};checks['CSV1609_unique_names']=len(csvrows)==len(csvmap)==1609 and set(csvmap)==set(names)
basecols=['instance','ref_primal','ref_dual']+[f'base_{k}' for k in ('class','status','time','objective','bound','gap','nodes')]
basecsvdiff=[{'instance':n,'field':k,'actual':csvmap[n][k],'origin':origincsv[n][k]} for n in names for k in basecols if csvmap[n][k]!=origincsv[n][k]];checks['all16090_BASE_CSV_reference_fields_exact_origin']=not basecsvdiff
classes={};counts={a:collections.Counter() for a in ('base','cand')};csvissues=[];recordissues=[];ownpairissues=[]
for r in rows:
 n,arm=r['name'],r['arm'];ref=reference[n];klass=bench.classify(r,ref);classes[n,arm]=klass;counts[arm][klass]+=1
 for field in ('name','arm','cpu','wall','rc','killed','status','objective','bound','nodes'):
  if field not in r:recordissues.append([n,arm,'missing_field',field])
 if type(r['rc']) is not int or type(r['killed']) is not bool:recordissues.append([n,arm,'process_types'])
 if r['killed'] and r['rc']!=-9:recordissues.append([n,arm,'kill_without_SIGKILL'])
 if r['rc']!=0 and not r['killed'] and klass!='error':recordissues.append([n,arm,'nonzero_nonkilled_noterror'])
 for field in ('wall','objective','bound','nodes','load_time','solver_time'):
  v=r.get(field)
  if v is not None and (type(v) not in (float,int) or not math.isfinite(v)):recordissues.append([n,arm,'nonfinite_or_invalid_scalar',field,repr(v)])
  if field in ('wall','nodes','load_time','solver_time') and v is not None and v<0:recordissues.append([n,arm,'negative_scalar',field])
 if r.get('nodes') is not None and int(r['nodes'])!=r['nodes']:recordissues.append([n,arm,'fractional_nodes'])
 if not r['killed']:
  if r.get('milp_concurrent_cross')!='0':recordissues.append([n,arm,'MILP_cross_marker'])
  if r.get('discopt_version')!='0.9.1.dev0':recordissues.append([n,arm,'unexpected_version_marker'])
 sign=-1 if ref.get('objsense')=='max' else 1
 obj,bnd=bench.fnum(r.get('objective')),bench.fnum(r.get('bound'))
 if obj is not None and bnd is not None and sign*bnd>sign*obj+bench.tol(obj):ownpairissues.append([n,arm,'bound_exceeds_own_incumbent',obj,bnd])
 if r.get('solver_time') is not None and r.get('load_time') is not None and r['solver_time']+r['load_time']>r['wall']+0.1:recordissues.append([n,arm,'reported_times_exceed_process_wall'])
 expected={'class':klass,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(bench.gap(obj,bnd),6) if klass=='limit' else None}
 for field,want in expected.items():
  want='' if want is None else str(want)
  if csvmap[n][arm+'_'+field]!=want:csvissues.append([n,arm,field,csvmap[n][arm+'_'+field],want])
 for field in ('primal','dual'):
  if csvmap[n]['ref_'+field]!=ref[field+'bound']:csvissues.append([n,'reference_'+field])
checks['all3218_recorded_classes_match_CSV']=not any(len(x)>2 and x[2]=='class' for x in csvissues)
checks['all22526_raw_CSV_fields_and_reference_pairs_match']=not csvissues
checks['all_scalar_process_marker_contracts_pass']=not recordissues
checks['all_own_incumbent_bound_pairs_consistent']=not ownpairissues
checks['summary_class_counts_match']=all(summary['classes'][k]==[counts[a][k] for a in ('base','cand')] for k in ('solved','unverified','limit','wrong','error'))
def minvalue(n,v):
 v=bench.fnum(v)
 return None if v is None else -v if reference[n].get('objsense')=='max' else v
def pair(n):return {'instance':n,'reference':{k:reference[n].get(k) for k in ('objsense','primalbound','dualbound')},**{a:{**records[n,a],'class':classes[n,a],'raw_line':lines[n,a]} for a in ('base','cand')}}
newwrong=[n for n in names if classes[n,'cand']=='wrong' and classes[n,'base']!='wrong'];newerror=[n for n in names if classes[n,'cand']=='error' and classes[n,'base']!='error']
wrong=sorted(n for n in names if 'wrong' in(classes[n,'base'],classes[n,'cand']));errors=sorted(n for n in names if 'error' in(classes[n,'base'],classes[n,'cand']));gained=sorted(n for n in names if classes[n,'cand'] in bench.FINISHED and classes[n,'base'] not in bench.FINISHED);lost=sorted(n for n in names if classes[n,'base'] in bench.FINISHED and classes[n,'cand'] not in bench.FINISHED)
checks['summary_wrong_gain_loss_match']=summary['wrong']==wrong and summary['gained']==gained and summary['lost']==lost
kills={a:[n for n in names if records[n,a]['killed']] for a in ('base','cand')};checks['summary_kill_counts_match']=summary['killed']==[len(kills[a]) for a in ('base','cand')]
newkills=sorted(set(kills['cand'])-set(kills['base']))
checks['no_unqualified_new_candidate_kill_names']=not newkills
sgm=[bench.sgm([records[n,a]['wall'] if classes[n,a] in bench.FINISHED else run['time_limit'] for n in sorted(names)]) for a in ('base','cand')];checks['raw_shifted_means_match_summary']=all(math.isclose(x,y,rel_tol=1e-14,abs_tol=1e-14) for x,y in zip(sgm,summary['sgm']))
lim=sorted(n for n in names if classes[n,'base']==classes[n,'cand']=='limit');known=[n for n in lim if minvalue(n,reference[n].get('primalbound')) is not None]
obj={a:{n:minvalue(n,records[n,a]['objective']) for n in lim} for a in ('base','cand')};bnd={a:{n:minvalue(n,records[n,a]['bound']) for n in lim} for a in ('base','cand')};pref={n:minvalue(n,reference[n].get('primalbound')) for n in known}
def mean(xs):return sum(xs)/len(xs) if xs else None
def neg(v):return None if v is None else -v
def changes(pairs):
 counted=[bench.compare(b,c) for b,c in pairs if b is not None or c is not None]
 return {'better':counted.count(1),'worse':counted.count(-1),'same':counted.count(0),'missing':len(pairs)-len(counted)}
limits={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(obj[a][n] is not None for n in lim) for a in ('base','cand')],'final_gap':[mean([bench.gap(obj[a][n],bnd[a][n]) for n in lim]) for a in ('base','cand')],'primal_gap':[mean([bench.gap(obj[a][n],pref[n]) for n in known]) for a in ('base','cand')],'dual_gap':[mean([bench.gap(bnd[a][n],pref[n]) for n in known]) for a in ('base','cand')],'incumbent_change':changes([(obj['base'][n],obj['cand'][n]) for n in lim]),'bound_change':changes([(neg(bnd['base'][n]),neg(bnd['cand'][n])) for n in lim])}
checks['all_paired_limit_summary_entries_match']=limits==summary['limits']
cohort=Path(prep['roles']['original147_structural_cohort']['snapshot_path']).read_text().split()
checks['original147_exposure_preserved_exactly']=len(cohort)==len(set(cohort))==prep['prospective_cohort']['count']==147 and cohort==prep['prospective_cohort']['names'] and set(cohort)<=set(names) and Path(prep['roles']['original147_structural_cohort']['snapshot_path']).read_bytes()==Path(prep['roles']['versioned_declaration_affected']['snapshot_path']).read_bytes()
checks['separate13_is_not_selector']=prep['source_admission_diagnostic']['count']==13 and prep['prospective_cohort']['later_refusals_remain'] and prep['prospective_cohort']['no_admission_activation_or_outcome_inference']
checks['prepared_ready_source_and_sole_flag_roles']=all((lambda q:q['commit']==prep['candidate'] and q['baseline']==prep['baseline'] and q['cand_opts']==prep['cand_opts'])(json.loads(Path(prep['roles'][n]['snapshot_path']).read_text())) for n in ('observed_later_submitted_ready','declaration_dispatching_ready'))
OP=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/execution/preservation-40966498449.json')
assert sha(OP)=='453e5f3a9637b79a821edba292f23adc22dd11ef05986debc0dc1d29077e269b'
op=json.loads(OP.read_text())
checks['OP_closed_files_and_actual_metadata_match']=op['run_metadata']==run and all(sha(f['downloaded_path'])==f['sha256'] for f in op['files'])
allwalls=[];severe=[];flips=[];limrows=[]
labels={1:'better',-1:'worse',0:'same'}
for n in sorted(names):
 b,c=records[n,'base'],records[n,'cand'];entry={'instance':n,'base':b,'cand':c,'base_class':classes[n,'base'],'cand_class':classes[n,'cand'],'delta':c['wall']-b['wall'],'ratio':c['wall']/b['wall'] if b['wall'] else None,'severe':c['wall']>2*b['wall'] and c['wall']-b['wall']>5};allwalls.append(entry)
 if entry['severe']:severe.append(entry)
 if n in gained+lost:flips.append({**pair(n),'borderline':any(classes[n,a] in bench.FINISHED and records[n,a]['wall']>55 for a in ('base','cand'))})
 if n in lim:
  ipair=(obj['base'][n],obj['cand'][n]);bpair=(neg(bnd['base'][n]),neg(bnd['cand'][n]));inc='missing' if all(v is None for v in ipair) else labels[bench.compare(*ipair)];bound='missing' if all(v is None for v in bpair) else labels[bench.compare(*bpair)]
  limrows.append({**pair(n),'incumbent_change':inc,'bound_change':bound,'final_gap':[bench.gap(obj[a][n],bnd[a][n]) for a in ('base','cand')],'primal_gap':[bench.gap(obj[a][n],pref[n]) for a in ('base','cand')] if n in pref else None,'dual_gap':[bench.gap(bnd[a][n],pref[n]) for a in ('base','cand')] if n in pref else None})
adverse=[r for r in limrows if 'worse' in(r['incumbent_change'],r['bound_change'])]
def score(selected, use_csv):
 selected=sorted(selected);both=[n for n in selected if all(classes[n,a] in bench.FINISHED for a in ('base','cand'))]
 values=[bench.sgm([float(csvmap[n][a+'_time']) if use_csv and classes[n,a] in bench.FINISHED else records[n,a]['wall'] if classes[n,a] in bench.FINISHED else 60.0 for n in selected]) for a in ('base','cand')]
 common=[bench.sgm([float(csvmap[n][a+'_time']) if use_csv else records[n,a]['wall'] for n in both]) if both else None for a in ('base','cand')]
 return {'instances':len(selected),'finished':[sum(classes[n,a] in bench.FINISHED for n in selected) for a in ('base','cand')],'sgm':values,'ratio':values[1]/values[0],'common_finished':len(both),'common_sgm':common,'common_ratio':common[1]/common[0] if common[0] else None}
score_bases={'precise_raw_wall_summary_check':{'full':score(names,False),'original147':score(cohort,False)},'official_CSV_rounded_performance':{'full':score(names,True),'original147':score(cohort,True)},'basis_note':'Unfinished cases are charged60; shifted means subtract1 before ratios. Precise uncapped raw walls are used for elapsed costs/severe checks. The two score bases are distinct.'}
record={'scope':'Full preserved Discopt scalar/reference/class/process/cache audit only. No source/proof review, solver/test/probe, remote action, feature decision or causal claim.','run':40966498449,'result':'PASS' if all(checks.values()) and not newwrong and not newerror else 'UNRESOLVED','checks':checks,'actual_run_metadata':run,'checker_contract':{'object':BENCH+':bench.py','worker_object':BENCH+':solvers/discopt_worker.py','ATOL':bench.ATOL,'RTOL':bench.RTOL,'SHIFT':bench.SHIFT,'worker_schema':'The worker writes returned status/objective/bound/nodes/load_time/solver_time, version and effective MILP-cross marker. Raw JSONL is not a point-vector or complete solver-output trace. Generic version is not unique commit identity.','ordinary_solver_full_output_or_points_available':False},'counts':{a:dict(counts[a]) for a in ('base','cand')},'new_candidate_wrong_names':newwrong,'new_candidate_error_names':newerror,'all_wrong_error_pairs':[pair(n) for n in sorted(set(wrong+errors))],'unverified_pairs':[pair(n) for n in names if 'unverified' in(classes[n,'base'],classes[n,'cand'])],'process':{'rc_kill_counts':{a:[{'rc':rc,'killed':kill,'count':count} for (rc,kill),count in sorted(collections.Counter((records[n,a]['rc'],records[n,a]['killed']) for n in names).items())] for a in ('base','cand')},'status_counts':{a:dict(collections.Counter(str(records[n,a]['status']) for n in names)) for a in ('base','cand')},'kills':{a:[pair(n) for n in kills[a]] for a in ('base','cand')},'new_killed_names':sorted(set(kills['cand'])-set(kills['base'])),'no_longer_killed_names':sorted(set(kills['base'])-set(kills['cand'])),'schema_scalar_marker_issues':recordissues,'own_incumbent_bound_issues':ownpairissues},'CSV_issues':csvissues,'BASE_identity':{'origin':40616068911,'all1609_raw_differences':base_raw_diff,'all1609_raw_line_differences':base_line_diff,'original_byte_line_including_terminator_differences':base_byte_diff,'all16090_CSV_reference_differences':basecsvdiff,'role':'One earlier fresh BASE observation, reused once for this comparison. Origin frontier CAND and historical48worker reference are not this baseline sample.'},'prospective_cohort':{'names':cohort,'count':147,'interpretation':prep['prospective_cohort']['kind'],'definition':prep['prospective_cohort']['rule'],'separate_source_diagnostic':prep['source_admission_diagnostic'],'activation_limit':'147 exposure includes refusals. Diagnostic13 is not a performance selector or runtime activation telemetry; full1609 remain primary.'},'score_bases':score_bases,'paired_limit_summary':limits,'directional_adverse_count':len(adverse),'finished_flips':flips,'severe_uncapped_wall_regression_names':[x['instance'] for x in severe],'preparation_roles_limit':{'shared_role_limit':prep['shared_role_limit'],'historical_afc':prep['historical_afc']['scope'],'current_707':prep['qualified_707_metadata']},'input_sha256':{str(p):sha(p) for p in (OP,Path(__file__),PREP,REPORT/'run.json',REPORT/'summary.json',REPORT/'instances.csv',REPORT/'report.md',DOWNLOAD/'results.jsonl',ORIGIN/'run.json',ORIGIN/'results.jsonl',ORIGIN/'instances.csv',REFERENCE,OUT/'checker-bench-25583189.py',OUT/'discopt-worker-25583189.py')},'limits':['One observation per arm with stored earlier BASE; no independence, distribution or causal interpretation.','Original147 structural exposure, including refusals, stays distinct from diagnostic13 and full1609 primary. No measured source route/admission/activation/inactivity or zero-overhead inference.','No source-file/theorem requalification or original-point feasibility proof.','No source/PR/default/ON-OFF/merge/server/tag/hold action is performed or authorized.','Historical selected42 and earlier native/Discopt aliases packets remain unchanged; no imported SCIP failure/process disposition.']}
write('classification-reader.json',record);write('all-1609-walls.json',allwalls);write('paired-limit-all-999.json',limrows);write('paired-limit-directional-adverse.json',adverse);write('uncapped-wall-regressions.json',severe)
print(json.dumps({'checks_pass':sum(checks.values()),'checks_total':len(checks),'failed_checks':[k for k,v in checks.items() if not v],'result':record['result'],'classes':record['counts'],'new_wrong':newwrong,'new_error':newerror,'prospective_cohort_count':len(cohort),'severe_names':record['severe_uncapped_wall_regression_names'],'score_bases':score_bases,'paired_limit_summary':limits,'directional_adverse_count':len(adverse)},indent=2))
