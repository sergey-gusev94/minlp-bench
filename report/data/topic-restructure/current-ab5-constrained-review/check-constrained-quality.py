#!/usr/bin/env python3
"""Read-only V2 constrained-counts quality, empty-cohort and custody review."""

import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


W = Path('/home/sgusev/worktrees/minlp-campaign-report')
C = Path('/home/sgusev/work/minlp-campaign')
OUTDIR = C / 'topic-restructure/next-data-current-ab5-constrained'
PREP = OUTDIR / 'constrained-quality-canonical-preparation.json'
PREP_SHA = '3a7db37ffcbf9989a5bceeefa5a95ccedb29fc36d2eb4ec670b4343eb3754bbb'
EXPECTED_HEAD = '5458c0669e35a493d735f20d67c6db946de5367e'
E = W / 'report/data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence'
Q = W / 'report/data/topic-restructure/current-ab5-constrained-review'
OUT = OUTDIR / 'constrained-quality-review.json'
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


def check(label, condition, detail=None):
    item = {'check': label, 'pass': bool(condition)}
    if detail is not None:
        item['detail'] = detail
    checks.append(item)
    if not condition:
        findings.append(item)


def fmt(value, digits=10):
    return '---' if value is None or value == '' else format(float(value), f'.{digits}g')


def head():
    return subprocess.check_output(['git', '-C', str(W), 'rev-parse', 'HEAD'], text=True).strip()


def empty_metrics(metric):
    return (metric['instances'] == metric['both_finished'] == 0
            and metric['sgm'] == metric['both_finished_sgm'] == {'base': None, 'cand': None}
            and metric['sgm_ratio'] is None and metric['both_finished_sgm_ratio'] is None)


start_head = head()
check('LIVE parent HEAD', start_head == EXPECTED_HEAD, start_head)
check('canonical preparation3a7db37f unchanged', sha(PREP) == PREP_SHA)
p = load(PREP)
paths = {
    'canonical_root_v2': E / 'decision-delegated-final-40822539609-v2.json',
    'accepted_packet_v2': E / 'accepted-final-packet-v2.json',
    'canonical_quality': E / 'authority/75659aad9b9d00f1-root-paired-limit-quality-v1.json',
    'saved_csv': W / 'report/data/scip-corrected-ab5d7f0d/scip-constrained-counts/40822539609/instances.csv',
}
live_bindings = {}
for key, path in paths.items():
    live_bindings[key] = bind(path)
    check('copied ' + key + ' matches canonical preparation', sha(path) == p['bindings'][key]['sha256'])
checklist_path = E / 'checklist.json'
peer_path = Q / 'preferred-packet-peer.json'
portable_path = Q / 'portable-input-manifest.json'
checklist = load(checklist_path)
peer = load(peer_path)
portable = load(portable_path)
check('final preferred seal c8e7629c', sha(checklist_path) == 'c8e7629c99043c7ba566c7bab112a5b296dc9592a54621fa60a64ad6c3502ee5')
check('final preferred peer4f0eefd5 PASS', sha(peer_path) == '4f0eefd582fac0a7150fb771a88549494e5d5bd1b24767fb36265ab14ad730ea'
      and peer['status'] == 'PASS' and not peer['findings'])
check('safe portable manifest2d54274b', sha(portable_path) == '2d54274be7c8ba63d8cec5c58892df878466068eccd155804a2a66d7cc0f131d')
preferred = []
for external, expected in checklist['output_hash_manifest'].items():
    path = E / Path(external).name
    preferred.append(bind(path))
    check('literal preferred output ' + path.name, sha(path) == expected)
check('all14 preferred outputs retained', len(preferred) == 14)

