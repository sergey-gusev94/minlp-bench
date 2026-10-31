#!/usr/bin/env python3
"""Saved two-result append and report fidelity, excluding raw/source/math replay."""
import collections,csv,datetime,hashlib,io,json,subprocess
from pathlib import Path
W=Path('/home/sgusev/worktrees/minlp-campaign-report');C=Path('/home/sgusev/work/minlp-campaign')
O=C/'topic-restructure/next-data-current-ab5-aggregate-cardinality'
Q=Path('report/data/topic-restructure/current-ab5-aggregate-cardinality-review')
A='99122728e90de00e10bf9f069c4820e19a1668c0';AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';H={}
def rd(path):
 path=Path(path);data=(path if path.is_absolute() else W/path).read_bytes();H[str(path)]=hashlib.sha256(data).hexdigest();return data
def js(path):return json.loads(rd(path))
def old(path):return subprocess.check_output(['git','show',A+':'+str(path)],cwd=W)
def oldeq(path):assert rd(path)==old(path),str(path)
layout=js(Q/'owner-layout-deltas.json');assert len(layout['changes'])==1
change=layout['changes'][0];layout_path=change['path'];layout_proof={}
def reviewed(path,data):
 path=Path(path);relative=str(path.relative_to(W)) if path.is_absolute() and path.is_relative_to(W) else str(path)
 if relative!=layout_path:return data
 assert data.count(change['after'].encode())==1
 back=data.replace(change['after'].encode(),change['before'].encode(),1)
 assert back==rd(Path(relative).parent/'authority/frozen-external-results.tex')
 layout_proof.update({'path':relative,'live_sha256':hashlib.sha256(data).hexdigest(),'reviewed_sha256':hashlib.sha256(back).hexdigest(),'full_file_exact_reverse':True})
 return back
def eq(path,digest):
 data=rd(path)
 if hashlib.sha256(data).hexdigest()!=digest:assert hashlib.sha256(reviewed(path,data)).hexdigest()==digest,str(path)

prep=js(O/'authority-preparation.json')
mp='report/data/campaign-decisions/measured-decisions.json';lp='report/decisions.csv'
m=js(mp);before=json.loads(old(mp));assert len(before)==45 and len(m)==47 and m[:45]==before
lb=rd(lp);ob=old(lp);assert lb.startswith(ob)
rows=list(csv.DictReader(io.StringIO(lb.decode())));oldrows=list(csv.DictReader(io.StringIO(ob.decode())))
assert len(rows)==55 and len(oldrows)==53 and rows[:53]==oldrows
names=['scip-integer-aggregate-row','scip-cardinality-core'];assert [v['feature'] for v in m[-2:]]==names
assert [(x['solver']+'-'+x['name'],x['outcome']) for x in rows[-2:]]==[(n,'off') for n in names]
perf=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']]
assert len(perf)==48 and sum(x['kind']=='baseline' for x in rows)==6
assert sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest={x['feature']:x for x in m};ll={(x['solver'],x['name']):x for x in perf}
assert len(latest)==len(ll)==40
for feature,v in latest.items():
 solver=v.get('solver',feature.split('-',1)[0]);row=ll[(solver,feature.removeprefix(solver+'-'))]
 assert row['commit']==v['candidate'] and row['outcome']==v['accepted_recommendation'] and row['runs'].split()==v.get('runs',[v['run']])
 assert v['merged'] is False and v['branch_switch_default']==('simplex' if feature=='discopt-highs-node-lp-v2' else 'off')
for v in before:
 if v.get('root_receipt'):oldeq(v['root_receipt'])
