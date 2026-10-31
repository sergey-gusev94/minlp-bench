#!/usr/bin/env python3
"""Saved concave first-result fidelity and append checks, without numerical/source replay."""
import collections,csv,datetime,hashlib,io,json,subprocess
from pathlib import Path
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-concave'
A='0b7c09b0a7bb7608a91ae983c0179cf18478fce5';Q=Path('report/data/topic-restructure/current-ab5-concave-review')
E=Path('report/data/scip-corrected-ab5d7f0d/scip-concave-cardinality/local/decision-evidence')
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';H={};LAYOUT={};layout_proofs={}
def rd(path):
 path=Path(path);data=(path if path.is_absolute() else W/path).read_bytes();H[str(path)]=hashlib.sha256(data).hexdigest();return data
def js(path):return json.loads(rd(path))
def old(path):return subprocess.check_output(['git','show',A+':'+str(path)],cwd=W)
def oldeq(path):assert rd(path)==old(path),str(path)
layoutfile=W/Q/'owner-layout-deltas.json'
if layoutfile.exists():
 for x in js(Q/'owner-layout-deltas.json')['changes']:
  assert Path(x['path']).parent==E
  LAYOUT.setdefault(x['path'],[]).append(x)
def reviewed(path,data):
 path=Path(path);relative=str(path.relative_to(W)) if path.is_absolute() and path.is_relative_to(W) else str(path)
 if relative not in LAYOUT:return data
 back=data
 for x in reversed(LAYOUT[relative]):
  assert back.count(x['after'].encode())==1
  back=back.replace(x['after'].encode(),x['before'].encode(),1)
 frozen=E/'authority'/('frozen-external-'+Path(relative).name)
 assert back==rd(frozen)
 layout_proofs[relative]={'live_sha256':hashlib.sha256(data).hexdigest(),'reviewed_sha256':hashlib.sha256(back).hexdigest(),'exact_full_file_reversal':True,'replacements':len(LAYOUT[relative])}
 return back
def eq(path,expected):
 data=rd(path)
 if hashlib.sha256(data).hexdigest()!=expected:assert hashlib.sha256(reviewed(path,data)).hexdigest()==expected,str(path)

prep=js(O/'authority-preparation.json');mp='report/data/campaign-decisions/measured-decisions.json';lp='report/decisions.csv'
m=js(mp);before=json.loads(old(mp));assert len(before)==47 and len(m)==48 and m[:47]==before
lb=rd(lp);ob=old(lp);assert lb.startswith(ob)
rows=list(csv.DictReader(io.StringIO(lb.decode())));oldrows=list(csv.DictReader(io.StringIO(ob.decode())));assert len(rows)==56 and len(oldrows)==55 and rows[:55]==oldrows
v=m[-1];assert v['feature']=='scip-concave-cardinality' and rows[-1]['name']=='concave-cardinality' and rows[-1]['outcome']=='off'
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']]
assert len(perf)==49 and sum(x['kind']=='baseline' for x in rows)==6 and sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest={x['feature']:x for x in m};ll={(x['solver'],x['name']):x for x in perf};assert len(latest)==len(ll)==41
for name,value in latest.items():
 solver=value.get('solver',name.split('-',1)[0]);row=ll[(solver,name.removeprefix(solver+'-'))]
 assert row['commit']==value['candidate'] and row['outcome']==value['accepted_recommendation'] and row['runs'].split()==value.get('runs',[value['run']])
 assert value['merged'] is False and value['branch_switch_default']==('simplex' if name=='discopt-highs-node-lp-v2' else 'off')
for value in before:
 if value.get('root_receipt'):oldeq(value['root_receipt'])
