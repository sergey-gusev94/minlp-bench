"""Render current707 frozen DATA tables only; no source or process audit."""
from pathlib import Path
from decimal import Decimal
import csv
import hashlib
import json

O = Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/independent-root-metrics-40966498449')
MP, QP, META = [O / n for n in ['root-metrics-prejudgment-v1.json', 'root-paired-limit-quality-v1.json', 'metadata-preparation-v1.json']]
OUT = {k: O / n for k, n in {
    'adverse': 'root-adverse-quality-v1.md', 'improved': 'root-improved-quality-v1.md',
    'availability': 'root-quality-availability-v1.md', 'original147': 'root-original-cohort-rows-v1.md',
    'receipt': 'supporting-tables-receipt-v1.json',
}.items()}
assert not any(p.exists() for p in OUT.values()), 'Output name already exists'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(MP) == '2816319f44d11aae400ad0c10707b94c560c9b060d4c62816043ad1ffe214358'
assert sha(QP) == '8280645d2d5efa04c802620da375f83baf50f29252bcc754b40247160b371ece'
assert sha(META) == '2065f2bf19d4aa3eb23bb10cfe6df94b07b9b7dd1847dfefbde8adfcfe3a35e0'
M = json.loads(MP.read_text())
Q = json.loads(QP.read_text(), parse_float=Decimal)
P = json.loads(META.read_text())
assert M['candidate'] == P['candidate'] == '707e35972e940c53ed439eb907aa02fabc95d846'
assert M['baseline'] == P['baseline'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert M['candidate_option'] == 'DISCOPT_BINARY_ALIASES=1'
selector = M['original_cohort']['selector']
assert selector == P['original_cohort']
names, S = selector['names'], set(selector['names'])
assert len(names) == len(S) == selector['count'] == 147
assert hashlib.sha256(('\n'.join(names) + '\n').encode()).hexdigest() == selector['sha256'] == '68a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc'
assert selector['later_refusals_remain'] and selector['no_admission_activation_or_outcome_inference']
assert M['source_admission_diagnostic']['count'] == 13
assert M['actual_BASE_identity']['origin_run'] == 40616068911
assert M['historical48_reference']['run_id'] == 40441271447
assert M['historical48_reference']['metadata']['workers'] == 48
assert M['actual_run_metadata']['workers'] == 24 and M['actual_run_metadata']['cpus'] is None
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
assert sha(REF) == M['input_hashes'][str(REF)] == '0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283'
inputs = [MP, QP, META, REF, Path(__file__)]
input_hashes = {str(p): sha(p) for p in inputs}
refs = {r['name']: r for r in csv.DictReader(REF.open(), delimiter=';')}
actual = {r['instance']: r for r in M['original_cohort']['rows']}
assert len(M['original_cohort']['rows']) == 147 and set(actual) == S
controls, control_rows = M['completed24_controls_descriptive'], {}
assert set(controls) == {'1', '2'}
for index, expected_run in [('1', 40644002760), ('2', 40771856920)]:
    control = controls[index]
    assert control['run_id'] == expected_run and control['source_both_arms'] == M['baseline']
    control_rows[index] = {r['instance']: r for r in control['original147_rows']}
    assert len(control['original147_rows']) == 147 and set(control_rows[index]) == S
    for n in names:
        assert all(control_rows[index][n][k] == actual[n][k]
                   for k in actual[n] if k.startswith('base_') or k in ['instance', 'ref_primal', 'ref_dual'])
for n in names:
    assert actual[n]['ref_primal'] == refs[n]['primalbound'] and actual[n]['ref_dual'] == refs[n]['dualbound']

rows = Q['all_rows']
wi, wb, bi, bb = [{e['instance'] for e in Q[key]} for key in
                 ['all_worse_incumbents', 'all_weaker_bounds', 'all_better_incumbents', 'all_better_bounds']]
adverse, improved = wi | wb, bi | bb
assert (len(wi), len(wb), len(adverse), len(wi & wb)) == (36, 162, 188, 10)
assert (len(bi), len(bb)) == (8, 36)
assert {e['instance'] for e in Q['all_adverse_rows']} == adverse
assert (len(adverse & S), len(adverse - S)) == (19, 169)
assert len(rows) == Q['summary']['instances'] == 999
assert (len(Q['incumbent_disappearances']), len(Q['finite_bound_disappearances']), len(Q['finite_bound_appearances'])) == (10, 8, 1)
assert Q['incumbent_appearances'] == []


def membership(ns):
    ns = set(ns)
    return {'total': len(ns), 'inside_original147': len(ns & S), 'outside_original147': len(ns - S)}


def cell(v):
    return 'missing' if v is None or v == '' else str(v).replace('|', '\\|')


def pair(values):
    return cell(values['base']) + ' → ' + cell(values['cand'])


def table(headers, values):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '|' + '|'.join(['---'] * len(headers)) + '|'] +
                     ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in values]) + '\n'


