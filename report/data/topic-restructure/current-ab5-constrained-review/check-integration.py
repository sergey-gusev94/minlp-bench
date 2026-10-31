#!/usr/bin/env python3
"""Saved constrained V2 report append; no raw, numerical, source or proof replay."""
import collections,csv,datetime,hashlib,io,json,subprocess
from pathlib import Path
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-constrained'
A='5458c0669e35a493d735f20d67c6db946de5367e';Q=Path('report/data/topic-restructure/current-ab5-constrained-review');E=Path('report/data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence')
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';H={};LAYOUT={};layout_proofs={}
def rd(path):
 path=Path(path);data=(path if path.is_absolute() else W/path).read_bytes();H[str(path)]=hashlib.sha256(data).hexdigest();return data
def js(path):return json.loads(rd(path))
def old(path):return subprocess.check_output(['git','show',A+':'+str(path)],cwd=W)
def oldeq(path):assert rd(path)==old(path),str(path)
if (W/Q/'owner-layout-deltas.json').exists():
 for x in js(Q/'owner-layout-deltas.json')['changes']:
  assert Path(x['path']).parent==E;LAYOUT.setdefault(x['path'],[]).append(x)
def reviewed(path,data):
 path=Path(path);relative=str(path.relative_to(W)) if path.is_absolute() and path.is_relative_to(W) else str(path)
 if relative not in LAYOUT:return data
 back=data
 for x in reversed(LAYOUT[relative]):
  assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
 assert back==rd(E/'authority'/('frozen-external-'+Path(relative).name))
 layout_proofs[relative]={'live_sha256':hashlib.sha256(data).hexdigest(),'reviewed_sha256':hashlib.sha256(back).hexdigest(),'full_file_exact_reversal':True,'replacements':len(LAYOUT[relative])}
 return back
def eq(path,sha):
 data=rd(path)
 if hashlib.sha256(data).hexdigest()!=sha:assert hashlib.sha256(reviewed(path,data)).hexdigest()==sha,str(path)

prep=js(O/'authority-preparation.json');mp='report/data/campaign-decisions/measured-decisions.json';lp='report/decisions.csv'
m=js(mp);prior=json.loads(old(mp));assert len(prior)==48 and len(m)==49 and m[:48]==prior
lb=rd(lp);ob=old(lp);assert lb.startswith(ob);rows=list(csv.DictReader(io.StringIO(lb.decode())));orows=list(csv.DictReader(io.StringIO(ob.decode())));assert len(rows)==57 and len(orows)==56 and rows[:56]==orows
v=m[-1];assert v['feature']=='scip-constrained-counts' and rows[-1]['name']=='constrained-counts' and rows[-1]['outcome']=='off'
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']]
assert len(perf)==50 and sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest={x['feature']:x for x in m};ll={(x['solver'],x['name']):x for x in perf};assert len(latest)==len(ll)==42
for feature,value in latest.items():
 solver=value.get('solver',feature.split('-',1)[0]);row=ll[(solver,feature.removeprefix(solver+'-'))]
 assert row['commit']==value['candidate'] and row['outcome']==value['accepted_recommendation'] and row['runs'].split()==value.get('runs',[value['run']])
 assert value['merged'] is False and value['branch_switch_default']==('simplex' if feature=='discopt-highs-node-lp-v2' else 'off')
for value in prior:
 if value.get('root_receipt'):oldeq(value['root_receipt'])
