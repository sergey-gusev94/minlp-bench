#!/usr/bin/env python3
"""Compare canonical saved records, official CSV fields and printed tables."""

import csv
import hashlib
import io
import json
import math
import re
from datetime import datetime, timezone
from pathlib import Path

C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
B = C / 'scip-baseline-transition/report-preparation/scip-cardinality-corrected-40822522397'
R = C / 'cardinality-core/scip-corrected-ab5d7f0d'
A = C / 'campaign-adjudication/scip-cardinality-core-scip-corrected-ab5d7f0d-40822522397'
E = W / 'report/data/scip-corrected-ab5d7f0d/scip-cardinality-core/local/decision-evidence'
Q = W / 'report/data/topic-restructure/current-ab5-aggregate-cardinality-review'
CONTROL = C / 'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688/root-metrics/root-paired-limit-quality-v1.json'
OUT = Path(__file__).with_name('cardinality-quality-review.json')
P = {
    'checker': Path(__file__),
    'root': R / 'decision-delegated-final-40822522397-v1.json',
    'root_copy': E / 'decision-delegated-final-40822522397-v1.json',
    'accepted': A / 'accepted-final-packet-v1.json',
    'accepted_copy': E / 'accepted-final-packet-v1.json',
    'quality': R / 'root-metrics-40822522397/root-paired-limit-quality-v1.json',
    'quality_copy': E / 'authority/77ba69d25c860a85-root-paired-limit-quality-v1.json',
    'control_quality': CONTROL,
    'control_quality_copy': E / 'authority/125f51eae42f2456-root-paired-limit-quality-v1.json',
    'csv': W / 'report/data/scip-corrected-ab5d7f0d/scip-cardinality-core/40822522397/instances.csv',
    'analysis': B / 'analysis.json',
    'analysis_copy': E / 'analysis.json',
    'checklist': B / 'checklist.json',
    'checklist_copy': E / 'checklist.json',
    'peer': B.parent / 'scip-cardinality-corrected-40822522397-peer.json',
    'peer_copy': Q / 'external-preparation/cardinality-core/peer-review.json',
    'table': E / 'quality.tex',
    'external_table': B / 'quality.tex',
    'cohort_table': E / 'cohort.tex',
    'external_cohort_table': B / 'cohort.tex',
    'summary_table': E / 'quality-summary.tex',
    'external_summary_table': B / 'quality-summary.tex',
    'results': E / 'results.tex',
}
D = {key: path.read_bytes() for key, path in P.items()}
H = {key: hashlib.sha256(value).hexdigest() for key, value in D.items()}
root = json.loads(D['root'])
quality = json.loads(D['quality'])
control_quality = json.loads(D['control_quality'])
analysis = json.loads(D['analysis'])
checklist = json.loads(D['checklist'])
csv_list = list(csv.DictReader(io.StringIO(D['csv'].decode())))
csv_rows = {row['instance']: row for row in csv_list}


def display(value, precision):
    return '---' if value is None or value == '' else format(float(value), precision)


