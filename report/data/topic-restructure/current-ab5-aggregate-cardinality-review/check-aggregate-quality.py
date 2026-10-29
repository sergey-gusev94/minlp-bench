#!/usr/bin/env python3
"""Bind completed numeric review and the owner's single layout-only change."""

import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


W = Path('/home/sgusev/worktrees/minlp-campaign-report')
C = Path('/home/sgusev/work/minlp-campaign')
OUTDIR = C / 'topic-restructure/next-data-current-ab5-aggregate-cardinality'
PREP = OUTDIR / 'aggregate-quality-preparation.json'
PREP_SHA = '0e391f7361d268fefcbad753f20f19169ac56c35fb045a8e28f6b203797846da'
EXPECTED_HEAD = '99122728e90de00e10bf9f069c4820e19a1668c0'
E = W / 'report/data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence'
Q = W / 'report/data/topic-restructure/current-ab5-aggregate-cardinality-review'
OUT = OUTDIR / 'aggregate-quality-review.json'
checks = []
findings = []
inputs = {}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bind(path):
    path = Path(path)
    value = sha(path)
    inputs[str(path)] = value
    return {'path': str(path), 'sha256': value}


def load(path):
    bind(path)
    return json.loads(path.read_text())


def check(label, condition, details=None):
    item = {'check': label, 'pass': bool(condition)}
    if details is not None:
        item['details'] = details
    checks.append(item)
    if not condition:
        findings.append(item)


def head():
    return subprocess.check_output(['git', '-C', str(W), 'rev-parse', 'HEAD'], text=True).strip()


start_head = head()
check('LIVE parent HEAD', start_head == EXPECTED_HEAD, start_head)
check('preparation 0e391f73 unchanged', sha(PREP) == PREP_SHA)
p = load(PREP)
paths = {
    'checklist': E / 'checklist.json',
    'peer': Q / 'external-preparation/integer-aggregate-row/peer-review.json',
    'accepted': E / 'accepted-final-packet-v1.json',
    'canonical_root': E / 'decision-delegated-final-40822514230-v2.json',
    'canonical_quality': E / 'authority/root-paired-limit-quality-v1.json',
    'saved_csv': W / 'report/data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/40822514230/instances.csv',
    'analysis': E / 'analysis.json',
}
live_bindings = {}
for key, path in paths.items():
    live_bindings[key] = bind(path)
    check('copied ' + key + ' matches checked preparation', sha(path) == p['bindings'][key]['sha256'])
checklist = load(paths['checklist'])
peer = load(paths['peer'])
root = load(paths['canonical_root'])
accepted = load(paths['accepted'])
check('measured source remains e304 OFF/default OFF/no override',
      root['candidate'] == accepted['candidate'] == p['measured_authority']['candidate']
      and root['recommendation'] == root['protocol_default'] == accepted['accepted_recommendation'] == 'off'
      and root['explicit_override'] is False)
check('existing full848 peer carried forward unchanged', peer['result'] == 'PASS' and peer['failed_checks'] == 0
      and peer['comparison_counts']['cohort_rows'] == 848 and peer['comparison_counts']['adverse_direction_rows'] == 317)

layout_path = Q / 'owner-layout-deltas.json'
layout = load(layout_path)
check('one owner layout change only', len(layout['changes']) == 1)
change = layout['changes'][0]
check('layout change targets only measured results prose', change['path'] == str((E / 'results.tex').relative_to(W)))
before = change['before']
after = change['after']
check('layout adds only a ragged-right group and paragraph terminator',
      after == '\\begingroup\\raggedright\n' + before.rstrip('\n') + '\\par\n\\endgroup\n\n')
live_results = (E / 'results.tex').read_text()
check('layout replacement occurs once', live_results.count(after) == 1)
restored = live_results.replace(after, before, 1)
frozen_results = E / 'authority/frozen-external-results.tex'
bind(frozen_results)
check('exact full reversal recovers frozen preferred results bytes', restored.encode() == frozen_results.read_bytes())
preferred = []
for external, expected in checklist['output_hash_manifest'].items():
    path = E / Path(external).name
    item = bind(path)
    if path.name == 'results.tex':
        recovered_hash = hashlib.sha256(restored.encode()).hexdigest()
        check('results preferred hash recovered by exact reversal', recovered_hash == expected == sha(frozen_results))
        item['recovered_frozen_sha256'] = recovered_hash
        item['owner_layout_only'] = True
    else:
        check('literal preferred output ' + path.name, sha(path) == expected)
    preferred.append(item)
