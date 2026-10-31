from pathlib import Path
from decimal import Decimal,InvalidOperation
import collections,csv,datetime,hashlib,importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
C=Path('/home/sgusev/work/minlp-campaign');T=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();cfg=json.loads((O/'actual-input-config-v1.json').read_text());feature=cfg['feature'];runid=cfg['run_id'];assert not (O/'root-metrics-prejudgment-v1.json').exists()
prep=json.loads((O/'metadata-from-bulk-preparation-v1.json').read_text());assert sha(O/'metadata-from-bulk-preparation-v1.json')==cfg['metadata_sha256']==sha(cfg['metadata_source'])
for p,h in prep['input_hashes'].items():assert sha(p)==h,p
common=json.loads(Path(cfg['common_preparation']).read_text());assert sha(cfg['common_preparation'])==cfg['common_sha256']
for p,h in common['input_hashes'].items():assert sha(p)==h,p
B=prep['baseline'];H=prep['candidate'];HAR='255831890a6a446257916e8f9e2df039976a9456';assert H==cfg['candidate'] and B=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';option_key,option_value=prep['candidate_option'].split('=',1);R=Path(prep['expected_actual_files']);OR=T/'report/data/scip-baseline-corrected-ab5d7f0d/40779254550';N=OR
hp=O/'analyzer-source-cf8266b5.py';assert sha(hp)=='cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c'
spec=importlib.util.spec_from_file_location('unchanged_analyzer',hp);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
run,summary,rows=m.read_run(R);byname={r['instance']:r for r in rows};assert len(rows)==1609
assert run['solver']=='scip' and run['set']=='full' and run['time_limit']==60 and run['workers']==24 and run['cpus'] is None and run['memory_mb']==16000 and run['shift']==1 and run['bench_commit']==HAR
assert run['arms']['base']['sha']==B and run['arms']['cand']['sha']==H and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={option_key:option_value}
raw_path=Path(cfg['raw_path']);assert sha(raw_path)==cfg['raw_sha256']
lines=raw_path.read_text().splitlines();raw={(r['name'],r['arm']):r for r in map(json.loads,lines)};precise={(r['name'],r['arm']):r for r in (json.loads(line,parse_float=Decimal) for line in lines)};line_no={(r['name'],r['arm']):i for i,r in enumerate(map(json.loads,lines),1)}
assert len(lines)==len(raw)==3218 and set(raw)=={(n,a) for n in byname for a in ['base','cand']} and all('cpu' in r and r['cpu'] is None for r in raw.values())
origin=json.loads((OR/'run.json').read_text());ob={r['instance']:r for r in csv.DictReader((OR/'instances.csv').open())};orp=C/'downloads/40779254550/bench-40779254550/results.jsonl';orr={(r['name'],r['arm']):r for r in map(json.loads,orp.read_text().splitlines())}
assert run['base_reused_from']=={'run':origin['dir'],'measured':origin['finished']} and origin['base_reused_from'] is None and origin['arms']['base']['sha']==B
assert all(run[k]==origin[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','shift','bench_commit','results_recipe','host','platform'])
bfields=[k for k in rows[0] if k.startswith('base_')]+['instance','ref_primal','ref_dual'];assert len(bfields)==10
bcsvdiff=[n for n in byname if any(byname[n][k]!=ob[n][k] for k in bfields)];brawdiff=[n for n in byname if raw[n,'base']!=orr[n,'base']];assert not bcsvdiff and not brawdiff
current_base_lines={json.loads(line)['name']:line for line in lines if json.loads(line)['arm']=='base'};origin_base_lines={json.loads(line)['name']:line for line in orp.read_text().splitlines() if json.loads(line)['arm']=='base'};assert current_base_lines==origin_base_lines
canon=lambda x:hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
canonical_BASE_raw=canon([raw[n,'base'] for n in sorted(byname)]);canonical_BASE_CSV=canon([{k:byname[n][k] for k in bfields} for n in sorted(byname)])
assert canonical_BASE_raw=='f51ef606925befd493873b4742ca800cb79d04eeb3c8a4d5f11c473b550b2e50'
assert canonical_BASE_CSV=='573bc864e5c3a21f0f4f163d4bb939f9386c3899f8c55cadcdd5091beb7b3713'
for n,row in byname.items():
 for a in ['base','cand']:
  z=raw[n,a];assert (z.get('status') or '')==row[a+'_status'] and Decimal(format(z['wall'],'.2f'))==Decimal(row[a+'_time'])
  for k in ['objective','bound','nodes']:assert (z[k] is None and row[a+'_'+k]=='') or (z[k] is not None and Decimal(str(z[k]))==Decimal(row[a+'_'+k]))
selector=prep['original_cohort'];assert selector['count']==len(selector['names'])==len(set(selector['names']))==cfg['cohort_count'] and set(selector['names'])<=set(byname)
full=m.metrics(rows,60);cohort=m.metrics([byname[n] for n in selector['names']],60);outside=m.metrics([r for r in rows if r['instance'] not in selector['names']],60)
assert full['counts']=={a:{k:summary['classes'][k][i] for k in m.CLASSES} for i,a in enumerate(['base','cand'])} and full['gained']==summary['gained'] and full['lost']==summary['lost']
noise,_,nrows=m.read_run(N);assert noise['arms']['base']['sha']==noise['arms']['cand']['sha']==B and noise['workers']==24 and noise['cpus'] is None and noise['shift']==1 and noise['time_limit']==60 and noise['solver']=='scip'
assert noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={} and noise['host']==run['host'] and noise['memory_mb']==run['memory_mb'];nb={r['instance']:r for r in nrows};assert set(nb)==set(byname)
bench=subprocess.check_output(['git','show',HAR+':bench.py'],cwd='/home/sgusev/repo/minlp-bench');checksums=subprocess.check_output(['git','show',HAR+':data/minlplib.sha256'],cwd='/home/sgusev/repo/minlp-bench');fullset=subprocess.check_output(['git','show',HAR+':sets/full.txt'],cwd='/home/sgusev/repo/minlp-bench')
ref_path=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv');assert sha(ref_path)==[x.split()[0] for x in checksums.decode().splitlines() if x.split()[-1]=='instancedata.csv'][0]
assert {x.split('#',1)[0].strip() for x in fullset.decode().splitlines() if x.split('#',1)[0].strip()}==set(byname)
refs={r['name']:r for r in csv.DictReader(ref_path.open(),delimiter=';')}
keys=['name','arm','cpu','wall','rc','killed','status','objective','bound','nodes','solver_time']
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
adverse=[e for e in qr.values() if e['incumbent_change']=='worse' or e['bound_change']=='worse'];qj={'scope':'Independent ROOT Decimal paired-limit reconstruction with pinned references; scalar results are not point-feasibility certification or a causal diagnosis.','summary':quality,'declared_cohort':qs([n for n in qr if n in selector['names']]),'outside_cohort':qs([n for n in qr if n not in selector['names']]),'all_rows':qr,'all_adverse_rows':adverse,'all_worse_incumbents':[e for e in qr.values() if e['incumbent_change']=='worse'],'all_weaker_bounds':[e for e in qr.values() if e['bound_change']=='worse'],'incumbent_appearances':[n for n,e in qr.items() if e['raw']['base']['objective'] is None and e['raw']['cand']['objective'] is not None],'incumbent_disappearances':[n for n,e in qr.items() if e['raw']['base']['objective'] is not None and e['raw']['cand']['objective'] is None],'finite_bound_disappearances':[n for n,e in qr.items() if e['raw']['base']['bound'] is not None and e['raw']['cand']['bound'] is None]}
qp=O/'root-paired-limit-quality-v1.json'
with qp.open('x') as stream:stream.write(json.dumps(qj,indent=2)+'\n')
severe=[];over5=[]
for n in byname:
 b,c=precise[n,'base']['wall'],precise[n,'cand']['wall'];e={'instance':n,'in_original_cohort':n in selector['names'],'base_class':byname[n]['base_class'],'cand_class':byname[n]['cand_class'],'base_wall':str(b),'cand_wall':str(c),'increase_seconds':str(c-b),'ratio':str(c/b) if b else None,'raw':{a:rr(n,a) for a in ['base','cand']}}
 if c>2*b and c-b>5:severe.append(e)
 if c-b>5:over5.append(e)
over5.sort(key=lambda e:Decimal(e['increase_seconds']),reverse=True)
assert {e['instance'] for e in severe}=={e['instance'] for e in full['large_slowdowns']}
flips=[{'instance':n,'direction':'gain' if n in full['gained'] else 'loss','borderline':n in full['borderline_flips'],'in_original_cohort':n in selector['names'],'csv':byname[n],'reference':refs[n],'raw':{a:rr(n,a) for a in ['base','cand']}} for n in full['gained']+full['lost']]

noise_full=m.metrics(nrows,60);noise_cohort=m.metrics([nb[n] for n in selector['names']],60);assert noise_full==common['full_self_metrics'] and noise_cohort==prep['matching_self_noise']['metrics']
control_path=Path(cfg['control1_metrics']);control_DATA=Path(cfg['control1_DATA']);assert sha(control_path)==cfg['control1_metrics_sha256'] and sha(control_DATA)==cfg['control1_DATA_sha256'];control_saved=json.loads(control_path.read_text());CR=T/'report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688';cr,cs,crows=m.read_run(CR);cb={r['instance']:r for r in crows}
assert cr['arms']['base']['sha']==cr['arms']['cand']['sha']==B and cr['arms']['base']['opts']==cr['arms']['cand']['opts']=={} and cr['base_reused_from']==run['base_reused_from'];assert all(cr[k]==run[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','shift','bench_commit','results_recipe','host','platform']);assert m.metrics(crows,60)==control_saved['full']
control_cohort=m.metrics([cb[n] for n in selector['names']],60)
process={a:dict(collections.Counter(f"rc={raw[n,a]['rc']};killed={raw[n,a]['killed']}" for n in byname)) for a in ['base','cand']}
freeze_path=C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json';ack_path=C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json';assert sha(freeze_path)=='aefbdd9fcce2c06ed39822a27c10c8a14df4eb18c7e8f1e4a65a0e6584ba4e2f' and sha(ack_path)=='cf7d1adbed2f996d9195285a86c13d3af530858892abca0d885b1e2d083d6393';freeze=json.loads(freeze_path.read_text());assert run['base_reused_from']==freeze['comparison_BASE_source'] and freeze['baseline']==B
base_lines='\n'.join(line for line in lines if json.loads(line)['arm']=='base')+'\n';linehash=hashlib.sha256(base_lines.encode()).hexdigest();assert linehash=='4a03d611c4b21b86acc48695b6db24a9356b8ab090ceeec14893bca818b18abf'
parser_ast=__import__('ast');parser=[node for node in parser_ast.parse(bench).body if isinstance(node,parser_ast.FunctionDef) and node.name=='parse_scip'];assert len(parser)==1
inputs={*[R/name for name in ['run.json','summary.json','instances.csv','report.md']],raw_path,OR/'run.json',OR/'summary.json',OR/'instances.csv',orp,ref_path,hp,O/'metadata-from-bulk-preparation-v1.json',O/'actual-input-config-v1.json',Path(__file__),Path(cfg['metadata_source']),Path(cfg['common_preparation']),qp,freeze_path,ack_path,control_path,control_DATA,*[CR/name for name in ['run.json','summary.json','instances.csv']]}
badrows=[{'instance':n,'reference':refs[n],'base':{'class':row['base_class'],**rr(n,'base')},'cand':{'class':row['cand_class'],**rr(n,'cand')},'accepted_self_CAND':{k:nb[n][k] for k in nb[n] if k.startswith('cand_')}} for n,row in byname.items() if row['base_class'] in ['wrong','error'] or row['cand_class'] in ['wrong','error']]
result={'kind':'Immutable exact-source AB5 feature ROOT predecision metrics','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'feature':feature,'run_id':runid,'source_epoch':'scip-corrected-ab5d7f0d','candidate':H,'baseline':B,'candidate_option':prep['candidate_option'],'ROOT_numerical_reconciliation':'PASS','final_raw_DATA':'Separate complete recordedchecker/parser/reference/process and individual-diagnostic review pending final seal; numerical reconciliation is not full DATA or point-feasibility certification.','recommendation':None,'new_queue_or_operator_gate':False,'input_hashes':{str(p):sha(p) for p in sorted(inputs)},'calculator':{'source':str(hp),'sha256':sha(hp),'unchanged_functions':['read_run','metrics'],'SGM':'expm1(mean(log1p(t))); solved/unverified roundedCSVwall otherwise60; shift removed before ratio. Precise-wall summary arithmetic is distinct.','quality':'Independent Decimal all paired limits with pinned references','script':str(Path(__file__))},'actual_run_metadata':run,'recorded_parser_reference_identity':{'harness':HAR,'bench_py_sha256':hashlib.sha256(bench).hexdigest(),'parse_scip_AST_sha256':hashlib.sha256(parser_ast.dump(parser[0],include_attributes=False).encode()).hexdigest(),'full_set_sha256':hashlib.sha256(fullset).hexdigest(),'checksum_file_sha256':hashlib.sha256(checksums).hexdigest(),'reference_csv_sha256':sha(ref_path)},'actual_BASE_identity':{'origin_run':40779254550,'reported_reused_from':run['base_reused_from'],'origin_own_reused_from':None,'profile_recipe_host_match':True,'all1609_raw_objects_exact':True,'all1609_raw_lines_exact':True,'canonical_BASE_raw_sha256':canonical_BASE_raw,'canonical_BASE_CSV_sha256':canonical_BASE_CSV,'BASE_original_order_lines_sha256':linehash,'CSV_fields':bfields,'CSV_field_comparisons':len(bfields)*len(rows),'raw_differences':brawdiff,'CSV_differences':bcsvdiff},'full':full,'original_cohort':{'selector':selector,'metrics':cohort,'outside_metrics':outside,'rows':[byname[n] for n in selector['names']],'scope':'Exact original declaration retained. Its own frozen body defines structural/exposure/coverage and refusal roles; it is not runtime activation or a new outcome-selected subset. All1609 effects remain primary.'},'current_source_bound_self_noise':{'run_id':40779254550,'both_sources':B,'same_profile_recipe_host':True,'full':noise_full,'original_cohort':noise_cohort,'scope':'Use only corresponding original-cohort self rows; full-self ratio is not a substitute and oldsource noise/history flags are not used.'},'completed_control1_context':{'run_id':40817702688,'source_both_arms':B,'snapshot':{'path':str(control_path),'sha256':sha(control_path)},'DATA_receipt':{'path':str(control_DATA),'sha256':sha(control_DATA)},'full':control_saved['full'],'current_original_cohort_metrics':control_cohort,'current_original_cohort_rows':[cb[n] for n in selector['names']],'finished_flip_context_rows':[cb[n] for n in full['gained']+full['lost']],'scope':'Completed unchangedAB5 control is descriptive temporal context only, not matching-self noise replacement, a unique source/runtime cause, marginal feature-cost estimate, activation claim or automatic prior-decision rescore. RepeatedBASE countsonce.'},'finished_flips':flips,'all_class_changes':[r for r in rows if r['base_class']!=r['cand_class']],'new_wrong_classes':full['new_wrong_class'],'new_error_classes':[r['instance'] for r in rows if r['cand_class']=='error' and r['base_class']!='error'],'all_wrong_and_error_rows':badrows,'uncapped_all_class_raw_walls':{'rule':'Every1609 raw pair,Decimal CAND>2BASE AND increase>5s,no cap/class/cohort exemption.','strict_severe':severe,'all_increases_over5s':over5,'wall_sums':{a:str(sum((precise[n,a]['wall'] for n in byname),Decimal(0))) for a in ['base','cand']},'CPU_explicitly_null_all':True,'process_counts':process},'independent_paired_quality':{'path':str(qp),'sha256':sha(qp),'summary':quality,'worse_incumbents':len(qj['all_worse_incumbents']),'weaker_bounds':len(qj['all_weaker_bounds']),'adverse_union':len(adverse),'incumbent_appearances':qj['incumbent_appearances'],'incumbent_disappearances':qj['incumbent_disappearances'],'finite_bound_disappearances':qj['finite_bound_disappearances']},'source_qualification':prep['source_qualification'],'limits':['Only this feature own source/qualification/body contract applies; no imported main/copy/attainer/fixing policy.','Retain every wrong/error/process/warning identity individually; equality or prior source-control occurrence is not a waiver.','No feature recommendation or new source/proof/test/solve/census/poll/remote/report/ready/default/tag/cache/merge/freeze/operator action or old-decision rescore.']}
mp=O/'root-metrics-prejudgment-v1.json'
with mp.open('x') as out:json.dump(result,out,indent=2);out.write('\n')
print(json.dumps({'feature':feature,'run_id':runid,'metrics_sha256':sha(mp),'quality_sha256':sha(qp),'full':{k:full[k] for k in ['counts','finished','sgm_ratio','both_finished','both_finished_sgm_ratio','gained','lost','borderline_flips']},'cohort':{k:cohort[k] for k in ['instances','finished','sgm_ratio','both_finished','both_finished_sgm_ratio']},'self_cohort':{k:noise_cohort[k] for k in ['finished','sgm_ratio','both_finished_sgm_ratio']},'control_cohort':{k:control_cohort[k] for k in ['finished','sgm_ratio','both_finished_sgm_ratio']},'strict_severe':[e['instance'] for e in severe],'costs_over5':[e['instance'] for e in over5],'quality':quality,'adverse_union':len(adverse)},indent=2))
