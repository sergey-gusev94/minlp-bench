#!/usr/bin/env python3
"""Read-only concave quality transcription, coverage and custody review."""

import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


W = Path('/home/sgusev/worktrees/minlp-campaign-report')
C = Path('/home/sgusev/work/minlp-campaign')
OUTDIR = C / 'topic-restructure/next-data-current-ab5-concave'
PREP = OUTDIR / 'concave-quality-preparation.json'
PREP_SHA = 'ad2736272aa3ba038f5f01bc98dd35c83c894309a7ef596761cbfe17065dac50'
EXPECTED_HEAD = '0b7c09b0a7bb7608a91ae983c0179cf18478fce5'
E = W / 'report/data/scip-corrected-ab5d7f0d/scip-concave-cardinality/local/decision-evidence'
Q = W / 'report/data/topic-restructure/current-ab5-concave-review'
OUT = OUTDIR / 'concave-quality-review.json'
inputs = {}
checks = []
findings = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bind(path):
    path = Path(path)
    digest = sha(path)
    inputs[str(path)] = digest
    return {'path': str(path), 'sha256': digest}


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


def fmt(value, digits=10):
    return '---' if value is None or value == '' else format(float(value), f'.{digits}g')


def head():
    return subprocess.check_output(['git', '-C', str(W), 'rev-parse', 'HEAD'], text=True).strip()


def tex_rows(path):
    bind(path)
    rows = []
    for number, body in enumerate(path.read_text().splitlines(), 1):
        match = re.match(r'\\path\{([^}]+)\}', body)
        if match:
            rows.append({'instance': match[1], 'cells': [cell.strip() for cell in body.rstrip('\\ ').split('&')][1:], 'line': number})
    return rows


start_head = head()
check('LIVE parent HEAD', start_head == EXPECTED_HEAD, start_head)
check('external preparation ad273627 unchanged', sha(PREP) == PREP_SHA)
p = load(PREP)
paths = {
    'checklist': E / 'checklist.json', 'handoff': E / 'handoff.json', 'input_manifest': E / 'input-manifest.json',
    'printed_peer': Q / 'external-preparation/scip-concave-cardinality-corrected-40822530083-peer.json',
    'printed_peer_closure': Q / 'external-preparation/scip-concave-cardinality-corrected-40822530083-peer-final-rebind.json',
    'accepted': E / 'accepted-final-packet-v1.json',
    'canonical_root': E / 'decision-delegated-final-40822530083-v1.json',
    'canonical_quality': E / 'authority/root-paired-limit-quality-v1.json',
    'saved_csv': E / 'authority/feature-instances.csv', 'analysis': E / 'analysis.json',
}
live_bindings = {}
for key, path in paths.items():
    live_bindings[key] = bind(path)
    check('copied ' + key + ' equals checked external input', sha(path) == p['bindings'][key]['sha256'])
checklist = load(paths['checklist'])
manifest = load(paths['input_manifest'])
root = load(paths['canonical_root'])
quality = load(paths['canonical_quality'])
analysis = load(paths['analysis'])
peer = load(paths['printed_peer'])
closure = load(paths['printed_peer_closure'])
accepted = load(paths['accepted'])
check('first native 7b1a/AB5 accepted OFF/default OFF/no override',
      root['candidate'] == '7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a'
      and root['recommendation'] == root['numerical_default'] == accepted['accepted_recommendation'] == 'off'
      and root['explicit_default_override'] is False)

preferred = []
for external, expected in checklist['output_hash_manifest'].items():
    path = E / Path(external).name
    preferred.append(bind(path))
    check('literal preferred output ' + path.name, sha(path) == expected)
check('all21 preferred outputs retained', len(preferred) == 21)

# Only portable copies and four measured artifacts are dereferenced. The 76
# original raw/source/proof custody entries remain metadata references only.
safe_bindings = []
for record in manifest['portable_saved_records'].values():
    path = E / 'authority' / Path(record['saved_path']).name
    safe_bindings.append(bind(path))
    check('safe portable copy ' + path.name, sha(path) == record['sha256'])
