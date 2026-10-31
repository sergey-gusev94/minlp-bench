from pathlib import Path
import datetime
import hashlib
import json

O = Path(__file__).parent
P = O.parent
A = P / 'decision-investigation/40957509506/author-audit'
C = Path('/home/sgusev/work/minlp-campaign')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
ref = lambda p: {'path': str(p), 'sha256': sha(p)}
expected = {
    O / 'root-metrics-prejudgment-v1.json': '57fb14112d1058b517dbbc6aa9d76f77439a33a1f63703ea31fb1eec5890d016',
    O / 'root-paired-limit-quality-v1.json': '28d7fe3053463e4cc96645c7c4553a377f1e710f0becda86728ef20edb1a914b',
    O / 'peer-metrics-review-v1.json': 'a049cb817962f8465edeac5f42a9f6171a3632d931eec494398427edb6aa824f',
    O / 'root-metrics-note-v1.md': '2c5414922ac9d1ad698292009d9dcd687922a9f5a8a4de0d884369fcb0f8cee4',
    O / 'root-adverse-quality-v1.md': '3d2e7ef964629a4b2be6d706fd8589a5d998f8dac5948f1cdb3f42b9675005a8',
    O / 'root-improved-quality-v1.md': 'f19434d0dc8b01c9e277f34be3dba45d4e6f067f426f11a03ddd759aec20e7b9',
    O / 'root-quality-availability-v1.md': 'aa90abd286a7056092df20ec33378dad65f2b1eec16bd22933083a3214cfbcff',
    O / 'root-original-cohort-rows-v1.md': 'b0a17774d89c9522a9b9396c1a56160f9bfdb84d02e1e658e9b8449432d7415d',
    O / 'supporting-tables-receipt-v1.json': 'b5526323f30430606bfea2c60b16ce20e510f6f4f180e413735b82ea3fd1a19c',
    O / 'author-quality-crosscheck-v1.json': 'c603d36352473eef1bdc70966fff972df2dd54092b5703c4be91cb19d6f53315',
    O / 'source-lead-requested-raw-context-v1.json': 'ad9bfee432bba63b28ce8ea3b9fcd0d08b581727572847b2d65aeb70b2691c9f',
    A / 'audit-data.json': '52034e0b91d3ca872cfdf7d6fabe93af424b7542ec5707f9691673f883bd859e',
    A / 'data-audit-receipt-v1.json': '0c91e7e3778605035463a94066b22d9a2c72dd5aeb8d6361e7b202f546ba908d',
    A / 'current-process-diagnostic-disposition-v2.json': '011cbc69c3b6e17958dee07f176d2cd0fd52833a17ede791e952e17c1d43faa5',
    A / 'origin-source-role-correction-v1.json': '7f962a02c8d9cfa8a405adb9a28be98f6a8ddbedc30f17a53ad58a92f81ea102',
    A / 'post-run-source-qualification-status-v1.json': 'bbb34825824ce4022a6a06ae699f9aff0fb3968b1bb2e0948ac6f73d95f66308',
    A / 'facts-v2.md': 'bd56dd46a66423fa9a271a64d7838607c2b09bd361aef757a71b623b4d56945a',
    A / 'facts.md': 'de3c7fe3d7bdaafdaef40d93a49998dd2b0953bd6a9611a854ee43ddef56ad71',
    P / 'postrun-diagnosis/confirmed-api-defect-afc-v1.json': 'f5899cd614d67b23aae63a2bd671928357bed085f400974d033cd46c5dc5ca2e',
    C / 'scheduling-transition/review-discopt-aliases-actual-40957509506.json': '44ec8e6548382466430e6bdee3f21e2e5ce5bce77e5940ff4f7f932a3c107ac2',
}
for p, h in expected.items():
    assert sha(p) == h, p