check('fifteen literal outputs and one reversible prose layout', len(preferred) == 16)

# These bytes preserve all completed canonical/CSV/printed numerical checks.
for key, filename in [('quality_table', 'quality.tex'), ('quality_summary', 'quality-summary.tex')]:
    check(filename + ' unchanged after initial direct numeric checks', sha(E / filename) == p[key]['binding']['sha256'])
cohort_path = E / 'cohort.tex'
check('848 table exact peer-reviewed bytes', sha(cohort_path) == p['exposure848_table']['binding']['sha256'])
name_lines = []
for number, line in enumerate(cohort_path.read_text().splitlines(), 1):
    match = re.match(r'\\path\{([^}]+)\}', line)
    if match:
        name_lines.append((match[1], number))
check('848 names exactly once without scalar recheck', len(name_lines) == len({name for name, line in name_lines}) == 848)
check('848 first and last coverage boundaries retained', name_lines[0] == ('4stufen', 18) and name_lines[-1] == ('windfac', 865))
check('both inside-loss anchors retained', ('blend480', 83) in name_lines and ('fo8', 262) in name_lines)

followup_path = E / 'source-follow-up/manifest-follow-up-v3.json'
followup = load(followup_path)
check('v3 followup saved metadata binding 802a5cde', sha(followup_path) == '802a5cde1f053177c854b2aa2cfe57afa4765d0bbf465f942c8c0c633bd278fa')
check('a61 publication has its own pending performance role',
      followup['candidate'] == 'a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7'
      and followup['new_comparison']['run_id'] == 40848954543
      and followup['new_comparison']['performance_result'] is None
      and followup['new_comparison']['performance_recommendation'] is None
      and 'e304/run40822514230 accepted OFF only' in followup['previous_completed_measured_feature_result'])

# Inspect literal document-placement directives, not mathematical content.
occurrences = []
edges = []


def walk(path, chain):
    if path in chain:
        raise RuntimeError('cyclic TeX includes')
    occurrences.append(path)
    bind(path)
    for number, body in enumerate(path.read_text().splitlines(), 1):
        body = re.sub(r'(?<!\\)%.*', '', body)
        for match in re.finditer(r'\\(?:input|include)\{([^}]+)\}', body):
            target = W / 'report' / match[1]
            if not target.suffix:
                target = target.with_suffix('.tex')
            if target.is_file():
                edges.append({'from': str(path.relative_to(W)), 'line': number, 'to': str(target.relative_to(W))})
                walk(target, chain + [path])


walk(W / 'report/main.tex', [])
counts = Counter(occurrences)
for filename in ('results.tex', 'summary.tex', 'cohort.tex', 'quality-summary.tex', 'quality.tex'):
    check('active ' + filename + ' included once', counts[E / filename] == 1)
generated = [edge for edge in edges if edge['to'].startswith('report/features/generated/scip-integer-aggregate-row/')]
check('no current generated-table duplicate', not generated)
active_edges = [edge for edge in edges if edge['to'].startswith(str(E.relative_to(W)))
                or edge['to'] in ('report/topics/integer-aggregate-row.tex', 'report/results/scip-integer-aggregate-row.tex')]

pdf = W / 'report/main.pdf'
pdf_binding = bind(pdf)
final_head = head()
check('HEAD unchanged during final binding', final_head == start_head == EXPECTED_HEAD, final_head)

