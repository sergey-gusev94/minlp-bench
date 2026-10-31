from pathlib import Path
import datetime
import hashlib
import json

O = Path(__file__).parent
P = O.parent.parent
V = P / 'revision-707e3597'
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
S = O / 'snapshots'
S.mkdir(exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
H = '707e35972e940c53ed439eb907aa02fabc95d846'
B = '8740242d1688072bd9b444cc106a5b2370ccad86'
HAR = '255831890a6a446257916e8f9e2df039976a9456'
REF = P / 'independent-root-metrics-40957509506/preparation/root-metadata-calibration-v1.json'
assert sha(REF) == 'ac3b219d03e96318eef55f6b094d13dfe300fa59195f40b23828a38f0e2b263d'
old = load(REF)
assert old['baseline'] == B and old['original_cohort']['count'] == 147
inputs = {str(REF): sha(REF)}
roles = {}
def snapshot(role, path, expected=None):
    p = Path(path)
    h = sha(p)
    if expected is not None:
        assert h == expected, role
    dest = S / (role + p.suffix)
    with dest.open('xb') as out:
        out.write(p.read_bytes())
    assert sha(dest) == h
    inputs[str(p)] = h
    inputs[str(dest)] = h
    roles[role] = {'path': str(dest), 'sha256': h, 'original_path': str(p)}
    return dest

qpath = snapshot('current707-qualified-handoff', V / 'qualified-handoff.json',
                 '321c8975fcb96c2cf45a7b84eb9d0b4d86a3489f5fc901b8e4bfd273e370e9f0')
q = load(qpath)
assert q['candidate'] == H and q['baseline'] == B and q['sole_candidate_options'] == 'DISCOPT_BINARY_ALIASES=1'
assert q['tests']['passed'] == 99 and len(q['independent_whole_current_source_approvals']) == 2
assert q['pull_request_number'] == 24 and q['pull_request_draft'] is True and q['default_enabled'] is False
submission = snapshot('accepted-current707-submission', V / 'execution/accepted-submission-receipt.json',
                      'e259e20c9c2c287e5bd3e1255dbdd3115bc3b176d0111a57fd5a49f430eb6c71')
validation = snapshot('saved-current707-pre-dispatch-validation', V / 'execution/pre-dispatch-validation.json',
                      '2c58dfbf624afba56d456051051ae1e25bc465d3bbccda7e9e5f30df74ca33aa')
status = snapshot('saved-current707-first-workflow-observation', V / 'execution/actual-status-first.json',
                  '1c413bd6b6a5fbccaf6f68d87f8ca649a0aac74bde9f27cc5f335c04f457c03d')
su, va, st = map(load, [submission, validation, status])
assert su['candidate'] == va['candidate'] == H and su['baseline'] == va['baseline'] == B
assert su['run_id'] == st['actual']['databaseId'] == 40966498449 and su['harness'] == va['harness'] == st['actual']['headSha'] == HAR
settings = su['settings']
assert settings == {'solver': 'discopt', 'candidate': 'feat/binary-aliases', 'base': 'baseline',
                    'set': 'full', 'time_limit': '60', 'workers': '24', 'cpus': '', 'base_opts': '',
                    'cand_opts': 'DISCOPT_BINARY_ALIASES=1', 'fresh_base': 'false'}
D = W / ('report/data/discopt-binary-aliases/declaration/' + H)
dp = snapshot('current707-declaration-ready', D / 'ready.json')
dr = load(dp)
assert dr['commit'] == H and dr['baseline'] == B and dr['cand_opts'] == 'DISCOPT_BINARY_ALIASES=1'
snapshot('current707-declaration-handoff', D / 'qualified-handoff.json', sha(qpath))
snapshot('current707-published-body', q['published_body']['path'], q['published_body']['sha256'])
body = snapshot('current707-declaration-body', D / 'pr-body.md')
assert body.read_bytes().rstrip(b'\n') == Path(roles['current707-published-body']['path']).read_bytes().rstrip(b'\n')
for i, review in enumerate(q['independent_whole_current_source_approvals'], 1):
    snapshot(f'current707-whole-review-{i}', review['path'], review['sha256'])
snapshot('current707-native-activation', q['exact_options_native_activation']['path'], q['exact_options_native_activation']['sha256'])
snapshot('current707-renewed-OFF', q['renewed_disabled_equivalence']['receipt']['path'], q['renewed_disabled_equivalence']['receipt']['sha256'])
snapshot('current707-99tests-log', q['tests']['log']['path'], q['tests']['log']['sha256'])
namespath = snapshot('unchanged-original147', q['cohorts']['names']['path'], q['cohorts']['names']['sha256'])
names = namespath.read_text().splitlines()
assert names == old['original_cohort']['names'] and len(names) == len(set(names)) == 147
assert sha(namespath) == '68a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc'
snapshot('current707-declaration-original147', D / 'affected.txt', sha(namespath))
snapshot('source-admission13-existing-evidence', q['cohorts']['source_admission_evidence']['path'], q['cohorts']['source_admission_evidence']['sha256'])
snapshot('afc-confirmed-API-defect-and-repeat-authority', q['fixed_source_issue']['path'], q['fixed_source_issue']['sha256'])
prior_root = P / 'independent-root-metrics-40957509506/root-data-audit-receipt-v1.json'
snapshot('afc-historical-ROOT-DATA', prior_root, 'dad0b138d5961fc40c829ca1ce7f7bee1bb12361a324acc4db1727a5edb10144')
snapshot('afc-historical-metrics', P / 'independent-root-metrics-40957509506/root-metrics-prejudgment-v1.json',
         '57fb14112d1058b517dbbc6aa9d76f77439a33a1f63703ea31fb1eec5890d016')
snapshot('afc-historical-quality', P / 'independent-root-metrics-40957509506/root-paired-limit-quality-v1.json',
         '28d7fe3053463e4cc96645c7c4553a377f1e710f0becda86728ef20edb1a914b')
inputs[str(Path(__file__))] = sha(__file__)
packet = {
    'kind': 'Immutable ROOT metadata for the one qualified707 Discopt aliases bugfix repeat',
    'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'run_id': 40966498449,
    'feature': 'discopt-binary-aliases', 'candidate': H, 'baseline': B, 'candidate_option': 'DISCOPT_BINARY_ALIASES=1',
    'status': 'PREPARED_METADATA_ONLY_NO_NEW_CANDIDATE_OUTCOMES_READ',
    'input_hashes': dict(sorted(inputs.items())), 'role_snapshots': roles,
    'requested_execution_profile': {**old['requested_execution_profile'], 'candidate': H, 'baseline': B,
                                    'candidate_options': {'DISCOPT_BINARY_ALIASES': '1'}},
    'original_cohort': {**old['original_cohort'], 'current_versioned_declaration': str(D / 'affected.txt'),
                        'scope': 'Exact predeclared147 necessary-header exposure with all refusals. No new source census or outcome selection. Full1609 remains primary.'},
    'source_admission_diagnostic': {'count': 13, 'existing_evidence': roles['source-admission13-existing-evidence'],
                                  'qualified_current_rebind_basis': q['cohorts']['proof'],
                                  'scope': 'Existing clock-disabled diagnostic through declared unchanged source-preparation prefix, not a rerun at new helper, performance cohort or runtime activation count.'},
    'reference_calibration_reuse': {'path': str(REF), 'sha256': sha(REF),
                                  'only_reused_fields': ['original_cohort membership', 'historical_noise', 'expected_actual_BASE', 'completed24_controls_descriptive', 'baseline_observation_roles'],
                                  'excluded_fields': ['afc candidate qualification', 'afc recommendation', 'afc measured performance/quality/process outcomes as new707 facts'],
                                  'scope': 'Reference-source identities, original147 membership and calibration are unchanged. Reuse them honestly; no new reference measurement or profile bridge.'},
    'historical_noise': old['historical_noise'], 'expected_actual_BASE': old['expected_actual_BASE'],
    'completed24_controls_descriptive': old['completed24_controls_descriptive'],
    'baseline_observation_roles': old['baseline_observation_roles'],
    'source_qualification': {'candidate': H, 'baseline': B, 'qualified_handoff': roles['current707-qualified-handoff'],
                             'whole_reviews': [roles['current707-whole-review-1'], roles['current707-whole-review-2']],
                             'frozen_body': roles['current707-declaration-body'],
                             'author_qualification': {'tests': q['tests']['passed'], 'native_activation': roles['current707-native-activation'], 'renewed_OFF': roles['current707-renewed-OFF']},
                             'scope': 'Only exact707 current accepted metadata and its own original-call/private-result/fingerprint/publication/fallback contract. Existing reviews/qualification reused, not re-proved or tested here. API repair qualification is not a measured cure, speed or global bug-free claim.'},
    'source_revision_scope': q['revision_scope'],
    'afc_historical_predecessor': {'candidate': 'afc3234cb8615c9b0d3f06a936f331dda359a23e', 'run_id': 40957509506,
                                  'ROOT': roles['afc-historical-ROOT-DATA'], 'M': roles['afc-historical-metrics'], 'Q': roles['afc-historical-quality'],
                                  'qualification': 'Withdrawn for confirmed API bug; no currentafc recommendation.',
                                  'scope': 'All original afc metrics, costs, positive/adverse/availability and process risks remain immutable history. They are not707 outcomes or a causal benchmark delta; no inherited parabol or harmlessness waiver.'},
    'saved_dispatch_context': {'accepted_submission': roles['accepted-current707-submission'],
                                'pre_dispatch_validation': roles['saved-current707-pre-dispatch-validation'],
                                'first_workflow_observation': roles['saved-current707-first-workflow-observation'],
                                'scope': 'Saved accepted-ID/source/profile/RUNNING observation only, not a live query, new candidate output, actual DATA or source/default/performance release judgment. DraftPR is authorized metadata, not another gate.'},
    'expected_actual_files': str(W / 'report/data/discopt-binary-aliases/40966498449'),
    'expected_ROOT_metrics_directory': str(O.parent), 'actual_candidate_outputs_read': False,
    'actual_DATA_status': None, 'recommendation': None, 'new_gate': False,
    'future_DATA_contract': 'On preservation independently verify exact707/874/payload/profile/host/recipe/source, full3218 unique1609/arm and all1609 BASE objects/original byte-lines/16090CSV strings against40616068911. Compute allfull/original147/outside/common metrics, all uncapped costs/losses/severe and paired-limit quality/availability/improved/adverse sets; new current process diagnostics reviewed individually. Independent numerical/raw peers and distinct current recommendation follow complete DATA.',
    'actions': 'Separate local metadata only. No pending707 results, live polling, source proof/census/tests/solves/probes/variants, remote, report/ready/default/tag/cache/freeze/merge/runtime/scheduling action, new baseline/control obligation, old42 reopening or currentafc rescore.',
}
out = O / 'root-metadata-calibration-v1.json'
with out.open('x') as f:
    json.dump(packet, f, indent=2); f.write('\n')
for p, h in inputs.items():
    assert sha(p) == h, p
print(json.dumps({'path': str(out), 'sha256': sha(out), 'inputs': len(inputs),
                  'historical147': {k: packet['historical_noise']['original147_metrics'][k] for k in ['finished', 'sgm_ratio', 'both_finished_sgm_ratio']},
                  'candidate_outputs_read': False, 'source': H}, indent=2))
