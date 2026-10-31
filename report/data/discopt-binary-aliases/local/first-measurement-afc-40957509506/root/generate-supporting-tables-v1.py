"""Render frozen Discopt aliases DATA tables; no solves or source review."""
from pathlib import Path
from decimal import Decimal
import csv
import hashlib
import json

O = Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/independent-root-metrics-40957509506')
MP = O / 'root-metrics-prejudgment-v1.json'
QP = O / 'root-paired-limit-quality-v1.json'
META = O / 'metadata-preparation-v1.json'
OUT = {key: O / name for key, name in {
    'adverse': 'root-adverse-quality-v1.md',
    'improved': 'root-improved-quality-v1.md',
    'availability': 'root-quality-availability-v1.md',
    'original147': 'root-original-cohort-rows-v1.md',
    'receipt': 'supporting-tables-receipt-v1.json',
}.items()}
assert not any(p.exists() for p in OUT.values()), 'Unshared output name already exists'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(MP) == '57fb14112d1058b517dbbc6aa9d76f77439a33a1f63703ea31fb1eec5890d016'
assert sha(QP) == '28d7fe3053463e4cc96645c7c4553a377f1e710f0becda86728ef20edb1a914b'
assert sha(META) == 'ac3b219d03e96318eef55f6b094d13dfe300fa59195f40b23828a38f0e2b263d'
M = json.loads(MP.read_text())
Q = json.loads(QP.read_text(), parse_float=Decimal)
P = json.loads(META.read_text())
assert M['candidate'] == P['candidate'] == 'afc3234cb8615c9b0d3f06a936f331dda359a23e'
assert M['baseline'] == P['baseline'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert M['candidate_option'] == 'DISCOPT_BINARY_ALIASES=1'
selector = M['original_cohort']['selector']
assert selector == P['original_cohort']
names = selector['names']
S = set(names)
assert len(names) == len(S) == selector['count'] == 147
assert hashlib.sha256(('\n'.join(names) + '\n').encode()).hexdigest() == selector['sha256'] == '68a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc'
assert selector['later_refusals_remain'] and selector['no_admission_activation_or_outcome_inference']
assert M['source_admission_diagnostic']['count'] == 13
assert M['actual_BASE_identity']['origin_run'] == 40616068911
assert M['historical48_reference']['run_id'] == 40441271447
assert M['historical48_reference']['metadata']['workers'] == 48
assert M['actual_run_metadata']['workers'] == 24 and M['actual_run_metadata']['cpus'] is None

# The frozen CSV rows lack sense. Read only the reference metadata already bound by M.
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
assert sha(REF) == M['input_hashes'][str(REF)] == '0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283'
inputs = [MP, QP, META, REF, Path(__file__)]
input_hashes = {str(p): sha(p) for p in inputs}
refs = {r['name']: r for r in csv.DictReader(REF.open(), delimiter=';')}
actual = {r['instance']: r for r in M['original_cohort']['rows']}
controls = M['completed24_controls_descriptive']
assert set(actual) == S and set(controls) == {'1', '2'}
control_rows = {}
for index, expected_run in [('1', 40644002760), ('2', 40771856920)]:
    control = controls[index]
    assert control['run_id'] == expected_run and control['source_both_arms'] == M['baseline']
    control_rows[index] = {r['instance']: r for r in control['original147_rows']}
    assert len(control['original147_rows']) == 147 and set(control_rows[index]) == S
    for n in names:
        assert all(control_rows[index][n][k] == actual[n][k]
                   for k in actual[n] if k.startswith('base_') or k in ['instance', 'ref_primal', 'ref_dual'])
for n in names:
    assert actual[n]['ref_primal'] == refs[n]['primalbound']
    assert actual[n]['ref_dual'] == refs[n]['dualbound']

rows = Q['all_rows']
wi = {e['instance'] for e in Q['all_worse_incumbents']}
wb = {e['instance'] for e in Q['all_weaker_bounds']}
bi = {e['instance'] for e in Q['all_better_incumbents']}
bb = {e['instance'] for e in Q['all_better_bounds']}
adverse = wi | wb
improved = bi | bb
assert (len(wi), len(wb), len(adverse), len(wi & wb)) == (39, 161, 191, 9)
assert (len(bi), len(bb), len(improved), len(bi & bb)) == (9, 39, 45, 3)
assert {e['instance'] for e in Q['all_adverse_rows']} == adverse
assert (len(adverse & S), len(improved & S)) == (20, 5)
assert len(Q['incumbent_disappearances']) == 10 and len(Q['finite_bound_disappearances']) == 11
assert len(Q['finite_bound_appearances']) == 3 and Q['incumbent_appearances'] == []
assert set(Q['incumbent_disappearances']) & S == {'color_lab6b_4x20', 'qap'}
assert not (set(Q['finite_bound_disappearances']) | set(Q['finite_bound_appearances'])) & S


def membership(ns):
    ns = set(ns)
    return {'total': len(ns), 'inside_original147': len(ns & S), 'outside_original147': len(ns - S)}


def cell(value):
    return 'missing' if value is None or value == '' else str(value).replace('|', '\\|')


def pair(values):
    return cell(values['base']) + ' → ' + cell(values['cand'])


def table(headers, values):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '|' + '|'.join(['---'] * len(headers)) + '|'] +
                     ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in values]) + '\n'


