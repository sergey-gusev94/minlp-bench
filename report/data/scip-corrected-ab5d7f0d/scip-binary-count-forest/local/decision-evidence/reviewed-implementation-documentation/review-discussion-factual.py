"""Independent saved-record factual/scope review; no solver or source replay."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

OUT = Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/report-preparation/scip-count-forest-docs-b2f13cdf-v1')
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
AD = C / 'campaign-adjudication/scip-binary-count-forest-scip-corrected-ab5d7f0d-40823035585'
inputs = {}
checks = []
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(path, expected=None):
    path = Path(path)
    digest = sha(path)
    if expected is not None:
        assert digest == expected, (str(path), digest)
    inputs[str(path)] = digest
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


def check(name, condition, support):
    assert condition, name
    checks.append({'check': name, 'result': 'PASS', 'support': support})


def present(name, text, support):
    check(name, text in after, support)


def apply_unified(base, patch):
    """Apply a unified text delta entirely in memory, validating every line."""
    source = base.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    result = []
    cursor = 0
    index = 2
    while index < len(lines):
        match = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', lines[index])
        assert match, lines[index]
        old_start, old_count, new_start, new_count = map(int, [match[1], match[2] or 1, match[3], match[4] or 1])
        start = old_start - 1 if old_count else old_start
        assert cursor <= start <= len(source)
        result.extend(source[cursor:start])
        cursor = start
        used_old = used_new = 0
        index += 1
        while index < len(lines) and not lines[index].startswith('@@ '):
            line = lines[index]
            assert line[0] in ' +-'
            value = line[1:]
            if line[0] in ' -':
                assert cursor < len(source) and source[cursor] == value
                cursor += 1
                used_old += 1
            if line[0] in ' +':
                result.append(value)
                used_new += 1
            index += 1
        assert used_old == old_count and used_new == new_count
    result.extend(source[cursor:])
    return ''.join(result)


freeze = read(OUT / 'frozen-update.json', '499c7825a41e7ebd80b0358c983a00be84154142764db733ad05c98b95e7de84')
before = read(OUT / 'discussion-before.tex', 'c49abf90f95eff615787dc7a6850a189fa15fb82e1ad37a31217ee734d2c6321')
after = read(OUT / 'discussion-after.tex', 'e4ff84bbba27d6df1cf3cc62929ab8dbcafa2b146a6efee0107eb74888174ef0')
forward = read(OUT / 'discussion-forward.patch', '3fbfc1743cfa4402c1d36210eb6119e3ec353aa3fa622400c9596cef24ffad5c')
reverse = read(OUT / 'discussion-reverse.patch', '2aaff6810156db8401f0ed5f46d46ba681f5dd7f29670008ec09a07d04684045')
j = read(C / 'binary-count-forest/scip-corrected-ab5d7f0d/decision-delegated-final-40823035585-v1.json', 'a7273ca834c805c547fbc696266f977ec2e1799bfbe9c220218e7047728898b8')
accepted = read(AD / 'accepted-final-packet-v1.json', '5ff3f98dfedac0f4275c8110cd44cf2b844dcb447c60b9f9a952debea7447747')
peer = read(AD / 'review-independent-v1.json', 'f526766c8530670689004a2e54b1395952a7a5910aabc8b962b24957aeb7bc03')
source = read(AD / 'source-assessment-v1.json', 'd92fe8cbbb77d1005b4c770d64b5b04f0b436705a8434f510d6727cf1bbecfe1')
source_md = read(AD / 'source-assessment-v1.md', '66acff7277f29f0ceb00b3f609f67748682b9b587220c79e0c928bc0e4c33bba')
static = read(AD / 'static-work-peer-v1.json', 'af25553cdb62e23a26aed6fdde83a6efb7cc15061626a2d721dc22aaf6a99f87')
material = read(AD / 'source-materiality-review-v1.json', '3c5067b9830152294cb26cdca0840e9108248e39b571d3b137cf85f46fa5c2e9')
material_md = read(AD / 'source-materiality-review-v1.md', 'b4943168c4a8c30f2baef17f1c17e7a8d70db0c25d93d473165a9ab878d8a7a6')
material_peer = read(AD / 'source-materiality-static-peer-v1.json', 'e3a98a2f14c0017a5a52605f2efc0002da34820b803b93128a144810c2b96cb9')
narrative = read(AD / 'judgment-narrative-v1.md', 'aaf51b9ac8b3102f762c87e634c658e13ec242d4e699de1b66c9a3e564ae6034')
discopt = read(W / 'report/results/discopt-binary-count-forest.tex', '79c758cf0211c787fcb0fba11ee73ed37488a49d15e07dac559486ba56172125')
author_disposition = read(j['current_new_process_risk']['author_disposition']['path'], j['current_new_process_risk']['author_disposition']['sha256'])
independent_disposition = read(j['current_new_process_risk']['independent_disposition']['path'], j['current_new_process_risk']['independent_disposition']['sha256'])
inputs[str(Path(__file__))] = sha(__file__)

check('Frozen target parent matches requested parent', freeze['target_parent'] == 'a7424d366200cde0646b54f78988eaf694ceaaf6', 'frozen update target_parent')
check('Frozen exact native candidate matches accepted decision', freeze['candidate'] == j['candidate'] == 'b2f13cdfa5f47a6656823b17965effc309f2e13c', 'canonical and accepted current source')
check('Current baseline is corrected AB5', freeze['baseline'] == j['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf', 'canonical baseline')
check('Current run is 40823035585', freeze['run'] == j['run_id'] == 40823035585, 'canonical run')
check('Current recommendation is accepted OFF', accepted['accepted_recommendation'] == j['recommendation'] == freeze['recommendation'] == 'off', 'accepted current judgment')
check('OFF agrees with numerical default', accepted['numerical_default'] == j['protocol_default'] == 'off', 'accepted numerical_default')
check('No current override is proposed', accepted['explicit_default_override'] is False and j['explicit_override'] is False, 'accepted explicit_default_override')
check('Native branch default remains FALSE', freeze['branch_default'] == 'FALSE', 'frozen source metadata and accepted limits')
check('Forward patch applies exactly in memory', apply_unified(before, forward) == after, 'frozen discussion forward delta')
check('Reverse patch applies exactly in memory', apply_unified(after, reverse) == before, 'frozen discussion reverse delta')

common = before[:before.index('Both implementations cover at most')]
coverage = before[before.index('Both implementations cover at most'):before.index('Both are recommended')]
benefit = before[before.index('Both are recommended'):before.index('Native OFF')]
quality = before[before.index('Quality changes also remain visible:'):before.index('Native has five worse')]
check('Shared cube proof and publication authority prefix remains literal', after.startswith(common), 'frozen before common prefix')
check('Shared coverage paragraph remains literal', coverage in after, 'frozen before coverage statement')
check('Original Discopt benefit and OFF override sentences remain literal', benefit in after, 'frozen before Discopt benefit span')
check('Original Discopt quality sentences remain literal', quality in after, 'frozen before Discopt quality span')
navigation = r'\\(?:ref|eqref|pageref|autoref|hyperref|cref|Cref)(?:\[[^\]]*\])?\{[^}]*\}'
check('All existing live navigation references remain', re.findall(navigation, before) == re.findall(navigation, after) == [], 'original discussion contains no navigation references')
check('Discopt saving remains 0.55 rounded seconds', 'saving is 0.55 rounded CSV seconds' in discopt and '0.55-second saving' in after, 'retained Discopt results')
check('Discopt target remains seven to zero nodes', 'seven\nnodes becoming zero' in discopt and 'seven nodes to zero' in after, 'retained Discopt target evidence')
check('Discopt target CSV time remains 1.22 to 0.67', '1.22 & 0.67' in discopt and '1.22 to 0.67 CSV seconds' in after, 'retained Discopt target table')
check('Discopt full/common ratios remain unchanged', '1.00002621/1.00008251' in after and '1.00002621 and 1.00008251' in discopt, 'retained Discopt current metrics')
check('Discopt helper ratio remains non-broad evidence', 'helper ratio 0.892287 is not broad speed evidence' in after, 'retained Discopt cohort scope')
check('Discopt six worse incumbents remain', 'Discopt has six worse\nincumbents including two disappearances' in after and '7/6' in discopt, 'retained Discopt paired limits')
check('Discopt 49 weaker bounds remain', '49 weaker bounds' in after and '54/49' in discopt, 'retained Discopt paired limits')
check('Discopt four unresolved elapsed overruns remain', 'four unresolved actual wall\noverruns above five seconds' in after and 'Four limited cases also have actual wall increases above five seconds' in discopt, 'retained Discopt actual elapsed costs')
present('Retained other-three source diagnosis is explicitly Discopt', "Discopt's retained source assessment attributes the other three cases", 'retained Discopt source assessment')
present('Other-three diagnosis is not promoted into native telemetry', 'are Discopt source facts, not current native refusal or activation traces.', 'frozen scoping sentence and current canonical limitation')
check('Old joint both-source-consumers diagnosis is removed', 'both source consumers' not in after, 'prevent old source diagnosis carrying into current native claims')
check('Discopt source row diagnosis agrees with retained results', 'row 2 has $9>-6$ and row 3 has $-2>-23$' in discopt and 'row 4 passes with' in discopt and 'rows 2 and 3 fail while row 4 passes' in after, 'Discopt st_test5 source facts')
check('Discopt PR OPEN is retained evidence, not inferred', 'pull request open and unmerged' in discopt and 'both PRs open and unmerged' in after, 'retained Discopt result and accepted native limits')

present('Current native source and run are named', "SCIP's current \\texttt{b2f13cdf}/AB5 comparison \\texttt{40823035585}", 'canonical current source/run')
present('Current native OFF is separate from historical advice', 'also supports OFF, agreeing with its numerical default without an override.', 'accepted current judgment')
cohort = j['original_cohort']['metrics']
rows = j['original_cohort']['rows']
check('Original FOUR remains four solved cases in both arms', cohort['instances'] == 4 and cohort['finished'] == {'base': 4, 'cand': 4}, 'canonical original_cohort metrics')
check('FOUR cases have .03 CSV seconds in both arms', all(r['base_time'] == r['cand_time'] == '0.03' for r in rows), 'canonical saved FOUR rows')
check('FOUR cases have zero nodes in both arms', all(r['base_nodes'] == r['cand_nodes'] == '0.0' for r in rows), 'canonical saved FOUR rows')
check('FOUR and common-four ratios remain 1.0', cohort['sgm_ratio'] == cohort['both_finished_sgm_ratio'] == 1.0, 'canonical original_cohort metrics')
present('No measured target time/node/completion gain is stated', 'measured target time, node or completion gain.', 'canonical no target gain')
check('st_test1 exact cube value remains zero', j['native_tolerance_distinction']['strict_mathematical_cube_optimum'] == '0' and 'Its exact cube optimum remains zero.' in after, 'canonical native_tolerance_distinction')
check('st_test1 base native scalar tuple is zero', j['native_tolerance_distinction']['base_native_objective_and_bound'] == '0', 'canonical native_tolerance_distinction')
check('st_test1 candidate native tuple is -1e-9', j['native_tolerance_distinction']['candidate_native_objective_and_bound'] == '-1e-9' and 'objective and bound change from zero to $-10^{-9}$ within native tolerance.' in after, 'canonical native_tolerance_distinction')
present('Native scalar tuple difference is explicit', 'The distinct tuple is a native\ncarrier outcome', 'canonical distinct finite tuple')
present('Tolerance result is not exact mathematical objective gain', 'not an exact objective gain', 'canonical native_tolerance_distinction interpretation')
present('No identical-point claim is made', 'an identical-point claim', 'no full point identity evidence')
present('Producer-installed scalar bound is excluded', 'a scalar bound installed by this producer', 'own publication authority')
check('FOUR has no paired-limit cases', j['paired_limit_quality']['declared_cohort']['instances'] == 0, 'canonical quality cohort')
present('FOUR gap means are N/A', 'so its gap means are N/A.', 'canonical cohort_gap_means')

full = j['full_result']
check('Full verified finishes remain 798 to 796', full['finished'] == {'base': 798, 'cand': 796} and '$798\\to796$' in after, 'canonical full_result')
check('No current full gain is stated', full['gained'] == [] and 'with no gains.' in after, 'canonical full_result')
check('Full timing ratio is exact saved current value', full['sgm_ratio'] == 1.0159419123416271 and '$1.0159419123416271$' in after, 'canonical full_result')
check('Common796 timing ratio is exact saved current value', full['both_finished'] == 796 and full['both_finished_sgm_ratio'] == 1.0442209999458971 and '$1.0442209999458971$' in after, 'canonical full_result')
check('Current losses are blend480 and fo8', full['lost'] == ['blend480', 'fo8'], 'canonical full_result')
check('Both actual losses retain borderline classes', full['borderline_flips'] == ['blend480', 'fo8'] and 'borderline because BASE proves after 55 seconds' in after, 'canonical full_result and narrative')
present('Both losses are outside FOUR', 'Both losses, \\path{blend480} and \\path{fo8}, are outside FOUR', 'canonical outside-cohort losses')
check('Control1 repeats both loss classes', j['completed_control1']['full']['lost'] == ['blend480', 'fo8'], 'canonical completed_control1')
present('Control progress is distinguished from feature progress', 'loss classes with different bound/node progress.', 'canonical control loss rows differ in progress')
present('Control is descriptive context', 'This is descriptive\ncontext', 'canonical control scope')
present('No unique cause is attributed to current control', 'not a unique cause', 'canonical control scope')
present('No zero marginal cost is inferred', 'zero marginal cost', 'canonical control scope')
present('No automatic loss/risk waiver is inferred', 'a loss/risk waiver', 'canonical control scope')
check('All three elapsed costs remain retained', len(j['all_uncapped_wall_evidence']['all_increases_over5s']) == 3 and 'Three uncapped costs above five seconds remain' in after, 'canonical all_uncapped_wall_evidence')
check('Strict severe count remains zero', j['all_uncapped_wall_evidence']['strict_severe'] == [] and 'no strict severe\nslowdown' in after, 'canonical all_uncapped_wall_evidence')
quality_native = j['paired_limit_quality']
check('All 800 paired limits remain current', quality_native['summary']['instances'] == 800 and 'Across 800 paired limits' in after, 'canonical paired_limit_quality')
check('Worse-incumbent count remains 34', quality_native['worse_incumbents'] == 34 and '34 worse incumbents' in after, 'canonical paired_limit_quality')
check('Weaker-bound count remains 296', quality_native['weaker_bounds'] == 296 and '296 weaker\nbounds' in after, 'canonical paired_limit_quality')
check('Adverse overlap remains 16', quality_native['overlap'] == 16 and 'overlap on 16 names' in after, 'canonical paired_limit_quality')
check('Adverse union remains 314', quality_native['adverse_union'] == 314 and '314 adverse cases' in after, 'canonical paired_limit_quality')
check('Every adverse case stays outside FOUR', quality_native['adverse_inside'] == 0 and quality_native['adverse_outside'] == 314 and 'all outside FOUR' in after, 'canonical paired_limit_quality')
check('Scalar availability is unchanged', quality_native['paired_scalar_availability_changes'] == 0 and 'Scalar availability is unchanged' in after, 'canonical paired_limit_quality')
check('All three full mean gaps worsen', quality_native['full_three_mean_gaps_worse'] is True and 'all three full mean gaps worsen' in after, 'canonical paired_limit_quality')
check('Sole stronger bound is polygon100', len(quality_native['positive_observations']) == 1 and quality_native['positive_observations'][0]['instance'] == 'polygon100' and 'sole stronger \\path{polygon100} bound' in after, 'canonical positive observation')
present('No feature or completion credit is given to polygon100', 'without feature-cause\nor completion credit.', 'canonical positive-observation scope')

process = j['current_new_process_risk']
check('New watchdog identity is current 25k ACOPF', process['current_case']['instance'] == 'acopf_caseactivsg25k_qcqp' and 'The new 25k ACOPF watchdog' in after, 'canonical current_new_process_risk')
check('Current watchdog is a killed candidate with absent scalars', process['current_case']['cand']['killed'] is True and process['current_case']['cand']['objective'] is None and process['current_case']['cand']['bound'] is None, 'canonical saved current process fields')
present('Watchdog is new against both accepted self kill sets', 'absent from both accepted self kill sets', 'canonical individual process review')
present('No final tuple is claimed for watchdog', 'leaves no final tuple', 'canonical current candidate final fields absent')
check('Initial mechanical screen identity remains 2a6fdd11', process['initial_mechanical_screen']['sha256'].startswith('2a6fdd11') and '\\texttt{2a6fdd11} remains UNRESOLVED' in after, 'canonical initial mechanical screen')
check('Initial UNRESOLVED status remains historical evidence', process['initial_status'].startswith('UNRESOLVED'), 'canonical initial_status')
check('Own author disposition identity remains 0e2d4cfd', process['author_disposition']['sha256'].startswith('0e2d4cfd') and '\\texttt{0e2d4cfd}' in after, 'canonical author disposition')
check('Own independent disposition identity remains 06ffb63a', process['independent_disposition']['sha256'].startswith('06ffb63a') and '\\texttt{06ffb63a}' in after, 'canonical independent disposition')
present('Final DATA is saved consistency only', 'dispositions and final DATA checks settle recorded consistency only.', 'canonical final_raw_resolution scope')
check('Startup candidate is rejected before presolving', process['final_raw_resolution']['startup_candidate_rejected_before_presolving'] is True and 'stored startup candidate is rejected before presolving' in after, 'canonical final_raw_resolution')
present('Startup rejection is not final point or certificate', 'not a final\naccepted point or certificate', 'canonical process scope')
present('No known occurrence/control waiver is given', 'Prior occurrences or controls provide no\nwaiver.', 'canonical no_knownkill_or_control_waiver')
check('Risk and cause remain unresolved', process['final_raw_resolution']['newkill_remains_real_process_risk'] is True and process['final_raw_resolution']['unknown_cause'] is True and 'adverse process risk with unknown\ncause' in after, 'canonical final_raw_resolution')
check('Four wrong flags and seven errors stay retained', full['counts']['base']['wrong'] == full['counts']['cand']['wrong'] == 4 and full['counts']['base']['error'] == full['counts']['cand']['error'] == 7 and 'same four wrong flags and seven errors' in after, 'canonical counts and inherited failures')
present('No global correctness or fresh final-point claim is inferred', 'not a global correctness or fresh final-point claim', 'canonical DATA scope')

check('Source investigation reports no concrete bug', j['bounded_source_investigation']['concrete_bug_found'] is False and 'found no concrete\nbug' in after, 'accepted source assessment')
check('Source investigation supports no substantial revision', j['bounded_source_investigation']['supported_substantial_revision'] is False and 'or supported substantial revision' in after, 'accepted source assessment')
present('Exact and rounded witness roles remain separate', 'original/current exact authority and complete rounded raw all-operand\nwitness replay retain separate roles.', 'accepted source_contract')
present('Native path uses no solution checker', 'uses no solution\nchecker', 'accepted no SCIPcheckSol policy')
present('Native path adds no expression/feasibility callback', 'or expression/feasibility callbacks', 'accepted callback-free raw replay')
present('Only binary coordinates are fixed', 'fixes binary coordinates only', 'accepted source_contract')
present('Carrier and scalar publication remain native', 'leaves the carrier and scalar publication to SCIP', 'accepted source_contract')
present('Invalid relaxed winner refuses without infeasibility', 'Invalid relaxed\nwinners refuse without infeasibility', 'accepted source_contract')
present('Invalid relaxed winner grants no partial fixing', 'or partial fixing.', 'accepted source_contract')
present('No main-only guard is imported', 'No main-only or', 'own deployment scope')
present('No other method copy guard is imported', "other method's copy guard is imported", 'own deployment scope')
present('Cooperative guards prove no zero-cost/cause result', 'Cooperative size/work guards do not\nprove zero setup, capture or copied-instance cost or diagnose the watchdog.', 'accepted source limits')
present('Safe no-carrier observation uses own correct original counter', '\\path{SCIPgetNOrigContVars(scip)==0}', 'accepted bounded_source_work_observation')
present('Counter shortcut is explicitly unimplemented and unmeasured', 'no-carrier shortcut is\nunimplemented and unmeasured.', 'accepted owner_followup_status')
check('Materiality review has no observed eligible incidence', material['materiality']['observed_current_eligible_call_incidence'] is None, 'saved owner materiality review')
check('Materiality review has no avoided-operation/second measurement', material['materiality']['measured_avoided_operations_or_seconds'] is None, 'saved owner materiality review')
check('Materiality review supports no substantial revision', material['materiality']['supported_substantial_revision'] is False, 'saved owner materiality review')
present('Separate owner assessment is scoped to saved trigger/benefit evidence', 'separate owner materiality assessment\nestablishes no eligible saved capture-cost trigger or substantial benefit', 'saved source-materiality review conclusion and unknowns')
present('Bounded negative sample grants no global absence or negligible cost claim', 'bounded negative sample does not prove global absence or negligible\ncost.', 'saved source-materiality review limits')
present('No revised-code credit is taken', 'neither grants revised-code credit', 'accepted owner_followup_status')
present('Materiality review adds no publication/job gate', 'nor gates publication or\nunrelated jobs.', 'accepted owner_followup_status')
present('Future source requires separate evidence', 'A future qualified source would need separate evidence', 'accepted owner_followup_status')
present('Current result remains bound to measured b2f13cdf', 'this result concerns the measured \\texttt{b2f13cdf} source.', 'accepted current exact source')

present('Current accepted self supplies cached BASE and noise', 'Accepted AB5 self \\texttt{40779254550} supplies fixed cached native BASE\nand matching FOUR noise', 'canonical actual_BASE_identity and current self noise')
check('Matching FOUR self and control ratios are one', j['current_source_bound_self_noise']['original_cohort']['sgm_ratio'] == j['completed_control1']['original_FOUR']['sgm_ratio'] == 1.0 and "FOUR's self and separate control ratios are also\n1.0" in after, 'canonical own-cohort self/control metrics')
present('Cached BASE counts once', 'cached BASE counts once.', 'canonical completed_control1 scope')
present('Control1 stays descriptive', 'Current control 1 is descriptive', 'canonical completed_control1 scope')
present('No replacement noise is inferred', 'No\nreplacement noise', 'canonical noise-role limitation')
present('No control2 result is inferred', 'control-2 outcome', 'canonical control limitation')
present('No causal explanation or prior-decision rescore is inferred', 'causal explanation or old-decision\nrescore is inferred.', 'canonical temporal-context limitation')
present('Old a767/820 advice remains history', 'old a767/820 measurements and advice remain\nhistory', 'canonical epoch separation')
present('Both runtime switches remain off', 'Both runtime\nswitches remain off', 'retained Discopt and accepted native deployment')
present('No pooled benefit or combined feature effect is claimed', 'supports no pooled benefit or combined-feature conclusion.', 'isolated branch evidence only')
check('No old native Lee2/packing current claim remains', 'Lee2 loss and packing gain' not in after and 'mpbp_31' not in after and '634 to 631' not in after, 'obsolete native result epoch removed')

receipt = {
    'kind': 'Independent narrow factual and scope review of frozen binary-count-forest joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/forest_discussion_factual_review',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(),
    'result': 'PASS', 'status': 'PASS',
    'payload': {'path': str(OUT / 'discussion-after.tex'), 'sha256': sha(OUT / 'discussion-after.tex')},
    'freeze': {'path': str(OUT / 'frozen-update.json'), 'sha256': sha(OUT / 'frozen-update.json')},
    'target_parent': freeze['target_parent'], 'target': freeze['discussion_target'],
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': [],
    'input_hashes': inputs,
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'conclusion': 'Frozen discussion accurately transcribes accepted current OFF facts and own source/process/materiality scope. Shared proof/authority/coverage and Discopt benefit/quality spans remain literal. Both patch directions reproduce exact bytes. No change requested.',
    'scope': 'Saved accepted decisions, source/static/materiality assessments, current process dispositions, original report prose and frozen artifacts only. No new source audit, theorem proof, raw-data audit, calculator recomputation, final-point replay, experiment or Sol gate.',
    'actions': 'Read named saved records; write only this independent external script, JSON and prose receipt. No payload, shared report, solver source, remote, tests, raw-data or solver action.',
}
(OUT / 'discussion-factual-review.json').write_text(json.dumps(receipt, indent=2) + '\n')
md = f'''Independent frozen binary-count-forest discussion review: PASS.

I checked {len(checks)} factual, scope, literal-preservation and reversible-delta conditions against the saved accepted current decision, independent acceptance, source and materiality assessments, own process dispositions and retained Discopt results. There are no findings.

The payload is `discussion-after.tex`, SHA-256 `{sha(OUT / 'discussion-after.tex')}`. Its base freeze is `{sha(OUT / 'frozen-update.json')}`. Both unified patches apply exactly in memory and reverse to the original bytes. The shared proof/publication prefix, coverage statement and retained Discopt benefit and quality sentences are literal. The original discussion contains no navigation references, and none was removed.

Current b2f13cdf/AB5 advice remains OFF, matching numerical OFF without an override. The four cases show equal rounded time and nodes, while st_test1 retains its explicit native tolerance-level scalar distinction. Full losses, elapsed costs, paired-limit deterioration and the new 25k process risk remain. Control context grants no unique cause, zero-cost claim, replacement noise or risk waiver. The old three-case source diagnosis is scoped to Discopt history rather than current native telemetry.

The complete cube proof and the callback-free original/current rounded raw witness remain separate obligations. Only binary coordinates are fixed; the carrier and scalar results remain SCIP's. The unimplemented, unmeasured original-continuous counter shortcut receives no revised-code credit. Its separate materiality assessment is neither a publication/queue gate nor proof of universal absence or negligible cost. Any future qualified source needs separate evidence.

This is a factual and scope review of frozen documentation against saved authority. It is not a new mathematical proof, source audit, DATA audit, final-vector replay, source qualification, Sol gate or experiment. I wrote only this review script and the companion JSON/prose files outside the shared report. No payload or shared report was changed; no source, raw-data, test, calculator or solver replay occurred.
'''
(OUT / 'discussion-factual-review.md').write_text(md)
print(json.dumps({'result': 'PASS', 'checks': len(checks), 'json': str(OUT / 'discussion-factual-review.json'), 'json_sha256': sha(OUT / 'discussion-factual-review.json'), 'md_sha256': sha(OUT / 'discussion-factual-review.md')}, indent=2))
