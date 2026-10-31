from pathlib import Path
import collections
import csv
import gzip
import hashlib
import io
import json
import math
import re
import subprocess
import zipfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
I = B / 'discopt-telemetry-intake-20261031'
P = B / 'discopt-affine-telemetry-diagnostic-20261031'
O = I / 'results-review'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
G = Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-5e66d9c3')
HEAD = '7c02bbc8db330f7eef27be26d1af2ac166aee2c2'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
checks = []
inputs = {}


def raw(path):
    value = path.read_bytes()
    inputs[str(path)] = {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
    return value


def obj(path):
    return json.loads(raw(path))


def ck(name, ok):
    checks.append({'check': name, 'pass': bool(ok)})
    if not ok:
        raise AssertionError(name)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def write(name, value):
    (O / name).write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


ck('RAW seal expected bytes', digest(raw(I / 'RAW-SEAL.json')) == '90c5550be837ec64d89c97f06f94e3d62e39c6b443b969914fe06f97d7e5c36f')
seal = obj(I / 'RAW-SEAL.json')
ck('RAW manifest expected binding', digest(raw(I / 'RAW-MANIFEST.json')) == seal['manifest_sha256'] == '78f3ff68ddb8cb53c11b51ec22a0f11452e56692a7592af43babedda41c6647c')
for name, entry in obj(I / 'RAW-MANIFEST.json')['files'].items():
    ck('safe RAW name ' + name, not Path(name).is_absolute() and '..' not in Path(name).parts)
    data = raw(I / name)
    ck('RAW payload ' + name, len(data) == entry['bytes'] and digest(data) == entry['sha256'])
artifact_meta = obj(I / 'artifacts.json')['artifacts']
ck('one actual artifact', len(artifact_meta) == 1 and artifact_meta[0]['id'] == 13047133592)
archive_bytes = raw(I / 'benchmark-artifact.zip')
ck('original artifact digest', digest(archive_bytes) == '634ed9a6d49e9962fa932e2d06c2e80644733e3db603b6956647518b73af11f6' and 'sha256:' + digest(archive_bytes) == artifact_meta[0]['digest'])
zip_members = []
with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
    for entry in archive.infolist():
        if entry.is_dir():
            continue
        ck('safe artifact member ' + entry.filename, not Path(entry.filename).is_absolute() and '..' not in Path(entry.filename).parts)
        value = archive.read(entry)
        ck('extracted artifact bytes ' + entry.filename, value == raw(I / 'artifact' / entry.filename))
        zip_members.append({'path': entry.filename, 'bytes': len(value), 'sha256': digest(value)})
ck('exact five files', {x['path'] for x in zip_members} == {'run.json', 'results.jsonl', 'summary.json', 'instances.csv', 'report.md'})
workflow_members = []
with zipfile.ZipFile(io.BytesIO(raw(I / 'workflow-logs.zip'))) as archive:
    for entry in archive.infolist():
        if not entry.is_dir():
            value = archive.read(entry)
            workflow_members.append({'path': entry.filename, 'bytes': len(value), 'sha256': digest(value)})
ck('complete workflow-member index', workflow_members == obj(I / 'workflow-members.json'))
api = obj(I / 'run-metadata.json')
ck('actual run identity', api['id'] == 41214048098 and api['head_sha'] == HEAD and api['status'] == 'completed' and api['conclusion'] == 'success')
run = obj(I / 'artifact/run.json')
request = obj(P / 'dispatch-inputs.json')
ck('solver/harness/refs', run['solver'] == 'discopt' and run['bench_commit'] == HEAD and run['arms']['base']['sha'] == BASE and run['arms']['cand']['sha'] == CAND)
ck('actual profile', run['set'] == 'diag-discopt-affine-telemetry-20261031' and run['time_limit'] == 60 and run['workers'] == 24 and run['cpus'] is None and run['memory_mb'] == 16000 and run['shift'] == 1)
ck('options and no cache reuse', run['arms']['base']['opts'] == run['arms']['cand']['opts'] == {} and run['base_reused_from'] is None and run['results_recipe'] == '92664c4c92ce')
ck('requested exact ref/profile', request['ref'] == 't3/worker-record-diagnostics' and request['inputs']['candidate'] == CAND and request['inputs']['base'] == BASE and not request['inputs']['fresh_base'])
ck('one recorded accepted request', obj(P / 'dispatch-receipt.json')['POST_attempts'] == 1 and obj(P / 'dispatch-command.json')['returncode'] == 0 and raw(P / 'dispatch.stdout').startswith(b'HTTP/2.0 204 No Content'))
ck('pre-request journal', obj(P / 'SUBMITTING_ONCE.json')['reviewed_head'] == HEAD)

# Read immutable current source as data. No harness or worker import occurs.
source = {}
for name in ['bench.py', 'solvers/discopt_worker.py', '.github/workflows/bench.yml', 'sets/diag-discopt-affine-telemetry-20261031.txt']:
    value = subprocess.check_output(['git', '-C', str(G), 'show', HEAD + ':' + name])
    source[name] = value
    target = O / 'source' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(value)
    if name != 'bench.py' and name != '.github/workflows/bench.yml':
        ck('reviewed source snapshot ' + name, value == raw(P / 'source-final' / name))
ck('bench unchanged from canonical main', source['bench.py'] == raw(H / 'bench.py'))
ck('workflow unchanged from canonical main', source['.github/workflows/bench.yml'] == raw(H / '.github/workflows/bench.yml'))
names = [line.strip() for line in source['sets/diag-discopt-affine-telemetry-20261031.txt'].decode().splitlines() if line.strip() and not line.lstrip().startswith('#')]
full_names = {line.strip() for line in raw(H / 'sets/full.txt').decode().splitlines() if line.strip() and not line.lstrip().startswith('#')}
ck('frozen8 names in full1609', len(names) == len(set(names)) == 8 and len(full_names) == 1609 and set(names) <= full_names)
selection = obj(P / 'cohort-selection.json')
ck('selection names exact', names == [x['row']['instance'] for x in selection['selected']])
ck('unchanged source reviews reused', obj(P / 'review-a-final.json')['verdict'] == obj(P / 'review-b-final.json')['verdict'] == 'PASS')

# Reconstruct references from pinned bytes, independently of derived owner rows.
reference_path = R / 'report/data/discopt-onehot-transport-floor/41036228871/packet/intake/reference/instancedata.csv.gz'
reference_bytes = gzip.decompress(raw(reference_path))
pinned = dict(line.split()[::-1] for line in raw(H / 'data/minlplib.sha256').decode().splitlines() if line.strip())
ck('decompressed reference pinned', digest(reference_bytes) == pinned['instancedata.csv'])
references = {row['name']: row for row in csv.DictReader(io.StringIO(reference_bytes.decode()), delimiter=';')}
reference8 = {name: references[name] for name in names}

def finite(value):
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def allowance(value):
    return 1e-6 + 1e-4 * max(1, abs(value))


def classify(row, ref):
    status = row.get('status')
    killed = bool(row.get('killed'))
    if status == 'error' or (status is None and not killed):
        return 'error'
    sign = -1 if ref.get('objsense') == 'max' else 1
    primal, dual = finite(ref.get('primalbound')), finite(ref.get('dualbound'))
    objective, bound = finite(row.get('objective')), finite(row.get('bound'))
    try:
        reference_infeasible = sign * float(ref.get('dualbound')) == math.inf
    except (TypeError, ValueError):
        reference_infeasible = False
    wrong = (status == 'infeasible' and primal is not None) or (reference_infeasible and objective is not None)
    wrong = wrong or (primal is not None and bound is not None and sign * bound > sign * primal + allowance(primal))
    wrong = wrong or (dual is not None and objective is not None and sign * objective < sign * dual - allowance(dual))
    if status == 'optimal':
        wrong = wrong or (primal is not None and (objective is None or sign * objective > sign * primal + allowance(primal)))
    if wrong:
        return 'wrong'
    if status == 'optimal':
        return 'limit' if killed else 'unverified' if primal is None else 'solved'
    if status == 'infeasible':
        return 'limit' if killed else 'solved' if reference_infeasible else 'unverified'
    return 'limit'


rows = [json.loads(line) for line in raw(I / 'artifact/results.jsonl').decode().splitlines()]
ck('16 unique raw arms', len(rows) == len({(row['name'], row['arm']) for row in rows}) == 16)
ck('exact8 pairs', {(row['name'], row['arm']) for row in rows} == {(name, arm) for name in names for arm in ['base', 'cand']})
paired = {(row['name'], row['arm']): row for row in rows}
classes = {(row['name'], row['arm']): classify(row, references[row['name']]) for row in rows}
finished = {'solved', 'unverified'}
ordered = sorted(names)
counts = {kind: [sum(classes[name, arm] == kind for name in names) for arm in ['base', 'cand']] for kind in ['solved', 'unverified', 'limit', 'wrong', 'error']}
lost = [name for name in ordered if classes[name, 'base'] in finished and classes[name, 'cand'] not in finished]
gained = [name for name in ordered if classes[name, 'cand'] in finished and classes[name, 'base'] not in finished]
wrong_names = [name for name in ordered if 'wrong' in [classes[name, 'base'], classes[name, 'cand']]]
times = [[paired[name, arm]['wall'] if classes[name, arm] in finished else 60 for name in ordered] for arm in ['base', 'cand']]
means = [math.exp(sum(math.log1p(value) for value in arm) / len(arm)) - 1 for arm in times]

def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= allowance(b):
        return 0.0
    if a * b < 0:
        return 1.0
    return abs(a - b) / max(abs(a), abs(b))


def relation(a, b):
    if a is None or b is None:
        return int(a is None) - int(b is None)
    return 1 if b < a - allowance(a) else -1 if b > a + allowance(a) else 0


limits = [name for name in ordered if classes[name, 'base'] == classes[name, 'cand'] == 'limit']
def norm(name, value):
    value = finite(value)
    return None if value is None else -value if references[name].get('objsense') == 'max' else value
objectives = {arm: {name: norm(name, paired[name, arm]['objective']) for name in limits} for arm in ['base', 'cand']}
bounds = {arm: {name: norm(name, paired[name, arm]['bound']) for name in limits} for arm in ['base', 'cand']}
ref_values = {name: norm(name, references[name].get('primalbound')) for name in limits}
known = [name for name in limits if ref_values[name] is not None]
def avg(values):
    return sum(values) / len(values) if values else None
def changes(values):
    visible = [relation(a, b) for a, b in values if a is not None or b is not None]
    return {'better': visible.count(1), 'worse': visible.count(-1), 'same': visible.count(0), 'missing': len(values) - len(visible)}
computed = {'names': len(names), 'wrong': wrong_names, 'gained': gained, 'lost': lost,
    'classes': counts, 'killed': [sum(bool(paired[name, arm]['killed']) for name in names) for arm in ['base', 'cand']],
    'sgm': means, 'limits': {'instances': len(limits), 'with_reference': len(known),
        'incumbents': [sum(objectives[arm][name] is not None for name in limits) for arm in ['base', 'cand']],
        'final_gap': [avg([gap(objectives[arm][name], bounds[arm][name]) for name in limits]) for arm in ['base', 'cand']],
        'primal_gap': [avg([gap(objectives[arm][name], ref_values[name]) for name in known]) for arm in ['base', 'cand']],
        'dual_gap': [avg([gap(bounds[arm][name], ref_values[name]) for name in known]) for arm in ['base', 'cand']],
        'incumbent_change': changes([(objectives['base'][name], objectives['cand'][name]) for name in limits]),
        'bound_change': changes([(None if bounds['base'][name] is None else -bounds['base'][name], None if bounds['cand'][name] is None else -bounds['cand'][name]) for name in limits])}}
def compare_tree(expected, actual, label):
    if isinstance(expected, dict):
        ck(label + ' fields', set(expected) == set(actual))
        for key in expected:
            compare_tree(expected[key], actual[key], label + '/' + key)
    elif isinstance(expected, list):
        ck(label + ' length', len(expected) == len(actual))
        for index, (a, b) in enumerate(zip(expected, actual)):
            compare_tree(a, b, label + '/' + str(index))
    elif isinstance(expected, float):
        ck(label, math.isclose(expected, actual, rel_tol=2e-13, abs_tol=2e-13))
    else:
        ck(label, expected == actual)
compare_tree(computed, obj(I / 'artifact/summary.json'), 'independent summary')

csv_rows = list(csv.DictReader(io.StringIO(raw(I / 'artifact/instances.csv').decode())))
ck('CSV8 cases ordered', [row['instance'] for row in csv_rows] == ordered)
for csv_row in csv_rows:
    name = csv_row['instance']
    for field, original in [('ref_primal', references[name].get('primalbound')), ('ref_dual', references[name].get('dualbound'))]:
        ck('CSV ref ' + name + '/' + field, csv_row[field] == (original or ''))
    for arm in ['base', 'cand']:
        row = paired[name, arm]
        values = {'class': classes[name, arm], 'status': row['status'], 'time': round(row['wall'], 2),
            'objective': row['objective'], 'bound': row['bound'], 'nodes': row['nodes'],
            'gap': round(gap(finite(row['objective']), finite(row['bound'])), 6) if classes[name, arm] == 'limit' else None}
        for field, value in values.items():
            ck('CSV cell ' + name + '/' + arm + '/' + field, csv_row[arm + '_' + field] == ('' if value is None else str(value)))
markdown = raw(I / 'artifact/report.md').decode()
for row in csv_rows:
    def display(value):
        return 'None' if value == '' else value
    expected = '| ' + ' | '.join([row['instance'], row['base_class'], row['cand_class'], row['base_time'], row['cand_time'], display(row['base_objective']), display(row['cand_objective'])]) + ' |'
    ck('complete Markdown case row ' + row['instance'], markdown.count(expected) == 1)
for kind, values in counts.items():
    ck('Markdown class ' + kind, f'| {kind} | {values[0]} | {values[1]} |' in markdown)
ck('Markdown primary time', f'{means[0]:.2f} s → {means[1]:.2f} s, ratio **{means[1] / means[0]:.3f}**' in markdown)

candidate_messages = {}
for name in names:
    row = paired[name, 'cand']
    ck('normal process ' + name, row['rc'] == 0 and row['killed'] is False)
    ck('candidate bound absent ' + name, row['bound'] is None and row['bound_valid'] is False and row['gap_certified'] is False)
    ck('no independent point vector ' + name, not any(key in row for key in ['x', 'point', 'points', 'primal_vector']))
    if row['status'] == 'error':
        ck('returned reason preserved ' + name, type(row['returned_error']) is str and row['returned_error'] == row['solver_stats']['source_refusal'] and len(row['returned_error']) < 2000)
        ck('exception fields distinct ' + name, not row.get('error') and not row.get('traceback'))
        candidate_messages[name] = row['returned_error']
    else:
        ck('feasible-only scope ' + name, row['status'] == 'feasible' and row['returned_error'] is None and row['algorithm_route'] == 'source-bound:numerical-affine-rows')
        ck('reported point/proof fields ' + name, row['solver_stats']['source_point_checked'] is True and row['solver_stats']['global_bound_qualified'] is False and row['solver_stats']['primal_scope'] == 'captured-original-domain' and row['solver_stats']['certificate_scope'] is None)
        candidate_messages[name] = 'reported feasible-only'
ck('reported tag census', dict(collections.Counter(candidate_messages.values())) == obj(I / 'ROOT-observations.json')['reported_message_census'])
ck('four available warning tails', sum('Warning' in row.get('output_tail', '') for row in rows if row['arm'] == 'cand') == 4)

protected = obj(B / 'preserved-worktree.json')['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for name, expected in protected.items():
    ck('protected ' + name, digest(raw(R / name)) == expected and name not in staged)
write('input-bindings-raw.json', inputs)
write('audit-result.json', {'status': 'PASS_COMPLETE_DIAGNOSTIC_RAW_DATA', 'checks': checks,
    'check_count': len(checks), 'input_paths_hashed': len(inputs), 'computed_summary': computed,
    'candidate_messages': candidate_messages, 'artifact_members': zip_members, 'workflow_members': workflow_members,
    'all16arms_and8pairs_checked': True, 'both_feature_holds_remain': True,
    'physical_runtime_or_independent_primal_or_causal_proof': False, 'actual_report_review_pending': True})
print(json.dumps({'status': 'PASS_COMPLETE_RAW_DATA', 'checks': len(checks), 'input_paths': len(inputs),
    'pairs': len(names), 'raw_arms': len(rows), 'reported_messages': dict(collections.Counter(candidate_messages.values()))}))
