#!/usr/bin/env python3
"""Saved-report append and fidelity checks; no raw, formula, source or solver audit."""
import collections
import csv
import datetime
import hashlib
import io
import json
import subprocess
from pathlib import Path

W=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-campaign')
O=C/'topic-restructure/next-data-current-ab5-three'
Q=Path('report/data/topic-restructure/current-ab5-energy-fibers-potts-review')
A='ff5d25cb2acc61cdda69483bc8d42e398b1a8f1d'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
H={}
LAYOUT={}
LAYOUT_PROOFS={}

def rd(path):
    path=Path(path)
    data=(path if path.is_absolute() else W/path).read_bytes()
    H[str(path)]=hashlib.sha256(data).hexdigest()
    return data

def js(path):return json.loads(rd(path))
def reviewed_bytes(path,data):
    path=Path(path)
    relative=str(path.relative_to(W)) if path.is_absolute() and path.is_relative_to(W) else str(path)
    if relative not in LAYOUT:return data
    back=data
    for change in reversed(LAYOUT[relative]):
        after=change['after'].encode();before_=change['before'].encode()
        assert back.count(after)==1,(relative,'layout replacement is not unique')
        back=back.replace(after,before_,1)
    frozen=Q/'owner-layout-originals'/Path(relative).parts[3]/Path(relative).name
    assert back==rd(frozen),(relative,'layout reversal differs from frozen authority')
    LAYOUT_PROOFS[relative]={'live_sha256':hashlib.sha256(data).hexdigest(),'reviewed_sha256':hashlib.sha256(back).hexdigest(),'exact_reversal_to_entire_frozen_original':True,'replacements':len(LAYOUT[relative])}
    return back

def eq(path,expected):
    data=rd(path)
    if hashlib.sha256(data).hexdigest()!=expected:
        assert hashlib.sha256(reviewed_bytes(path,data)).hexdigest()==expected,str(path)
def old(path):return subprocess.check_output(['git','show',A+':'+str(path)],cwd=W)
def oldeq(path):assert rd(path)==old(path),str(path)

layout=js(Q/'owner-layout-deltas.json')
for change in layout['changes']:LAYOUT.setdefault(change['path'],[]).append(change)
assert len(layout['changes'])==11 and len(LAYOUT)==6
prep=js(O/'authority-preparation.json')
assert prep['parent_public']==A and len(prep['features'])==3
matrix_path='report/data/campaign-decisions/measured-decisions.json'
ledger_path='report/decisions.csv'
matrix=js(matrix_path)
before=json.loads(old(matrix_path))
assert len(before)==42 and len(matrix)==45 and matrix[:42]==before
ledger=rd(ledger_path); oldledger=old(ledger_path)
assert ledger.startswith(oldledger)
rows=list(csv.DictReader(io.StringIO(ledger.decode())))
oldrows=list(csv.DictReader(io.StringIO(oldledger.decode())))
assert len(rows)==53 and len(oldrows)==50 and rows[:50]==oldrows
expected=[('scip-integer-energy','on'),('scip-finite-fibers','off'),('scip-potts-elimination','off')]
assert [(x['feature'],x['accepted_recommendation']) for x in matrix[-3:]]==expected
assert [(x['solver']+'-'+x['name'],x['outcome']) for x in rows[-3:]]==expected
performance=[x for x in rows if x['kind']=='feature' and x['outcome'] in ['on','off']]
assert len(performance)==46 and sum(x['kind']=='baseline' for x in rows)==6
assert sum(x['kind']=='feature' and x['outcome']=='not-merged' for x in rows)==1
latest={x['feature']:x for x in matrix}
latest_ledger={(x['solver'],x['name']):x for x in performance}
assert len(latest)==len(latest_ledger)==38
for feature,v in latest.items():
    solver=v.get('solver',feature.split('-',1)[0]); row=latest_ledger[(solver,feature.removeprefix(solver+'-'))]
    assert row['commit']==v['candidate'] and row['outcome']==v['accepted_recommendation']
    assert row['runs'].split()==v.get('runs',[v['run']])
    assert v['merged'] is False and v['branch_switch_default']==('simplex' if feature=='discopt-highs-node-lp-v2' else 'off')
for v in before:
    if v.get('root_receipt'):oldeq(v['root_receipt'])
