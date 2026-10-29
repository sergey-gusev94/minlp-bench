#!/usr/bin/env python3
"""Saved current-AB5 Boolean append, printed values and historical source roles only."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-boolean';P=Path('report/data/scip-corrected-ab5d7f0d/scip-boolean-lowreach/local/decision-evidence');Q=Path('report/data/topic-restructure/current-ab5-boolean-review');A='7d4003a35394066ed82772c56e9ed1ef12673d7b';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);before=json.loads(old(mrel));assert len(before)==38 and len(m)==39 and m[:38]==before
lrel='report/decisions.csv';l=rd(lrel);prev=old(lrel);assert l.startswith(prev);rows=list(csv.DictReader(io.StringIO(l.decode())));lr=list(csv.DictReader(io.StringIO(prev.decode())));assert len(lr)==46 and len(rows)==47 and rows[:46]==lr
newrow=rows[-1];assert newrow['solver']=='scip' and newrow['name']=='boolean-lowreach' and newrow['outcome']=='on' and newrow['runs'].split()==['40799722530','40779254550']
assert sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']];assert len(perf)==40
latest_m={x['feature']:x for x in m};assert len(latest_m)==38
latest_l={(x['solver'],x['name']):x for x in perf};assert len(latest_l)==38
for feat,x in latest_m.items():
 sol=x.get('solver',feat.split('-',1)[0]);y=latest_l[sol,feat.removeprefix(sol+'-')]
 assert y['outcome']==x['accepted_recommendation'] and y['commit']==x['candidate'] and y['runs'].split()==x.get('runs',[x['run']])
 assert x['merged'] is False and x['branch_switch_default']==('simplex' if feat=='discopt-highs-node-lp-v2' else 'off')
maprel='report/data/campaign-execution/topic-map.json';mapping=js(maprel);assert rd(maprel)==old(maprel);docs={f['id']:t['document'] for t in mapping['topics'] for f in t['features']};main=[x for x in latest_m.values() if docs[x['feature']]=='main'];assert len(main)==37 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':16,'off':21}
D=[x for x in main if x['feature'].startswith('discopt-')];N=[x for x in main if x['feature'].startswith('scip-')];oldN=[x for x in N if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'];currentN=[x for x in N if x['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf']
assert len(D)==22 and collections.Counter(x['accepted_recommendation'] for x in D)=={'on':8,'off':14}
assert len(oldN)==14 and collections.Counter(x['accepted_recommendation'] for x in oldN)=={'on':7,'off':7} and len(currentN)==1 and currentN[0]['accepted_recommendation']=='on'
# Old records are exact snapshots; their old recommendation_status strings are not rewritten.
for x in before:
 if x.get('root_receipt'):assert rd(x['root_receipt'])==old(x['root_receipt']),x['root_receipt']
assert [x for x in m if x['feature']=='scip-boolean-lowreach'][0]['recommendation_status']=='current'
v=m[-1];assert v['feature']=='scip-boolean-lowreach' and v['source_epoch']=='scip-corrected-ab5d7f0d';r=js(P/'decision-delegated-final-40799722530-v1.json');eq(P/'decision-delegated-final-40799722530-v1.json','9d04ff5ac4f77b13e8fcd35e171dd10825f8aee949f6718cf1a0b6cd81a3b341')
assert v['root_receipt']==str(P/'decision-delegated-final-40799722530-v1.json') and v['root_receipt_sha256']==H[v['root_receipt']]
assert v['accepted_recommendation']==v['numerical_default']==r['accepted_recommendation']==r['numerical_default']=='on' and v['judgment_override']==r['explicit_default_override']==False
assert v['candidate']==r['candidate']=='b43cf2e1cf650ac5e81b76803c2dbfb9706415a6' and v['baseline']==r['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert v['runs']==[str(i) for i in r['used_runs']]==['40799722530','40779254550'] and v['used_run_roles']==r['used_run_roles'] and v['feature_runs']==['40799722530'] and v['current_baseline_self_runs']==['40779254550']
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','bdaa4fc840945e5a8345940eb2e774cdb3f66be72b2feb1a83f1ffc9177b4d53')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
assert accepted['packet']['independent_judgment_review']['sha256']=='e091c97dc4db40fb97b7b949dbf0da383c9ff60986d5d98a67da217767df31ec'
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','6b1e9ef90ab2cb144188e18f4263d6684fa3bdc1788c021e0502df1120277f9c');eq(Q/'external-quantitative-peer.json','a9cc9c31938b36c220c06dc8ef3ed49162fdb2bbae37a09817aef74f28e265c0');assert check['peer_review']['status']=='PASS'
for p,h in check['input_hash_manifest'].items():eq(p,h)
layout=js(Q/'owner-layout-delta.json');outcomes={};deltas={Path(x['path']).name:x for x in layout['files']}
for p,h in check['output_hash_manifest'].items():
 eq(p,h);name=Path(p).name;live=rd(P/name)
 if name in deltas:
  d=deltas[name];assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256'];back=live
  for x in reversed(d['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority'/('frozen-external-'+name));outcomes[name]='exact reversible TeX presentation delta'
 else:assert live==rd(p);outcomes[name]='byte-exact'
assert len(outcomes)==12
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():eq(directory/p,h)
for original,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(original)==rd(x['retained'])
an=js(P/'analysis.json');g=js('report/features/generated/scip-boolean-lowreach-ab5/analysis.json')
assert v['full']==r['full']==an['full']==g['full']==check['full'] and v['affected']==r['prospective_cohort']['metrics']==g['affected']==check['original55_metrics'] and v['affected']['instances']==55
assert v['self_comparison_full']==g['self_comparison']==check['current_full_self_metrics']==r['current_AB5_self_noise']['full']
assert v['self_comparison_affected']==g['self_comparison_affected']==check['current_same55_self_metrics']==r['current_AB5_self_noise']['original55']
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_quality_summary']==check['quality_summary'] and v['adverse_retention']==r['adverse_retention'] and v['limits']==g['full_limit_comparison_from_summary']
assert 'historical_noise_reference' not in g and g['self_comparison_directory']=='report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
run=js(v['artifacts']+'/run.json');selfrun=js(g['self_comparison_directory']+'/run.json');freeze=js('report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['workers']==selfrun['workers']==24 and run['cpus']==selfrun['cpus']==None
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform']:assert run[key]==selfrun[key],key
assert run['arms']['base']['sha']==selfrun['arms']['base']['sha']==selfrun['arms']['cand']['sha']==v['baseline'] and run['arms']['base']['opts']==selfrun['arms']['base']['opts']==selfrun['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']=={'presolving/booleanlowreach/enabled':'TRUE'}
assert run['arms']['base']['build'] is None and selfrun['arms']['base']['build'].endswith(v['baseline']+'-'+run['results_recipe'])
assert an['actual_BASE_identity']['all1609_raw_objects_exact'] is True and an['actual_BASE_identity']['all1609_raw_lines_exact'] is True
assert an['actual_BASE_identity']['canonical_BASE_raw_sha256']==freeze['BASE_canonical_raw_objects_sha256'] and an['actual_BASE_identity']['canonical_BASE_CSV_sha256']==freeze['BASE_canonical_CSV_sha256']
assert an['actual_BASE_identity']['CSV_field_comparisons']==16090 and an['actual_BASE_identity']['CSV_differences']==an['actual_BASE_identity']['raw_differences']==[]
assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
# Original declarations and historical artifacts remain exact; current table is one separate full55 view.
affected='report/data/scip-boolean-lowreach/declaration/affected.txt';assert rd(affected)==old(affected)
assert len(rd(affected).decode().splitlines())==55
assert len(r['all_original_cohort_rows'])==55 and len(r['full']['gained'])==15 and not r['full']['lost'] and not r['full']['borderline_flips']
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','cohort','gains','gain-values','quality','quality-summary','wrong-canaries','error-canaries','warnings','actual-cost']:
 token='\\input{data/scip-corrected-ab5d7f0d/scip-boolean-lowreach/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()]
 assert found==(['report/results/scip-boolean-lowreach.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
# Exact source-header metadata reversal; all mathematical/algorithmic bytes remain their prior version.
md=js(Q/'implementation-metadata-delta.json');leaf=rd(md['path']);assert H[md['path']]==md['after_sha256'];back=leaf
for x in reversed(md['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(md['path']) and hashlib.sha256(back).hexdigest()==md['before_sha256']
for live,stored in [('report/features/scip-boolean-lowreach.tex','historical-a767-implementation.tex'),('report/results/scip-boolean-lowreach.tex','historical-a767-current-result.tex'),('report/topics/discussion/boolean-exact.tex','historical-a767-joint-discussion.tex')]:assert rd(P/'authority'/stored)==old(live)
prov='report/provenance/scip-boolean-lowreach.tex';assert rd(prov).startswith(old(prov))
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for key in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[key]==then[key]
 if now['solver']=='scip' and now['feature']=='boolean-lowreach':
  assert now['candidate']==v['candidate'] and now['historical_measured_candidate_a767']==then['candidate'] and now['current_performance_run']==40799722530 and now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d' and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
 else:assert now['candidate']==then['candidate']
 for key,hk in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if key in now:eq(now[key],now[hk])
methods=sorted({x[key] for x in sm['features'] if x['document']=='main' for key in ['theory','implementation']});assert len(methods)==65
for path in methods:
 if path!=md['path']:assert rd(path)==old(path),path
fragments=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'));assert len(fragments)==7
for path in fragments:assert rd(path)==old(path),path
for path in ['report/heuristics.tex','report/heuristics.pdf','report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json','report/data/scip-baseline-transition/promoted-ab5-baseline/feature-publication-complete-20.json']:assert rd(path)==old(path),path
# Scope the current view by source identity rather than mutating historical record strings.
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for d in [wf,cv]:
 assert d['accepted_current_features']==37 and d['accepted_on']==16 and d['accepted_off']==21 and d['historical_master_performance_records']==39
 assert d['total_ledger_rows']==47 and d['chronological_performance_decision_events']==40 and d['scope_events']==1 and d['baseline_events']==6
 assert d['current_discopt_recommendations']==22 and d['current_discopt_on']==8 and d['current_discopt_off']==14
 assert d['current_AB5_recommendations']==1 and d['current_AB5_on']==1 and d['current_AB5_off']==0 and d['historical_scip_recommendations_pending_validation']==14
 assert d['historical_scip_on_pending_validation']==7 and d['historical_scip_off_pending_validation']==7 and d['corrected_source_feature_measurements_pending']==19
 assert d['corrected_baseline_frozen'] is True and d['frozen_self_comparison_run']==40779254550
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
impact=rd('report/features/generated/decision-impact.tex').decode();matching=[line for line in impact.splitlines() if '\\hyperref[ch:scip-boolean-lowreach]' in line];assert len(matching)==1 and '15/0 & 0/0 & 0.953302 & 0.241883 & on' in matching[0]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/boolean-exact.tex','report/results/scip-boolean-lowreach.tex','report/provenance/scip-boolean-lowreach.tex']:rd(path)
state={'status':'CORE PASS; final printed child attachments and selector-review binding pending','findings':[],'anchor':A,'old38_records_value_exact':True,'old46_CSV_bytes_and_rows_exact':True,'new_master_records':39,'latest_unique_master_features':38,'main_latest_features':37,'main_latest_ON_OFF':[16,21],'ledger_rows':47,'performance_events':40,'scope_events':1,'baseline_events':6,'current_AB5_ON_features':1,'historical_a767_pending':[14,7,7],'unchanged_Discopt':[22,8,14],'current_recommendation':'on','numerical_default':'on','override':False,'same_original55_included_once':True,'historical_record_status_strings_unmodified':True,'current_self_and_BASE':40779254550,'historical_source_noise_not_reused':True,'preferred_outputs':outcomes,'old_implementation_result_discussion_snapshots_exact':True,'old_provenance_bytes_prefix_exact':True,'methods':{'literal_byte_identical':64,'metadata_header_exact_reverse':1,'all_substantive_bodies_preserved':65},'baseline_fragments7_archive_frozen_history_exact':True,'current_source_map_and_metrics_bindings_PASS':True,'impact_has_one_current_Boolean_row':True,'scope':'Saved/printed/source/profile/cohort/noise authority and append-only source-epoch history. No raw3218/formula/source/kernel/math/tests. Scheduler owns focused last-record-selector behavior review; PDF/index bookkeeping separate. No operations or operator gate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('CORE PASS Boolean39master/47ledger/latest37;old38/46exact;AB5oneON/14a767pending;64methods+1metadatareverse7fragments.')
qr=js(O/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[]
assert qr['quality']['entries']==qr['quality']['cases']==64 and qr['quality']['verified_printed_cells']==576 and qr['quality']['verified_nonmembership_cells']==512 and qr['quality']['verified_In55_flags']==64 and qr['quality']['inside55']==2 and qr['quality']['outside55']==62 and qr['quality']['all_cells_match'] is True and qr['quality']['availability_change_lists_empty'] is True
assert qr['affected55']['rows']==55 and qr['affected55']['verified_cells']==495 and qr['affected55']['all_cells_match'] is True
assert qr['clear_gains']['saved_count']==qr['clear_gains']['printed_count']==15 and qr['clear_gains']['all15_inside_original55']==qr['clear_gains']['all15_candidate_nodes_zero_saved_official_and_printed']==True
for p,h in qr['inputs_sha256'].items():eq(p,h)
er=js(O/'elapsed-canary-review.json');assert er['status'].upper()=='PASS' and er['findings']==[]
for p,h in er['input_hashes'].items():eq(p,h)
for x in er['live_output_bindings']:eq(x['live_path'],x['live_sha256'])
ar=js(O/'authority-profile-review.json');assert ar['status'].upper()=='PASS' and ar['findings']==[] and ar['live_binding_complete'] is True
for p,h in ar['current_status_prose_sha256'].items():eq(p,h)
# No statistics or solver/harness behavior changed in this data review. The
# independent scheduler owns the impact selector code's separate review/tests.
assert rd('report/tools/analyze_run.py')==old('report/tools/analyze_run.py')
selector_hash=hashlib.sha256(rd('report/tools/decision_impact_table.py')).hexdigest()
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':64,'quality_distinct_cases':64,'quality_printed_cells':576,'quality_nonmembership_cells':512,'quality_In55_flags':64,'quality_inside_outside':[2,62],'cohort55_printed_cells':495,'cohort55_included_once':True,'clear_gains':15,'clear_gains_all_inside_original55_and_zero_CAND_nodes':True,'zero_node_claim_not_extended_to_all55':True,'gain_scalar_arm_rows':30,'feature_self_summary_views':4,'individual_failure_canary_instances':11,'failure_history_BASE_CAND_observation_rows':33,'literal_initial_warning_frames':7,'actual_uncapped_cost_rows_fields':[1,8],'cost_above5_is_retained_not_excused_by_self_watchdog_context':True,'no_availability_changes_claim_matches_saved_lists':True,'all_child_receipts':{n:H[str(O/n)] for n in ['quality-table-review.json','elapsed-canary-review.json','authority-profile-review.json']},'cached_BASE_identity_scope':'BASE metadata build is null because it is reused, not rebuilt. SameAB5/selfprofile/recipe/origin, literal naive timestamp and independently audited1609raw-object/line+16090CSV-field identity are bound from saved evidence; no raw replay.','current_55_noise':'Current AB5 self407792 same55 rows only; old400775/a767 diagnostic and feature runs remain historical. Full self ratio is not a substitute for same55 noise.','prior_recommendation_status_current_string_scope':'Retained as original snapshot bytes. Current/historical classification uses last feature record and measured baseline identity; no old master field is mutated.','implementation_scope':'Only current source header and explicit historical local-qualification metadata change; reversing four replacements recovers whole previous implementation. Mathematical/algorithmic bytes, original commands and results remain exact.','standard_calculator_unchanged':True,'impact_selector_code_review':'Excluded here. Scheduler owns independent focused last-record-selector review and its tests. This receipt verifies the displayed single currentBoolean row and selected records, not code/test behavior.','impact_selector_snapshot_sha256':selector_hash,'data_review_does_not_gate_operations':True,'owner_bookkeeping_exclusions':['PDF/page/log visual checks','Staged-data/evidence counts and indexes updated after copying this receipt','Review pointer additions','Separate impact-selector code review/test receipt'],'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. The first current-AB5 Boolean ON judgment agrees with numerical ON. Its saved quantities, direct canonical senses, original 55-case cohort, current source-bound self/noise and own cached BASE identity agree. All 15 clear gains are inside the original cohort and have zero candidate nodes; that zero-node claim does not cover all 55 cases. All 64 adverse rows, 11 failure identities, seven warning frames and the real 51.951-second cost remain explicit. The known self watchdog kill does not excuse that cost.\n\nThe old 38 master records and 46 CSV ledger rows are exact prefixes. The appended master has 39 historical records; selecting the last record per feature gives 38 unique features, including 37 in the main document (16 ON and 21 OFF). One current AB5 ON replaces only the current Boolean view; 14 other native recommendations retain historical a767 scope. The old Boolean OFF and ON chronology, source epochs and noise references remain unchanged.\n\nAll 64 other method files and seven baseline repair fragments are byte-identical. Four header and historical-qualification metadata replacements reverse exactly to the original Boolean implementation. Original implementation, result and joint-discussion snapshots are retained, and historical provenance remains an exact prefix before its current append.\n\nThis review uses saved records and printed tables. It repeats no raw classification, formula, source, kernel, mathematical or test audit and grants no operator approval. The separate impact-selector code/tests review belongs to the scheduler; PDF and final index bookkeeping remain with the report owner.\n')
print('FINAL DATA PASS currentAB5Boolean39records47ledger;latest37=16ON21OFF;old38/46exact;64quality576cells55cohort495cells;15gains;64methods+metadatareverse7fragments.')
for name in ['integration-review.json','integration-review.md','check-integration.py']:
 print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
