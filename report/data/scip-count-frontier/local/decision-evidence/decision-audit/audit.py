"""Audit retained count-frontier decision artifacts; execute no solver or tests."""
from pathlib import Path
import collections
import csv
import hashlib
import importlib.util
import json
import math
import subprocess
import sys

ROOT = Path('/home/sgusev/work/minlp-campaign')
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report')
PACKET = ROOT / 'count-frontier/scip'
OUT = PACKET / 'decision-audit'
RUN = sys.argv[1]
HEAD = 'cf98703939f5b3e284e123ffaeb7102f8f743319'
DATA = REPORT / 'report/data/scip-count-frontier' / RUN
RAW = ROOT / 'downloads' / RUN / ('bench-' + RUN) / 'results.jsonl'
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
BASE = ROOT / 'downloads/40616061160/bench-40616061160/results.jsonl'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

run = json.loads((DATA / 'run.json').read_text())
assert run['arms']['cand']['sha'] == HEAD
assert run['arms']['base']['sha'] == 'a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert run['arms']['cand']['opts'] == {'presolving/countfrontier/enabled': 'TRUE'}
assert run['arms']['base']['opts'] == {} and run['set'] == 'full' and run['time_limit'] == 60
benchpath = OUT / 'measured-bench.py'
measured = subprocess.check_output(['git', '-C', str(REPORT), 'show', run['bench_commit'] + ':bench.py'])
assert measured == benchpath.read_bytes()
assert run['workers'] == 24 and run['cpus'] is None and run['memory_mb'] == 16000
assert run['bench_commit'] == '255831890a6a446257916e8f9e2df039976a9456'
assert run['base_reused_from']['run'].endswith('/40616061160-scip-full')
spec = importlib.util.spec_from_file_location('retained_bench', benchpath)
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)
refs = {r['name']: r for r in csv.DictReader(REF.open(), delimiter=';')}
rows = [json.loads(s) for s in RAW.open()]
records = {(r['name'], r['arm']): r for r in rows}
line = {(r['name'], r['arm']): i for i, r in enumerate(rows, 1)}
csvrows = {r['instance']: r for r in csv.DictReader((DATA / 'instances.csv').open())}
assert len(rows) == len(records) == 3218 and len(csvrows) == 1609
assert all('cpu' in r and r['cpu'] is None for r in rows)
assert set(records) == {(n, a) for n in csvrows for a in ('base', 'cand')}
summary = json.loads((DATA / 'summary.json').read_text())
counts = {a: collections.Counter() for a in ('base', 'cand')}
gains, losses, severe, wrong, errors, processes, inversions = [], [], [], [], [], [], []

def normalize(name, value):
    value = bench.fnum(value)
    return None if value is None else (-value if refs[name].get('objsense') == 'max' else value)

def compact(name):
    return {'name': name, 'reference': {k: refs[name].get(k) for k in ('objsense', 'primalbound', 'dualbound')},
            'csv': csvrows[name], 'raw': {a: records[name, a] for a in ('base', 'cand')},
            'raw_lines': {a: line[name, a] for a in ('base', 'cand')}}

