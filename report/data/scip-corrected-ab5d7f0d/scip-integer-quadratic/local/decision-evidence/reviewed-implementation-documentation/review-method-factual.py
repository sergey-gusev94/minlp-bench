"""Independent saved-record factual and byte-preservation review only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

OUT = Path(__file__).parent
C = Path('/home/sgusev/work/minlp-campaign')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}
checks = []


def check(name, condition, evidence):
    checks.append({'check': name, 'result': 'PASS' if condition else 'FAIL', 'evidence': evidence})


def read(path, expected=None):
    path = Path(path)
    digest = sha(path)
    inputs[str(path)] = digest
    if expected is not None:
        check('Exact saved bytes: ' + str(path), digest == expected, digest)
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


freeze_path = OUT / 'frozen-update.json'
freeze = read(freeze_path, '2970e9e8e4bcd861e65adeb0bbcda194c21a756e170d6cb8b56a4f11edc524b9')
for path, digest in freeze['input_hashes'].items():
    read(path, digest)
for path, digest in freeze['output_hashes'].items():
    read(path, digest)
before = read(OUT / 'method-before.tex')
after = read(OUT / 'method-after.tex')
check('Frozen method payload identity', sha(OUT / 'method-after.tex') == 'dd1afe4daaf2ec2462fec70ee061192f7be5fbd804e4e813ee5f5ad0c221c30f', 'Exact method unchanged across discussion-only freeze correction')
check('Intended report parent', freeze['target_parent'] == 'fab4ef7fb1bc1fcebaa3f791134316cf7cf213b1', freeze['target_parent'])


def apply_unified(source, patch):
    old = source.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    result = []
    cursor = 0
    i = 2
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    while i < len(lines):
        match = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', lines[i])
        assert match, lines[i]
        start = int(match.group(1)) - 1
        assert start >= cursor
        result.extend(old[cursor:start])
        cursor = start
        old_used = new_used = 0
        i += 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            assert line[0] in ' +-'
            if line[0] in ' -':
                assert cursor < len(old) and old[cursor] == line[1:]
                cursor += 1
                old_used += 1
            if line[0] in ' +':
                result.append(line[1:])
                new_used += 1
            i += 1
        assert old_used == int(match.group(2) or 1)
        assert new_used == int(match.group(4) or 1)
    result.extend(old[cursor:])
    return ''.join(result)


check('Forward unified delta applies in memory', apply_unified(before, read(OUT / 'method-forward.patch')) == after, 'No patch applied to shared report')
check('Reverse unified delta restores in memory', apply_unified(after, read(OUT / 'method-reverse.patch')) == before, 'Exact full predecessor restored')
replayed = before
for change in freeze['method_changes']:
    assert replayed.count(change['before']) == 1
    replayed = replayed.replace(change['before'], change['after'], 1)
check('Declared minimal replacement list is exhaustive', replayed == after, 'No unlisted method edits')
reversed_text = after
for change in reversed(freeze['method_changes']):
    assert reversed_text.count(change['after']) == 1
    reversed_text = reversed_text.replace(change['after'], change['before'], 1)
check('Declared replacements reverse exactly', reversed_text == before, 'Full original bytes recovered')
start = '\\subsection{Original-source model and normalization}'
old_end = '\\subsection{Local checks and fresh review}'
new_end = '\\subsection{Original a767 local checks and review}'
protected_before = before[before.index(start):before.index(old_end)]
protected_after = after[after.index(start):after.index(new_end)]
check('All derivations, algorithm, caps, guards and publication text literal', protected_before == protected_after, {'bytes': len(protected_before.encode()), 'sha256': hashlib.sha256(protected_before.encode()).hexdigest()})
old_local = before[before.index('\\begingroup\\small'):before.index('\\subsection{Limitations}')]
new_local = after[after.index('\\begingroup\\small'):after.index('\\subsection{Renewed AB5 qualification and measurement}')]
check('Historical commands, 29 contracts, activations and OFF checks literal', old_local == new_local, 'Only surrounding scope labels changed')
limit_start = 'Small dimension, SPD structure'
limit_end = 'narrower and fresh auxiliary provenance is not universally discoverable.\n'
old_limit = before[before.index(limit_start):before.index(limit_end) + len(limit_end)]
new_limit = after[after.index(limit_start):after.index(limit_end) + len(limit_end)]
check('Existing mathematical and operational limitation paragraph literal', old_limit == new_limit, 'Only stale measurement epoch tail corrected')

JFILE = C / 'integer-quadratic/scip-corrected-ab5d7f0d/decision-delegated-final-40823027721-v1.json'
AD = C / 'campaign-adjudication/scip-integer-quadratic-scip-corrected-ab5d7f0d-40823027721'
j = read(JFILE)
accepted = read(AD / 'accepted-final-packet-v1.json')
peer = read(AD / 'review-independent-v1.json')
assessment = read(AD / 'source-assessment-v1.json')
qual = read(j['source_qualification']['author_qualification']['path'])
sol, independent = [read(item['path']) for item in j['source_qualification']['whole_reviews']]
reader = read(j['source_qualification']['factual_reader']['path'])
benefit = read(AD / 'prospective-benefit-context-v1.json')
candidate = '848168cec8078789386ca6741e0134217fcef0d0'
baseline = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'

check('Current candidate bound across accepted records and method', j['candidate'] == accepted['candidate'] == candidate and candidate in after, candidate)
check('Corrected AB5 baseline bound', j['baseline'] == accepted['baseline'] == baseline and baseline in after, baseline)
check('Current decision run bound', j['run_id'] == accepted['run'] == 40823027721 and '\\texttt{40823027721}' in after, 40823027721)
check('Own option preserved exactly', j['cand_opts'] == 'presolving/integerquadratic/enabled=TRUE' and j['cand_opts'] in after, j['cand_opts'])
check('PR 3 current source retains open/unmerged and FALSE scope', j['pr'].endswith('/pull/3') and 'PR3OPEN/unmerged' in accepted['limits'] and 'defaultFALSE' in accepted['limits'] and 'open and unmerged' in after and 'branch default remains\n\\texttt{FALSE}' in after, accepted['limits'])
check('Current ON is accepted explicit OFF override', j['recommendation'] == accepted['accepted_recommendation'] == 'on' and j['numerical_default'] == accepted['numerical_default'] == 'off' and j['explicit_default_override'] is accepted['explicit_default_override'] is True, 'Recommendation differs from unchanged numerical default')
rule = j['default_rule_evaluation']
check('Strict full guard and excess are exact recorded values', rule['actual_full_ratio'] == '1.0101338957715873' and rule['fixed_full_threshold'] == '1.01' and rule['excess_ratio'] == '0.0001338957715873' and all(x in after for x in [rule['actual_full_ratio'], rule['fixed_full_threshold'], rule['excess_ratio']]), rule)
check('No rounding or threshold edit claimed', rule['full_ratio_at_most_1_01'] is False and rule['threshold_rounded_or_changed'] is False and 'not rounded into a pass' in after, 'OFF rule is not turned into arithmetic ON')
check('ON advice does not deploy code', 'advice does not change deployment' in after and 'No source/default/merge action follows' in j['override']['judgment'], 'FALSE/open/unmerged retained')
check('Old a767 candidates and measurement explicitly historical', all(x in after for x in ['Original a767 local checks and review', 'e7656bcdfcac49d6eeed20e714bc23d7b609976e', 'b67082bb0c61ccc71269f28c00b6e3eb228eb4c1', '40558754978', 'not promoted into the current AB5 measurement or judgment']), 'Historical old ON is not current authority')
check('Old measurement identity matches retained pre-update results', '40558754978' in read('/home/sgusev/worktrees/minlp-campaign-report/report/results/scip-integer-quadratic.tex'), 'Pre-update result names old e765/run40558754978')
check('Original local results remain 29 contracts', 'All 29 contracts pass.' in old_local and 'All 29 contracts pass.' in new_local, 'Historical count is not overwritten by renewed 30')
check('Two exact-head renewed whole-feature reviews PASS', sol['result'] == independent['result'] == 'PASS' and sol['source_sha'] == independent['final_head'] == candidate and sol['baseline_source_sha'] == independent['baseline'] == baseline, 'e56bd2ca / 3467d2a8')
check('Required-model source qualification is original receipt role only', sol['reviewer'] == 'GPT gpt-6.1-sol' and 'including GPT\ngpt-6.1-sol' in after, 'This factual report review adds no Sol gate')
check('Renewed production patch exact original identity', qual['production_feature_patch_byte_equal_to_original_approved_feature'] is True and 'production feature patch is unchanged' in after, 'No new source edit inferred')
check('Current author and factual qualification bind exact head', qual['final_head'] == reader['exact_head'] == candidate and qual['baseline'] == reader['baseline'] == baseline and reader['result'] == 'PASS', 'Author80d7a1fb / reader48b1090d')
for mode in ['debug', 'release']:
    m = qual['modes'][mode]
    check('Current ' + mode + ' 30-group qualification', m['criterion_groups'] == 30 and sol['tests_per_mode'][mode] == independent['actual_units_per_mode'][mode] == 30, '30 unit groups per mode')
    check('Current ' + mode + ' local ON/OFF scope', m['on_records'] == m['actual_activations'] == 3 and m['off_four_arm_groups'] == 5 and m['native_records'] == 23, '3 ON plus five four-arm OFF groups per mode')
check('Total current main native records', independent['actual_native_counts']['records'] == 46 and 'giving 46 main native records' in after, 'Selected records, not global solver PASS')
check('Inherited core diagnostics retained without repaired claim', 'three inherited LP errors and one normal limit' in after and 'three inherited LP-error outcomes and one normal limit' in qual['inherited_core_diagnostics'], 'Separate core scope')
check('Public API limitations explicitly remain', 'checked-flag/lifecycle API limitations remain' in after and 'remain unfixed' in qual['framework_api_scope'], 'No repaired API assertion')
check('Qualification does not imply runtime activation or timing cause', 'do not\nestablish global correctness, all server activation routes or timing cause' in after, 'Selected qualification only')
check('FIFTEEN benefit is saved rounded descriptive result', benefit['rounded_saving_seconds'] == '22.48' and 'save 22.48 rounded seconds' in after and benefit['rounded_BASE_sum_seconds'] == '23.10' and benefit['rounded_CAND_sum_seconds'] == '0.62', 'Source-specific prospective benefit')
check('Nine node eliminations without universal zero claim', len(benefit['positive_to_zero_nodes']) == 9 and len(benefit['already_zero_nodes']) == 2 and len(benefit['remaining_positive_nodes']) == 4 and 'nine positive node counts reduced to zero' in after, 'Not fifteen activations or zero nodes')
check('Full deficits retained and no full-library net time win', accepted['full_library_net_time_improvement_established'] is False and 'every full-set deficit remains' in after and 'not a full-library net time\nwin' in after, 'No net full-library speed claim')
obs = assessment['observations']
check('Own callback-free every-operand original/current witness retained', 'callback-free explicit ORIGINAL+CURRENT raw AST and linear-row replay checks everyoperand' in obs['raw_numerical_witness'] and 'callback-free, every-operand original/current AST and linear numerical\nwitness replay' in after, 'Distinct from exact rational optimality')
check('Every zero-erased/power-zero operand guard protected literal', 'including zero-erased children' in protected_after and 'powers zero through two' in protected_after and 'before zero/power0 simplification' in obs['exact_source'], 'No other feature native-callback policy imported')
check('Exact LDL proof and numerical screen retain separate authority', 'The current authority remains the exact LDL proof plus the separate' in after and 'separate from exact rational optimality and not native bit identity' in obs['raw_numerical_witness'], 'Not a replacement exact proof')
check('Only integer coordinates fixed and carrier remains native', 'Only exactly representable integer coordinates are fixed;' in after and 'Only exactly representable integer coordinates are fixed' in obs['publication'] and 'SCIP retains the continuous carrier, objective bounds and result publication' in after, 'No carrier fixing, own bound or incumbent publication')
check('No native bit identity or rounded-carrier optimum assertion', 'Neither native evaluation bit identity nor a rounded-carrier optimum is\nclaimed' in after and 'not native bit identity' in obs['raw_numerical_witness'], 'Conservative replay scope')
check('Copied provenance/depth guards occur before capture/search', 'Own copied-plugin provenance and public-depth guards precede\ncapture/search' in after and 'before capture/search' in obs['entry'], 'Own policy only')
check('Fresh depth-zero factory limitation retained', 'Fresh independently registered depth-zero factories are not\nuniversally detected' in after and 'not universally detected' in obs['copy_factory_limit'], 'No universal main-only claim')
check('Registration/capture/refusal costs remain possible', 'registration, capture and refusal cost can remain' in after and 'registration/capture/refusal cost' in obs['copy_factory_limit'], 'No zero-overhead inference')
check('Cooperative per-attempt work not parent wall guarantee', 'cooperative per-attempt controls, not a total parent\nwall-time bound' in after and 'per attempt and cooperative' in obs['resources'], 'No whole callback CPU/time guarantee')
check('Temporary arithmetic scope is recorded caveat', 'larger arithmetic temporaries can precede stored-result\nbit checks' in after and 'Temporary rational products can be larger before the result check' in obs['resources'], 'Stored-result bounds are not temporary bounds')
check('Charged linear and lookup replay not imported uncharged-row caveat', 'every node, edge,\ncoordinate lookup and linear term is charged before further work' in protected_after and 'Linear-row entry and coordinate lookup replay AREcharged' in obs['resources'], 'Own resource accounting stays literal')
check('No new bug or supported revision diagnosed', assessment['revision_assessment']['concrete_bug_found'] is False and assessment['revision_assessment']['supported_substantial_revision_found'] is False and 'found no demonstrated\nnew bug or supported substantial revision' in after, 'Bounded assessment only')
check('No extra experiment proposed', assessment['revision_assessment']['extra_experiment_requested'] is False and 'proposed no extra experiment' in after, 'No new run or source variant justified')
check('Accepted independent judgment/source peer is PASS', peer['status'] == 'PASS' and peer['findings'] == [], peer['conclusion'])
check('Single-run/reused-BASE/interactions limits retained', 'Feature interactions remain\nunmeasured' in after and 'each arm is measured once per run' in after and 'reused stored BASE predates the current candidate execution' in after, 'Measurement epoch is current, historical advice separate')

findings = [item for item in checks if item['result'] != 'PASS']
receipt = {
    'kind': 'Independent narrow frozen native integer-quadratic implementation factual/scope review',
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root/local_environment/matching_chapters/quadratic_method_factual_review',
    'independent_of_doc_author': True,
    'result': 'PASS' if not findings else 'FAIL',
    'findings': findings,
    'payload': {'path': str(OUT / 'method-after.tex'), 'sha256': sha(OUT / 'method-after.tex')},
    'freeze': {'path': str(freeze_path), 'sha256': sha(freeze_path)},
    'target_parent': freeze['target_parent'], 'target': freeze['method_target'],
    'candidate': candidate, 'baseline': baseline, 'run': 40823027721,
    'check_count': len(checks), 'checks': checks, 'input_hashes': inputs,
    'protected_method': {'bytes': len(protected_before.encode()), 'sha256': hashlib.sha256(protected_before.encode()).hexdigest()},
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'review_scope': 'Saved-record factual transcription, exact method preservation, reversible delta and historical/current qualification, decision and authority scope only. No fresh source audit, theorem proof or DATA recomputation.',
    'actions': 'Read frozen external documentation and accepted records; write only this review script, JSON and Markdown under the external packet. No W/source/math/raw/test/calculator/solve/remote/default/merge operation.',
    'limits': 'This review adds no source, theory, Sol, execution, publication, default or merge gate. It establishes no global bug freedom, universal activation, marginal cost or cause of any result change.',
}
review_path = OUT / 'method-factual-review.json'
assert not review_path.exists()
review_path.write_text(json.dumps(receipt, indent=2) + '\n')
md = f'''Independent narrow method review: {receipt['result']}. {len(checks)} checks; {len(findings)} findings.

The current method payload `{receipt['payload']['sha256']}` and freeze
`{receipt['freeze']['sha256']}` bind exact 848168ce/AB5/run 40823027721.
Both unified deltas apply in memory and reverse to exact predecessor bytes.
The protected derivation, algorithm, cap, guard and publication block is
{receipt['protected_method']['bytes']} bytes, SHA-256
`{receipt['protected_method']['sha256']}`, unchanged literally.

The original a767/e765 29-contract qualification and run 40558754978 remain
historical. Renewed AB5 30-group-per-mode qualification is separate. Current
ON advice explicitly overrides strict numerical OFF at the unchanged 1.01
threshold; it does not deploy code or establish a full-library net time win.
Exact LDL proof, callback-free numerical witness replay, integer-only fixing,
native carrier/result authority, own copy/depth guards and residual factory
costs retain their separate scopes. No change is requested.

This was a factual and byte-preservation review of saved accepted records.
No shared report or solver source was edited; no theorem, raw-data,
calculator, test or solver replay was performed, and no new Sol gate was added.
'''
(OUT / 'method-factual-review.md').write_text(md)
print(json.dumps({'result': receipt['result'], 'check_count': len(checks), 'findings': findings, 'json': str(review_path), 'json_sha256': sha(review_path), 'md_sha256': sha(OUT / 'method-factual-review.md')}, indent=2))
