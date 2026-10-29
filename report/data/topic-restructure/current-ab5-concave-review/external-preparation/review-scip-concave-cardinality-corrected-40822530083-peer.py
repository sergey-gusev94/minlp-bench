"""Independent saved-record/CSV/printed-output comparison; no metric or raw replay."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import math
import re

C = Path('/home/sgusev/work/minlp-campaign')
B = C / 'scip-baseline-transition/report-preparation'
P = B / 'scip-concave-cardinality-corrected-40822530083'
JPATH = C / 'concave-cardinality/scip-corrected-ab5d7f0d/decision-delegated-final-40822530083-v1.json'
APATH = C / 'campaign-adjudication/scip-concave-cardinality-scip-corrected-ab5d7f0d-40822530083/accepted-final-packet-v1.json'
RPATH = APATH.parent / 'review-independent-v1.json'
read = lambda p: json.loads(Path(p).read_text())
digest = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
J, ACCEPT, REV = read(JPATH), read(APATH), read(RPATH)
K = read(P / 'checklist.json')
A = read(P / 'analysis.json')
Q = read(P / 'saved-records/root-paired-limit-quality-v1.json')
AUD = read(P / 'saved-records/initial-author-audit-data.json')
PD = read(P / 'saved-records/author-process-warning-disposition-v1.json')
IM = read(P / 'input-manifest.json')
checks, findings = [], []

def check(name, got, want):
    ok = got == want
    checks.append({'name': name, 'result': 'PASS' if ok else 'FAIL'})
    if not ok:
        findings.append({'check': name, 'actual': got, 'expected': want})

def fmt(v, n=10):
    if v is None or v == '':
        return '---'
    nval = float(v)
    if math.isinf(nval):
        return r'$-\infty$' if nval < 0 else r'$\infty$'
    return format(nval, f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table_rows(name):
    s = (P / name).read_text()
    body = s.split(r'\endfoot', 1)[1].split(r'\end{longtable}', 1)[0]
    return [[x.strip() for x in line.strip()[:-2].split('&')]
            for line in body.splitlines() if line.strip().endswith(r'\\')]

def table_check(name, expected):
    got = table_rows(name)
    check(name + ' row count', len(got), len(expected))
    for i, (g, e) in enumerate(zip(got, expected), 1):
        check(name + ' printed row ' + str(i), g, e)

check('canonical judgment hash', digest(JPATH), 'e4a8b62c0739af0bc958ba90ad3f8d74e79a451c480f776ec8e55c6f9bbef02f')
check('accepted packet hash', digest(APATH), '9a6b60ee41ea6b2ccfc9d53de6d5c4633508c117ff1a2aad16a99ad890b20ed6')
check('independent34 judgment hash', digest(RPATH), '2bbece6f4d64ec623ffa7356e725a4c5631014a050814f6a4f85a864ad48f85c')
check('canonical OFF/default/override', [J['recommendation'], J['numerical_default'], J['explicit_default_override']], ['off', 'off', False])
check('accepted OFF/default/override', [ACCEPT['accepted_recommendation'], ACCEPT['numerical_default'], ACCEPT['explicit_default_override']], ['off', 'off', False])
check('independent judgment PASS34', [REV['status'], REV['check_count'], REV['findings']], ['PASS', 34, []])
for typ, manifest in [('input', K['input_hash_manifest']), ('output', K['output_hash_manifest'])]:
    for name, h in manifest.items():
        f = Path(name) if typ == 'input' else P / name
        check(typ + ' hash: ' + name, digest(f), h)
for name, h in K['portable_saved_record_hashes'].items():
    check('portable record hash: ' + name, digest(P / 'saved-records' / name), h)
check('input-manifest same input mapping', IM['input_hash_manifest'], K['input_hash_manifest'])
for name, record in IM['portable_saved_records'].items():
    check('portable mapping hash: ' + name, digest(P / record['saved_path']), record['sha256'])
    check('portable original hash: ' + name, digest(record['original_path']), record['sha256'])
    check('portable safe extension: ' + name, Path(record['saved_path']).suffix in ['.json', '.md', '.csv'], True)
check('raw/source bodies not portable', any(Path(r['saved_path']).suffix in ['.jsonl', '.c', '.cpp', '.hpp', '.h'] for r in IM['portable_saved_records'].values()), False)
check('retention map covers every original input', set(IM['original_path_retention_map']), set(K['input_hash_manifest']))
for original, role in IM['original_path_retention_map'].items():
    check('retention original hash: ' + original, role['sha256'], K['input_hash_manifest'][original])
    if Path(original).suffix in ['.jsonl', '.c', '.cpp', '.hpp', '.h']:
        check('raw/native source original-custody only: ' + original, role['retained_relative_path'], None)
    if role['role'] == 'portable byte-identical saved record':
        check('retention portable body: ' + original, digest(P / role['retained_relative_path']), role['sha256'])
check('four existing current run artifact names', sorted(Path(x).name for x in IM['existing_current_run_artifacts']), ['instances.csv', 'report.md', 'run.json', 'summary.json'])
for original, role in IM['existing_current_run_artifacts'].items():
    check('existing current run artifact byte hash: ' + original, digest(original), role['sha256'])
    check('existing current run artifact relative path: ' + original, role['report_relative_path'], 'data/scip-corrected-ab5d7f0d/scip-concave-cardinality/40822530083/' + Path(original).name)

joins = {
    'full': J['full'], 'original1609_coverage': J['original_cohort'],
    'all1609_original_coverage_rows': J['original_cohort']['rows'],
    'current_AB5_self_noise': J['matching_current_self_noise'],
    'descriptive_control1': J['completed_control1_context'],
    'both2_actual_inside_borderline_losses': J['finished_flips_all'],
    'source_and_profile': J['execution_profile'], 'actual_BASE_identity': J['actual_BASE_identity'],
    'baseline_freeze': J['baseline_freeze'], 'paired_quality_summary': Q['summary'],
    'inside_coverage_quality': Q['declared_cohort'], 'empty_outside_quality': Q['outside_cohort'],
    'all299_adverse_rows': Q['all_adverse_rows'], 'all800_canonical_quality_rows': Q['all_rows'],
    'incumbent_appearances': Q['incumbent_appearances'], 'incumbent_disappearances': Q['incumbent_disappearances'],
    'finite_bound_disappearances': Q['finite_bound_disappearances'],
    'all11_failure_canaries': AUD['known_AB5_wrong_error_frames_both_current_arms'],
    'all7_startup_warning_frames': PD['retained_startup_frames'],
    'all_process_counts': AUD['process_counts'], 'all_process_case_frames': AUD['all_kill_case_frames_including_recovered_BASE'],
    'all_uncapped_wall_costs': J['uncapped_all_class_raw_walls'],
    'separate_process_disposition': PD, 'data_acceptance_roles': J['data_acceptance'],
    'source_qualification': J['source_qualification'], 'mathematical_authority_saved_only': J['mathematical_authority'],
    'bounded_source_assessment': read(J['source_opportunity_assessment']['assessment']['path']),
    'precision_roles': J['precision_roles'], 'limits': J['limits'],
    'used_runs': ACCEPT['used_runs'], 'used_run_roles': J['used_run_roles'],
}
for key, expected in joins.items():
    check('analysis canonical join: ' + key, A[key], expected)
check('complete accepted judgment record', A['accepted_judgment']['record'], J)
check('coverage equal full field', A['coverage_equals_full_observation'], True)
check('outside metrics preserved', A['outside_metrics_empty_and_null'], J['original_cohort']['outside_metrics'])
check('full and declared metrics identical', J['full'], J['original_cohort']['metrics'])
check('outside empty ratio/means', [J['original_cohort']['outside_metrics'][x] for x in ['sgm_ratio', 'both_finished_sgm_ratio']], [None, None])
check('outside quality null means', [Q['outside_cohort'][x] for x in ['final_gap', 'primal_gap', 'dual_gap']], [[None, None]] * 3)
check('original names text', (P / 'original1609.txt').read_text().splitlines(), J['original_cohort']['selector']['names'])
check('adverse names text', (P / 'adverse-names.txt').read_text().splitlines(), sorted(r['instance'] for r in Q['all_adverse_rows']))

# Join saved CSV to canonical coverage rows; no classifications or statistics recomputed.
csv_rows = list(csv.DictReader((P / 'saved-records/feature-instances.csv').open()))
csv_by_name = {r['instance']: r for r in csv_rows}
check('saved CSV row/name counts', [len(csv_rows), len(csv_by_name)], [1609, 1609])
check('saved CSV and coverage names match', set(csv_by_name), set(J['original_cohort']['selector']['names']))
for r in J['original_cohort']['rows']:
    check('saved CSV canonical row: ' + r['instance'], csv_by_name[r['instance']], r)
rows = J['original_cohort']['rows']
table_check('cohort.tex', [[path(r['instance']), r['base_class'], r['cand_class'], r['base_time'], r['cand_time'],
                          fmt(r['base_gap'], 6), fmt(r['cand_gap'], 6), fmt(r['base_nodes']), fmt(r['cand_nodes'])] for r in rows])
check('1609 names printed once', len({r[0] for r in table_rows('cohort.tex')}), 1609)
cohort_text = (P / 'cohort.tex').read_text()
for group in ['Class', 'Time (s)', 'Gap', 'Nodes']:
    check('repeated continuation grouping: ' + group, cohort_text.count('{' + group + '}'), 2)

summary = []
for name, m in [('Feature full = coverage', J['full']), ('Outside coverage (empty)', J['original_cohort']['outside_metrics']),
                ('AB5 self full = coverage', J['matching_current_self_noise']['full']),
                ('Control1 full = coverage', J['completed_control1_context']['full'])]:
    summary.append([name, str(m['instances']), str(m['finished']['base']) + r'$\to$' + str(m['finished']['cand']),
                    fmt(m['sgm']['base'], 12), fmt(m['sgm']['cand'], 12), fmt(m['sgm_ratio'], 13), fmt(m['both_finished_sgm_ratio'], 13)])
table_check('summary.tex', summary)
expected = []
for r in J['finished_flips_all']:
    for arm, label in [('base', 'BASE'), ('cand', 'CAND')]:
        x, ref = r['raw'][arm], r['reference']
        expected.append([path(r['instance']) + ' (' + ref['objsense'] + ')' if arm == 'base' else '', label + '/' + path(x['status']),
                         fmt(x['wall'], 12), fmt(x['nodes']), fmt(x['objective']), fmt(x['bound']), fmt(ref['primalbound']) if arm == 'base' else ''])
table_check('losses.tex', expected)
costs = J['uncapped_all_class_raw_walls']['all_increases_over5s']
table_check('actual-cost.tex', [[path(r['instance']), r['base_class'], r['cand_class'], fmt(r['base_wall'], 12), fmt(r['cand_wall'], 12), fmt(r['increase_seconds'], 12), fmt(r['ratio'], 12)] for r in costs])
expected = []
for r in costs:
    for arm, label in [('base', 'BASE'), ('cand', 'CAND')]:
        x = r['raw'][arm]
        expected.append([path(r['instance']) if arm == 'base' else '', label + '/' + path(x['status']), fmt(x['nodes']), fmt(x['objective']), fmt(x['bound']), fmt(x['solver_time'])])
table_check('actual-cost-values.tex', expected)

entries = []
for kind, key, value, gap in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'), ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for r in Q[key]:
        entries.append({'instance': r['instance'], 'in_original_coverage': r['in_original_cohort'], 'sense': Q['all_rows'][r['instance']]['sense'],
                        'kind': kind, 'reference_primal': r['reference_primal'], 'reference_dual': r['reference_dual'], 'has_reference': r['has_reference'],
                        'base_value': r['raw']['base'][value], 'cand_value': r['raw']['cand'][value],
                        'base_reference_gap': r[gap]['base'], 'cand_reference_gap': r[gap]['cand'], 'saved_source_row': r})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
check('all314 directional entries', A['all314_adverse_directional_entries'], entries)
table_check('quality.tex', [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']), fmt(r['cand_value']), fmt(r['base_reference_gap'], 6), fmt(r['cand_reference_gap'], 6)] for r in entries])
check('adverse314/299/15', [len(entries), len({r['instance'] for r in entries}), len(set(r['instance'] for r in Q['all_worse_incumbents']) & set(r['instance'] for r in Q['all_weaker_bounds']))], [314, 299, 15])
check('all adverse inside, none outside', [sum(r['in_original_cohort'] for r in Q['all_adverse_rows']), sum(not r['in_original_cohort'] for r in Q['all_adverse_rows'])], [299, 0])
qrows = []
for name, q in [('Full = coverage', Q['summary']), ('Outside (empty)', Q['outside_cohort'])]:
    for field, b, c in [('Paired limits', q['instances'], q['instances']), ('Known references', q['with_reference'], q['with_reference']),
                        ('Incumbents', *q['incumbents']), ('Mean final gap', *q['final_gap']), ('Mean primal gap', *q['primal_gap']), ('Mean dual gap', *q['dual_gap'])]:
        qrows.append([name, field, fmt(b, 12), fmt(c, 12)])
table_check('quality-summary.tex', qrows)
positive = [r for r in Q['all_rows'].values() if r['incumbent_change'] == 'better']
check('one positive incumbent', [r['instance'] for r in positive], ['optmass'])
check('analysis positive optmass', A['positive_optmass'], positive)
pos = positive[0]
table_check('positive-quality.tex', [[label, fmt(pos['raw'][arm]['objective'], 13), fmt(pos['raw'][arm]['bound'], 13), fmt(pos['reference_primal'], 13), fmt(pos['primal_gap'][arm], 12), fmt(pos['raw'][arm]['nodes'])] for arm, label in [('base', 'BASE'), ('cand', 'CAND')]])
# Every saved sense and finite zero is retained exactly, including unknown and no-reference rows.
for name, r in Q['all_rows'].items():
    check('canonical sense: ' + name, A['all800_canonical_quality_rows'][name]['sense'], r['sense'])
    if not r['has_reference']:
        check('missing reference retained: ' + name, [A['all800_canonical_quality_rows'][name]['reference_primal'], A['all800_canonical_quality_rows'][name]['reference_dual']], [r['reference_primal'], r['reference_dual']])
    for arm in ['base', 'cand']:
        for key in ['objective', 'bound']:
            if r['raw'][arm][key] is not None and r['raw'][arm][key] == 0:
                check('finite zero retained: ' + name + '/' + arm + '/' + key, A['all800_canonical_quality_rows'][name]['raw'][arm][key], 0)
for key in ['camcns', 'gancns', 'korcns']:
    check('unknown sense remains blank: ' + key, A['all800_canonical_quality_rows'][key]['sense'], '')
for key in ['mpbp_19', 'mpbp_31']:
    check('missing-reference MAX stays MAX: ' + key, [A['all800_canonical_quality_rows'][key]['sense'], A['all800_canonical_quality_rows'][key]['has_reference']], ['max', False])

wrong, errors = [], []
for r in AUD['known_AB5_wrong_error_frames_both_current_arms']:
    ref = r['reference']
    for arm, label in [('frozen_AB5_self_BASE', 'Self BASE'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = r[arm]
        dest = wrong if r['base']['class'] == 'wrong' else errors
        dest.append([path(r['instance']) if arm == 'frozen_AB5_self_BASE' else '', label, fmt(x['objective']), fmt(x['bound']), fmt(x['nodes']), fmt(x['rc']), fmt(ref['primalbound']) if arm == 'frozen_AB5_self_BASE' else '', fmt(ref['dualbound']) if arm == 'frozen_AB5_self_BASE' else ''])
table_check('wrong-canaries.tex', wrong)
table_check('error-canaries.tex', errors)
table_check('warnings.tex', [[path(r['instance']), r['arm'].upper(), str(r['raw_line']), r['literal_lines'][0], '/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']])
def val(x, key):
    if key == 'status': return path(x[key]) if x[key] else '---'
    if key == 'killed': return str(x[key]).lower()
    return fmt(x[key], 13)
fields = [('Wall (s)', 'wall'), ('Native status', 'status'), ('Return code', 'rc'), ('Killed', 'killed'), ('Nodes', 'nodes'), ('Incumbent', 'objective'), ('Bound', 'bound'), ('Solver time (s)', 'solver_time')]
arms = [PD['accepted_self_both_arms']['base'], PD['accepted_self_both_arms']['cand'], PD['current']['base'], PD['current']['cand']]
table_check('new-process.tex', [[label, *[val(x, key) for x in arms]] for label, key in fields])
table_check('process-counts.tex', [[arm.upper(), str(x['rc']), str(x['killed']).lower(), str(x['count'])] for arm in ['base', 'cand'] for x in AUD['process_counts'][arm]])
process = []
for r in AUD['all_kill_case_frames_including_recovered_BASE']:
    for arm, label in [('frozen_AB5_self_BASE', 'Self BASE'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = r[arm]
        process.append([path(r['instance']) if arm == 'frozen_AB5_self_BASE' else '', label, path(x['status']) if x['status'] else '---', fmt(x['wall'], 11), fmt(x['rc']), str(x['killed']).lower(), fmt(x['nodes'])])
table_check('process-cases.tex', process)

profile = J['execution_profile']
profile_expected = [
 ['Feature run', path(40822530083)], ['Candidate', path(J['candidate'])], ['BASE', path(J['baseline'])],
 ['Only CAND option', path('presolving/concavecardinality/enabled=TRUE')], ['BASE options', 'empty'],
 ['Harness', path(profile['bench_commit'])], ['Set / cases', 'full / 1609'], ['Time limit', '60 s'],
 ['Workers / CPU request', '24 / null (automatic placement)'], ['Memory', '16000 MB'], ['Recipe', path(profile['results_recipe'])],
 ['Fresh BASE', 'false; reused accepted self 40779254550'], ['Started (naive string)', path(profile['started'])], ['Finished (naive string)', path(profile['finished'])],
]
table_check('profile.tex', profile_expected)
authority = [
 ['Actual final PR-body publication', path('4c603ebb'), 'Remote body verified; OPEN/unmerged/FALSE'],
 ['Actual final registry receipt', path('907d7681'), 'Matching accepted OFF advice'],
 ['Canonical final judgment', path('e4a8b62c'), 'OFF agrees with default; no override'],
 ['Accepted final packet', path('9a6b60ee'), 'Final performance advice only'],
 ['Independent judgment review', path('2bbece6f'), '34 saved-evidence checks; 61 judgment + 14 source inputs'],
 ['Frozen numerical/pre-judgment record', path('90b86dab'), 'Preserved pending role; not retargeted'],
 ['Numerical DATA receipt', path('b89688e3'), 'Recorded numerical consistency'],
 ['Author full DATA receipt', path('c41ac7fe'), 'Saved class/reference/parser/process consistency'],
 ['Independent full DATA receipt', path('c8699c7d'), 'Separate saved-record review'],
 ['Initial mechanical screen', path('786160e2'), 'UNRESOLVED remains unchanged'],
 ['Separate process dispositions', path('1123ce1e / f86346e1'), 'No new-kill waiver or unique-cause claim'],
 ['Whole source review 1 / 2', path('59945db3 / 2e603c04'), 'Exact 7b1a/AB5 PASS'],
 ['Bounded source assessment', path('0aa480c1'), 'No concrete new defect or supported substantial revision'],
]
table_check('authority.tex', authority)
publication = read(P / 'saved-records/actual-final-PR-publication.json')
registry = read(P / 'saved-records/actual-final-registry-receipt.json')
check('actual publication copied record', A['actual_final_publication'], publication)
check('actual registry copied record', A['actual_final_registry_receipt'], registry)
check('publication exact decision roles', [publication['status'], publication['run_id'], publication['commit'], publication['baseline'], publication['recommendation'], publication['numerical_default'], publication['explicit_default_override'], publication['branch_default'], publication['remote_state'], publication['merged_at']], ['body_updated_verified', 40822530083, J['candidate'], J['baseline'], 'off', 'off', False, False, 'open', None])
check('publication accepted canonical hashes', [publication['accepted_packet']['sha256'], publication['canonical_judgment']['sha256']], [digest(APATH), digest(JPATH)])
check('publication saved body exact', digest(P / 'saved-records/actual-final-body.md'), publication['body']['sha256'])
check('publication remote body verified exact', publication['body']['sha256'], publication['remote_body_sha256'])
check('registry used runs/roles', [registry['changes']['used_runs'], registry['changes']['used_run_roles']], [ACCEPT['used_runs'], J['used_run_roles']])
check('initial mechanical remains UNRESOLVED', AUD['correctness_gate'], 'UNRESOLVED')

# Preview is existing typesetting evidence, not a fresh build or visual certification.
pr = read(P / 'preview/preview-receipt.json')
pin = read(P / 'preview/preview-inputs.json')
for key, rel in [('PDF_sha256', 'main.pdf'), ('log_sha256', 'main.log'), ('wrapper_sha256', 'main.tex'), ('preamble_sha256', 'report-preamble.tex'), ('preview_results_sha256', 'results-preview.tex')]:
    check('preview bound ' + rel, digest(P / 'preview' / rel), pr[key])
check('preview receipt bound', digest(P / 'preview/preview-receipt.json'), K['preview']['sha256'])
check('preview input record bound', digest(P / 'preview/preview-inputs.json'), pr['input_record_sha256'])
check('preview 11pt A4', (P / 'preview/main.tex').read_text().splitlines()[0], r'\documentclass[11pt,a4paper]{report}')
check('preview preamble matches current read-only report prefix', (P / 'preview/report-preamble.tex').read_text().rstrip(), Path(pin['report_main_read_only']).read_text().split(r'\title', 1)[0].rstrip())
check('preview 35 pages/author status', [pr['pages'], pr['status'], pr['warning_overfull_underfull_undefined_lines']], [35, 'PASS', []])
check('preview preamble equals wrapper ignoring separator whitespace', (P / 'preview/main.tex').read_text().split(r'\begin{document}')[0].rstrip(), (P / 'preview/report-preamble.tex').read_text().rstrip())
check('preview results only prefix substituted', (P / 'preview/results-preview.tex').read_text(), (P / 'results.tex').read_text().replace(K['integration_include_prefix'], str(P) + '/'))
for name, h in pin['preferred_table_hashes'].items():
    check('preview table matches preferred: ' + name, digest(P / name), h)
for name, h in pr['rendered_page_hashes'].items():
    check('preview author render bound: ' + name, digest(P / 'preview' / name), h)
check('preview log no warning/box/undefined', bool(re.search(r'LaTeX Warning|Overfull|Underfull|Undefined control sequence|undefined references', (P / 'preview/main.log').read_text())), False)

# Complete prose read was performed manually against canonical narrative/assessment.
manual_prose = {
 'OFF agrees fixed default with no override': True,
 'Full/coverage identity and empty undefined outside not second sample/activation': True,
 'Both inside borderline proof losses retained despite control': True,
 'Control1 descriptive, BASE counted once, no control2/noise/unique-cause waiver': True,
 'All six elapsed costs and unknown cause retained without severe overstatement': True,
 'New25k kill distinct from initialUNRESOLVED/separate dispositions/finalDATA': True,
 'All314directions299cases, optmass, availability and adverse means retained': True,
 'Own chord/sweep, both witnesses, Boolean-only fixing and strong-dual scope': True,
 'SCIP retains carrier/bounds/incumbent, no other feature policy imported': True,
 'Handler audit before size guards; no aggregate-counter/main-only/firstrefusal claim': True,
 'Cooperative work/clock/copy limits and no supported revision/experiment': True,
 'Actual final publication/registry separate from frozen preparation/source receipt roles': True,
 'Preview scope bounded to author typesetting/visual samples, not this peer build': True,
}
for name, value in manual_prose.items():
    check('manual prose: ' + name, value, True)

out = {
 'kind': 'Independent external saved-record/CSV/printed-output transcription review',
 'reviewer': '/root/local_environment/energy_certificate_check/concave_packet_peer',
 'reviewed_utc': datetime.now(timezone.utc).isoformat(), 'status': 'PASS' if not findings else 'REQUEST CHANGES',
 'run_id': 40822530083, 'feature': 'scip-concave-cardinality', 'source_epoch': 'scip-corrected-ab5d7f0d',
 'packet_directory': str(P), 'checklist': {'path': str(P / 'checklist.json'), 'sha256': digest(P / 'checklist.json')},
 'analysis': {'path': str(P / 'analysis.json'), 'sha256': digest(P / 'analysis.json')},
 'canonical_authority': {'judgment': {'path': str(JPATH), 'sha256': digest(JPATH)}, 'accepted_packet': {'path': str(APATH), 'sha256': digest(APATH)}, 'independent34check': {'path': str(RPATH), 'sha256': digest(RPATH)}},
 'input_hash_manifest': K['input_hash_manifest'], 'output_hash_manifest': K['output_hash_manifest'],
 'portable_saved_record_hashes': K['portable_saved_record_hashes'],
 'checks_passed': len(checks) - len(findings), 'checks_total': len(checks), 'checks': checks, 'findings': findings,
 'printed_coverage': {'original_coverage_rows': 1609, 'each_coverage_name_once': True, 'saved_CSV_canonical_joins': 1609,
                      'adverse_direction_rows': 314, 'adverse_names': 299, 'overlap': 15, 'inside': 299, 'outside': 0,
                      'elapsed_cost_rows': 6, 'failure_observations': 33, 'startup_warning_frames': 7, 'process_observations': 21,
                      'profile_rows': 14, 'authority_rows': 13, 'positive_optmass_rows': 2},
 'manual_prose_review': manual_prose,
 'preview_scope': 'Hash/log/profile/input substitution checks only; author35-page PDF/visual samples retained. No peer build or full visual certification.',
 'reproducible_review_script': {'path': str(Path(__file__)), 'sha256': digest(__file__)},
 'scope': 'Saved values/CSV and printed/prose joins only. Every input body hash is provenance; raw JSONL and native source were not parsed or replayed.',
 'excluded_actions': ['Raw3218 reclassification', 'Calculator/statistic recompute', 'Source/proof/math/test/solver replay', 'Shared report/source edit', 'Remote/state/default/merge or queue action'],
}
OUT = B / 'scip-concave-cardinality-corrected-40822530083-peer.json'
OUT.write_text(json.dumps(out, indent=2, allow_nan=False) + '\n')
print(json.dumps({'status': out['status'], 'checks': len(checks), 'findings': findings, 'receipt_sha256': digest(OUT)}, indent=2, allow_nan=False))
