#!/usr/bin/env python3
"""D2 saved/printed integration; no raw reclassification or formulas."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');E=C/'topic-restructure/next-data-discopt-control2';B=C/'scip-baseline-transition/report-preparation/discopt-control2-40771856920';P=Path('report/data/supplementary-baseline-controls/discopt-2-40771856920');Q=Path('report/data/topic-restructure/discopt-control2-review');ANCHOR='d7fce9c025f9c492c83975062f16f9ca9c1db06a';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=W)
for p,n in [('report/data/campaign-decisions/measured-decisions.json',35),('report/decisions.csv',42)]:
 data=rd(p);assert data==old(p)
 assert len(json.loads(data) if p.endswith('.json') else list(csv.DictReader(io.StringIO(data.decode()))))==n
check=js(P/'checklist.json');assert H[str(P/'checklist.json')]=='2c70d4e39f831f2b09e13d77b88a2c8e3046a4c9161169035e1968ba5f056ecb'
assert rd(P/'checklist.json')==rd(B/'checklist.json')
assert check['peer_review']['status']=='PASS' and check['peer_review']['sha256']=='ea8342f3c165568db5566223bfbfe6e5a9544f21aa2a23232fc6c9fea32eb656'
assert hashlib.sha256(rd(Q/'external-author-peer-review.json')).hexdigest()==check['peer_review']['sha256']
for p,h in check['input_hash_manifest'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
presentation=js(Q/'owner-presentation-delta.json');assert presentation['exact_reverse_recovers_frozen_bytes'] is True
for p,h in check['output_hash_manifest'].items():
 frozen=rd(p);live=rd(P/Path(p).name);assert hashlib.sha256(frozen).hexdigest()==h
 if Path(p).name=='results.tex':
  assert hashlib.sha256(live).hexdigest()==presentation['live_sha256']=='f4b47d50b648fdc7c5508df446627b6b8ee5bd004808562593413d4a26b7d9ca'
  assert live.count(presentation['after'].encode())==1
  assert live.replace(presentation['after'].encode(),presentation['before'].encode(),1)==frozen==rd(P/'authority/frozen-external-results.tex')
 else:assert live==frozen
index=js(P/'evidence-index.json')
for p,h in index['sha256'].items():assert hashlib.sha256(rd(P/p)).hexdigest()==h,p
mapping=js(P/'retained-input-map.json')
for canonical,rel in mapping.items():
 assert rd(rel['retained'])==rd(canonical) and hashlib.sha256(rd(rel['retained'])).hexdigest()==rel['sha256'],canonical
analysis=js(P/'analysis.json');assert analysis['primary_origin_to_D2_full']==check['primary_full'] and analysis['primary_origin_to_D2_quality_summary']==check['primary_quality_summary']
assert analysis['primary_origin_to_D2_full']['instances']==1609 and len(analysis['primary_origin_to_D2_all37_directional_entries'])==37
run=js('report/data/discopt-baseline-control-2/40771856920/run.json')
assert run['arms']['base']['sha']==run['arms']['cand']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert run['arms']['base']['opts']==run['arms']['cand']['opts']=={}
assert run['time_limit']==60 and run['set']=='full' and run['workers']==24 and run['cpus'] is None and run['memory_mb']==16000 and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
assert run['base_reused_from']['run'].endswith('40616068911-discopt-full')
# New D2 wrapper immediately follows D1; each new output renders once.
execution=rd('report/baselines/execution-and-controls.tex').decode();first='\\input{chapters/discopt-control1}';second='\\input{chapters/discopt-control2}';assert execution.index(first)<execution.index(second) and not execution[execution.index(first)+len(first):execution.index(second)].strip()
active=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for stem in ['results','summary','timeline','quality','context','origin-costs','fresh-costs']:
 token='\\input{data/supplementary-baseline-controls/discopt-2-40771856920/'+stem+'}'
 found=[str(p.relative_to(W)) for p in active if token in p.read_text()]
 expected=['report/chapters/discopt-control2.tex'] if stem=='results' else [str(P/'results.tex')]
 assert found==expected,(stem,found)
sm=js('report/data/campaign-execution/current-source-chapters.json');methods=sorted({r[k] for r in sm['features'] if r['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for p in methods:assert rd(p)==old(p),p
for p in ['report/heuristics.tex','report/heuristics.pdf','report/chapters/discopt-control1.tex']:assert rd(p)==old(p),p
old_d1_files=subprocess.check_output(['git','ls-tree','-r','--name-only',ANCHOR,'report/data/discopt-baseline-control-1'],cwd=W,text=True).splitlines()
for p in old_d1_files:assert rd(p)==old(p),p
for r in json.loads(rd('report/data/campaign-decisions/measured-decisions.json')):
 if r.get('root_receipt'):assert rd(r['root_receipt'])==old(r['root_receipt']),r['root_receipt']
wf=js('report/data/campaign-execution/workflow-status.json');cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv]:
 assert d['accepted_current_features']==34 and d['accepted_on']==16 and d['accepted_off']==18 and d['root_accepted_current_features_known']==35 and d['total_ledger_rows']==42
 assert d['supplementary_control2_saved_evidence_incorporated']==40771856920 and d['supplementary_control2_data_acceptance_sha256']=='14c9497bb0da4c2064c2509ccb6ba9b40a221fdeb75b0b18854eb1a274ef655d'
 data=d['discopt_control2'];assert data['primary_directional_entries']==37 and data['primary_distinct_adverse_cases']==36 and data['primary_actual_costs_over5']==2 and data['primary_strict_severe']==0 and data['separate_D1CAND_to_D2CAND_actual_costs_over5']==3 and data['separate_D1CAND_to_D2CAND_strict_severe']==1 and data['fresh_same_profile_arms']==3
 assert data['feature_or_baseline_event'] is data['noise_reference_change'] is data['prior_decisions_rescored'] is False
 assert d['corrected_baseline_frozen'] is False and d['pending_fresh_baseline_self_run']==40779254550
assert cv['measured_matrix_sha256']==H['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==H['report/decisions.csv']
state={'status':'CORE SAVED/HISTORY PASS; printed/profile children pending attachment','reviewer':'/root/local_environment/decision16_check','anchor_commit':ANCHOR,'matrix_records_byte_identical':35,'ledger_rows_byte_identical':42,'main_feature_recommendations_unchanged':34,'main_on_unchanged':16,'main_off_unchanged':18,'no_new_feature_or_baseline_event':True,'unchanged_feature_method_files':65,'archive_and_D1_byte_identical':True,'D1_data_files_checked':len(old_d1_files),'preferred_outputs_byte_identical':7,'preferred_results_reversible_presentation_only':1,'primary_pair':'originBASE40616068911 toD2CAND40771856920','supplement_pair':'D1CAND40644002760 toD2CAND40771856920','fresh_baseline_observations':3,'source':'8740242d1688072bd9b444cc106a5b2370ccad86','full_instances':1609,'role':'Accepted descriptive control data only; no feature judgment, freeze, noise update or recalibration','input_sha256':H,'findings':[]}
(E/'core-integration-check.json').write_text(json.dumps(state,indent=2)+'\n');print('PASS:D2core saved/profile/pair/once-only-render;35matrix42ledger/D1/archive/65methods unchanged;7exact+1reversiblepresentation.')
quality=js(E/'quality-table-review.json');assert quality['status'].upper()=='PASS' and quality['blocking_findings']==[] and quality['printed_entries']==37 and quality['verified_cells']==296 and quality['all_37_sense_cells_match_direct_canonical_rows'] is True
for p,h in quality['inputs_sha256'].items():assert hashlib.sha256(rd(p)).hexdigest()==h,p
elapsed=js(E/'elapsed-context-review.json');assert elapsed['verdict']=='PASS' and elapsed['findings']==[]
for item in elapsed['live_bindings'].values():assert hashlib.sha256(rd(item['live_path'])).hexdigest()==item['sha256']==item['reviewed_sha256']
roles=js(E/'profile-role-review.json');assert roles['status']=='PASS' and roles['findings']==[] and roles['live_binding_complete'] is True
# Core checks above independently bind actual D2 metadata; the role review's global
# runtime wording is excluded from this stable data receipt and reviewed separately.
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Focused D2 saved/printed/profile/source/BASE/fresh-arm/history integration. No raw3218 reclassification, metric/gap formulas, method/kernel/theory/source audit, tests, solves, feature judgment, operator approval or noise calibration. The concurrent finite-log/self runtime-status delta has its own administrative rebind and is excluded here. PDF/visual/build/evidence-index-count bookkeeping remains owner scope.','quality_directional_entries':37,'quality_cells':296,'quality_distinct_cases':36,'canonical_sense_direct_on_all37':True,'summary_comparisons':3,'fixed_context_arm_rows':9,'timeline_rows':4,'primary_origin_BASE_to_D2_CAND_over5_costs':2,'primary_strict_severe':0,'supplemental_D1_CAND_to_D2_CAND_over5_costs':3,'supplemental_strict_severe':1,'kan_peaks_tuple_differences_retained':True,'three_fresh24_observations':['originBASE40616068911 countedonce','D1CAND40644002760','D2CAND40771856920'],'not_fresh24_replicates':['origin featureCAND40616068911','administrative recovery40655812264','historical48-worker self40441271447','cachedBASE copies'],'all_primary_losses_missing_values_and_finite_values_retained':True,'no_automatic_rescoring_or_noise_reference_replacement':True,'no_statistical_independence_distribution_or_unique_cause_claim':True,'all7_TeX_outputs_render_once':True,'frozen_checklist_sha256':H[str(P/'checklist.json')],'author_peer_sha256':check['peer_review']['sha256'],'child_receipts':{n:H[str(E/n)] for n in ['quality-table-review.json','elapsed-context-review.json','profile-role-review.json']},'presentation_only_exact_reverse':presentation,'input_sha256':H,'findings':[]})
(E/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('FINAL D2 PASS:37quality296cells/36cases;summary3/context9/timeline4;2primary+3freshcosts;35matrix42ledger/D1/archive/65methods exact;noevent/noiserefchange.')
