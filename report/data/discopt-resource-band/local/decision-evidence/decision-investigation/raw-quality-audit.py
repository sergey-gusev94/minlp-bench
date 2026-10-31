"""Audit retained resource-band records without importing solver or live harness code."""

import ast
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/minlp-bench')
MEASURED = 'e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
RUN_ID = '40608927549'
RAW = Path('/home/sgusev/work/minlp-campaign/downloads') / RUN_ID / ('bench-' + RUN_ID) / 'results.jsonl'
ARTIFACTS = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-resource-band') / RUN_ID
REFERENCE = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
MANIFEST = HERE.parent / 'manifest.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


source = subprocess.check_output(['git', 'show', MEASURED + ':bench.py'], cwd=REPO, text=True)
tree = ast.parse(source)
selected = []
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in {'fnum', 'tol', 'classify', 'gap', 'compare'}:
        selected.append(node)
    elif isinstance(node, ast.Assign):
        assigned = {n.id for target in node.targets for n in ast.walk(target) if isinstance(n, ast.Name)}
        if assigned & {'ATOL', 'RTOL', 'FINISHED'}:
            selected.append(node)
namespace = {'math': math}
exec(compile(ast.Module(body=selected, type_ignores=[]), MEASURED + ':pure-checker-helpers', 'exec'), namespace)
assert namespace['ATOL'] == 1e-6 and namespace['RTOL'] == 1e-4
assert namespace['FINISHED'] == ('solved', 'unverified')
fnum, classify, gap, compare = [namespace[n] for n in ('fnum', 'classify', 'gap', 'compare')]

checksums = subprocess.check_output(['git', 'show', MEASURED + ':data/minlplib.sha256'], cwd=REPO, text=True)
reference_hash = [line.split()[0] for line in checksums.splitlines() if line.split()[-1].endswith('instancedata.csv')]
assert reference_hash == [digest(REFERENCE)]
with REFERENCE.open(newline='') as stream:
    refs = {row['name']: row for row in csv.DictReader(stream, delimiter=';')}

raw = {}
for line, text in enumerate(RAW.read_text().splitlines(), 1):
    record = json.loads(text)
    key = record['name'], record['arm']
    assert key not in raw
    raw[key] = {'record': record, 'line': line}
names = sorted({name for name, arm in raw})
assert len(names) == 1609 and len(raw) == 3218
assert set(raw) == {(name, arm) for name in names for arm in ('base', 'cand')}
classes = {key: classify(value['record'], refs[key[0]]) for key, value in raw.items()}


def signed(name, value):
    value = fnum(value)
    return None if value is None else value * (-1 if refs[name]['objsense'] == 'max' else 1)


def neg(value):
    return None if value is None else -value


def change(base, candidate):
    if base is None and candidate is None:
        return 'missing'
    result = compare(base, candidate)
    return 'better' if result == 1 else 'worse' if result == -1 else 'same'


quality, severe, flips, overruns = [], [], [], []
for name in names:
    base, candidate = [raw[name, arm]['record'] for arm in ('base', 'cand')]
    delta = candidate['wall'] - base['wall']
    pair = {'instance': name, 'base': raw[name, 'base'], 'candidate': raw[name, 'cand']}
    if candidate['wall'] > 2 * base['wall'] and delta > 5:
        severe.append(pair)
    if delta > 5:
        overruns.append({**pair, 'increase_seconds': delta, 'ratio': candidate['wall'] / base['wall']})
    if (classes[name, 'base'] in namespace['FINISHED']) != (classes[name, 'cand'] in namespace['FINISHED']):
        flips.append({**pair, 'base_class': classes[name, 'base'], 'candidate_class': classes[name, 'cand'],
                      'borderline': any(raw[name, arm]['record']['wall'] > 55 for arm in ('base', 'cand')
                                        if classes[name, arm] in namespace['FINISHED']), 'reference': refs[name]})
    if not classes[name, 'base'] == classes[name, 'cand'] == 'limit':
        continue
    objectives = [signed(name, r['objective']) for r in (base, candidate)]
    bounds = [signed(name, r['bound']) for r in (base, candidate)]
    primal = signed(name, refs[name]['primalbound'])
    quality.append({**pair, 'sense': refs[name]['objsense'],
                    'reference_primal': fnum(refs[name]['primalbound']), 'reference_dual': fnum(refs[name]['dualbound']),
                    'incumbent_change': change(*objectives), 'bound_change': change(*map(neg, bounds)),
                    'final_gap': [gap(o, b) for o, b in zip(objectives, bounds)],
                    'primal_gap': None if primal is None else [gap(o, primal) for o in objectives],
                    'dual_gap': None if primal is None else [gap(b, primal) for b in bounds],
                    'source_metadata': {key: refs[name][key] for key in ('nvars', 'ncons', 'nbinvars', 'nintvars', 'ncontvars')}})