tm='report/data/campaign-execution/topic-map.json';topics=js(tm);oldeq(tm)
documents={f['id']:t['document'] for t in topics['topics'] for f in t['features']};main=[x for x in latest.values() if documents[x['feature']]=='main']
assert len(main)==40 and collections.Counter(x['accepted_recommendation'] for x in main)=={'on':13,'off':27}
d=[x for x in main if x['feature'].startswith('discopt-')];n=[x for x in main if x['feature'].startswith('scip-')]
current=[x for x in n if x['baseline']==AB5];history=[x for x in n if x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b']
assert len(d)==22 and collections.Counter(x['accepted_recommendation'] for x in d)=={'on':8,'off':14}
assert len(current)==10 and collections.Counter(x['accepted_recommendation'] for x in current)=={'on':4,'off':6}
assert len(history)==8 and collections.Counter(x['accepted_recommendation'] for x in history)=={'on':1,'off':7}
r=js(v['root_receipt']);accepted=js(v['accepted_packet']);analysis=js(E/'analysis.json');check=js(E/'checklist.json')
eq(v['root_receipt'],prep['canonical']['sha256']);eq(v['accepted_packet'],prep['accepted']['sha256']);eq(E/'checklist.json',prep['checklist']['sha256'])
assert v['root_receipt_sha256']==prep['canonical']['sha256'] and v['accepted_packet_sha256']==prep['accepted']['sha256']
assert v['accepted_recommendation']==r['recommendation']==accepted['accepted_recommendation']==v['numerical_default']==r['numerical_default']=='off'
assert v['judgment_override']==r['explicit_default_override']==accepted['explicit_default_override']==False
assert v['candidate']==r['candidate']==prep['candidate']=='7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a' and v['baseline']==r['baseline']==AB5
assert v['source_epoch']==r['source_epoch']=='scip-corrected-ab5d7f0d'
assert v['runs']==[str(x) for x in accepted['used_runs']]==['40822530083','40779254550','40817702688'] and v['used_run_roles']==r['used_run_roles']
assert v['feature_runs']==['40822530083'] and v['current_baseline_self_runs']==['40779254550']
assert v['full']==r['full']==analysis['full']==v['affected']==r['original_cohort']['metrics']==analysis['original1609_coverage']['metrics']
assert v['full']['instances']==1609 and len(r['original_cohort']['rows'])==1609
assert v['affected_aggregate_meaningful'] is False # one defined full-set observation, not a second vote
outside=r['original_cohort']['outside_metrics'];assert outside['instances']==0 and outside['sgm_ratio'] is None and outside['both_finished_sgm_ratio'] is None
assert v['paired_limit_quality']==r['paired_limit_quality']['summary']==analysis['paired_quality_summary']
assert v['self_comparison_full']==v['self_comparison_affected']==r['matching_current_self_noise']['full']==r['matching_current_self_noise']['original_cohort']
assert v['default_gate_assessment']==r['default_rule_evaluation']
assert v['completed_control1_context']['full']==r['completed_control1_context']['full']
assert v['execution_profile']=={'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','workers':24,'cpus':None,'results_recipe':'ec76801e5129'}
freeze_path='report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json';freeze=js(freeze_path);oldeq(freeze_path)
selfdir=Path('report/data/scip-baseline-corrected-ab5d7f0d/40779254550');sr=js(selfdir/'run.json');run=js(Path(v['artifacts'])/'run.json')
assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source'] and run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform','workers','cpus']:assert run[key]==sr[key],key
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==AB5
assert run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={} and run['arms']['base']['build'] is None
assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']==v['candidate_options']
frows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(Path(v['artifacts'])/'instances.csv').decode()))};srows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(selfdir/'instances.csv').decode()))};assert len(frows)==len(srows)==1609 and frows.keys()==srows.keys()
fields=['instance','ref_primal','ref_dual']+[key for key in next(iter(frows.values())) if key.startswith('base_')];assert len(fields)==10
assert all(row[key]==srows[name][key] for name,row in frows.items() for key in fields)
outputs={}
for filename,pin in prep['outputs'].items():
 live=E/filename;eq(pin['path'],pin['sha256']);assert reviewed(live,rd(live))==rd(pin['path']);outputs[filename]='exact full-file reversible layout' if str(live) in LAYOUT else 'literal byte-exact'
assert len(outputs)==21
retained=js(E/'retained-input-map.json')
for pin in retained.values():eq(pin['retained'],pin['sha256'])
for filename,pin in prep['portable_saved_records'].items():
 original=rd(pin['path']);candidates=[x['retained'] for x in retained.values() if x['sha256']==pin['sha256']]
 assert candidates and any(rd(x)==original for x in candidates),filename
