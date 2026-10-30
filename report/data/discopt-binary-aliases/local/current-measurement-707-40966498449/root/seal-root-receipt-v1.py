from pathlib import Path
import datetime
import hashlib
import json

O = Path(__file__).parent
P = O.parent
A = P / 'revision-707e3597/decision-investigation/40966498449/author-audit'
C = Path('/home/sgusev/work/minlp-campaign')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
ref = lambda p: {'path': str(p), 'sha256': sha(p)}
expected = {
    O / 'root-metrics-prejudgment-v1.json': '2816319f44d11aae400ad0c10707b94c560c9b060d4c62816043ad1ffe214358',
    O / 'root-paired-limit-quality-v1.json': '8280645d2d5efa04c802620da375f83baf50f29252bcc754b40247160b371ece',
    O / 'peer-metrics-review-v1.json': '6505f39c8a0a2c9d50df57468962e0bcb6a6a1ddfa7d2072ad9f23f3dce46df7',
    O / 'root-metrics-note-v1.md': '3ef428c28d1c0de7ff164ce40cc26cc948cdd086af3b92fa9dc1c55cd8d1335b',
    O / 'root-adverse-quality-v1.md': '869e00a7f58ca22b188526fa43d46ee4e1d42abde65d3f68db7948b6c4284a3c',
    O / 'root-improved-quality-v1.md': '6ea32fbc8ac1b66fa7030ac949b3810e2b4e586eb5465e943128ead92a100275',
    O / 'root-quality-availability-v1.md': '27f3a848ba8668369d76635399ad898cd5ea66a1d4b8059991ce17fb0c62e0f3',
    O / 'root-original-cohort-rows-v1.md': '959759350ef59e093c254e6fb094f021e1f5c7e4c74ae7af282bcf1a3b1379d8',
    O / 'supporting-tables-receipt-v1.json': 'd34883434c6a806434f2557dc44cbcf652722a9bdd9dcc6c4d7491a9e64d9bd2',
    O / 'author-quality-crosscheck-v1.json': '4a493a10e0188c19938b771e6cdfb08de0906da276d05049a97803e8e58fe513',
    O / 'current-loss-and-afc-control-context-v1.json': 'c2fc33a1944cab3637774002e596a59b72dc461e43736f7e6d5fcdcfb9dd0fca',
    A / 'audit-data.json': 'f3a7f35040fe42b64447f9b3e28687196e6f8bcd336bb89d72aedc750dc7fceb',
    A / 'data-audit-receipt-v1.json': 'c96d0c71081cecd8535292a97dba1a9a14cbb533e1c73d9788ab54ab7eea65ec',
    A / 'current-process-diagnostic-disposition-v1.json': '0c2412835582c4405ab7c8a4413db44a29851bed26b8c94301a8ab13e36a6027',
    C / 'scheduling-transition/review-discopt-aliases-707-actual-40966498449.json': '0c40b385472cffb9b769c5c5c1088f5e90d56935c02e655cc89931b95d159acb',
}
for p, h in expected.items():
    assert sha(p) == h, p