def process(e, arm):
    r = e['raw'][arm]
    return f"rc={r['rc']}; killed={json.dumps(r['killed'])}; status={cell(r['status'])}; raw line={r['raw_line']}"


HEADERS = ['Instance', 'In original 147', 'Sense', 'Incumbent change', 'Bound change',
           'Saved primal reference', 'Saved dual reference', 'BASE objective', '707 objective',
           'BASE bound', '707 bound', 'Raw wall s BASE → 707', 'Nodes BASE → 707',
           'Final gap BASE → 707', 'Primal-reference gap BASE → 707', 'Dual-reference gap BASE → 707',
           'Recorded BASE process', 'Recorded 707 process']


def quality_row(n):
    e = rows[n]
    assert e['in_original_cohort'] == (n in S)
    assert e['reference_primal'] == refs[n]['primalbound'] and e['reference_dual'] == refs[n]['dualbound']
    assert e['sense'] == refs[n]['objsense']
    return [n, 'yes' if n in S else 'no', e['sense'], e['incumbent_change'], e['bound_change'],
            e['reference_primal'], e['reference_dual'], e['raw']['base']['objective'], e['raw']['cand']['objective'],
            e['raw']['base']['bound'], e['raw']['cand']['bound'],
            pair({a: e['raw'][a]['wall'] for a in ['base', 'cand']}),
            pair({a: e['raw'][a]['nodes'] for a in ['base', 'cand']}),
            pair(e['final_gap']), pair(e['primal_gap']), pair(e['dual_gap']), process(e, 'base'), process(e, 'cand')]


def splits(ns):
    x = membership(ns)
    return f"{x['inside_original147']} inside/{x['outside_original147']} outside"


quality_role = (
    f'Values and directions are transcribed from the current frozen paired-limit quality record, SHA256 `{sha(QP)}`. '
    f'Its {len(rows)} paired limits and {Q["summary"]["with_reference"]} reference cases remain the complete quality population. '
    'Missing values remain missing; finite raw values, including negative values and zero, remain numeric. '
    'Process cells copy the current recorded rc/killed/status and raw line only; they are not a rawchecker or process certification. '
    'Full raw details remain in the quality JSON. A row may improve one quantity and worsen another, and both directions are retained. '
    'These tables add no original-point certification, causal claim or recommendation.\n\n'
)
adverse_text = (
    'Complete adverse-quality rows: Discopt aliases 707, run 40966498449\n\n'
    f'All {len(wi)} worse incumbents and {len(wb)} weaker bounds are retained: {len(adverse)} distinct rows with '
    f'{len(wi & wb)} overlaps. Adverse rows split {splits(adverse)}; worse incumbents split {splits(wi)}; '
    f'weaker bounds split {splits(wb)}. Membership uses the unchanged original 147-name exposure, including all later refusals.\n\n'
    + quality_role + table(HEADERS, [quality_row(n) for n in sorted(adverse)])
)
improved_text = (
    'Complete positive-quality rows: Discopt aliases 707, run 40966498449\n\n'
    f'All {len(bi)} better incumbents and {len(bb)} better bounds are retained: {len(improved)} distinct rows with '
    f'{len(bi & bb)} overlaps. Positive rows split {splits(improved)}; better incumbents split {splits(bi)}; '
    f'better bounds split {splits(bb)}. These current counts are computed from this run, rather than copied from afc. '
    'The rows are not a new performance subset and do not erase adverse changes, availability losses, completion losses or costs.\n\n'
    + quality_role + table(HEADERS, [quality_row(n) for n in sorted(improved)])
)
events = [('Incumbent disappears', 'incumbent_disappearances', 'objective', False),
          ('Finite bound disappears', 'finite_bound_disappearances', 'bound', False),
          ('Finite bound appears', 'finite_bound_appearances', 'bound', True)]