artifact_bindings = []
for record in manifest['existing_current_run_artifacts'].values():
    path = W / 'report' / record['report_relative_path']
    artifact_bindings.append(bind(path))
    check('existing measured artifact ' + path.name, sha(path) == record['sha256'])
check('33 safe copies and4 artifacts;76 originals stay references',
      len(safe_bindings) == 33 and len(artifact_bindings) == 4
      and len(manifest['input_hash_manifest']) == len(manifest['original_path_retention_map']) == 76)
official_csv = W / 'report/data/scip-corrected-ab5d7f0d/scip-concave-cardinality/40822530083/instances.csv'
check('official CSV matches portable checked CSV', sha(official_csv) == sha(paths['saved_csv']))
with official_csv.open() as handle:
    csv_rows = {row['instance']: (number, row) for number, row in enumerate(csv.DictReader(handle), 2)}

live_quality = tex_rows(E / 'quality.tex')
check('all314 quality directions retained', len(live_quality) == 314)
direction_anchors = []
for index, (actual, expected) in enumerate(zip(live_quality, p['quality_table']['rows'])):
    name = expected['instance']
    kind = expected['kind']
    column = 'objective' if kind == 'Inc.' else 'bound'
    gap = 'primal_gap' if kind == 'Inc.' else 'dual_gap'
    change = 'incumbent_change' if kind == 'Inc.' else 'bound_change'
    saved = quality['all_rows'][name]
    csv_line, row = csv_rows[name]
    cells = [saved['sense'], kind, fmt(row['ref_primal']), fmt(row['base_' + column]), fmt(row['cand_' + column]),
             fmt(saved[gap]['base'], 6), fmt(saved[gap]['cand'], 6)]
    check(f'quality {index + 1} {name} {kind}', actual['instance'] == name and actual['cells'] == expected['expected_cells'] == cells
          and saved['sense'] == expected['sense'] and saved['in_original_cohort'] and saved[change] == 'worse'
          and saved['reference_primal'] == row['ref_primal'] == expected['reference_primal']
          and saved['reference_dual'] == row['ref_dual'] == expected['reference_dual'])
    direction_anchors.append({'instance': name, 'kind': kind, 'tex_line': actual['line'], 'csv_line': csv_line,
                              'canonical_key': f'all_rows.{name}', 'cells': cells})
inc_names = [row['instance'] for row in live_quality if row['cells'][1] == 'Inc.']
bound_names = [row['instance'] for row in live_quality if row['cells'][1] == 'Bound']
check('saved adverse-list membership and order exactly retained', inc_names == [row['instance'] for row in quality['all_worse_incumbents']]
      and bound_names == [row['instance'] for row in quality['all_weaker_bounds']])
check('31 worse incumbents and283 weaker bounds;299 cases and15 overlaps',
      len(inc_names) == 31 and len(bound_names) == 283 and len(set(inc_names) | set(bound_names)) == 299
      and len(set(inc_names) & set(bound_names)) == 15)
check('no duplicate adverse direction', len({(row['instance'], row['cells'][1]) for row in live_quality}) == 314)
summary_lines = (E / 'quality-summary.tex').read_text().splitlines()
for expected in p['quality_summary']['rows']:
    body = summary_lines[expected['external_tex_line'] - 1]
    cells = [cell.strip() for cell in body.rstrip('\\ ').split('&')]
    check('summary ' + expected['scope'] + ' ' + expected['quantity'], cells == [expected['scope'], expected['quantity']] + expected['expected_cells'])
check('full and coverage quality are the same valid observation', quality['summary'] == quality['declared_cohort']
      == analysis['paired_quality_summary'] == analysis['inside_coverage_quality'])
check('outside quality is empty with undefined means', quality['outside_cohort'] == p['quality_summary']['saved_outside']
      and quality['outside_cohort']['instances'] == 0
      and all(quality['outside_cohort'][key] == [None, None] for key in ('final_gap', 'primal_gap', 'dual_gap')))