retained_path = E / 'retained-input-map.json'
retained = load(retained_path)
safe = []
for entry in portable['inputs']:
    # Original path strings are lookup keys only. Never dereference them.
    mapped = retained[entry['original_path']]
    path = W / mapped['retained']
    safe.append(bind(path))
    check('safe retained copy ' + entry['basename'], sha(path) == mapped['sha256'] == entry['sha256']
          and path.stat().st_size == entry['bytes'])
check('all43 safe direct inputs mapped', len(safe) == len(retained) == portable['input_count'] == 43)
root = load(paths['canonical_root_v2'])
accepted = load(paths['accepted_packet_v2'])
quality = load(paths['canonical_quality'])
analysis_path = E / 'analysis.json'
analysis = load(analysis_path)
check('single V2 OFF authority, default OFF, no override', root['candidate'] == accepted['candidate'] == p['measured_candidate']
      and root['recommendation'] == root['numerical_default'] == accepted['accepted_recommendation'] == 'off'
      and root['explicit_default_override'] is False)
check('V1 remains unpublished predecessor, not an event', root['revision_role'] == p['revision_role']
      and root['unpublished_predecessor'] == p['unpublished_v1_predecessor_reference_only'])

with paths['saved_csv'].open() as handle:
    csv_rows = {row['instance']: (line, row) for line, row in enumerate(csv.DictReader(handle), 2)}
prepared = {(entry['instance'], entry['kind']): entry for entry in p['canonical_direction_entries']}
tex_rows = []
for number, body in enumerate((E / 'quality.tex').read_text().splitlines(), 1):
    match = re.match(r'\\path\{([^}]+)\}', body)
    if match:
        tex_rows.append({'instance': match[1], 'cells': [cell.strip() for cell in body.rstrip('\\ ').split('&')][1:], 'line': number})
check('316 live quality directions', len(tex_rows) == 316)
anchors = []
for index, (actual, exact) in enumerate(zip(tex_rows, analysis['all316_directional_entries'])):
    name = actual['instance']
    kind = actual['cells'][1]
    entry = prepared[(name, kind)]
    saved = quality['all_rows'][name]
    csv_line, row = csv_rows[name]
    column = 'objective' if kind == 'Inc.' else 'bound'
    gap = 'primal_gap' if kind == 'Inc.' else 'dual_gap'
    change = 'incumbent_change' if kind == 'Inc.' else 'bound_change'
    expected = [saved['sense'], kind, fmt(row['ref_primal']), fmt(row['base_' + column]), fmt(row['cand_' + column]),
                fmt(saved[gap]['base'], 6), fmt(saved[gap]['cand'], 6)]
    check(f'quality {index + 1} {name} {kind}', actual['cells'] == expected and exact['instance'] == name and exact['kind'] == kind
          and saved['sense'] == entry['canonical_sense'] and not saved['in_original_cohort'] and saved[change] == 'worse'
          and saved['reference_primal'] == row['ref_primal'] == entry['reference_primal']
          and saved['reference_dual'] == row['ref_dual'] == entry['reference_dual']
          and row['base_' + column] == entry['csv_values']['base'] and row['cand_' + column] == entry['csv_values']['candidate'])
    anchors.append({'instance': name, 'kind': kind, 'tex_line': actual['line'], 'csv_line': csv_line,
                    'canonical_key': f'all_rows.{name}', 'cells': expected})
inc_names = [row['instance'] for row in tex_rows if row['cells'][1] == 'Inc.']
bound_names = [row['instance'] for row in tex_rows if row['cells'][1] == 'Bound']
check('saved adverse membership and order retained', inc_names == [row['instance'] for row in quality['all_worse_incumbents']]
      and bound_names == [row['instance'] for row in quality['all_weaker_bounds']])
check('32Inc+284Bound/301cases/15overlaps, no duplicate direction', len(inc_names) == 32 and len(bound_names) == 284
      and len(set(inc_names) | set(bound_names)) == 301 and len(set(inc_names) & set(bound_names)) == 15
      and len({(row['instance'], row['cells'][1]) for row in tex_rows}) == 316)
