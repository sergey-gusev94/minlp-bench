from pathlib import Path
import hashlib
import json
import re

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-telemetry-diagnostic-20261031'
O = B / 'discopt-telemetry-intake-20261031/results-review'
H = Path('/home/sgusev/repo/minlp-bench')
checks = []


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ck(name, value):
    checks.append({'check': name, 'pass': bool(value)})
    assert value, name


selection = json.loads((P / 'cohort-selection.json').read_text())
ck('frozen rule hash', sha((P / 'cohort-rule.json').read_bytes()) == selection['rule_sha256'])
for name, expected in selection['input_bindings'].items():
    path = Path(name) if Path(name).is_absolute() else H / name
    ck('original selection input ' + name, sha(path.read_bytes()) == expected)
norm_lines = (B / 'discopt-affine-correction-results-41205577690/paired-normalized.jsonl').read_bytes().splitlines(keepends=True)
old_lines = (B / 'discopt-affine-correction-run-identity-20261031/artifact/results.jsonl').read_bytes().splitlines(keepends=True)
rows = [json.loads(line) for line in norm_lines]
ck('frozen1609 normalized names', len(rows) == len({row['instance'] for row in rows}) == 1609)
for entry in selection['selected']:
    row = entry['row']
    line = norm_lines[entry['normalized_line'] - 1]
    ck('selected normalized bytes ' + row['instance'], sha(line) == entry['normalized_line_sha256'] and json.loads(line) == row)
    for arm in ['base', 'cand']:
        line = old_lines[row[arm + '_line'] - 1]
        old = json.loads(line)
        ck('selected original arm ' + row['instance'] + '/' + arm,
            sha(line) == row[arm + '_line_sha256'] and old['name'] == row['instance'] and old['arm'] == arm)

# Re-derive the observed, non-fallback selection directly from the prose rule.
errors = sorted((row for row in rows if row['cand_class'] == 'error'), key=lambda row: row['instance'])
selected = []
for warning in [True, False]:
    eligible = [row for row in errors if row['cand_wall'] < 5 and row['cand_warning'] is warning
                and row['instance'] not in {r['instance'] for r in selected}]
    ck('two early slots available ' + str(warning), len(eligible) >= 2)
    selected.extend(eligible[:2])
near = [row for row in errors if row['cand_wall'] >= 50 and row['instance'] not in {r['instance'] for r in selected}]
ck('near-cap stratum available', bool(near))
first = near[0]
selected.append(first)
def prefix(name):
    match = re.match('[A-Za-z]+', name)
    return match.group() if match else name[0]
distinct = [row for row in near if prefix(row['instance']) != prefix(first['instance'])]
ck('distinct near-cap prefix available', bool(distinct))
selected.append(distinct[0])
feasible = sorted((row for row in rows if row['cand_status'] == 'feasible' and row['cand_class'] == 'limit'), key=lambda row: row['instance'])
for label, predicate in [('formerly finished', lambda row: row['base_class'] in {'solved', 'unverified'}),
                         ('both limit', lambda row: row['both_limit'])]:
    eligible = [row for row in feasible if predicate(row) and row['instance'] not in {r['instance'] for r in selected}]
    ck('feasible stratum available ' + label, bool(eligible))
    selected.append(eligible[0])
chosen = sorted(row['instance'] for row in selected)
ck('independent exact frozen eight-case selection', chosen == [entry['row']['instance'] for entry in selection['selected']])
(O / 'selection-check-result.json').write_text(json.dumps({'status': 'PASS', 'checks': checks,
    'check_count': len(checks), 'chosen_names': chosen, 'fallback_used': False,
    'no_new_result_used_for_selection': True}, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'checks': len(checks), 'cases': len(chosen), 'fallback': False}))