expected = {
    (row['instance'], kind)
    for kind, key in [('Inc.', 'all_worse_incumbents'), ('Bound', 'all_weaker_bounds')]
    for row in quality[key]
}
quality_checks, missing, zero, nonfinite = [], [], [], []
for line_number, line in enumerate(D['table'].decode().splitlines(), 1):
    match = re.fullmatch(r'\\path\{([^}]*)\}\s*&\s*(.*?)\s*\\\\', line)
    if not match:
        continue
    cells = [match[1]] + [value.strip() for value in match[2].split('&')]
    name, kind = cells[0], cells[2]
    saved, row = quality['all_rows'][name], csv_rows[name]
    scalar = 'objective' if kind == 'Inc.' else 'bound'
    gap_key = 'primal_gap' if kind == 'Inc.' else 'dual_gap'
    gaps = saved[gap_key]
    values = [
        ('reference_primal', row['ref_primal'], '.10g'),
        ('base_value', row['base_' + scalar], '.10g'),
        ('candidate_value', row['cand_' + scalar], '.10g'),
        ('base_gap', gaps['base'], '.6g'),
        ('candidate_gap', gaps['cand'], '.6g'),
    ]
    wanted = [name, saved['sense'], kind] + [display(value, precision) for _, value, precision in values]
    quality_checks.append({
        'line': line_number, 'instance': name, 'kind': kind,
        'canonical_sense_source': f'all_rows[{name!r}][sense]',
        'canonical_sense': saved['sense'], 'in_original_cohort': saved['in_original_cohort'],
        'saved_adverse_label': saved['incumbent_change' if kind == 'Inc.' else 'bound_change'],
        'exact_official_csv_fields': {key: row[key] for key in ['ref_primal', 'ref_dual', 'base_' + scalar, 'cand_' + scalar]},
        'saved_gap_field': gap_key, 'saved_gaps': gaps,
        'printed_cells': cells, 'expected_cells': wanted, 'all_eight_cells_match': cells == wanted,
    })
    for field, value, precision in values:
        item = {'instance': name, 'kind': kind, 'field': field, 'printed': display(value, precision)}
        if value is None or value == '':
            missing.append(item)
        elif not math.isfinite(float(value)):
            nonfinite.append(item)
        elif float(value) == 0:
            zero.append(item)

singleton = quality['all_rows']['cardqp_iqp']
control_singleton = control_quality['all_rows']['cardqp_iqp']
observations = {
    'Fixed BASE': (singleton, 'base'),
    'Feature CAND': (singleton, 'cand'),
    'Control 1 CAND': (control_singleton, 'cand'),
}
cohort_checks = []
for line_number, line in enumerate(D['cohort_table'].decode().splitlines(), 1):
    if not re.match(r'^(Fixed BASE|Feature CAND|Control 1 CAND) &', line):
        continue
    cells = [value.strip() for value in line.removesuffix('\\\\').split('&')]
    saved, arm = observations[cells[0]]
    record = saved['raw'][arm]
    values = [record['wall'], record['nodes'], record['objective'], record['bound'], saved['final_gap'][arm]]
    wanted = [cells[0], display(values[0], '.9f')] + [display(value, '.10g') for value in values[1:]]
    cohort_checks.append({
        'line': line_number, 'observation': cells[0], 'saved_sense': saved['sense'],
        'saved_reference_primal': saved['reference_primal'], 'saved_reference_dual': saved['reference_dual'],
        'saved_tuple': {key: record[key] for key in ['wall', 'nodes', 'objective', 'bound', 'status', 'rc', 'killed']},
        'saved_final_gap': saved['final_gap'][arm],
        'normal_native_limit': record['status'] == 'time_limit' and record['rc'] == 0 and record['killed'] is False,
        'printed_cells': cells, 'expected_cells': wanted, 'all_six_cells_match': cells == wanted,
    })

s = quality['summary']
summary_expected = []
for label, key, values in [
    ('Paired limits', 'instances', [s['instances']] * 2),
    ('Known references', 'with_reference', [s['with_reference']] * 2),
    ('Incumbents', 'incumbents', s['incumbents']),
    ('Mean final gap', 'final_gap', s['final_gap']),
    ('Mean primal gap', 'primal_gap', s['primal_gap']),
    ('Mean dual gap', 'dual_gap', s['dual_gap']),
]:
    summary_expected.append({'saved_field': key, 'saved_values': values,
                             'expected_cells': [label] + [display(value, '.12g') if label.startswith('Mean') else str(value) for value in values]})
summary_actual = []
for line_number, line in enumerate(D['summary_table'].decode().splitlines(), 1):
    if re.match(r'^(Paired limits|Known references|Incumbents|Mean .* gap) &', line):
        summary_actual.append((line_number, [value.strip() for value in line.removesuffix('\\\\').split('&')]))