for name, c in csvrows.items():
    for arm in ('base', 'cand'):
        r = records[name, arm]
        cls = bench.classify(r, refs[name])
        assert cls == c[arm + '_class'], (name, arm, cls)
        counts[arm][cls] += 1
        assert (r.get('status') or '') == c[arm + '_status']
        for key in ('objective', 'bound', 'nodes'):
            assert bench.fnum(r.get(key)) == bench.fnum(c[arm + '_' + key]), (name, arm, key)
        assert round(r['wall'], 2) == float(c[arm + '_time']), (name, arm, 'wall')
        if r.get('rc') != 0 or r.get('killed') or r.get('status') in (None, 'error'):
            processes.append({'name': name, 'arm': arm, 'class': cls, 'rc': r.get('rc'),
                              'killed': r.get('killed'), 'status': r.get('status'),
                              'diagnostics': [s for s in r.get('output_tail', '').splitlines()
                                              if 'ERROR:' in s or 'SCIP Error' in s],
                              'raw_line': line[name, arm]})
        obj, bnd = normalize(name, r.get('objective')), normalize(name, r.get('bound'))
        if obj is not None and bnd is not None and bnd > obj:
            inversions.append({'name': name, 'arm': arm, 'class': cls,
                               'raw_objective': r['objective'], 'raw_bound': r['bound'],
                               'minimization_bound_minus_objective': bnd - obj,
                               'within_harness_tolerance': bnd <= obj + bench.tol(obj)})
    finished = {'solved', 'unverified'}
    if c['cand_class'] in finished and c['base_class'] not in finished:
        gains.append(name)
    if c['base_class'] in finished and c['cand_class'] not in finished:
        losses.append(name)
    b, d = records[name, 'base'], records[name, 'cand']
    if d['wall'] > 2 * b['wall'] and d['wall'] - b['wall'] > 5:
        severe.append(name)
    if 'wrong' in (c['base_class'], c['cand_class']):
        detail = compact(name)
        detail['checks_in_minimization_sense'] = {}
        for arm in ('base', 'cand'):
            r = records[name, arm]
            pb, db = normalize(name, refs[name].get('primalbound')), normalize(name, refs[name].get('dualbound'))
            obj, bnd = normalize(name, r.get('objective')), normalize(name, r.get('bound'))
            checks = {}
            if pb is not None and bnd is not None:
                checks['bound_minus_reference_primal'] = bnd - pb
                checks['reference_primal_tolerance'] = bench.tol(pb)
            if db is not None and obj is not None:
                checks['reference_dual_minus_objective'] = db - obj
                checks['reference_dual_tolerance'] = bench.tol(db)
            if pb is not None and obj is not None:
                checks['optimal_value_minus_reference_primal'] = obj - pb
            detail['checks_in_minimization_sense'][arm] = checks
        wrong.append(detail)
    if 'error' in (c['base_class'], c['cand_class']):
        detail = compact(name)
        detail['diagnostics'] = {a: [s for s in records[name, a].get('output_tail', '').splitlines()
                                     if 'ERROR:' in s or 'SCIP Error' in s] for a in ('base', 'cand')}
        errors.append(detail)

assert sorted(gains) == sorted(summary['gained']) and sorted(losses) == sorted(summary['lost'])
for cls, values in summary['classes'].items():
    assert values == [counts[a][cls] for a in ('base', 'cand')]
for a in ('base', 'cand'):
    assert sum(bool(records[n, a].get('killed')) for n in csvrows) == summary['killed'][('base', 'cand').index(a)]

# Independently reconstruct the paired-limit quality table using references
# normalized to minimization, including absent-incumbent/bound transitions.
lim = [n for n, c in csvrows.items() if c['base_class'] == c['cand_class'] == 'limit']
objs = {a: {n: normalize(n, records[n, a].get('objective')) for n in lim} for a in ('base', 'cand')}
bnds = {a: {n: normalize(n, records[n, a].get('bound')) for n in lim} for a in ('base', 'cand')}
pref = {n: normalize(n, refs[n].get('primalbound')) for n in lim}
known = [n for n in lim if pref[n] is not None]

def mean(values):
    return sum(values) / len(values) if values else None

def changes(pairs):
    values = [bench.compare(b, c) for b, c in pairs if b is not None or c is not None]
    return {'better': values.count(1), 'worse': values.count(-1), 'same': values.count(0),
            'missing': len(pairs) - len(values)}

quality = {'instances': len(lim), 'with_reference': len(known),
           'incumbents': [sum(objs[a][n] is not None for n in lim) for a in ('base', 'cand')],
           'final_gap': [mean([bench.gap(objs[a][n], bnds[a][n]) for n in lim]) for a in ('base', 'cand')],
           'primal_gap': [mean([bench.gap(objs[a][n], pref[n]) for n in known]) for a in ('base', 'cand')],
           'dual_gap': [mean([bench.gap(bnds[a][n], pref[n]) for n in known]) for a in ('base', 'cand')],
           'incumbent_change': changes([(objs['base'][n], objs['cand'][n]) for n in lim]),
           'bound_change': changes([(-bnds['base'][n] if bnds['base'][n] is not None else None,
                                     -bnds['cand'][n] if bnds['cand'][n] is not None else None) for n in lim])}
