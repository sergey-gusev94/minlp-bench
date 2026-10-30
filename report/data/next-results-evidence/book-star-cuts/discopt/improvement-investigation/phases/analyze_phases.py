"""Read-only R1 phase audit. No solver imports, runs, or source modifications.

Uses canonical source-bound analyzer output for protocol SGM summaries.
The new calculations are uncapped raw timing decompositions, not decisions.
"""
from pathlib import Path
import csv
import hashlib
import json
import math
import statistics

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PACKET = ROOT.parent / 'benchmark-40995788260'
INTAKE = json.loads((PACKET / 'artifact-intake.json').read_text())
SOURCES = {k: Path(v['source']) for k, v in INTAKE['files'].items()}
AUTH = {}
for name, path in SOURCES.items():
    payload = path.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    assert digest == INTAKE['files'][name]['sha256'], (name, digest)
    assert len(payload) == INTAKE['files'][name]['bytes']
    AUTH[name] = {'path': str(path), 'sha256': digest, 'bytes': len(payload)}

RUN = json.loads(SOURCES['run.json'].read_text())
ORIGIN = json.loads((HERE / 'origin40616068911/run.json').read_text())
CSV = list(csv.DictReader(SOURCES['instances.csv'].open()))
OCSV = list(csv.DictReader((HERE / 'origin40616068911/instances.csv').open()))
assert len(CSV) == len(OCSV) == 1609
CSV = {r['instance']: r for r in CSV}
OCSV = {r['instance']: r for r in OCSV}
assert set(CSV) == set(OCSV)
base_fields = [k for k in next(iter(CSV.values())) if k.startswith('base_')]
for name in CSV:
    assert all(CSV[name][k] == OCSV[name][k] for k in base_fields), name

same_profile = ['solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus',
                'shift', 'results_recipe', 'host', 'platform', 'bench_commit']
assert all(RUN[k] == ORIGIN[k] for k in same_profile)
assert RUN['arms']['base']['sha'] == ORIGIN['arms']['base']['sha']
assert RUN['arms']['base']['opts'] == ORIGIN['arms']['base']['opts'] == {}
assert ORIGIN['base_reused_from'] is None
assert RUN['base_reused_from'] == {'run': ORIGIN['dir'], 'measured': ORIGIN['finished']}

rows = [json.loads(line) for line in SOURCES['results.jsonl'].read_text().splitlines()]
assert len(rows) == 3218
pairs = {}
for r in rows:
    n, a = r['name'], r['arm']
    assert n in CSV and a in ('base', 'cand') and a not in pairs.setdefault(n, {})
    pairs[n][a] = r
    for key in ('status', 'objective', 'bound', 'nodes'):
        c = CSV[n][f'{a}_{key}']
        v = r[key]
        if v is None:
            assert c == '', (n, a, key)
        elif key == 'status':
            assert c == v
        else:
            assert float(c) == v, (n, a, key)
    assert float(CSV[n][f'{a}_time']) == round(r['wall'], 2)
assert all(set(pair) == {'base', 'cand'} for pair in pairs.values())
assert all(r['cpu'] is None for r in rows)
assert all(r.get('milp_concurrent_cross') == '0' for r in rows if 'solver_time' in r)

# Missing timestamps mean a missing phase, not zero elapsed time.
def timed(r):
    return all(k in r and isinstance(r[k], (int, float)) and math.isfinite(r[k])
               for k in ('load_time', 'solver_time', 'wall'))

def value(r, key):
    if key == 'residual':
        return r['wall'] - r['load_time'] - r['solver_time']
    return r[key]

PHASES = ('wall', 'load_time', 'solver_time', 'residual')
def describe(values):
    return {'sum': math.fsum(values), 'median': statistics.median(values),
            'min': min(values), 'max': max(values)}

def paired(names):
    names = sorted(n for n in names if all(timed(pairs[n][a]) for a in ('base', 'cand')))
    return {'n': len(names), 'names': names, 'deltas_cand_minus_base_s': {
        key: describe([value(pairs[n]['cand'], key) - value(pairs[n]['base'], key)
                       for n in names]) for key in PHASES}}

by_arm = {}
for arm in ('base', 'cand'):
    armrows = [p[arm] for p in pairs.values()]
    good = [r for r in armrows if timed(r)]
    by_arm[arm] = {
        'n': len(armrows), 'timed_n': len(good),
        'all_wall_sum_s': math.fsum(r['wall'] for r in armrows),
        'timed': {k: describe([value(r, k) for r in good]) for k in PHASES},
        'missing_timers': [{k: r[k] for k in ('name', 'wall', 'status', 'rc', 'killed')}
                           for r in armrows if not timed(r)],
        'killed_n': sum(r['killed'] for r in armrows),
        'negative_residual_n': sum(value(r, 'residual') < 0 for r in good),
    }