HEADERS = ['Instance', 'In original 147', 'Sense', 'Incumbent change', 'Bound change',
           'Saved primal reference', 'Saved dual reference', 'BASE objective', 'CAND objective',
           'BASE bound', 'CAND bound', 'Raw wall s BASE → CAND', 'Nodes BASE → CAND',
           'Final gap BASE → CAND', 'Primal-reference gap BASE → CAND', 'Dual-reference gap BASE → CAND']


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
            pair(e['final_gap']), pair(e['primal_gap']), pair(e['dual_gap'])]


quality_role = (
    f'Values and directions are copied from frozen root-paired-limit-quality-v1.json SHA256 `{sha(QP)}`. '
    'Its complete 999 paired limits, 957 reference cases, raw records and arithmetic remain authoritative. '
    'Tables preserve missing values and finite raw scalars, including negative values and zero. '
    'They do not rerun the checker, certify original points or process diagnostics, diagnose a source cause, '
    'or make a recommendation. A row can improve one quantity and worsen another; both directions are shown.\n\n'
)
adverse_text = (
    'Complete adverse-quality rows: Discopt aliases 40957509506\n\n'
    'All 39 worse incumbents and 161 weaker bounds are retained: 191 distinct rows with nine overlaps. '
    'There are 20 adverse rows inside the original 147 and 171 outside. Worse incumbents split 8 inside/31 outside; '
    'weaker bounds split 16 inside/145 outside. The original 147 is the unchanged structural exposure, '
    'including every later refusal; the separate 13-case source diagnostic is not a selector.\n\n'
    + quality_role + table(HEADERS, [quality_row(n) for n in sorted(adverse)])
)
improved_text = (
    'Complete improved-quality rows: Discopt aliases 40957509506\n\n'
    'All nine better incumbents and 39 better bounds are retained: 45 distinct rows with three overlaps. '
    'There are five improved rows inside the original 147 and 40 outside. Better incumbents split 4 inside/5 outside; '
    'better bounds split 3 inside/36 outside. These rows are not a new performance subset and do not offset or erase '
    'the complete adverse rows, availability changes or completion losses.\n\n'
    + quality_role + table(HEADERS, [quality_row(n) for n in sorted(improved)])
)
events = [
    ('Incumbent disappears', 'incumbent_disappearances', 'objective', False),
    ('Finite bound disappears', 'finite_bound_disappearances', 'bound', False),
    ('Finite bound appears', 'finite_bound_appearances', 'bound', True),
]
availability_rows = []
availability_counts = {}
for label, key, scalar, appears in events:
    availability_counts[key] = membership(Q[key])
    for n in sorted(Q[key]):
        b, c = rows[n]['raw']['base'][scalar], rows[n]['raw']['cand'][scalar]
        assert (b is None and c is not None) if appears else (b is not None and c is None)
        availability_rows.append([label] + quality_row(n))
assert len(availability_rows) == 24
availability_text = (
    'Complete scalar-availability changes: Discopt aliases 40957509506\n\n'
    'All ten incumbent disappearances are listed: two inside the original 147 (color_lab6b_4x20 and qap), '
    'eight outside. All eleven finite-bound losses and all three finite-bound appearances are outside the original 147. '
    'There are no incumbent appearances. Each event is kept explicitly, including missing values; '
    'a lost incumbent or bound is not described as an ordinary finite-value change. '
    'These events are also retained in the corresponding adverse or improved tables.\n\n'
    + quality_role + table(['Availability event'] + HEADERS, availability_rows)
)

cohort_rows = []
for n in names:
    for label, row, arm in [
        ('Fixed BASE (874, origin 40616068911)', actual[n], 'base'),
        ('Aliases CAND (40957509506)', actual[n], 'cand'),
        ('Control 1 CAND (40644002760)', control_rows['1'][n], 'cand'),
        ('Control 2 CAND (40771856920)', control_rows['2'][n], 'cand'),
    ]:
        cohort_rows.append([n, refs[n]['objsense'], row['ref_primal'], row['ref_dual'], label,
                            row[arm + '_class'] + '/' + row[arm + '_status'], row[arm + '_time'],
                            row[arm + '_objective'], row[arm + '_bound'], row[arm + '_gap'], row[arm + '_nodes']])