tm='report/data/campaign-execution/topic-map.json';topics=js(tm);oldeq(tm);documents={f['id']:t['document'] for t in topics['topics'] for f in t['features']};main=[x for x in latest.values() if documents[x['feature']]=='main']
assert len(main)==41 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':13,'off':28}
d=[x for x in main if x['feature'].startswith('discopt-')];n=[x for x in main if x['feature'].startswith('scip-')];current=[x for x in n if x['baseline']==AB5];history=[x for x in n if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b']
assert len(d)==22 and collections.Counter(x['accepted_recommendation'] for x in d)=={'on':8,'off':14}
assert len(current)==11 and collections.Counter(x['accepted_recommendation'] for x in current)=={'on':4,'off':7}
assert len(history)==8 and collections.Counter(x['accepted_recommendation'] for x in history)=={'on':1,'off':7}
r=js(v['root_receipt']);accepted=js(v['accepted_packet']);analysis=js(E/'analysis.json');check=js(E/'checklist.json')
eq(v['root_receipt'],prep['canonical']['sha256']);eq(v['accepted_packet'],prep['accepted']['sha256']);eq(E/'checklist.json','c8e7629c99043c7ba566c7bab112a5b296dc9592a54621fa60a64ad6c3502ee5')
assert v['root_receipt_sha256']==prep['canonical']['sha256'] and v['accepted_packet_sha256']==prep['accepted']['sha256']
assert v['accepted_recommendation']==r['recommendation']==accepted['accepted_recommendation']==v['numerical_default']==r['numerical_default']=='off' and v['judgment_override']==r['explicit_default_override']==accepted['explicit_default_override']==False
assert v['candidate']==r['candidate']==prep['candidate']=='79281b5eeb511ea980046f4acd3418c8103dec24' and v['baseline']==r['baseline']==AB5
assert v['source_epoch']==r['source_epoch']=='scip-corrected-ab5d7f0d'
assert v['runs']==[str(x) for x in accepted['used_runs']]==['40822539609','40779254550','40817702688'] and v['used_run_roles']==r['used_run_roles']
assert v['feature_runs']==['40822539609'] and v['current_baseline_self_runs']==['40779254550']
assert v['full']==r['full']==analysis['full'] and v['full']['instances']==1609
assert v['affected']==r['original_cohort']['metrics'] and r['original_cohort']['rows']==[] and v['affected_aggregate_meaningful'] is False
assert r['original_cohort']['selector']['count']==0 and r['original_cohort']['selector']['sha256']=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
for metrics in [v['affected'],v['self_comparison_affected'],r['completed_control1_context']['current_original_cohort_metrics']]:
 assert metrics['instances']==0 and metrics['sgm']=={'base':None,'cand':None} and metrics['sgm_ratio'] is None and metrics['both_finished']==0 and metrics['both_finished_sgm']=={'base':None,'cand':None} and metrics['both_finished_sgm_ratio'] is None
for key in ['instances','counts','finished','sgm','sgm_ratio','both_finished','both_finished_sgm','both_finished_sgm_ratio']:
 assert r['original_cohort']['outside_metrics'][key]==v['full'][key],key
assert v['paired_limit_quality']==r['paired_limit_quality']['summary']==analysis['paired_quality_summary']
assert v['self_comparison_full']==r['matching_current_self_noise']['full'] and v['default_gate_assessment']==r['default_rule_evaluation']
assert v['completed_control1_context']['full']==r['completed_control1_context']['full']
assert v['execution_profile']=={'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','workers':24,'cpus':None,'results_recipe':'ec76801e5129'}
declaration=Path(r['original_cohort']['selector']['frozen_list']);assert rd(declaration)==b'' and hashlib.sha256(rd(declaration)).hexdigest()==r['original_cohort']['selector']['sha256']
freeze_path='report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json';freeze=js(freeze_path);oldeq(freeze_path);selfdir=Path('report/data/scip-baseline-corrected-ab5d7f0d/40779254550');sr=js(selfdir/'run.json');run=js(Path(v['artifacts'])/'run.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform','workers','cpus']:assert run[key]==sr[key],key
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==AB5 and run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={} and run['arms']['base']['build'] is None
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']==v['candidate_options']
frows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(Path(v['artifacts'])/'instances.csv').decode()))};srows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(selfdir/'instances.csv').decode()))};assert len(frows)==len(srows)==1609 and frows.keys()==srows.keys()
fields=['instance','ref_primal','ref_dual']+[key for key in next(iter(frows.values())) if key.startswith('base_')];assert len(fields)==10 and all(row[key]==srows[name][key] for name,row in frows.items() for key in fields)
outputs={}
for path,sha in check['output_hash_manifest'].items():
 external=Path(path);eq(external,sha);live=E/external.name;assert reviewed(live,rd(live))==rd(external);outputs[external.name]='exact full-file reversible presentation' if str(live) in LAYOUT else 'literal byte-exact'
