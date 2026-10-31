from pathlib import Path
import collections
import csv
import datetime
import decimal
import gzip
import hashlib
import io
import json
import math
import re
import subprocess
import zipfile
from fractions import Fraction

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
I = B / 'discopt-affine-correction-run-identity-20261031'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []
inputs = {}


def read(path):
    raw = path.read_bytes()
    inputs[str(path)] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    return raw


def load(path):
    return json.loads(read(path))


def check(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})


def close(x, y):
    if isinstance(x, bool) or isinstance(y, bool):
        return x == y
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return math.isclose(x, y, rel_tol=2e-12, abs_tol=2e-12)
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(close(a, b) for a, b in zip(x, y))
    if isinstance(x, dict) and isinstance(y, dict):
        return set(x) == set(y) and all(close(x[k], y[k]) for k in x)
    return x == y


seal = load(P / 'SEAL.json')
check('exact delivered seal', inputs[str(P / 'SEAL.json')]['sha256'] == '5632a2e3cba3c405b037fe3f43684699859a875b314e3da49f2ccd27efc7e584')
for name, field in [('MANIFEST.json', 'manifest_sha256'), ('readiness.json', 'readiness_sha256'),
                    ('PAYLOAD-MANIFEST.json', 'payload_manifest_sha256'), ('INPUT-MANIFEST.json', 'input_manifest_sha256'),
                    ('proposal/application.json', 'application_sha256')]:
    check('sealed control ' + name, hashlib.sha256(read(P / name)).hexdigest() == seal[field])
manifest = load(P / 'MANIFEST.json')
for name, entry in manifest['files'].items():
    raw = read(P / name)
    check('private payload ' + name, len(raw) == entry['bytes'] and hashlib.sha256(raw).hexdigest() == entry['sha256'])
for name, entry in load(P / 'INPUT-MANIFEST.json')['files'].items():
    raw = read(P / 'inputs' / name)
    check('input payload ' + name, len(raw) == entry['bytes'] and hashlib.sha256(raw).hexdigest() == entry['sha256'])
binding = load(D / 'actual-input-binding.json')
check('exact actual report', hashlib.sha256(read(R / 'report/main.pdf')).hexdigest() == binding['actual_report_pdf_sha256'] == '422fe315dd23c3a77faf157b4de0b13e35f2cd0308193ae0d14e15f45f4e4f15')
check('875 source inputs', len(binding['source_inputs']) == 875)
for name, entry in binding['source_inputs'].items():
    check('actual source ' + name, hashlib.sha256(read(R / name)).hexdigest() == entry['sha256'])
for name in ['actual-input-binding.json', 'affected-pages.json', 'integration-checks.json', 'composed-application.json']:
    load(D / name)
HC = '255831890a6a446257916e8f9e2df039976a9456'
for name in ['bench.py', 'sets/full.txt', 'solvers/discopt_worker.py', '.github/workflows/bench.yml']:
    raw = subprocess.check_output(['git', '-C', str(H), 'show', HC + ':' + name])
    check('immutable harness ' + name, raw == read(P / 'inputs/harness' / name))
