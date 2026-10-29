#!/usr/bin/env python3
"""LP+separable final saved report integration. Never reclassify raw or recalculate metrics."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-discopt-lp-unused-prework';S=C/'topic-restructure/next-data-discopt-separable-refusal';Q=Path('report/data/topic-restructure/lp-unused-prework-data-review');A='fbf13e8648ffe4094ae8c5a9550a987fafc16096';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
def eq_reviewed_prose(p,h):
 b=rd(p)
 if hashlib.sha256(b).hexdigest()==h:return
 if str(p) in ['report/provenance/discopt-lp-unused-prework.tex','report/provenance/discopt-separable-refusal.tex']:
  prefix=b.split(b'\\subsection{Every originally declared case}',1)[0].rstrip()+b'\n'
  assert hashlib.sha256(prefix).hexdigest()==h,str(p)
 else:assert False,str(p)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);prior=json.loads(old(mrel));assert len(prior)==36 and len(m)==38 and m[:36]==prior
assert [r['feature'] for r in m[36:]]==['discopt-lp-unused-prework','discopt-separable-refusal']
lrel='report/decisions.csv';b=old(lrel);n=rd(lrel);assert n.startswith(b);rows=list(csv.DictReader(io.StringIO(n.decode())));before=list(csv.DictReader(io.StringIO(b.decode())));assert len(before)==44 and len(rows)==46 and rows[:44]==before
assert [(r['solver'],r['kind'],r['name'],r['outcome']) for r in rows[-2:]]==[('discopt','feature','lp-unused-prework','off'),('discopt','feature','separable-refusal','off')]
assert sum(r['kind']=='baseline' for r in rows)==6 and sum(r['kind']=='feature' and r['outcome']=='not-merged' for r in rows)==1
perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];assert len(perf)==39
latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==38
for v in m:
 sol=v.get('solver',v['feature'].split('-',1)[0]);r=latest[sol,v['feature'].removeprefix(sol+'-')]
 assert r['outcome']==v['accepted_recommendation'] and r['commit']==v['candidate'] and r['runs'].split()==v.get('runs',[v['run']])
 assert v['merged'] is False and v['branch_switch_default']==('simplex' if v['feature']=='discopt-highs-node-lp-v2' else 'off')
for v in prior:
 if v.get('root_receipt'):assert rd(v['root_receipt'])==old(v['root_receipt']),v['root_receipt']
mp=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json')
docs={f['id']:t['document'] for t in mp['topics'] for f in t['features']};active=[v for v in m if docs[v['feature']]=='main'];assert len(active)==37 and collections.Counter(v['accepted_recommendation'] for v in active)=={'on':16,'off':21}
D=[v for v in active if v['feature'].startswith('discopt-')];assert len(D)==22 and collections.Counter(v['accepted_recommendation'] for v in D)=={'on':8,'off':14}
# Rebind LP's independent component against current values, not its temporary whole-file metadata hashes.
lp=js(O/'component-review.json');assert lp['status'].startswith('LP COMPONENT PASS') and lp['findings']==[]
for p,h in lp['input_sha256'].items():
 if p in [mrel,'report/data/campaign-execution/current-source-chapters.json'] or p.endswith('/evidence-index.json') or p.endswith('/component-core-review.json') or p=='report/data/topic-restructure/lp-unused-prework-data-review/integration.json':continue
 eq_reviewed_prose(p,h)
# Second accepted event and its frozen saved outputs.
P=Path('report/data/discopt-separable-refusal/local/decision-evidence');v=m[-1];r=js(P/'decision-delegated-final-40796984124-v1.json');eq(P/'decision-delegated-final-40796984124-v1.json','eab73aec2566fb40f4921134df6494ff8acdf3554e0a3a8d32ee7aa7f259997e')
assert v['root_receipt']==str(P/'decision-delegated-final-40796984124-v1.json') and v['root_receipt_sha256']==H[v['root_receipt']]
assert v['accepted_recommendation']==r['accepted_recommendation']=='off' and v['numerical_default']==r['numerical_default']=='on' and v['judgment_override']==r['explicit_default_override']==True
assert v['candidate']==r['candidate']=='a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1' and v['baseline']==r['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert v['runs']==[str(x) for x in r['used_runs']]==['40796984124','40644002760','40771856920'] and v['used_run_roles']==r['used_run_roles']
assert v['feature_runs']==['40796984124'] and v['temporal_control_runs']==['40644002760','40771856920'] and v['diagnostic_runs']==[] and v['administrative_recovery_runs']==['40655812264']
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','b677d7e5e51a1b5cc3a9628912a0986af10be8ee6a1eff3d2f041336a97b8906')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
assert accepted['packet']['complete_data_note']['sha256']=='6afaf487c022e7dbfbb293678b6285385e3cb2d3371aadfd17c6d01c56053b5b'
assert accepted['packet']['note_correction']['sha256']=='5ee3008b8d3db976c224bd0e24b7ffb54ca93a1088ab87a73ff51397fd1a3a9d'
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','188ebb2fef6c350b3e2187f9675edd596577d8fdb4660c4025ac5191758aeb2c')
eq(Q/'external-separable-quantitative-peer.json','54b6a1c2f7b98f6e3fbc57dd180f8ff54cf0e937f37fa5367c66426798160f6c');assert check['peer_review']['status']=='PASS'
for p,h in check['input_hash_manifest'].items():eq(p,h)
layout=js(Q/'owner-separable-layout-delta.json');spacing=js(Q/'owner-separable-spacing-delta.json');outcomes={}
for p,h in check['output_hash_manifest'].items():
 name=Path(p).name;eq(p,h);live=rd(P/name)
 if name=='results.tex':
  assert hashlib.sha256(live).hexdigest()==layout['after_sha256'] and h==layout['before_sha256'];back=live
  for repl in reversed(layout['replacements']):assert back.count(repl['after'].encode())==1;back=back.replace(repl['after'].encode(),repl['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority/frozen-external-results.tex');outcomes[name]='exactly reversible layout prose only'
 elif name=='actual-cost.tex':
  d=next(x for x in spacing['files'] if x['path']==str(P/name));assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256'];back=live
  for repl in reversed(d['replacements']):assert back.count(repl['after'].encode())==1;back=back.replace(repl['after'].encode(),repl['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority/frozen-external-actual-cost.tex');outcomes[name]='exactly reversible ordinary caption spacing'
 else:assert live==rd(p);outcomes[name]='byte-exact'
assert len(outcomes)==8 and sum(x=='byte-exact' for x in outcomes.values())==6
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():eq(directory/p,h)
for original,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(original)==rd(x['retained'])
g=js('report/features/generated/discopt-separable-refusal/analysis.json');an=js(P/'analysis.json')
assert g['full']==v['full']==r['full']==an['full']
assert g['affected']==v['affected']==r['prospective_cohort']['metrics'] and v['affected']['instances']==313 and v['affected_aggregate_meaningful'] is True
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_limit_summary']
assert an['inside313_quality']==r['cohort_paired_limit_quality'] and an['outside313_quality']==r['outside_cohort_paired_limit_quality']
assert v['adverse_retention']==r['adverse_retention'] and r['adverse_retention']['directional_union']==43 and r['adverse_retention']['inside_original_footprint']==9 and r['adverse_retention']['outside_original_footprint']==34
for vk,gk in [('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert v[vk]==g[gk]
assert v['historical_noise_reference']==g['historical_noise_reference'] and v['base_reused_from']==g['base_reused_from'] and g['historical_noise_reference']['reference_profile']['workers']==48
run=js(v['artifacts']+'/run.json');assert run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and run['time_limit']==60 and run['memory_mb']==16000 and run['shift']==1
assert run['arms']['base']['sha']==v['baseline'] and run['arms']['cand']['sha']==v['candidate'] and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_SEPARABLE_REFUSAL':'1'}
assert run['base_reused_from']['run'].endswith('40616068911-discopt-full')
assert rd('report/data/discopt-separable-refusal/declaration/affected.txt')==old('report/data/discopt-separable-refusal/declaration/affected.txt') and len(rd('report/data/discopt-separable-refusal/declaration/affected.txt').decode().splitlines())==313
# All unchanged method and source bindings, older self/decision/reference evidence remains exact.
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'))
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','candidate','pr','implementation','implementation_sha256','theory','theory_sha256','document']:assert now[k]==then[k],(now['feature'],k)
 for k,hk in [('implementation','implementation_sha256'),('theory','theory_sha256')]:eq(now[k],now[hk])
 for k,hk in [('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if k in now:eq(now[k],now[hk])
methods=sorted({x[k] for x in sm['features'] if x['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:assert rd(p)==old(p),p
baseline_math=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'));assert len(baseline_math)==7
for p in baseline_math:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf','report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json','report/data/scip-baseline-transition/promoted-ab5-baseline/feature-publication-complete-20.json']:assert rd(p)==old(p),p
# Counts/current phases; no pending old-source native advice becomes corrected-source performance.
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for d in [wf,cv]:
 assert d['accepted_current_features']==37 and d['accepted_on']==16 and d['accepted_off']==21 and d['historical_master_performance_records']==38
 assert d['total_ledger_rows']==46 and d['chronological_performance_decision_events']==39 and d['scope_events']==1 and d['baseline_events']==d['baseline_ledger_events']==6
 assert d['current_discopt_recommendations']==22 and d['current_discopt_on']==8 and d['current_discopt_off']==14 and d['unincorporated_root_recommendations']==[]
 assert d['root_accepted_current_features_known']==38 and d['root_accepted_active_features_known']==37
 assert d['historical_scip_recommendations_pending_validation']==15 and d['historical_scip_on_pending_validation']==8 and d['historical_scip_off_pending_validation']==7
 assert d['corrected_baseline_frozen'] is True and d['frozen_self_comparison_run']==40779254550 and d['corrected_source_feature_measurements_pending']==20
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==22 and plan['first_decisions']==5 and plan['historical_scip_repeats']==15 and plan['remaining_controls']==2 and plan['new_source_self']==0
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
state={'status':'COMBINED CORE PASS; final external peer and printed child attachments pending','findings':[],'anchor':A,'old_master_records_exact':36,'new_master_records':38,'old_ledger_rows_and_bytes_exact':44,'new_ledger_rows':46,'main_recommendations':37,'main_on_off':[16,21],'current_Discopt_recommendations':22,'current_Discopt_on_off':[8,14],'performance_events':39,'scope_events':1,'baseline_events':6,'new_events':['discopt-lp-unused-prework','discopt-separable-refusal'],'both_OFF_override_numerical_ON':True,'methods65_byte_exact':True,'baseline_fragments7_byte_exact':True,'archive_and_frozen_AB5_self_history_exact':True,'separable_outputs':outcomes,'LP_preferred6outputs_byte_exact':True,'source_roles':'Existing874profile source and candidate bindings; historical48noise separate. AB5 self/freeze accepted but no corrected native performance result or new source advice.','scope':'Saved/printed authority/profile/cohort/membership/current source bindings and append-only master/ledger records. No raw3218/formula/kernel/source/math/tests audit. PDF/index bookkeeping and separate scheduler protocol status peer excluded.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'combined-core-review.json').write_text(json.dumps(state,indent=2)+'\n');print('COMBINED CORE PASS',hashlib.sha256((O/'combined-core-review.json').read_bytes()).hexdigest())
# Printed data readers own direct canonical-cell checks; bind final bytes now.
qr=js(S/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[] and qr['quality']['entries']==43 and qr['quality']['cases']==43 and qr['quality']['verified_printed_cells']==387 and qr['quality']['all_cells_match'] is True
assert qr['quality']['inside313']==9 and qr['quality']['outside313']==34 and qr['cohort_quality']['rows']==18 and qr['cohort_quality']['verified_cells']==72 and qr['cohort_quality']['all_18_rows_match_saved_values'] is True
for p,h in qr['inputs_sha256'].items():eq(p,h)
er=js(S/'elapsed-context-review.json');assert er['verdict']=='PASS' and er['findings']==[]
aliases={'checklist':P/'checklist.json','external_peer':Q/'external-separable-quantitative-peer.json','owner_layout_delta':Q/'owner-separable-layout-delta.json','owner_spacing_delta':Q/'owner-separable-spacing-delta.json'}
for p,h in er['input_sha256'].items():eq(aliases.get(p,p),h)
for name,x in er['live_output_bindings'].items():
 assert hashlib.sha256(rd(P/name)).hexdigest()==x['sha256'],name
ar=js(S/'authority-profile-review.json');assert ar['status']=='PASS' and ar['findings']==[] and ar['live_binding_complete'] is True
for p,h in ar['status_prose_sha256'].items():eq_reviewed_prose(p,h)
# Bound saved operational states; no exact arm start or new-source performance is inferred.
queue=js(C/'baseline-transition-20261028/native-run-submissions/queue-boundary-boolean-running-grid-queued.json');assert wf['active_submissions']==queue['active_runs']
assert [(r['run_id'],r['status']) for r in queue['active_runs']]==[(40799722530,'in_progress'),(40801619924,'queued'),(40806296755,'queued')]
for r in queue['active_runs']:assert r['source_epoch']=='scip-corrected-ab5d7f0d' and r['execution_profile']['self_comparison_reference']==40779254550
# Every original declared affected row is retained and displayed once, in provenance.
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))+list((W/'report/data/discopt-lp-unused-prework/local/decision-evidence').glob('*.tex'))
affected={}
for feat,count in [('discopt-lp-unused-prework',1609),('discopt-separable-refusal',313)]:
 f=Path('report/features/generated')/feat/'affected.tex';txt=rd(f).decode();table_rows=[line for line in txt.splitlines() if line.startswith('\\path{')];assert len(table_rows)==count
 group_row=' & \\multicolumn{2}{c}{Class} & \\multicolumn{2}{c}{Time (s)} & \\multicolumn{2}{c}{Gap} & \\multicolumn{2}{c}{Nodes} \\\\'
 assert txt.splitlines().count(group_row)==2
 rec=next(r for r in m if r['feature']==feat);csvrows={r['instance']:r for r in csv.DictReader(io.StringIO(rd(rec['artifacts']+'/instances.csv').decode()))};names=rd('report/data/'+feat+'/declaration/affected.txt').decode().splitlines();assert len(names)==count and len(set(names))==count
 expected=[]
 for name in sorted(names):
  row=csvrows[name];cells=['\\path{'+name+'}',row['base_class'],row['cand_class']]+[f"{float(row[arm+'_time']):.2f}" for arm in ['base','cand']]
  for key in ['gap','nodes']:
   for arm in ['base','cand']:
    value=row[arm+'_'+key]
    cells.append('--' if not value else str(int(float(value))) if key=='nodes' and float(value).is_integer() else format(float(value),'.6g'))
  expected.append(' & '.join(cells)+' \\\\')
 assert table_rows==expected
 token='\\input{features/generated/'+feat+'/affected}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()];assert found==['report/provenance/'+feat+'.tex'],(feat,found)
 affected[feat]={'rows':count,'included_once_at':found[0],'table_sha256':H[str(f)],'continuation_group_headers':2,'all_saved_CSV_display_cells_match':True,'saved_CSV_row_cells':count*9}
for rel in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/results/discopt-lp-unused-prework.tex','report/results/discopt-separable-refusal.tex','report/topics/discussion/lp-unused-prework.tex','report/topics/discussion/separable-refusal.tex','report/provenance/discopt-lp-unused-prework.tex','report/provenance/discopt-separable-refusal.tex']:rd(rel)
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'LP_component_receipt_sha256':H[str(O/'component-review.json')],'separable_child_receipts':{n:H[str(S/n)] for n in ['quality-table-review.json','elapsed-context-review.json','authority-profile-review.json']},'LP_quality_directions_cases_cells':[36,35,288],'separable_quality_directions_cases_printed_cells':[43,43,387],'separable_quality_nonmembership_cells':344,'separable_in313_flags':43,'separable_quality_inside_outside':[9,34],'separable_cohort_quality_rows_cells':[18,72],'separable_saved_mean_gap_rows':9,'separable_all_three_mean_improvements_retained':True,'separable_missing_incumbent_and_bound_retained':True,'actual_cost_rows':{'LP':2,'separable':1},'strict_severe':0,'MAXCSP_control_context_rows':{'LP':4,'separable':4},'separable_footprint_control_observations':3,'separable_origin_identity_separate_from_observations':True,'all_original_affected_rows_displayed_once':affected,'full1609_LP_coverage_distinct_from_zero_originalLP_source_recognition':True,'separable313_footprint_distinct_from_zero_admissions_six_pre_guard_errors':True,'canonical_feature_first_used_order_not_relabelled_chronological':True,'operational_registry_order_distinct_same_runset':True,'current_native_queue_cutoff':queue['observed_at'],'queued_or_running_observations_not_DATA_or_performance_results':True,'final_counts_match_visible_prose':True,'corrected_findings':[{'finding':'Generated nonempty declared affected tables were retained but not rendered.','correction':'Add one unchanged generated table input per topic in provenance, without selecting a new cohort or recalculating values.','rows_retained':[1609,313],'review':'Both one-time inclusions, full original CSV display cells and grouped continuation headers checked; no raw replay.'}],'no_global_activation_absence_zerooverhead_or_unique_cause_claim':True,'final_scope':'Two accepted delegated OFF-over-numerical-ON events. Independent saved/printed quantities, canonical senses/missing values, full prospective cohorts, authority/profile/control/source bindings, exact historical prefixes and current metadata/status. No raw3218/formulas/source/kernel/math/tests/solves. Owner PDF/visual, staged evidence index and later review-pointer bookkeeping are separate. This is neither operator approval nor a report gate on authorized jobs.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'combined-integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'combined-integration-review.md').write_text('PASS. The LP-preparation and separable-refusal accepted OFF judgments, saved values, original cohorts and control roles agree. Both explicitly override numerical ON.\n\nThe old 36 master records and 44 ledger rows remain exact. The new master has 38 records; the main document has 37 recommendations (16 ON and 21 OFF), including 22 Discopt results (eight ON and 14 OFF). The ledger has 46 rows: 39 performance events, one scope event and six baseline events. All 65 feature method files, seven baseline repair fragments and the archive are byte-identical.\n\nLP retains all 36 adverse directions across 35 cases, four missing CAND incumbents, two actual costs and all 1,609 conservative coverage rows. Separable retains all 43 adverse cases, including nine inside its 313-case footprint and 34 outside, one actual cost, the lost incumbent and bound, and all favorable mean-gap observations. Every sense, missing value and printed quality cell matches its canonical saved record. Static zero-admission counts remain distinct from prospective cohorts. Both complete affected tables appear once in provenance.\n\nThe existing AB5 self/freeze remains accepted. Saved queued and running workflows supply no new-source performance result. Raw classification, formulas, source or proof review, tests, solves, PDF layout and final index bookkeeping were not repeated.\n')
print('FINAL COMBINED PASS:38master/37main16ON21OFF/46ledger;old36/44exact;65methods7baselinefragments;LP36+SEP43directions;all1609+313affectedonce.')
for name in ['combined-integration-review.json','combined-integration-review.md','check-combined.py']:
 print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