assert len(outputs)==14
for pin in js(E/'retained-input-map.json').values():eq(pin['retained'],pin['sha256'])
js(E/'hash-bound-original-custody-inputs.json') # no nested original raw/source custody file is reopened
delta=js(Q/'implementation-documentation-delta.json');live=rd(delta['path']);eq(delta['path'],delta['after_sha256']);back=live
for x in reversed(delta['replacements']):
 assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(delta['path']) and hashlib.sha256(back).hexdigest()==delta['before_sha256']
sm_path='report/data/campaign-execution/current-source-chapters.json';sm=js(sm_path);osm=json.loads(old(sm_path));assert len(sm['features'])==43
for now,then in zip(sm['features'],osm['features']):
 for key in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[key]==then[key]
 if now['solver']=='scip' and now['feature']=='constrained-counts':assert now['candidate']==v['candidate'] and now['current_performance_candidate']==v['candidate'] and now['current_performance_run']==40822539609 and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
 else:assert now['candidate']==then['candidate']
 for key,hkey in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if key in now:eq(now[key],now[hkey])
methods=sorted({x[key] for x in sm['features'] if x['document']=='main' for key in ['implementation','theory']});assert len(methods)==65
for path in methods:
 if path!=delta['path']:oldeq(path)
fragments=list((W/'report/baselines/repairs').glob('*.tex'));assert len(fragments)==7
for path in fragments:oldeq(path.relative_to(W))
for path in ['PROTOCOL.md','report/heuristics.tex','report/heuristics.pdf','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:oldeq(path)
for path,filename in [('report/features/scip-constrained-counts.tex','historical-before-implementation.tex'),('report/results/scip-constrained-counts.tex','historical-before-current-result.tex'),('report/topics/discussion/constrained-counts.tex','historical-before-joint-discussion.tex')]:assert rd(E/'authority'/filename)==old(path)
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for data in [wf,cv]:
 for key,value in {'accepted_current_features':41,'accepted_on':13,'accepted_off':28,'historical_master_performance_records':49,'total_ledger_rows':57,'chronological_performance_decision_events':50,'scope_events':1,'baseline_events':6,'current_discopt_recommendations':22,'current_discopt_on':8,'current_discopt_off':14,'current_AB5_recommendations':11,'current_AB5_on':4,'current_AB5_off':7,'historical_scip_recommendations_pending_validation':8,'historical_scip_on_pending_validation':1,'historical_scip_off_pending_validation':7,'corrected_source_feature_measurements_pending':9,'root_accepted_current_features_known':42,'root_accepted_on_known':13,'root_accepted_off_known':29,'root_accepted_active_features_known':41,'root_accepted_active_on_known':13,'root_accepted_active_off_known':28}.items():assert data[key]==value,(key,data[key],value)
 assert data['current_baseline_tag_commit']==AB5
assert cv['measured_matrix_sha256']==H[mp] and cv['decision_ledger_sha256']==H[lp]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/constrained-counts.tex','report/results/scip-constrained-counts.tex']:rd(path)
impact=rd('report/features/generated/decision-impact.tex').decode();lines=[line for line in impact.splitlines() if '\\hyperref['+v['chapter_label']+']' in line];assert len(lines)==1 and ' & off' in lines[0]
state={'status':'CORE PASS; final printed and authority child receipts pending','anchor':A,'findings':[],
 'old48_master_records_exact':True,'old56_ledger_bytes_and_rows_exact':True,'master_records':49,'ledger_rows':57,'performance_events':50,'scope_events':1,'baseline_events':6,'latest_main_ON_OFF':[41,13,28],'current_AB5_ON_OFF':[11,4,7],'historical_pending_ON_OFF':[8,1,7],'Discopt_ON_OFF_unchanged':[22,8,14],
 'candidate':v['candidate'],'baseline':AB5,'accepted_recommendation':'off','numerical_default':'off','override':False,'root_sha256':v['root_receipt_sha256'],'accepted_sha256':v['accepted_packet_sha256'],'used_runs':v['runs'],'one_final_V2_event':True,'unpublished_V1_is_not_an_extra_event':True,
 'original_declared_case_count':0,'original_empty_selector_sha256':r['original_cohort']['selector']['sha256'],'feature_self_control_affected_common_means_ratios':None,'primary_full_cases':1609,'outside_view':'Full1609 rows remain outside the originalEMPTY declaration; this is not a new declared subgroup or an activation list.',
 'preferred_outputs':outputs,'layout_proofs':layout_proofs,'saved_BASE_reference_CSV_fields_compared':16090,'original_nested_raw_source_custody_not_replayed':True,
 'method_documentation_conservation':{'literal_method_files':64,'full_predecessor_reversal':1,'resource_addition_role':'Concrete factual qualification of existing charged-step/all-work/time distinction; no mathematical, source, admission or publication behavior change.','baseline_fragments_unchanged':7},
 'own_source_contract':'Pure exact original/live AST evaluation visits every child and validates original attainer before fixing all mapped coordinates, including epigraph; no solution-check callback or Boolean-only point-checker contract is imported.',
 'resource_qualification':'Stored linear-row entries are uncharged and uncapped, each owner lookup may scan up to513 columns, and original duplicates are retained.500000 charged steps is not a total-operation or wall-time bound. No corpus trigger, answer bug, unique cause or supported substantial revision is established.',
 'protocol_topicmap_archive_selector_calculator_prior_roots_unchanged':True,'original_decisions_not_incorporated':[9,8,1],'separate_qualified_a61_revision_result_pending':True,
 'scope':'Saved/printed accepted authority, profile, ownBASE/cache/noise/control roles, exact documentation fidelity and append-only/latest-record semantics. No raw3218, formula execution, source/kernel/math audit or tests/solves. No operator approval or operations gate. Parent final PDF/index work is separate.',
 'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('CORE PASS old48/56exact;49/57/latest41=13ON28OFF;EMPTYnull/1609primary;14outputs;64methods+wholepredecessor documentation reversal.')

children={
 'constrained-quality-review.json':'b883eccf73ba83ae1b056a84c48434ded1b1d97f2f1b5029f18608a19c45bd35',
 'elapsed-process-review.json':'790d7e1315d2cdff12d7ed504da06d0b395c7ca00fc8c780b6295e98be140637',
 'authority-profile-review.json':'f7fb199f87c2aad2966adc96479e225ae0f011f7f690cd7af1bbb0148c8b01c2',
}
for filename,sha in children.items():
 child=js(O/filename);eq(O/filename,sha);assert child['status'].upper()=='PASS' and child.get('findings',[])==[]
quality=js(O/'constrained-quality-review.json')
assert quality['coverage']['directional_entries']==316 and quality['coverage']['adverse_cases']==301
assert quality['coverage']['original_cohort_count']==0 and quality['coverage']['all_adverse_outside'] is True
assert quality['coverage']['worse_incumbents']==32 and quality['coverage']['weaker_bounds']==284
for pin in quality['preferred_outputs']:eq(pin['path'],pin['sha256'])
elapsed=js(O/'elapsed-process-review.json')
for pin in elapsed['live_output_bindings']:eq(pin['live_path'],pin['sha256'])
eq(elapsed['discussion_binding']['path'],elapsed['discussion_binding']['sha256'])
assert delta['independent_factual_review_sha256'].startswith('0c08632b')
state.update({
 'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'child_receipts':children,
 'quality':{'directions':316,'cases':301,'worse_incumbents':32,'weaker_bounds':284,'overlap':15,'inside_original_EMPTY':0,'outside_original_EMPTY':301,'reference_scope':'Direct canonical senses, both reference fields and saved CSV values; seven missing reference cases, including missing-reference MAX rows, remain separate from finite zero.'},
 'empty_context':'The legitimate three-row feature/self/control metadata table has count0 and null mean/common/ratio cells. It invents no instance row and does not substitute full1609 for the original declaration. Full/outside remains the primary execution view; empty does not mean no runtime activity.',
 'tables_once':True,'favorable_polygon_bound_observation_retained_without_causal_credit':True,
 'cost_and_process':{'actual_over5_costs':2,'cost_names':['truck','kriging_peaks-full050'],'strict_severe':0,'own_loss_arms':4,'outside_borderline_losses':['blend480','fo8'],'failure_identities':11,'historical_BASE_CAND_failure_observations':33,'warning_frames':7,'new25k_observations':4,'scope':'New25k cause and missing final fields remain unknown. Original UNRESOLVED screen and feature-specific current consistency-only dispositions keep their separate scopes; no self-kill waiver, harmlessness or source-release authority is inferred.'},
 'resource_factual_review_sha256':delta['independent_factual_review_sha256'],
 'resource_prose_scope':'The new concrete paragraph qualifies the existing charged-step scope. Stored linear entries and their retained duplicates have no entry cap or charge; a per-entry owner lookup can inspect up to513 columns. A500000 charged-step limit therefore bounds neither all operations nor wall time. No measured corpus trigger, wrong answer, timing cause or supported substantial revision is established. It changes no source code, mathematical rule, admission or publication behavior.',
 'publication_prose_scope':'Pure exact original/live AST validation evaluates every child and checks the original attainer before all mapped fixings, including epigraph coordinates. No native solution-check callback, Boolean-only attainer or another feature main/copy policy is imported. The static mathematical-problem publication scope remains visible.',
 'actual_PR_and_registry_bound':True,'original_V1_drafts_are_not_decision_events':True,
 'current_noise_context':'Only source-bound AB5 self407792 supplies cachedBASE/full noise. EMPTY cohort noise stays null. Completed control1408177 is descriptive only; BASE counts once and no control2 result, noise refresh, old-source bridge or automatic rescore is assumed.',
 'bookkeeping_exclusions':['Parent final PDF/page/log/visual checks; quality reader labels its independently checked stable snapshot separately.','Later copied receipt pointers, evidence indexes and staged-file count bookkeeping.'],
 'no_new_tests_solves_or_operator_approval':True,'no_operations_gate':True,
 'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text(
 'PASS. The single final V2 constrained-counts event matches its accepted OFF judgment, full protocol default, measured7928 source, own AB5 BASE and current profile. Unpublished V1 drafts do not create another decision.\n\n'
 'The original declaration stays empty. Feature, matching-self and control affected means, common means and ratios remain null. The three-row EMPTY context table is metadata, not an invented instance table or a full-set subgroup. All 1,609 execution cases remain primary. Both actual proof losses, 316 adverse directions across 301 outside cases, two elapsed costs, positive polygon observation and own staged watchdog qualifications are retained. Canonical senses, missing references and finite zero match saved CSV values.\n\n'
 'The publication contract is feature-specific: pure exact original and live AST checks visit every child and validate the original attainer before fixing all mapped coordinates, including epigraph coordinates. No solution-check callbacks or Boolean-only point-checker rule is imported. The added resource paragraph accurately qualifies existing charged work: linear-row entries are uncharged and uncapped, retained duplicates matter, and each owner lookup may inspect up to 513 columns. The 500,000 charged-step limit is not a bound on all operations or wall time. No corpus trigger, wrong answer, cause or supported substantial revision is established. This is documentation, not a source or mathematical behavior change.\n\n'
 'The prior 48 master records and 56 ledger rows remain exact prefixes. There are 49 records and 57 rows; latest main advice covers 41 features, with 13 ON and 28 OFF. Eleven native results use AB5 (four ON and seven OFF); eight native records remain historical. Nine original results and the separate aggregate revision still lack incorporated judgments.\n\n'
 'All 14 preferred outputs bind to frozen bytes. The complete predecessor method reconstructs by reversing its documented changes; the other 64 method files, seven repair fragments, protocol, topic map, archive, calculator and selector are exact. Portable custody is verified without reopening nested original raw/source inputs. No raw reclassification, formula execution, source audit, proof, tests or solves were repeated. Parent PDF and index work remain separate; this review grants no operator approval and does not gate operations.\n'
)
print('FINAL PASS49master57ledger/latest41=13ON28OFF;316directions;EMPTYNULL/full1609primary;14outputs;no unresolved findings.')
for filename in ['integration-review.json','integration-review.md','check-integration.py']:print(filename,hashlib.sha256((O/filename).read_bytes()).hexdigest())
