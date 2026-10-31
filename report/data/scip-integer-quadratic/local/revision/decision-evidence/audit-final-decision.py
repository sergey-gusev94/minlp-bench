"""Audit retained Q03 results; imports a classifier but never runs a solver."""
from pathlib import Path
import collections
import csv
import hashlib
import json
import math
import subprocess
import types

CAMPAIGN = Path('/home/sgusev/work/minlp-campaign')
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT = CAMPAIGN / 'integer-quadratic/scip/revision'
RUN = '40558754978'
INITIAL = '40530506259'
CONTROL = '40555497107'
EXPECTED = 'e7656bcdfcac49d6eeed20e714bc23d7b609976e'
BASE = 'a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
FOCUS = ['crudeoil_lee2_09', 'crudeoil_lee3_05', 'p_ball_30b_5p_3d_m']

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def downloaded(run):
    return CAMPAIGN / 'downloads' / run / ('bench-' + run)

def read_raw(run):
    result, lines = {}, {}
    for index, line in enumerate((downloaded(run) / 'results.jsonl').open(), 1):
        record = json.loads(line)
        key = record['name'], record['arm']
        assert key not in result, key
        result[key], lines[key] = record, index
    assert len(result) == 3218
    return result, lines

def read_csv(path):
    rows = list(csv.DictReader(path.open()))
    result = {row['instance']: row for row in rows}
    assert len(result) == len(rows) == 1609
    return result

rawdir = downloaded(RUN)
copied = REPORT / 'report/data/scip-integer-quadratic' / RUN
run = json.loads((rawdir / 'run.json').read_text())
assert run['arms']['cand']['sha'] == EXPECTED
assert run['arms']['cand']['opts'] == {'presolving/integerquadratic/enabled': 'TRUE'}
assert run['arms']['base']['sha'] == BASE and run['arms']['base']['opts'] == {}
assert run['set'] == 'full' and run['time_limit'] == 60 and run['workers'] == 48
assert run['bench_commit'] == 'e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
copies = {}
for filename in ['run.json', 'summary.json', 'instances.csv', 'report.md']:
    assert (rawdir / filename).read_bytes() == (copied / filename).read_bytes()
    copies[filename] = digest(copied / filename)