assert len(prep['portable_saved_records'])==33
js(E/'hash-bound-original-custody-inputs.json') # no original76 raw/source/calculate bodies opened
delta=js(Q/'implementation-metadata-delta.json');live=rd(delta['path']);eq(delta['path'],delta['after_sha256']);back=live
for x in reversed(delta['replacements']):
 assert back.count(x['after'].encode())==1;back=back.replace(x['after'].encode(),x['before'].encode(),1)
assert back==old(delta['path']) and hashlib.sha256(back).hexdigest()==delta['before_sha256']
sm_path='report/data/campaign-execution/current-source-chapters.json';sm=js(sm_path);osm=json.loads(old(sm_path));assert len(sm['features'])==43
for now,then in zip(sm['features'],osm['features']):
 for key in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[key]==then[key]
 if now['solver']=='scip' and now['feature']=='concave-cardinality':
  assert now['candidate']==v['candidate'] and now['current_performance_candidate']==v['candidate'] and now['current_performance_run']==40822530083 and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
 else:assert now['candidate']==then['candidate']
 for key,hkey in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if key in now:eq(now[key],now[hkey])
methods=sorted({x[key] for x in sm['features'] if x['document']=='main' for key in ['implementation','theory']});assert len(methods)==65
for path in methods:
 if path!=delta['path']:oldeq(path)