run = load(I / 'artifact/run.json')
check('candidate/base/harness', run['arms']['base']['sha'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
      and run['arms']['cand']['sha'] == 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c' and run['bench_commit'] == HC)
check('actual profile', [run[k] for k in ['solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus', 'shift']] == ['discopt', 'full', 60.0, 16000, 24, None, 1.0]
      and run['arms']['base']['opts'] == run['arms']['cand']['opts'] == {})
request = load(P / 'inputs/dispatch/dispatch-inputs.json')
check('no forced refresh requested', request['inputs']['fresh_base'] is False)
metadata = load(I / 'artifacts.json')['artifacts'][0]
artifact = read(I / 'benchmark-artifact.zip')
check('GitHub digest', 'sha256:' + hashlib.sha256(artifact).hexdigest() == metadata['digest'] == 'sha256:9bbdc465115b58ba6067c676b85c16ea20393ee8266269301f99cbc412cfd0e1')
zip_bindings = []
for archive_path in [I / 'benchmark-artifact.zip', I / 'workflow-logs.zip']:
    with zipfile.ZipFile(io.BytesIO(read(archive_path))) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            value = archive.read(info)
            zip_bindings.append({'archive': archive_path.name, 'member': info.filename, 'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()})
            if archive_path.name == 'benchmark-artifact.zip':
                check('ZIP original ' + info.filename, value == read(I / 'artifact' / info.filename))
names = sorted(line.strip() for line in read(P / 'inputs/harness/sets/full.txt').decode().splitlines() if line.strip() and not line.lstrip().startswith('#'))
check('1609 unique names', len(names) == len(set(names)) == 1609)
reference_bytes = gzip.decompress(read(P / 'inputs/cache-reference/reference/instancedata.csv.gz'))
checksum = dict(line.split()[::-1] for line in read(P / 'inputs/harness/data/minlplib.sha256').decode().splitlines())
check('frozen reference checksum', hashlib.sha256(reference_bytes).hexdigest() == checksum['instancedata.csv'])
reference = {row['name']: row for row in csv.DictReader(io.StringIO(reference_bytes.decode()), delimiter=';')}
raw = read(I / 'artifact/results.jsonl')
lines = raw.splitlines(keepends=True)
records = {}
line_info = {}
offset = 0
raw_bindings = load(P / 'raw-arm-bindings.json')
check('raw binding file', raw_bindings['file_sha256'] == hashlib.sha256(raw).hexdigest())
for number, line in enumerate(lines, 1):
    rec = json.loads(line)
    key = rec['name'], rec['arm']
    check('unique raw record ' + str(key), key not in records)
    records[key] = rec
    line_info[key] = {'line': number, 'offset': offset, 'bytes': len(line), 'sha256': hashlib.sha256(line).hexdigest()}
    check('all raw-line binding ' + str(number), raw_bindings['bindings'][number - 1] == dict(line_info[key], name=key[0], arm=key[1]))
    offset += len(line)
check('full pair product', set(records) == {(name, arm) for name in names for arm in ['base', 'cand']} and len(lines) == 3218)


def finite(value):
    try:
        x = float(value)
        return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def tolerance(value):
    return 0.000001 + 0.0001 * max(1.0, abs(value))


def classify(rec, ref):
    status = rec.get('status')
    killed = bool(rec.get('killed'))
    if status == 'error' or (status is None and not killed):
        return 'error'
    sense = -1 if ref.get('objsense') == 'max' else 1
    primal, dual = finite(ref.get('primalbound')), finite(ref.get('dualbound'))
    objective, bound = finite(rec.get('objective')), finite(rec.get('bound'))
    try:
        proven_infeasible = sense * float(ref.get('dualbound')) == math.inf
    except (TypeError, ValueError):
        proven_infeasible = False
    wrong = ((status == 'infeasible' and primal is not None) or
             (proven_infeasible and objective is not None) or
             (primal is not None and bound is not None and sense * bound > sense * primal + tolerance(primal)) or
             (dual is not None and objective is not None and sense * objective < sense * dual - tolerance(dual)))
    if wrong:
        return 'wrong'
    if status == 'optimal':
        if primal is None:
            return 'limit' if killed else 'unverified'
        if objective is None or sense * objective > sense * primal + tolerance(primal):
            return 'wrong'
        return 'limit' if killed else 'solved'
    if status == 'infeasible':
        return 'limit' if killed else ('solved' if proven_infeasible else 'unverified')
    return 'limit'


def gap(x, y):
    if x is None or y is None:
        return 1.0
    if abs(x - y) <= tolerance(y):
        return 0.0
    if x * y < 0:
        return 1.0
    return abs(x - y) / max(abs(x), abs(y))


def direction(x, y):
    if x is None or y is None:
        return (x is None) - (y is None)
    return 1 if y < x - tolerance(x) else -1 if y > x + tolerance(x) else 0


def minimize(name, value):
    x = finite(value)
    return None if x is None else (-x if reference[name]['objsense'] == 'max' else x)


def shifted(values):
    return math.expm1(sum(math.log1p(x) for x in values) / len(values)) if values else None


classes = {key: classify(rec, reference[key[0]]) for key, rec in records.items()}
finished = {'solved', 'unverified'}
lost = [name for name in names if classes[name, 'base'] in finished and classes[name, 'cand'] not in finished]
gained = [name for name in names if classes[name, 'cand'] in finished and classes[name, 'base'] not in finished]
both = [name for name in names if all(classes[name, arm] in finished for arm in ['base', 'cand'])]
neither = [name for name in names if all(classes[name, arm] not in finished for arm in ['base', 'cand'])]
both_limit = [name for name in names if all(classes[name, arm] == 'limit' for arm in ['base', 'cand'])]


def changes(pairs):
    counts = collections.Counter(direction(x, y) for x, y in pairs if x is not None or y is not None)
    return {'better': counts[1], 'worse': counts[-1], 'same': counts[0], 'missing': sum(x is None and y is None for x, y in pairs)}


def quality(population):
    obj = {arm: [minimize(n, records[n, arm].get('objective')) for n in population] for arm in ['base', 'cand']}
    bounds = {arm: [minimize(n, records[n, arm].get('bound')) for n in population] for arm in ['base', 'cand']}
    known = [n for n in population if finite(reference[n]['primalbound']) is not None]
    mean = lambda values: sum(values) / len(values) if values else None
    return {'instances': len(population), 'with_reference': len(known),
            'incumbents': [sum(x is not None for x in obj[a]) for a in ['base', 'cand']],
            'finite_bounds': [sum(x is not None for x in bounds[a]) for a in ['base', 'cand']],
            'final_gap': [mean([gap(x, y) for x, y in zip(obj[a], bounds[a])]) for a in ['base', 'cand']],
            'primal_gap': [mean([gap(minimize(n, records[n, a].get('objective')), minimize(n, reference[n]['primalbound'])) for n in known]) for a in ['base', 'cand']],
            'dual_gap': [mean([gap(minimize(n, records[n, a].get('bound')), minimize(n, reference[n]['primalbound'])) for n in known]) for a in ['base', 'cand']],
            'incumbent_change': changes(list(zip(obj['base'], obj['cand']))),
            'bound_change': changes([(None if x is None else -x, None if y is None else -y) for x, y in zip(bounds['base'], bounds['cand'])])}


summary = load(I / 'artifact/summary.json')
new_summary = {'names': len(names), 'wrong': [n for n in names if any(classes[n, a] == 'wrong' for a in ['base', 'cand'])],
               'gained': gained, 'lost': lost, 'classes': {c: [sum(classes[n, a] == c for n in names) for a in ['base', 'cand']] for c in ['solved', 'unverified', 'limit', 'wrong', 'error']},
               'killed': [sum(bool(records[n, a].get('killed')) for n in names) for a in ['base', 'cand']],
               'sgm': [shifted([records[n, a]['wall'] if classes[n, a] in finished else 60 for n in names]) for a in ['base', 'cand']]}
quality_limit = quality(both_limit)
new_summary['limits'] = {k: v for k, v in quality_limit.items() if k != 'finite_bounds'}
check('entire artifact summary', close(new_summary, summary))
metrics = load(P / 'metrics.json')
recomputed = {'both_finished': len(both), 'both_finished_sgm': [shifted([records[n, a]['wall'] for n in both]) for a in ['base', 'cand']],
              'all_raw_sgm': [shifted([records[n, a]['wall'] for n in names]) for a in ['base', 'cand']],
              'raw_wall_sum': [sum(records[n, a]['wall'] for n in names) for a in ['base', 'cand']],
              'raw_slowdown_gt2_cost_gt5': [n for n in names if records[n, 'cand']['wall'] > 2 * records[n, 'base']['wall'] and records[n, 'cand']['wall'] - records[n, 'base']['wall'] > 5],
              'borderline_losses': [n for n in lost if records[n, 'base']['wall'] > 55],
              'quality_all_pairs': quality(names), 'quality_neither_finished': quality(neither), 'quality_both_limit': quality_limit,
              'transitions': dict(collections.Counter(classes[n, 'base'] + ' -> ' + classes[n, 'cand'] for n in names)),
              'reference_senses': dict(collections.Counter(reference[n]['objsense'] for n in names)),
              'sgm_ratio': new_summary['sgm'][1] / new_summary['sgm'][0],
              'csv_rounded_sgm': [shifted([round(records[n, a]['wall'], 2) if classes[n, a] in finished else 60 for n in names]) for a in ['base', 'cand']],
              'local_naive_elapsed_s': (datetime.datetime.fromisoformat(run['finished']) - datetime.datetime.fromisoformat(run['started'])).total_seconds()}
for key, value in recomputed.items():
    check('complete metric ' + key, close(value, metrics[key]))
for arm in ['base', 'cand']:
    rs = [records[n, arm] for n in names]
    arm_metrics = {'status': dict(collections.Counter(str(r.get('status')) for r in rs)),
                   'rc': dict(collections.Counter(str(r.get('rc')) for r in rs)),
                   'key_counts': dict(collections.Counter(k for r in rs for k in r)),
                   'nonfinite': {k: sum(r.get(k) is not None and finite(r[k]) is None for r in rs) for k in ['objective', 'bound', 'nodes', 'wall']},
                   'nulls': {k: sum(r.get(k) is None for r in rs) for k in ['objective', 'bound', 'nodes']},
                   'warning_tails': sum('warning' in r.get('output_tail', '').lower() for r in rs),
                   'exceptions': sum(bool(r.get('error') or r.get('traceback')) for r in rs),
                   'unknown_returned_errors': sum(r.get('status') == 'error' and not (r.get('error') or r.get('traceback')) for r in rs),
                   'raw_wall_over_60': sum(r['wall'] > 60 for r in rs),
                   'raw_wall_range': [min(r['wall'] for r in rs), max(r['wall'] for r in rs)],
                   'load_time_sum': sum(r.get('load_time', 0) for r in rs), 'solver_time_sum': sum(r.get('solver_time', 0) for r in rs)}
    for key, value in arm_metrics.items():
        check('arm metric ' + arm + '/' + key, close(value, metrics['arms'][arm][key]))

original_csv = list(csv.DictReader(io.StringIO(read(I / 'artifact/instances.csv').decode())))
norm = {row['instance']: row for row in map(json.loads, read(P / 'paired-normalized.jsonl').decode().splitlines())}
norm_csv = list(csv.DictReader(io.StringIO(read(P / 'paired-normalized.csv').decode())))
check('ordered original CSV and normalized corpus', [r['instance'] for r in original_csv] == names == list(norm) == [r['instance'] for r in norm_csv])
classes_code = {'solved': 'S', 'unverified': 'U', 'limit': 'L', 'wrong': 'W', 'error': 'E'}
status_code = {'optimal': 'O', 'infeasible': 'I', 'time_limit': 'T', 'feasible': 'F', 'error': 'E', None: 'N'}
table = read(R / 'report/data/discopt-affine-correction-results-41205577690/tables/all-pairs.tex').decode().splitlines()
tex_rows = [row for row in table if ' & B:' in row or ' & C:' in row]
check('all3218 table rows', len(tex_rows) == 3218)


def display(value):
    if value is None or value == '':
        return '--'
    x = float(value)
    if math.isinf(x):
        return '$\\infty$' if x > 0 else '$-\\infty$'
    return format(x, '.7g')


expected_csv_rows = []
for index, name in enumerate(names):
    row = norm[name]
    ref = reference[name]
    expected = {'instance': name, 'ref_primal': ref.get('primalbound'), 'ref_dual': ref.get('dualbound')}
    for key, value in [('sense', ref['objsense']), ('reference_primal', ref['primalbound']), ('reference_dual', ref['dualbound']),
                       ('reference_primal_finite', finite(ref['primalbound']) is not None), ('reference_dual_finite', finite(ref['dualbound']) is not None),
                       ('loss', name in lost), ('gain', name in gained), ('both_finished', name in both), ('neither_finished', name in neither), ('both_limit', name in both_limit),
                       ('borderline_flip', name in recomputed['borderline_losses']), ('raw_slowdown_gt2_cost_gt5', name in recomputed['raw_slowdown_gt2_cost_gt5']),
                       ('adverse', True)]:
        check('normalized pair ' + name + '/' + key, row[key] == value)
    for arm in ['base', 'cand']:
        rec = records[name, arm]
        cls = classes[name, arm]
        for key in ['status', 'objective', 'bound', 'nodes', 'cpu', 'wall', 'rc', 'killed', 'load_time', 'solver_time', 'milp_concurrent_cross', 'discopt_version', 'output_tail']:
            if key in rec:
                check('normalized raw ' + name + '/' + arm + '/' + key, row.get(arm + '_' + key) == rec[key])
        extra = {'class': cls, 'time': round(rec['wall'], 2), 'time_csv': round(rec['wall'], 2),
                 'gap': round(gap(finite(rec.get('objective')), finite(rec.get('bound'))), 6) if cls == 'limit' else None,
                 'line': line_info[name, arm]['line'], 'line_sha256': line_info[name, arm]['sha256'],
                 'penalized_time': rec['wall'] if cls in finished else 60, 'imputed_cap': cls not in finished,
                 'final_gap_all': gap(minimize(name, rec.get('objective')), minimize(name, rec.get('bound'))),
                 'primal_gap': gap(minimize(name, rec.get('objective')), minimize(name, ref['primalbound'])),
                 'dual_gap_to_primal_reference': gap(minimize(name, rec.get('bound')), minimize(name, ref['primalbound'])),
                 'normalized_objective': minimize(name, rec.get('objective')), 'normalized_bound': minimize(name, rec.get('bound')),
                 'warning': 'warning' in rec.get('output_tail', '').lower(), 'time_limit_status': rec.get('status') == 'time_limit',
                 'wall_over_60': rec['wall'] > 60, 'known_unsupported': False,
                 'unsupported_reason_unknown': cls == 'error',
                 'error_cause': 'returned_error_reason_not_exported' if cls == 'error' else 'not_an_error'}
        for kind in ['objective', 'bound']:
            extra[kind + '_missing'] = rec.get(kind) is None
            extra[kind + '_nonfinite'] = rec.get(kind) is not None and finite(rec[kind]) is None
        for key, value in extra.items():
            check('normalized derived ' + name + '/' + arm + '/' + key, close(row[arm + '_' + key], value))
        for key in ['class', 'status', 'time', 'objective', 'bound', 'gap', 'nodes']:
            expected[arm + '_' + key] = extra[key] if key in extra else rec.get(key)
    for kind, value in [('incumbent_change', direction(minimize(name, records[name, 'base'].get('objective')), minimize(name, records[name, 'cand'].get('objective')))),
                        ('bound_change', direction(None if minimize(name, records[name, 'base'].get('bound')) is None else -minimize(name, records[name, 'base'].get('bound')),
                                                   None if minimize(name, records[name, 'cand'].get('bound')) is None else -minimize(name, records[name, 'cand'].get('bound'))))]:
        both_missing = all(records[name, a].get('objective' if kind == 'incumbent_change' else 'bound') is None for a in ['base', 'cand'])
        label = 'missing_both' if both_missing else {1: 'better', 0: 'same', -1: 'worse'}[value]
        check('normalized quality ' + name + '/' + kind, row[kind] == label)
    expected_strings = {k: '' if v is None else str(v) for k, v in expected.items()}
    check('all original CSV cells ' + name, original_csv[index] == expected_strings)
    check('all normalized CSV cells ' + name, norm_csv[index] == {k: '' if row.get(k) is None else str(row[k]) for k in norm_csv[index]})
    # Independently reconstruct exact two-row typesetting from raw data/reference cells.
    flags = ('L' if name in lost else '') + ('B' if name in recomputed['borderline_losses'] else '') + ('D' if name in recomputed['raw_slowdown_gt2_cost_gt5'] else '')
    label = '\\texttt{\\seqsplit{' + name.replace('_', '\\_') + '}}' + ('\\textsuperscript{' + flags + '}' if flags else '')
    for arm, lead in [('base', label), ('cand', ref['objsense'] + ': $p=' + display(ref['primalbound']) + ',\\ d=' + display(ref['dualbound']) + '$')]:
        rec = records[name, arm]
        cls = classes[name, arm]
        token = ('B' if arm == 'base' else 'C') + ':' + classes_code[cls] + '/' + status_code[rec.get('status')]
        if rec.get('killed'):
            token += 'K'
        if 'warning' in rec.get('output_tail', '').lower():
            token += '!'
        tail = '\\\\*' if arm == 'base' else '\\\\[1.5pt]'
        expected_tex = lead + ' & ' + token + ' & ' + format(round(rec['wall'], 2), '.2f') + ' & ' + display(rec.get('objective')) + ' & ' + display(rec.get('bound')) + ' & ' + display(round(gap(finite(rec.get('objective')), finite(rec.get('bound'))), 6) if cls == 'limit' else None) + ' & ' + display(rec.get('nodes')) + tail
        actual_tex = tex_rows[2 * index + (arm == 'cand')]
        check('all typeset case cells ' + name + '/' + arm, actual_tex == expected_tex)
    expected_csv_rows.append(expected)

for path, population in [('losses.jsonl', lost), ('adverse-all.jsonl', names), ('quality-exceptions.jsonl', [n for n in names if norm[n]['incumbent_change'] == 'worse' or norm[n]['bound_change'] == 'worse'])]:
    values = list(map(json.loads, read(P / path).decode().splitlines()))
    check('complete exception population ' + path, [r['instance'] for r in values] == population)
    for value in values:
        check('exact retained exception row ' + path + '/' + value['instance'], value == norm[value['instance']])

origin = P / 'inputs/cache-reference/origin40616068911'
origin_run = load(origin / 'run.json')
check('saved ownBASE origin metadata', origin_run['base_reused_from'] is None and origin_run['arms']['base']['sha'] == run['arms']['base']['sha']
      and all(origin_run[k] == run[k] for k in ['solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus', 'shift', 'results_recipe', 'host', 'platform', 'bench_commit'])
      and origin_run['finished'] == run['base_reused_from']['measured'])
origin_lines = gzip.decompress(read(origin / 'results.jsonl.gz')).splitlines(keepends=True)
base_lines = [line for line in lines if json.loads(line)['arm'] == 'base']
own_base = [line for line in origin_lines if json.loads(line)['arm'] == 'base']
check('all1609 exact ordered ownBASE raw lines', base_lines == own_base and len(base_lines) == 1609)
check('origin data bound by supplied prior intake', hashlib.sha256(gzip.decompress(read(origin / 'results.jsonl.gz'))).hexdigest() == 'cd179d25056b2ce18cc1ac731e03d1534dd74cb8e5d4daec132b2e72bb3e71e5')

# Independent high-precision SGM and serialized-fraction slowdown gates.
with decimal.localcontext() as context:
    context.prec = 55
    sgm_decimal = []
    for arm in ['base', 'cand']:
        terms = [(decimal.Decimal(str(records[n, arm]['wall'])) if classes[n, arm] in finished else decimal.Decimal(60)) + 1 for n in names]
        sgm_decimal.append(float((sum(t.ln() for t in terms) / len(terms)).exp() - 1))
check('Decimal55 primary SGM', close(sgm_decimal, summary['sgm']))
exact_slows = []
for row in original_csv:
    base, cand = Fraction(row['base_time']), Fraction(row['cand_time'])
    if cand > 2 * base and cand - base > 5:
        exact_slows.append(row['instance'])
check('all exact serialized slowdowns', exact_slows == recomputed['raw_slowdown_gt2_cost_gt5'])
progress = load(P / 'workflow-progress.json')
check('all1609 workflow progress events', len(progress) == 1609 and {row[2] for row in progress} == set(names) and all(row[3] == 'cand' for row in progress)
      and sorted(int(row[1]) for row in progress) == list(range(1, 1610)))
for row in progress:
    rec = records[row[2], 'cand']
    check('progress outcome ' + row[2], row[4] == classes[row[2], 'cand'] and float(row[5]) == round(rec['wall'], 1))
ref_stats = {}
for field in ['primalbound', 'dualbound']:
    ref_stats[field] = {'finite': sum(finite(reference[n][field]) is not None for n in names),
                        'missing': sum(not reference[n][field] for n in names),
                        'nonfinite_or_unparseable_nonempty': sum(bool(reference[n][field]) and finite(reference[n][field]) is None for n in names)}
check('all reference field counts', ref_stats == metrics['reference_fields'])
warnings = [n for n in names if 'warning' in records[n, 'cand'].get('output_tail', '').lower()]
check('candidate warnings177 all mention threads', len(warnings) == 177 and all('threads' in records[n, 'cand']['output_tail'] for n in warnings))
check('invalid-subtract warnings14', sum('invalid value encountered in subtract' in records[n, 'cand'].get('output_tail', '') for n in names) == 14)

for relative, entry in load(P / 'existing-source-portable-references.json')['files'].items():
    check('unchanged published source reference ' + relative, hashlib.sha256(read(R / relative)).hexdigest() == entry['sha256'])
protected = load(B / 'preserved-worktree.json')['files']
for name, expected in protected.items():
    check('protected476 ' + name, hashlib.sha256(read(R / name)).hexdigest() == expected)
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
check('protected476 unstaged', not staged.intersection(protected))

output = {'scope': 'Complete independent official NEW-run DATA recomputation and all affected case-table cells; no SOURCE/global-correctness/adoption vote',
          'checks': checks, 'total_checks': len(checks), 'failed_checks': [c for c in checks if not c['pass']],
          'summary': new_summary, 'recomputed_metrics': recomputed, 'Decimal55_SGM': sgm_decimal,
          'artifact_zip_members': zip_bindings, 'input_bindings': inputs,
          'candidate_unknown_returned_errors': 1550, 'confirmed_unsupported_refusals': 0,
          'actual_unsupported_refusal_count': 'unknown', 'physical_runtime_or_cache_attested': False}
(O / 'recompute-result.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': output['failed_checks'][:30], 'failure_count': len(output['failed_checks']), 'inputs': len(inputs),
                  'full1609_pairs_checked': True, 'summary': new_summary['classes']}))
