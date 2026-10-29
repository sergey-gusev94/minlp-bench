"""Independent immutable ROOT metrics for separate Discopt aliases40957509506; no solves/judgment."""
from pathlib import Path
from decimal import Decimal,InvalidOperation
import collections,csv,datetime,hashlib,importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
C=Path('/home/sgusev/work/minlp-campaign');T=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;R=T/'report/data/discopt-binary-aliases/40957509506';OR=T/'report/data/discopt-count-frontier/40616068911';N=T/'report/data/discopt-baseline/40441271447'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();B='8740242d1688072bd9b444cc106a5b2370ccad86';H='afc3234cb8615c9b0d3f06a936f331dda359a23e';HAR='255831890a6a446257916e8f9e2df039976a9456'
assert not (O/'root-metrics-prejudgment-v1.json').exists(),'Immutable metrics exist; no overwrite.'
prep=json.loads((O/'metadata-preparation-v1.json').read_text());assert sha(O/'metadata-preparation-v1.json')=='ac3b219d03e96318eef55f6b094d13dfe300fa59195f40b23828a38f0e2b263d'
for p,h in prep['input_hashes'].items():assert sha(p)==h,p
hp=O/'analyzer-source-cf8266b5.py';assert sha(hp)=='cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c'
spec=importlib.util.spec_from_file_location('unchanged_analyzer',hp);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
run,summary,rows=m.read_run(R);byname={r['instance']:r for r in rows};assert len(rows)==1609
assert run['solver']=='discopt' and run['set']=='full' and run['time_limit']==60 and run['workers']==24 and run['cpus'] is None and run['memory_mb']==16000 and run['shift']==1 and run['bench_commit']==HAR
assert run['arms']['base']['sha']==B and run['arms']['cand']['sha']==H and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_BINARY_ALIASES':'1'}
raw_path=C/'downloads/40957509506/bench-40957509506/results.jsonl';assert sha(raw_path)=='0f32e0e47aa3f7a3667a2e0612428010d0adb0388a881edf5fc6d4237983f80d'
lines=raw_path.read_text().splitlines();raw={(r['name'],r['arm']):r for r in map(json.loads,lines)};precise={(r['name'],r['arm']):r for r in (json.loads(line,parse_float=Decimal) for line in lines)};line_no={(r['name'],r['arm']):i for i,r in enumerate(map(json.loads,lines),1)}
assert len(lines)==len(raw)==3218 and set(raw)=={(n,a) for n in byname for a in ['base','cand']} and all('cpu' in r and r['cpu'] is None for r in raw.values())
origin=json.loads((OR/'run.json').read_text());ob={r['instance']:r for r in csv.DictReader((OR/'instances.csv').open())};orp=C/'downloads/40616068911/bench-40616068911/results.jsonl';orr={(r['name'],r['arm']):r for r in map(json.loads,orp.read_text().splitlines())}
assert run['base_reused_from']=={'run':origin['dir'],'measured':origin['finished']} and origin['base_reused_from'] is None and origin['arms']['base']['sha']==B
assert all(run[k]==origin[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','shift','bench_commit','results_recipe','host','platform'])
bfields=[k for k in rows[0] if k.startswith('base_')]+['instance','ref_primal','ref_dual'];assert len(bfields)==10
bcsvdiff=[n for n in byname if any(byname[n][k]!=ob[n][k] for k in bfields)];brawdiff=[n for n in byname if raw[n,'base']!=orr[n,'base']];assert not bcsvdiff and not brawdiff
current_base_lines={json.loads(line)['name']:line for line in raw_path.read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base'};origin_base_lines={json.loads(line)['name']:line for line in orp.read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base'};assert current_base_lines==origin_base_lines
canon=lambda x:hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
canonical_BASE_raw=canon([raw[n,'base'] for n in sorted(byname)]);canonical_BASE_CSV=canon([{k:byname[n][k] for k in bfields} for n in sorted(byname)])
assert canonical_BASE_raw=='0bf28ae72bebaf2165d47402e197d9f1f4def6a59daa0f984431025ca7932be9'
assert canonical_BASE_CSV=='94b3cb20b24d7c89f7ee2bba95b2f8b50f0e10a5c3f54ecf1d9e30a7e62b2679'
for n,row in byname.items():
 for a in ['base','cand']:
  z=raw[n,a];assert (z.get('status') or '')==row[a+'_status'] and Decimal(format(z['wall'],'.2f'))==Decimal(row[a+'_time'])
  for k in ['objective','bound','nodes']:assert (z[k] is None and row[a+'_'+k]=='') or (z[k] is not None and Decimal(str(z[k]))==Decimal(row[a+'_'+k]))
selector=prep['original_cohort'];assert len(selector['names'])==len(set(selector['names']))==selector['count']==147 and set(selector['names'])<=set(byname)
full=m.metrics(rows,run['time_limit']);cohort=m.metrics([byname[n] for n in selector['names']],run['time_limit']);outside=m.metrics([r for r in rows if r['instance'] not in selector['names']],60)
assert full['counts']=={a:{k:summary['classes'][k][i] for k in m.CLASSES} for i,a in enumerate(['base','cand'])} and full['gained']==summary['gained'] and full['lost']==summary['lost']
noise,_,nrows=m.read_run(N);assert noise['arms']['base']['sha']==noise['arms']['cand']['sha']==B and noise['workers']==48 and noise['cpus']==list(range(48)) and noise['shift']==1 and noise['time_limit']==60 and noise['solver']=='discopt'
assert noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={} and noise['host']==run['host'] and noise['memory_mb']==run['memory_mb'];nb={r['instance']:r for r in nrows};assert set(nb)==set(byname)
bench=subprocess.check_output(['git','show',HAR+':bench.py'],cwd='/home/sgusev/repo/minlp-bench');checksums=subprocess.check_output(['git','show',HAR+':data/minlplib.sha256'],cwd='/home/sgusev/repo/minlp-bench');fullset=subprocess.check_output(['git','show',HAR+':sets/full.txt'],cwd='/home/sgusev/repo/minlp-bench')
ref_path=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv');assert sha(ref_path)==[x.split()[0] for x in checksums.decode().splitlines() if x.split()[-1]=='instancedata.csv'][0]
assert {x.split('#',1)[0].strip() for x in fullset.decode().splitlines() if x.split('#',1)[0].strip()}==set(byname)
refs={r['name']:r for r in csv.DictReader(ref_path.open(),delimiter=';')}
keys=['name','arm','cpu','wall','rc','killed','status','objective','bound','nodes','solver_time','load_time','milp_concurrent_cross','discopt_version']
def rr(n,a):return {'raw_line':line_no[n,a],**{k:raw[n,a].get(k) for k in keys}}
def val(x):
 if x in ('',None):return None
 try:v=Decimal(str(x))
 except InvalidOperation:return None
 return v if v.is_finite() else None
def eps(v):return Decimal('0.000001')+Decimal('0.0001')*max(Decimal(1),abs(v))
def cmp(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-eps(b) else -1 if c>b+eps(b) else 0
def gap(a,b):
 if a is None or b is None:return Decimal(1)
 if abs(a-b)<=eps(b):return Decimal(0)
 return Decimal(1) if a*b<0 else abs(a-b)/max(abs(a),abs(b))
label=lambda x:{1:'better',0:'same',-1:'worse'}[x]
qr={}
for n,row in byname.items():
 if row['base_class']!='limit' or row['cand_class']!='limit':continue
 sign=-1 if refs[n]['objsense']=='max' else 1
 def norm(x):
  y=val(x);return sign*y if y is not None else None
 vs={a:{k:norm(raw[n,a][k]) for k in ['objective','bound']} for a in ['base','cand']};pr=norm(refs[n]['primalbound']);bo,co=vs['base']['objective'],vs['cand']['objective'];bb,cb=vs['base']['bound'],vs['cand']['bound']
 e={'instance':n,'in_original_cohort':n in selector['names'],'sense':refs[n]['objsense'],'reference_primal':refs[n]['primalbound'],'reference_dual':refs[n]['dualbound'],'has_reference':pr is not None,'raw':{a:rr(n,a) for a in ['base','cand']},'incumbent_change':'missing' if bo is None and co is None else label(cmp(bo,co)),'bound_change':'missing' if bb is None and cb is None else label(cmp(-bb if bb is not None else None,-cb if cb is not None else None)),'final_gap':{a:float(gap(vs[a]['objective'],vs[a]['bound'])) for a in vs},'primal_gap':{a:float(gap(vs[a]['objective'],pr)) if pr is not None else None for a in vs},'dual_gap':{a:float(gap(vs[a]['bound'],pr)) if pr is not None else None for a in vs}}
 for a in ['base','cand']:assert abs(float(row[a+'_gap'])-e['final_gap'][a])<=0.500000001e-6
 e['final_gap_delta']=e['final_gap']['cand']-e['final_gap']['base'];qr[n]=e
def qs(names):
 es=[qr[n] for n in names]
 def mean(k,a):
  xs=[e[k][a] for e in es if e[k][a] is not None];return sum(xs)/len(xs) if xs else None
 return {'instances':len(es),'with_reference':sum(e['has_reference'] for e in es),'incumbents':[sum(e['raw'][a]['objective'] is not None for e in es) for a in ['base','cand']],'final_gap':[mean('final_gap',a) for a in ['base','cand']],'primal_gap':[mean('primal_gap',a) for a in ['base','cand']],'dual_gap':[mean('dual_gap',a) for a in ['base','cand']],**{k:{v:sum(e[k]==v for e in es) for v in ['better','worse','same','missing']} for k in ['incumbent_change','bound_change']}}
quality=qs(qr)
for k in ['instances','with_reference','incumbents','incumbent_change','bound_change']:assert quality[k]==summary['limits'][k]
for k in ['final_gap','primal_gap','dual_gap']:
 for x,y in zip(quality[k],summary['limits'][k]):assert abs(x-y)<1e-12
adverse=[e for e in qr.values() if e['incumbent_change']=='worse' or e['bound_change']=='worse'];qj={'scope':'Independent ROOT Decimal paired-limit reconstruction with pinned references; scalar results are not point-feasibility certification or a causal diagnosis.','summary':quality,'declared_cohort':qs([n for n in qr if n in selector['names']]),'outside_cohort':qs([n for n in qr if n not in selector['names']]),'all_rows':qr,'all_adverse_rows':adverse,'all_worse_incumbents':[e for e in qr.values() if e['incumbent_change']=='worse'],'all_weaker_bounds':[e for e in qr.values() if e['bound_change']=='worse'],'incumbent_appearances':[n for n,e in qr.items() if e['raw']['base']['objective'] is None and e['raw']['cand']['objective'] is not None],'incumbent_disappearances':[n for n,e in qr.items() if e['raw']['base']['objective'] is not None and e['raw']['cand']['objective'] is None],'finite_bound_disappearances':[n for n,e in qr.items() if e['raw']['base']['bound'] is not None and e['raw']['cand']['bound'] is None], 'finite_bound_appearances':[n for n,e in qr.items() if e['raw']['base']['bound'] is None and e['raw']['cand']['bound'] is not None], 'all_better_incumbents':[e for e in qr.values() if e['incumbent_change']=='better'], 'all_better_bounds':[e for e in qr.values() if e['bound_change']=='better']}
qp=O/'root-paired-limit-quality-v1.json'
with qp.open('x') as stream:stream.write(json.dumps(qj,indent=2)+'\n')
severe=[];over5=[]
for n in byname:
 b,c=precise[n,'base']['wall'],precise[n,'cand']['wall'];e={'instance':n,'in_original_cohort':n in selector['names'],'base_class':byname[n]['base_class'],'cand_class':byname[n]['cand_class'],'base_wall':str(b),'cand_wall':str(c),'increase_seconds':str(c-b),'ratio':str(c/b) if b else None,'raw':{a:rr(n,a) for a in ['base','cand']}}
 if c>2*b and c-b>5:severe.append(e)
 if c-b>5:over5.append(e)
over5.sort(key=lambda e:Decimal(e['increase_seconds']),reverse=True)
# Uncapped Decimal raw walls govern the strict gate; rounded CSV views stay separate.
flips=[{'instance':n,'direction':'gain' if n in full['gained'] else 'loss','borderline':n in full['borderline_flips'],'in_original_cohort':n in selector['names'],'csv':byname[n],'reference':refs[n],'raw':{a:rr(n,a) for a in ['base','cand']}} for n in full['gained']+full['lost']]

assert m.metrics(nrows,60)==prep['historical_noise']['full_metrics']
noise_cohort=m.metrics([nb[n] for n in selector['names']],60);assert noise_cohort==prep['historical_noise']['original147_metrics']
controls={};control_inputs=set()
for slot,rid in [(1,40644002760),(2,40771856920)]:
 root=T/f'report/data/discopt-baseline-control-{slot}/{rid}';cr,_,crs=m.read_run(root);cb={x['instance']:x for x in crs}
 assert cr['arms']['base']['sha']==cr['arms']['cand']['sha']==B and cr['arms']['base']['opts']==cr['arms']['cand']['opts']=={} and cr['base_reused_from']==run['base_reused_from']
 assert all(cr[k]==run[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','shift','bench_commit','results_recipe','host','platform'])
 cm=m.metrics(crs,60);cc=m.metrics([cb[n] for n in selector['names']],60)
 assert cm==prep['completed24_controls_descriptive'][str(slot)]['full'] and cc==prep['completed24_controls_descriptive'][str(slot)]['original147']
 controls[str(slot)]={'run_id':rid,'source_both_arms':B,'full':cm,'original147':cc,'original147_rows':[cb[n] for n in selector['names']],'current_completion_flip_rows':[cb[n] for n in full['gained']+full['lost']],'scope':'Completed empty-option24-worker baseline control, descriptive only. OriginBASE counts once; administrative recovery adds0. No new noise, independence, CI, causal or marginal feature-cost claim or automatic rescore.'}
 control_inputs.update(root/n for n in ['run.json','summary.json','instances.csv'])
base_linehash=hashlib.sha256(b''.join(line for line in raw_path.read_bytes().splitlines(keepends=True) if json.loads(line)['arm']=='base')).hexdigest();assert base_linehash=='e7573d9c05b4234063be427533faaf571373a110834f2e935c956a7979ac3f31'
process={a:dict(collections.Counter(f"rc={raw[n,a]['rc']};killed={raw[n,a]['killed']}" for n in byname)) for a in ['base','cand']}
inputs={*[R/n for n in ['run.json','summary.json','instances.csv','report.md']],raw_path,OR/'run.json',OR/'instances.csv',orp,N/'run.json',N/'summary.json',N/'instances.csv',ref_path,hp,O/'metadata-preparation-v1.json',Path(__file__),qp,*control_inputs,O/'preparation/peer-metadata-review-v1.json',O/'preparation/root-existing-context-reconciliation-v1.json',C/'no-port-followup-20261029/discopt-aliases/execution/preservation-40957509506.json'}
assert sha(O/'preparation/peer-metadata-review-v1.json')=='50220c34dc7c55493b8f9f74f3d0b7c0447ae2763cd71602579cc57bfb02933f'
assert sha(C/'no-port-followup-20261029/discopt-aliases/execution/preservation-40957509506.json')=='eae07ea1cc49eb3eb0b3b214dfe93eb78fcb14e167fa928e39d773e51f29902b'
roles=prep['role_snapshots']
result={'kind':'Immutable predecision ROOT metrics for one separate Discopt aliases follow-up','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'feature':'discopt-binary-aliases','run_id':40957509506,'candidate':H,'baseline':B,'candidate_option':'DISCOPT_BINARY_ALIASES=1','ROOT_numerical_reconciliation':'PASS','reference_classification_and_process_gate':'Separate complete raw checker/reference/process review; numerical reconciliation is not fullDATA or point-feasibility certification. Final raw receipts are bound additively.','recommendation':None,'new_queue_or_operator_gate':False,'input_hashes':{str(p):sha(p) for p in sorted(inputs)},'calculator':{'source':str(hp),'sha256':sha(hp),'unchanged_functions':['read_run','metrics'],'SGM':'expm1(mean(log1p(t))); finished roundedCSV walls, unfinished60; shift removed before ratio. Precise raw-wall summary scores are separate.','quality':'Independent Decimal paired-limit reconstruction with pinned reference/sense and availability','script':str(Path(__file__))},'actual_run_metadata':run,'measured_checker_reference_identity':{'harness':HAR,'bench_py_sha256':hashlib.sha256(bench).hexdigest(),'full_set_sha256':hashlib.sha256(fullset).hexdigest(),'minlplib_checksum_file_sha256':hashlib.sha256(checksums).hexdigest(),'reference_csv_sha256':sha(ref_path)},'actual_BASE_identity':{'origin_run':40616068911,'reported_reused_from':run['base_reused_from'],'origin_own_reused_from':None,'profile_recipe_host_match':True,'all1609_raw_objects_exact':True,'all1609_raw_lines_exact':True,'BASE_original_byte_lines_sha256':base_linehash,'canonical_BASE_raw_sha256':canonical_BASE_raw,'canonical_BASE_CSV_sha256':canonical_BASE_CSV,'CSV_fields':bfields,'CSV_field_comparisons':16090,'CSV_differences':bcsvdiff,'raw_differences':brawdiff},'full':full,'original_cohort':{'selector':selector,'metrics':cohort,'outside_metrics':outside,'rows':[byname[n] for n in selector['names']],'scope':'Original147 header exposure includes all refusals. Static13 admission plans are separate and never a performance selector or activation count. All1609 remain primary.'},'source_admission_diagnostic':prep['source_admission_diagnostic'],'historical48_reference':{'run_id':40441271447,'source_both_arms':B,'source_guard_passed':True,'metadata':noise,'full':m.metrics(nrows,60),'original_cohort':noise_cohort,'profile_differences':{k:{'actual':run.get(k),'historical':noise.get(k)} for k in ['workers','cpus','bench_commit','results_recipe'] if run.get(k)!=noise.get(k)},'scope':'Authorized existing source-specific historical calibration under explicit profile exception. Historical48/pinned/172/c83 is distinct from current24/automatic/255/ef1d BASE. No new matching-profile noise, baseline/control obligation or freeze.'},'completed24_controls_descriptive':controls,'finished_flips':flips,'all_class_changes':[r for r in rows if r['base_class']!=r['cand_class']],'new_wrong_classes':full['new_wrong_class'],'new_error_classes':[r['instance'] for r in rows if r['cand_class']=='error' and r['base_class']!='error'],'uncapped_all_class_raw_walls':{'rule':'All1609 raw pairs, Decimal CAND>2*BASE AND increase>5seconds; no class/cohort cap or exemption.','strict_severe':severe,'all_increases_over5s':over5,'wall_sums':{a:str(sum((precise[n,a]['wall'] for n in byname),Decimal(0))) for a in ['base','cand']},'raw_CPU_explicitly_null_all':True,'process_returncode_killed_counts':process,'all_killed_names':{a:sorted(n for n in byname if raw[n,a]['killed']) for a in ['base','cand']}},'independent_paired_quality':{'path':str(qp),'sha256':sha(qp),'summary':quality,'worse_incumbents':len(qj['all_worse_incumbents']),'weaker_bounds':len(qj['all_weaker_bounds']),'adverse_union':len(adverse),'incumbent_appearances':qj['incumbent_appearances'],'incumbent_disappearances':qj['incumbent_disappearances'],'finite_bound_appearances':qj['finite_bound_appearances'],'finite_bound_disappearances':qj['finite_bound_disappearances']},'source_qualification':{'candidate':H,'baseline':B,'qualified_handoff':roles['qualified_handoff'],'whole_reviews':[roles['qualified_SOL_whole_review'],roles['qualified_second_whole_review']],'frozen_body':roles['declaration_body'],'author_qualification':prep['source_qualification'],'scope':'Only own exact Discopt aliases/private-model/original-publication/fallback contract. Existing qualifications reused without new source proof/tests. No native SCIP policy, attaining-bound or runtime activation inference is imported.'},'limits':['One new separate follow-up; oldselected42 and all oldbaseline/control/terminalservice state remain unchanged.','Historical source-specific noise and completed24 controls are labeled references, not independence, unique cause, zero-overhead or automatic rescore.','All current wrong/error/process diagnostics need individual raw review; no prior-feature or unchanged-source waiver.','No recommendation, source/proof/tests/solves/census/remote/report/ready/default/tag/cache/freeze/merge/operator action or new gate.']}
mp=O/'root-metrics-prejudgment-v1.json'
with mp.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'M':sha(mp),'Q':sha(qp),'full':{k:full[k] for k in ['counts','finished','sgm_ratio','both_finished_sgm_ratio','gained','lost','borderline_flips']},'original147':{k:cohort[k] for k in ['counts','finished','sgm_ratio','both_finished','both_finished_sgm_ratio']},'severe':[e['instance'] for e in severe],'costs_over5':[(e['instance'],e['increase_seconds']) for e in over5],'quality':quality,'adverse_union':len(adverse),'availability':{k:qj[k] for k in ['incumbent_appearances','incumbent_disappearances','finite_bound_appearances','finite_bound_disappearances']}},indent=2))