tm='report/data/campaign-execution/topic-map.json';topics=js(tm);oldeq(tm)
docs={f['id']:t['document'] for t in topics['topics'] for f in t['features']};main=[v for v in latest.values() if docs[v['feature']]=='main']
assert len(main)==39 and collections.Counter(v['accepted_recommendation'] for v in main)=={'on':13,'off':26}
d=[v for v in main if v['feature'].startswith('discopt-')];n=[v for v in main if v['feature'].startswith('scip-')]
current=[v for v in n if v['baseline']==AB5];historical=[v for v in n if v['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b']
assert len(d)==22 and collections.Counter(v['accepted_recommendation'] for v in d)=={'on':8,'off':14}
assert len(current)==9 and collections.Counter(v['accepted_recommendation'] for v in current)=={'on':4,'off':5}
assert len(historical)==8 and collections.Counter(v['accepted_recommendation'] for v in historical)=={'on':1,'off':7}
freeze_path='report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json';freeze=js(freeze_path);oldeq(freeze_path)
selfdir=Path('report/data/scip-baseline-corrected-ab5d7f0d/40779254550');sr=js(selfdir/'run.json')
scsv={x['instance']:x for x in csv.DictReader(io.StringIO(rd(selfdir/'instances.csv').decode()))};assert len(scsv)==1609
checkpins={'integer-aggregate-row':'fbf09cbfe7d45e17f714c771750dbf7e83fd40274b539ba6e27581313c9b25c2','cardinality-core':'2c2f4dd07d8afaeb4779c873ae39eeb62a809b0ddb3bf9ddfe4fcda6f768812e'}
features={};output_count=0
for v in m[-2:]:
 name=v['feature'].removeprefix('scip-');anchor=prep['features'][name];E=Path(v['root_receipt']).parent;r=js(v['root_receipt']);accepted=js(v['accepted_packet']);analysis=js(E/'analysis.json')
 eq(v['root_receipt'],anchor['canonical']['sha256']);eq(v['accepted_packet'],anchor['accepted']['sha256'])
 assert v['root_receipt_sha256']==anchor['canonical']['sha256'] and v['accepted_packet_sha256']==anchor['accepted']['sha256']
 assert v['candidate']==r['candidate']==accepted['candidate']==anchor['measured_candidate'] and v['baseline']==r['baseline']==accepted['baseline']==AB5
 assert v['accepted_recommendation']==r.get('recommendation')==accepted['accepted_recommendation']=='off'
 assert v['numerical_default']==r.get('numerical_default',r.get('protocol_default'))==accepted['numerical_default']=='off'
 assert v['judgment_override']==r.get('explicit_default_override',r.get('explicit_override'))==accepted['explicit_default_override']==False
 assert v['runs']==[str(x) for x in accepted['used_runs']]==[str(anchor['run']),'40779254550','40817702688'] and v['used_run_roles']==r['used_run_roles']
 assert v['feature_runs']==[str(anchor['run'])] and v['current_baseline_self_runs']==['40779254550']
 assert v['source_epoch']==r['source_epoch']=='scip-corrected-ab5d7f0d'
 assert v['full']==r.get('full',r.get('full_result'))==analysis['full']
 cohort=r.get('original_exposure',r.get('original_cohort'));assert v['affected']==cohort['metrics'] and v['affected']['instances']==anchor['original_cohort_or_exposure']
 cohort_rows=cohort.get('complete_rows',cohort.get('rows'))
 if isinstance(cohort_rows,list):assert len(cohort_rows)==anchor['original_cohort_or_exposure']
 else:eq(cohort_rows['path'],cohort_rows['sha256']) # complete848 table was independently curated already
 noise=r.get('source_bound_current_noise',r.get('matching_current_self_noise'))
 assert v['self_comparison_full']==noise['full'] and v['self_comparison_affected']==noise['original_cohort']
 assert v['paired_limit_quality']==r['paired_limit_quality']['summary']
 assert v['default_gate_assessment']==r.get('fixed_protocol_application',r.get('default_rule_evaluation'))
 assert v['completed_control1_context']['full']==r.get('completed_control1',r.get('completed_control1_context'))['full']
 assert v['execution_profile']=={'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','workers':24,'cpus':None,'results_recipe':'ec76801e5129'}
 run=js(Path(v['artifacts'])/'run.json');assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source']
 assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
 for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform','workers','cpus']:assert run[key]==sr[key],(name,key)
 assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']==AB5
 assert run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={} and run['arms']['base']['build'] is None
 assert run['arms']['cand']['sha']==v['candidate'] and run['arms']['cand']['opts']==v['candidate_options']
 csvrows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(Path(v['artifacts'])/'instances.csv').decode()))};assert csvrows.keys()==scsv.keys()
 fields=['instance','ref_primal','ref_dual']+[key for key in next(iter(csvrows.values())) if key.startswith('base_')];assert len(fields)==10
 assert all(row[key]==scsv[name_][key] for name_,row in csvrows.items() for key in fields)
 checklist=js(E/'checklist.json');eq(E/'checklist.json',checkpins[name]);outputs={}
 for path,digest in checklist['output_hash_manifest'].items():
  external=Path(path);eq(external,digest);live=E/external.name;assert reviewed(live,rd(live))==rd(external)
  outputs[external.name]='exact reversible ragged-right paragraph' if str(live)==layout_path else 'literal byte-exact'
 assert len(outputs)==(16 if name=='integer-aggregate-row' else 14);output_count+=len(outputs)
 for pin in js(E/'retained-input-map.json').values():eq(pin['retained'],pin['sha256'])
 js(E/'hash-bound-original-custody-inputs.json') # record custody status without reopening raw/source originals
 features[v['feature']]={'candidate_measured':v['candidate'],'baseline':AB5,'root_sha256':v['root_receipt_sha256'],'accepted_sha256':v['accepted_packet_sha256'],'recommendation':'off','full_default':'off','override':False,'used_runs':v['runs'],'original_cohort_or_exposure':anchor['original_cohort_or_exposure'],'adverse_cases':anchor['adverse_cases'],'quality_directions':anchor['quality_direction_count'],'preferred_outputs':outputs,'saved_BASE_reference_CSV_fields_compared':16090}