assert quality == summary['limits'], (quality, summary['limits'])
quality_rows = []
for n in lim:
    a, b = objs['base'][n], objs['cand'][n]
    c, d = bnds['base'][n], bnds['cand'][n]
    ic = bench.compare(a, b) if a is not None or b is not None else None
    bc = bench.compare(-c if c is not None else None, -d if d is not None else None) if c is not None or d is not None else None
    quality_rows.append({'name': n, 'objsense': refs[n].get('objsense'), 'reference_primal': refs[n].get('primalbound'),
                         'reference_dual': refs[n].get('dualbound'), 'minimization_objective': {'base': a, 'cand': b},
                         'minimization_bound': {'base': c, 'cand': d}, 'incumbent_comparison': ic, 'bound_comparison': bc})

baseline_match = {'available': BASE.exists()}
if BASE.exists():
    baserows = {(r['name'], r['arm']): r for r in map(json.loads, BASE.open())}
    # This is the ACTUAL comparison-base cache origin at the same 24-worker
    # automatic-CPU profile, not the historical 48-worker noise reference.
    assert all(records[n, 'base'] == baserows[n, 'base'] for n in csvrows)
    baseline_match.update(records_checked=1609, identical=True, sha256=sha(BASE))

def flip_detail(n):
    d = compact(n)
    d['borderline'] = any(csvrows[n][a + '_class'] in {'solved', 'unverified'} and records[n, a]['wall'] > 55
                          for a in ('base', 'cand'))
    a, b = records[n, 'base'], records[n, 'cand']
    d['node_delta'] = b.get('nodes') - a.get('nodes') if None not in (a.get('nodes'), b.get('nodes')) else None
    d['candidate_gap'] = bench.gap(b.get('objective'), b.get('bound'))
    return d

inputs = [RAW, DATA / 'instances.csv', DATA / 'run.json', DATA / 'summary.json', DATA / 'report.md',
          REF, benchpath, PACKET / 'affected.txt', PACKET / 'future-p33-preparation/ready-40616153821-profile.json',
          PACKET / 'future-p33-preparation/manifest-current.json']
result = {'run': RUN, 'candidate': HEAD, 'raw_records_checked': len(rows), 'instances_checked': len(csvrows),
          'all_raw_classifications_semantics_rounded_times_match_csv': True,
          'counts': {a: dict(c) for a, c in counts.items()}, 'gains': [flip_detail(n) for n in sorted(gains)],
          'losses': [flip_detail(n) for n in sorted(losses)], 'actual_wall_severe_slowdowns': [compact(n) for n in severe],
          'wrong': wrong, 'errors': errors, 'process_events': processes, 'strict_primal_dual_inversions': inversions,
          'paired_limit_quality': quality, 'paired_limit_instance_rows': quality_rows,
          'cohort': [compact(n) for n in (PACKET / 'affected.txt').read_text().split()],
          'baseline_raw_match': baseline_match, 'run_provenance': run,
          'recommendation': 'No recommendation; root owns independent metrics and final judgment after investigations.',
          'inputs': {str(p): sha(p) for p in inputs}}
(OUT / 'raw-audit.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: result[k] for k in ('run', 'candidate', 'raw_records_checked', 'counts', 'paired_limit_quality', 'recommendation')}, indent=2))
print('gains:', [x['name'] for x in result['gains']])
print('losses:', [x['name'] for x in result['losses']])
print('actual-wall severe slowdowns:', [x['name'] for x in result['actual_wall_severe_slowdowns']])
print('wrong:', [x['name'] for x in wrong], 'errors:', [x['name'] for x in errors])
print('process event count:', len(processes), 'strict inversions:', len(inversions))