result = {
    'status': 'PASS' if not findings else 'FAIL',
    'kind': 'Aggregate LIVE quality review with completed numeric evidence carried across one reversible prose layout change',
    'worktree': str(W), 'head': start_head, 'final_head': final_head, 'run': 40822514230,
    'scope': 'Read-only report/custody checks. No raw, formulas, source, guard/math review, tests, metrics/calculator execution, solver, report edits or PDF build. Initial direct 317-row/18-summary numeric and PDF checks were completed before the owner layout change; final binding does not repeat them. Existing full848 peer is carried forward with table hash/count/boundaries only.',
    'preparation': bind(PREP), 'checker': bind(Path(__file__)), 'live_bindings': live_bindings,
    'preferred_outputs': preferred, 'owner_layout': {'binding': bind(layout_path), 'changes': layout['changes'],
                                                   'full_reversal_recovers_frozen_bytes': restored.encode() == frozen_results.read_bytes()},
    'carried_initial_direct_checks': {
        'initial_head': EXPECTED_HEAD,
        'canonical_saved_CSV_sense_reference_checks': 'All317 directions match preparation0e391f73, canonical saved labels/senses/both references and official CSVceb58926; no omitted/duplicate direction or missing-to-zero change.',
        'quality_directions': 317, 'adverse_cases': 300, 'worse_incumbents': 32, 'weaker_bounds': 285,
        'overlap': 17, 'inside848_adverse_cases': 188, 'outside848_adverse_cases': 112,
        'displayed_nonname_quality_cells': 2219, 'summary_rows': 18, 'summary_numeric_cells': 36,
        'own_complete_printed_quality_check': {'pdf_sha256': '4b8362c963bb96e2cb7e6d03601a273d4e910836709f01a25b4bd46f984add19', 'rows': 317, 'differences': 0},
        'independent_complete_printed_quality_and_summary_check': {'reviewer': '/root/local_environment/decision16_check/quality_tables/alias_quality',
            'pdf_sha256': '7c63fd1ad6a6f720dc5425397acffd1e8e443f0a9b956adb11650154f94f1395', 'stable_during_both_reads': True, 'differences': 0},
        'quality_table': {'number': '19.13', 'physical_pages': [305, 306, 307, 308, 309, 310],
                          'printed_pages': [298, 299, 300, 301, 302, 303], 'row_counts': [3, 64, 70, 59, 70, 51],
                          'continuation_headers': 'present on all six pages'},
        'summary_table': {'number': '19.12', 'physical_page': 305, 'printed_page': 298},
        'missing_reference_cases': p['quality_table']['missing_ref_primal'],
        'missing_scalar_entries': p['quality_table']['missing_scalar_entries'],
        'all_nine_summary_means_worsen': True, 'saved_availability': p['saved_availability'],
        'positive_bound_observation': p['positive_bound_observation'],
    },
    'exposure848_carry': {**p['exposure848_table'], 'existing_peer': p['peer_prior_full848_authority'],
                          'scalar_review_repeated': False,
                          'printed_boundary_anchors': [{'instance': '4stufen', 'physical_page': 289, 'printed_page': 282},
                              {'instance': 'blend480', 'physical_page': 290, 'printed_page': 283},
                              {'instance': 'fo8', 'physical_page': 293, 'printed_page': 286},
                              {'instance': 'windfac', 'physical_page': 301, 'printed_page': 294}]},
    'active_include_edges': active_edges, 'generated_duplicate_edges': generated,
    'separate_followup': {'binding': bind(followup_path), 'candidate': followup['candidate'],
                          'source_status': followup['source_status'], 'new_comparison': followup['new_comparison'],
                          'previous_completed_result': followup['previous_completed_measured_feature_result'],
                          'guard_math_review': 'outside this review scope'},
    'current_pdf_binding_only': {**pdf_binding, 'numeric_checks_repeated': False,
                                 'scope': 'Owner final build may continue. This hash identifies bytes observed at final binding; it is separate from the stable printed snapshots numerically checked above. Final owner layout/rendering signoff is not inferred.'},
    'checks': checks, 'findings': findings, 'input_sha256': inputs,
}
OUT.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'findings': findings,
                  'receipt': str(OUT), 'receipt_sha256': sha(OUT), 'checker_sha256': sha(Path(__file__)),
                  'current_pdf_binding_only_sha256': pdf_binding['sha256']}, indent=2))
raise SystemExit(bool(findings))
