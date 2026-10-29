#!/usr/bin/env python3
"""Saved current-AB5 reflection append and report fidelity; no raw or solver audit."""
from pathlib import Path
import json,csv,io,hashlib,subprocess,collections,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-aliases';P=Path('report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence');Q=Path('report/data/topic-restructure/current-ab5-aliases-review');A='5cac56289d03ba563317a7fb859d3fe9debd89c6';H={}
def rd(p):
 p=Path(p);b=(p if p.is_absolute() else W/p).read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
def old(p):return subprocess.check_output(['git','show',A+':'+str(p)],cwd=W)
mrel='report/data/campaign-decisions/measured-decisions.json';m=js(mrel);before=json.loads(old(mrel));assert len(before)==41 and len(m)==42 and m[:41]==before
lrel='report/decisions.csv';b=old(lrel);n=rd(lrel);assert n.startswith(b);rows=list(csv.DictReader(io.StringIO(n.decode())));oldrows=list(csv.DictReader(io.StringIO(b.decode())));assert len(oldrows)==49 and len(rows)==50 and rows[:49]==oldrows
assert (rows[-1]['solver'],rows[-1]['name'],rows[-1]['outcome'])==('scip','binary-aliases','off') and rows[-1]['runs'].split()==['40809990538','40779254550']
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']];assert len(perf)==43 and sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest_m={x['feature']:x for x in m};latest_l={(x['solver'],x['name']):x for x in perf};assert len(latest_m)==len(latest_l)==38
for feat,x in latest_m.items():
 sol=x.get('solver',feat.split('-',1)[0]);y=latest_l[sol,feat.removeprefix(sol+'-')];assert y['commit']==x['candidate'] and y['outcome']==x['accepted_recommendation'] and y['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if feat=='discopt-highs-node-lp-v2' else 'off')
for x in before:
 if x.get('root_receipt'):assert rd(x['root_receipt'])==old(x['root_receipt']),x['root_receipt']
maprel='report/data/campaign-execution/topic-map.json';mp=js(maprel);assert rd(maprel)==old(maprel);docs={f['id']:t['document'] for t in mp['topics'] for f in t['features']};main=[x for x in latest_m.values() if docs[x['feature']]=='main'];assert len(main)==37 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':15,'off':22}
D=[x for x in main if x['feature'].startswith('discopt-')];N=[x for x in main if x['feature'].startswith('scip-')];hist=[x for x in N if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'];cur=[x for x in N if x['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'];assert len(D)==22 and collections.Counter(x['accepted_recommendation'] for x in D)=={'on':8,'off':14};assert len(hist)==11 and collections.Counter(x['accepted_recommendation'] for x in hist)=={'on':4,'off':7};assert len(cur)==4 and collections.Counter(x['accepted_recommendation'] for x in cur)=={'on':3,'off':1}
v=m[-1];r=js(P/'decision-delegated-final-40809990538-v1.json');eq(P/'decision-delegated-final-40809990538-v1.json','d9746931bb2c44e140cd06104c264cc6260ca7e302c4cbb744566bbdadcd8ce2')
assert v['feature']=='scip-binary-aliases' and v['source_epoch']=='scip-corrected-ab5d7f0d' and v['root_receipt']==str(P/'decision-delegated-final-40809990538-v1.json') and v['root_receipt_sha256']==H[v['root_receipt']]
assert v['accepted_recommendation']==v['numerical_default']==r['accepted_recommendation']==r['numerical_default']=='off' and v['judgment_override']==r['explicit_default_override']==False
assert v['candidate']==r['candidate']=='2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9' and v['baseline']==r['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert v['runs']==[str(x) for x in r['used_runs']]==['40809990538','40779254550'] and v['used_run_roles']==r['used_run_roles'] and v['feature_runs']==['40809990538'] and v['current_baseline_self_runs']==['40779254550']
accepted=js(P/'accepted-final-packet-v1.json');eq(P/'accepted-final-packet-v1.json','9b41ece7f578efe76e11a6fb5ced1f2352f9060df327f8fe80308e561bfc5833')
for x in accepted['packet'].values():eq(x['path'],x['sha256'])
assert accepted['packet']['independent_judgment_review']['sha256']=='b8ab74555efc7c64330ca4417a95d99241d35fd57994cab2ac6c6cec64c7b679'
for p,h in r['audit_input_hashes'].items():eq(p,h)
check=js(P/'checklist.json');eq(P/'checklist.json','a58eb34bca86a4cd9b683bae3b30fdcb9e754d876560717e883c71b2e6a0e08f');eq(Q/'external-quantitative-peer.json','e5e8a240337e905660d84c096305fa07807f974e7af9f9a672d6888e26dcd788');assert check['peer_review']['status']=='PASS'
for p,h in check['input_hash_manifest'].items():eq(p,h)
outputs={};layout=js(Q/'owner-layout-delta.json');deltas={Path(x['path']).name:x for x in layout['files']}
for p,h in check['output_hash_manifest'].items():
 eq(p,h);name=Path(p).name;live=rd(P/name)
 if name in deltas:
  d=deltas[name];assert H[str(P/name)]==d['after_sha256'] and h==d['before_sha256'];back=live
  for x in reversed(d['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert back==rd(p)==rd(P/'authority'/('frozen-external-'+name));outputs[name]='exact reversible presentation-only delta'
 else:assert live==rd(p);outputs[name]='literal byte-exact'
assert len(outputs)==14 and sum(x=='literal byte-exact' for x in outputs.values())==12
pending_layout_index_refresh=[];excluded_process_index_bindings=[];pending_preservation_map_index_refresh=[]
for directory in [P,Q]:
 for p,h in js(directory/'evidence-index.json')['sha256'].items():
  actual=hashlib.sha256(rd(directory/p)).hexdigest()
  if directory==Q and (p.startswith('PROTOCOL-') or p.startswith('protocol-') or p.startswith('queue-policy-authority/')):
   excluded_process_index_bindings.append({'path':str(directory/p),'index_sha256':h,'observed_sha256':actual,'scope':'Separate process reviewer and owner final index refresh, not data review.'});continue
  if actual!=h and directory==P and p=='retained-input-map.json':
   pending_preservation_map_index_refresh.append({'path':str(directory/p),'old_index_sha256':h,'current_sha256':actual,'scope':'Additive preservation map verified item-by-item below; owner final index refresh.'});continue
  if actual!=h and directory==P and p in deltas:
   d=deltas[p];assert h==d['before_sha256'] and actual==d['after_sha256'];pending_layout_index_refresh.append({'path':str(directory/p),'frozen_index_sha256':h,'reviewed_current_sha256':actual,'scope':'Documented reversible layout only; owner final index refresh.'})
  else:assert actual==h,str(directory/p)
for p,x in js(P/'retained-input-map.json').items():eq(x['retained'],x['sha256']);assert rd(p)==rd(x['retained'])
an=js(P/'analysis.json')
assert v['full']==r['full']==an['full']==check['full'] and v['affected']==r['prospective_cohort']['metrics']==check['original57_metrics'] and v['affected']['instances']==57
assert v['self_comparison_full']==check['current_full_self_metrics']==r['current_AB5_self_noise']['full'] and v['self_comparison_affected']==check['current_same 57_self_metrics']==r['current_AB5_self_noise']['original57']
assert v['paired_limit_quality']==r['paired_limit_quality']==an['paired_quality_summary']==check['quality_summary'] and v['adverse_retention']==r['adverse_retention']
assert v['threshold_only_outcome_without_loss_condition']==r['threshold_only_outcome_without_loss_condition']==an['threshold_only_outcome_without_loss_condition']=='on'
assert v['loss_explanation_condition_satisfied']==an['loss_explanation_condition_satisfied']==False and v['loss_assessment']==r['loss_assessment'] and v['new_process_and_warning_disposition']==r['new_process_and_warning_disposition']
run=js(v['artifacts']+'/run.json');sr=js('report/data/scip-baseline-corrected-ab5d7f0d/40779254550/run.json');freeze=js('report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['workers']==sr['workers']==24 and run['cpus']==sr['cpus']==None
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform']:assert run[key]==sr[key],key
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==v['baseline'] and run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']=={'presolving/binaryaliases/enabled':'TRUE'} and run['arms']['base']['build'] is None
assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
baseid=an['actual_BASE_identity'];assert baseid['all1609_raw_objects_exact'] is True and baseid['all1609_raw_lines_exact'] is True and baseid['canonical_BASE_raw_sha256']==freeze['BASE_canonical_raw_objects_sha256'] and baseid['canonical_BASE_CSV_sha256']==freeze['BASE_canonical_CSV_sha256'] and baseid['CSV_field_comparisons']==16090 and baseid['CSV_differences']==baseid['raw_differences']==[]
# One current complete six-row display; old55/source and every earlier comparison remain in history.
aff='report/data/scip-binary-aliases/declaration/affected.txt';assert rd(aff)==old(aff) and len(rd(aff).decode().splitlines())==57
assert len(r['all_original_cohort_rows'])==57 and len(r['full']['gained'])==3 and r['full']['lost']==r['full']['borderline_flips']==['blend480','fo8']
tex=[p for directory in ['report/chapters','report/features','report/results','report/topics','report/provenance','report/baselines'] for p in (W/directory).rglob('*.tex')]+list((W/P).glob('*.tex'))
for name in ['results','summary','cohort','gains','gain-values','losses','quality','quality-summary','wrong-canaries','error-canaries','warnings','actual-cost','new-process']:
 token='\\input{data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence/'+name+'}';found=[str(p.relative_to(W)) for p in tex if token in p.read_text()];assert found==(['report/results/scip-binary-aliases.tex'] if name=='results' else [str(P/'results.tex')]),(name,found)
assert not any('\\input{features/generated/scip-binary-aliases-ab5/affected}' in p.read_text() for p in tex)
md=js(Q/'implementation-metadata-delta.json');leaf=rd(md['path']);assert H[md['path']]==md['after_sha256'];back=leaf
for x in reversed(md['replacements']):assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(md['path']) and hashlib.sha256(back).hexdigest()==md['before_sha256']
for live,stored in [('report/features/scip-binary-aliases.tex','historical-a767-implementation.tex'),('report/results/scip-binary-aliases.tex','historical-a767-current-result.tex'),('report/topics/discussion/binary-aliases.tex','historical-a767-joint-discussion.tex')]:assert rd(P/'authority'/stored)==old(live)
prov='report/provenance/scip-binary-aliases.tex';assert rd(prov).startswith(old(prov))
sm=js('report/data/campaign-execution/current-source-chapters.json');oldsm=json.loads(old('report/data/campaign-execution/current-source-chapters.json'));assert len(sm['features'])==43
for now,then in zip(sm['features'],oldsm['features']):
 for k in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[k]==then[k]
 if now['solver']=='scip' and now['feature']=='binary-aliases':
  assert now['candidate']==v['candidate'] and now['historical_measured_candidate_a767']==then['candidate'] and now['current_performance_run']==40809990538 and now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d' and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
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
 assert d['accepted_current_features']==37 and d['accepted_on']==15 and d['accepted_off']==22 and d['historical_master_performance_records']==42
 assert d['total_ledger_rows']==50 and d['chronological_performance_decision_events']==43 and d['scope_events']==1 and d['baseline_events']==6
 assert d['current_discopt_recommendations']==22 and d['current_discopt_on']==8 and d['current_discopt_off']==14
 assert d['current_AB5_recommendations']==4 and d['current_AB5_on']==3 and d['current_AB5_off']==1 and d['historical_scip_recommendations_pending_validation']==11 and d['historical_scip_on_pending_validation']==4 and d['historical_scip_off_pending_validation']==7
 assert d['corrected_source_feature_measurements_pending']==16 and d['corrected_baseline_frozen'] is True and d['frozen_self_comparison_run']==40779254550
 plan=d['remaining_benchmark_job_plan'];assert plan['total']==18 and plan['first_decisions']==5 and plan['historical_scip_repeats']==11 and plan['remaining_controls']==2
assert cv['measured_matrix_sha256']==H[mrel] and cv['decision_ledger_sha256']==H[lrel]
# Queue policy and bulk-submission process are separately reviewed, not data advice.
impact=rd('report/features/generated/decision-impact.tex').decode();lines=[line for line in impact.splitlines() if '\\hyperref[ch:scip-binary-aliases]' in line];assert len(lines)==1 and ('3/0 & 0/2 & '+format(v['full']['sgm_ratio'],'.6f')+' & '+format(v['affected']['sgm_ratio'],'.6f')+' & off') in lines[0]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/binary-aliases.tex','report/results/scip-binary-aliases.tex','report/provenance/scip-binary-aliases.tex']:rd(path)
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/binary-aliases.tex','report/results/scip-binary-aliases.tex','report/provenance/scip-binary-aliases.tex']:rd(path)
state={'status':'CORE PASS; final printed child attachments, corrected warning prose and actual PR addendum pending','findings':[],'anchor':A,'old41_master_records_exact':True,'old49_ledger_bytes_and_rows_exact':True,'master_records':42,'latest_unique_features':38,'main_latest_features':37,'main_latest_ON_OFF':[15,22],'ledger_rows':50,'performance_events':43,'scope_events':1,'baseline_events':6,'current_AB5_features_ON_OFF':[4,3,1],'historical_a767_pending':[11,4,7],'unchanged_Discopt':[22,8,14],'accepted_recommendation':'off','full_protocol_default':'off','threshold_branch_alone':'on','override':False,'preferred_outputs':outputs,'all57_current_cohort_rows_included_once':True,'current_self_and_cached_BASE':40779254550,'same57_noise_not_oldsource':True,'historical_implementation_result_discussion_snapshots_exact':True,'old_provenance_byte_prefix_exact':True,'methods':{'literal_files':64,'metadata_header_whole_old_file_reverse':1,'all_substantive_bodies_preserved':65},'baseline_fragments7_archive_frozen_self_exact':True,'published_selector_and_calculator_unchanged':True,'current_impact_has_one_aliases_OFF_row':True,'scope':'Saved/printed authority/profile/cohort/self/cache source roles, latest source-specific record and append-only history only. No raw3218/formula/source/kernel/math/test replay or runtime correctness clearance. Queue-policy process/PDF/index/operator work separate; no operations gate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n');print('CORE PASS aliases42records50ledger/latest37=15ON22OFF;old41/49exact;AB5four3ON1OFF/11hist;14outputs12exact+2presentationreverse;64methods+headerreverse7fragments.')
# Numeric children sealed the frozen preferred values before the two owner layout
# changes. Rebind their reviewed values through those exact reversible overlays.
child_layout_overlays=[];child_preservation_map_bookkeeping=[]
def eq_child(p,h):
 path=Path(p);actual_path=(path if path.is_absolute() else W/path);b=rd(p);actual=hashlib.sha256(b).hexdigest()
 if actual==h:return
 if actual_path==(W/P/'retained-input-map.json'):
  child_preservation_map_bookkeeping.append({'path':str(actual_path),'reviewed_earlier_sha256':h,'current_sha256':actual,'scope':'Preservation map received additive80359 copies after child; all current mapped copies individually verified, unchanged numeric authorities separately hash-bound.'});return
 name=actual_path.name
 if name in deltas and actual_path==(W/P/name):
  d=deltas[name];assert h==d['before_sha256'] and actual==d['after_sha256'];back=b
  for x in reversed(d['replacements']):back=back.replace(x['after'].encode(),x['before'].encode(),1)
  assert hashlib.sha256(back).hexdigest()==h;child_layout_overlays.append({'path':str(actual_path),'reviewed_frozen_sha256':h,'current_sha256':actual,'scope':'Exact layout reversal preserves all reviewed values.'});return
 assert False,str(p)
qr=js(O/'quality-table-review.json');assert qr['status'].upper()=='PASS' and qr['blocking_findings']==[]
assert qr['quality']['directions']==257 and qr['quality']['cases']==247 and qr['quality']['verified_printed_cells']==2313 and qr['quality']['verified_nonmembership_cells']==2056 and qr['quality']['all_cells_match'] is True
assert [qr['quality']['inside57_distinct_cases'],qr['quality']['outside57_distinct_cases']]==[13,234] and [qr['quality']['inside57_directional_flags'],qr['quality']['outside57_directional_flags']]==[15,242]
assert qr['cohort57']['rows']==57 and qr['cohort57']['verified_cells']==513 and qr['cohort57']['all_cells_match'] is True and qr['quality_summary']['rows']==18 and qr['quality_summary']['verified_cells']==72
assert qr['clear_gains']['all3_clear_inside57']==True and qr['clear_gains']['all3_nodes_match_expected_nonzero_values']==True and qr['clear_gains']['no_zero_node_claim']==True
for p,h in qr['inputs_sha256'].items():eq_child(p,h)
er=js(O/'elapsed-process-review.json');assert er['status'].upper()=='PASS' and er['findings']==[]
for p,h in er['input_hashes'].items():eq_child(p,h)
for x in er['live_output_bindings']:eq_child(x['live_path'],x['sha256'])
ar=js(O/'authority-profile-review.json');assert ar['status'].upper()=='PASS' and ar['findings']==[] and ar['independent_prose_check']['status']=='PASS'
for p,h in ar['selected_input_sha256'].items():
 if '/report/data/campaign-execution/' not in p:eq(p,h)
# The corrected current discussion must keep six matched frames separate from
# the new25k frame; initial and final mechanical/DATA roles are not interchanged.
discussion=rd('report/topics/discussion/binary-aliases.tex').decode();normalized=' '.join(discussion.split());assert 'six retained startup frames' in normalized and 'new 25k frame' in normalized
clar=js(P/'authority/c9f578c77092527a-preparation-wording-clarification-v1.json');eq(P/'authority/c9f578c77092527a-preparation-wording-clarification-v1.json','c9f578c77092527ad1962ff7ac770470a38dc7a42bff87bc309df3ccc6106b0c')
assert next(v for k,v in clar['input_hashes'].items() if k.endswith('/cohort-noise-calibration-v1.json'))=='2035b9e8559bb785b178d6abb80875749c8bb519ba1ecbb170f96e256856c64a'
assert clar['resolved_wording'][0]['field']=='role' and 'six accepted self rows' in clar['resolved_wording'][0]['old_phrase'] and '57 accepted self rows' in clar['resolved_wording'][0]['correct_role']
assert r['new_process_and_warning_disposition']['initial_primary_screen']['mechanical_result']=='UNRESOLVED' and r['new_process_and_warning_disposition']['initial_primary_screen']['preserved_unchanged'] is True
state.update({'status':'PASS; actual result-body PR publication receipt excluded pending separate addendum','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'quality_directional_entries':257,'quality_distinct_cases':247,'quality_printed_cells':2313,'quality_nonmembership_cells':2056,'In57_directional_flags':257,'inside_outside_distinct_cases':[13,234],'inside_outside_directional_rows':[15,242],'quality_worse_incumbents':23,'quality_weaker_bounds':234,'quality_overlap':10,'paired_limit_scalar_availability_unchanged_scope_only':True,'new25k_process_finalstatus_node_availability_loss_retained':True,'cohort57_printed_cells':513,'quality_summary_rows_cells':[18,72],'all_three_full_gap_means_worse_retained':True,'clear_inside_gains':3,'gain_candidate_nodes_nonzero':[1099,1116,20],'gain_scalar_arm_rows':6,'outside_unexplained_borderline_losses':['blend480','fo8'],'loss_raw_arm_rows':4,'full_protocol_default_OFF_agreement':True,'threshold_branch_alone_ON_is_conditional_not_override':True,'individual_failure_canary_instances':11,'failure_history_BASE_CAND_observation_rows':33,'warning_frames':{'total':7,'retained_matching_self':6,'new25k_separate_disposition':1},'sole_cost_instance':r['uncapped_wall_costs']['all_increases_over5s'][0]['instance'],'sole_actual_cost_seconds':r['uncapped_wall_costs']['all_increases_over5s'][0]['increase_seconds'],'actual_cost_rows_fields':[1,8],'new25k_labeled_process_observations':4,'new25k_process_fields_per_observation':8,'four_process_rows_not_four_independent_fresh_measurements':'CurrentBASE reuses accepted selfBASE; origin counts once. SelfCAND and currentCAND remain distinct recorded context.','initial744d_UNRESOLVED_retained':True,'final_dbba_7136_disposition_scope':'PASS within recorded class/reference/process/provenance consistency only. No cause, harmlessness, runtime correctness waiver, source clearance, global bug-freedom or new operator approval.','ordinary_problem_copies_eligible_no_global_inactivity_or_zero_cost_claim':True,'all_child_receipts':{n:H[str(O/n)] for n in ['quality-table-review.json','elapsed-process-review.json','authority-profile-review.json']},'numeric_children_before_layout_plus_independent_exact_overlay':child_layout_overlays,'child_preservation_map_bookkeeping_scope':child_preservation_map_bookkeeping,'resolved_findings':ar['resolved_findings'],'resolved_immutable_role_label':'c9f explicitly binds original2035 role saying six and corrects to57 while all original payloads remain exact.','method_scope':'64 method files literal exact plus five aliases source/measurement/historical-qualification metadata replacements reverse wholeoldfile. All65 mathematical/algorithm/guard bodies and seven baseline fragments unchanged.','cached_BASE_noise_scope':'CurrentAB5own407792 exact descriptor/profile/recipe/host, saved1609rawobject/line and16090CSVfield identity; same57noise only. No oldsource bridge, remote cachefile read or recalculation.','current_vs_historical':'Latest37=15ON22OFF;fourAB5 results3ON1OFF,11a767 historical4ON7OFF. Old41 records49CSV preserve exact snapshots, roots, earlier ON advice and negative evidence.','pending_owner_layout_index_bookkeeping':pending_layout_index_refresh,'pending_owner_additive_map_index_bookkeeping':pending_preservation_map_index_refresh,'excluded_process_index_bindings':excluded_process_index_bindings,'actual_result_body_PR_publication_boundary':'Source/candidate/PR link and pre-existing qualification are bound. Actual final result-body publication receipt is pending coordinator and is not claimed or gated by this core DATA review; narrow addendum may bind it later.','queue_protocol_scope':'Separate scheduler process reviewer owns queue-policy/current-status and bulk/control runtime receipts. They confer no performance result and are outside numerical approval.','published_selector_calculator_unchanged_no_newtests':True,'no_operations_gate_or_operator_approval':True,'bookkeeping_exclusions':['Owner PDF/page/log/visual checks','Final preservation/index/evidence counts/review pointers','Queue-policy/PROTOCOL/runtime process approval','Pending actual PR result-publication receipt'],'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'findings':[]})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text('PASS. Current AB5 aliases OFF agrees with the full protocol default because both lost finishes remain unexplained. Arithmetic net +1 and a full ratio near 1.004 meet only a conditional threshold branch; this is not an override of an unconditional ON default. All three inside-cohort gains retain nonzero candidate nodes (1099, 1116 and 20), and both outside borderline proof losses remain visible.\n\nAll 257 adverse directions across 247 cases, all three worse full gap means and every missing or finite-zero field are retained. The distinct adverse-case split is 13 inside and 234 outside; directional rows split 15 and 242. Paired scalar availability is unchanged, but this does not erase the new 25k process, final-status and node availability loss. The telecom cost is separate. Six startup frames match the accepted self, while the new 25k frame retains its own bounded disposition. Initial744d UNRESOLVED and the separate final saved-consistency receipts remain distinct; no causal explanation, harmlessness or runtime clearance follows.\n\nThe old 41 master records and 49 CSV rows remain exact prefixes. The master now has 42 historical records and the ledger 50 rows; latest selection gives 37 main recommendations (15 ON and 22 OFF). Four native results are current AB5 evidence (three ON, one OFF); 11 others retain a767 scope. All historical roots and advice remain intact.\n\nAll 64 other method files and seven baseline repair fragments remain byte-identical. Aliases metadata changes reverse exactly to the whole old implementation. Two layout changes preserve every reviewed value and text. The stale immutable six-row label is already resolved additively by c9f, and the current discussion now correctly separates six matched warning frames from the new frame.\n\nThis review repeats no raw classification, formula, source, kernel, mathematical or test audit and grants no operator approval. Queue-policy process, PDF/index bookkeeping and the pending actual PR result-body publication receipt remain separate.\n')
print('FINAL CORE DATA PASS aliases42records50ledger/latest37=15ON22OFF;old41/49exact;4AB5=3ON1OFF11hist;257directions2313cells/57cohort513cells;processrisk retained.')
for name in ['integration-review.json','integration-review.md','check-integration.py']:print(name,hashlib.sha256((O/name).read_bytes()).hexdigest())
