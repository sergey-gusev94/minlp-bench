from pathlib import Path
import csv, hashlib, json, subprocess

C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
M = Path(__file__).resolve().parent
canonical = C / 'binary-aliases/scip-corrected-ab5d7f0d/decision-delegated-late-controls-final-40809990538-v1.json'
accepted = C / 'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538/late-controls-final-v1/accepted-final-packet-v1.json'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(name, obj): (M / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n')
assert sha(canonical) == '4db15bb51f08c045cebfde3849c66d822b2e97ae8bf8ff6e73f7900b4a53b1f7'
assert sha(accepted) == 'b6f777b10fb62deb2ca48ca8959f193baaf8ddea01b927f446bae2d81348704a'
d = json.loads(canonical.read_text()); a = json.loads(accepted.read_text())
master_path = W / 'report/data/campaign-decisions/measured-decisions.json'
ledger_path = W / 'report/decisions.csv'
master = json.loads(master_path.read_text())
with ledger_path.open(newline='') as f:
    reader = csv.DictReader(f); fields = reader.fieldnames; ledger = list(reader)
p = next(x for x in master if x['feature'] == 'scip-binary-aliases' and x.get('source_epoch') == 'scip-corrected-ab5d7f0d')
assert p['accepted_recommendation'] == 'off'
assert p['root_receipt_sha256'] == 'd9746931bb2c44e140cd06104c264cc6260ca7e302c4cbb744566bbdadcd8ce2'
assert p['accepted_packet_sha256'] == '9b41ece7f578efe76e11a6fb5ced1f2352f9060df327f8fe80308e561bfc5833'
assert a['accepted_recommendation'] == d['accepted_recommendation'] == 'on'
assert a['numerical_default'] == d['numerical_default'] == 'on'
assert a['explicit_default_override'] is d['explicit_default_override'] is False
assert a['candidate'] == d['candidate'] == p['candidate'] == '2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9'
assert str(a['run']) == str(d['run']) == p['run'] == '40809990538'
assert a['used_runs'] == d['used_runs'] == [40809990538, 40779254550, 40817702688, 40876751066]
assert d['full'] == p['full'] and d['prospective_cohort']['metrics'] == p['affected']
assert a['candidate_options'] == p['candidate_options']
E = 'report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/late-controls-final-v1/decision-evidence'
copy_plan = {}
def ref(q, name=None):
    original = q['path']; digest = q['sha256']
    target = E + '/' + (name if name else 'authority/' + digest[:16] + '-' + Path(original).name)
    prior = copy_plan.setdefault(target, {'original_path': original, 'sha256': digest, 'status': 'Proposed portable alias only; not written to the report worktree.'})
    assert prior['original_path'] == original and prior['sha256'] == digest
    return {'path': target, 'sha256': digest}
def remap(v):
    if isinstance(v, dict):
        if 'path' in v and 'sha256' in v: return ref(v)
        return {k: remap(x) for k, x in v.items()}
    if isinstance(v, list): return [remap(x) for x in v]
    return v
root_ref = ref({'path': str(canonical), 'sha256': sha(canonical)}, canonical.name)
accepted_ref = ref({'path': str(accepted), 'sha256': sha(accepted)}, 'accepted-final-packet-v1.json')
packet_refs = {k: ref(v) for k, v in a['packet'].items()}
summary = {k: v for k, v in d['adverse_summary'].items() if k != 'all13_original_target_adverse_rows'}
inside_adverse = [{k: row[k] for k in ['instance', 'sense', 'reference_primal', 'reference_dual', 'has_reference', 'incumbent_change', 'bound_change']} for row in d['adverse_summary']['all13_original_target_adverse_rows']]
judgment_reason = (
    'Recommend ON for the unchanged measured candidate after both completed, independently audited later AB5 controls. '
    'This is a new accepted judgment on the same comparison, not a source revision, new comparison or metric correction. '
    'Both empty-option control CAND arms reproduce the actual blend480 and fo8 cutoff proof losses while the three target optima remain limited. '
    'This bounded baseline-level explanation satisfies the loss condition for this judgment; it does not identify a unique cause, erase losses or prove harmless overhead. '
    'Three clear target completions give original 57-case cohort finishes 16 to 19, raw full-set finishes 798 to 799, cohort ratio 0.8491580915027527 and common-cohort ratio 0.8789006205761412. '
    'Their candidate node counts are 1099, 1116 and 20. Full ratio 1.0040672034614975 and common-796 ratio 1.0247184591259775 remain worse. '
    'Retain every one of 247 adverse quality cases, all 13 inside cases and three Selby incumbent deficits absent in both controls; retain the 5.33644600515254-second telecom cost and the feature new-25k unknown process risk. '
    'All 1552 outside classes match each control, but 475/482 nonclock tuples and every precise wall time differ; this is not scalar, node, time, process or causal equivalence. '
    'Original OFF, its accepted packet and the reviewed control1-only draft remain immutable. BASE and 407792 noise stay unchanged; no extra experiment, source/default/merge or baseline event is requested.'
)
# Build a fresh record. Only unchanged saved profile, artifact and review references are taken from the predecessor.
r = {
    'feature': 'scip-binary-aliases', 'solver': 'scip',
    'display_name': p['display_name'], 'chapter_label': p['chapter_label'], 'chapter': p['chapter'],
    'source_epoch': d['source_epoch'], 'recommendation_status': 'current corrected AB5; accepted late-controls successor',
    'decision_event': d['decision_event'], 'accepted_utc': a['accepted_utc'],
    'accepted_recommendation': 'on', 'numerical_default': 'on',
    'threshold_only_outcome_without_loss_condition': 'on', 'loss_explanation_condition_satisfied': True,
    'judgment_override': False, 'judgment_author': a['judgment_author'],
    'judgment_authority': 'Delegated final late-controls successor; accepted packet binds the exact judgment, narrative and independent final judgment review.',
    'judgment_reason': judgment_reason, 'merged': False, 'branch_switch_default': 'off',
    'baseline': d['baseline'], 'candidate': d['candidate'], 'candidate_options': a['candidate_options'],
    'run': str(d['run']), 'runs': [str(x) for x in a['used_runs']],
    'feature_runs': [str(d['run'])], 'current_baseline_self_runs': ['40779254550'],
    'used_run_roles': a['run_roles'],
    'full': d['full'], 'affected': d['prospective_cohort']['metrics'],
    'self_comparison_full': d['actual_BASE_and_self_noise_unchanged']['full'],
    'self_comparison_affected': d['actual_BASE_and_self_noise_unchanged']['original57'],
    'limits': d['paired_limit_quality'], 'paired_limit_quality': d['paired_limit_quality'],
    'cohort_paired_limit_quality': d['cohort_paired_limit_quality'],
    'outside_cohort_paired_limit_quality': d['outside_cohort_paired_limit_quality'],
    'adverse_retention': {**summary, 'all13_inside_reference_context': inside_adverse,
        'all247_complete_quality': packet_refs['all_original_feature_quality'],
        'complete_adverse_tables': packet_refs['complete_adverse_tables'],
        'scope': 'All 797 paired limits and 247 adverse cases remain primary. No paired scalar availability change. The new 25k process and parsed-field loss are separate risks, not erased by these quality counts.'},
    'affected_aggregate_meaningful': True,
    'declared_cohort_role': d['prospective_cohort']['role'],
    'artifacts': p['artifacts'], 'root_receipt': root_ref['path'], 'root_receipt_sha256': root_ref['sha256'],
    'accepted_packet': accepted_ref['path'], 'accepted_packet_sha256': accepted_ref['sha256'],
    'raw_review': p['raw_review'], 'quality_evidence': p['quality_evidence'],
    'execution_profile': p['execution_profile'], 'base_reused_from': p['base_reused_from'],
    'prior_measured_source_record_retained': True, 'prior_same_comparison_OFF_retained': True,
    'history_preservation': remap(d['history_preservation']),
    'loss_assessment': remap(d['loss_assessment']),
    'completed_control1_context': packet_refs['control1_parent_context'],
    'completed_control2_context': packet_refs['control2_parent_context'],
    'control2_final_DATA': packet_refs['control2_final_DATA'],
    'late_control_quality_counterevidence': remap(d['late_control_quality_counterevidence']),
    'positive_target_control2_evidence': remap(d['positive_target_control2_evidence']),
    'uncapped_wall_costs': d['uncapped_wall_costs'],
    'process_assessment': remap(d['process_assessment']),
    'source_and_math_assessment': remap(d['source_and_math_assessment']),
    'accepted_evidence_roles': packet_refs,
    'source_changed_since_qualified_review': d['source_changed_since_qualified_review'],
    'new_demonstrated_bug': d['new_demonstrated_bug'],
    'supported_substantial_further_revision': d['supported_substantial_further_revision'],
    'new_experiment_requested': d['new_experiment_requested'],
    'comparison_and_event_roles': {'new_judgment_record': True, 'new_source_comparison': False,
        'new_feature_run': False, 'new_baseline_event': False, 'noise_reference_changed': False,
        'controls_are_descriptive_context': True,
        'same_candidate_and_run_are_allowed': 'Distinct accepted judgments may share feature, candidate and measured run. Do not impose uniqueness on that tuple.'}
}
write('master-record-draft.json', r)
note = (
    'Accepted late-controls ON successor, default ON and no override, for unchanged 2bae/AB5/run 40809990538. '
    'Preserve prior OFF d974/accepted 9b41 and reviewed control1-only draft; judgment only, no new experiment/comparison/run. '
    'Both audited empty-option controls repeat blend480/fo8 proof losses; all 1552 outside classes match but 475/482 nonclock tuples and all precise walls differ. '
    'Three clear target gains retain 1099/1116/20 nodes; original 57-case cohort finishes 16 to 19, ratio 0.849158/common 0.878901; full finishes 798 to 799, ratio 1.004067/common-796 ratio 1.024718. '
    'Retain 247 adverse cases/13 inside, three feature-only Selby incumbent deficits, telecom +5.336446 seconds and new 25k unknown risk without waiver or unique-cause/zero-overhead claim. '
    'USED exact accepted order: feature 40809990538, self 40779254550, control1 40817702688, control2 40876751066; own BASE/noise unchanged. '
    'No source/default/merge/baseline event. Latest main advice changes only this topic; C2 adds no feature event.'
)
row = {'date': a['accepted_utc'][:10], 'solver': 'scip', 'kind': 'feature', 'name': 'binary-aliases',
    'pr': a['pr'], 'commit': d['candidate'], 'baseline': d['baseline'],
    'runs': ' '.join(str(x) for x in a['used_runs']), 'outcome': 'on',
    'chapter': p['chapter'].removeprefix('report/'), 'note': note}
assert set(row) == set(fields)
with (M/'ledger-row-draft.csv').open('w', newline='') as f:
    writer=csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerow(row)
head=subprocess.check_output(['git','-C',str(W),'rev-parse','HEAD'], text=True).strip()
counts = {
    'aliases_before_frontier': {'before': {'master':58,'ledger':66,'main':{'topics':42,'on':13,'off':29}},
        'after': {'master':59,'ledger':67,'main':{'topics':42,'on':14,'off':28},
            'current_AB5_topics':{'topics':19,'on':6,'off':13},'AB5_distinct_source_comparisons':20,'AB5_judgment_records':21,
            'qualified_HEAD_advice':{'accepted':41,'on':14,'off':27,'pending':['scip-count-frontier']}}},
    'frontier_before_aliases': {'frontier_outcome': 'Unknown until its own accepted packet; let F=1 for ON,0 for OFF.',
        'before': {'master':59,'ledger':67,'main_ON':'13+F','main_OFF':'29-F',
            'current_AB5_topics':20,'AB5_topics_ON':'5+F','AB5_topics_OFF':'15-F','AB5_distinct_source_comparisons':21,'AB5_judgment_records':21},
        'after': {'master':60,'ledger':68,'main_ON':'14+F','main_OFF':'28-F',
            'current_AB5_topics':20,'AB5_topics_ON':'6+F','AB5_topics_OFF':'14-F','AB5_distinct_source_comparisons':21,'AB5_judgment_records':22,'qualified_HEAD_advice_count':42}},
    'aliases_only_delta': {'master':1,'ledger':1,'current_main_ON':1,'current_main_OFF':-1,'AB5_judgment_records':1,
        'AB5_distinct_topics':0,'AB5_distinct_source_comparisons':0,'completed_feature_runs':0,'baseline_events':0},
    'filter': 'Select latest accepted advice after filtering topic-map document==main. Archived functional-repair OFF remains stored but is not a main topic.',
    'baseline_events': 'Six immutable events stay unchanged. Controls are descriptive data only; do not add feature, experiment, baseline or noise events.'
}
write('owner-integration-mapping.json', {
    'kind':'External owner integration draft for accepted late-controls aliases successor',
    'parent_commit':'Owner must freeze the actual append parent; no parent is assumed here.',
    'preparation_observation':{'git_HEAD':head,'master_count':len(master),'ledger_count':len(ledger),
        'master_sha256':sha(master_path),'ledger_sha256':sha(ledger_path)},
    'canonical':{'original_path':str(canonical),'sha256':sha(canonical)},
    'accepted':{'original_path':str(accepted),'sha256':sha(accepted)},
    'prior_same_comparison_OFF':{'root_sha256':p['root_receipt_sha256'],'accepted_sha256':p['accepted_packet_sha256'],
        'action':'Retain both prior master objects and all ledger rows unchanged; append the new ON judgment.'},
    'unchanged_identity':{k:r[k] for k in ['feature','source_epoch','candidate','baseline','candidate_options','run','artifacts']},
    'exact_accepted_used_order':r['runs'],'portable_alias_proposal':copy_plan,'count_scenarios':counts,
    'owner_actions':['Append this one fresh master object and one ledger data row after the actual parent freeze.',
        'Latest advice selects the accepted late-controls successor; preserve original OFF and reviewed draft history.',
        'Keep source-map current candidate 2bae and its source/proof/default/publication facts unchanged; update current advice authority only after actual publication evidence arrives.',
        'Do not append40809990538 again to accepted/successful/completed run arrays; it was already measured. Do not add controls as feature comparisons.',
        'Refresh current advice/root/accepted/narrative/review references to this final packet without changing existing numeric M/Q or 407792 self/noise.',
        'Use actual frontier acceptance/order to derive counts; no frontier outcome is supplied by these drafts.'],
    'bounded_scope':'Only saved canonical/accepted/schema metadata were read. No worktree edits, raw reclassification, calculator, source, math, solver, tests or remote operations.'})
(M/'README.md').write_text('These are external append-only drafts for the accepted late-controls aliases ON successor. The measured comparison, source, metrics and quality records are unchanged. Preserve the prior OFF record and ledger event. The accepted USED order is feature, frozen self, control1, control2; do not sort or replace it.\n\nThe actual owner append parent is intentionally unpinned because frontier may be accepted first. The mapping gives both count scenarios without inventing its outcome. This successor adds one judgment and one ledger event, no run, source comparison, topic, baseline event or noise reference. Proposed portable aliases have not been copied into the report worktree.\n\nBoth controls support a bounded loss explanation, not scalar or causal equivalence. All 247 adverse cases, 13 inside cases, three Selby deficits absent in both controls, telecom cost and new 25k risk remain explicit. Report/source readiness remains the owner\'s later authorized action; no publication or merge is performed here.\n')
manifest={name:sha(M/name) for name in ['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-drafts.py']}
write('bundle-manifest.json',{'kind':'External draft file hashes; not a report integration or global audit verdict','files':manifest})
print(json.dumps({'directory':str(M),'observed_HEAD':head,'observed_master':len(master),'observed_ledger':len(ledger),'files':{**manifest,'bundle-manifest.json':sha(M/'bundle-manifest.json')}},indent=2))
