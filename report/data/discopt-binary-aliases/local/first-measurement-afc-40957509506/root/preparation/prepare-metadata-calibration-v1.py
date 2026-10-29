from pathlib import Path
import datetime
import hashlib
import json
import sys

sys.dont_write_bytecode = True
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
P = C / 'no-port-followup-20261029/discopt-aliases'
O = Path(__file__).parent
S = O / 'snapshots'
S.mkdir(exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
B = '8740242d1688072bd9b444cc106a5b2370ccad86'
H = 'afc3234cb8615c9b0d3f06a936f331dda359a23e'
HAR = '255831890a6a446257916e8f9e2df039976a9456'
AP = P / 'decision-audit-preparation/40957509506/preparation-binding-v1.json'
IP = C / 'scheduling-transition/review-discopt-aliases-preparation-40957509506.json'
assert sha(AP) == '15857e102129153ebdabbb244ce1bed51f386edcbaa15dd1b947b72e560ce44e'
assert sha(IP) == '025d639a8e50a5924e0535c1594b5228261cffaad465a062327574d1a68c14ec'
a, identity = map(load, [AP, IP])
assert a['candidate'] == H and a['baseline'] == B and a['cand_opts'] == 'DISCOPT_BINARY_ALIASES=1'
roles = {}
inputs = {str(AP): sha(AP), str(IP): sha(IP)}
for role, desc in a['roles'].items():
    assert sha(desc['snapshot_path']) == desc['sha256'], role
    roles[role] = {'path': desc['snapshot_path'], 'sha256': desc['sha256'], 'original_path': desc['original_path']}
    inputs[desc['snapshot_path']] = desc['sha256']

def snapshot(role, path):
    p = Path(path)
    q = S / (role + p.suffix)
    if q.exists():
        assert q.read_bytes() == p.read_bytes()
    else:
        with q.open('xb') as out:
            out.write(p.read_bytes())
    h = sha(p)
    assert sha(q) == h
    inputs[str(p)] = h
    inputs[str(q)] = h
    roles[role] = {'path': str(q), 'sha256': h, 'original_path': str(p)}
    return q

snapshot('author-preparation', AP)
snapshot('identity-preparation', IP)
plan = snapshot('saved-root-single-run-plan', P / 'operator-single-run-plan-v1.json')
authority = load(plan)
assert authority['comparison']['base_commit'] == B
assert authority['comparison']['historical_noise_reference']['run_id'] == 40441271447
assert 'no additional controls or baseline runs' in authority['authority']['scope']
cohort = P / 'structural-cohort.txt'
assert sha(cohort) == '68a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc'
names = cohort.read_text().splitlines()
assert names == a['prospective_cohort']['names'] and len(names) == len(set(names)) == 147
snapshot('original-147-exposure', cohort)
declaration_cohort = Path(identity['feature_prospective_cohort']['path'])
assert declaration_cohort.read_bytes() == cohort.read_bytes()
snapshot('declaration-147-exposure', declaration_cohort)
analyzer = C / 'count-frontier/scip-corrected-ab5d7f0d/root-metrics-40909287519/analyzer-source-cf8266b5.py'
assert sha(analyzer) == 'cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c'
hp = snapshot('unchanged-analyzer-cf8266b5', analyzer)
ns = {'__name__': 'discopt_aliases_preparation'}
exec(compile(hp.read_bytes(), str(hp), 'exec'), ns)
NOISE = W / 'report/data/discopt-baseline/40441271447'
nrun, _, nrows = ns['read_run'](NOISE)
assert nrun['arms']['base']['sha'] == nrun['arms']['cand']['sha'] == B
assert nrun['arms']['base']['opts'] == nrun['arms']['cand']['opts'] == {} and nrun['base_reused_from'] is None
assert nrun['solver'] == 'discopt' and nrun['set'] == 'full' and nrun['time_limit'] == 60 and nrun['shift'] == 1
assert nrun['workers'] == 48 and nrun['cpus'] == list(range(48))
nb = {r['instance']: r for r in nrows}
assert len(nb) == 1609 and set(names) <= set(nb)
historical_full = ns['metrics'](nrows, 60)
historical_147 = ns['metrics']([nb[n] for n in names], 60)
for name in ['run.json', 'summary.json', 'instances.csv']:
    snapshot('historical-noise-' + name.replace('.', '-'), NOISE / name)
ORIGIN = W / 'report/data/discopt-count-frontier/40616068911'
origin = load(ORIGIN / 'run.json')
assert origin['arms']['base']['sha'] == B and origin['arms']['base']['opts'] == {} and origin['base_reused_from'] is None
assert origin['workers'] == 24 and origin['cpus'] is None and origin['bench_commit'] == HAR
assert origin['results_recipe'] == 'ef1da1dff85c' and origin['host'] == 'dantzig.ecn.purdue.edu'
expected_origin = {'run': origin['dir'], 'measured': origin['finished']}
assert expected_origin == identity['expected']['base_reused_from']
snapshot('actual24-BASE-origin-run', ORIGIN / 'run.json')
controls = {}
for slot, runid in [(1, 40644002760), (2, 40771856920)]:
    root = W / f'report/data/discopt-baseline-control-{slot}/{runid}'
    r, _, rows = ns['read_run'](root)
    assert r['arms']['base']['sha'] == r['arms']['cand']['sha'] == B
    assert r['arms']['base']['opts'] == r['arms']['cand']['opts'] == {} and r['base_reused_from'] == expected_origin
    assert all(r[k] == origin[k] for k in ['solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus', 'shift', 'bench_commit', 'results_recipe', 'host', 'platform'])
    by = {x['instance']: x for x in rows}
    assert set(by) == set(nb)
    for name in ['run.json', 'summary.json', 'instances.csv']:
        snapshot(f'completed-control{slot}-' + name.replace('.', '-'), root / name)
    controls[str(slot)] = {'run_id': runid, 'source_both_arms': B, 'full': ns['metrics'](rows, 60),
                          'original147': ns['metrics']([by[n] for n in names], 60),
                          'role': 'Completed empty-option 24-worker temporal control, descriptive only; not historical-noise replacement, an independent sample, cause, feature result or new control owed.'}
inputs[str(Path(__file__))] = sha(__file__)
packet = {
    'kind': 'Immutable ROOT metadata and source-specific historical calibration for one separate Discopt aliases follow-up',
    'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'run_id': 40957509506,
    'feature': 'discopt-binary-aliases', 'candidate': H, 'baseline': B, 'candidate_option': 'DISCOPT_BINARY_ALIASES=1',
    'status': 'PREPARED_METADATA_AND_EXISTING_REFERENCE_CALIBRATION_ONLY', 'input_hashes': dict(sorted(inputs.items())),
    'role_snapshots': roles, 'requested_execution_profile': a['expected_profile'],
    'original_cohort': {**a['prospective_cohort'], 'scope': 'Unchanged147 necessary-header exposure with all later refusals; full1609 primary. Thirteen clock-disabled admitted source plans are not a performance subset or activation count.'},
    'source_admission_diagnostic': a['source_admission_diagnostic'],
    'historical_noise': {'run_id': 40441271447, 'baseline_both_arms': B, 'metadata': nrun,
                        'full_metrics': historical_full, 'original147_metrics': historical_147,
                        'original147_rows': [nb[n] for n in names],
                        'profile_exception': 'Existing source-specific historical calibration:48 pinned workers/harness172/recipe c83b. Current comparison uses24 automatic workers/harness255/recipe ef1d. Historical noise is not matching-profile BASE or a refreshed reference; no new self/control is requested.'},
    'expected_actual_BASE': {'origin_run': 40616068911, 'reported_reused_from': expected_origin,
                             'origin_metadata': origin, 'origin_prepared_checks': identity['origin_prepared_checks'],
                             'role': 'Only the original40616068911 BASE arm is the fixed current comparison observation. Its candidate arm is a different feature and is not a baseline control or noise sample.',
                             'future_check': 'After preservation require exact source/options/harness/profile/host/recipe,3218 unique keys, all1609 actual BASE objects/original byte-lines and16090 BASE/reference CSV strings equal this origin. No actual Dalias DATA identity PASS is asserted now.'},
    'completed24_controls_descriptive': controls,
    'baseline_observation_roles': 'Current24 baseline observations are originBASE and the two completed controlCANDs; copied BASE counts once. Historical48 self arms and recovery transport40655812264 add no fresh24 observations. No independence, distribution, CI, unique cause, marginal cost or automatic rescore follows.',
    'source_qualification': {'qualified_handoff': roles['qualified_handoff'], 'author_preparation': roles['author-preparation'],
                             'scope': 'Reuse only exact afc/D874 accepted whole-code qualifications and its own private-model/original-publication/fallback contract. No native SCIP policy, new source proof/census/tests or activation conclusion is imported.'},
    'ready_and_body_roles': {'ready': a['ready_roles'], 'body_bytes': a['body_byte_roles'],
                              'predeclaration_head': 'The147 membership declaration records earlier source d3e95; the qualified finalafc head explicitly preserves the exact list. This is a metadata chronology, not a silent source-hash replacement.'},
    'expected_actual_files': str(W / 'report/data/discopt-binary-aliases/40957509506'),
    'expected_ROOT_metrics_directory': str(O.parent), 'actual_candidate_outputs_read': False,
    'actual_DATA_status': None, 'recommendation': None, 'new_gate': False,
    'future_DATA_scope': 'Independent all1609/original147/full/common and unchanged-calculator historical calibration, all uncapped costs/losses/severe, all paired-limit scalar/reference/direction/gap and availability/adverse changes. Separate complete raw and numerical peers. No source or process waiver from prior results.',
    'historical_campaign_scope': 'This is one new separate authorized follow-up. All completed selected42 decisions, baseline tags/cache, old terminal journals and stopped services remain unchanged; no additional baseline/control run is owed.',
    'actions': 'Separate local metadata/calibration artifacts only. No pending candidate results, live checks, polling, source proof/census/tests/solves, remote, source/report/ready/default/tag/cache/freeze/merge/scheduling action or new intake gate.',
}
out = O / 'root-metadata-calibration-v1.json'
with out.open('x') as f:
    json.dump(packet, f, indent=2); f.write('\n')
for p, h in inputs.items():
    assert sha(p) == h, p
print(json.dumps({'path': str(out), 'sha256': sha(out), 'input_hashes': len(inputs),
                  'historical147': {k: historical_147[k] for k in ['instances', 'counts', 'finished', 'sgm_ratio', 'both_finished', 'both_finished_sgm_ratio']},
                  'control147': {k: {z: v['original147'][z] for z in ['finished', 'sgm_ratio', 'both_finished_sgm_ratio']} for k, v in controls.items()}}, indent=2))