assert len(cohort_rows) == 588
assert M['full']['finished'] == {'base': 609, 'cand': 608}
assert M['full']['gained'] == ['ising2_5-300_5555']
assert set(M['full']['lost']) == {'cvxnonsep_psig20', 'squfl020-150'}
assert set(M['full']['borderline_flips']) == {'cvxnonsep_psig20', 'squfl020-150'}
assert not set(M['full']['lost']) & S
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s']) == 20
assert M['uncapped_all_class_raw_walls']['strict_severe'] == []
cohort_text = (
    'Complete original 147 exposure and both controls: Discopt aliases 40957509506\n\n'
    f'All 147 original names are retained, membership SHA256 `{selector["sha256"]}`, with four observations per name. '
    'This structural exposure from necessary header conditions includes every later refusal. The separate 13-case '
    'source plan diagnostic with clocks disabled is not a performance selector or runtime activation count. All 1609 instances remain primary. '
    'The table copies the official CSV strings from the frozen metrics, with objective sense from the already-bound '
    'reference metadata. Missing gaps remain missing; times are the official rounded CSV wall values.\n\n'
    'The actual fixed BASE used 24 workers and source 874 from the BASE arm of 40616068911. That run\'s CAND is source 10e73 '
    'count-frontier, which is not used as a baseline or noise sample. The source 874 self-comparison 40441271447 used '
    '48 workers with pinned CPU placement; it is distinct from the current BASE with 24 workers and automatic placement. '
    'The completed empty-option controls 40644002760 and 40771856920 have source 874 in both arms and supply descriptive '
    'CAND observations below. Cached BASE is counted once. No fresh matching-profile noise, independence, confidence '
    'interval, causal explanation, marginal feature cost or automatic feature rescore follows from these rows.\n\n'
    'The original 147 finishes 76 → 77, with the clear ising2_5-300_5555 completion gain and no inside completion loss. '
    'Its SGM ratio is 1.0066301894660414; the ratio over the 76 cases finished by both arms is 1.0499617978842017. Full 1609 finishes 609 → 608: '
    'the two outside losses cvxnonsep_psig20 and squfl020-150 are borderline and remain charged. '
    'The frozen full data retain 20 raw wall increases over 5 seconds and zero strict severe slowdowns; '
    'neither those costs nor the quality/availability changes are waived by controls or unchanged baseline source.\n\n'
    + table(['Instance', 'Sense', 'Saved primal reference', 'Saved dual reference', 'Observation',
             'Class/status', 'Official CSV wall s', 'Objective', 'Bound', 'CSV final gap', 'Nodes'], cohort_rows)
)
assert input_hashes == {str(p): sha(p) for p in inputs}, 'Frozen input changed while read'
for key, text in [('adverse', adverse_text), ('improved', improved_text),
                  ('availability', availability_text), ('original147', cohort_text)]:
    with OUT[key].open('x') as stream:
        stream.write(text)
receipt = {
    'kind': 'Separate Discopt aliases supporting DATA tables; no new gate',
    'result': 'PASS for frozen-row coverage, membership and transcription only',
    'input_hashes': input_hashes,
    'reference_metadata_role': 'Reference metadata already bound by M (0ec2cb) read only to provide objective sense for nonpaired original147 rows; no quality arithmetic or source review',
    'outputs': {str(p): sha(p) for key, p in OUT.items() if key != 'receipt'},
    'adverse': {'worse_incumbents': membership(wi), 'weaker_bounds': membership(wb),
                 'union': membership(adverse), 'overlap': membership(wi & wb)},
    'improved': {'better_incumbents': membership(bi), 'better_bounds': membership(bb),
                  'union': membership(improved), 'overlap': membership(bi & bb)},
    'rows_with_both_adverse_and_improved_quantity': sorted(adverse & improved),
    'availability': availability_counts,
    'availability_event_rows': 24, 'incumbent_appearances': [],
    'original147': {'count': 147, 'membership_sha256': selector['sha256'], 'table_rows': 588,
                     'all_later_refusals_retained': True, 'diagnostic13_is_not_selector': True,
                     'observations': ['fixed874 BASE40616068911', 'aliases CAND40957509506',
                                      '874 control1 CAND40644002760', '874 control2 CAND40771856920']},
    'historical48_noise_and_actual24_BASE_roles_separate': True,
    'origin406160_CAND10e73_frontier_not_baseline_or_noise_sample': True,
    'scope': 'Frozen M/Q/current metadata only, plus its bound objective-sense metadata; no new source/math/proof/tests/solves/remote action or rawchecker/process certification. No SCIP process labels are imported. Metrics/note/finalROOT/source/report remain unchanged.',
    'recommendation': None, 'new_gate': False,
}
with OUT['receipt'].open('x') as stream:
    json.dump(receipt, stream, indent=2, allow_nan=False)
    stream.write('\n')
print(json.dumps({'script': sha(Path(__file__)), 'outputs': {key: sha(p) for key, p in OUT.items()}}, indent=2))