summary = quality['summary']
expected_summary = {
    'Paired limits': [str(summary['instances'])] * 2, 'Known references': [str(summary['with_reference'])] * 2,
    'Incumbents': [str(value) for value in summary['incumbents']],
    'Mean final gap': [fmt(value, 12) for value in summary['final_gap']],
    'Mean primal gap': [fmt(value, 12) for value in summary['primal_gap']],
    'Mean dual gap': [fmt(value, 12) for value in summary['dual_gap']],
}
summary_anchors = []
for number, body in enumerate((E / 'quality-summary.tex').read_text().splitlines(), 1):
    cells = [cell.strip() for cell in body.rstrip('\\ ').split('&')]
    if cells[0] in expected_summary:
        check('quality summary ' + cells[0], cells[1:] == expected_summary[cells[0]])
        summary_anchors.append({'quantity': cells[0], 'cells': cells[1:], 'tex_line': number})
check('six quality summary rows', len(summary_anchors) == 6)
check('full/outside quality are same observation, original quality empty/null', quality['summary'] == quality['outside_cohort']
      == root['paired_limit_quality']['summary'] == analysis['paired_quality_summary']
      and quality['declared_cohort'] == p['summary_views']['original_empty'])
check('no scalar availability changes', all(not quality[key] for key in ('incumbent_appearances', 'incumbent_disappearances', 'finite_bound_disappearances')))
check('polygon100 sole favorable bound retained', quality['all_rows']['polygon100']['bound_change'] == 'better'
      and quality['summary']['bound_change']['better'] == 1
      and csv_rows['polygon100'][1]['base_bound'] == p['positive_polygon100']['base_bound']
      and csv_rows['polygon100'][1]['cand_bound'] == p['positive_polygon100']['cand_bound'])

