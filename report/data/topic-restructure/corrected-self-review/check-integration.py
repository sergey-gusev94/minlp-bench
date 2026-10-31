#!/usr/bin/env python3
"""AB5 actual self/freeze: read saved records and printed bindings; no calculation replay."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');B=C/'baseline-transition-20261028';O=C/'topic-restructure/next-data-corrected-self'
P=Path('report/data/scip-baseline-transition/frozen-ab5-self');Q=Path('report/data/topic-restructure/corrected-self-review');ANCHOR='8a5bf621f0e402fa2ba5e06bb79027859f1005c6';H={}
def rd(p):
 p=Path(p);v=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(v).hexdigest();return v
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+str(p)],cwd=W)
def eqhash(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
# Single actual frozen event; no performance or scope event is added.
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);assert rd(mrel)==old(mrel) and len(m)==36
lrel='report/decisions.csv';new=rd(lrel);before=old(lrel);assert new.startswith(before)
rows=list(csv.DictReader(io.StringIO(new.decode())));prior=list(csv.DictReader(io.StringIO(before.decode())));assert len(prior)==43 and len(rows)==44 and rows[:-1]==prior
assert rows[-1]['kind']=='baseline' and rows[-1]['outcome']=='frozen' and rows[-1]['runs']=='40779254550'
assert rows[-1]['commit']==rows[-1]['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert sum(r['kind']=='baseline' for r in rows)==6
assert sum(r['kind']=='feature' and r['outcome'] in ['on','off'] for r in rows)==37
assert sum(r['kind']=='feature' and r['outcome']=='not-merged' for r in rows)==1
mapping=js('report/data/campaign-execution/topic-map.json');assert rd('report/data/campaign-execution/topic-map.json')==old('report/data/campaign-execution/topic-map.json')
docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};active=[v for v in m if docs[v['feature']]=='main'];assert len(active)==35 and collections.Counter(v['accepted_recommendation'] for v in active)=={'on':16,'off':19}
for v in m:
 if v.get('root_receipt'):assert rd(v['root_receipt'])==old(v['root_receipt']),v['root_receipt']
# Actual authority is later than immutable preliminary metrics and descriptor.
freeze=js(P/'actual-self-freeze-receipt.json');eqhash(P/'actual-self-freeze-receipt.json','aefbdd9fcce2c06ed39822a27c10c8a14df4eb18c7e8f1e4a65a0e6584ba4e2f')
assert freeze==js(B/'promotion-self-ab5-v1/actual-self-freeze-receipt.json') and freeze['event']=='frozen' and freeze['result']=='PASS'
assert freeze['fixed_self_run_id']==freeze['comparison_origin_run_id']==40779254550 and freeze['actual_base_reused_from'] is None
assert freeze['comparison_BASE_source']=={'run':'/local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full','measured':'2026-10-28T20:51:00.895387'}
assert 'naive' in freeze['timestamp_role'] and 'UTC' in freeze['timestamp_role']
for p,h in freeze['input_hashes'].items():eqhash(p,h)
ack=js(P/'report-ledger-actual-frozen-ack.json');eqhash(P/'report-ledger-actual-frozen-ack.json','cf7d1adbed2f996d9195285a86c13d3af530858892abca0d885b1e2d083d6393')
check=js(P/'checklist.json');eqhash(P/'checklist.json','7b70caf69cda0aa50ca5cb8d254d84b08d60c85be4697b3cd83631abfac8035b')
peer=js(Q/'external-quantitative-peer.json');eqhash(Q/'external-quantitative-peer.json','c53b6ba17503553bab0f18c170646c3b4549ef8eda9acdd0b1f1ca92aa0521f1')
for p,h in check['input_hash_manifest'].items():eqhash(p,h)
ret=js(P/'retained-input-map.json')
for original,x in ret.items():eqhash(x['path'],x['sha256']);assert rd(original)==rd(x['path'])
layout=js(Q/'owner-layout-delta.json');outcomes={}
for original,h in check['output_hash_manifest'].items():
 name=Path(original).name;eqhash(original,h);live=rd(P/name)
 if name in layout['changes']:
  d=layout['changes'][name];assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256']
  assert live.count(d['after'].encode())==1
  back=live.replace(d['after'].encode(),d['before'].encode(),1)
  assert back==rd(original)==rd(P/'authority'/('frozen-external-'+name));outcomes[name]='exact reversible presentation-only delta'
 else:assert live==rd(original);outcomes[name]='byte-identical'
assert len(outcomes)==9 and sum(v=='byte-identical' for v in outcomes.values())==6 and len(layout['changes'])==3
for directory in [P,Q]:
 index=js(directory/'evidence-index.json')
 for rel,h in index['sha256'].items():eqhash(directory/rel,h)
an=js(P/'analysis.json');root=js(B/'scip-corrected-self-40779254550/root-metrics/root-metrics-prejudgment-v1.json');quality=js(B/'scip-corrected-self-40779254550/root-metrics/root-paired-limit-quality-v1.json')
assert an['full']==root['full']==check['full'];assert an['actual_freeze']==freeze and an['actual_ledger_acknowledgement']==ack
assert an['paired_quality_summary']==quality['summary']==check['quality_summary']
assert len(an['all62_directional_entries'])==62
run=js('report/data/scip-baseline-corrected-ab5d7f0d/40779254550/run.json');assert an['actual_metadata']==run
assert run['base_reused_from'] is None and 'base_reused_from' in run
assert run['solver']=='scip' and run['set']=='full' and run['workers']==24 and run['cpus'] is None and run['time_limit']==60 and run['memory_mb']==16000 and run['shift']==1
assert run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
for arm in ['base','cand']:assert run['arms'][arm]['sha']==freeze['baseline'] and run['arms'][arm]['opts']=={}
assert run['arms']['base']['build']==run['arms']['cand']['build']
assert freeze['comparison_BASE_source']['measured']==run['finished'] and freeze['comparison_BASE_source']['run']==run['dir']
assert an['actual_fresh_own_BASE']['BASE_canonical_raw_objects_sha256']==freeze['BASE_canonical_raw_objects_sha256']
assert an['actual_fresh_own_BASE']['BASE_canonical_CSV_sha256']==freeze['BASE_canonical_CSV_sha256']
# Content includes have one active occurrence each; no whole full-set table duplication.
active_tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','quality','wrong-canaries','error-canaries','warnings','kill-processes','actual-cost']:
 token='\\input{data/scip-baseline-transition/frozen-ab5-self/'+name+'}'
 found=[str(p.relative_to(W)) for p in active_tex if token in p.read_text()]
 assert found==(['report/chapters/baselines.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
# Mathematical and source identities remain old bindings; current status is a separate layer.
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
allowed={'corrected_candidate_validation_status','results_sha256','discussion_sha256'}
for now,then in zip(sm['features'],oldsm['features']):
 assert {k:v for k,v in now.items() if k not in allowed}=={k:v for k,v in then.items() if k not in allowed}
 for pathkey,hashkey in [('implementation','implementation_sha256'),('theory','theory_sha256')]:eqhash(now[pathkey],now[hashkey])
methods=sorted({r[k] for r in sm['features'] if r['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:assert rd(p)==old(p),p
baseline_math=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'))
for p in baseline_math:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf','report/data/scip-baseline-transition/promoted-ab5-baseline/feature-publication-complete-20.json']:assert rd(p)==old(p),p
statusdelta=js(Q/'pending-native-status-and-aggregate-table-delta.json')
for rel,d in statusdelta['paths'].items():assert hashlib.sha256(old(rel)).hexdigest()==d['before_sha256'];eqhash(rel,d['after_sha256'])
agg=next(r for r in m if r['feature']=='discopt-integer-aggregate-row');aggtex=rd('report/results/scip-integer-aggregate-row.tex').decode()
assert agg['accepted_recommendation']=='off' and agg['full']['finished']=={'base':609,'cand':612} and agg['affected']['instances']==848
assert 'Discopt & OFF & $609\\to612$ & '+format(agg['full']['sgm_ratio'],'.6f')+' & 848 & '+format(agg['affected']['sgm_ratio'],'.6f') in aggtex
assert 'conservative exposure screen' in aggtex
# Current metadata has all three frozen aliases, and no new feature result.
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json');status=js(P/'transition-status.json')
for d in [sm,wf,cv]:
 assert d['corrected_baseline_frozen'] is True and d['baseline_self_DATA_passed'] is True and d['frozen_self_comparison_run']==40779254550
 assert d['current_scip_self_comparison_reference']=='report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
 assert d['current_scip_comparison_BASE_origin']==freeze['comparison_BASE_source'] and d['current_scip_source_bound_noise']==freeze['self_noise']
 assert d['actual_freeze_receipt_sha256']==H[str(P/'actual-self-freeze-receipt.json')] and d['actual_frozen_ack_sha256']==H[str(P/'report-ledger-actual-frozen-ack.json')]
 assert d['baseline_transition_status']==str(P/'transition-status.json') and d['baseline_transition_status_sha256']==H[str(P/'transition-status.json')]
 assert d['baseline_ledger_events']==d['baseline_events']==d['chronological_baseline_events']==6
 assert not any(k in d for k in ['pending_fresh_baseline_self_run','pending_fresh_baseline_self_state'])
 assert d['scip_feature_dispatch_hold'] is False and d['scip_later_tiers_held'] is True
 assert d['runtime_first_tier_released']==['boolean-lowreach','reflection-rescue','grid-counts','binary-aliases'] and d['first_corrected_native_submission']==40799722530
 assert d['corrected_source_feature_measurements_pending']==20
for d in [wf,cv]:
 assert d['accepted_current_features']==35 and d['accepted_on']==16 and d['accepted_off']==19 and d['total_ledger_rows']==44
 assert d['historical_master_performance_records']==36 and d['chronological_performance_decision_events']==37 and d['scope_events']==1
 assert d['current_discopt_recommendations']==20 and d['current_discopt_on']==8 and d['current_discopt_off']==12
 assert d['historical_scip_recommendations_pending_validation']==15 and d['historical_scip_on_pending_validation']==8 and d['historical_scip_off_pending_validation']==7
 assert d['root_accepted_active_features_known']==36 and d['root_accepted_current_features_known']==37
 assert len(d['unincorporated_root_recommendations'])==1 and d['unincorporated_root_recommendations'][0]['feature']=='discopt-lp-unused-prework'
 assert d['unincorporated_root_recommendations'][0]['accepted_packet_sha256']=='d0681afa7dca5f4550462365290ed70cee8bdedea9b0f035541d320fe82bb4c5'
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==23 and plan['first_decisions']==6 and plan['historical_scip_repeats']==15 and plan['new_source_self']==0 and plan['remaining_controls']==2
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
# Presentation, archived source history and source-bound interpretation read separately.
readprose=['report/README.md','report/chapters/introduction.tex','report/chapters/baselines.tex','report/chapters/features.tex','report/baselines/frozen-references.tex','report/baselines/execution-and-controls.tex','report/tools/README.md']
for rel in readprose:rd(rel)
state={'status':'CORE PASS; printed and authority reader attachments pending','anchor_commit':ANCHOR,'reviewer':'/root/local_environment/decision16_check','scope':'Independent saved/printed/source-profile/authority/history integration check only; no raw3218, metric formulas, source/kernel/math/test/solver/cachefile audit. PDF, final evidence index counts and review-pointer bookkeeping are owner scope.','findings':[],'old_master36_bytes_exact':True,'old_ledger43_bytes_and_rows_exact':True,'new_ledger_rows':44,'baseline_events':6,'unchanged_main_recommendations':35,'unchanged_main_on_off':[16,19],'unchanged_master_records':36,'old_feature_noise_source_roles_retained':True,'methods65_byte_exact':True,'baseline_repair_files_byte_exact':baseline_math,'archive_exact':True,'all9_frozen_outputs':outcomes,'retained_input_copies':len(ret),'source_scope':'AB5-only actual self/cache/noise acceptance, not old-source rescore or feature recommendation. Submitted407997 is queued-only snapshot.','known_LP_final_is_explicitly_unincorporated':True,'pending_status_only_corrections_bound':True,'prior_aggregate_shared_table_reconciled_to_existing_OFF_record':True,'input_sha256':H}
(O/'core-integration-check.json').write_text(json.dumps(state,indent=2)+'\n')
print('CORE PASS:44ledger/6baseline;old43/36master exact;65methods/allrepairfiles exact;9outputs6exact+3reversible;ownAB5freeze/nofeatureevent.')
quality_reader=js(O/'quality-table-review.json');assert quality_reader['status'].upper()=='PASS' and quality_reader['blocking_findings']==[]
assert quality_reader['printed_entries']==62 and quality_reader['distinct_cases']==61 and quality_reader['verified_cells']==496 and quality_reader['all_62_sense_cells_match_direct_canonical_rows'] is True
for p,h in quality_reader['inputs_sha256'].items():eqhash(p,h)
canary_reader=js(O/'summary-canary-cost-review.json');assert canary_reader['verdict']=='PASS' and canary_reader['findings']==[]
canary_aliases={'canonical_root_metrics':B/'scip-corrected-self-40779254550/root-metrics/root-metrics-prejudgment-v1.json','canonical_actual_freeze':P/'actual-self-freeze-receipt.json','final_checklist':P/'checklist.json','final_peer':Q/'external-quantitative-peer.json','owner_layout_delta':Q/'owner-layout-delta.json','live_analysis':P/'analysis.json'}
for label,h in canary_reader['input_sha256'].items():eqhash(canary_aliases[label],h)
for name,v in canary_reader['live_output_bindings'].items():eqhash(P/name,v['sha256']);assert v['pass'] is True
authority_reader=js(O/'authority-profile-review.json');assert authority_reader['status'].upper()=='PASS' and authority_reader['findings']==[]
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':62,'quality_distinct_cases':61,'quality_printed_cells':496,'quality_senses_checked_directly_against_canonical_rows':True,'wrong_history_BASE_CAND_arm_rows':12,'error_history_BASE_CAND_arm_rows':21,'summary_class_rows':5,'literal_warning_frames':7,'known_kill_names':6,'actual_cost_rows':1,'actual_cost_fields':8,'retained_kill_counts':[5,6],'sole_cost_below_strict_ratio_threshold':True,'new_source_self_noise':freeze['self_noise'],'own_BASE_origin':freeze['comparison_BASE_source'],'own_BASE_raw_objects_sha256':freeze['BASE_canonical_raw_objects_sha256'],'own_BASE_canonical_CSV_sha256':freeze['BASE_canonical_CSV_sha256'],'naive_timestamp_not_converted_to_UTC_or_invented_arm_time':True,'both_fresh_arms_individually_matched_accepted_AB5_history':True,'future_cache_identity_requires_own_source_profile_origin_and_raw_CSV_match':True,'cache_storage_scope':'Verified actual fresh BASE artifacts/origin plus reviewed measured harness cache-write contract; no remote cachefile read or extra cache-key engine.','source_bound_self_noise_scope':'Only actual AB5 epoch and corresponding future declared-cohort rows. Old a767/820/noise/decisions remain unchanged; no variation distribution, rescore or universal full-set noise substitute.','canary_scope':'The inherited four WRONG/seven errors, seven rejected-initial-candidate warning frames and checked-API/B910 limitations remain in each arm. No full-stdout/global absence, original final-point replay,62PASS or global bug-freedom claim.','runtime_scope':'Actual freeze and row44 acknowledgment precede released first tier. Four first-tier heads only; later tiers held. Submitted Boolean is queued snapshot only, not DATA or feature performance. This review grants no operator/source/runtime approval.','pending_LP_scope':'Accepted delegated final d068 is acknowledged only as a known unincorporated next feature update. Master36/main35 and all old feature events remain exact.','child_receipts':{n:H[str(O/n)] for n in ['quality-table-review.json','summary-canary-cost-review.json','authority-profile-review.json']},'protocol_review_scope':'Current-status-only proposal9de0 is preserved; scheduler review and normative process review are separate. No normative protocol audit repeated.','exclusions':['Raw3218 reclassification','Metric/gap formulas or fresh statistics execution','Source/kernel/mathematical proof review','Tests, probes, solves or remote operations','Owner PDF/visual validation','Later PDF/hash/index/evidence count and review-pointer bookkeeping'],'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. The actual AB5 self-freeze and ledger row 44 agree with their saved authority. The previous 43 ledger rows and all 36 master records remain byte-exact; incorporated main advice remains 35 (16 ON and 19 OFF). All 65 feature-method files, the archive and baseline repair fragments are unchanged.\n\nThe nine preferred outputs retain six byte-exact files and three exactly reversible layout changes. All 62 adverse directions across 61 cases (496 cells), 12 WRONG and 21 ERROR history/BASE/CAND arm rows, seven literal warnings, six known kill names, five class-summary rows and the sole eight-field actual cost match saved records. Canonical senses are checked directly, without reference-based defaults.\n\nBoth fresh arms use AB5, harness 255, 24 automatic workers, empty options and no BASE reuse. The accepted own BASE is run 40779254550 with literal naive timestamp 2026-10-28T20:51:00.895387. New source-bound noise/cache acceptance does not rescore old sources or change prior feature advice. Known failures, five versus six kills, the 51.949-second cost and 61 quality-adverse cases remain explicit. No global correctness or zero-overhead claim follows.\n\nThe four-head first tier and queued Boolean submission are operational facts only. Later tiers remain held; the accepted LP packet remains explicitly unincorporated. Source/proof/raw/numerical formula audits, tests, solves, remote cache reads, operator approval, PDF and final bookkeeping are outside this review.\n')
print('FINAL PASS:self/freeze62directions496cells/61cases;12wrong21error/7warnings6killnames/1cost8fields;44ledger6baseline,master36/main35unchanged;65methods exact.')
for name in ['integration-review.json','integration-review.md','check-integration.py','quality-table-review.json','summary-canary-cost-review.json','authority-profile-review.json']:
 print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