fragments=list((W/'report/baselines/repairs').glob('*.tex'));assert len(fragments)==7
for path in fragments:oldeq(path.relative_to(W))
for path in ['PROTOCOL.md','report/heuristics.tex','report/heuristics.pdf','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:oldeq(path)
for path,filename in [('report/features/scip-concave-cardinality.tex','historical-before-implementation.tex'),('report/results/scip-concave-cardinality.tex','historical-before-current-result.tex'),('report/topics/discussion/concave-cardinality.tex','historical-before-joint-discussion.tex')]:assert rd(E/'authority'/filename)==old(path)
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for data in [wf,cv]:
 for key,value in {'accepted_current_features':40,'accepted_on':13,'accepted_off':27,'historical_master_performance_records':48,'total_ledger_rows':56,'chronological_performance_decision_events':49,'scope_events':1,'baseline_events':6,'current_discopt_recommendations':22,'current_discopt_on':8,'current_discopt_off':14,'current_AB5_recommendations':10,'current_AB5_on':4,'current_AB5_off':6,'historical_scip_recommendations_pending_validation':8,'historical_scip_on_pending_validation':1,'historical_scip_off_pending_validation':7,'corrected_source_feature_measurements_pending':10,'root_accepted_current_features_known':41,'root_accepted_on_known':13,'root_accepted_off_known':28,'root_accepted_active_features_known':40,'root_accepted_active_on_known':13,'root_accepted_active_off_known':27}.items():assert data[key]==value,(key,data[key],value)
 assert data['current_baseline_tag_commit']==AB5
assert cv['measured_matrix_sha256']==H[mp] and cv['decision_ledger_sha256']==H[lp]
impact=rd('report/features/generated/decision-impact.tex').decode();lines=[line for line in impact.splitlines() if '\\hyperref['+v['chapter_label']+']' in line];assert len(lines)==1 and ' & off' in lines[0]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/concave-cardinality.tex','report/results/scip-concave-cardinality.tex']:rd(path)
state={'status':'CORE PASS; printed and authority child attachments pending','anchor':A,'findings':[],
 'old47_master_records_exact':True,'old55_ledger_bytes_and_rows_exact':True,'master_records':48,'ledger_rows':56,'performance_events':49,'scope_events':1,'baseline_events':6,'latest_main_ON_OFF':[40,13,27],'current_AB5_ON_OFF':[10,4,6],'historical_pending_ON_OFF':[8,1,7],'Discopt_ON_OFF_unchanged':[22,8,14],
 'candidate':v['candidate'],'baseline':AB5,'accepted_recommendation':'off','numerical_default':'off','override':False,'root_sha256':v['root_receipt_sha256'],'accepted_sha256':v['accepted_packet_sha256'],'used_runs':v['runs'],
 'full_and_original_coverage_same_defined_observations':1609,'outside_cases':0,'outside_means_and_ratios':None,'affected_aggregate_meaningful_false_role':'Suppress an independent duplicate vote only; valid full-set ratio remains defined in record and body.',
 'preferred_outputs':outputs,'layout_proofs':layout_proofs,'portable_saved_records':33,'original76_raw_source_custody_not_replayed':True,'saved_BASE_reference_CSV_fields_compared':16090,
 'method_conservation':{'literal_files':64,'exact_full_metadata_reversal':1,'substantive_bodies_preserved':65,'baseline_repair_fragments_unchanged':7},
 'protocol_topicmap_archive_selector_calculator_and_prior_roots_unchanged':True,'first_native_measurement_scope':'First current7b1a/AB5 native result. Historical source and census records are not an earlier native performance measurement.',
 'source_specific_publication':'Own Boolean-only fixing after original and live witness checks with strong-dual permission and static mathematical-problem assumption; no foreign main-only, copy-exclusion or whole-runtime-inactivity policy imported.',
 'original_decisions_unincorporated':[10,8,2],'separate_a61_revision_performance_pending':True,
 'scope':'Saved/printed accepted authority, profile, ownBASE/cache/noise/control roles, source/header fidelity and append-only/latest-record checks only. No raw3218, numerical formula, source/kernel/math or test replay. No operator approval or operations gate. Owner PDF/index bookkeeping is separate.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('CORE PASS old47/55exact;48/56/latest40=13ON27OFF;fullcoverage1609/outsideNULL;21outputs;64methods+metadatareverse.')

children={
 'concave-quality-review.json':'a94acb734b55399e48b1cf08b51ea1e4647988475dddbdadfbbb91de18561516',
 'elapsed-process-review.json':'9f1f75d924930fa3ce29bad503bfef4a1e6c7580a3ade04a063b757d993f5373',
 'authority-profile-review.json':'c1403a971207a8aa9f33592e949cf23afd080e3aeb368aaa6506566b23b1f639',
}
for filename,digest in children.items():
 child=js(O/filename);eq(O/filename,digest);assert child['status'].upper()=='PASS' and child.get('findings',[])==[]
quality=js(O/'concave-quality-review.json')
assert quality['coverage']['directional_entries']==314 and quality['coverage']['distinct_adverse_cases']==299
assert quality['coverage']['original_coverage']==1609 and quality['coverage']['coverage_equals_full'] is True
assert quality['coverage']['outside_cases']==0 and quality['coverage']['outside_means_and_ratios'] is None
for pin in quality['preferred_outputs']:eq(pin['path'],pin['sha256'])
elapsed=js(O/'elapsed-process-review.json')
for pin in elapsed['live_output_bindings']:eq(pin['live_path'],pin['sha256'])
eq(elapsed['wrapper_binding']['path'],elapsed['wrapper_binding']['sha256'])
scope_delta=js(Q/'owner-scope-delta.json');discussion=rd(scope_delta['path']);eq(scope_delta['path'],scope_delta['after_sha256']);prior=discussion
for x in reversed(scope_delta['replacements']):
 assert prior.count(x['after'].encode())==1;prior=prior.replace(x['after'].encode(),x['before'].encode(),1)
assert hashlib.sha256(prior).hexdigest()==scope_delta['before_sha256']==elapsed['discussion_binding']['sha256']
boundary='Publication assumes the mathematical problem stays static; arbitrary callbacks that change the objective or feasible set during publication fall outside this contract.'
assert boundary in ' '.join(discussion.decode().split())
for data in [sm,wf,cv]:
 for revision in data['qualified_source_revision_comparisons_pending']:
  assert 'not a distinct feature or completed decision' in revision['role']
assert 'no distinct feature or completed decision' in cv['scip_corrected_baseline_validation_pending_scope']
state.update({
 'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'child_receipts':children,
 'quality':{'directions':314,'cases':299,'worse_incumbents':31,'weaker_bounds':283,'overlap':15,'inside_coverage_cases':299,'outside_coverage_cases':0,'three_full_and_coverage_gap_means':'All worse; retained alongside every individual deficit and optmass positive observation.'},
 'coverage_table':{'original_rows':1609,'each_once':True,'scope':'Complete original conservative footprint, including refusals. Existing full-table producer review and exact table hash are carried, not repeated as a second scalar audit. Full and coverage are the same valid observations; outside emptiness is not activation telemetry.'},
 'printed_quality_and_summary_checks':'All314 directions and12 summary rows match canonical senses, references and saved CSV values. Missing reference fields and finite zero remain distinct; unknown/missing-reference senses are never defaulted to min.',
 'cost_and_process_scope':{'actual_cost_rows':6,'cost_scalar_arms':12,'own_loss_arms':4,'inherited_failure_names':11,'failure_observation_rows':33,'startup_warning_frames':7,'process_case_observations':21,'process_count_rows':6,'new25k':'Unknown cause and missing final-field risk retained separately from initialUNRESOLVED screen and current consistency-only dispositions; prior/control occurrence is not a self-kill waiver.'},
 'full_and_coverage_aggregate_view':'Valid ratios remain in matrix/body/legacy comparison as same full. The false meaningful flag suppresses only a separate impact-table vote, not the defined score or all declared rows.',
 'current_noise_control_roles':'Own acceptedAB5self407792 supplies one cachedBASE and current full/samecoverage noise. Control1408177 is descriptive context only. CachedBASE counts once; no control2 outcome, old-source bridge, noise refresh, automatic rescore, cause or zero overhead is inferred.',
 'resolved_findings':[{'issue':'An integration wrapper still displayed a pending native caption after OFF evidence was present.','resolution':'Owner corrected the wrapper to currentAB5 OFF and same-full coverage; final child binding and additive caption delta preserve the earlier bytes.'},{'issue':'Selected visible policy prose omitted the existing static mathematical-problem publication assumption.','resolution':'Owner made that premise explicit in the joint discussion. Exact scope-delta reversal carries the prior elapsed/data review; final authority review binds the current boundary.'},{'issue':'Ancillary a61 status said no new implementation, although a guard revision is implemented.','resolution':'Owner clarified no distinct feature or completed decision in CV scope and all three source-revision role fields. No implementation, metric or event changed.'}],
 'new_math_or_source_review_performed':False,'protocol_process_or_operator_approval':False,
 'bookkeeping_exclusions':['Parent final PDF/page/log/visual work; quality receipt names its independently checked intermediate print snapshot separately from later final hash-only observations.','Later staged evidence indexes, file counts and copied review-pointer bookkeeping.'],
 'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text(
 'PASS. The first native concave-cardinality result measures exact source7b1a on AB5 and agrees with its accepted OFF judgment and full protocol default, without an override. Its own Boolean fixing contract retains original and live witness checks, strong-dual permission and the static mathematical-problem premise. No policy from another feature is imported.\n\n'
 'The original 1,609-case coverage equals the full set, with the same valid metrics and observations. The empty outside view has null means and ratios; it says nothing about activation. Suppressing a second independent aggregate vote does not make the full score undefined or remove any declared row. All 314 quality directions across 299 cases, the 12 summary rows, six elapsed costs, both proof losses, positive optmass observation and staged watchdog qualifications remain visible. The existing full 1,609-row producer review is carried by exact hashes and include-once checks rather than repeated.\n\n'
 'The prior 47 master records and 55 ledger rows remain exact prefixes. There are 48 records and 56 rows; latest main advice covers 40 features, with 13 ON and 27 OFF. Ten native results use AB5 (four ON and six OFF), while eight retain historical a767 scope. Ten original decisions and the separate aggregate revision still lack incorporated results. Known and incorporated advice now agree at this cutoff.\n\n'
 'All 64 other method files, seven repair fragments, protocol, topic map, archive, calculator and selector remain exact. The single implementation metadata delta reverses to the complete predecessor, preserving all method bodies. All 21 preferred outputs and 33 portable records bind to frozen bytes; the four primary artifacts are retained while 76 original raw/source custody inputs remain unopened.\n\n'
 'The wrapper caption, visible static-problem premise and ancillary revision-count wording were corrected narrowly and are recorded as resolved findings. This review repeats no raw reclassification, formula execution, source audit, mathematical proof, tests or solves. Parent PDF and index work remain separate. It grants no operator approval and does not gate operations.\n'
)
print('FINAL PASS48master56ledger/latest40=13ON27OFF;314directions/full1609sameview/outsideNULL;all21preferred exact;no unresolved findings.')
for filename in ['integration-review.json','integration-review.md','check-integration.py']:print(filename,hashlib.sha256((O/filename).read_bytes()).hexdigest())
