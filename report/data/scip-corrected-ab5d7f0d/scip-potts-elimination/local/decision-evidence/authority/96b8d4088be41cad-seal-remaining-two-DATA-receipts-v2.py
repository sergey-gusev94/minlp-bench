from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
S = C / 'three-ab5-root-audits-20261029'
EPOCH = 'scip-corrected-ab5d7f0d'
BASE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
ref = lambda p: {'path': str(p), 'sha256': sha(p)}
cases = [
    ('integer-energy', 'integer-energy', 40822143774, {
        'root-metrics-prejudgment-v1.json': '0791bf2d16020b4d3ae781ffa5c495d5ef642ef0f16966479bb38ad9c19460e1',
        'root-paired-limit-quality-v1.json': '5b482f0b65229e12ab4a0b75bb4166c679983456b95e67f71595e24edeb1b5f7',
        'root-metrics-note-v1.md': '4700d21063ceeea634e2d9a1cdb1621d41d8641e6028c090743a1500c9c2ac18',
        'root-adverse-quality-v1.md': '7e472a281424d83ab3ae724ea275ea3c7a1cdc08165ae941b3ff32fec5531ce4',
        'author-quality-crosscheck-v1.json': 'bc429fe681676043f491ad05e7dea9fa99d6b4eaca60df0c97dd325b1d652703',
        'peer-metrics-review-v1.json': '834c3f5b68231c330833a15d019abdfd9ad79127c6325538ba41ad19574f3af8',
    }, '1eb45e4d13d41118df784e432c2a05b13dac2e0aa1191adf3a406afc3ea26215',
     'b50114676ef187af2d0d1bb02e2cbad01af07cfb5143986f4438f3db45fa6eed'),
    ('finite-fibers', 'finite-fibers', 40822498108, {
        'root-metrics-prejudgment-v1.json': 'ff80afae82657cd5f0ead3da42708fa0f3ea795ab0a9c8e07a8ed63b341fa59c',
        'root-paired-limit-quality-v1.json': 'cc623702de553e44f0f97a444ac55ac0a3436d50c88bc23f5d21dc34affb4d0d',
        'root-metrics-note-v1.md': '973c9c01f6f76075c7a8a574ad3240fbd2f661002b206df66018869688a05a88',
        'root-adverse-quality-v1.md': 'd0e3afa0285b12897949fa8f71f7df819362ab5bb7ba1d48d1a5db7861a2e5a5',
        'author-quality-crosscheck-v1.json': '041bee721f487312e630a5688ebc266dd64c7918df8a81537f1c16e8f04848db',
        'peer-metrics-review-v1.json': '862953674e0831dc236c5a3eec965f82083e896fb097d6144aa594ee8d22527b',
    }, '168ba7cdb680f7c0ea0cdf55466d9b5a6a4e975159997f90707a91ccdfa3cc00',
     'c50fb986ca345b4aaade2455cc99d749054ce0521d372dc85d16752bffc79473'),
    ('potts-elimination', 'potts', 40822506191, {
        'root-metrics-prejudgment-v1.json': 'e1a8084827f7e0068c6d98657aa7027487e2da81662be11f96087d354625a2e4',
        'root-paired-limit-quality-v1.json': '65954c89bb3d27fe07e2e47ba286b24bdb8c9e6049cc3ef08dd74223cc52fc44',
        'root-metrics-note-v1.md': '536d5744113a19ea41ce9a5971b79bb718b8af793726b9aa0e1eaf9d425276d8',
        'root-adverse-quality-v1.md': '1eea950f06386fe39cae4b930bf3e5734e2bf77a9f4a4bf29cb82e120cf65d83',
        'author-quality-crosscheck-v1.json': 'ab1c7baa883954e9c19e91ac8e9ec088f5c6659f7c41d0251de59ca3ce15df48',
        'peer-metrics-review-v1.json': '3270088cda86cd9ad1fb09d818f68ee05d7ef81b25352b88c0c3a7ab13c7af19',
    }, '7c28011c54e8c22178aa1048f89b1fd7864ae55e8350508e6de39ce27a557a8c',
     '14a0fd734192e474c274bc4ba749757086ca4fd12422019b262de4e657ba41b5'),
]

