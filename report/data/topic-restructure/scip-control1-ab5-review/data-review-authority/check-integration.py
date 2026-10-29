#!/usr/bin/env python3
"""AB5control1 saved/printed descriptive integration; no raw/formula/solver audit."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-control1';P=Path('report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/local/decision-evidence');Q=Path('report/data/topic-restructure/scip-control1-ab5-review');R=C/'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688/root-metrics';A='3e3d2a11604e2653fe5e94f0b48a3811dd158a29';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);assert rd(mrel)==old(mrel) and len(m)==42
lrel='report/decisions.csv';l=rd(lrel);assert l==old(lrel);rows=list(csv.DictReader(io.StringIO(l.decode())));assert len(rows)==50
assert sum(x['kind']=='feature' and x['outcome'] in ['on','off'] for x in rows)==43 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1 and sum(x['kind']=='baseline' for x in rows)==6
assert not any('40817702688' in x['runs'].split() for x in rows)
latest={x['feature']:x for x in m};assert len(latest)==38
maprel='report/data/campaign-execution/topic-map.json';mapping=js(maprel);assert rd(maprel)==old(maprel);docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};main=[x for x in latest.values() if docs[x['feature']]=='main'];assert len(main)==37 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':15,'off':22}
for x in m:
 if x.get('root_receipt'):assert rd(x['root_receipt'])==old(x['root_receipt'])
check=js(P/'checklist.json');eq(P/'checklist.json','942b3e35b03d8e7db92595bf074e8787c5af0f8d92f24bfcc957e6f006849c11');eq(Q/'external-quantitative-peer.json','77c47fa4a95a20eb8adb0da9ffe2e6f1cff1c0fdf61667dcfbe62c32e1e7e957');assert check['peer_review']['status']=='PASS'
assert check['recommendation'] is None and check['feature_decision'] is False and check['affected_control_cohort'] is None and check['new_noise_freeze_master_or_ledger_event'] is False
for p,h in check['input_hash_manifest'].items():eq(p,h)
outputs={};layout=js(Q/'owner-layout-delta.json');deltas={Path(x['path']).name:x for x in layout['files']}
for p,h in check['output_hash_manifest'].items():
 eq(p,h);name=Path(p).name;b=rd(P/name)
 if name in deltas:
  d=deltas[name];assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256'];back=b
  for x in reversed(d['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority'/('frozen-external-'+name));outputs[name]='exact reversible layout only'
 else:assert b==rd(p);outputs[name]='literal byte-exact'
assert len(outputs)==14 and sum(x=='literal byte-exact' for x in outputs.values())==9
pending_layout_index_bookkeeping=[];pending_status_index_bookkeeping=[]
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():
  if directory==Q and (p.startswith('PROTOCOL-') or p.startswith('protocol-')):continue
  actual=hashlib.sha256(rd(directory/p)).hexdigest()
  if actual!=h and directory==Q and p in ['status-deltas.json','integration.json']:
   pending_status_index_bookkeeping.append({'path':str(directory/p),'old_index_sha256':h,'current_sha256':actual,'scope':'Current wrapper/status record verified below; owner final index refresh.'});continue
  if actual!=h and directory==P and p in deltas:
   d=deltas[p];assert h==d['before_sha256'] and actual==d['after_sha256'];pending_layout_index_bookkeeping.append({'path':str(directory/p),'frozen_index_sha256':h,'current_reviewed_sha256':actual,'scope':'Exact reviewed layout only; final owner index refresh.'})
  else:assert actual==h,str(directory/p)
for original,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(original)==rd(x['retained'])
r=js(R/'root-data-audit-receipt-v1.json');eq(R/'root-data-audit-receipt-v1.json','2b6a5cda523fae3c82a878996abf349e8f58b351882d7f330183e8ec2f8974fc')
for k in ['initial_process_screen','separate_process_disposition','final_recorded_raw_DATA','independent_final_raw_DATA','independent_ROOT_numerical_review','metrics','quality','all_adverse_tables','note','evidence_index']:eq(r[k]['path'],r[k]['sha256'])
metrics=js(Path(r['metrics']['path']));quality=js(Path(r['quality']['path']));an=js(P/'analysis.json')
assert an['final_ROOT_authority']['record']==r and an['final_ROOT_authority']['sha256']==H[str(R/'root-data-audit-receipt-v1.json')]
assert an['full']==metrics['full']==check['full'] and an['paired_quality_summary']==quality['summary']==check['quality_summary']
assert an['recommendation'] is None and an['feature_decision'] is False and an['affected_control_cohort'] is None and an['new_noise_or_freeze'] is False and an['new_master_or_feature_ledger_event'] is False
assert an['future_control2_run_or_outcomes'] is None and an['actual_fresh_arm_context']['count']==3 and an['actual_fresh_arm_context']['shared_cached_BASE_count']==1 and an['actual_fresh_arm_context']['control2_actual_run_or_outcomes'] is None
assert len(an['producing_run_timeline'])==6 and len(an['all311_directional_entries'])==311 and len(an['all296_adverse_names'])==296
assert set(an['descriptive_original_feature_contexts'])=={'boolean-lowreach','reflection-rescue','grid-counts','binary-aliases'}
run=js('report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688/run.json');sr=js('report/data/scip-baseline-corrected-ab5d7f0d/40779254550/run.json');freeze=js('report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json');assert run==an['source_and_profile']
assert run['base_reused_from']==freeze['comparison_BASE_source'] and run['workers']==sr['workers']==24 and run['cpus']==sr['cpus']==None
for k in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform']:assert run[k]==sr[k]
for arm in ['base','cand']:assert run['arms'][arm]['sha']==sr['arms']['base']['sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and run['arms'][arm]['opts']=={}
assert run['arms']['base']['build'] is None
bi=an['actual_BASE_identity'];assert bi['all1609_raw_objects_exact']==bi['all1609_raw_lines_exact']==True and bi['canonical_BASE_raw_sha256']==freeze['BASE_canonical_raw_objects_sha256'] and bi['canonical_BASE_CSV_sha256']==freeze['BASE_canonical_CSV_sha256'] and bi['CSV_field_comparisons']==16090 and bi['raw_differences']==bi['CSV_differences']==[]
# Active control outputs render once, with no invented affected-control table.
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','contexts','losses','quality','quality-summary','wrong-canaries','error-canaries','warnings','actual-costs','new-process','fresh-arms','timeline']:
 token='\\input{data/scip-corrected-ab5d7f0d/scip-baseline-control-1/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()];assert found==(['report/chapters/scip-control1.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
assert sum('\\input{chapters/scip-control1}' in p.read_text() for p in tex)==1
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert sm['features']==oldsm['features']
methods=sorted({x[k] for x in sm['features'] if x['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:assert rd(p)==old(p),p
fragments=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'));assert len(fragments)==7
for p in fragments:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf','report/features/generated/decision-impact.tex','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json']:assert rd(p)==old(p),p
# Exact reversal confines the wrapper/prose changes. Process wording in the
# scheduling paragraphs is separately reviewed, not reapproved by this check.
status=js(Q/'status-deltas.json');grouped={}
for d in status['files']:
 if d['path']!='PROTOCOL.md':grouped.setdefault(d['path'],[]).append(d)
for p,changes in grouped.items():
 b=rd(p)
 for d in reversed(changes):
  assert hashlib.sha256(b).hexdigest()==d['after_sha256'],p
  if d.get('appended'):assert b.endswith(d['appended'].encode());b=b[:-len(d['appended'].encode())]
  for x in reversed(d['replacements']):assert b.count(x['after'].encode())==1;b=b.replace(x['after'].encode(),x['before'].encode(),1)
  assert hashlib.sha256(b).hexdigest()==d['before_sha256'],p
 assert b==old(p),p
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for d in [wf,cv]:
 assert d['accepted_current_features']==37 and d['accepted_on']==15 and d['accepted_off']==22 and d['historical_master_performance_records']==42
 assert d['total_ledger_rows']==50 and d['chronological_performance_decision_events']==43 and d['scope_events']==1 and d['baseline_events']==6
 assert d['current_AB5_recommendations']==4 and d['current_AB5_on']==3 and d['current_AB5_off']==1 and d['historical_scip_recommendations_pending_validation']==11 and d['corrected_source_feature_measurements_pending']==16
 assert d['scip_control1']['run']==40817702688 and d['scip_control1']['descriptive_only']==True and d['scip_control1']['feature_decision']==False and d['scip_control1']['affected_control_cohort'] is None and d['scip_control1']['new_noise_or_freeze'] is False and d['scip_control1']['earlier_decisions_rescored'] is False
 assert d['scip_control1']['ROOT_DATA_sha256']==H[str(R/'root-data-audit-receipt-v1.json')]
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==14 and plan['source_specific_performance_decisions_pending']==16 and plan['remaining_controls']==1
 for k in ['current_scip_self_comparison_reference','current_scip_comparison_BASE_origin','current_scip_source_bound_noise']:
  assert d[k]==json.loads(old('report/data/campaign-execution/'+('workflow-status.json' if d is wf else 'checkpoint-validation.json')))[k]
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
assert wf['received_measurements_with_audit_pending']==wf['received_measurement_audits_pending']==[]
assert wf['pending_native_final_decisions']==[40822143774,40822498108,40822506191]
state={'status':'CORE PASS; final printed children/current pending-alias status binding pending','findings':[],'anchor':A,'master42_byte_exact':True,'ledger50_byte_exact':True,'latest_main_recommendations_unchanged':[37,15,22],'no_feature_recommendation_or_baseline_event':True,'preferred_outputs':outputs,'control_affected_cohort':None,'descriptive_context_counts':[55,6,6,57],'context_overlaps_not_summed_or_rescored':True,'fresh_AB5_arms':3,'cached_BASE_origin_count':1,'future_control2_run_outcomes':None,'all65_method_files_byte_exact':True,'all7_baseline_fragments_archive_impact_selector_calculator_frozen_self_exact':True,'all_feature_source_map_entries_exact':True,'wrapper_status_delta_exactly_reversible':True,'remaining_workflow_vs_advice_counts':[14,16],'runtime_process_scope':'Saved OP completion, pending DATA/advice and running/queued states are separate. Protocol/process reviewer owns scheduling/current-status policy and operator recovery.','scope':'Saved/printed descriptive control evidence, source/profile/cache/self roles, unchanged feature history and methods, exact controlled wrapper changes only. No raw3218/formula/source/kernel/math/tests or feature adjudication/noise refresh. Owner PDF/index/protocol process/runtime authority separate; no operations gate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('CORE CONTROL1 PASS:master42ledger50 exact;latest37same;noevent/noise/affectedcohort;14outputs/65methods7fragments exact;3fresharms.')
# Initial numeric readers use frozen preferred bytes. Exact composed layout
# reversals rebind those values, including the final twelve date/time breaks.
child_layout_bindings=[]
def eq_child(p,h):
 path=Path(p);actual_path=path if path.is_absolute() else W/path;b=rd(p);actual=hashlib.sha256(b).hexdigest()
 if actual==h:return
 name=actual_path.name
 if name in deltas and actual_path==W/P/name:
  d=deltas[name];assert h==d['before_sha256'] and actual==d['after_sha256'];back=b
  for x in reversed(d['replacements']):back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert hashlib.sha256(back).hexdigest()==h;child_layout_bindings.append({'path':str(actual_path),'reviewed_frozen_sha256':h,'current_sha256':actual,'scope':'Exact composed presentation reversal, no numerical replay.'});return
 assert False,str(p)
qr=js(O/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[] and qr['no_control_affected_cohort'] is True
assert qr['quality']['directions']==311 and qr['quality']['cases']==296 and qr['quality']['verified_printed_cells']==2799 and qr['quality']['verified_noncontext_cells']==2488 and qr['quality']['verified_descriptive_context_tag_cells']==311 and qr['quality']['all_cells_match'] is True
assert qr['descriptive_contexts']['rows']==4 and qr['descriptive_contexts']['verified_cells']==32 and qr['descriptive_contexts']['all_saved_cells_match']==qr['descriptive_contexts']['overlapping_no_sum_or_rescore']==True
assert qr['quality_summary']['rows']==6 and qr['quality_summary']['verified_cells']==18 and qr['quality_summary']['all6_saved_rows_and_all3_full_mean_gaps_retained'] is True
for p,h in qr['inputs_sha256'].items():eq_child(p,h)
er=js(O/'elapsed-process-review.json');assert er['status'].upper()=='PASS' and er['findings']==[]
for p,h in er['input_hashes'].items():eq_child(p,h)
for x in er['live_output_bindings']:eq_child(x['live_path'],x['sha256'])
ar=js(O/'authority-profile-review.json');assert ar['status'].upper()=='PASS' and ar['findings']==[] and ar['independent_prose_check']['status']=='PASS'
for p,h in ar['selected_input_snapshot_sha256'].items():
 # Global status/PDF/index and the later extended layout record are owner
 # bookkeeping; current controlled fields and final layout are checked here.
 if '/report/data/campaign-execution/' not in p and not p.endswith('/owner-layout-delta.json') and not p.endswith('/report/README.md') and not p.endswith('/report/chapters/introduction.tex'):eq_child(p,h)
timeline_delta=deltas['timeline.tex'];assert len(timeline_delta['replacements'])==13
for x in timeline_delta['replacements'][1:]:
 assert '\\newline' in x['after'] and '\\path{' in x['before']
 assert x['before'].replace('\\path{','').replace('}','')==x['after'].replace('\\path{','').replace('}','').replace('\\newline','')
for name in ['quality-layout-rebind.json','elapsed-process-layout-rebind.json']:js(O/name)
later_status_bindings=[]
for filename,expected,run_id in [
 ('a6ae27a70ff85883-integer-energy-root-data-receipt.json','a6ae27a70ff85883aab9b7f2191427928e936cb6f023c038081feea3825fdbc7',40822143774),
 ('f81e4e4e5e1707cf-finite-fibers-root-data-receipt.json','f81e4e4e5e1707cf9319bcd9f42dd733ffea4795f3675c7bced5cfd3ba8655ea',40822498108),
 ('e65ba1d27a4426fe-potts-elimination-root-data-receipt.json','e65ba1d27a4426fe4ab56251d56bd0b1a9591fe3a417102c7d83f57fa1272a66',40822506191)]:
 path=Q/'later-feature-DATA-status'/filename;rec=js(path);eq(path,expected)
 assert rec['run_id']==run_id and rec['source_epoch']=='scip-corrected-ab5d7f0d' and rec['recommendation'] is None and rec['assigned_ROOT_data_checks_complete'] is True
 later_status_bindings.append({'path':str(path),'sha256':expected,'run_id':run_id,'recommendation':None,'role':'Later finalDATA received only; numeric contents not reaudited or incorporated, judgment remains pending.'})
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':311,'quality_distinct_cases':296,'quality_printed_cells':2799,'quality_noncontext_cells':2488,'descriptive_context_tag_cells':311,'worse_incumbents':30,'weaker_bounds':281,'overlap':15,'lost_incumbent':'radar-2000-10-a-6_lat_7','all_three_full_gap_means_worse_retained':True,'descriptive_context_rows_cells':[4,32],'context_counts':[55,6,6,57],'quality_summary_rows_cells':[6,18],'full_summary_views':2,'two_actual_outside_all_context_cutoff_losses':['blend480','fo8'],'loss_raw_arm_rows':4,'actual_cost_instances':['telecomsp_nor_sun','truck'],'strict_severe_count':0,'new25k_process_observations_fields':[4,8],'warning_frames':{'total':7,'retained_matches':6,'new25k_separate':1},'individual_failure_instances':11,'canary_history_BASE_CAND_observation_rows':33,'actual_fresh_AB5_baseline_arms':3,'shared_cached_BASE_origin_count':1,'future_control2_results':None,'producing_run_windows':6,'window_timestamp_scope':'Literal naive run.started/run.finished strings for labeled producing workflows, no inferred per-arm start/finish, independence, distribution, confidence interval, unique cause or rescore.','final_twelve_timestamp_linebreaks_preserve_all_characters_and_reverse_exactly':True,'numeric_children_rebound_by_exact_layout_proof':child_layout_bindings,'child_receipts':{name:H[str(O/name)] for name in ['quality-table-review.json','elapsed-process-review.json','authority-profile-review.json','quality-layout-rebind.json','elapsed-process-layout-rebind.json']},'earlier_layout_addenda_scope':'Preserved as immutable earlier width-layout checks. The owner added twelve timestamp breaks afterward; this final aggregate verifies the complete final thirteen-replacement timeline reversal without value replay.','resolved_findings':ar['resolved_findings'],'current_pending_audit_aliases_equal':[],'later_final_DATA_packets_awaiting_judgment':[40822143774,40822498108,40822506191],'saved_OP_completion_and_later_DATA_not_advice':'At saved07:44 cutoff three OP-complete datasets awaitedDATA/advice. Three finalROOTDATA packets were later received; all recommendations remain null and delegated judgments pending. Fourteen workflow jobs remain at that operational cutoff while sixteen feature performance decisions remain pending. No feature metrics, advice, live runtime result or automatic rescore is integrated.','current_cache_and_noise_reference_unchanged':True,'later_DATA_status_header_bindings_only':later_status_bindings,'initial_f82c_UNRESOLVED_preserved_final_fa55_2a60_consistency_only':True,'no_runtime_correctness_source_or_operator_clearance_from_DATA_PASS':True,'no_recommendation_advice_rescore_newnoise_cache_tag_default_freeze_or_ledger_event':True,'pending_layout_index_bookkeeping':pending_layout_index_bookkeeping,'pending_status_index_bookkeeping':pending_status_index_bookkeeping,'excluded_scope':['Raw3218 reclassification','Metric/gap formula replay','Source/kernel/math proofs or tests/solves','Protocol/queue scheduling process and operator recovery approval','Owner PDF/visual checks','Later staged-data/index/evidence-count/review-pointer bookkeeping'],'no_operations_gate':True,'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. The corrected-source SCIP control is descriptive baseline evidence. It adds no recommendation, rescore, control affected cohort, noise reference, freeze or ledger event. The full results retain both actual cutoff proof losses, two elapsed costs, the new 25k watchdog risk, 311 adverse directions across 296 cases, the lost radar incumbent and all three worse mean gaps. Initial f82c UNRESOLVED remains distinct from the later bounded saved-consistency process receipts.\n\nThe four original feature cohorts are descriptive, overlapping contexts only. Exactly three fresh AB5 baseline arms are present: accepted self BASE, self CAND and control-1 CAND. Reused BASE copies count once; control-2 results remain null. Six producing-run windows preserve literal naive timestamps and imply no per-arm times, independence, distribution or automatic feature reassessment.\n\nAll 42 master records, 50 ledger rows, 37 latest recommendations, 65 method files, seven baseline fragments and archived material remain unchanged. Current source/profile and BASE/noise identities remain bound to accepted AB5 self407792. Wrapper/status edits reverse exactly to the old files. The current audit-pending aliases agree; three later final DATA packets have moved to judgment-pending status. The saved operational cutoff remains separate, and neither workflow completion nor DATA acceptance supplies performance advice.\n\nNine preferred outputs are literal copies and five presentation changes reverse exactly to their frozen originals. The final twelve timestamp breaks preserve every character and data value. No raw, formula, source, mathematical or test work was repeated. Protocol/process approval, operator observations, PDF layout and final index bookkeeping remain separate.\n')
print('FINAL CONTROL1 PASS:noevent/master42ledger50latest37same;311dirs2799cells296cases/4contexts/3fresharms;9literal5layoutreverse12timestampbreaks;65methods7fragments exact.')
for name in ['integration-review.json','integration-review.md','check-integration.py']:print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
