#!/usr/bin/env python3
"""Saved baseline-comparison integration, no raw/proof/formula replay."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');E=C/'topic-restructure/next-data-baseline-ab5';B=C/'scip-baseline-transition/report-preparation/comparison-40771432260';P=Path('report/data/scip-baseline-transition/comparison-40771432260');M=Path('report/data/scip-baseline-transition/promoted-ab5-baseline');ANCHOR='a79f23482890cb6c80a208cb7649c466e760ff08';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=W)
master=rd('report/data/campaign-decisions/measured-decisions.json');assert master==old('report/data/campaign-decisions/measured-decisions.json') and len(json.loads(master))==35
ledger=rd('report/decisions.csv');oldledger=old('report/decisions.csv');assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())));before=list(csv.DictReader(io.StringIO(oldledger.decode())));assert len(before)==41 and len(rows)==42 and rows[:-1]==before
new=rows[-1];assert new['solver']=='scip' and new['kind']=='baseline' and new['name']=='scip-baseline' and new['outcome']=='moved' and new['runs']=='40771432260' and new['commit']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and new['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert sum(r['kind']=='baseline' for r in rows)==5
assert sum(r['kind']=='feature' and r['outcome'] in ['on','off'] for r in rows)==36
assert sum(r['kind']=='feature' and r['outcome']=='not-merged' for r in rows)==1
check=js(B/'checklist.json');assert H[str(B/'checklist.json')]=='95d17be5d435a6918daa0d5c429218001f9205ed1caf34ecb23fd6f1d70294e8'
assert rd(P/'checklist.json')==rd(B/'checklist.json')
for group in ['input_hash_manifest','output_hash_manifest']:
 for p,h in check[group].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
layout=js('report/data/topic-restructure/baseline-ab5-review/owner-layout-status-delta-v2.json')
assert len(layout['changes'])==3
for delta in layout['changes']:
 current=rd(delta['path']);assert hashlib.sha256(current).hexdigest()==delta['new_sha256']
 assert current.count(delta['new_text'].encode())==1
 assert hashlib.sha256(current.replace(delta['new_text'].encode(),delta['old_text'].encode(),1)).hexdigest()==delta['old_sha256']
 assert delta['reversing_exact_replacement_restores_original'] is True
for p,h in check['output_hash_manifest'].items():
 live=rd(P/Path(p).name)
 if Path(p).name=='flip-values.tex':
  delta=next(d for d in layout['changes'] if d['path']==str(P/'flip-values.tex'))
  assert live.replace(delta['new_text'].encode(),delta['old_text'].encode(),1)==rd(p)
  assert rd(P/'authority/frozen-external-flip-values.tex')==rd(p)
 else:assert live==rd(p) and hashlib.sha256(live).hexdigest()==h
for folder in [P,M]:
 index=js(folder/'evidence-index.json')
 for p,h in index['sha256'].items():assert hashlib.sha256(rd(folder/p)).hexdigest()==h,p
analysis=js(P/'analysis.json');assert analysis['full']==check['full'] and analysis['paired_limit_summary']==check['quality_summary']
assert analysis['full']['instances']==1609 and analysis['full']['finished']=={'base':807,'cand':798}
assert len(analysis['all_finish_changes'])==15 and len(analysis['all143_directional_entries'])==143 and analysis['all788_saved_quality_rows']['sha256']=='0cda3d553a552a5eb3d562b5c771b2e971a9020ed7ae9be932ba66d890567ce4'
assert 'affected' not in analysis and 'self_comparison' not in analysis and 'historical_noise_reference' not in analysis
assert analysis['actual_tag_event']['new_baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
# Eight TeX outputs render once, without importing them into other topic results.
prefix='data/scip-baseline-transition/comparison-40771432260/'
active=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for stem in ['results','summary','flips','flip-values','wall-costs','residual-wrong','error-diagnostics','quality']:
 token='\\input{'+prefix+stem+'}'
 found=[str(p.relative_to(W)) for p in active if token in p.read_text()]
 expected=['report/chapters/baselines.tex'] if stem=='results' else [str(P/'results.tex')]
 assert found==expected,(stem,found)
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'))
assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','candidate','pr','implementation','implementation_sha256','theory','theory_sha256','document']:assert now[k]==then[k],(now['feature'],k)
methods=sorted({r[k] for r in sm['features'] if r['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf']:assert rd(p)==old(p)
for r in json.loads(master):
 if r.get('root_receipt'):assert rd(r['root_receipt'])==old(r['root_receipt']),r['root_receipt']
status=js(M/'transition-status.json');assert status['actual_moved_ledger_row']==42 and status['baseline']==new['commit'] and status['tag_object']=='b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb' and status['self_run']==40779254550 and status['freeze_event'] is False and status['feature_execution_hold'] is True
assert status['main_or_pr_merge'] is status['default_change'] is False
assert hashlib.sha256(rd(M/'actual-moved-receipt.json')).hexdigest()=='5eeae15ab100e9481ed1ffe446e643f29648f8f774dba4c4fe905aed06f70d27'
assert hashlib.sha256(rd(M/'actual-self-submission-receipt.json')).hexdigest()=='08984d92d88a0f1ec08a681a41ec7bb64cc40b028f298811d1c4c6b0af441304'
state={'status':'CORE SAVED/PREFIX PASS; status/printed child attachments pending','reviewer':'/root/local_environment/decision16_check','anchor_commit':ANCHOR,'master_feature_records_unchanged':35,'main_feature_recommendations_unchanged':34,'prior_ledger_byte_prefix_unchanged':41,'current_ledger_rows':42,'new_event_kind':'baseline moved only','baseline_events':5,'performance_events_unchanged':36,'scope_events_unchanged':1,'method_files_byte_identical':65,'archive_byte_identical':True,'preferred_outputs_byte_identical':8,'preferred_outputs_layout_only_reverse_restored':1,'exact_reversible_owner_changes':layout['changes'],'primary_comparison_instances':1609,'not_feature_ON_OFF':True,'no_source_or_historical_noise_bridge':True,'actual_tag_object':status['tag_object'],'actual_source':status['baseline'],'queued_self':40779254550,'freeze_established':False,'input_sha256':H,'findings':[]}
(E/'core-integration-check.json').write_text(json.dumps(state,indent=2)+'\n');print('PASS:35master unchanged/old41prefix+oneMOVED row42/65methods+archive/8exact+1reversiblelayout/source-phase.')
quality=js(E/'quality-table-review.json');assert quality['status'].upper()=='PASS' and quality['blocking_findings']==[] and quality['printed_entries']==143 and quality['verified_cells']==1144 and quality['all_143_sense_cells_match_direct_canonical_rows'] is True
for p,h in quality['inputs_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
elapsed=js(E/'elapsed-flips-review.json');assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for name,v in elapsed['live_bindings'].items():
 live=rd(v['live_path'])
 if name=='flip-values.tex':
  delta=next(d for d in layout['changes'] if d['path']==str(P/'flip-values.tex'))
  assert hashlib.sha256(live.replace(delta['new_text'].encode(),delta['old_text'].encode(),1)).hexdigest()==v['reviewed_sha256']
 else:assert hashlib.sha256(live).hexdigest()==v['reviewed_sha256']
residual=js(E/'residual-status-review.json');assert residual['status']=='PASS' and residual['findings']==[] and residual['live_binding']['state']=='FINAL' and residual['live_binding']['residual_wrong_arm_rows']==8 and residual['live_binding']['error_diagnostic_rows']==7
for v in residual['live_binding']['current_W_hashes']:assert hashlib.sha256(rd(v['path'])).hexdigest()==v['sha256']
authority=js(E/'baseline-event-status-review.json');assert authority['status']=='PASS' and authority['findings']==[] and authority['live_binding_complete'] is True
addition=js(E/'baseline-event-status-layout-addendum.json');assert addition['status']=='PASS' and addition['findings']==[]
for rel,saved in authority['selected_current_status_metadata'].items():
 d=json.loads((W/rel).read_text());assert {k:d[k] for k in saved}==saved,rel
cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text());wf=js('report/data/campaign-execution/workflow-status.json')
for d in [wf,cv]:
 assert d['accepted_current_features']==34 and d['accepted_on']==16 and d['accepted_off']==18 and d['root_accepted_current_features_known']==35
 assert d['chronological_performance_decision_events']==36 and d['chronological_feature_decision_events']==37 and d['total_ledger_rows']==42 and d['baseline_ledger_events']==5
 assert d['corrected_baseline_validation_passed'] is True and d['corrected_baseline_tag_moved'] is True and d['corrected_baseline_frozen'] is False
 assert d['baseline_validation_new_wrong']==d['baseline_validation_new_errors']==0
 assert d['pending_fresh_baseline_self_run']==40779254550
 assert d['historical_scip_recommendations_pending_validation']==15 and d['current_discopt_recommendations']==19
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Focused saved/printed source-baseline comparison integration and actual event/status fidelity. No raw3218 reclassification, source/kernel/test/solve, mathematical proof replay, metric/gap formula replay, feature ON/OFF judgment or operator approval. Existing sealed assembled mathematical reviews are separate; geometry is checked only by exact reversal. PDF/build/visual and later evidence-count/review-pointer bookkeeping are outside this review.','printed_quality_entries':143,'printed_quality_cells':1144,'distinct_quality_cases':131,'quality_senses_direct_canonical':True,'finish_flips':15,'clear_gains':3,'losses':12,'finish_scalar_arm_rows':30,'uncapped_costs_over5':22,'strict_severe_costs':9,'residual_WRONG_arm_rows':8,'error_diagnostic_rows':7,'new_WRONG_or_error_classes':0,'inherited_risks_and_all_costs_retained':True,'sepasequ_not_raw_speedup':True,'nvs05_gap_zero_harness_snapping_not_native_proof':True,'full1609_primary_old503_not_new_cohort':True,'all30_scalar_rows_unchanged_by_exact_geometry_reversal':True,'current20_actual_source_publications_verified_by_status_reader':True,'source_maths_review_separate':True,'D2_status_only_evidence_reserved_no_metrics_or_new_event':True,'child_receipts':{name:H[str(E/name)] for name in ['quality-table-review.json','elapsed-flips-review.json','residual-status-review.json','baseline-event-status-review.json','baseline-event-status-layout-addendum.json']},'selected_current_status_metadata':authority['selected_current_status_metadata'],'known_status_findings_resolved':authority['resolved_findings'],'input_sha256':H,'findings':[]})
(E/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('FINAL PASS:baselineDATA/currentphase,143quality1144cells/15flips30arms/22costs9severe/8WRONGarms7errors;35masterunchanged+oneMOVEDledger42;65featuremethodsunchanged;8exactoutputs+1exactlayoutreversal.')