availability_rows, availability_counts, event_prose = [], {}, []
for label, key, scalar, appears in events:
    availability_counts[key] = membership(Q[key])
    event_prose.append(f"{label}: {len(Q[key])} ({splits(Q[key])})")
    for n in sorted(Q[key]):
        b, c = rows[n]['raw']['base'][scalar], rows[n]['raw']['cand'][scalar]
        assert (b is None and c is not None) if appears else (b is not None and c is None)
        availability_rows.append([label] + quality_row(n))
availability_text = (
    'Complete scalar-availability changes: Discopt aliases 707, run 40966498449\n\n'
    + '; '.join(event_prose) + '. There are no incumbent appearances. '
    'Every current name is retained below. Lost incumbents and lost bounds are explicit availability changes, '
    'rather than ordinary finite-value changes; appearances remain visible among positive changes.\n\n'
    + quality_role + table(['Availability event'] + HEADERS, availability_rows)
)

cohort_rows = []
for n in names:
    for label, row, arm in [
        ('Fixed BASE (874, origin 40616068911)', actual[n], 'base'),
        ('707 CAND (40966498449)', actual[n], 'cand'),
        ('Control 1 CAND (40644002760)', control_rows['1'][n], 'cand'),
        ('Control 2 CAND (40771856920)', control_rows['2'][n], 'cand'),
    ]:
        cohort_rows.append([n, refs[n]['objsense'], row['ref_primal'], row['ref_dual'], label,
                            row[arm + '_class'] + '/' + row[arm + '_status'], row[arm + '_time'],
                            row[arm + '_objective'], row[arm + '_bound'], row[arm + '_gap'], row[arm + '_nodes']])
assert len(cohort_rows) == 147 * 4
assert M['full']['gained'] == ['ising2_5-300_5555']
assert set(M['full']['lost']) == {'tspn08', 'cvxnonsep_psig20', 'squfl020-150'}
assert set(M['full']['borderline_flips']) == {'cvxnonsep_psig20', 'squfl020-150'}
assert not set(M['full']['lost']) & S
costs = M['uncapped_all_class_raw_walls']['all_increases_over5s']
assert len(costs) == 21 and not any(e['in_original_cohort'] for e in costs)
assert M['uncapped_all_class_raw_walls']['strict_severe'] == []
cm, fm = M['original_cohort']['metrics'], M['full']
cohort_text = (
    'Complete original 147 exposure and both controls: Discopt aliases 707, run 40966498449\n\n'
    f'All {len(names)} original names are retained, membership SHA256 `{selector["sha256"]}`, with four observations per name. '
    'The exposure includes all later refusals. The separate 13-case static source diagnostic is neither a performance selector '
    'nor a runtime activation count. All 1609 instances remain primary. Rows retain the official CSV strings; objective sense '
    'comes only from the reference metadata already bound by the current metrics.\n\n'
    'The actual fixed BASE used 24 workers and source 874 from the BASE arm of 40616068911. Its CAND was source 10e73 '
    'count-frontier and is not used as a baseline or noise sample. The source 874 self-comparison 40441271447 used 48 workers '
    'with pinned CPU placement; it is historical calibration, distinct from the current BASE with 24 workers and automatic placement. '
    'The completed empty-option controls 40644002760 and 40771856920 have source 874 in both arms. Their CAND observations '
    'are descriptive only and repeated cached BASE counts once. They establish no fresh matching-profile noise, independence, '
    'confidence interval, unique cause, marginal feature cost or automatic rescore.\n\n'
    f'The original exposure finishes {cm["finished"]["base"]} → {cm["finished"]["cand"]}, with the clear ising2_5-300_5555 '
    f'gain and no inside completion loss. Its SGM ratio is {cm["sgm_ratio"]}; the ratio over the {cm["both_finished"]} cases '
    f'finished by both arms is {cm["both_finished_sgm_ratio"]}. Full 1609 finishes {fm["finished"]["base"]} → {fm["finished"]["cand"]}. '
    'All three completion losses are outside the original exposure: tspn08 is clear; cvxnonsep_psig20 and squfl020-150 '
    'are borderline. All remain charged. The current data retain 21 raw wall increases over 5 seconds, all outside the original exposure, '
    'and zero strict severe slowdowns. Controls do not waive these losses, costs or quality changes.\n\n'
    'The prior afc run 40957509506 remains withdrawn history in its own unchanged packet. Its numbers and process dispositions '
    'are not current 707 observations or a causal cure comparison. This table does not certify the current parabol_p diagnostic '
    'or import the prior afc API failure as a current process disposition.\n\n'
    + table(['Instance', 'Sense', 'Saved primal reference', 'Saved dual reference', 'Observation', 'Class/status',
             'Official CSV wall s', 'Objective', 'Bound', 'CSV final gap', 'Nodes'], cohort_rows)
)
assert input_hashes == {str(p): sha(p) for p in inputs}, 'Frozen input changed while read'
for key, text in [('adverse', adverse_text), ('improved', improved_text),
                  ('availability', availability_text), ('original147', cohort_text)]:
    with OUT[key].open('x') as stream:
        stream.write(text)