check('saved scalar availability unchanged', all(not quality[key] for key in ('incumbent_appearances', 'incumbent_disappearances', 'finite_bound_disappearances')))
check('positive optmass observation remains separately retained', sha(E / 'positive-quality.tex') == p['positive_optmass']['table']['sha256']
      and quality['all_rows']['optmass']['incumbent_change'] == 'better')

# Carry the full1609 peer; only table bytes, names/count and boundaries are
# checked here. There is deliberately no full1609 scalar loop.
cohort_path = E / 'cohort.tex'
check('coverage table exact peer-reviewed bytes', sha(cohort_path) == p['coverage1609_table']['binding']['sha256'])
coverage_names = []
for number, body in enumerate(cohort_path.read_text().splitlines(), 1):
    match = re.match(r'\\path\{([^}]+)\}', body)
    if match:
        coverage_names.append((match[1], number))
check('1609 coverage names exactly once', len(coverage_names) == len({name for name, line in coverage_names}) == 1609)
check('coverage boundaries and both losses retained', coverage_names[0] == ('4stufen', 17) and coverage_names[-1] == ('windfac', 1625)
      and ('blend480', 121) in coverage_names and ('fo8', 498) in coverage_names)
check('existing5152 peer and20-check closure remain PASS', peer['status'] == closure['status'] == 'PASS'
      and peer['checks_passed'] == peer['checks_total'] == 5152 and closure['checks_passed'] == 20
      and peer['printed_coverage']['original_coverage_rows'] == 1609)
check('full=coverage metrics valid; outside is empty/null', analysis['full'] == analysis['original1609_coverage']['metrics']
      and analysis['outside_metrics_empty_and_null'] == p['outside_metrics_empty_and_null'])
master_path = W / 'report/data/campaign-decisions/measured-decisions.json'
master = load(master_path)
records = [(index, record) for index, record in enumerate(master) if record.get('feature') == 'scip-concave-cardinality']
check('one native measured record', len(records) == 1)
master_index, record = records[0]
check('meaningful false suppresses duplicate vote without deleting valid metrics',
      record['affected_aggregate_meaningful'] is False and record['full'] == record['affected']
      and record['self_comparison_full'] == record['self_comparison_affected'])
wrapper = W / 'report/results/scip-concave-cardinality.tex'
wrapper_text = wrapper.read_text()
bind(wrapper)
check('legacy topic table labels coverage same full', '1609 & same full' in wrapper_text)
check('resolved wrapper caption retains measured AB5 OFF', 'The native OFF measurement uses AB5.' in wrapper_text
      and 'Native measurement remains pending.' not in wrapper_text)

# Extract literal document placement directives; do not evaluate mathematics.
occurrences = []
edges = []


def walk(path, chain):
    if path in chain:
        raise RuntimeError('cyclic TeX input')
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
for filename in ('results.tex', 'summary.tex', 'quality-summary.tex', 'quality.tex', 'cohort.tex'):
    check('active ' + filename + ' included once', counts[E / filename] == 1)
generated = [edge for edge in edges if edge['to'].startswith('report/features/generated/scip-concave-cardinality/')]
check('no current generated-table duplicate', not generated)
active_edges = [edge for edge in edges if edge['to'].startswith(str(E.relative_to(W)))
                or edge['to'] in ('report/topics/concave-cardinality.tex', 'report/results/scip-concave-cardinality.tex')]
pdf_binding_only = bind(W / 'report/main.pdf')
final_head = head()
check('HEAD unchanged during final custody review', final_head == start_head == EXPECTED_HEAD, final_head)