known = [q for q in quality if q['primal_gap'] is not None]
mean = lambda values: sum(values) / len(values) if values else None
counts = {field: {key: sum(q[field] == key for q in quality) for key in ('better', 'worse', 'same', 'missing')}
          for field in ('incumbent_change', 'bound_change')}
summary = {'instances': len(quality), 'with_reference': len(known),
           'incumbents': [sum(q[arm]['record']['objective'] is not None for q in quality) for arm in ('base', 'candidate')],
           'final_gap': [mean([q['final_gap'][arm] for q in quality]) for arm in (0, 1)],
           'primal_gap': [mean([q['primal_gap'][arm] for q in known]) for arm in (0, 1)],
           'dual_gap': [mean([q['dual_gap'][arm] for q in known]) for arm in (0, 1)], **counts}
retained = json.loads((ARTIFACTS / 'summary.json').read_text())
for key, value in summary.items():
    expected = retained['limits'][key]
    if isinstance(value, list):
        assert all(abs(a - b) < 1e-12 for a, b in zip(value, expected)), (key, value, expected)
    else:
        assert value == expected, (key, value, expected)

adverse = [q for q in quality if q['incumbent_change'] == 'worse' or q['bound_change'] == 'worse']
worst = sorted((q for q in quality if q['bound_change'] == 'worse' and q['dual_gap'] is not None),
               key=lambda q: q['dual_gap'][1] - q['dual_gap'][0], reverse=True)
presence = {}
for field in ('objective', 'bound'):
    presence[field] = {change: [q['instance'] for q in quality
                              if (q['base']['record'][field] is not None, q['candidate']['record'][field] is not None) == flags]
                       for change, flags in [('lost', (True, False)), ('gained', (False, True))]}
inputs = [RAW, REFERENCE, MANIFEST, HERE / 'predecision-binding.json',
          *[ARTIFACTS / name for name in ('summary.json', 'instances.csv', 'report.md', 'run.json')]]
result = {'scope': 'Read-only all-raw paired-limit, actual-wall and finished-flip audit. No solver, test or source action; no outcome recommendation.',
          'run': RUN_ID, 'candidate': '828db79b1e0b181e4330ec4697c3dd2e53ff7137',
          'measured_harness': MEASURED, 'measured_harness_source_sha256': hashlib.sha256(source.encode()).hexdigest(),
          'classification_counts': {arm: dict(Counter(classes[name, arm] for name in names)) for arm in ('base', 'cand')},
          'paired_limits': summary, 'severe_actual_wall_all_rows': severe, 'finished_flips': flips,
          'actual_wall_increases_over_five_seconds': sorted(overruns, key=lambda p: p['increase_seconds'], reverse=True),
          'all_paired_limit_rows': quality, 'all_adverse_rows': adverse, 'presence_changes': presence,
          'worst_bound_reference_gap_increase': [{'instance': q['instance'], 'dual_gap': q['dual_gap']} for q in worst[:10]],
          'input_hashes': {str(path): digest(path) for path in inputs}}
destination = HERE / 'raw-quality-audit.json'
with destination.open('x') as stream:
    stream.write(json.dumps(result, indent=2) + '\n')
print(json.dumps({'paired_limits': summary, 'finished_flips': len(flips), 'actual_wall_severe': len(severe),
                  'adverse_union': len(adverse), 'presence_changes': presence,
                  'large_actual_wall_increases': [(r['instance'], r['increase_seconds']) for r in result['actual_wall_increases_over_five_seconds']]}, indent=2))