receipt = {
    'kind': 'Separate current707 supporting DATA tables; no new gate',
    'result': 'PASS for frozen-row membership, coverage and transcription only',
    'candidate': M['candidate'], 'run_id': M['run_id'], 'input_hashes': input_hashes,
    'reference_metadata_role': 'Reference metadata already bound by M (0ec2cb) read only to supply nonpaired objective senses; no quality reconstruction',
    'outputs': {str(p): sha(p) for key, p in OUT.items() if key != 'receipt'},
    'adverse': {'worse_incumbents': membership(wi), 'weaker_bounds': membership(wb),
                'union': membership(adverse), 'overlap': membership(wi & wb)},
    'positive': {'better_incumbents': membership(bi), 'better_bounds': membership(bb),
                 'union': membership(improved), 'overlap': membership(bi & bb)},
    'rows_with_both_adverse_and_positive_quantity': sorted(adverse & improved),
    'availability': availability_counts, 'availability_event_rows': len(availability_rows),
    'availability_names': {key: Q[key] for _, key, _, _ in events}, 'incumbent_appearances': [],
    'original147': {'count': len(names), 'membership_sha256': selector['sha256'], 'table_rows': len(cohort_rows),
                    'all_later_refusals_retained': True, 'static13_not_selector': True,
                    'observation_roles': ['874 BASE40616068911', '707 CAND40966498449',
                                          '874 control1 CAND40644002760', '874 control2 CAND40771856920']},
    'current_process_cells': 'Literal current Q rc/killed/status/raw-line fields only; no rawchecker/process certification or inherited parabol_p status',
    'historical48_noise_distinct_from_actual24_BASE': True,
    'origin_CAND10e73_not_baseline_or_noise': True,
    'afc_history_not_current707_or_causal_cure_comparison': True,
    'scope': 'Only frozen current M/Q/ownmetadata and its reference metadata. No source/proof/tests/solves/remote, rawchecker/process certification, metrics/note/finalROOT/source/report edit or recommendation.',
    'recommendation': None, 'new_gate': False,
}
with OUT['receipt'].open('x') as stream:
    json.dump(receipt, stream, indent=2, allow_nan=False)
    stream.write('\n')
print(json.dumps({'script': sha(Path(__file__)), 'outputs': {key: sha(p) for key, p in OUT.items()},
                  'positive_counts': receipt['positive']}, indent=2))