assert output_count==30

delta=js(Q/'implementation-deltas.json');assert len(delta['files'])==2;changed={}
for x in delta['files']:
 live=rd(x['path']);eq(x['path'],x['after_sha256']);back=live
 for replacement in reversed(x['replacements']):
  assert back.count(replacement['after'].encode())==1
  back=back.replace(replacement['after'].encode(),replacement['before'].encode(),1)
 assert back==old(x['path']) and hashlib.sha256(back).hexdigest()==x['before_sha256'];changed[x['path']]=x
sm_path='report/data/campaign-execution/current-source-chapters.json';sm=js(sm_path);osm=json.loads(old(sm_path));assert len(sm['features'])==43
for now,then in zip(sm['features'],osm['features']):
 for key in ['solver','feature','pr','implementation','theory','theory_sha256','document']:assert now[key]==then[key]
 feature=now['solver']+'-'+now['feature']
 if feature in names:
  v=next(v for v in m[-2:] if v['feature']==feature)
  assert now['current_performance_candidate']==v['candidate'] and now['current_performance_run']==int(v['run'])
  assert now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d' and now['current_performance_judgment_sha256']==v['root_receipt_sha256']
  assert now['candidate']==('a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7' if feature=='scip-integer-aggregate-row' else v['candidate'])
 else:assert now['candidate']==then['candidate']
 for key,hkey in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
  if key in now:eq(now[key],now[hkey])
methods=sorted({x[key] for x in sm['features'] if x['document']=='main' for key in ['implementation','theory']});assert len(methods)==65
for path in methods:
 if path not in changed:oldeq(path)
