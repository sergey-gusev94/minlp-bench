"""Saved-data-only functional repair loss/slowdown and paired-limit quality audit.

Run only after the completed run has been downloaded. No solver, harness,
report-calculator or network import is used. The output is review evidence.
"""
from pathlib import Path
from fractions import Fraction
import collections
import csv
import hashlib
import json
import math

WORK = Path('/home/sgusev/work/minlp-campaign/functional-repair')
DATA = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-functional-repair/40571357218')
RAW = Path('/home/sgusev/work/minlp-campaign/downloads/40571357218/bench-40571357218/results.jsonl')
METADATA = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
FULL = Path('/home/sgusev/repo/minlp-bench/sets/full.txt')
FINISHED = {'solved', 'unverified'}


def finite(value):
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) else None


def tolerance(value):
    return 1e-6 + 1e-4 * max(1.0, abs(value))


def compare(base, cand):
    # Lower is better. Missing is worse than a finite value.
    if base is None or cand is None:
        return int(base is None) - int(cand is None)
    return 1 if cand < base - tolerance(base) else -1 if cand > base + tolerance(base) else 0


def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= tolerance(b):
        return 0.0
    return 1.0 if a * b < 0 else abs(a - b) / max(abs(a), abs(b))


def main():
    inputs = [DATA/'run.json', DATA/'instances.csv', DATA/'summary.json', RAW,
              METADATA, FULL, WORK/'affected.txt', WORK/'pure-integer-focus.txt', Path(__file__)]
    for path in inputs:
        if not path.is_file():
            raise SystemExit(f'Completed-run input missing: {path}')
    run = json.loads((DATA/'run.json').read_text())
    assert run['solver'] == 'discopt' and run['set'] == 'full' and run['time_limit'] == 60
    assert run['arms']['cand']['sha'] == '6bdece656942eb755e4657dfc6ae60424de5ac58'
    assert run['arms']['cand']['opts'] == {'DISCOPT_FUNCTIONAL_REPAIR': '1'}
    rows = list(csv.DictReader((DATA/'instances.csv').open()))
    refs = {r['name']: r for r in csv.DictReader(METADATA.open(), delimiter=';')}
    raw = {}
    for line, text in enumerate(RAW.read_text().splitlines(), 1):
        value = json.loads(text)
        key = value['name'], value['arm']
        assert key not in raw
        raw[key] = {'record': value, 'line': line}
    assert len(rows) == 1609 and len(raw) == 3218
    assert set(raw) == {(r['instance'], arm) for r in rows for arm in ['base', 'cand']}

    full = set(FULL.read_text().split())
    declared = set((WORK/'affected.txt').read_text().split())
    focus = set((WORK/'pure-integer-focus.txt').read_text().split())
    expected = {name for name in full if int(refs[name]['nvars']) <= 512
                and int(refs[name]['ncons']) <= 1024
                and int(refs[name]['nbinvars']) + int(refs[name]['nintvars']) > 0}
    expected_focus = {name for name in expected if int(refs[name]['ncontvars']) == 0}
    assert len(declared) == 647 and len(focus) == 112
    assert declared == expected and focus == expected_focus
    assert declared <= {r['instance'] for r in rows}

    def evidence(row):
        name = row['instance']
        return {'instance': name, 'affected': name in declared, 'focus': name in focus,
                'sense': refs[name]['objsense'], 'csv': row,
                'raw': {arm: raw[(name, arm)] for arm in ['base', 'cand']}}

    gains = [r for r in rows if r['cand_class'] in FINISHED and r['base_class'] not in FINISHED]
    losses = [r for r in rows if r['base_class'] in FINISHED and r['cand_class'] not in FINISHED]
    borderline = [r['instance'] for r in gains + losses if any(
        r[arm+'_class'] in FINISHED and Fraction(r[arm+'_time']) > 55 for arm in ['base', 'cand'])]
    severe = [r for r in rows if Fraction(r['cand_time']) > 2 * Fraction(r['base_time'])
              and Fraction(r['cand_time']) - Fraction(r['base_time']) > 5]
    severe_raw = [r for r in rows if raw[(r['instance'], 'cand')]['record']['wall']
                  > 2 * raw[(r['instance'], 'base')]['record']['wall']
                  and raw[(r['instance'], 'cand')]['record']['wall']
                  - raw[(r['instance'], 'base')]['record']['wall'] > 5]
    exceptions = [r for r in rows if r['base_class'] in {'wrong', 'error'}
                  or r['cand_class'] in {'wrong', 'error'}]
    common_changes = [r for r in rows if r['base_class'] in FINISHED and r['cand_class'] in FINISHED
                      and any(r['base_'+k] != r['cand_'+k] for k in ['status', 'objective', 'bound', 'nodes'])]

    def limits(selected):
        chosen = [r for r in selected if r['base_class'] == r['cand_class'] == 'limit']
        known = [r for r in chosen if finite(r['ref_primal']) is not None]
        changes = {'incumbent': collections.Counter(), 'bound': collections.Counter()}
        altered = []
        values = {}
        for row in chosen:
            name = row['instance']
            sign = -1 if refs[name]['objsense'] == 'max' else 1
            values[name] = {}
            for arm in ['base', 'cand']:
                rec = raw[(name, arm)]['record']
                def orient(value):
                    value = finite(value)
                    return None if value is None else sign * value
                values[name][arm] = (orient(rec.get('objective')), orient(rec.get('bound')))
            bobj, bbnd = values[name]['base']; cobj, cbnd = values[name]['cand']
            obj_change = compare(bobj, cobj)
            bnd_change = compare(None if bbnd is None else -bbnd,
                                 None if cbnd is None else -cbnd)
            for category, a, b, change in [('incumbent', bobj, cobj, obj_change),
                                          ('bound', bbnd, cbnd, bnd_change)]:
                changes[category]['missing' if a is None and b is None
                                  else 'better' if change > 0 else 'worse' if change < 0 else 'same'] += 1
            if obj_change or bnd_change:
                altered.append({**evidence(row), 'incumbent_change': obj_change, 'bound_change': bnd_change})
        mean = lambda xs: sum(xs)/len(xs) if xs else None
        def oriented_ref(row):
            value = finite(row['ref_primal'])
            return -value if refs[row['instance']]['objsense'] == 'max' else value
        result = {'instances': len(chosen), 'with_reference': len(known),
                  'incumbents': [sum(values[r['instance']][a][0] is not None for r in chosen) for a in ['base','cand']],
                  'final_gap': [mean([gap(*values[r['instance']][a]) for r in chosen]) for a in ['base','cand']],
                  'primal_gap': [mean([gap(values[r['instance']][a][0], oriented_ref(r)) for r in known]) for a in ['base','cand']],
                  'dual_gap': [mean([gap(values[r['instance']][a][1], oriented_ref(r)) for r in known]) for a in ['base','cand']],
                  'incumbent_change': {k: changes['incumbent'][k] for k in ['better','worse','same','missing']},
                  'bound_change': {k: changes['bound'][k] for k in ['better','worse','same','missing']},
                  'changed_rows': altered}
        return result

    output = {'run': '40571357218', 'candidate': run['arms']['cand']['sha'],
              'scope': 'Independent saved-data cohort/loss/actual-wall/paired-limit audit; no solver executions, no SGM or default recommendation.',
              'cohort': {'affected': len(declared), 'focus': len(focus), 'exact_metadata_rule_matches': True},
              'gains': [evidence(r) for r in gains], 'losses': [evidence(r) for r in losses], 'borderline': borderline,
              'severe_actual_serialized_csv_all_classes': [evidence(r) for r in severe],
              'severe_raw_unrounded_wall_all_classes': [evidence(r) for r in severe_raw],
              'wrong_error': [evidence(r) for r in exceptions],
              'changed_common_finished': [evidence(r) for r in common_changes],
              'paired_limits': {'full': limits(rows),
                                'affected': limits([r for r in rows if r['instance'] in declared]),
                                'focus': limits([r for r in rows if r['instance'] in focus])},
              'sha256': {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in inputs}}
    summary = json.loads((DATA/'summary.json').read_text())
    for key, value in summary['limits'].items():
        computed = output['paired_limits']['full'][key]
        if isinstance(value, list):
            assert all(a == b or (a is not None and b is not None and abs(a-b) <= 1e-12)
                       for a, b in zip(value, computed)), (key, value, computed)
        else:
            assert value == computed, (key, value, computed)
    (WORK/'decision-quality.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({k: v for k, v in output.items() if k not in ['sha256', 'paired_limits']}, indent=2))
    print('Paired-limit summary matches every retained summary value.')


if __name__ == '__main__':
    main()