declaration = W / 'report/data/scip-corrected-ab5d7f0d/scip-constrained-counts/declaration/affected.txt'
bind(declaration)
check('original declaration remains zero bytes/e3b0', declaration.stat().st_size == 0
      and sha(declaration) == 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
check('feature/self/control EMPTY means and common ratios null', all(empty_metrics(metric) for metric in (
    root['original_cohort']['metrics'], root['matching_current_self_noise']['original_cohort'],
    root['completed_control1_context']['current_original_cohort_metrics'])))
check('no invented cohort instance rows and no full-set subgroup', root['original_cohort']['selector']['count'] == 0
      and root['original_cohort']['selector']['names'] == [] and root['original_cohort']['rows'] == []
      and root['full']['instances'] == 1609 and root['original_cohort']['metrics']['instances'] == 0)
context = []
for number, body in enumerate((E / 'cohort.tex').read_text().splitlines(), 1):
    if body.startswith(('Feature original EMPTY', 'Self original EMPTY', 'Control original EMPTY')):
        cells = [cell.strip() for cell in body.rstrip('\\ ').split('&')]
        context.append({'view': cells[0], 'cells': cells[1:], 'tex_line': number})
        check('legitimate EMPTY context ' + cells[0], cells[1:] == ['0', '---', '---', '---', '---'])
check('three EMPTY context rows and zero instance rows', len(context) == 3 and '\\path{' not in (E / 'cohort.tex').read_text())

# Only literal document placement directives are inspected, no math evaluated.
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
for filename in ('results.tex', 'summary.tex', 'cohort.tex', 'quality-summary.tex', 'quality.tex', 'improvements.tex'):
    check('active ' + filename + ' included once', counts[E / filename] == 1)
generated = [edge for edge in edges if edge['to'].startswith('report/features/generated/scip-constrained-counts/')]
check('no current generated duplicate', not generated)
active_edges = [edge for edge in edges if edge['to'].startswith(str(E.relative_to(W)))
                or edge['to'] in ('report/topics/constrained-counts.tex', 'report/results/scip-constrained-counts.tex')]
pdf_binding_only = bind(W / 'report/main.pdf')
final_head = head()
check('HEAD unchanged during review', final_head == start_head == EXPECTED_HEAD, final_head)

result = {
    'status': 'PASS' if not findings else 'FAIL', 'kind': 'LIVE constrainedV2 quality and empty-cohort review',
    'run': 40822539609, 'worktree': str(W), 'head': start_head, 'final_head': final_head,
    'scope': 'Read-only canonical saved label/sense/reference/gap and official CSV scalar transcription checks, not raw classification or metric/formula replay. No raw3218/source/math/calculator/tests/solve, original nested custody reads, report edits or PDF build. Resource/document paragraph factual review has separate ownership. Final PDF rendering is parent-owned.',
    'preparation': bind(PREP), 'checker': bind(Path(__file__)), 'canonical_bindings': live_bindings,
    'final_packet': {'checklist': bind(checklist_path), 'peer': bind(peer_path), 'portable_manifest': bind(portable_path)},
    'preferred_outputs': preferred, 'safe43_bindings': safe, 'nested_original_custody_opened': False,
    'quality_direction_anchors': anchors, 'quality_summary_anchors': summary_anchors,
    'coverage': checklist['coverage_checks'], 'missing_reference_entries': p['missing_reference_primal_entries'],
    'finite_zero_entries': p['finite_zero_entries'], 'missing_scalar_entries': p['missing_scalar_entries'],
    'empty_declaration': bind(declaration), 'legitimate_empty_context': context,
    'empty_interpretation': root['empty_cohort_interpretation'], 'no_full_set_subgroup': True,
    'publication_metadata': {'actual_PR': checklist['actual_PR_publication'], 'actual_registry': checklist['actual_registry']},
    'v2_single_event': {'root': live_bindings['canonical_root_v2'], 'accepted': live_bindings['accepted_packet_v2'],
                        'unpublished_predecessor': root['unpublished_predecessor'], 'revision_role': root['revision_role']},
    'active_include_edges': active_edges, 'generated_duplicate_edges': generated,
    'checked_printed_point_in_time': {
        'reviewer': '/root/local_environment/decision16_check/quality_tables/alias_quality',
        'pdf_sha256': '113c620f4edf5ac798e2f6324b7da49fa28de26e5b1d5ed6a9000ff3b64c5cd6',
        'pages': 675, 'stable_across_extraction_and_final_check': True, 'findings': [],
        'quality_table': {'number': '6.16', 'rows': 316, 'displayed_nonname_cells': 2212,
                          'physical_pages': [95, 96, 97, 98, 99], 'printed_pages': [88, 89, 90, 91, 92],
                          'row_counts': [48, 69, 68, 71, 60], 'headers': 'repeated allfive pages',
                          'all_complete_row_anchors_match_exactly_once': True,
                          'positive_polygon100_table': 'separate positive table after waterz, not an adverse duplicate'},
        'summary_table': {'number': '6.15', 'rows': 6, 'numeric_cells': 12,
                          'physical_page': 95, 'printed_page': 88, 'all_rows_match_exactly_once': True},
        'seven_missing_references_and_finite_zero_preserved': True,
        'legitimate_EMPTY_context': 'Feature/self/control count0 and four undefined metric cells each; no instance rows or full-set subgroup.',
        'scope': 'Verified intermediate snapshot only; the parent owns later layout and final PDF rendering.'},
    'current_pdf_hash_binding_only': {**pdf_binding_only, 'final_rendering_review': 'parent-owned, not inferred from this hash'},
    'checks': checks, 'findings': findings, 'input_sha256': inputs,
}
OUT.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'findings': findings,
                  'receipt': str(OUT), 'receipt_sha256': sha(OUT), 'checker_sha256': sha(Path(__file__)),
                  'current_pdf_binding_only_sha256': pdf_binding_only['sha256']}, indent=2))
raise SystemExit(bool(findings))