topic_map_path='report/data/campaign-execution/topic-map.json'
topic_map=js(topic_map_path);oldeq(topic_map_path)
documents={f['id']:t['document'] for t in topic_map['topics'] for f in t['features']}
main=[v for v in latest.values() if documents[v['feature']]=='main']
assert len(main)==37 and collections.Counter(v['accepted_recommendation'] for v in main)=={'on':13,'off':24}
discopt=[v for v in main if v['feature'].startswith('discopt-')]
native=[v for v in main if v['feature'].startswith('scip-')]
current=[v for v in native if v['baseline']==AB5]
historical=[v for v in native if v['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b']
assert len(discopt)==22 and collections.Counter(v['accepted_recommendation'] for v in discopt)=={'on':8,'off':14}
assert len(current)==7 and collections.Counter(v['accepted_recommendation'] for v in current)=={'on':4,'off':3}
assert len(historical)==8 and collections.Counter(v['accepted_recommendation'] for v in historical)=={'on':1,'off':7}

freeze_path='report/data/scip-baseline-transition/frozen-ab5-self/actual-self-freeze-receipt.json'
freeze=js(freeze_path);oldeq(freeze_path)
selfdir=Path('report/data/scip-baseline-corrected-ab5d7f0d/40779254550')
selfrun=js(selfdir/'run.json')
selfcsv={x['instance']:x for x in csv.DictReader(io.StringIO(rd(selfdir/'instances.csv').decode()))}
assert len(selfcsv)==1609
outputs={};records={}
for v in matrix[-3:]:
    name=v['feature'].removeprefix('scip-'); anchor=prep['features'][name]
    E=Path(v['root_receipt']).parent
    root=js(v['root_receipt']);eq(v['root_receipt'],anchor['canonical']['sha256'])
    assert v['root_receipt_sha256']==anchor['canonical']['sha256']
    accepted=js(v['accepted_packet']);eq(v['accepted_packet'],anchor['accepted']['sha256'])
    assert v['accepted_packet_sha256']==anchor['accepted']['sha256']
    for key in ['candidate','baseline','accepted_recommendation','numerical_default']:
        expected_value=anchor['recommendation'] if key=='accepted_recommendation' else anchor[key]
        assert v[key]==root[key]==accepted[key]==expected_value
    assert v['judgment_override']==root['explicit_default_override']==accepted['explicit_default_override']==False
    assert v['source_epoch']==root['source_epoch']=='scip-corrected-ab5d7f0d'
    assert v['runs']==[str(x) for x in root['used_runs']]==[str(anchor['run']),'40779254550','40817702688']
    assert v['used_run_roles']==root['used_run_roles']
    assert v['feature_runs']==[str(anchor['run'])] and v['current_baseline_self_runs']==['40779254550']
    assert v['merged'] is False and v['branch_switch_default']=='off'
    check=js(E/'checklist.json');eq(E/'checklist.json',anchor['checklist']['sha256'])
    analysis=js(E/'analysis.json')
    assert v['full']==root['full']==analysis['full']
    cohort=root.get('original_cohort',root.get('prospective_cohort'))
    assert v['affected']==cohort['metrics'] and v['affected']['instances']==anchor['original_cohort_n']
    assert len(cohort['rows'])==anchor['original_cohort_n']
    noise=root.get('current_source_bound_self_noise',root.get('current_AB5_self_noise'))
    assert v['self_comparison_full']==noise['full'] and v['self_comparison_affected']==noise['original_cohort']
    assert v['paired_limit_quality']==root['paired_limit_quality']==analysis['paired_quality_summary']
    for key in ['adverse_retention','completed_control1_context','default_gate_assessment','infeasibility_classification','loss_assessment','new_process_and_warning_disposition']:
        if key in v:assert v[key]==root[key],(name,key)
    assert v['execution_profile']=={'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','workers':24,'cpus':None,'results_recipe':'ec76801e5129'}
    run=js(Path(v['artifacts'])/'run.json')
    assert run['base_reused_from']==v['base_reused_from']==freeze['comparison_BASE_source']
    assert run['base_reused_from']['measured']=='2026-10-28T20:51:00.895387'
    for key in ['solver','set','time_limit','memory_mb','shift','bench_commit','results_recipe','host','platform','workers','cpus']:
        assert run[key]==selfrun[key],(name,key)
    assert run['arms']['base']['sha']==selfrun['arms']['base']['sha']==selfrun['arms']['cand']['sha']==AB5
    assert run['arms']['base']['opts']==selfrun['arms']['base']['opts']==selfrun['arms']['cand']['opts']=={}
    assert run['arms']['base']['build'] is None and run['arms']['cand']['sha']==v['candidate']
    assert run['arms']['cand']['opts']==v['candidate_options']
    csvrows={x['instance']:x for x in csv.DictReader(io.StringIO(rd(Path(v['artifacts'])/'instances.csv').decode()))}
    assert csvrows.keys()==selfcsv.keys()
    base_fields=['instance','ref_primal','ref_dual']+[key for key in next(iter(csvrows.values())) if key.startswith('base_')]
    assert len(base_fields)==10
    assert all(row[key]==selfcsv[name_][key] for name_,row in csvrows.items() for key in base_fields)
    output_status={}
    for filename,pin in anchor['preferred_outputs'].items():
        original=rd(pin['path']);eq(pin['path'],pin['sha256'])
        live=rd(E/filename)
        assert reviewed_bytes(E/filename,live)==original,(name,filename,'preferred output changed beyond the exact layout supplement')
        output_status[filename]='exact full-file reversible layout only' if str(E/filename) in LAYOUT else 'literal byte-exact'
    assert len(output_status)==len(anchor['preferred_outputs'])
    # The custody map verifies retained portable files only; raw/source originals are not reopened.
    retained=js(E/'retained-input-map.json')
    for pin in retained.values():eq(pin['retained'],pin['sha256'])
    custody=js(E/'hash-bound-original-custody-inputs.json')
    if name=='potts-elimination':
        saved=Path(anchor['checklist']['path']).parent/'saved-records'
        assert len(list(saved.iterdir()))==28
        for p in saved.iterdir():
            external=rd(p);digest=hashlib.sha256(external).hexdigest()
            candidates=[pin['retained'] for pin in retained.values() if pin['sha256']==digest]
            assert candidates and any(rd(path)==external for path in candidates),p.name
    records[v['feature']]={'root_sha256':anchor['canonical']['sha256'],'accepted_sha256':anchor['accepted']['sha256'],'candidate':v['candidate'],'baseline':AB5,'accepted_recommendation':v['accepted_recommendation'],'numerical_default':v['numerical_default'],'override':False,'used_runs':v['runs'],'original_cohort_n':anchor['original_cohort_n'],'adverse_cases':anchor['adverse_cases'],'quality_directions':anchor['quality_directions'],'saved_BASE_CSV_fields_compared':16090,'preferred_outputs':output_status,'retained_portable_input_count':len(retained),'hash_bound_custody_roles_retained_not_replayed':True}
    outputs[v['feature']]=output_status

# Exactly reversible header/qualification-role metadata changes preserve full old implementation files.
deltas=js(Q/'implementation-metadata-deltas.json')['files']
assert len(deltas)==3
changed_methods={}
for delta in deltas:
    path=delta['path'];live=rd(path);eq(path,delta['after_sha256']);back=live
    for replacement in reversed(delta['replacements']):
        after=replacement['after'].encode();before_=replacement['before'].encode()
        assert back.count(after)==1,(path,after[:50]);back=back.replace(after,before_,1)
    assert back==old(path) and hashlib.sha256(back).hexdigest()==delta['before_sha256']
    changed_methods[path]=delta
source_path='report/data/campaign-execution/current-source-chapters.json'
source=js(source_path);oldsource=json.loads(old(source_path))
assert len(source['features'])==len(oldsource['features'])==43
newfeatures={x['feature']:x for x in matrix[-3:]}
for now,then in zip(source['features'],oldsource['features']):
    for key in ['solver','feature','pr','implementation','theory','theory_sha256','document']:
        assert now[key]==then[key]
    feature=now['solver']+'-'+now['feature']
    if feature in newfeatures:
        v=newfeatures[feature]
        assert now['candidate']==v['candidate'] and now['current_performance_run']==int(v['run'])
        assert now['current_performance_source_epoch']=='scip-corrected-ab5d7f0d'
        assert now['current_performance_judgment_sha256']==v['root_receipt_sha256']
    else:assert now['candidate']==then['candidate']
    for key,hashkey in [('implementation','implementation_sha256'),('theory','theory_sha256'),('results','results_sha256'),('discussion','discussion_sha256'),('provenance','provenance_sha256')]:
        if key in now:eq(now[key],now[hashkey])
methods=sorted({x[key] for x in source['features'] if x['document']=='main' for key in ['implementation','theory']})
assert len(methods)==65
for path in methods:
    if path not in changed_methods:oldeq(path)
fragments=sorted(str(p.relative_to(W)) for p in (W/'report/baselines/repairs').glob('*.tex'))
assert len(fragments)==7
for path in fragments:oldeq(path)
for path in ['report/heuristics.tex','report/heuristics.pdf','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:
    oldeq(path)
for v in matrix[-3:]:
    feature=v['feature'];E=Path(v['root_receipt']).parent
    for live,stored in [(f'report/features/{feature}.tex','historical-a767-implementation.tex'),(f'report/results/{feature}.tex','historical-a767-current-result.tex'),(f'report/topics/discussion/{feature.removeprefix("scip-")}.tex','historical-a767-joint-discussion.tex')]:
        assert rd(E/'authority'/stored)==old(live),(feature,stored)
    provenance=f'report/provenance/{feature}.tex'
    assert rd(provenance).startswith(old(provenance)),feature

workflow=js('report/data/campaign-execution/workflow-status.json')
checkpoint=js('report/data/campaign-execution/checkpoint-validation.json')
for data in [workflow,checkpoint]:
    for key,expected_value in {'accepted_current_features':37,'accepted_on':13,'accepted_off':24,'historical_master_performance_records':45,'total_ledger_rows':53,'chronological_performance_decision_events':46,'scope_events':1,'baseline_events':6,'current_discopt_recommendations':22,'current_discopt_on':8,'current_discopt_off':14,'current_AB5_recommendations':7,'current_AB5_on':4,'current_AB5_off':3,'historical_scip_recommendations_pending_validation':8,'historical_scip_on_pending_validation':1,'historical_scip_off_pending_validation':7,'corrected_source_feature_measurements_pending':13}.items():
        assert data[key]==expected_value,(key,data.get(key),expected_value)
    assert data['current_baseline_tag_commit']==AB5
    assert data['root_accepted_active_features_known']==39 and data['root_accepted_active_on_known']==13 and data['root_accepted_active_off_known']==26
assert checkpoint['measured_matrix_sha256']==H[matrix_path]
assert checkpoint['decision_ledger_sha256']==H[ledger_path]
for path in ['report/README.md','report/chapters/introduction.tex','report/chapters/features.tex']:
    rd(path)
for v in matrix[-3:]:
    rd('report/topics/discussion/'+v['feature'].removeprefix('scip-')+'.tex')
impact=rd('report/features/generated/decision-impact.tex').decode()
for v in matrix[-3:]:
    lines=[line for line in impact.splitlines() if '\\hyperref['+v['chapter_label']+']' in line]
    assert len(lines)==1,(v['feature'],len(lines))
    assert ' & '+v['accepted_recommendation'] in lines[0]

state={
    'status':'CORE PASS; printed/authority child attachments and final metadata refresh pending',
    'findings':[], 'anchor':A,
    'old42_master_records_exact':True,'old50_ledger_bytes_and_rows_exact':True,
    'master_records':45,'ledger_rows':53,'performance_events':46,'scope_events':1,'baseline_events':6,
    'latest_main_recommendations':37,'latest_main_ON_OFF':[13,24],
    'current_AB5_recommendations_ON_OFF':[7,4,3],
    'historical_a767_pending_ON_OFF':[8,1,7],
    'unchanged_Discopt_recommendations_ON_OFF':[22,8,14],
    'feature_records':records,'preferred_output_count':sum(len(v) for v in outputs.values()),
    'preferred_outputs_literal_exact':47,'preferred_outputs_exact_reversible_layout':6,
    'layout_replacements':11,'layout_proofs':LAYOUT_PROOFS,
    'portable_Potts_records':28,'Potts_original71_raw_source_custody_not_reopened':True,
    'all65_method_bodies_preserved':True,'literal_method_files':62,'reversible_metadata_only_method_files':3,
    'seven_baseline_fragments_archive_prior_roots_and_old_provenance_preserved':True,
    'published_selector_calculator_unchanged_without_new_tests':True,
    'current_source_bound_self':40779254550,'current_control1_context':40817702688,
    'later_accepted_packets_do_not_add_events_or_metrics':True,
    'scope':'Saved/printed data, accepted authority, source/header/profile/cache/noise roles and append-only/latest-record semantics only. No raw3218, metric formula, source/kernel/math audit or tests/solves. Protocol process and owner PDF/index bookkeeping are separate; no operator approval or operations gate.',
    'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(O/'core-integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
print('CORE PASS: old42/50 exact;45master/53ledger/latest37=13ON24OFF;7AB5=4ON3OFF/8hist;47literal+6reversible outputs;65methodbodies preserved.')

children={
    'energy-quality-review.json':'7d87a8b13ae1130a5de5d4ce84baa3a6b48415754f7aa325f9526dd786242603',
    'fibers-quality-review.json':'ab8bb1b19a0ac0fd41b404325a14948e6d849f8d117867abc1c8593839fc42dd',
    'potts-quality-review.json':'7763e05ff9960d9d017e6c8e4e9ae84d13483d9bb9b9d46c124144c7d1e65719',
    'elapsed-process-review.json':'e06bffac91bb84f78b81b6907f00c3adf9d273561a40012c38bfa0d2562ab0fe',
    'energy-control-csv-class-join.json':'1427eabb849a489ac557bdb80842d8026ea971eb97475225719fe5f024af3ddd',
}
for filename,digest in children.items():
    child=js(O/filename);eq(O/filename,digest)
    assert child['status'].upper()=='PASS'
    assert child.get('findings',child.get('blocking_findings',[]))==[]
energy=js(O/'energy-quality-review.json')
assert energy['coverage']['directional_entries']==306 and energy['coverage']['distinct_adverse_cases']==292
assert energy['coverage']['new_verified']==energy['coverage']['new_unverified']==1
for pin in energy['preferred_outputs']:eq(pin['path'],pin['sha256'])
fibers=js(O/'fibers-quality-review.json')
assert fibers['quality']['directions']==310 and fibers['quality']['cases']==295 and fibers['quality']['printed_cells']==2790
assert fibers['cohort192']['rows']==192 and fibers['cohort192']['printed_cells']==1728
for path,digest in fibers['inputs_sha256'].items():eq(path,digest)
potts=js(O/'potts-quality-review.json')
assert potts['coverage']['quality_directional_entries']==321 and potts['coverage']['quality_distinct_cases']==307
assert potts['coverage']['original_cohort_names']==31
for pin in potts['live_output_hashes'].values():eq(pin['path'],pin['sha256'])
elapsed=js(O/'elapsed-process-review.json')
assert elapsed['preferred_outputs_checked']==53
for packet in elapsed['packets']:
    assert packet['status']=='PASS'
    for pin in packet['live_output_bindings']:eq(pin['live_path'],pin['sha256'])
    eq(packet['discussion_binding']['path'],packet['discussion_binding']['sha256'])
join=js(O/'energy-control-csv-class-join.json')

# Owner metadata corrections are limited to a stale current-status sentence; saved OP snapshots remain historical.
for data in [workflow,checkpoint]:
    plan=data['remaining_benchmark_job_plan']
    assert 'await delegated advice' not in plan['scope']
    assert 'Three completed feature DATA packets were subsequently received' not in plan['scope'] or 'incorporat' in plan['scope'].lower()
    assert 'Twenty corrected-source FEATURE performance comparisons remain pending' not in data.get('scip_corrected_baseline_validation_pending_scope','')
    assert data['corrected_source_feature_measurements_pending']==13
authority=js(O/'authority-profile-review.json')
assert authority['status'].upper()=='PASS' and authority.get('findings',[])==[]
children['authority-profile-review.json']=H[str(O/'authority-profile-review.json')]

state.update({
    'status':'PASS','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'all_child_receipts':children,
    'printed_quality_directions_by_feature':{'integer-energy':306,'finite-fibers':310,'potts-elimination':321},
    'quality_directions_total':937,
    'per_feature_adverse_cases_not_a_pooled_union':[292,295,307],
    'original_cohort_rows_by_feature':[6,192,31],
    'all_original_cohort_tables_and_current_quality_tables_included_once':True,
    'canonical_direct_senses_missing_reference_and_finite_zero_values_retained':True,
    'uncapped_cost_rows_by_feature':[3,2,5],
    'energy_verified_and_unverified':'Exactly one new externally verified ball10 finish and one UNVERIFIED ball15 finish. Infeasibility only; no finite bound, optimum, witness/fixing publication. Full finished798 stays798; verified798 to797 plus oneU.',
    'energy_control_join':'Direct savedCSV join of every one of1603 outside-original6 CAND classes against completed AB5 control1. Fo8 bound and nodes match, blend480 differs. Neither equal classes nor rounded times establish identical raw execution, unique cause or zero overhead.',
    'energy_default':'ON agrees with the second full-default branch after the explicitly accepted bounded control loss explanation; not an override or two verified gains.',
    'fiber_default':'OFF agrees with full numerical default; three already-finished gear benefits retained15.31 to0.12 seconds/control16.26, candidate nodes0/1/0. All192 original cases remain; no new gear-only cohort.',
    'Potts_default':'OFF agrees with full numerical default; six already-finished node reductions retain1.76 to0.18 seconds/control1.93, not completions or a new cohort.',
    'source_specific_policy_scope':'Energy publishes infeasibility only. Fibers fixes only original integer coordinates after complete optimization and both point checks, leaves rational continuous coordinates unfixed and publishes no separate bound/incumbent. Potts ordinary copies remain eligible; cooperative200ms/minfill limits establish neither a hard wall bound nor optimal width. No policy is imported across features.',
    'failure_warning_process_scope':'Each packet retains11 inherited failures and7 warning frames, the own NEW25k watchdog/final-field risk, original UNRESOLVED screen and separate current recorded-consistency disposition. No inherited-kill waiver, harmlessness or source/runtime clearance inferred.',
    'control_roles':'Own source-bound frozenAB5self407792 remains BASE/cache/noise. Completed control1408177 is descriptive context only; cachedBASE counts once and no control2 result is used or assumed. No automatic other-feature rescore.',
    'resolved_findings':[{'issue':'Stale metadata said these three final DATA packets await advice and alltwenty comparisons remain pending.','resolution':'Owner updated current-status scope to incorporatedthree/current13 while preserving the saved07:44 operational snapshot and all numerical/history records.'}],
    'later_first_decisions':'Two later accepted OFF packets remain header/status-only and unincorporated; no data, record or event is added here. Known39 active vs incorporated37 remains explicit. Qualified aggregate follow-up is unmeasured and excluded.',
    'protocol_process_review_separate':True,
    'no_operations_gate_or_operator_approval':True,
    'bookkeeping_exclusions':['Owner PDF/page/log/visual checks (except child energy point-in-time extraction explicitly bound in its own receipt)','Later staged-data/evidence indexes, receipt pointers and evidence-file count bookkeeping'],
    'input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
})
(O/'integration-review.json').write_text(json.dumps(state,indent=2)+'\n')
(O/'integration-review.md').write_text(
    'PASS. The three current AB5 decisions match their accepted authority, source headers, saved profiles, own frozen BASE and same-cohort noise: integer energy ON, finite fibers OFF and Potts OFF. All agree with their respective full numerical defaults; energy uses the second branch only after the explicit bounded control explanation.\n\n'
    'The original cohorts of six, 192 and 31 cases remain complete and appear once. All 937 quality directions, missing references, direct canonical senses, finite zeros, actual losses and ten elapsed costs are retained. Energy has one new verified finish and one externally UNVERIFIED finish, not two verified answers. The direct saved CSV join confirms all 1,603 outside energy classes match control 1 while the blend480 bound and node tuple differs. Equal classes do not prove identical execution or zero overhead.\n\n'
    'Finite fibers retains three already finished gear benefits and its integer fixing contract; continuous rational coordinates stay unfixed. Potts retains six modest solved-case node reductions, ordinary copy scope and cooperative limits. Each feature keeps its own new 25k risk, original UNRESOLVED screen and separate recorded-consistency disposition. Completed control 1 neither replaces source-bound self noise nor automatically revises other advice.\n\n'
    'The old 42 master records and 50 ledger rows remain exact prefixes. There are 45 records and 53 rows; latest main advice covers 37 features, with 13 ON and 24 OFF. Seven native recommendations are current AB5 results (four ON and three OFF); eight native records retain historical a767 scope. Later accepted first-decision packets remain unincorporated. All 65 method bodies and seven repair fragments are preserved, with only three exactly reversible source and qualification headers. The separate protocol review and owner PDF and index work remain outside this DATA review. No raw, formula, source, mathematical or test audit is repeated, and no operations approval is granted.\n'
)
print('FINAL PASS: three source-specific decisions;937directions;6/192/31rows;old42/50exact;45/53/latest37=13ON24OFF.')
for filename in ['integration-review.json','integration-review.md','check-integration.py']:
    print(filename,hashlib.sha256((O/filename).read_bytes()).hexdigest())
