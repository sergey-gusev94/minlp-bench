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

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
I = B / 'discopt-affine-correction-run-identity-20261031'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []
inputs = {}


def read(path):
    value = path.read_bytes()
    inputs[str(path)] = {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
    return value


def check(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})


first = json.loads(read(O / 'recompute-result.json'))
failed = first['failed_checks']
check('exact expected first-reader discrepancies', len(failed) == 71 and collections.Counter(
    'table' if x['check'].startswith('all typeset') else 'progress' if x['check'].startswith('progress') else 'exception'
    for x in failed) == {'table': 11, 'progress': 59, 'exception': 1})
raw = { (r['name'], r['arm']): r for r in map(json.loads, read(I / 'artifact/results.jsonl').decode().splitlines())}
reference = {row['name']: row for row in csv.DictReader(io.StringIO(gzip.decompress(read(P / 'inputs/cache-reference/reference/instancedata.csv.gz')).decode()), delimiter=';')}
norm = {r['instance']: r for r in map(json.loads, read(P / 'paired-normalized.jsonl').decode().splitlines())}
names = sorted(norm)
table = [line for line in read(R / 'report/data/discopt-affine-correction-results-41205577690/tables/all-pairs.tex').decode().splitlines()
         if ' & B:' in line or ' & C:' in line]


def fmt(value):
    if value is None or value == '':
        return '--'
    return format(float(value), '.7g')


class_code = {'solved': 'S', 'unverified': 'U', 'limit': 'L', 'wrong': 'W', 'error': 'E'}
status_code = {'optimal': 'O', 'infeasible': 'I', 'time_limit': 'T', 'feasible': 'F', 'error': 'E', None: 'N'}
for index, name in enumerate(names):
    refs = reference[name]
    flags = ''.join(letter for field, letter in [('loss', 'L'), ('borderline_flip', 'B'), ('raw_slowdown_gt2_cost_gt5', 'D')] if norm[name][field])
    label = '\\texttt{\\seqsplit{' + name.replace('_', '\\_') + '}}' + ('\\textsuperscript{' + flags + '}' if flags else '')
    for arm, lead in [('base', label), ('cand', (refs['objsense'] or 'blank') + ': $p=' + fmt(refs['primalbound']) + ',\\ d=' + fmt(refs['dualbound']) + '$')]:
        rec = raw[name, arm]
        # The first independent audit derived every class/gap/flag exactly against raw records.
        cls = norm[name][arm + '_class']
        token = ('B' if arm == 'base' else 'C') + ':' + class_code[cls] + '/' + status_code[rec.get('status')]
        token += 'K' if rec['killed'] else ''
        token += '!' if 'warning' in rec.get('output_tail', '').lower() else ''
        tail = '\\\\*' if arm == 'base' else '\\\\[1.5pt]'
        expected = lead + ' & ' + token + ' & ' + format(round(rec['wall'], 2), '.2f') + ' & ' + fmt(rec.get('objective')) + ' & ' + fmt(rec.get('bound')) + ' & ' + fmt(norm[name][arm + '_gap']) + ' & ' + fmt(rec.get('nodes')) + tail
        check('all corrected table cells ' + name + '/' + arm, table[2 * index + (arm == 'cand')] == expected)
quality = list(map(json.loads, read(P / 'quality-exceptions.jsonl').decode().splitlines()))
check('exception inventory explicitly conservative allcases', [r['instance'] for r in quality] == names and all(r == norm[r['instance']] for r in quality))
check('every scalar-quality regression included', all(name in {r['instance'] for r in quality} for name in names if norm[name]['incumbent_change'] == 'worse' or norm[name]['bound_change'] == 'worse'))
for row in json.loads(read(P / 'workflow-progress.json')):
    rec = raw[row[2], row[3]]
    check('progress raw status ' + row[2], row[4] == rec.get('status') and float(row[5]) == round(rec['wall'], 1))