M, Q = O / 'root-metrics-prejudgment-v1.json', O / 'root-paired-limit-quality-v1.json'
RAW, DISP = A / 'data-audit-receipt-v1.json', A / 'current-process-diagnostic-disposition-v1.json'
PEER = O / 'peer-metrics-review-v1.json'
m, q, raw, disp, peer = map(load, [M, Q, RAW, DISP, PEER])
assert m['ROOT_numerical_reconciliation'] == peer.get('status', peer.get('result')) == 'PASS'
assert raw['result'].startswith('PASS within saved ')
assert raw['initial_mechanical_screen']['result'] == 'UNRESOLVED'
assert raw['initial_mechanical_screen']['sha256'] == sha(A / 'audit-data.json')
process = raw['current_process_disposition']
assert process['parabol_null_fields_no_worker_markers_and_current_domain_advisory_reviewed']
assert process['unknown_cause_real_process_risk_retained'] and process['no_afc_populated_JSON_frame_or_prior_kill_control_waiver_imported']
assert m['candidate'] == raw['candidate'] == m['source_qualification']['candidate'] == '707e35972e940c53ed439eb907aa02fabc95d846'
assert m['baseline'] == raw['baseline'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert m['actual_BASE_identity']['origin_run'] == 40616068911
assert m['actual_BASE_identity']['all1609_raw_objects_exact'] and m['actual_BASE_identity']['all1609_raw_lines_exact']
assert m['actual_BASE_identity']['CSV_field_comparisons'] == 16090
assert not m['new_wrong_classes'] and not m['new_error_classes']
assert m['original_cohort']['selector']['count'] == 147
assert len(q['all_rows']) == 999 and len(q['all_adverse_rows']) == 188
assert len(q['all_worse_incumbents']) == 36 and len(q['all_weaker_bounds']) == 162
assert len(q['all_better_incumbents']) == 8 and len(q['all_better_bounds']) == 36
bad = {e['instance'] for e in q['all_adverse_rows']}
good = {e['instance'] for e in q['all_better_incumbents'] + q['all_better_bounds']}
assert len(good) == 41 and sum(e['in_original_cohort'] for e in q['all_adverse_rows']) == 19
assert len(q['incumbent_disappearances']) == 10 and len(q['finite_bound_disappearances']) == 8
assert q['finite_bound_appearances'] == ['rsyn0810m04m'] and not q['incumbent_appearances']
assert len(m['uncapped_all_class_raw_walls']['all_increases_over5s']) == 21 and not m['uncapped_all_class_raw_walls']['strict_severe']
assert all(not e['in_original_cohort'] for e in m['uncapped_all_class_raw_walls']['all_increases_over5s'])
assert next(e for e in m['finished_flips'] if e['instance'] == 'tspn08')['borderline'] is False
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
for obj in [m, raw, disp, peer, load(O / 'metadata-preparation-v1.json'),
            load(O / 'author-quality-crosscheck-v1.json'), load(O / 'supporting-tables-receipt-v1.json'),
            load(O / 'current-loss-and-afc-control-context-v1.json')]:
    collect(obj)
for name in ['prepare-actual-calculator-v1.py', 'calculate-root-metrics-v1.py', 'analyzer-source-cf8266b5.py',
             'metadata-preparation-v1.json', 'crosscheck-author-quality-v1.py', 'generate-supporting-tables-v1.py',
             'write-root-note-v1.py', 'seal-root-receipt-v1.py']:
    add(str(O / name), sha(O / name))
for path, h in inputs.items():
    assert sha(path) == h, path
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
I = O / 'root-evidence-index-v1.json'
index = {'kind': 'Immutable current707 Discopt aliases ROOT predecision DATA index', 'run_id': 40966498449,
         'candidate': m['candidate'], 'baseline': m['baseline'], 'created_utc': now,
         'input_hashes': dict(sorted(inputs.items())), 'roles': {
             'DATA': 'Current707 rounded-CSV full147/outside/common and historical calibration, actual24 BASE object/byte-line/CSV identity, all1609 uncapped walls and independent Decimal999 quality with all adverse/improved/availability sets.',
             'source': 'Current707 qualification is the distinct accepted321c/9379/fc859/99tests/renewedOFF/nativeactivation metadata. Afc source withdrawal and measurements remain historical; no cure, unique cause or current outcome is imported.',
             'process': 'Initialf3a7 UNRESOLVED preserved. Current0c241/de7992/finalc96d/3adf resolve saved consistency only. Currentparabol hasNULL final fields/newdomain advisory/seven tails; afc populatedJSON frame is not a waiver or explanation.',
             'cohort': 'Original147 header exposure includes every refusal. Static13 is not a performance selector or activation count; full1609 primary.',
             'references': 'Actual24 BASE40616068911 BASE874 only; originCAND10e73 is a feature. Historical48self404412 explicit exception and proper24controls stay separate. RepeatedBASE once, recovery0, no independence/newnoise/automatic rescore.',
         }, 'recommendation': None, 'mutable_global_state_bound': False}
with I.open('x') as out:
    json.dump(index, out, indent=2); out.write('\n')
R = O / 'root-data-audit-receipt-v1.json'
receipt = {
    'kind': 'Independent current707 Discopt aliases ROOT predecision recorded-DATA receipt', 'run_id': 40966498449,
    'feature': 'discopt-binary-aliases', 'candidate': m['candidate'], 'baseline': m['baseline'],
    'candidate_option': m['candidate_option'], 'created_utc': now,
    'recorded_DATA_status': 'PASS within assigned saved scalar/reference/process/parser/provenance contract after explicit current process disposition; current unknown risk retained',
    'assigned_ROOT_DATA_checks_complete': True, 'unresolved_recorded_consistency_findings': [],
    'retained_results_and_risks': [
        'Clear original147 Ising reported completion9.578seconds/3nodes/inc8579363/upper8579791. Nonzero native gap/reference-tolerance classification, not an independently exact mathematical optimum.',
        'Full609→607 finishes, three outside147 losses. tspn08 isCLEAR at BASE53.7895→60.4025seconds; cvx/squfl areborderline. Both proper24controls stillsolveallthree, no causal or waiver inference.',
        'All21 costs above5seconds areoutside147; zero strictsevere does not erase costs. All188 adverse/41improved union rows and19availability events remain. All three gap measures worsen ineachpartition.',
        'Ten incumbents/eight finite bounds disappear; one rsyn bound appears. These currentlists differ fromafc and remainexplicit withreferences/scalars/gaps/process context.',
        'Currentparabol kill hasNULL status/scalars/nodes/workerfields and a newretained domain-warning tail, unlikeafc populatedJSON. Seven currenttails, unknownprocessrisk and initialUNRESOLVED remain without priorwaiver.',
    ],
    'actual_BASE': m['actual_BASE_identity'], 'full': m['full'], 'original_cohort': m['original_cohort'],
    'historical48_reference': m['historical48_reference'], 'completed24_controls_descriptive': m['completed24_controls_descriptive'],
    'all_uncapped_walls': m['uncapped_all_class_raw_walls'],
    'paired_quality': {'summary': q['summary'], 'declared_cohort': q['declared_cohort'], 'outside_cohort': q['outside_cohort'],
                       'worse_incumbents': 36, 'weaker_bounds': 162, 'adverse_union': 188, 'adverse_overlap': 10,
                       'inside_adverse': 19, 'outside_adverse': 169, 'better_incumbents': 8, 'better_bounds': 36,
                       'improved_union': 41, 'improved_overlap': 3, 'mixed_direction_rows': sorted(bad & good),
                       'incumbent_appearances': q['incumbent_appearances'], 'incumbent_disappearances': q['incumbent_disappearances'],
                       'finite_bound_appearances': q['finite_bound_appearances'], 'finite_bound_disappearances': q['finite_bound_disappearances']},
    'individual_process_resolution': {'initial_mechanical_screen': {**ref(A / 'audit-data.json'), 'status_retained': 'UNRESOLVED'},
                                    'current_disposition': ref(DISP), 'current_process_resolution': process,
                                    'final_raw_DATA': ref(RAW)},
    'current_source_qualification_metadata': m['source_qualification'], 'source_revision_scope': m['source_revision_scope'],
    'afc_historical_predecessor': m['prior_afc_history'],
    'source_and_judgment_limits': 'Existing707 source qualifications are metadata, not a global bug-free or runtime-cure claim. Sourcelead owns bounded current defect/substantial-opportunity assessment. Adjudicator obtains independent narrow and root review before final acceptance/publication. No recommendation or source/default/release action follows from DATA alone.',
    'metrics': ref(M), 'quality': ref(Q), 'adverse_table': ref(O / 'root-adverse-quality-v1.md'),
    'improved_table': ref(O / 'root-improved-quality-v1.md'), 'availability_table': ref(O / 'root-quality-availability-v1.md'),
    'all147_and_both_controls_table': ref(O / 'root-original-cohort-rows-v1.md'),
    'supporting_tables': ref(O / 'supporting-tables-receipt-v1.json'), 'note': ref(O / 'root-metrics-note-v1.md'),
    'current_loss_control_and_afc_context': ref(O / 'current-loss-and-afc-control-context-v1.json'),
    'evidence_index': ref(I), 'independent_ROOT_numerical_consistency': ref(PEER),
    'author_quality_crosscheck': ref(O / 'author-quality-crosscheck-v1.json'), 'full_raw_recorded_DATA': ref(RAW),
    'recommendation': None, 'final_judgment_owner': '/root/campaign_adjudication',
    'source_default_tag_cache_freeze_merge_release_or_operator_action_here': False,
    'actions': 'Separate local audit artifacts only. No source/proof/census/tests/solves/probes/variants, remote, report/ready/default/tag/cache/freeze/merge/runtime action, new baseline/control/noise obligation, automatic rescore or added DATA/prose/source-assessment wait gate.',
}
with R.open('x') as out:
    json.dump(receipt, out, indent=2); out.write('\n')
print(json.dumps({'index': ref(I), 'receipt': ref(R), 'verified_inputs': len(inputs)}, indent=2))
