"""Independent saved-record factual review of final quadratic discussion."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

OUT = Path(__file__).parent
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
AD = C / 'campaign-adjudication/scip-integer-quadratic-scip-corrected-ab5d7f0d-40823027721'
JFILE = C / 'integer-quadratic/scip-corrected-ab5d7f0d/decision-delegated-final-40823027721-v1.json'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs, checks = {}, []


def check(name, condition):
    assert condition, name
    checks.append({'check': name, 'result': 'PASS'})


def read(path, expected=None):
    path = Path(path)
    digest = sha(path)
    if expected:
        check('Exact saved input hash: ' + path.name, digest == expected)
    inputs[str(path)] = digest
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


def apply_unified(original, patch):
    old, lines = original.splitlines(keepends=True), patch.splitlines(keepends=True)
    out, cursor, i = [], 0, 2
    while i < len(lines):
        m = re.match(r'@@ -(\d+)(?:,\d+)? \+\d+(?:,\d+)? @@', lines[i])
        assert m, lines[i]
        start = int(m.group(1)) - 1
        out.extend(old[cursor:start])
        cursor, i = start, i + 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            if line.startswith(' '):
                assert old[cursor] == line[1:]
                out.append(old[cursor])
                cursor += 1
            elif line.startswith('-'):
                assert old[cursor] == line[1:]
                cursor += 1
            elif line.startswith('+'):
                out.append(line[1:])
            else:
                raise AssertionError(line)
            i += 1
    out.extend(old[cursor:])
    return ''.join(out)


freeze = read(OUT / 'frozen-update.json', '2970e9e8e4bcd861e65adeb0bbcda194c21a756e170d6cb8b56a4f11edc524b9')
xref = read(OUT / 'xref-update-v2.json', '5122f0051b97c54df6998dc9590ec969522fcc8608a0cc5edffd21f07a3e5a94')
base = read(OUT / 'discussion-after.tex', '61306ce50d186e653e417c5724b1e08061c7bdb1baf7d22c9f29d1cc0de9f13a')
payload = read(OUT / 'discussion-after-xref-v2.tex', 'a081d0b1984ca6c180b77d9ffd654e3c4f9c446a680e7adb5665820d469cca4b')
before = read(OUT / 'discussion-before.tex', '797ce8c3fe772baed609c0de6ae1836bf2953fbfa93e7c77cc021fc10d81cd9f')
j = read(JFILE, '7b44209d8808a93ca999b94d8275c518ca4f1be0cf4d85ff9a8d44afee786d59')
accepted = read(AD / 'accepted-final-packet-v1.json', 'e8ef63d0875f63fffddaea00754db692cd597a71370aa6d9904a0b3d8766d211')
read(AD / 'review-independent-v1.json', '7e151ad85b94bb73d143a49764e9fcaf94bb9ff02219a7af928053aac71f12c1')
source = read(AD / 'source-assessment-v1.json', '1f311bb5aad2d5cdc57e9744eb8de9b29389414b8b32cfa75649b79dda594705')
read(AD / 'source-assessment-v1.md', '1f89057f795bc4ff9c47d855d7fc5c1da23e7988da8a57c865e6cc809c04ded3')
read(AD / 'judgment-narrative-v1.md', '1c2a82b5fab657d7dbe10d943f69c88437c4746b9e5c33507ca3bc5ed1b0a370')
benefit = read(AD / 'prospective-benefit-context-v1.json', '6c8d2605a05632cce41662b0a7406f16d3507cd886eba04e2f9d8f54bf31ce07')
outside = read(j['outside_class_control_context']['path'], j['outside_class_control_context']['sha256'])
raw_v2 = read(j['data_acceptance']['ACTIVE_independent_raw_v2']['path'], j['data_acceptance']['ACTIVE_independent_raw_v2']['sha256'])
role = read(j['data_acceptance']['independent_receipt_role_addendum']['path'], j['data_acceptance']['independent_receipt_role_addendum']['sha256'])
discopt_path = W / 'report/results/discopt-integer-quadratic.tex'
discopt = read(discopt_path, freeze['input_hashes'][str(discopt_path)])
flat = ' '.join(payload.split())
for prefix, old, new, manifest in [('discussion', before, base, freeze), ('discussion-xref-v2', base, payload, xref), ('discussion-v2', before, payload, xref)]:
    for suffix, left, right in [('forward', old, new), ('reverse', new, old)]:
        path = OUT / (prefix + '-' + suffix + '.patch')
        patch = read(path, manifest['output_hashes'][str(path)])
        check('Exact in-memory patch application: ' + path.name, apply_unified(left, patch) == right)
change = xref['exact_change']
check('Only one additive xref change', base.count(change['before']) == 1 and payload.count(change['after']) == 1)
check('All other corrected-base bytes carry', base.replace(change['before'], change['after'], 1) == payload)
check('Additive xref reversal exact', payload.replace(change['after'], change['before'], 1) == base)
check('Original live table citation restored exactly', '\n(Table~\\ref{tab:topic-results-integer-quadratic}).' in before and '\n(Table~\\ref{tab:topic-results-integer-quadratic}).' in payload)
check('No preview-only result stub in final payload', 'preview-only' not in payload and '\\begin{table}' not in payload)
check('Exact current candidate', freeze['candidate'] == j['candidate'] == '848168cec8078789386ca6741e0134217fcef0d0')
check('Corrected AB5 baseline', freeze['baseline'] == j['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')
check('Correct current run', freeze['run'] == j['run_id'] == 40823027721)
check('Correct target parent', freeze['target_parent'] == 'fab4ef7fb1bc1fcebaa3f791134316cf7cf213b1')
check('Accepted ON recommendation', accepted['accepted_recommendation'] == j['recommendation'] == 'on')
check('Strict numerical default OFF', accepted['numerical_default'] == j['numerical_default'] == 'off')
check('Explicit current override', accepted['explicit_default_override'] is j['explicit_default_override'] is True)
check('Full guard failed without rounding', j['default_rule_evaluation']['full_ratio_at_most_1_01'] is False and j['default_rule_evaluation']['threshold_rounded_or_changed'] is False)
for value in ['1.0101338957715873', '1.01', '0.0001338957715873']:
    check('Override precision printed: ' + value, '$' + value + '$' in payload)
check('No old ON promotion', 'Older native ON advice is historical' in flat and 'inheritance' in flat)
check('No full-library net win claim', 'full-library net time win' in flat and accepted['full_library_net_time_improvement_established'] is False)
check('Original FIFTEEN declaration retained', j['original_cohort']['selector']['count'] == 15 and 'original FIFTEEN' in flat)
check('All fifteen remain solved', j['original_cohort']['metrics']['finished'] == {'base': 15, 'cand': 15} and 'All fifteen remain solved' in flat)
for field, value in [('rounded_BASE_sum_seconds', '23.10'), ('rounded_CAND_sum_seconds', '0.62'), ('rounded_saving_seconds', '22.48')]:
    check('Saved prospective total ' + field, benefit[field] == value and value in payload)
check('Nine positive-to-zero cases', len(benefit['positive_to_zero_nodes']) == 9 and 'nine positive node counts becoming zero' in flat)
check('Two already zero and four retain positive nodes', len(benefit['already_zero_nodes']) == 2 and len(benefit['remaining_positive_nodes']) == 4 and 'Two were already zero and four retain positive counts' in flat)
check('Not fifteen activations', 'neither fifteen activations' in flat)
nvs11 = next(r for r in j['original_cohort']['rows'] if r['instance'] == 'nvs11')
check('nvs11 distinct finite tuple printed', nvs11['base_objective'] == nvs11['base_bound'] == '-431.000000000003' and nvs11['cand_objective'] == nvs11['cand_bound'] == '-431.0' and '$-431.000000000003$' in payload and '$-431.0$' in payload)
check('No universal point/scalar identity', 'identical scalars or points are not claimed for every target' in flat)
check('Full798 to796 retained', j['full']['finished'] == {'base': 798, 'cand': 796} and '$798\\to796$' in payload)
check('No full gain invented', j['full']['gained'] == [] and 'with no gains' in flat)
check('Current common796 ratio', j['full']['both_finished_sgm_ratio'] == 1.028005045310299 and '$1.028005045310299$' in payload)
check('Only actual losses blend480 and fo8', j['full']['lost'] == ['blend480', 'fo8'] and j['original_cohort']['outside_metrics']['lost'] == ['blend480', 'fo8'])
check('Both losses retain borderline class', j['full']['borderline_flips'] == ['blend480', 'fo8'] and 'BASE proofs occur after 55 seconds' in flat)
check('Control repeats both current proof-loss classes', j['completed_control1_context']['full']['lost'] == ['blend480', 'fo8'] and 'control 1 repeats both loss classes' in flat)
check('Outside1594 classes match only at class level', outside['outside_rows'] == 1594 and outside['candidate_class_differences'] == [] and 'all 1594 outside-FIFTEEN candidate classes match that control' in flat)
check('Bounded baseline explanation attributed to acceptance', 'accepted override uses this bounded baseline-execution explanation' in flat and 'bounded baseline-execution level' in j['override']['loss_condition'])
check('No scalar/process/time equality cause or automatic waiver', 'does not establish scalar, process or time equality, a unique cause, zero overhead or an automatic waiver' in flat)
check('Both actual losses remain charged', 'Both actual losses remain charged' in flat)
check('Five uncapped costs retained', len(j['uncapped_all_class_raw_walls']['all_increases_over5s']) == 5 and 'All five uncapped elapsed costs above five seconds remain' in flat)
check('No strict severe slowdown', j['uncapped_all_class_raw_walls']['strict_severe'] == [] and 'no strict severe slowdown' in flat)
q = j['paired_limit_quality']
check('800 paired limits', q['summary']['instances'] == 800 and 'Across 800 paired limits' in flat)
for field, value in [('worse_incumbents', 33), ('weaker_bounds', 289), ('overlap', 18), ('adverse_union', 304)]:
    check('Saved quality count ' + field, q[field] == value and str(value) in payload)
check('All304 adverse outside FIFTEEN', q['adverse_inside'] == 0 and q['adverse_outside'] == 304 and 'all outside FIFTEEN' in flat)
check('No directional paired-limit improvement', q['summary']['incumbent_change']['better'] == q['summary']['bound_change']['better'] == 0 and 'no directional improvement' in flat)
check('No incumbent or finite-bound availability loss', q['incumbent_appearances'] == q['incumbent_disappearances'] == q['finite_bound_disappearances'] == [] and 'incumbent/bound availability loss' in flat)
check('All three full mean gaps worsen', all(q['summary'][k][1] > q['summary'][k][0] for k in ['final_gap', 'primal_gap', 'dual_gap']) and 'all three full mean gaps worsen' in flat)
check('FIFTEEN has no paired-limit rows and gap means N/A', q['cohort_summary']['instances'] == 0 and q['cohort_summary']['final_gap'] == [None, None] and 'FIFTEEN has no paired-limit rows; its gap means are N/A' in flat)
p = j['individual_process_resolution']
check('New25k remains real unknown risk', p['final_raw_resolution']['newkill_remains_real_process_risk'] is True and p['final_raw_resolution']['unknown_cause'] is True and 'real process risk' in flat and 'unknown cause' in flat)
check('Killed25k has no final tuple', p['current_case']['cand']['killed'] is True and p['current_case']['cand']['objective'] is None and p['current_case']['cand']['bound'] is None and 'no final tuple' in flat)
check('Both accepted self arms returned normally', 'absent from both accepted self kill sets' in flat and 'Both accepted self arms return normally' in ' '.join(p['limits']))
check('Startup rejection not accepted final certificate', p['final_raw_resolution']['startup_candidate_rejected_before_presolving'] is True and 'rejected before presolving, not a final accepted point or certificate' in flat)
check('Initial mechanical UNRESOLVED preserved', p['initial_mechanical_screen']['status_retained'] == 'UNRESOLVED' and '\\texttt{8d279566} screen remains UNRESOLVED' in payload)
check('Final DATA consistency does not waive risk', 'resolve saved parser/class/process consistency only' in flat and 'Earlier kills and equal limit classes provide no waiver' in flat)
check('ACTIVE rawv2 PASS correctly identified', raw_v2['result'] == 'PASS' and '\\texttt{05c03721}' in payload)
check('Role addendum correctly identified', role['active_independent_receipt']['sha256'] == j['data_acceptance']['ACTIVE_independent_raw_v2']['sha256'] and '\\texttt{aaecf622}' in payload)
check('V1 remains receipt metadata history', 'metadata-only template error' in role['superseded_independent_receipt']['role'] and 'v1 remains metadata history' in flat)
check('Underlying calculations unchanged', role['underlying_raw_class_quality_process_calculations_unchanged'] is True and 'underlying raw, class, quality and process calculations are unchanged' in flat)
check('Same four wrong and seven errors retained', j['correctness']['same_wrong_count'] == 4 and j['correctness']['same_error_count'] == 7 and 'four wrong flags and seven errors' in flat)
check('No global correctness/fresh point-replay claim', 'not a global correctness claim or fresh original-point replay' in flat)
check('No demonstrated source bug', source['revision_assessment']['concrete_bug_found'] is False and 'no demonstrated new bug' in flat)
check('No substantial revision supported', source['revision_assessment']['supported_substantial_revision_found'] is False and 'supported substantial revision' in flat)
check('No extra experiment proposed', source['revision_assessment']['extra_experiment_requested'] is False and 'proposed no extra experiment' in flat)
check('Fresh-factory residual costs retained', 'fresh-factory, registration, capture and refusal costs remain possible' in flat and 'not universally detected' in source['observations']['copy_factory_limit'])
check('Proof/witness/integer-fixing roles stay separate', 'exact rational proof, every-operand callback-free numerical replay and integer-only fixing contract retain their separate roles' in flat)
check('Traces costs and outside causes remain unknown', 'Complete official activation and progress traces, marginal costs and outside timing, quality and process causes remain unknown' in flat)
check('Matching15 self noise', benefit['target_matching_self_ratio'] == 1.0004405673695942 and '$1.0004405673695942$' in payload)
check('Current15 control remains separate', benefit['target_control_ratio'] == 1.0369789789297308 and '$1.0369789789297308$' in payload)
check('Control descriptive total retained', benefit['rounded_control_CAND_sum_seconds'] == '24.61' and 'target total 24.61 seconds' in flat)
check('Current self provides fixed cached BASE', 'self \\texttt{40779254550} supplies fixed cached BASE' in flat)
check('BASE counts once without replacement noise/adjustment/control2', 'Cached BASE counts once; no replacement noise, adjusted score, independence or control-2 outcome is inferred' in flat)
check('Both switches off and PRs unmerged despite advice', 'Both runtime switches remain off and both PRs unmerged despite the ON recommendations' in flat)
check('Unsupported joint OPEN claim removed', 'both PRs open' not in flat and 'both PRs OPEN' not in flat)
arithmetic = before[before.index('The arithmetic contracts explain'):before.index('The retained native loss')]
check('Common arithmetic/authority paragraph literal', arithmetic in payload)
joint_limits = before[before.index('Both comparisons retain mixed progress'):]
check('Joint isolated-comparison limitations paragraph literal', payload.endswith(joint_limits))
old_benefit = before[before.index('Both implementations are recommended'):before.index('The final native candidate')].rstrip()
check('Original joint/Discopt benefit sentences including table citation literal', old_benefit in payload)
for value in ['0.995326', '0.985343', '0.379884', '0.997210']:
    check('Unchanged Discopt ratio ' + value, value in discopt and '$' + value + '$' in payload)
check('Discopt605 to605 and same unverified retained', '605 to 605' in discopt and '$605\\to605$' in payload and 'same one unverified result' in flat)
check('DiscoptON agrees with default and refusal declaration retained', 'agreeing with the numerical default' in discopt and 'ON advice agrees with its numerical default' in flat and 'declaration includes refusals and is not an activation count' in flat)
check('Combined feature saving remains unmeasured', 'combined feature savings remain unmeasured' in flat)
check('Stale Lee2 loss not presented as current', 'crudeoil_lee2_09' not in payload)

receipt = {
    'kind': 'Independent narrow factual and scope review of final external integer-quadratic joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/quadratic_discussion_factual_review',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(), 'result': 'PASS', 'status': 'PASS',
    'payload': {'path': str(OUT / 'discussion-after-xref-v2.tex'), 'sha256': sha(OUT / 'discussion-after-xref-v2.tex')},
    'freeze': {'path': str(OUT / 'frozen-update.json'), 'sha256': sha(OUT / 'frozen-update.json')},
    'xref_update': {'path': str(OUT / 'xref-update-v2.json'), 'sha256': sha(OUT / 'xref-update-v2.json')},
    'base_payload': {'path': str(OUT / 'discussion-after.tex'), 'sha256': sha(OUT / 'discussion-after.tex')},
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': [], 'input_hashes': inputs,
    'resolved_prepublication_finding': 'An inactive wording predecessor asserted both PRs OPEN, while retained Discopt authority established unmerged only. The author removed OPEN before this final review. Final xref-v2 changes only the original results-table citation and carries all other corrected-base bytes.',
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'conclusion': 'Final discussion accurately transcribes accepted current ON override, prospective benefit, full deficits, bounded class-control explanation, receipt/process risk and own source scope. Common arithmetic/authority, original Discopt benefit sentences with table citation, and joint limitations are literal. Base, additive and full final patches apply and reverse exactly. No change requested.',
    'scope': 'Saved accepted decisions, source assessments, prior report prose and frozen artifacts only. Not a new source audit, theorem proof, raw-data audit, calculator recomputation, fresh point replay, experiment or Sol gate.',
    'actions': 'Only this independent external review script, JSON and prose receipt written. No shared report/source/remote/test/raw/solver actions; payload not modified.',
}
path, md = OUT / 'discussion-factual-review.json', OUT / 'discussion-factual-review.md'
assert not path.exists() and not md.exists()
path.write_text(json.dumps(receipt, indent=2) + '\n')
paragraphs = [
    f"Independent narrow factual/scope review: PASS ({len(checks)} checks), no findings.",
    f"Final discussion SHA `{sha(OUT / 'discussion-after-xref-v2.tex')}`; base freeze SHA `{sha(OUT / 'frozen-update.json')}`; additive xref manifest SHA `{sha(OUT / 'xref-update-v2.json')}`.",
    'The current ON advice explicitly overrides unchanged strict numerical OFF. The original FIFTEEN benefit, 9/2/4 node groups and nvs11 tuple difference remain distinct from full losses, five costs, 304 adverse quality cases and the new 25k unknown process risk. Control context stays at class level and refreshes no noise or score.',
    'Common arithmetic/authority, original Discopt benefit sentences including the restored table citation, and joint limitations are literal. Base, additive xref and full final patch pairs reproduce exact bytes in memory. The unsupported joint OPEN wording was removed before this review; the final shared status is unmerged.',
    'The callback-free numerical witness, exact proof, integer-only fixing and copied/depth scope retain their separate roles and residual fresh-factory costs. ACTIVE raw v2 and its role addendum preserve v1 as metadata history. No source audit, theorem proof, raw-data/calculator replay, tests, solve, shared edit or new gate was performed.',
]
md.write_text('\n\n'.join(paragraphs) + '\n')
print(json.dumps({'result': 'PASS', 'check_count': len(checks), 'receipt': str(path), 'sha256': sha(path), 'prose_sha256': sha(md)}, indent=2))
