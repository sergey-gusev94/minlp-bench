#!/usr/bin/env python3
"""Saved current-AB5 reflection append and report fidelity; no raw or solver audit."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-reflection';P=Path('report/data/scip-corrected-ab5d7f0d/scip-reflection-rescue/local/decision-evidence');Q=Path('report/data/topic-restructure/current-ab5-reflection-review');A='f0f5247ac06fc43e3547aad7aadab2aa4128f6fc';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);before=json.loads(old(mrel));assert len(before)==39 and len(m)==40 and m[:39]==before
lrel='report/decisions.csv';b=old(lrel);n=rd(lrel);assert n.startswith(b);rows=list(csv.DictReader(io.StringIO(n.decode())));oldrows=list(csv.DictReader(io.StringIO(b.decode())));assert len(oldrows)==47 and len(rows)==48 and rows[:47]==oldrows
assert (rows[-1]['solver'],rows[-1]['name'],rows[-1]['outcome'])==('scip','reflection-rescue','on') and rows[-1]['runs'].split()==['40801619924','40779254550']
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']];assert len(perf)==41 and sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest_m={x['feature']:x for x in m};latest_l={(x['solver'],x['name']):x for x in perf};assert len(latest_m)==len(latest_l)==38
for feat,x in latest_m.items():
 sol=x.get('solver',feat.split('-',1)[0]);y=latest_l[sol,feat.removeprefix(sol+'-')];assert y['commit']==x['candidate'] and y['outcome']==x['accepted_recommendation'] and y['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if feat=='discopt-highs-node-lp-v2' else 'off')
for x in before:
 if x.get('root_receipt'):assert rd(x['root_receipt'])==old(x['root_receipt']),x['root_receipt']
maprel='report/data/campaign-execution/topic-map.json';mp=js(maprel);assert rd(maprel)==old(maprel);docs={f['id']:t['document'] for t in mp['topics'] for f in t['features']};main=[x for x in latest_m.values() if docs[x['feature']]=='main'];assert len(main)==37 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':16,'off':21}
D=[x for x in main if x['feature'].startswith('discopt-')];N=[x for x in main if x['feature'].startswith('scip-')];hist=[x for x in N if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'];cur=[x for x in N if x['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'];assert len(D)==22 and collections.Counter(x['accepted_recommendation'] for x in D)=={'on':8,'off':14};assert len(hist)==13 and collections.Counter(x['accepted_recommendation'] for x in hist)=={'on':6,'off':7};assert len(cur)==2 and all(x['accepted_recommendation']=='on' for x in cur)
v=m[-1];r=js(P/'decision-delegated-final-40801619924-v1.json');eq(P/'decision-delegated-final-40801619924-v1.json','6a3e7c39599bb1f1a7f4dc6aba4a39ce498f9bb463dd758959559a9372072bbd')
assert v['feature']=='scip-reflection-rescue' and v['source_epoch']=='scip-corrected-ab5d7f0d' and v['root_receipt']==str(P/'decision-delegated-final-40801619924-v1.json') and v['root_receipt_sha256']==H[v['root_receipt']]
assert v['accepted_recommendation']==v['numerical_default']==r['accepted_recommendation']==r['numerical_default']=='on' and v['judgment_override']==r['explicit_default_override']==False
assert v['candidate']==r['candidate']=='fc8cc5ddb83f7badba4db4919b558c117daddb2a' and v['baseline']==r['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert v['runs']==[str(x) for x in r['used_runs']]==['40801619924','40779254550'] and v['used_run_roles']==r['used_run_roles'] and v['feature_runs']==['40801619924'] and v['current_baseline_self_runs']==['40779254550']
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','0ae9f64b7ace512e03059926943c7439bc7acaab32ab1b4fb4eed445660fde62')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
assert accepted['packet']['independent_judgment_review']['sha256']=='810912908261306769614516bd621a48e9fa72598ed1be96ba35582f48e6abea'
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','29b1163fdf5fad6582fcdcd5820d00a1069769277dc09edfd1d394b2171c3e8d');eq(Q/'external-quantitative-peer.json','aff3ffcf122bb6e367623ffa2448cd769b4e434ee7f4f78ea3ae0902564b477a');assert check['peer_review']['status']=='PASS'
for p,h in check['input_hash_manifest'].items():eq(p,h)
outputs={}
for p,h in check['output_hash_manifest'].items():eq(p,h);name=Path(p).name;assert rd(P/name)==rd(p);outputs[name]=h
assert len(outputs)==12
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():eq(directory/p,h)
for p,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(p)==rd(x['retained'])
an=js(P/'analysis.json');g=js('report/features/generated/scip-reflection-rescue-ab5/analysis.json')
assert v['full']==r['full']==an['full']==g['full']==check['full'] and v['affected']==r['prospective_cohort']['metrics']==g['affected']==check['original6_metrics'] and v['affected']['instances']==6
assert v['self_comparison_full']==g['self_comparison']==check['current_full_self_metrics']==r['current_AB5_self_noise']['full']
assert v['self_comparison_affected']==g['self_comparison_affected']==check['current_same6_self_metrics']==r['current_AB5_self_noise']['original6']
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_quality_summary']==check['quality_summary'] and v['adverse_retention']==r['adverse_retention'] and v['limits']==g['full_limit_comparison_from_summary']
assert 'historical_noise_reference' not in g and g['self_comparison_directory']=='report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
run=js(v['artifacts']+'/run.json');sr=js(g['self_comparison_directory']+'/run.json');freeze=js('report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['workers']==sr['workers']==24 and run['cpus']==sr['cpus']==None
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform']:assert run[key]==sr[key],key
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==v['baseline'] and run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']=={'presolving/reflectionrescue/enabled':'TRUE'} and run['arms']['base']['build'] is None
assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
baseid=an['actual_BASE_identity'];assert baseid['all1609_raw_objects_exact'] is True and baseid['all1609_raw_lines_exact'] is True and baseid['canonical_BASE_raw_sha256']==freeze['BASE_canonical_raw_objects_sha256'] and baseid['canonical_BASE_CSV_sha256']==freeze['BASE_canonical_CSV_sha256'] and baseid['CSV_field_comparisons']==16090 and baseid['CSV_differences']==baseid['raw_differences']==[]
# One current complete six-row display; old55/source and every earlier comparison remain in history.
aff='report/data/scip-reflection-rescue/declaration/affected.txt';assert rd(aff)==old(aff) and len(rd(aff).decode().splitlines())==6
assert len(r['all_original_cohort_rows'])==6 and len(r['full']['gained'])==5 and not r['full']['lost'] and not r['full']['borderline_flips']
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','cohort','gains','gain-values','quality','quality-summary','wrong-canaries','error-canaries','warnings','actual-cost']:
 token='\\input{data/scip-corrected-ab5d7f0d/scip-reflection-rescue/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()];assert found==(['report/results/scip-reflection-rescue.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
assert not any('\\input{features/generated/scip-reflection-rescue-ab5/affected}' in p.read_text() for p in tex)
md=js(Q/'implementation-metadata-delta.json');leaf=rd(md['path']);assert H[md['path']]==md['after_sha256'];back=leaf
for x in reversed(md['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(md['path']) and hashlib.sha256(back).hexdigest()==md['before_sha256']
for live,stored in [('report/features/scip-reflection-rescue.tex','historical-a767-implementation.tex'),('report/results/scip-reflection-rescue.tex','historical-a767-current-result.tex'),('report/topics/discussion/reflection-rescue.tex','historical-a767-joint-discussion.tex')]:assert rd(P/'authority'/stored)==old(live)
prov='report/provenance/scip-reflection-rescue.tex';assert rd(prov).startswith(old(prov))
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[k]==then[k]
 if now['solver']=='scip' and now['feature']=='reflection-rescue':
  assert now['candidate']==v['candidate'] and now['historical_measured_candidate_a767']==then['candidate'] and now['current_performance_run']==40801619924 and now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d' and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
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
 assert d['accepted_current_features']==37 and d['accepted_on']==16 and d['accepted_off']==21 and d['historical_master_performance_records']==40
 assert d['total_ledger_rows']==48 and d['chronological_performance_decision_events']==41 and d['scope_events']==1 and d['baseline_events']==6
 assert d['current_discopt_recommendations']==22 and d['current_discopt_on']==8 and d['current_discopt_off']==14
 assert d['current_AB5_recommendations']==2 and d['current_AB5_on']==2 and d['current_AB5_off']==0 and d['historical_scip_recommendations_pending_validation']==13 and d['historical_scip_on_pending_validation']==6 and d['historical_scip_off_pending_validation']==7
 assert d['corrected_source_feature_measurements_pending']==18 and d['corrected_baseline_frozen'] is True and d['frozen_self_comparison_run']==40779254550
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==20 and plan['first_decisions']==5 and plan['historical_scip_repeats']==13 and plan['remaining_controls']==2
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
queue=js(C/'baseline-transition-20261028/native-run-submissions/queue-boundary-grid-running-aliases-queued.json');assert wf['active_submissions']==queue['active_runs']
impact=rd('report/features/generated/decision-impact.tex').decode();lines=[line for line in impact.splitlines() if '\\hyperref[chap:scip-reflection-rescue]' in line];assert len(lines)==1 and ('5/0 & 0/0 & '+format(v['full']['sgm_ratio'],'.6f')+' & '+format(v['affected']['sgm_ratio'],'.6f')+' & on') in lines[0]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/reflection-rescue.tex','report/results/scip-reflection-rescue.tex','report/provenance/scip-reflection-rescue.tex']:rd(path)
state={'status':'CORE PASS; final printed child attachments pending','findings':[],'anchor':A,'old39_master_records_exact':True,'old47_ledger_bytes_and_rows_exact':True,'master_records':40,'latest_unique_features':38,'main_latest_features':37,'main_latest_ON_OFF':[16,21],'ledger_rows':48,'performance_events':41,'scope_events':1,'baseline_events':6,'current_AB5_ON_features':2,'historical_a767_pending':[13,6,7],'unchanged_Discopt':[22,8,14],'accepted_recommendation':'on','numerical_default':'on','override':False,'all12_preferred_outputs_byte_exact':True,'all6_current_cohort_rows_included_once':True,'current_self_and_cached_BASE':40779254550,'same6_noise_not_fullself_or_oldsource':True,'historical_implementation_result_discussion_snapshots_exact':True,'old_provenance_byte_prefix_exact':True,'methods':{'literal_files':64,'metadata_header_whole_old_file_reverse':1,'all_substantive_bodies_preserved':65},'baseline_fragments7_archive_frozen_self_exact':True,'published_selector_and_calculator_unchanged':True,'current_impact_has_one_reflection_row':True,'scope':'Saved/printed authority/profile/cohort/self/cache source roles, latest source-specific record and append-only history only. No raw3218, formula, source/kernel/math/test replay. Owner PDF/index and other operator work are separate; this is not an operations gate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('CORE PASS reflection40records48ledger/latest37same;old39/47exact;AB5twoON/13hist;12outputs exact64methods+headerreverse7fragments.')
qr=js(O/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[] and qr['quality']['directions']==77 and qr['quality']['cases']==76 and qr['quality']['verified_cells']==616 and qr['quality']['all_cells_match'] is True and qr['quality']['all77outside_original6'] is True and qr['quality']['no_availability_losses'] is True
assert qr['cohort6']['rows']==6 and qr['cohort6']['verified_cells']==48 and qr['cohort6']['all_cells_match'] is True and qr['cohort6']['all6_candidate_optimal_zero_nodes']==True and qr['cohort6']['all6_exact_candidate_objective_equals_bound']==True and qr['cohort6']['included_once_without_generated_duplicate']==True
for p,h in qr['inputs_sha256'].items():eq(p,h)
er=js(O/'elapsed-canary-review.json');assert er['status'].upper()=='PASS' and er['findings']==[]
for p,h in er['input_hashes'].items():eq(p,h)
for x in er['live_output_bindings']:eq(x['live_path'],x['sha256'])
ar=js(O/'authority-profile-review.json');assert ar['status'].upper()=='PASS' and ar['findings']==[] and ar['independent_prose_check']['status']=='PASS'
for p,h in ar['selected_input_sha256'].items():
 if '/report/data/campaign-execution/' not in p:eq(p,h)
state.update({'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':77,'quality_distinct_cases':76,'quality_printed_cells':616,'quality_worse_incumbents':2,'quality_weaker_bounds':75,'quality_overlap':1,'all_quality_adverse_cases_outside_original6':True,'cohort6_printed_cells':48,'all6_CAND_zero_nodes_and_objective_equals_bound':True,'clear_gains':5,'gain_scalar_arm_rows':10,'gain_scalar_printed_cells':60,'feature_self_summary_views':4,'common_full_ratio_slower_retained':v['full']['both_finished_sgm_ratio'],'single_common_cohort_case_context_not_aggregate_speedproof':True,'individual_failure_canary_instances':11,'failure_history_BASE_CAND_observation_rows':33,'literal_warning_frames':7,'actual_uncapped_cost_rows_fields':[1,8],'actual_watchdog_cost_seconds':51.93998066871427,'known_self_watchdog_context_is_not_exemption_or_unique_cause':True,'positive_final_primal_means_and_topopt_incumbent_appearance_retained':True,'worse_dual_mean_and_all_adverse_missing_finite_fields_retained':True,'no_incumbent_or_finite_bound_disappearance':True,'copy_policy_scope':'No universal copied-instance exclusion or imported main-instance-only policy. Copied/internal activity and complete callback traces are unmeasured; no runtime activation, cost allocation or zero-overhead inference.','source_label_correction_scope':'Additive745b50b9/ecc records correct prose source label only. Original9fca and original metrics, quality, note and index retain their hashes; no source/measurement/decision correction.','all_child_receipts':{n:H[str(O/n)] for n in ['quality-table-review.json','elapsed-canary-review.json','authority-profile-review.json']},'cache_role_scope':'No fresh feature BASE rebuild; metadata buildnull is expected for reused ownAB5self407792. Same source/profile/recipe/host, literal naive timestamp and independently audited raw/CSV BASE identity are bound from saved records without raw replay.','current_vs_historical_scope':'Two current AB5 ON results and13 historical a767 native recommendations. Original source records and their status strings remain exact snapshots; last record per feature and baseline identity define current views.','method_scope':'64 methods literal byte-exact plus reflection current header/historical-qualification metadata exactly reversible to wholeoldfile. All65 substantive bodies and seven repair fragments unchanged.','published_selector_reused_without_new_code_or_tests':True,'no_operations_gate_or_operator_approval':True,'bookkeeping_exclusions':['Owner PDF/page/log/visual checks','Later staged-data index/evidence counts/review pointers after copying receipt'],'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. The current AB5 reflection ON judgment matches numerical ON and its saved authority, source profile, original six-case cohort and matching source-bound self-reference. The five clear gains and all six final zero-node attainers remain explicit. Full time improves while common-finished time is slightly slower; the one common cohort case supplies context rather than a general speed claim.\n\nAll 77 adverse directions across 76 cases, the favorable final/primal mean gaps and new topopt incumbent, the worse dual mean, 11 inherited failure identities, seven warning frames and the real 51.939980669-second cost remain retained. The self watchdog history does not excuse that cost. Reflection has no universal copied-instance exclusion; copied activity and individual timing causes remain unmeasured.\n\nThe old 39 master records and 47 CSV rows remain exact prefixes. The master now has 40 historical records and the ledger 48 rows; selecting the latest record per feature still gives 37 main recommendations (16 ON and 21 OFF). Two native ON results are current AB5 evidence; 13 other native recommendations retain a767 scope. The original implementation, result and discussion are retained and historical provenance remains an exact prefix.\n\nAll 64 other method files and seven baseline repair fragments are byte-identical. Reflection header and historical-qualification metadata changes reverse exactly to the whole old implementation. The standard calculator and published selector are unchanged. This review repeats no raw classification, formula, source, mathematical, test or solver audit and grants no operator approval. PDF and final evidence-index bookkeeping are separate.\n')
print('FINAL DATA PASS AB5reflection40records48ledger/latest37same;old39/47exact;2currentON13hist;77directions616cells/6cohort48cells/5gains;12outputs exact.')
for name in ['integration-review.json','integration-review.md','check-integration.py']:print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