summary_checks = [dict(saved, line=line, printed_cells=cells, all_three_cells_match=cells == saved['expected_cells'])
                  for (line, cells), saved in zip(summary_actual, summary_expected)]

pins = {
    'root': 'a065efebd331c192bd1ae88e8e82ee898048ce9f660f8d7bed3da99430df6137',
    'accepted': '509f5d436c466cca24e65001fa65cf08fe77d19c85f2f314f0118568ab3a9492',
    'quality': '77ba69d25c860a854bfea3399c7d77876d62c2f51459af13a480f18f83b0e9ef',
    'control_quality': '125f51eae42f2456294a85b225723ef57f7fcae9f26a02c91c7767fcd94c2ada',
    'csv': 'b7decc2ab9c4f28888917906e2554104be9221bb67fe98be45d30899e2d50060',
    'analysis': '2009f700d9654e40eb36eab481806b42d8630618102e99e83aeaff0b5b74390b',
    'checklist': '2c2f4dd07d8afaeb4779c873ae39eeb62a809b0ddb3bf9ddfe4fcda6f768812e',
    'peer': '4156f49563881185902063f1ab57a693d4e35cee4d68eb78182b0932c23d925b',
    'table': '0840ca2daf25e62718d3c71f02603e43768c0da1c966aa95537c74f6f16980b7',
    'cohort_table': '48a066e8c7a152257a41561fc60f478920b0f2b52f394c4a9799f8d93c7e0c8a',
    'summary_table': '644d50039997b78a80e8005aa6c42c78a76aab9b5bda7c41918e352b91fcea58',
}
pairs = [('root', 'root_copy'), ('accepted', 'accepted_copy'), ('quality', 'quality_copy'),
         ('control_quality', 'control_quality_copy'), ('analysis', 'analysis_copy'),
         ('checklist', 'checklist_copy'), ('peer', 'peer_copy'), ('table', 'external_table'),
         ('cohort_table', 'external_cohort_table'), ('summary_table', 'external_summary_table')]
