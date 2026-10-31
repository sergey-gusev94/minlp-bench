#!/usr/bin/env python3
"""Saved current-AB5 grid append and report fidelity; no raw or solver audit."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-grid';P=Path('report/data/scip-corrected-ab5d7f0d/scip-grid-counts/local/decision-evidence');Q=Path('report/data/topic-restructure/current-ab5-grid-review');A='3196bdcb314e1b17a4e1513a9dad291b9939d95a';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);before=json.loads(old(mrel));assert len(before)==40 and len(m)==41 and m[:40]==before
lrel='report/decisions.csv';b=old(lrel);n=rd(lrel);assert n.startswith(b);rows=list(csv.DictReader(io.StringIO(n.decode())));oldrows=list(csv.DictReader(io.StringIO(b.decode())));assert len(oldrows)==48 and len(rows)==49 and rows[:48]==oldrows
assert (rows[-1]['solver'],rows[-1]['name'],rows[-1]['outcome'])==('scip','grid-counts','on') and rows[-1]['runs'].split()==['40806296755','40779254550']
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']];assert len(perf)==42 and sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest_m={x['feature']:x for x in m};latest_l={(x['solver'],x['name']):x for x in perf};assert len(latest_m)==len(latest_l)==38
for feat,x in latest_m.items():
 sol=x.get('solver',feat.split('-',1)[0]);y=latest_l[sol,feat.removeprefix(sol+'-')];assert y['commit']==x['candidate'] and y['outcome']==x['accepted_recommendation'] and y['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if feat=='discopt-highs-node-lp-v2' else 'off')
for x in before:
 if x.get('root_receipt'):assert rd(x['root_receipt'])==old(x['root_receipt']),x['root_receipt']
maprel='report/data/campaign-execution/topic-map.json';mp=js(maprel);assert rd(maprel)==old(maprel);docs={f['id']:t['document'] for t in mp['topics'] for f in t['features']};main=[x for x in latest_m.values() if docs[x['feature']]=='main'];assert len(main)==37 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':16,'off':21}
D=[x for x in main if x['feature'].startswith('discopt-')];N=[x for x in main if x['feature'].startswith('scip-')];hist=[x for x in N if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'];cur=[x for x in N if x['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'];assert len(D)==22 and collections.Counter(x['accepted_recommendation'] for x in D)=={'on':8,'off':14};assert len(hist)==12 and collections.Counter(x['accepted_recommendation'] for x in hist)=={'on':5,'off':7};assert len(cur)==3 and all(x['accepted_recommendation']=='on' for x in cur)
v=m[-1];r=js(P/'decision-delegated-final-40806296755-v1.json');eq(P/'decision-delegated-final-40806296755-v1.json','8c8350948a607daa39bdcd303448cb90b2d28629a562475696048d3863284fd1')
assert v['feature']=='scip-grid-counts' and v['source_epoch']=='scip-corrected-ab5d7f0d' and v['root_receipt']==str(P/'decision-delegated-final-40806296755-v1.json') and v['root_receipt_sha256']==H[v['root_receipt']]
assert v['accepted_recommendation']==v['numerical_default']==r['accepted_recommendation']==r['numerical_default']=='on' and v['judgment_override']==r['explicit_default_override']==False
assert v['candidate']==r['candidate']=='0864c85f396ca42fe2b18ee7e169f6e145972d1f' and v['baseline']==r['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert v['runs']==[str(x) for x in r['used_runs']]==['40806296755','40779254550'] and v['used_run_roles']==r['used_run_roles'] and v['feature_runs']==['40806296755'] and v['current_baseline_self_runs']==['40779254550']
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','6f4b7a2d7a9888658d766a47d2bc00bf14962ddea7dcd50dcdd7b701b7c7c7d4')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
assert accepted['packet']['independent_judgment_review']['sha256']=='ffe9c593c68dd7c5f779ba411f9833e31e55099a0dd93439127a4a234239bed5'
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','59e7e32c0c7ae357b161e4005b35b6bd2318379624c3c1d613b347a25dc90ed8');eq(Q/'external-quantitative-peer.json','b28a91d804db6b0f8af66fde95f36ddb899e8e73e86b51ae34f34466acfc9efa');assert check['peer_review']['status']=='PASS'
for p,h in check['input_hash_manifest'].items():eq(p,h)
outputs={};layout=js(Q/'owner-layout-delta.json');deltas={Path(x['path']).name:x for x in layout['files']}
for p,h in check['output_hash_manifest'].items():
 eq(p,h);name=Path(p).name;live=rd(P/name)
 if name in deltas:
  d=deltas[name];assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256'];back=live
  for x in reversed(d['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority'/('frozen-external-'+name));outputs[name]='exact reversible ragged-right calibration paragraph'
 else:assert live==rd(p);outputs[name]='literal byte-exact'
assert len(outputs)==12 and sum(v=='literal byte-exact' for v in outputs.values())==11
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():eq(directory/p,h)
for p,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(p)==rd(x['retained'])
an=js(P/'analysis.json');g=js('report/features/generated/scip-grid-counts-ab5/analysis.json')
assert v['full']==r['full']==an['full']==g['full']==check['full'] and v['affected']==r['prospective_cohort']['metrics']==g['affected']==check['original6_metrics'] and v['affected']['instances']==6
assert v['self_comparison_full']==g['self_comparison']==check['current_full_self_metrics']==r['current_AB5_self_noise']['full']
assert v['self_comparison_affected']==g['self_comparison_affected']==check['current_same6_self_metrics']==r['current_AB5_self_noise']['original6']
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_quality_summary']==check['quality_summary'] and v['adverse_retention']==r['adverse_retention'] and v['limits']==g['full_limit_comparison_from_summary']
assert 'historical_noise_reference' not in g and g['self_comparison_directory']=='report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
run=js(v['artifacts']+'/run.json');sr=js(g['self_comparison_directory']+'/run.json');freeze=js('report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['workers']==sr['workers']==24 and run['cpus']==sr['cpus']==None
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform']:assert run[key]==sr[key],key
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==v['baseline'] and run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']=={'presolving/gridcounts/enabled':'TRUE'} and run['arms']['base']['build'] is None
assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
baseid=an['actual_BASE_identity'];assert baseid['all1609_raw_objects_exact'] is True and baseid['all1609_raw_lines_exact'] is True and baseid['canonical_BASE_raw_sha256']==freeze['BASE_canonical_raw_objects_sha256'] and baseid['canonical_BASE_CSV_sha256']==freeze['BASE_canonical_CSV_sha256'] and baseid['CSV_field_comparisons']==16090 and baseid['CSV_differences']==baseid['raw_differences']==[]
# One current complete six-row display; old55/source and every earlier comparison remain in history.
aff='report/data/scip-grid-counts/declaration/affected.txt';assert rd(aff)==old(aff) and len(rd(aff).decode().splitlines())==6
assert len(r['all_original_cohort_rows'])==6 and len(r['full']['gained'])==4 and not r['full']['lost'] and not r['full']['borderline_flips']
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','cohort','gains','gain-values','quality','quality-summary','wrong-canaries','error-canaries','warnings','actual-cost']:
 token='\\input{data/scip-corrected-ab5d7f0d/scip-grid-counts/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()];assert found==(['report/results/scip-grid-counts.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
assert not any('\\input{features/generated/scip-grid-counts-ab5/affected}' in p.read_text() for p in tex)
md=js(Q/'implementation-metadata-delta.json');leaf=rd(md['path']);assert H[md['path']]==md['after_sha256'];back=leaf
for x in reversed(md['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(md['path']) and hashlib.sha256(back).hexdigest()==md['before_sha256']
for live,stored in [('report/features/scip-grid-counts.tex','historical-a767-implementation.tex'),('report/results/scip-grid-counts.tex','historical-a767-current-result.tex'),('report/topics/discussion/grid-counts.tex','historical-a767-joint-discussion.tex')]:assert rd(P/'authority'/stored)==old(live)
prov='report/provenance/scip-grid-counts.tex';assert rd(prov).startswith(old(prov))
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[k]==then[k]
 if now['solver']=='scip' and now['feature']=='grid-counts':
  assert now['candidate']==v['candidate'] and now['historical_measured_candidate_a767']==then['candidate'] and now['current_performance_run']==40806296755 and now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d' and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
 else:assert now['candidate']==then['candidate']
 for k,hk in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if k in now:eq(now[k],now[hk])
methods=sorted({x[k] for x in sm['features'] if x['document']=='main' for k in ['theory','implementation']});assert len(methods)==65
for path in methods:
 if path!=md['path']:assert rd(path)==old(path),path
frags=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'));assert len(frags)==7
for path in frags:assert rd(path)==old(path),path
for path in ['report/heuristics.tex','report/heuristics.pdf','report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:assert rd(path)==old(path),path
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for d in [wf,cv]:
 assert d['accepted_current_features']==37 and d['accepted_on']==16 and d['accepted_off']==21 and d['historical_master_performance_records']==41
 assert d['total_ledger_rows']==49 and d['chronological_performance_decision_events']==42 and d['scope_events']==1 and d['baseline_events']==6
 assert d['current_discopt_recommendations']==22 and d['current_discopt_on']==8 and d['current_discopt_off']==14
 assert d['current_AB5_recommendations']==3 and d['current_AB5_on']==3 and d['current_AB5_off']==0 and d['historical_scip_recommendations_pending_validation']==12 and d['historical_scip_on_pending_validation']==5 and d['historical_scip_off_pending_validation']==7
 assert d['corrected_source_feature_measurements_pending']==17 and d['corrected_baseline_frozen'] is True and d['frozen_self_comparison_run']==40779254550
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==19 and plan['first_decisions']==5 and plan['historical_scip_repeats']==12 and plan['remaining_controls']==2
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
# Separately reviewed protocol-status block owns actual control submission process.
control_submission=js(C/'baseline-transition-20261028/native-control-submissions/40817702688.json');control_workflow=js(C/'baseline-transition-20261028/native-control-submissions/40817702688-workflow.json')
impact=rd('report/features/generated/decision-impact.tex').decode();lines=[line for line in impact.splitlines() if '\\hyperref[ch:scip-grid-counts]' in line];assert len(lines)==1 and ('4/0 & 0/0 & '+format(v['full']['sgm_ratio'],'.6f')+' & '+format(v['affected']['sgm_ratio'],'.6f')+' & on') in lines[0]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/grid-counts.tex','report/results/scip-grid-counts.tex','report/provenance/scip-grid-counts.tex']:rd(path)
state={'status':'CORE PASS; final printed child attachments pending','findings':[],'anchor':A,'old40_master_records_exact':True,'old48_ledger_bytes_and_rows_exact':True,'master_records':41,'latest_unique_features':38,'main_latest_features':37,'main_latest_ON_OFF':[16,21],'ledger_rows':49,'performance_events':42,'scope_events':1,'baseline_events':6,'current_AB5_ON_features':3,'historical_a767_pending':[12,5,7],'unchanged_Discopt':[22,8,14],'accepted_recommendation':'on','numerical_default':'on','override':False,'preferred_outputs':outputs,'all6_current_cohort_rows_included_once':True,'current_self_and_cached_BASE':40779254550,'same6_noise_not_fullself_or_oldsource':True,'historical_implementation_result_discussion_snapshots_exact':True,'old_provenance_byte_prefix_exact':True,'methods':{'literal_files':64,'metadata_header_whole_old_file_reverse':1,'all_substantive_bodies_preserved':65},'baseline_fragments7_archive_frozen_self_exact':True,'published_selector_and_calculator_unchanged':True,'current_impact_has_one_grid_row':True,'scope':'Saved/printed authority/profile/cohort/self/cache source roles, latest source-specific record and append-only history only. No raw3218, formula, source/kernel/math/test replay. Owner PDF/index and other operator work are separate; this is not an operations gate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('CORE PASS grid41records49ledger/latest37same;old40/48exact;AB5threeON/12hist;12outputs11exact+layoutreverse64methods+headerreverse7fragments.')
qr=js(O/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[]
assert qr['quality']['directions']==70 and qr['quality']['cases']==68 and qr['quality']['verified_cells']==560 and qr['quality']['all_cells_match'] is True and qr['quality']['all70outside_original6'] is True and qr['quality']['no_availability_changes'] is True
assert qr['cohort6']['rows']==6 and qr['cohort6']['verified_cells']==48 and qr['cohort6']['all_cells_match'] is True and qr['cohort6']['all6_candidate_optimal_zero_nodes']==qr['cohort6']['all6_exact_candidate_objective_equals_bound']==qr['cohort6']['included_once_without_generated_duplicate']==True
assert qr['quality_summary']['rows']==6 and qr['quality_summary']['verified_cells']==18 and qr['quality_summary']['all_saved_counts_and_three_gap_means_retained'] is True
for p,h in qr['inputs_sha256'].items():eq(p,h)
er=js(O/'elapsed-canary-review.json');assert er['status'].upper()=='PASS' and er['findings']==[]
for p,h in er['input_hashes'].items():eq(p,h)
for x in er['live_output_bindings']:eq(x['live_path'],x['live_sha256'])
ar=js(O/'authority-profile-review.json');assert ar['status'].upper()=='PASS' and ar['findings']==[] and ar['independent_prose_check']['status']=='PASS'
for p,h in ar['selected_input_sha256'].items():
 if '/report/data/campaign-execution/' not in p:eq(p,h)
for d in [wf,cv]:
 plan=d['remaining_benchmark_job_plan'];assert plan['current_AB5_reflection_completed_and_incorporated']==40801619924 and plan['current_AB5_grid_completed_and_incorporated']==40806296755
assert 40817702688 not in wf['completed_successful_runs']
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':70,'quality_distinct_cases':68,'quality_printed_cells':560,'quality_worse_incumbents':3,'quality_weaker_bounds':67,'quality_overlap':2,'all_quality_adverse_cases_outside_original6':True,'cohort6_printed_cells':48,'all6_CAND_zero_nodes_and_objective_equals_bound':True,'clear_gains':4,'gain_scalar_arm_rows':8,'gain_scalar_printed_cells':48,'clique70_saved_primal6348_dual4925_distinct':True,'feature_self_summary_views':4,'quality_summary_rows_cells':[6,18],'all_three_aggregate_gap_means_improve_without_erasing_individual_deficits':True,'individual_failure_canary_instances':11,'failure_history_BASE_CAND_observation_rows':33,'literal_warning_frames':7,'actual_uncapped_cost_rows_fields':[1,8],'actual_watchdog_cost_seconds':r['uncapped_wall_costs']['all_increases_over5s'][0]['increase_seconds'],'known_self_watchdog_context_is_not_exemption_or_unique_cause':True,'no_incumbent_or_finite_bound_availability_changes':True,'one_global_attainer_not_independently_forced_bits':True,'main_copy_policy_scope':'Documented main/copy route gates do not establish zero optional overhead, outside-cohort or correctness exemptions, complete callback/copy traces or a current activation count.','all_child_receipts':{n:H[str(O/n)] for n in ['quality-table-review.json','elapsed-canary-review.json','authority-profile-review.json']},'cache_noise_scope':'Current accepted ownAB5self407792 with literal naive origin timestamp, same source/profile/recipe/host and saved raw/CSV BASE identity. Same6 source-bound self noise, not olda767 or full-self substitution. No raw replay or remote cachefile read.','method_scope':'64 methods literal byte-exact plus grid source/measurement header and historical qualification metadata exactly reversible to wholeoldfile. Historical run rows remain retained in linked provenance; all65 substantive bodies and seven baseline fragments unchanged.','reflection_clone_metadata_miskey_corrected':'Plan separately preserves currentreflection40801619924 and currentgrid40806296755; no old input or measurement changes.','protocol_process_scope':'Owner retains separate trailing-Current-status-only process review61316d79 for three currentON decisions and submitted/queued control1 da867/be047. This data review does not repeat or approve normative process or operations. Control1 supplies no DATA result or baseline/feature event here.','published_selector_and_calculator_reused_without_changes_or_new_tests':True,'no_operations_gate_or_operator_approval':True,'bookkeeping_exclusions':['Owner PDF/page/log/visual checks','Later staged-data index/evidence counts/review pointers after copying receipt'],'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. The current AB5 grid ON judgment agrees with numerical ON and its saved authority, actual source profile, original six-case cohort and matching source-bound self/noise. All four clear gains are inside that cohort. All six candidate rows finish at zero nodes with equal objective and bound; this identifies one verified global optimal attainer and does not prove each bit is independently forced.\n\nAll 70 adverse directions across 68 cases, three favorable aggregate gap means, individual deficits, inherited failures and seven warning frames remain explicit. The real 51.926739748-second watchdog cost is retained; known self-kill context gives no exemption or unique cause. Main/copy policy is not a cost, outside-cohort or correctness exemption.\n\nThe old 40 master records and 48 ledger rows remain exact prefixes. The new master has 41 records and the ledger 49 rows; latest selection still gives 37 main recommendations (16 ON and 21 OFF). Three native ON results are current AB5 evidence; 12 other native recommendations retain a767 scope. Original implementation/result/discussion snapshots and historical provenance remain unchanged before the current append.\n\nAll 64 other method files and seven baseline fragments are byte-identical; grid metadata changes reverse exactly to the whole old implementation. The calculator and previously reviewed selector are unchanged. This review repeats no raw, formula, source, mathematical or test audit and grants no operator approval. The separate protocol-status process review and owner PDF/index bookkeeping remain outside scope.\n')
print('FINAL DATA PASS AB5grid41records49ledger/latest37same;old40/48exact;3currentON12hist;70directions560cells/6cohort48cells/4gains;11outputs exact1layoutreverse.')
for name in ['integration-review.json','integration-review.md','check-integration.py']:print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