result = {
    'status': 'PASS' if not findings else 'FAIL', 'kind': 'LIVE concave314-direction/12-summary and coverage-custody review',
    'run': 40822530083, 'worktree': str(W), 'head': start_head, 'final_head': final_head,
    'scope': 'Read-only saved canonical senses/labels/references and official CSV scalar comparisons, display formatting, include/custody checks. No raw3218, original source/proof/math, tests, metric/formula/calculator replay, solver, report edits or PDF build. Full1609 scalar peer carried without repeating its joins. Original76 custody entries were never dereferenced. Final PDF rendering belongs to the parent.',
    'preparation': bind(PREP), 'checker': bind(Path(__file__)), 'live_bindings': live_bindings,
    'preferred_outputs': preferred, 'safe33_portable_bindings': safe_bindings, 'four_measured_artifacts': artifact_bindings,
    'original76_custody': {'count': 76, 'original_bodies_read_or_hashed': False},
    'coverage': p['coverage'], 'coverage_interpretation': p['coverage_interpretation'],
    'quality_direction_anchors': direction_anchors, 'quality_summary_rows': p['quality_summary']['rows'],
    'missing_references': p['quality_table']['missing_ref_primal'], 'finite_zero_entries': p['quality_table']['finite_zero_entries'],
    'missing_scalar_entries': p['quality_table']['missing_scalar_entries'],
    'coverage1609_carry': {**p['coverage1609_table'], 'full_scalar_review_repeated': False},
    'affected_metadata': {'master': str(master_path), 'record_index': master_index,
                          'affected_aggregate_meaningful': record['affected_aggregate_meaningful'],
                          'declared_cohort_role': record['declared_cohort_role'],
                          'full_equals_affected': record['full'] == record['affected'],
                          'self_full_equals_self_affected': record['self_comparison_full'] == record['self_comparison_affected'],
                          'legacy_table': 'n1609, same full; defined valid metrics, duplicate vote suppressed'},
    'active_include_edges': active_edges, 'generated_duplicate_edges': generated,
    'resolved_caption': {'path': str(wrapper), 'sha256': sha(wrapper),
                         'resolution': 'Earlier stale native-pending caption was corrected by the owner during review; current bytes explicitly state measured AB5 OFF.'},
    'checked_printed_point_in_time': {
        'reviewer': '/root/local_environment/decision16_check/quality_tables/alias_quality',
        'pdf_sha256': '18637be999aa49b485d7faa7aea750e6ef30db678a97ddf26bca4714c7df55af',
        'stable_across_extraction_and_final_check': True, 'pages': 664, 'findings': [],
        'quality_table': {'number': '15.20', 'rows': 314, 'displayed_nonname_cells': 2198,
                          'physical_pages': [243, 244, 245, 246, 247], 'printed_pages': [236, 237, 238, 239, 240],
                          'row_counts': [37, 68, 68, 71, 70], 'headers': 'repeated allfive pages',
                          'boundary_pairs': [['acopf_case6468rte_qcqp', 'casctanks'], ['cecil_13', 'fo9_ar2_1'],
                                             ['fo9_ar3_1', 'no7_ar5_1'], ['o7', 'sonet25v6'], ['sonetgr17', 'waterz']],
                          'all_complete_row_anchors_match_exactly_once': True},
        'summary_table': {'number': '15.18', 'rows': 12, 'numeric_cells': 24,
                          'physical_pages': [242, 243], 'printed_pages': [235, 236], 'row_counts': [2, 10],
                          'all_rows_match_exactly_once': True, 'outside_null_means_printed_as_dashes': True},
        'finite_zero_and_missing_references_preserved': True,
        'scope': 'Verified intermediate snapshot only. A concurrent or later owner final build does not trigger numerical replay or acquire a final-rendering approval from this receipt.'},
    'current_pdf_hash_binding_only': {**pdf_binding_only, 'final_rendering_review': 'parent-owned; not inferred from this hash'},
    'checks': checks, 'findings': findings, 'input_sha256': inputs,
}
OUT.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'findings': findings,
                  'receipt': str(OUT), 'receipt_sha256': sha(OUT), 'checker_sha256': sha(Path(__file__)),
                  'current_pdf_binding_only_sha256': pdf_binding_only['sha256']}, indent=2))
raise SystemExit(bool(findings))