source = subprocess.check_output(['git', '-C', str(REPORT), 'show', run['bench_commit'] + ':bench.py'])
bench = types.ModuleType('retained_q03_harness')
bench.__file__ = str(REPORT / 'bench.py')
exec(compile(source, bench.__file__, 'exec'), bench.__dict__)
refs = {row['name']: row for row in csv.DictReader(
    open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'), delimiter=';')}
rows = read_csv(copied / 'instances.csv')
selfrows = read_csv(REPORT / 'report/data/scip-baseline/40077599340/instances.csv')
initialrows = read_csv(REPORT / 'report/data/scip-integer-quadratic' / INITIAL / 'instances.csv')
controlrows = read_csv(REPORT / 'report/data/scip-baseline-diagnostic' / CONTROL / 'instances.csv')
raw, lines = read_raw(RUN)
initial, initiallines = read_raw(INITIAL)
control, controllines = read_raw(CONTROL)
assert set(rows) == set(selfrows) == set(initialrows) == set(controlrows)
counts = {arm: collections.Counter() for arm in ['base', 'cand']}
semantic_fields = ['class', 'status', 'objective', 'bound', 'nodes']
basefields = semantic_fields + ['time', 'gap']
for name, row in rows.items():
    for arm in ['base', 'cand']:
        record = raw[name, arm]
        classification = bench.classify(record, refs[name])
        assert classification == row[arm + '_class'], (name, arm, classification)
        counts[arm][classification] += 1
        assert row[arm + '_status'] == (record.get('status') or ''), (name, arm)
        assert float(row[arm + '_time']) == round(record['wall'], 2), (name, arm)
        actual_gap = round(bench.gap(bench.fnum(record.get('objective')), bench.fnum(record.get('bound'))), 6)
        assert (float(row[arm + '_gap']) == actual_gap if classification == 'limit'
            else row[arm + '_gap'] == ''), (name, arm, 'gap')
        for field in ['objective', 'bound', 'nodes']:
            value = row[arm + '_' + field]
            assert (not value and record.get(field) is None) or float(value) == record.get(field), (name, arm, field)
    assert all(row['base_' + f] == selfrows[name]['base_' + f] for f in basefields), name
    assert raw[name, 'base'] == initial[name, 'base'] == control[name, 'base'], name

summary = json.loads((rawdir / 'summary.json').read_text())
for classification, pair in summary['classes'].items():
    assert pair == [counts[arm][classification] for arm in ['base', 'cand']]
solved = {'solved', 'unverified'}
gains = [name for name, row in rows.items() if row['base_class'] not in solved and row['cand_class'] in solved]
losses = [name for name, row in rows.items() if row['base_class'] in solved and row['cand_class'] not in solved]
assert gains == summary['gained'] == []
assert losses == summary['lost'] == ['crudeoil_lee2_09']
affected = (CAMPAIGN / 'integer-quadratic/scip/affected.txt').read_text().splitlines()
assert len(affected) == len(set(affected)) == 15

def sgm(data, names, arm):
    return math.exp(sum(math.log1p(float(data[n][arm + '_time'])
        if data[n][arm + '_class'] in solved else 60) for n in names) / len(names)) - 1

def metric(data, names):
    result = {arm: sgm(data, names, arm) for arm in ['base', 'cand']}
    result['n'] = len(names)
    result['ratio'] = result['cand'] / result['base']
    return result

common = [n for n, r in rows.items() if r['base_class'] in solved and r['cand_class'] in solved]
wrong_error = {}
for name, row in rows.items():
    if row['base_class'] in {'wrong', 'error'} or row['cand_class'] in {'wrong', 'error'}:
        for arm in ['base', 'cand']:
            assert all(row[arm + '_' + f] == selfrows[name][arm + '_' + f]
                == initialrows[name][arm + '_' + f] == controlrows[name][arm + '_' + f]
                for f in semantic_fields), (name, arm)
            assert all(raw[name, arm].get(f) == initial[name, arm].get(f) == control[name, arm].get(f)
                for f in ['rc', 'killed', 'status', 'objective', 'bound', 'nodes']), (name, arm)
        wrong_error[name] = {arm: {f: row[arm + '_' + f] for f in semantic_fields} for arm in ['base', 'cand']}
assert len(wrong_error) == 12
outside_control = [n for n in rows if n not in affected and rows[n]['cand_class'] != controlrows[n]['cand_class']]
assert outside_control == ['crudeoil_lee3_05', 'p_ball_30b_5p_3d_m']
severe_csv = [n for n, r in rows.items() if float(r['cand_time']) > 2 * float(r['base_time'])
    and float(r['cand_time']) - float(r['base_time']) > 5]
severe_raw = [n for n in rows if raw[n, 'cand']['wall'] > 2 * raw[n, 'base']['wall']
    and raw[n, 'cand']['wall'] - raw[n, 'base']['wall'] > 5]
assert not severe_csv and not severe_raw
killed = {arm: sorted(n for n in rows if raw[n, arm]['killed']) for arm in ['base', 'cand']}
assert killed['base'] == killed['cand']

output = {
    'run': run, 'copies_byte_identical': copies,
    'raw_results_sha256': digest(rawdir / 'results.jsonl'),
    'harness_sha256': hashlib.sha256(source).hexdigest(),
    'records': len(raw), 'instances': len(rows),
    'all_raw_classes_status_objective_bound_nodes_rounded_wall_match_csv': True,
    'all_reused_base_raw_objects_equal_initial_and_control': True,
    'all_reused_base_csv_fields_equal_original_selfcomparison': True,
    'counts': {arm: dict(counts[arm]) for arm in counts},
    'full_sgm': metric(rows, list(rows)), 'common_sgm': metric(rows, common),
    'affected_sgm': metric(rows, affected), 'initial_affected_sgm': metric(initialrows, affected),
    'noise_affected_sgm': metric(selfrows, affected), 'noise_full_sgm': metric(selfrows, list(rows)),
    'gains': gains, 'losses': losses,
    'affected': [rows[n] for n in affected],
    'affected_semantic_initial_differences': [n for n in affected if any(
        rows[n][a + '_' + f] != initialrows[n][a + '_' + f] for a in ['base', 'cand'] for f in semantic_fields)],
    'affected_rounded_time_initial_differences': [n for n in affected if
        rows[n]['cand_time'] != initialrows[n]['cand_time']],
    'affected_zero_node_candidates': [n for n in affected if raw[n, 'cand'].get('nodes') == 0],
    'affected_positive_to_zero_nodes': [n for n in affected if raw[n, 'cand'].get('nodes') == 0 and raw[n, 'base'].get('nodes', 0) > 0],
    'wrong_error_semantic_rows_identical': wrong_error,
    'hard_killed_names': killed,
    'severe_slowdowns_csv': severe_csv, 'severe_slowdowns_raw': severe_raw,
    'outside_affected_candidate_control_class_differences': outside_control,
    'focused': [], 'input_hashes': {}}
assert not output['affected_semantic_initial_differences']
assert not output['affected_rounded_time_initial_differences']
for name in FOCUS:
    base, cand = raw[name, 'base'], raw[name, 'cand']
    assert base['objective'] == cand['objective']
    assert all(r['rc'] == 0 and not r['killed'] for r in [base, cand, control[name, 'cand']])
    nl = Path('/home/sgusev/minlp-bench-data/minlplib/nl') / (name + '.nl')
    with nl.open('rb') as stream:
        header = b''.join(stream.readline() for _ in range(10)).decode('ascii')
    output['focused'].append({
        'name': name, 'reference': {f: refs[name][f] for f in ['objsense', 'primalbound', 'dualbound', 'nvars', 'ncons']},
        'nl_sha256': digest(nl), 'nl_header': header,
        'base': base, 'candidate': cand, 'initial_candidate': initial[name, 'cand'], 'control_candidate': control[name, 'cand'],
        'lines': {'base': lines[name, 'base'], 'candidate': lines[name, 'cand'],
            'initial_candidate': initiallines[name, 'cand'], 'control_candidate': controllines[name, 'cand']},
        'classes': {'base': rows[name]['base_class'], 'candidate': rows[name]['cand_class'],
            'initial_candidate': initialrows[name]['cand_class'], 'control_candidate': controlrows[name]['cand_class']},
        'gap': bench.gap(cand['objective'], cand['bound']),
        'wall_delta': cand['wall'] - base['wall'],
        'node_change_percent': 100 * (cand['nodes'] - base['nodes']) / base['nodes']})
for path in [copied / f for f in copies] + [
    rawdir / 'results.jsonl', downloaded(INITIAL) / 'results.jsonl', downloaded(CONTROL) / 'results.jsonl',
    REPORT / 'report/data/scip-baseline/40077599340/instances.csv',
    REPORT / 'report/data/scip-baseline-diagnostic' / CONTROL / 'run.json',
    REPORT / 'report/data/scip-baseline-diagnostic' / CONTROL / 'instances.csv',
    CAMPAIGN / 'integer-quadratic/scip/affected.txt']:
    output['input_hashes'][str(path)] = digest(path)
(OUT / 'decision-final-audit.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps({k: output[k] for k in ['records', 'counts', 'full_sgm', 'common_sgm', 'affected_sgm',
    'noise_affected_sgm', 'gains', 'losses', 'outside_affected_candidate_control_class_differences']}, indent=2))
for record in output['focused']:
    print(record['name'], 'classes', record['classes'], 'lines', record['lines'])
    for label in ['base', 'candidate', 'initial_candidate', 'control_candidate']:
        print(label, {k: record[label].get(k) for k in ['wall', 'solver_time', 'status', 'objective', 'bound', 'nodes', 'cpu', 'rc', 'killed']})