groups = {
    'all_timed_pairs': paired(pairs),
    'both_protocol_finished': paired(n for n in pairs
        if all(CSV[n][f'{a}_class'] in ('solved', 'unverified') for a in ('base', 'cand'))),
    'both_optimal': paired(n for n, p in pairs.items()
        if all(p[a]['status'] == 'optimal' for a in ('base', 'cand'))),
    'both_optimal_wall_under_2s': paired(n for n, p in pairs.items()
        if all(p[a]['status'] == 'optimal' and p[a]['wall'] < 2 for a in ('base', 'cand'))),
    'identical_status_objective_bound_nodes': paired(n for n, p in pairs.items()
        if all(p['base'][k] == p['cand'][k] for k in ('status', 'objective', 'bound', 'nodes'))),
}

selected = ['nvs13', 'nvs17', 'nvs18', 'st_iqpbk1', 'cvxnonsep_psig20', 'squfl020-150']
def compact(name):
    return {'name': name, 'arms': {a: {k: pairs[name][a].get(k) for k in
        ('status', 'wall', 'load_time', 'solver_time', 'nodes', 'objective', 'bound', 'killed')}
        for a in ('base', 'cand')}}

# This uses the already generated root protocol calculator output, never a hand-built SGM.
ANALYZER = json.loads((PACKET / 'analysis-full/analysis.json').read_text())
manifest_inputs = [HERE / 'analyze_phases.py', HERE / 'origin40616068911/run.json',
                   HERE / 'origin40616068911/instances.csv',
                   PACKET / 'analysis-full/analysis.json']
manifest_inputs += list((HERE / 'harness').rglob('*'))
input_hashes = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in manifest_inputs if p.is_file()}
result = {
    'status': 'PRELIMINARY research audit; R1 DATA acceptance remains pending and unconsulted',
    'scope': 'Authentication, actual BASE identity, and uncapped raw phase decomposition only; no causal feature-cost estimate',
    'authenticated_artifacts': AUTH,
    'additional_input_sha256': input_hashes,
    'source': {'harness': RUN['bench_commit'], 'report_origin': '629bc42cfe805a7c4f88ff757c2cec02f1d243e2',
               'solver_candidate': RUN['arms']['cand']['sha'], 'solver_baseline': RUN['arms']['base']['sha']},
    'reuse_checks': {'same_profile_fields': same_profile,
                    'base_rows_equal_to_origin_csv': 1609,
                    'fields_checked': base_fields,
                    'raw_to_r1_csv_scalar_identity': True,
                    'raw_to_r1_csv_wall_round_2': True,
                    'raw_origin_unavailable': True,
                    'remote_cache_not_read': True,
                    'descriptor': RUN['base_reused_from'],
                    'descriptor_time_role': 'naive host run.finished; not a UTC label or arm finish'},
    'profile': {k: RUN[k] for k in same_profile},
    'by_arm': by_arm,
    'groups': groups,
    'largest_wall_increases': [compact(n) for n in sorted(pairs,
        key=lambda n: pairs[n]['cand']['wall'] - pairs[n]['base']['wall'], reverse=True)[:15]],
    'largest_wall_decreases': [compact(n) for n in sorted(pairs,
        key=lambda n: pairs[n]['cand']['wall'] - pairs[n]['base']['wall'])[:15]],
    'selected': [compact(n) for n in selected],
    'root_protocol_calculator_summary': ANALYZER['full'],
    'historical_noise_role': ANALYZER['historical_noise_reference'],
    'limits': [
        'Phases bracket loading and entire model.solve, not presolve/native preparation/book construction/book arithmetic/LP/branching separately.',
        'No server activation route, carrier size, callback call count, row count, feature timer or CPU cost is present in these successful worker records.',
        'wall - load_time - solver_time includes process startup, imports before load, result extraction/write, process exit and timed-wait observation latency; none is separately measured.',
        'The measured harness calls Popen.wait(timeout=120); a timed wait may observe process exit later than exit. Exact parent interpreter implementation and polling delays are not in the artifact.',
        'Repeated cached BASE rows count one old observation. BASE/CAND are not concurrent replications; timing and outcome differences do not establish feature causation.',
        'Identical final status/objective/bound/nodes does not prove identical internal work, route, activation or timings.',
        'The historical self is pinned48 with a different reviewed recipe, not current24-auto variance.',
        'This is not a complete DATA acceptance review or production qualification.'
    ],
}
(HERE / 'results.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
print(json.dumps({'authenticated_files': len(AUTH), 'raw_records': len(rows),
                  'origin_base_csv_matches': 1609,
                  'paired_group_n': {k: v['n'] for k, v in groups.items()},
                  'status': result['status']}, indent=2))