M, Q = O / 'root-metrics-prejudgment-v1.json', O / 'root-paired-limit-quality-v1.json'
RAW = A / 'data-audit-receipt-v1.json'
DISP = A / 'current-process-diagnostic-disposition-v2.json'
PEER = O / 'peer-metrics-review-v1.json'
m, q, raw, disp, peer = map(load, [M, Q, RAW, DISP, PEER])
assert m['ROOT_numerical_reconciliation'] == peer.get('status', peer.get('result')) == 'PASS'
assert raw['result'].startswith('PASS within the recorded ')
assert raw['source_qualification'] == 'WITHDRAWN_CURRENT_AFC_SOURCE_NOT_APPROVED'
assert raw['initial_mechanical_screen']['result'] == 'UNRESOLVED'
assert raw['initial_mechanical_screen']['sha256'] == sha(A / 'audit-data.json')
process = raw['current_process_disposition']
assert process['recorded_worker_JSON_after_watchdog_consistent'] and process['new_parabol_p_kill_is_real_process_risk'] and process['unknown_cause']
assert process['no_knownkill_or_prior_feature_control_or_unchanged_source_waiver']
assert m['candidate'] == raw['candidate'] == 'afc3234cb8615c9b0d3f06a936f331dda359a23e'
assert m['baseline'] == raw['baseline'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert m['actual_BASE_identity']['origin_run'] == 40616068911
assert m['actual_BASE_identity']['all1609_raw_objects_exact'] and m['actual_BASE_identity']['all1609_raw_lines_exact']
assert m['actual_BASE_identity']['CSV_field_comparisons'] == 16090
assert not m['new_wrong_classes'] and not m['new_error_classes']
assert m['original_cohort']['selector']['count'] == 147
assert len(q['all_rows']) == 999 and len(q['all_adverse_rows']) == 191
assert len(q['all_worse_incumbents']) == 39 and len(q['all_weaker_bounds']) == 161
assert len(q['all_better_incumbents']) == 9 and len(q['all_better_bounds']) == 39
assert len(q['incumbent_disappearances']) == 10 and len(q['finite_bound_disappearances']) == 11
assert len(q['finite_bound_appearances']) == 3 and not q['incumbent_appearances']
assert sum(e['in_original_cohort'] for e in q['all_adverse_rows']) == 20
assert len(m['uncapped_all_class_raw_walls']['all_increases_over5s']) == 20 and not m['uncapped_all_class_raw_walls']['strict_severe']
inputs = {str(p): h for p, h in expected.items()}
def add(path, h):
    assert path not in inputs or inputs[path] == h, path
    inputs[path] = h
def collect(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get('path'), str) and isinstance(obj.get('sha256'), str):
            add(obj['path'], obj['sha256'])
        for k, child in obj.items():
            if k in ['input_hashes', 'snapshot_hashes', 'inputs'] and isinstance(child, dict):
                for path, h in child.items():
                    if isinstance(path, str) and path.startswith('/') and isinstance(h, str) and len(h) == 64:
                        add(path, h)
            collect(child)
    elif isinstance(obj, list):
        for child in obj:
            collect(child)
# Source diagnosis is bound as a fixed receipt, not re-read as mutable worktree inputs.
for obj in [m, raw, disp, peer, load(O / 'metadata-preparation-v1.json'),
            load(O / 'author-quality-crosscheck-v1.json'), load(O / 'supporting-tables-receipt-v1.json'),
            load(O / 'source-lead-requested-raw-context-v1.json')]:
    collect(obj)
for name in ['prepare-actual-calculator-v1.py', 'calculate-root-metrics-v1.py', 'analyzer-source-cf8266b5.py',
             'metadata-preparation-v1.json', 'crosscheck-author-quality-v1.py', 'generate-supporting-tables-v1.py',
             'write-root-note-v1.py', 'seal-root-receipt-v1.py']:
    add(str(O / name), sha(O / name))
for path, h in inputs.items():
    assert sha(path) == h, path
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
I = O / 'root-evidence-index-v1.json'
index = {'kind': 'Immutable first-head Discopt aliases ROOT recorded-DATA history index', 'run_id': 40957509506,
         'candidate': m['candidate'], 'baseline': m['baseline'], 'created_utc': now,
         'input_hashes': dict(sorted(inputs.items())), 'roles': {
             'DATA': 'Unchanged rounded-CSV full147/outside/common and source-specific historical calibration; actual24 BASE object/byte-line/CSV identity; all1609 uncapped walls; independent Decimal999 quality, all adverse/improved/availability rows.',
             'source': 'Measured afc qualification is WITHDRAWN_CURRENT_AFC_SOURCE_NOT_APPROVED after confirmed forwarding API defect. Premeasurement approvals remain history. Saved DATA consistency PASS approves neither source nor recommendation.',
             'process': 'Initial52034 UNRESOLVED remains unchanged. Preferred current process011c and independent8631/final0c91 resolve saved consistency only; parabol_p risk/unknown cause remain. Old4c285 and explicit7f962 source-role correction are preserved.',
             'cohort': 'Original147 header exposure includes refusals. Static13 is never a performance selector or activation count. All1609 primary.',
             'references': 'Actual24 BASE40616068911 BASE874 only. OriginCAND10e73 is an earlier feature. Historical48 self404412 remains explicit profile-exception calibration; proper24 controls are descriptive. CachedBASE counts once; recovery adds0.',
         }, 'recommendation': None, 'current_source_approval': False, 'mutable_global_state_bound': False}
with I.open('x') as out:
    json.dump(index, out, indent=2); out.write('\n')
R = O / 'root-data-audit-receipt-v1.json'
receipt = {
    'kind': 'Independent first-head Discopt aliases ROOT recorded-DATA history receipt', 'run_id': 40957509506,
    'feature': 'discopt-binary-aliases', 'candidate': m['candidate'], 'baseline': m['baseline'],
    'candidate_option': m['candidate_option'], 'created_utc': now,
    'recorded_DATA_status': 'PASS within assigned saved scalar/reference/process/parser/provenance contract after explicit current process disposition',
    'assigned_ROOT_DATA_checks_complete': True, 'unresolved_recorded_consistency_findings': [],
    'current_source_qualification': raw['source_qualification'], 'current_afc_recommendation': None,
    'source_hold': {'confirmed_API_defect': ref(P / 'postrun-diagnosis/confirmed-api-defect-afc-v1.json'),
                    'withdrawal': ref(A / 'post-run-source-qualification-status-v1.json'),
                    'scope': 'Source lead/root confirmed public keyword-option forwarding bug; first afc source is not approved. One minimally corrected qualified-head repeat is separately authorized and owned by lead/coordinator. No measured-loss/SGM/kill/quality cause is established. No source/API approval, current afc performance recommendation or replacement-run release follows here.'},
    'retained_results_and_risks': [
        'One clear inside147 Ising reported completion at9.428seconds/3nodes, incumbent8579363/upper8579791; saved reference/tolerance classification, not an independently exact mathematical optimum.',
        'Full609→608 finishes, two outside147 borderline proof losses still solved in both baseline controls. All20 costs above5seconds remain; zero strictsevere does not erase large nuclear49/color_lab6b costs.',
        'All191 adverse and45 improved union rows remain. Ten incumbents and11finite bounds disappear; three bounds appear. All three mean gap measures worsen full/inside/outside.',
        'Current newparabol_p watchdog kill retains permitted worker JSON fields; unknown process risk remains, not waived by prior features or unchanged-source contexts.',
        'Historical48 noise exception, actual24fixedBASE, proper24control observations and originfeatureCAND are distinct; no independence, newnoise, unique cause or automatic prior-decision rescore.',
    ],
    'actual_BASE': m['actual_BASE_identity'], 'full': m['full'], 'original_cohort': m['original_cohort'],
    'historical48_reference': m['historical48_reference'], 'completed24_controls_descriptive': m['completed24_controls_descriptive'],
    'all_uncapped_walls': m['uncapped_all_class_raw_walls'],
    'paired_quality': {'summary': q['summary'], 'declared_cohort': q['declared_cohort'], 'outside_cohort': q['outside_cohort'],
                       'worse_incumbents': 39, 'weaker_bounds': 161, 'adverse_union': 191, 'adverse_overlap': 9,
                       'inside_adverse': 20, 'outside_adverse': 171, 'better_incumbents': 9, 'better_bounds': 39,
                       'improved_union': 45, 'improved_overlap': 3,
                       'incumbent_appearances': q['incumbent_appearances'], 'incumbent_disappearances': q['incumbent_disappearances'],
                       'finite_bound_appearances': q['finite_bound_appearances'], 'finite_bound_disappearances': q['finite_bound_disappearances']},
    'individual_process_resolution': {'initial_mechanical_screen': {**ref(A / 'audit-data.json'), 'status_retained': 'UNRESOLVED'},
                                    'preferred_current_disposition': ref(DISP), 'source_role_correction': ref(A / 'origin-source-role-correction-v1.json'),
                                    'current_case': disp['current_new_kill'], 'final_raw_process_resolution': process,
                                    'final_raw_DATA': ref(RAW)},
    'premeasurement_source_qualification_history': m['source_qualification'],
    'metrics': ref(M), 'quality': ref(Q), 'adverse_table': ref(O / 'root-adverse-quality-v1.md'),
    'improved_table': ref(O / 'root-improved-quality-v1.md'), 'availability_table': ref(O / 'root-quality-availability-v1.md'),
    'all147_and_both_controls_table': ref(O / 'root-original-cohort-rows-v1.md'),
    'supporting_tables': ref(O / 'supporting-tables-receipt-v1.json'), 'note': ref(O / 'root-metrics-note-v1.md'),
    'source_lead_requested_actual_context': ref(O / 'source-lead-requested-raw-context-v1.json'),
    'evidence_index': ref(I), 'independent_ROOT_numerical_consistency': ref(PEER),
    'author_quality_crosscheck': ref(O / 'author-quality-crosscheck-v1.json'), 'full_raw_recorded_DATA': ref(RAW),
    'recommendation': None, 'final_current_feature_judgment_deferred_to_qualified_replacement_DATA': True,
    'source_default_tag_cache_freeze_merge_release_or_operator_action_here': False,
    'actions': 'Separate local audit artifacts only. No source/proof/census/tests/solves/probes/variants, remote, report/ready/default/tag/cache/freeze/merge/runtime action, automatic rescore, new baseline/control obligation or added DATA/prose/source wait gate.',
}
with R.open('x') as out:
    json.dump(receipt, out, indent=2); out.write('\n')
print(json.dumps({'index': ref(I), 'receipt': ref(R), 'verified_inputs': len(inputs)}, indent=2))