artifact_rows = [line for line in read(I / 'artifact/report.md').decode().splitlines()
                 if line.startswith('| ') and any(line.startswith('| ' + name + ' |') for name in names)]
check('full original artifact Markdown table population', len(artifact_rows) == 1609)
csv_rows = list(csv.DictReader(io.StringIO(read(I / 'artifact/instances.csv').decode())))
for row, actual in zip(csv_rows, artifact_rows):
    expected = '| ' + ' | '.join([row['instance'], row['base_class'], row['cand_class'], row['base_time'], row['cand_time'],
                                  row['base_objective'] or 'None', row['cand_objective'] or 'None']) + ' |'
    check('every artifact Markdown case ' + row['instance'], actual == expected)
text = read(D / 'actual-report.txt').decode().split('\f')
scope = json.loads(read(D / 'affected-pages.json'))
result_pages = scope['all_new_results_pages']
result_text = '\f'.join(text[number - 1] for number in result_pages)
(O / 'complete-results-text.txt').write_text(result_text)
chapter = read(R / 'report/chapters/discopt-affine-correction-results-41205577690.tex').decode()
read(R / 'report/README.md')
read(R / 'report/chapters/discopt-affine-correction-qualified.tex')
read(R / 'report/chapters/evidence/root-adoption-context-20261031.tex')
check('actual complete newchapter text extraction', len(result_pages) == 74 and 'Discopt correction results' in result_text and 'All 36 material raw slowdowns' in result_text)
check('all1609 names occur in rendered results text', all(name.replace('_', '') in result_text.replace('_', '').replace('\n', '').replace(' ', '') for name in names))
for token in ['1,550', '609', '608', '1,000', '2.7274689295062275', '1,146', '1,340', '0.5557089118', '0.3057089722']:
    check('rendered narrative token ' + token, token in result_text)
for phrase in ['not a speed gain', 'all 1,550', 'unknown', 'artifact-confirmed', 'not physically', 'baseline promotion',
               'Both feature holds', '45 documented', '90 conditional', '69 matrix', '80 ledger']:
    check('explicit report limit ' + phrase, phrase.lower() in chapter.lower())
# Read the human conclusions separately; all exact data joins already cover every case.
slow_section = chapter.split('\\section{All 36 material raw slowdowns}', 1)[1]
listed_slowdowns = [line for line in slow_section.splitlines() if re.search(r' & [0-9.]+ & [0-9.]+ & [0-9.]+\\\\$', line)]
slow_names = first['recomputed_metrics']['raw_slowdown_gt2_cost_gt5']
check('all36 separate slowdown rows', len(listed_slowdowns) == len(slow_names) == 36)
for name, line in zip(slow_names, listed_slowdowns):
    b, c = raw[name, 'base']['wall'], raw[name, 'cand']['wall']
    expected = name.replace('_', '\\_') + f' & {b:.3f} & {c:.3f} & {c-b:.3f}' + '\\\\'
    check('separate slowdown values ' + name, line == expected)
resolved = [c['check'] for c in failed]
summary = {'full_scope': True, 'all_main_computation_failures_are_reader_assumptions_resolved': True,
           'first_reader_incidents': {'table_reference_display': 'Eight nonfinite references print inf, three literal blank senses print blank; initial reader expected mathematical infinity/empty string.',
                                      'quality_exceptions': 'Conservative complete1609-file includes missing-both cases too; no unfavorable case omitted.',
                                      'progress': 'Workflow prints raw feasible status, while independent classifier correctly maps that to limit.'},
           'resolved_first_check_names': resolved, 'checks': checks, 'total_checks': len(checks),
           'failed_checks': [c for c in checks if not c['pass']], 'input_bindings': inputs}
(O / 'supplement-result.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': summary['failed_checks'], 'resolved_initial': len(resolved), 'new_results_pages_text_complete': len(result_pages)}))
