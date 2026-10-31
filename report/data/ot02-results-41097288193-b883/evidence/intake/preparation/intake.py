#!/usr/bin/env python3
"""Independent stdlib data reconciliation. No solver or scientific checker imports."""
import collections
import csv
import hashlib
import io
import json
import math
import re
from fractions import Fraction
from pathlib import Path

P = Path(__file__).resolve().parents[1]
B = P.parents[1]
OUT = P / 'intake'
ARMS = ('base', 'cand')
FINISHED = {'solved', 'unverified'}
CLASSES = ('solved', 'unverified', 'limit', 'wrong', 'error')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(name, value):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')

def finite(value):
    try:
        v = float(value)
    except (ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None

def tolerance(v):
    return 0.000001 + 0.0001 * max(1.0, abs(v))

def classify(record, reference):
    """Return the first applicable pinned classifier condition and its evidence."""
    status = record.get('status')
    killed = record.get('killed', False)
    sign = -1 if reference.get('objsense') == 'max' else 1
    obj, bnd = finite(record.get('objective')), finite(record.get('bound'))
    primal, dual = finite(reference.get('primalbound')), finite(reference.get('dualbound'))
    try:
        infeasible = sign * float(reference.get('dualbound')) == math.inf
    except (TypeError, ValueError):
        infeasible = False
    if status == 'error' or (status is None and not killed):
        return 'error', {'rule': 'error status or missing status without hard kill'}
    if status == 'infeasible' and primal is not None:
        return 'wrong', {'rule': 'infeasible claim despite finite reference feasible value', 'reference_primal': primal}
    if infeasible and obj is not None:
        return 'wrong', {'rule': 'finite objective despite reference proven infeasibility', 'objective': obj}
    if primal is not None and bnd is not None:
        excess = sign * (bnd - primal)
        if sign * bnd > sign * primal + tolerance(primal):
            return 'wrong', {'rule': 'bound cuts off reference feasible value', 'normalized_excess': excess,
                             'tolerance': tolerance(primal), 'reference_primal': primal, 'bound': bnd}
    if dual is not None and obj is not None:
        excess = sign * (dual - obj)
        if sign * obj < sign * dual - tolerance(dual):
            return 'wrong', {'rule': 'objective passes reference proven bound in favorable direction',
                             'normalized_excess': excess, 'tolerance': tolerance(dual),
                             'reference_dual': dual, 'objective': obj}
    if status == 'optimal':
        if primal is None:
            return ('limit' if killed else 'unverified'), {'rule': 'optimal without finite reference primal', 'killed': killed}
        if obj is None or sign * obj > sign * primal + tolerance(primal):
            return 'wrong', {'rule': 'optimal claim lacks acceptable objective', 'objective': obj,
                             'reference_primal': primal, 'tolerance': tolerance(primal)}
        return ('limit' if killed else 'solved'), {'rule': 'optimal claim passes pinned reference checks', 'killed': killed}
    if status == 'infeasible':
        return ('limit' if killed else 'solved' if infeasible else 'unverified'), {
            'rule': 'infeasible status with reference-infeasibility qualification', 'killed': killed,
            'reference_proven_infeasible': infeasible}
    return 'limit', {'rule': 'remaining status or hard kill', 'status': status, 'killed': killed}

def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= tolerance(b):
        return 0.0
    return 1.0 if a * b < 0 else abs(a - b) / max(abs(a), abs(b))

def compare(a, b):
    if a is None or b is None:
        return (a is None) - (b is None)
    return 1 if b < a - tolerance(a) else -1 if b > a + tolerance(a) else 0

def sgm(values, stable=False):
    if not values:
        return None
    if stable:
        return math.expm1(math.fsum(math.log1p(v) for v in values) / len(values))
    return math.exp(sum(math.log(v + 1) for v in values) / len(values)) - 1

def changes(pairs):
    compared = [compare(a, b) for a, b in pairs if a is not None or b is not None]
    return {'better': compared.count(1), 'worse': compared.count(-1), 'same': compared.count(0),
            'missing': len(pairs) - len(compared)}

def main():
    canonical = P / 'canonical'
    run = json.loads((canonical / 'run.json').read_text())
    raw_lines = (canonical / 'results.jsonl').read_bytes().splitlines(keepends=True)
    records = [json.loads(line) for line in raw_lines]
    with (OUT / 'reference/instancedata.csv').open(newline='') as stream:
        refs = {r['name']: r for r in csv.DictReader(stream, delimiter=';')}
    with (canonical / 'instances.csv').open(newline='') as stream:
        reader = csv.DictReader(stream)
        columns = reader.fieldnames
        rows = list(reader)
    declared = [s.strip() for s in (OUT / 'reference/full.txt').read_text().splitlines()
                if s.strip() and not s.lstrip().startswith('#')]
    by_pair = {(r['name'], r['arm']): r for r in records}
    assert len(records) == len(by_pair) == 3218
    names = sorted(set(r['name'] for r in records))
    assert len(names) == len(declared) == 1609
    assert set(names) == set(declared) == set(r['instance'] for r in rows)
    assert all((name, arm) in by_pair for name in names for arm in ARMS)
    assert all(name in refs for name in names)
    assert len(rows) == len({r['instance'] for r in rows}) == 1609
    classification = []
    parsed = {a: {} for a in ARMS}
    for r in records:
        assert r['arm'] in ARMS
        assert finite(r['wall']) is not None and r['wall'] >= 0
        c, why = classify(r, refs[r['name']])
        assert 'class' not in r or r['class'] == c
        parsed[r['arm']][r['name']] = dict(r, **{'class': c})
        classification.append({'instance': r['name'], 'arm': r['arm'], 'class': c, 'reason': why,
                               'raw_record_sha256': sha(json.dumps(r, sort_keys=True, separators=(',', ':')).encode())})
    save('classification-all3218.json', classification)
    csv_index = {r['instance']: r for r in rows}
    expected_rows = []
    errors = []
    field_count = 0
    for n in names:
        expected = {'instance': n, 'ref_primal': refs[n].get('primalbound'), 'ref_dual': refs[n].get('dualbound')}
        for a in ARMS:
            r = parsed[a][n]
            expected.update({a + '_class': r['class'], a + '_status': r['status'], a + '_time': round(r['wall'], 2),
                             a + '_objective': r['objective'], a + '_bound': r['bound'], a + '_nodes': r['nodes'],
                             a + '_gap': round(gap(finite(r['objective']), finite(r['bound'])), 6)
                             if r['class'] == 'limit' else None})
        for key in columns:
            v = '' if expected[key] is None else str(expected[key])
            field_count += 1
            if csv_index[n][key] != v:
                errors.append({'instance': n, 'field': key, 'actual': csv_index[n][key], 'expected': v})
        expected_rows.append(expected)
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=columns)
    writer.writeheader()
    writer.writerows(expected_rows)
    csv_exact = stream.getvalue().encode() == (canonical / 'instances.csv').read_bytes()
    assert not errors and csv_exact
    both_finished = [n for n in names if all(parsed[a][n]['class'] in FINISHED for a in ARMS)]
    gained = [n for n in names if parsed['cand'][n]['class'] in FINISHED and parsed['base'][n]['class'] not in FINISHED]
    lost = [n for n in names if parsed['base'][n]['class'] in FINISHED and parsed['cand'][n]['class'] not in FINISHED]
    def norm(n, value):
        v = finite(value)
        return None if v is None else (-v if refs[n]['objsense'] == 'max' else v)
    quality = []
    all_pairs = []
    for n in names:
        br, cr = [parsed[a][n] for a in ARMS]
        objectives = {a: norm(n, parsed[a][n]['objective']) for a in ARMS}
        bounds = {a: norm(n, parsed[a][n]['bound']) for a in ARMS}
        pref = norm(n, refs[n].get('primalbound'))
        negbounds = {a: None if bounds[a] is None else -bounds[a] for a in ARMS}
        bn, cn = finite(br['nodes']), finite(cr['nodes'])
        solver = {a: finite(parsed[a][n]['solver_time']) for a in ARMS}
        both_limit = all(parsed[a][n]['class'] == 'limit' for a in ARMS)
        any_limit = any(parsed[a][n]['class'] == 'limit' for a in ARMS)
        cost = {'wall': {a: parsed[a][n]['wall'] for a in ARMS},
                'wall_delta': cr['wall'] - br['wall'], 'wall_ratio': cr['wall'] / br['wall'] if br['wall'] else None,
                'solver_time': solver,
                'solver_time_delta': solver['cand'] - solver['base'] if all(v is not None for v in solver.values()) else None,
                'wall_minus_solver_time': {a: parsed[a][n]['wall'] - solver[a] if solver[a] is not None else None for a in ARMS},
                'charged_wall': {a: parsed[a][n]['wall'] if parsed[a][n]['class'] in FINISHED else run['time_limit'] for a in ARMS}}
        bcsv, ccsv = Fraction(csv_index[n]['base_time']), Fraction(csv_index[n]['cand_time'])
        strict_raw = cr['wall'] > 2 * br['wall'] and cr['wall'] - br['wall'] > 5
        strict_csv = ccsv > 2 * bcsv and ccsv - bcsv > 5
        q = {'instance': n, 'objective_sense': refs[n]['objsense'], 'both_limit': both_limit, 'any_limit': any_limit,
             'reference_primal_normalized': pref, 'objective_normalized': objectives, 'bound_normalized': bounds,
             'incumbent_change': compare(objectives['base'], objectives['cand']),
             'bound_change': compare(negbounds['base'], negbounds['cand']),
             'incumbent_presence': {a: objectives[a] is not None for a in ARMS},
             'bound_presence': {a: bounds[a] is not None for a in ARMS},
             'final_gap': {a: gap(objectives[a], bounds[a]) for a in ARMS},
             'primal_gap': {a: gap(objectives[a], pref) if pref is not None else None for a in ARMS},
             'dual_gap': {a: gap(bounds[a], pref) if pref is not None else None for a in ARMS},
             'nodes': {'base': bn, 'cand': cn}, 'nodes_delta': cn - bn if bn is not None and cn is not None else None,
             'LP_counters': {'base': None, 'cand': None}}
        adverse, favorable = [], []
        if n in lost:
            adverse.append('lost_finish')
        if n in gained:
            favorable.append('gained_finish')
        if cost['wall_delta'] > 0:
            adverse.append('positive_uncapped_wall_delta')
        if cost['wall_delta'] < 0:
            favorable.append('negative_uncapped_wall_delta')
        if cost['wall_delta'] > 5:
            adverse.append('added_wall_over_5_seconds')
        if strict_csv:
            adverse.append('strict_2x_AND_5_seconds_CSV')
        if strict_raw:
            adverse.append('strict_2x_AND_5_seconds_raw')
        if cost['solver_time_delta'] is not None:
            if cost['solver_time_delta'] > 0:
                adverse.append('positive_reported_solver_time_delta')
            if cost['solver_time_delta'] < 0:
                favorable.append('negative_reported_solver_time_delta')
        for a in ARMS:
            if parsed[a][n]['killed']:
                adverse.append(a + '_hard_kill')
            if parsed[a][n]['rc'] != 0:
                adverse.append(a + '_nonzero_return')
            if parsed[a][n]['class'] in ('wrong', 'error'):
                adverse.append(a + '_' + parsed[a][n]['class'])
        if br['killed'] and not cr['killed']:
            favorable.append('base_kill_not_repeated_by_candidate')
        if cr['killed'] and not br['killed']:
            adverse.append('candidate_only_kill_identity')
        if q['incumbent_change'] < 0:
            adverse.append('worse_incumbent_tolerance')
        if q['incumbent_change'] > 0:
            favorable.append('better_incumbent_tolerance')
        if q['bound_change'] < 0:
            adverse.append('weaker_bound_tolerance')
        if q['bound_change'] > 0:
            favorable.append('stronger_bound_tolerance')
        if q['nodes_delta'] is not None and q['nodes_delta'] > 0:
            adverse.append('more_nodes')
        if q['nodes_delta'] is not None and q['nodes_delta'] < 0:
            favorable.append('fewer_nodes')
        for metric in ('final_gap', 'primal_gap', 'dual_gap'):
            b, c = q[metric]['base'], q[metric]['cand']
            if b is not None and c is not None:
                if c > b:
                    adverse.append('larger_' + metric + '_exact')
                if c < b:
                    favorable.append('smaller_' + metric + '_exact')
        pair = {'instance': n, 'base': br, 'cand': cr, 'reference': {
                    k: refs[n].get(k) for k in ('objsense', 'primalbound', 'dualbound')},
                'csv': csv_index[n], 'cost': cost, 'quality': q,
                'strict_slowdown': {'raw': strict_raw, 'csv': strict_csv},
                'adverse_reasons': adverse, 'favorable_reasons': favorable}
        all_pairs.append(pair)
        if any_limit:
            quality.append(q)
    both_limit = [q for q in quality if q['both_limit']]
    def quality_summary(items):
        known = [q for q in items if q['reference_primal_normalized'] is not None]
        mean = lambda values: sum(values) / len(values) if values else None
        return {'instances': len(items), 'with_reference': len(known),
                'incumbents': [sum(q['incumbent_presence'][a] for q in items) for a in ARMS],
                'bounds': [sum(q['bound_presence'][a] for q in items) for a in ARMS],
                'final_gap': [mean([q['final_gap'][a] for q in items]) for a in ARMS],
                'primal_gap': [mean([q['primal_gap'][a] for q in known]) for a in ARMS],
                'dual_gap': [mean([q['dual_gap'][a] for q in known]) for a in ARMS],
                'incumbent_change': changes([(q['objective_normalized']['base'], q['objective_normalized']['cand']) for q in items]),
                'bound_change': changes([(None if q['bound_normalized']['base'] is None else -q['bound_normalized']['base'],
                                          None if q['bound_normalized']['cand'] is None else -q['bound_normalized']['cand']) for q in items]),
                'missing_patterns': {metric: dict(collections.Counter(
                    ('present' if q[metric + '_presence']['base'] else 'missing') + '/' +
                    ('present' if q[metric + '_presence']['cand'] else 'missing') for q in items)) for metric in ('incumbent', 'bound')},
                'nodes': dict(collections.Counter('missing' if q['nodes_delta'] is None else 'higher' if q['nodes_delta'] > 0 else
                                                 'lower' if q['nodes_delta'] < 0 else 'equal' for q in items))}
    # Independently reconstruct all canonical summary fields in its precise arithmetic order.
    limit_summary = quality_summary(both_limit)
    summary_limits = {key: limit_summary[key] for key in ('instances', 'with_reference', 'incumbents', 'final_gap',
                                                         'primal_gap', 'dual_gap', 'incumbent_change', 'bound_change')}
    summary = {'names': len(names), 'wrong': [n for n in names if any(parsed[a][n]['class'] == 'wrong' for a in ARMS)],
               'gained': gained, 'lost': lost, 'classes': {c: [sum(parsed[a][n]['class'] == c for n in names) for a in ARMS] for c in CLASSES},
               'killed': [sum(bool(parsed[a][n]['killed']) for n in names) for a in ARMS],
               'sgm': [sgm([parsed[a][n]['wall'] if parsed[a][n]['class'] in FINISHED else run['time_limit'] for n in names]) for a in ARMS],
               'limits': summary_limits}
    save('independent-canonical-summary.json', summary)
    assert summary == json.loads((canonical / 'summary.json').read_text())
    calc = json.loads((OUT / 'calculator/analysis.json').read_text())
    rounded_sgm = {a: sgm([float(csv_index[n][a + '_time']) if parsed[a][n]['class'] in FINISHED else run['time_limit']
                           for n in names], stable=True) for a in ARMS}
    raw_both_sgm = {a: sgm([parsed[a][n]['wall'] for n in both_finished]) for a in ARMS}
    rounded_both_sgm = {a: sgm([float(csv_index[n][a + '_time']) for n in both_finished], stable=True) for a in ARMS}
    assert calc['full']['sgm'] == rounded_sgm
    assert calc['full']['both_finished_sgm'] == rounded_both_sgm
    assert calc['full']['gained'] == gained and calc['full']['lost'] == lost
    strict = [r['instance'] for r in all_pairs if r['strict_slowdown']['csv']]
    assert strict == [r['instance'] for r in calc['full']['large_slowdowns']]
    assert calc['full']['counts'] == {a: {c: sum(parsed[a][n]['class'] == c for n in names) for c in CLASSES} for a in ARMS}
    assert calc['full']['both_finished'] == len(both_finished)
    assert calc['full']['both_limit'] == len(both_limit)
    # Raw BASE identity against the published corrected-self origin: both object and exact original-line forms.
    origin_lines = (OUT / 'origin40779254550/results.jsonl').read_bytes().splitlines(keepends=True)
    origin = {(r['name'], r['arm']): r for r in map(json.loads, origin_lines)}
    this_base_lines = [line for line in raw_lines if json.loads(line)['arm'] == 'base']
    old_base_lines = [line for line in origin_lines if json.loads(line)['arm'] == 'base']
    assert this_base_lines == old_base_lines
    assert all(by_pair[(n, 'base')] == origin[(n, 'base')] for n in names)
    self_meta = json.loads((OUT / 'origin40779254550/run.json').read_text())
    for key in ('solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus', 'shift', 'results_recipe', 'host', 'platform', 'bench_commit'):
        assert run[key] == self_meta[key], (key, run[key], self_meta[key])
    assert self_meta['base_reused_from'] is None
    assert self_meta['arms']['base']['sha'] == self_meta['arms']['cand']['sha'] == run['arms']['base']['sha']
    assert all(self_meta['arms'][a]['opts'] == {} for a in ARMS)
    assert run['base_reused_from']['run'] == self_meta['dir']
    assert run['base_reused_from']['measured'] == self_meta['finished']
    self_rows = {r['instance']: r for r in csv.DictReader((OUT / 'origin40779254550/instances.csv').open(newline=''))}
    origin_fields = ['ref_primal', 'ref_dual'] + [key for key in columns if key.startswith('base_')]
    assert all(csv_index[n][key] == self_rows[n][key] for n in names for key in origin_fields)
    assert all((OUT / 'origin40779254550' / f).read_bytes() == (OUT / 'published-self40779254550' / f).read_bytes()
               for f in ('run.json', 'instances.csv', 'summary.json', 'report.md'))
    save('BASE-identity.json', {'records': 1609, 'all_base_objects_equal': True, 'all_base_original_lines_equal_in_sequence': True,
                               'base_lines_concatenated_sha256': sha(b''.join(this_base_lines)),
                               'base_reference_CSV_fields_equal': len(names) * len(origin_fields),
                               'published_self_and_origin_four_files_equal': True, 'profile_equal': True,
                               'origin': run['base_reused_from'], 'reused_BASE_is_new_observation': False,
                               'remote_cache_file_read': False})
    wrong_errors = []
    for pair in all_pairs:
        if any(pair[a]['class'] in ('wrong', 'error') for a in ARMS):
            n = pair['instance']
            item = dict(pair)
            item['classification_reasons'] = {a: classify(by_pair[(n, a)], refs[n])[1] for a in ARMS}
            item['reference_full'] = refs[n]
            item['inherited_origin_classes'] = {a: classify(origin[(n, a)], refs[n])[0] for a in ARMS}
            item['native_tail_error_lines'] = {a: [line for line in pair[a].get('output_tail', '').splitlines()
                if any(word in line.lower() for word in ('error', 'unsupported', 'invalid', 'terminate', 'abort', 'nan', 'assertion'))] for a in ARMS}
            item['interpretation'] = 'Pinned finite classifier explanation, not a global correctness or source-cause determination.'
            if pair['base']['class'] == 'wrong':
                item['same_native_scalar_and_nodes_as_BASE'] = all(pair['base'][k] == pair['cand'][k]
                                                                 for k in ('status', 'objective', 'bound', 'nodes', 'rc', 'killed'))
            wrong_errors.append(item)
    save('wrong-error-investigations.json', wrong_errors)
    new_wrong = [r['instance'] for r in all_pairs if r['cand']['class'] == 'wrong' and r['base']['class'] != 'wrong']
    new_error = [r['instance'] for r in all_pairs if r['cand']['class'] == 'error' and r['base']['class'] != 'error']
    save('paired-all1609.json', all_pairs)
    save('all-limit-quality.json', {'populations': {'both_limit': quality_summary(both_limit), 'any_limit': quality_summary(quality)}, 'rows': quality})
    adverse = [r for r in all_pairs if r['adverse_reasons']]
    favorable = [r for r in all_pairs if r['favorable_reasons']]
    save('adverse-register.json', adverse)
    save('favorable-register.json', favorable)
    save('native-target.json', {'fixed_prospective_cohort': ['nuclearva'], 'rows': [r for r in all_pairs if r['instance'] == 'nuclearva'],
                                'actual_server_activation': None, 'additional_activation_census': None,
                                'feature_runtime': None, 'peak_RSS': None, 'LP_counters': None,
                                'source_bound': 1.2020200000000016, 'source_bound_hex': '0x1.33b7952d234f3p+0',
                                'historical_stronger_CW_bound': 1.2009658132060967,
                                'limitation': 'A compatible final rounded dual is not a native activation counter. No completion or causal speed result.'})
    def register_markdown(filename, title, items, reason_key):
        lines = [title, '', 'PRELIMINARY / UNACCEPTED. All entries retained, including small exact changes; directions do not establish cause or materiality.', '',
                 '| Instance | Base class | Candidate class | Wall base → candidate (s) | Objective base → candidate | Bound base → candidate | Nodes base → candidate | Reasons |',
                 '|---|---|---|---|---|---|---|---|']
        for pair in items:
            br, cr = pair['base'], pair['cand']
            lines.append('| ' + ' | '.join([pair['instance'], br['class'], cr['class'], f"{br['wall']:.9f} → {cr['wall']:.9f}",
                         str(br['objective']) + ' → ' + str(cr['objective']), str(br['bound']) + ' → ' + str(cr['bound']),
                         str(br['nodes']) + ' → ' + str(cr['nodes']), ', '.join(pair[reason_key])]) + ' |')
        (OUT / filename).write_text('\n'.join(lines) + '\n')
    register_markdown('adverse-register.md', 'Complete adverse register', adverse, 'adverse_reasons')
    register_markdown('favorable-register.md', 'Complete favorable register', favorable, 'favorable_reasons')
    with (OUT / 'paired-costs.csv').open('w', newline='') as stream:
        keys = ['instance', 'base_class', 'cand_class', 'base_wall', 'cand_wall', 'wall_delta', 'base_solver_time',
                'cand_solver_time', 'solver_time_delta', 'base_killed', 'cand_killed', 'base_rc', 'cand_rc', 'base_nodes',
                'cand_nodes', 'nodes_delta', 'strict_raw', 'strict_csv']
        writer = csv.DictWriter(stream, fieldnames=keys)
        writer.writeheader()
        for pair in all_pairs:
            row = {'instance': pair['instance'], 'wall_delta': pair['cost']['wall_delta'], 'solver_time_delta': pair['cost']['solver_time_delta'],
                   'nodes_delta': pair['quality']['nodes_delta'], 'strict_raw': pair['strict_slowdown']['raw'], 'strict_csv': pair['strict_slowdown']['csv']}
            for a in ARMS:
                for k in ('class', 'wall', 'solver_time', 'killed', 'rc', 'nodes'):
                    row[a + '_' + k] = pair[a][k]
            writer.writerow(row)
    tails = [{'instance': r['name'], 'arm': r['arm'], 'class': parsed[r['arm']][r['name']]['class'], 'wall': r['wall'],
              'solver_time': r['solver_time'], 'rc': r['rc'], 'killed': r['killed'], 'status': r['status'],
              'output_tail': r.get('output_tail'), 'tail_available': 'output_tail' in r}
             for r in records if r['killed'] or r['rc'] != 0 or 'output_tail' in r or r['wall'] > run['time_limit']]
    save('all-overlimit-process-tails.json', tails)
    both_large = [r for r in all_pairs if r['cost']['wall_delta'] > 5]
    save('added-wall-over5.json', both_large)
    log = (OUT / 'workflow-complete-job.log').read_text()
    progress = re.findall(r'\[(\d+)/1609\] (\S+) (base|cand): (\S+) ([0-9.]+)s', log)
    assert len(progress) == 1609
    assert {int(p[0]) for p in progress} == set(range(1, 1610))
    assert {p[1] for p in progress} == set(names) and all(p[2] == 'cand' for p in progress)
    log_differences = []
    for _, n, a, status, wall in progress:
        r = by_pair[(n, a)]
        expected_status = str(r['status'])
        if status != expected_status or wall != f"{r['wall']:.1f}":
            log_differences.append({'name': n, 'status_log': status, 'status_raw': expected_status, 'wall_log': wall, 'wall_raw': r['wall']})
    assert not log_differences, log_differences
    save('workflow-log-reconciliation.json', {'candidate_progress_records': len(progress), 'base_progress_records': 0,
                                               'raw_status_and_one_decimal_wall_exact': True,
                                               'full_job_archive_required': True,
                                               'gh_run_view_log_omits_benchmark_stdout': True,
                                               'archived_full_job_contains_benchmark_stdout': True})
    arithmetic = {'scope': 'PRELIMINARY / UNACCEPTED; no official DATA vote, ROOT performance judgment, admission, or speed recommendation',
                  'independent_csv_fields_checked_including_names': field_count, 'independent_csv_fields_excluding_names': field_count - len(names),
                  'raw_records_classified': len(records), 'raw_records_classified_per_arm': {a: len(parsed[a]) for a in ARMS},
                  'csv_serialization_exact': csv_exact, 'canonical_summary_exact': True,
                  'classes': summary['classes'], 'finished': {a: sum(parsed[a][n]['class'] in FINISHED for n in names) for a in ARMS},
                  'gained': gained, 'lost': lost, 'borderline_flips': calc['full']['borderline_flips'],
                  'raw_charged_SGM': dict(zip(ARMS, summary['sgm'])),
                  'raw_charged_SGM_ratio': summary['sgm'][1] / summary['sgm'][0],
                  'rounded_CSV_charged_SGM': rounded_sgm, 'rounded_CSV_charged_SGM_ratio': rounded_sgm['cand'] / rounded_sgm['base'],
                  'both_finished_count': len(both_finished), 'raw_both_finished_SGM': raw_both_sgm,
                  'rounded_CSV_both_finished_SGM': rounded_both_sgm, 'strict_slowdowns_CSV': strict,
                  'strict_slowdowns_raw': [r['instance'] for r in all_pairs if r['strict_slowdown']['raw']],
                  'wrong_identities': summary['wrong'], 'error_identities': [r['instance'] for r in all_pairs if any(r[a]['class'] == 'error' for a in ARMS)],
                  'candidate_only_wrong_identities': new_wrong, 'candidate_only_error_identities': new_error,
                  'positive_uncapped_wall_pairs': sum(r['cost']['wall_delta'] > 0 for r in all_pairs),
                  'negative_uncapped_wall_pairs': sum(r['cost']['wall_delta'] < 0 for r in all_pairs),
                  'added_wall_over5': [r['instance'] for r in both_large], 'adverse_union': len(adverse), 'favorable_union': len(favorable),
                  'adverse_reason_counts': dict(collections.Counter(reason for r in adverse for reason in r['adverse_reasons'])),
                  'favorable_reason_counts': dict(collections.Counter(reason for r in favorable for reason in r['favorable_reasons'])),
                  'uncapped_wall_totals': {a: math.fsum(parsed[a][n]['wall'] for n in names) for a in ARMS},
                  'reported_solver_time_totals': {a: math.fsum(parsed[a][n]['solver_time'] for n in names if finite(parsed[a][n]['solver_time']) is not None) for a in ARMS},
                  'missing_reported_solver_times': {a: sum(finite(parsed[a][n]['solver_time']) is None for n in names) for a in ARMS},
                  'raw_keys': dict(collections.Counter(k for r in records for k in r)),
                  'process_populations': {a: dict(collections.Counter(str((parsed[a][n]['rc'], parsed[a][n]['killed'], parsed[a][n]['status'])) for n in names)) for a in ARMS},
                  'quality_populations': {'both_limit': quality_summary(both_limit), 'any_limit': quality_summary(quality)},
                  'LP_feature_runtime_RSS_activation_data': 'unknown; never zero-filled',
                  'preliminary_rule_arithmetic': {'net_finished_positive': bool(gained and len(gained) > len(lost)),
                      'raw_net_finished': len(gained) - len(lost),
                      'clear_gained': [n for n in gained if n not in calc['full']['borderline_flips']],
                      'clear_lost': [n for n in lost if n not in calc['full']['borderline_flips']],
                      'clear_net_finished': sum(n not in calc['full']['borderline_flips'] for n in gained) -
                                            sum(n not in calc['full']['borderline_flips'] for n in lost),
                      'full_ratio_at_most_1_01': rounded_sgm['cand'] / rounded_sgm['base'] <= 1.01,
                      'official_vote': None, 'ROOT_judgment': None, 'admission': False},
                  'self_comparison_context': calc['self_comparison']}
    save('arithmetic.json', arithmetic)
    save('reconciliation.json', {'independent_classification': 'PASS', 'independent_CSV_all_fields': 'PASS',
                                 'independent_summary_all_fields': 'PASS', 'normal_harness_three_outputs_exact': 'PASS',
                                 'normal_calculator_full_metrics_reconciled': 'PASS', 'BASE_identity': 'PASS',
                                 'workflow_progress_all_candidate_records': 'PASS', 'new_wrong': new_wrong, 'new_error': new_error,
                                 'official_DATA_review': 'NOT PERFORMED', 'report_publication_gate': 'PENDING', 'ROOT_judgment': 'PENDING'})
    print(json.dumps({key: arithmetic[key] for key in ('raw_records_classified', 'finished', 'lost', 'borderline_flips',
        'rounded_CSV_charged_SGM_ratio', 'strict_slowdowns_CSV', 'added_wall_over5', 'adverse_union', 'favorable_union',
        'candidate_only_wrong_identities', 'candidate_only_error_identities')}))

if __name__ == '__main__':
    main()