for p in (W/'report/baselines/repairs').glob('*.tex'):oldeq(p.relative_to(W))
assert len(list((W/'report/baselines/repairs').glob('*.tex')))==7
for path in ['PROTOCOL.md','report/heuristics.tex','report/heuristics.pdf','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:oldeq(path)
for v in m[-2:]:
 E=Path(v['root_receipt']).parent;feature=v['feature']
 for path,name in [(f'report/features/{feature}.tex','historical-before-implementation.tex'),(f'report/results/{feature}.tex','historical-before-current-result.tex'),(f'report/topics/discussion/{feature.removeprefix("scip-")}.tex','historical-before-joint-discussion.tex')]:assert rd(E/'authority'/name)==old(path)
 provenance=Path(f'report/provenance/{feature}.tex')
 if (W/provenance).exists():
  earlier=subprocess.run(['git','show',A+':'+str(provenance)],cwd=W,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  if earlier.returncode==0:assert rd(provenance).startswith(earlier.stdout)
  else:rd(provenance) # new first-result provenance; predecessor result snapshot is preserved above
guard=Path(m[-2]['root_receipt']).parent/'reviewed-method-addition';packet=js(guard/'report-packet-receipt.json')
assert packet['candidate']=='a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7' and packet['baseline']==AB5
assert packet['status'].startswith('PASS')
for path,digest in packet['preferred_output_hashes'].items():
 # Preferred frozen method files are saved copies; this binds separate report math reviews, not a new proof.
 eq(path,digest)
wf=js('report/data/campaign-execution/workflow-status.json');cv=js('report/data/campaign-execution/checkpoint-validation.json')
for data in [wf,cv]:
 for key,value in {'accepted_current_features':39,'accepted_on':13,'accepted_off':26,'historical_master_performance_records':47,'total_ledger_rows':55,'chronological_performance_decision_events':48,'scope_events':1,'baseline_events':6,'current_discopt_recommendations':22,'current_discopt_on':8,'current_discopt_off':14,'current_AB5_recommendations':9,'current_AB5_on':4,'current_AB5_off':5,'historical_scip_recommendations_pending_validation':8,'historical_scip_on_pending_validation':1,'historical_scip_off_pending_validation':7,'corrected_source_feature_measurements_pending':11,'root_accepted_current_features_known':41,'root_accepted_on_known':13,'root_accepted_off_known':28,'root_accepted_active_features_known':40,'root_accepted_active_on_known':13,'root_accepted_active_off_known':27}.items():assert data[key]==value,(key,data[key],value)
 assert data['current_baseline_tag_commit']==AB5
 assert '13 source-specific decisions remain' not in data['remaining_benchmark_job_plan']['scope']
assert cv['measured_matrix_sha256']==H[mp] and cv['decision_ledger_sha256']==H[lp]
boundary='Publication assumes the mathematical problem stays static; arbitrary\ncallbacks that change the objective or feasible set during publication fall\noutside this contract.'
discussion=rd('report/topics/discussion/cardinality-core.tex').decode();assert ' '.join(boundary.split()) in ' '.join(discussion.split())
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex','report/topics/discussion/integer-aggregate-row.tex']:rd(path)
impact=rd('report/features/generated/decision-impact.tex').decode()
for v in m[-2:]:
 lines=[x for x in impact.splitlines() if '\\hyperref['+v['chapter_label']+']' in x];assert len(lines)==1 and ' & off' in lines[0]

result={'status':'CORE PASS; final child receipt attachments pending','anchor':A,'findings':[],
 'old45_master_records_exact':True,'old53_ledger_bytes_and_rows_exact':True,'master_records':47,'ledger_rows':55,'performance_events':48,'scope_events':1,'baseline_events':6,
 'latest_main_advice':39,'latest_main_ON_OFF':[13,26],'current_AB5_ON_OFF':[9,4,5],'historical_pending_ON_OFF':[8,1,7],'Discopt_ON_OFF_unchanged':[22,8,14],
 'features':features,'preferred_outputs':30,'literal_outputs':29,'reversible_layout_outputs':1,'layout_proof':layout_proof,
 'methods':{'literal_files':63,'exact_full_predecessor_reverse_files':2,'cardinality_change':'Source and historical qualification metadata only.','aggregate_change':'Metadata plus admission-preserving guard insertion bound to two separate fresh report math reviews; old row rules preserved. This DATA reader performs no proof re-review.'},
 'seven_baseline_fragments_archive_protocol_topicmap_selector_calculator_unchanged':True,
 'aggregate_source_roles':'Measured e30440822514230 is OFF. Current published a61 has comparison40848954543 pending; no a61 performance result, recommendation, timing carryover or topic completion. Separate reviews support the method addition without rescoring the e304 record.',
 'same_source_profile_and_saved_BASE':{'origin':40779254550,'literal_naive_timestamp':'2026-10-28T20:51:00.895387','fields_per_feature':16090,'matching_cohorts':[848,1],'control1':40817702688,'control2_result_used':False},
 'known_vs_incorporated':{'known_main':40,'incorporated_main':39,'known_total':41,'incorporated_unique_total':40,'later_concave_packet_role':'Accepted header/status only; no event or metrics incorporated.'},
 'original_pending_decisions':11,'original_pending_breakdown':[8,3],'separate_aggregate_revision_result_pending':True,
 'resolved_findings':[{'issue':'Known total fields lagged their ON/OFF subtotals and old plan scope described current13 instead of11.','resolution':'Owner corrected known41overall/40main and current11 while preserving the historical OP snapshot.'},{'issue':'Cardinality selected prose omitted its static mathematical-problem publication assumption.','resolution':'Owner added the explicit static-problem boundary to joint discussion; no frozen data, values or proof changed.'}],
 'scope':'Saved/printed source-specific DATA, exact accepted authority/profile/cache/noise roles, append-only/latest record semantics and narrow method/report-review custody only. No raw3218, metric formulas, source/kernel/math or test replay; no operator approval or operations gate.',
 'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'core-integration-review.json').write_text(json.dumps(result,indent=2)+'\n')
print('CORE PASS old45/53exact;47/55/latest39=13ON26OFF;29literal1reversible;measured aggregatee304OFF/a61pending distinct.')

children={
 'aggregate-quality-review.json':'3a175770e941be8dedeeb9cbbb47f6de806f0f879bd1eac719920b6471b92224',
 'cardinality-quality-review.json':'70d5fa227461f339cfbb11af8b72946449f9c1ca3ab7da47e51500988da28c38',
 'elapsed-process-review.json':'75a94b55ef4eb83bd293451406d3f3efa7ab4f9e1061f6ff5a1ab5b45e3dd04a',
}
for filename,digest in children.items():
 child=js(O/filename);eq(O/filename,digest)
 assert child['status'].upper()=='PASS' and child.get('findings',child.get('blocking_findings',[]))==[]
aq=js(O/'aggregate-quality-review.json')
assert aq['carried_initial_direct_checks']['quality_directions']==317 and aq['carried_initial_direct_checks']['adverse_cases']==300
assert aq['carried_initial_direct_checks']['displayed_nonname_quality_cells']==2219
assert aq['exposure848_carry']['row_count']==aq['exposure848_carry']['unique_name_count']==848
assert aq['exposure848_carry']['scalar_review_repeated'] is False
for pin in aq['preferred_outputs']:eq(pin['path'],pin['sha256'])
cq=js(O/'cardinality-quality-review.json')
assert cq['quality']['directions']==317 and cq['quality']['cases']==301 and cq['quality']['printed_cells']==2536
assert cq['singleton_cohort']['observations']==3 and cq['singleton_cohort']['printed_cells']==18
for path,digest in cq['inputs_sha256'].items():eq(path,digest)
ep=js(O/'elapsed-process-review.json');assert ep['preferred_output_count']==30
for packet in ep['packets']:
 assert packet['status']=='PASS'
 for pin in packet['live_output_bindings']:eq(pin['live_path'],pin['sha256'])
 eq(packet['discussion_binding']['path'],packet['discussion_binding']['sha256'])
authority=js(O/'authority-profile-review.json')
assert authority['status'].upper()=='PASS' and authority.get('findings',[])==[]
children['authority-profile-review.json']=H[str(O/'authority-profile-review.json')]

result.update({
 'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'child_receipts':children,
 'quality_directions_total':634,'per_run_adverse_cases_not_a_pooled_union':[300,301],
 'aggregate_quality':{'directions':317,'cases':300,'worse_incumbents':32,'weaker_bounds':285,'overlap':17,'printed_nonname_cells':2219,'inside_exposure_cases':188,'outside_exposure_cases':112},
 'cardinality_quality':{'directions':317,'cases':301,'worse_incumbents':30,'weaker_bounds':287,'overlap':16,'printed_cells':2536,'inside_original_singleton_cases':1,'outside_original_singleton_cases':300},
 'declared_coverage':{'aggregate':{'original_exposure_rows':848,'each_once':True,'role':'Conservative original exposure includes source refusals; not runtime admissions or an outcome-selected subset. Existing full848 scalar review is carried unchanged, not repeated.'},'cardinality':{'original_declared_case':'cardqp_iqp','cases':1,'three_saved_observations':True,'finishes':0,'charged_ratio':1.0,'common_finished_count':0,'common_ratio':None,'scope':'Charged ratio1 does not establish raw-time or runtime equivalence; incumbent unchanged, target bound weaker and nodes changed.'}},
 'current_tables_once':True,'canonical_direct_senses_missing_references_and_finite_zeros_preserved':True,
 'both_OFF_agree_full_defaults_without_override':True,'actual_losses_each':['blend480','fo8'],'loss_membership':'Both losses are inside the aggregate848 exposure and outside the cardinality singleton. Both are actual borderline proof losses and remain counted.',
 'uncapped_costs_each':3,'uncapped_costs_total':6,
 'failure_warning_risk_scope':'Each feature retains its own11 inherited failure identities across historical/BASE/CAND observations, seven startup warning frames, original UNRESOLVED screen and separate current consistency-only process dispositions. New25k risk is not waived by prior occurrences or control1.',
 'source_and_guard_review_scope':'The new aggregate guard addition is byte-bound to the separately completed Sol and independent mathematical report reviews. This DATA reviewer does not re-prove the guard, inspect production code or reopen source qualification. Both full predecessor methods reconstruct exactly by reversing the recorded insertions and metadata.',
 'cardinality_static_problem_publication_assumption_visible':True,
 'control_scope':'Own AB5 self407792 and the same848/singleton rows supply current BASE and noise. Completed control1408177 is descriptive context only, with cachedBASE counted once; no control2 result, noise refresh, automatic other-feature rescore, unique cause or zero marginal cost is inferred.',
 'bookkeeping_exclusions':['Owner final PDF/page/log/visual work; quality children distinguish their checked intermediate print snapshots from later final hash-only records.','Later evidence indexes, receipt pointers and staged-file count bookkeeping.'],
 'separate_math_source_and_operator_reviews_remain_separate':True,'no_operations_gate_or_operator_approval':True,
 'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
})
(O/'integration-review.json').write_text(json.dumps(result,indent=2)+'\n')
(O/'integration-review.md').write_text(
 'PASS. The two first native AB5 results match their accepted OFF judgments and full protocol defaults, without overrides. The aggregate record measures e304; the published a61 follow-up has a separate pending comparison and receives no performance advice or timing credit here.\n\n'
 'All 634 adverse quality directions retain canonical senses, references, saved CSV values, missing fields and finite zeros. The complete original 848-case aggregate exposure and the single cardinality case appear once. The existing full 848-row scalar review is preserved rather than repeated. The singleton charged ratio of one and absent common-finished ratio do not establish equal raw work or timing; its target proof bound weakens. Both actual proof losses, all six elapsed costs and each feature\'s staged new-watchdog qualifications remain visible.\n\n'
 'The prior 45 master records and 53 ledger rows remain exact prefixes. There are 47 records and 55 rows; latest main advice covers 39 features, with 13 ON and 26 OFF. Nine native measurements use AB5 (four ON and five OFF), while eight retain historical a767 scope. One later accepted concave packet is status-only and adds no event. Current known and incorporated counts are explicit and consistent.\n\n'
 'All 63 other method files, seven baseline repair fragments, protocol, topic map, archive, calculator and selector are unchanged. The two edited methods reverse exactly to their complete predecessors. The aggregate insertion is bound to two separate mathematical report reviews; this review does not repeat that proof. Cardinality now states the static mathematical-problem publication assumption explicitly.\n\n'
 'The single layout change reverses to the complete frozen result file; all 29 other preferred outputs remain literal. No raw reclassification, formula execution, source audit, mathematical reproof, tests or solves were performed. Owner PDF and index bookkeeping remain separate. This receipt grants no operator approval and does not gate operations.\n'
)
print('FINAL PASS47master55ledger/latest39=13ON26OFF;634directions;848+1coverage;29literal1reversible;aggregate measured/published sources distinct.')
for filename in ['integration-review.json','integration-review.md','check-integration.py']:print(filename,hashlib.sha256((O/filename).read_bytes()).hexdigest())