for feature, raw_feature, run, expected, raw_hash, identity_hash in cases[1:]:
    O = C / feature / EPOCH / ('root-metrics-' + str(run))
    A = C / raw_feature / EPOCH / 'decision-investigation' / str(run) / 'author-audit'
    M, Q, N, T, PEER, X = [O / n for n in [
        'root-metrics-prejudgment-v1.json', 'root-paired-limit-quality-v1.json',
        'root-metrics-note-v1.md', 'root-adverse-quality-v1.md',
        'peer-metrics-review-v1.json', 'author-quality-crosscheck-v1.json']]
    RAW = A / 'data-audit-receipt-v1.json'
    DISP = A / 'process-warning-disposition-v1.json'
    PRIMARY = A / 'audit-data.json'
    IDENTITY = C / 'scheduling-transition' / ('review-scip-ab5-' + feature + '-actual-' + str(run) + '.json')
    for name, h in expected.items():
        assert sha(O / name) == h, O / name
    assert sha(RAW) == raw_hash
    assert sha(IDENTITY) == identity_hash
    m, q, raw, disposition, peer, x = map(load, [M, Q, RAW, DISP, PEER, X])
    assert m['ROOT_numerical_reconciliation'] == peer.get('status', peer.get('result')) == 'PASS'
    assert x['status'] == 'PASS_NUMERICAL_CONSISTENCY_ONLY'
    assert raw['result'].startswith('PASS within the saved ')
    assert raw['initial_mechanical_screen_preserved']['result'] == 'UNRESOLVED'
    assert raw['initial_mechanical_screen_preserved']['sha256'] == sha(PRIMARY)
    resolution = raw['individual_resolution']
    assert not resolution['new_correctness_parser_or_provenance_contradiction_established']
    assert resolution['newkill_remains_real_process_risk'] and resolution['unknown_cause']
    assert resolution['no_knownkill_or_control_waiver']
    assert m['candidate'] == raw['candidate'] and m['baseline'] == raw['baseline'] == BASE
    assert m['source_qualification']['candidate'] == m['candidate']
    assert m['actual_BASE_identity']['origin_run'] == 40779254550
    assert m['actual_BASE_identity']['all1609_raw_objects_exact']
    assert m['actual_BASE_identity']['all1609_raw_lines_exact']
    assert m['actual_BASE_identity']['CSV_field_comparisons'] == 16090
    assert not m['new_wrong_classes'] and not m['new_error_classes']
    assert len(q['all_adverse_rows']) == x['adverse_count']
    inputs = {}
    def add(path, h):
        assert path not in inputs or inputs[path] == h, path
        inputs[path] = h
    def collect(obj):
        if isinstance(obj, dict):
            if isinstance(obj.get('path'), str) and isinstance(obj.get('sha256'), str):
                add(obj['path'], obj['sha256'])
            for k, child in obj.items():
                if k == 'input_hashes' and isinstance(child, dict):
                    for path, h in child.items():
                        if isinstance(h, str): add(path, h)
                collect(child)
        elif isinstance(obj, list):
            for child in obj: collect(child)
    for obj in [m, peer, raw, disposition, x]: collect(obj)
    for name, h in expected.items(): add(str(O / name), h)
    for path in [RAW, DISP, PRIMARY, IDENTITY, O / 'actual-input-config-v1.json',
                 O / 'metadata-from-bulk-preparation-v1.json', O / 'calculate-root-metrics-v1.py',
                 O / 'analyzer-source-cf8266b5.py', S / 'prepare-actual-calculators-v1.py',
                 S / 'crosscheck-three-authors-v1.py', S / 'write-three-notes-v1.py', Path(__file__)]:
        add(str(path), sha(path))
    for path, h in inputs.items(): assert sha(path) == h, path
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    index_path = O / 'root-evidence-index-v1.json'
    index = {
        'kind': 'Immutable independent ROOT predecision DATA evidence index',
        'feature': feature, 'run_id': run, 'source_epoch': EPOCH, 'created_utc': now,
        'input_hashes': dict(sorted(inputs.items())),
        'roles': {
            'ROOT': 'Unchanged calculator rounded-CSV full/common/original-cohort/current-self metrics, exact complete actual BASE identity, all1609 uncapped wall pairs and independent Decimal paired-limit quality.',
            'raw': 'Separate all3218 recorded class/reference/native-parser/scalar/process checks and complete independent raw DATA review.',
            'initial_screen': 'Original UNRESOLVED mechanical new25k watchdog/startup screen is preserved unchanged; individual dispositions and final saved-consistency review are separate inputs.',
            'current_reference': 'Accepted407792 own BASE and matching original-cohort self rows only; completed control1 is supplementary descriptive context, not replacement noise or a causal waiver.',
            'source': 'Only this exact feature head and its own already-reviewed contract; no policy inherited from another feature.',
        },
        'recommendation': None, 'mutable_global_state_bound': False,
    }
    with index_path.open('x') as out:
        json.dump(index, out, indent=2); out.write('\n')
    inside = sum(bool(row['in_original_cohort']) for row in q['all_adverse_rows'])
    paired = {
        'summary': q['summary'], 'declared_cohort': q['declared_cohort'],
        'outside_cohort': q['outside_cohort'],
        'worse_incumbents': len(q['all_worse_incumbents']),
        'weaker_bounds': len(q['all_weaker_bounds']),
        'adverse_union': len(q['all_adverse_rows']), 'inside_adverse': inside,
        'outside_adverse': len(q['all_adverse_rows']) - inside,
        'incumbent_appearances': q['incumbent_appearances'],
        'incumbent_disappearances': q['incumbent_disappearances'],
        'finite_bound_disappearances': q['finite_bound_disappearances'],
        'all_reference_process_gap_availability_context_retained': True,
    }
    receipt = {
        'kind': 'Independent ROOT predecision recorded-DATA audit receipt',
        'feature': feature, 'run_id': run, 'source_epoch': EPOCH, 'created_utc': now,
        'candidate': m['candidate'], 'baseline': m['baseline'], 'candidate_option': m['candidate_option'],
        'status': 'PASS within assigned saved scalar/reference/process/parser/provenance contract after explicit individual process disposition',
        'assigned_ROOT_data_checks_complete': True, 'unresolved_recorded_consistency_findings': [],
        'unresolved_cause_and_performance_risks_retained': [
            'New acopf_caseactivsg25k_qcqp watchdog kill and newly retained rejected startup candidate remain real process risks. Cause and marginal feature cost are unknown; no known-kill, prior-feature or control waiver.',
            'Two outside-cohort borderline proof losses blend480 and fo8 retain the same incumbents and weaker open bounds. Their separate occurrence without the feature in control1 is descriptive context, not a cause attribution or erased loss.',
            'Full/common timing and every aggregate paired-limit quality mean are retained alongside all adverse rows, including feature-target gains and every actual wall cost.',
        ],
        'actual_BASE': m['actual_BASE_identity'],
        'full': {k: m['full'][k] for k in [
            'instances', 'counts', 'finished', 'sgm', 'sgm_ratio', 'both_finished',
            'both_finished_sgm', 'both_finished_sgm_ratio', 'gained', 'lost', 'net_finished', 'borderline_flips']},
        'original_cohort': {
            'selector': m['original_cohort']['selector'], 'metrics': m['original_cohort']['metrics'],
            'scope': m['original_cohort']['scope'],
            'matching_self_noise': m['current_source_bound_self_noise']['original_cohort'],
        },
        'all_uncapped_walls': {
            'all1609_pairs_checked': True,
            'rule': m['uncapped_all_class_raw_walls']['rule'],
            'strict_severe': m['uncapped_all_class_raw_walls']['strict_severe'],
            'every_over5_cost': m['uncapped_all_class_raw_walls']['all_increases_over5s'],
            'new25k_below5s_process_change_retained_separately': True,
        },
        'paired_quality': paired,
        'individual_process_resolution': {
            'initial_mechanical_screen': {**ref(PRIMARY), 'status_retained': 'UNRESOLVED'},
            'separate_author_disposition': ref(DISP), 'final_raw_DATA': ref(RAW),
            'final_raw_resolution': resolution,
            'independent_current_disposition': disposition['independent_current_disposition'],
            'independent_complete_DATA': disposition['independent_complete_DATA'],
            'risk': 'Startup candidate is rejected before presolving/symmetry; watchdog leaves no final solution tuple. Accepted-self saved tails do not establish absence of the frame in complete old output. Unknown cause remains explicit.',
        },
        'inherited_failures': 'Both arms retain the same four WRONG and seven error names, nonclock tuples and accepted error signatures. Saved native tails and startup frames are checked separately. No general solver or original-point correctness claim is made.',
        'source_qualification': m['source_qualification'],
        'new_unverified_completion_context': raw['new_unverified_completion_context'],
        'completed_control1_context': {
            'run_id': 40817702688,
            'snapshot': m['completed_control1_context']['snapshot'],
            'DATA_receipt': m['completed_control1_context']['DATA_receipt'],
            'current_original_cohort_metrics': m['completed_control1_context']['current_original_cohort_metrics'],
            'scope': 'One fresh baseline CAND versus the same fixed BASE; count the cached BASE once. Self two fresh arms plus control1 CAND are three fresh observations. No independence, causality, new-noise, automatic rescore or control2 outcome inference.',
        },
        'metrics': ref(M), 'quality': ref(Q), 'adverse_tables': ref(T), 'note': ref(N),
        'evidence_index': ref(index_path), 'full_raw_recorded_DATA': ref(RAW),
        'independent_ROOT_numerical_consistency': ref(PEER), 'author_quality_crosscheck': ref(X),
        'recommendation': None, 'final_judgment_owner': '/root/campaign_adjudication',
        'judgment_or_source_default_tag_release_action_here': False,
        'handoff_adds_no_source_run_queue_root_availability_or_prose_gate': True,
        'actions': 'Separate local audit artifacts only; no source/tests/solves/probes/variants/census, remote, report/ready/default/tag/cache/merge/freeze/scheduling action or old-decision rescore.',
    }
    if feature == 'integer-energy':
        assert m['full']['counts']['cand']['solved'] == 797 and m['full']['counts']['cand']['unverified'] == 1
        receipt['infeasibility_classification_limit'] = 'ball_mk4_10 is verified infeasible under the recorded reference; ball_mk4_15 is UNVERIFIED because its reference lacks a primal and has finite dual58.828859. These are two finished gains but only one new verified answer. The existing method is infeasibility-only, with no finite attaining-bound assertion.'
    receipt_path = O / 'root-data-audit-receipt-v1.json'
    with receipt_path.open('x') as out:
        json.dump(receipt, out, indent=2); out.write('\n')
    print(json.dumps({'feature': feature, 'index': ref(index_path), 'receipt': ref(receipt_path), 'verified_inputs': len(inputs)}))