bindings = all(H[key] == value for key, value in pins.items()) and all(H[a] == H[b] for a, b in pairs)
bindings = bindings and all(H[key] == checklist['input_hash_manifest'][str(P[key])] for key in ['root', 'accepted', 'quality', 'control_quality', 'csv'])
bindings = bindings and all(H[key] == checklist['output_hash_manifest'][str(P[external])] for key, external in [('table', 'external_table'), ('cohort_table', 'external_cohort_table'), ('summary_table', 'external_summary_table')])
observed = [(row['instance'], row['kind']) for row in quality_checks]
kinds = {kind: sum(value == kind for _, value in observed) for kind in ['Inc.', 'Bound']}
overlap = sorted({row['instance'] for row in quality['all_worse_incumbents']} & {row['instance'] for row in quality['all_weaker_bounds']})
inputs = re.findall(r'\\input\{([^}]+)\}', D['results'].decode())
prefix = 'data/scip-corrected-ab5d7f0d/scip-cardinality-core/local/decision-evidence/'
included_once = all(inputs.count(prefix + name) == 1 for name in ['cohort', 'quality'])
included_once = included_once and not any('features/generated' in value and ('cardinality' in value or 'cohort' in value) for value in inputs)
checks = {
    'final_pins_and_manifest_bindings': bindings,
    'official_csv_instance_keys_unique': len(csv_list) == len(csv_rows),
    '317_directions_301_cases_30inc_287bound_16overlaps': len(observed) == 317 and len({name for name, _ in observed}) == 301 and kinds == {'Inc.': 30, 'Bound': 287} and len(overlap) == 16,
    'canonical_adverse_membership_exact_without_duplicates': sorted(observed) == sorted(expected) and len(observed) == len(set(observed)),
    'all2536_quality_cells_match': all(row['all_eight_cells_match'] for row in quality_checks),
    'only_cardqp_inside_original_cohort': [row['instance'] for row in quality_checks if row['in_original_cohort']] == ['cardqp_iqp'],
    'single_original_csv_row_exact': root['original_cohort']['rows'] == [csv_rows['cardqp_iqp']],
    'analysis_singleton_rows_match_canonical_packets': analysis['primary_singleton_raw_quality'] == singleton and analysis['control_singleton_raw_quality'] == control_singleton,
    'three_observations_of_one_target_all18_cells_match': len(cohort_checks) == 3 and all(row['all_six_cells_match'] for row in cohort_checks),
    'all_three_saved_process_tuples_normal_native_limits': all(row['normal_native_limit'] for row in cohort_checks),
    'both_saved_references_3760_715066': all(row['saved_reference_primal'] == row['saved_reference_dual'] == '3760.715066' for row in cohort_checks),
    'all6_summary_rows18cells_match': len(summary_checks) == 6 and all(row['all_three_cells_match'] for row in summary_checks),
    'quality_and_singleton_table_included_once_without_generated_duplicate': included_once,
}
report = {
    'review': 'Current AB5 native cardinality40822522397 final quality and singleton tables',
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'pass' if all(checks.values()) else 'fail',
    'live_final_pin_received': True, 'supplied_parent_revision': '99122728',
    'scope': 'Direct saved/officialCSV/printed comparison only. Inputs are hashed and parsed from the same final in-memory bytes. No raw audit, gap/statistical formulas, source, math, tests, elapsed-cost review, portable-manifest replay or new judgment.',
    'inputs_sha256': {str(P[key]): value for key, value in H.items()}, 'checks': checks,
    'quality': {
        'directions': len(quality_checks), 'cases': len({name for name, _ in observed}),
        'kind_counts': kinds, 'overlap_names': overlap, 'printed_cells': len(quality_checks) * 8,
        'display': 'Direct canonical sense, officialCSV scalar/reference-primal .10g, saved primal_gap forInc. or dual_gap forBound .6g, missing---.',
        'missing_cells': missing, 'finite_zero_cells': zero, 'nonfinite_cells': nonfinite,
        'entry_checks': quality_checks,
    },
    'singleton_cohort': {
        'original_members': ['cardqp_iqp'], 'official_csv_row': csv_rows['cardqp_iqp'],
        'observations': len(cohort_checks), 'printed_cells': len(cohort_checks) * 6,
        'display': 'Saved precise wall .9f; nodes,incumbent,lower bound,final gap .10g. Saved final gaps are copied without calculation. Native statuses and both references remain direct saved context.',
        'new_cohort_or_completion_gain_inferred': False, 'row_checks': cohort_checks,
    },
    'quality_summary': {'rows': len(summary_checks), 'printed_cells': len(summary_checks) * 3,
                        'mean_precision': '.12g', 'means_recomputed': False, 'row_checks': summary_checks},
    'independent_subreview': {
        'reviewer_task': 'assignment_tables/scip_table_check',
        'result': 'Independent final reader confirms all18cells across saved BASE/feature/control observations, officialCSV exact canonical singleton row, direct sensemin, both references3760.715066 and normal native time-limit tuples. Walls .9f and other scalars .10g match. Nonzero feature nodes18191 and zero finishes remain explicit; table included once. No broadercost/raw/source/math/tests/files.',
        'cohort_tex_sha256': '48a066e8c7a152257a41561fc60f478920b0f2b52f394c4a9799f8d93c7e0c8a',
    },
    'blocking_findings': [key for key, passed in checks.items() if not passed],
}
OUT.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({'path': str(OUT), 'sha256': hashlib.sha256(OUT.read_bytes()).hexdigest(),
                  'checker_sha256': H['checker'], 'status': report['status'],
                  'quality_cells': len(quality_checks) * 8, 'singleton_cells': len(cohort_checks) * 6,
                  'findings': report['blocking_findings']}, indent=2))
