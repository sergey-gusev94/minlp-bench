"""Independent bounded factual/scope check of frozen resource discussion."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

OUT = Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/report-preparation/scip-resource-docs-c72ff8c1-v1')
C = Path('/home/sgusev/work/minlp-campaign')
AD = C / 'campaign-adjudication/scip-resource-band-scip-corrected-ab5d7f0d-40823078294'
JPATH = C / 'resource-band/scip-corrected-ab5d7f0d/decision-delegated-final-40823078294-v1.json'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}


def read(path):
    path = Path(path)
    inputs[str(path)] = sha(path)
    return path.read_text()


before_path = OUT / 'discussion-before.tex'
after_path = OUT / 'discussion-after.tex'
freeze_path = OUT / 'frozen-update.json'
before = read(before_path)
after = read(after_path)
freeze = json.loads(read(freeze_path))
j = json.loads(read(JPATH))
accepted = json.loads(read(AD / 'accepted-final-packet-v1.json'))
peer = json.loads(read(AD / 'review-independent-v1.json'))
narrative = read(AD / 'judgment-narrative-v1.md')
source = json.loads(read(AD / 'source-assessment-v1.json'))
source_md = read(AD / 'source-assessment-v1.md')
static_peer = json.loads(read(AD / 'source-review-local-v1.json'))
discopt = read('/home/sgusev/worktrees/minlp-campaign-report/report/results/discopt-resource-band.tex')
old_native = read('/home/sgusev/worktrees/minlp-campaign-report/report/results/scip-resource-band.tex')
compile_record = json.loads(read(OUT / 'compile-receipt.json'))
forward_path = OUT / 'discussion-forward.patch'
reverse_path = OUT / 'discussion-reverse.patch'
forward = read(forward_path)
reverse = read(reverse_path)
checks = []
findings = []


def check(name, passed, evidence):
    checks.append({'name': name, 'result': 'PASS' if passed else 'FAIL', 'evidence': evidence})
    if not passed:
        findings.append({'check': name, 'finding': evidence})


def contains(*parts):
    return all(part in after for part in parts)


def apply_unified(source_text, delta):
    original = source_text.splitlines(keepends=True)
    patch = delta.splitlines(keepends=True)
    assert patch[0].startswith('--- ') and patch[1].startswith('+++ ')
    result = []
    cursor = 0
    n = 2
    while n < len(patch):
        match = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', patch[n])
        assert match
        start = int(match[1]) - 1
        old_count = int(match[2] or 1)
        new_count = int(match[4] or 1)
        assert start >= cursor
        result.extend(original[cursor:start])
        cursor = start
        old_used = new_used = 0
        n += 1
        while n < len(patch) and not patch[n].startswith('@@ '):
            line = patch[n]
            assert line and line[0] in ' +-'
            tag, text = line[0], line[1:]
            if tag in ' -':
                assert cursor < len(original) and original[cursor] == text
                cursor += 1
                old_used += 1
            if tag in ' +':
                result.append(text)
                new_used += 1
            n += 1
        assert (old_used, new_used) == (old_count, new_count)
    result.extend(original[cursor:])
    return ''.join(result)


check('Final payload exact pin', sha(after_path) == '31156f1dc2a4261f927e455dfcfa107955950e84670a8cda4f050f61d166e870', 'Final discussion bytes supplied by author.')
check('Final freeze exact pin', sha(freeze_path) == 'a6f1081e602f784f096a2172171a2a0b36044b634a1c279101b9c4f1e6378a6e', 'Final frozen metadata supplied by author.')
check('Original before exact pin', sha(before_path) == '23de49673269815359dcdb0097bf6ffbd4be1d4f48d5732febc1ed0e701fff67', 'Original retained report discussion.')
check('Canonical exact authority', sha(JPATH) == '399e0ff932212185b45b41e9d2ef4785df444cbe355f21b0ff76829362de4130', 'Accepted current canonical decision.')
check('Accepted packet exact authority', sha(AD / 'accepted-final-packet-v1.json') == '862ea924f9f63e3d94c11eb2c3a5f3f12700c8c50d944ab1428b8fd7f42279f6', 'Accepted final current packet.')
check('Final narrative exact authority', sha(AD / 'judgment-narrative-v1.md') == '3b6536a5df64a31ff6b49ac65540c42a6117e171fcb0d43db2e7adb106c09074', 'Final saved narrative, no recomputation.')
check('Judgment peer PASS', peer['result'] == 'PASS' and peer.get('findings') == [], 'Saved independent judgment review.')
check('Source and source peer exact authority', sha(AD / 'source-assessment-v1.json') == '25f82aea747c2f8ce4fbbb4fd6b2d9032e3e1665d10e96d9701041d5bd93092a' and sha(AD / 'source-review-local-v1.json') == '54fb70b3b8e379aaf0b3ee56827e7611ce2a59126441dd5763066b0395e33267', 'Own saved bounded source assessment and independent peer, not fresh source inspection.')
check('Source peer bounded conclusion clear', static_peer['result'] == 'No demonstrated bug or supported substantial speed revision established in this bounded static scope' and static_peer.get('findings') == [], 'Existing descriptive source-peer conclusion; this receipt does not use a literal PASS result field.')
check('Frozen input hashes stable', all(sha(path) == digest for path, digest in freeze['input_hashes'].items()), 'All twenty saved input hashes; no solver-source replay.')
check('Frozen output hashes stable', all(sha(path) == digest for path, digest in freeze['output_hashes'].items()), 'Eight frozen snapshots and reversible deltas.')
check('Forward patch exact in memory', apply_unified(before, forward) == after, 'No report/worktree mutation.')
check('Reverse patch exact in memory', apply_unified(after, reverse) == before, 'Full original bytes recovered.')
shared = before[:before.index('Both final resource-band recommendations')]
check('Shared first three paragraphs literal', after.startswith(shared), 'Shared theorem, model distinctions and publication opening preserved verbatim; SHA ' + hashlib.sha256(shared.encode()).hexdigest())
links = re.findall(r'\\hyperref\[[^\]]+\]\{[^}]+\}', before)
check('Both provenance hyperlinks literal', len(links) == 2 and all(link in after for link in links), 'app:discopt-resource-band and app:scip-resource-band with identical link text.')
check('No new theorem or reproof', 'at most three canonical assignments' in shared and contains('The native method retains every minimizing resource'), 'Later sentences transcribe the accepted scope; common proof remains literal.')
check('Current exact candidate source binding', j['candidate'] == freeze['candidate'] == 'c72ff8c16cedd9732163101e80eabb1bf10ca013' and j['baseline'] == freeze['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf', 'Canonical/freeze exact source composition.')
check('Current exact run binding', j['run_id'] == freeze['run'] == 40823078294 and contains('40823078294', 'c72ff8c1', 'with AB5'), 'Current isolated comparison.')
check('Current OFF no override', accepted['accepted_recommendation'] == 'off' and accepted['numerical_default'] == 'off' and accepted['explicit_default_override'] is False and contains('Both measured recommendations remain OFF'), 'Current accepted advice, no historical promotion.')
check('Native default and PR scope', freeze['branch_default'] == 'FALSE' and contains('Both branches stay off by default', 'both PR16s remain unmerged'), 'No unsupported joint OPEN claim added.')
check('Current BASE and noise self', j['current_source_bound_self_noise']['run_id'] == 40779254550 and contains('40779254550', 'cached BASE and source-bound\nnoise'), 'Only corrected AB5 self supplies current reference/noise.')
check('Empty original declaration exact', j['original_cohort']['selector']['count'] == 0 and j['original_cohort']['selector']['sha256'] == 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' and contains('original affected file is empty', 'e3b0c442'), 'Original empty declaration retained.')
def null_cohort(m):
    return m['instances'] == 0 and m['sgm']['base'] is None and m['sgm']['cand'] is None and m['sgm_ratio'] is None and m['both_finished_sgm']['base'] is None and m['both_finished_sgm']['cand'] is None and m['both_finished_sgm_ratio'] is None
check('Feature affected and affected-common null', null_cohort(j['original_cohort']['metrics']), 'No zero/one timing estimate for EMPTY.')
check('Self affected and affected-common null', null_cohort(j['current_source_bound_self_noise']['original_cohort']), 'Matching subgroup noise is N/A.')
check('Control affected and affected-common null', null_cohort(j['completed_control1_context']['current_original_cohort_metrics']), 'Control subgroup means/ratios are also N/A.')
check('N/A prose scope is precise', contains('Every feature, self and control affected and affected-common mean and\nratio is null/N/A, not zero or one.', 'Full common-finished metrics are\ndefined'), 'N/A does not cover full common-finished metrics.')
check('All full cases primary', j['full']['instances'] == 1609 and contains('all 1609 full cases remain primary'), 'No post-outcome cohort selection.')
check('Current full finishes', j['full']['finished'] == {'base': 798, 'cand': 796} and contains('$798\\to796$', 'with no gains'), 'Current 798 to 796, not historical 807.')
check('Current full and common timing', j['full']['sgm_ratio'] == 1.0146824436612805 and j['full']['both_finished_sgm_ratio'] == 1.0406970737210983 and contains('$1.0146824436612805$', '$1.0406970737210983$'), 'Transcribed canonical official metrics.')
check('Historical first24 own BASE separate', contains('Historical native run \\texttt{40616061160}', 'own freshly measured\n24-worker BASE under a767', 'different solver source to current AB5 BASE or noise'), 'Current source cannot bridge from a matching profile.')
check('Historical 807 not a current gain', contains('807 finished', 'remain historical rather than\ncurrent feature gains'), 'Retained original result context.')
check('No profile noise refresh or rescore', contains('No freeze, noise refresh or earlier-decision\nrescore follows'), 'No new baseline/noise authority inferred.')
check('Two actual current losses retained', j['full']['lost'] == ['blend480', 'fo8'] and contains('\\path{blend480}', '\\path{fo8}', 'borderline because BASE proves after 55 seconds'), 'Outside EMPTY borderline proof losses remain charged.')
check('Current control context bounded', contains('Current unchanged-source control 1 also loses both proofs, with different\nbound/node progress', 'not a\nunique source/runtime cause, identical execution, zero marginal cost or a\nwaiver'), 'Class recurrence is not execution/cost/cause equality.')
costs = j['uncapped_all_class_raw_walls']['all_increases_over5s']
check('Two uncapped costs retained', len(costs) == 2 and contains('\\path{telecomsp_nor_sun}', '\\path{truck}', '8.32351885805838', '7.28632443980314'), 'Exact saved wall-cost increases transcribed; no calculator replay.')
check('No strict severe slowdown claim correct', len(j['uncapped_all_class_raw_walls']['strict_severe']) == 0 and 'strict\nactual-wall severe slowdown' in discopt and contains('Neither solver has a strict actual-wall severe\nslowdown'), 'Saved native and separate Discopt record.')
q = j['paired_limit_quality']
check('Paired-limit scope800', q['summary']['instances'] == 800 and contains('Across 800 native paired limits'), 'Completion losses are separate from paired limits.')
check('Incumbent and bound direction counts', q['worse_incumbents'] == 29 and q['weaker_bounds'] == 287 and contains('29 worse incumbents and 287\nweaker bounds give 316 adverse directions'), 'Saved direction totals and prose.')
check('Adverse union and overlap', q['adverse_union'] == 301 and q['overlap'] == 15 and contains('15 overlaps: 301 adverse\ncases'), 'Union is not double-counted directions.')
check('All adverse rows outside empty cohort', q['adverse_inside'] == 0 and q['adverse_outside'] == 301 and contains('all outside the empty cohort'), 'Original EMPTY remains unchanged.')
check('Scalar availability unchanged', q['summary']['incumbents'] == [633,633] and q['incumbent_appearances'] == [] and q['incumbent_disappearances'] == [] and q['finite_bound_disappearances'] == [] and contains('Availability is unchanged'), 'No parsed incumbent appearance/disappearance or finite-bound loss.')
check('All three full gap means worsen', all(q['summary'][k][1] > q['summary'][k][0] for k in ['final_gap','primal_gap','dual_gap']) and contains('all\nthree full mean gaps worsen'), 'Comparison of saved aggregate values only, no metric recomputation.')
check('Polygon positive not erased', contains('stronger \\path{polygon100} lower bound', 'without source-cause credit'), 'Positive saved bound observation retained.')
process = j['individual_process_resolution']
check('New25k no final tuple unknown risk', process['final_raw_resolution']['newkill_remains_real_process_risk'] and process['final_raw_resolution']['unknown_cause'] and contains('new 25k ACOPF watchdog', 'leaves no final tuple', 'unknown process risk'), 'Own current new watchdog relative to both self sets.')
check('Initial UNRESOLVED immutable', process['initial_mechanical_screen']['status_retained'] == 'UNRESOLVED' and contains('f6440d15', 'remains UNRESOLVED'), 'Final consistency does not rewrite initial audit.')
check('Own process receipts identified', contains('80d86c30', '422d4931', 'a5ea2031', 'e19a4a2e', '996dc794'), 'Own author/independent/raw/numerical receipt prefixes match canonical authority.')
check('Consistency is not cause or waiver', contains('settle saved consistency only', 'Prior-feature/control events provide no inherited waiver'), 'No earlier kill or control waiver.')
check('Rejected startup is not final witness', process['final_raw_resolution']['startup_candidate_rejected_before_presolving'] and contains('startup candidate is rejected\nbefore presolving, not accepted as a final point or certificate'), 'Not an accepted final incumbent/infeasibility certificate.')
check('Known wrong/error and correctness limits', contains('same four\nwrong flags and seven errors', 'neither harmlessness nor global correctness or fresh\nfinal-point validity'), 'Retained bounded recorded-DATA scope.')
check('Historical native census counts exact', contains('448 selected headers, 447\nparsed sources, two full captures and zero accepted certificates', 'unsupported-tanh reader limitation'), 'Historical source reachability, not current telemetry.')
check('Historical census no inactivity inference', contains('not current AB5 runtime censuses, first\nrefusal traces or whole-run inactivity proofs'), 'No callback trace or cost attribution from a census.')
check('Discopt separate census exact', 'checked 1609 headers, parsed 408 original\nsources and admitted none' in discopt and contains('Discopt\'s separate census parsed\n408 original sources after checking all 1609 headers and admitted none'), 'Separate source screen retained.')
check('All minimizing resources retained', contains('retains every minimizing resource of its capacity\nrelaxation'), 'Factual restatement of existing accepted proof scope, not a new proof.')
check('At most one contraction clarified', contains('uses at most one residue contraction', 'at most three canonical\npoints') and 'uses one residue contraction' not in after, 'Conditional contraction rule accurately scoped.')
check('Side-feasible tie may be missed safely', contains('miss a tied point that satisfies extra side rows and safely\nrefuse'), 'No constrained-completeness claim.')
check('Complete original/live raw all-child authority', contains('Complete original/live and all-child raw checks precede fixing all'), 'Source assessment and peer require complete raw witness, including zero children.')
check('All mapped Boolean plus exact integer carrier fixed', contains('mapped Boolean coordinates and the CONTINUOUS carrier at an exact\ninteger-valued point'), 'Not Boolean-only fixing; carrier vartype remains continuous.')
check('No callback or partial-result authority', contains('No expression or solution callback provides proof\nauthority', 'failure grants no partial result or infeasibility'), 'No native point-checker proof authority imported.')
src_strings = '\n'.join(source['source_and_publication'])
peer_strings = '\n'.join(static_peer['source_ownership_and_publication'])
check('Carrier implied-type restriction not imported', 'no explicit carrier impltypeNONE check' in src_strings and 'no explicit carrier impltypeNONE test' in peer_strings and contains('carrier has no explicit impltype-NONE check'), 'Own saved source/peer authority explicitly states no NONE gate.')
check('Noncarrier weak continuous exclusion separate', contains('noncarrier weak-continuous\ncoordinates still fail the Boolean-domain contract'), 'Explicit BINARY/INTEGER source bits remain required.')
check('SCIP result/offset authority retained', contains('SCIP owns the result\nand objective offset'), 'Exact carrier witness is distinct from subsequent solver publication.')
check('Unmeasured842 repair no wrong optimum/status claim', contains('unmeasured \\texttt{842a7f9f}', 'without a wrong optimum/status claim') and 'Unmeasured842' in j['historical_admission_correction'], 'Historical raw-witness admission/publication repair, not a benchmark or wrong-status finding.')
check('No demonstrated bug/substantial revision', source['new_source_defect_established'] is False and source['supported_substantial_speed_revision_found'] is False and contains('no demonstrated\nbug or supported substantial revision'), 'Saved source assessment and peer, no fresh source audit.')
check('Own entry/resource policy bounded', contains('Early 3--33-variable/2--64-row\nguards', 'charged linear entries and cooperative work/arithmetic bounds', 'without a hard parent/copy time guarantee'), 'Own resource caps, no overhead or hard-time proof.')
check('No depth/privatecopy/main-only import', contains('no explicit depth guard or private copy marker', 'cap-excluded, which establishes no cause, absent auxiliary work or zero\nsetup/refusal cost'), 'Saved main-size exclusion is not whole-runtime inactivity or a cause.')
check('Control/cache/no further experiment limits', contains('cached BASE counts once', 'no control-2 outcome or replacement noise', 'No speculative cap, row-order, copy, candidate, tolerance or\narithmetic variant or extra run is supported'), 'Descriptive control and unchanged source; no new run requested.')
check('Discopt finished/ratios preserved', 'same 605 cases finish' in discopt and contains('same 605 finished cases', '$1.001001/1.003153$', 'unchanged unverified result'), 'Current separate Discopt result, not pooled.')
check('Discopt adverse facts preserved', contains('Two elapsed increases above five seconds, seven worse\nincumbents including two disappearances, and 47 weaker bounds including\none disappearance'), 'Separate Discopt costs/quality from saved results.')
check('Separate measurements no pooled score', contains('separate Discopt observations', 'separate\nmeasurements support no pooled score or combined-feature speed gain'), 'No cross-solver score or integration inference.')
check('Preview exact final payload binding', compile_record['payloads']['discussion-after.tex'] == sha(after_path) and compile_record['payloads']['frozen-update.json'] == sha(freeze_path), 'Preview receipt binds the reviewed bytes.')
check('Preview links/stubs and clean final result', compile_record['pages'] == 6 and compile_record['pdflatex_invocations_final_payload'] == 2 and compile_record['final_warning_count'] == compile_record['final_overfull_count'] == compile_record['final_underfull_count'] == 0, 'Saved preview receipt only; no LaTeX rerun by reviewer.')

prior_path = OUT.parent / 'scip-resource-docs-c72ff8c1-contraction-wording-v0/discussion-after.tex'
prior = read(prior_path)
check('Contraction successor change is narrow', prior.replace('uses one residue contraction', 'uses at most one residue contraction', 1) == after, 'Only at-most precision changed from the previous frozen discussion.')

result = 'PASS' if not findings else 'FAIL'
record = {
    'kind': 'Independent bounded factual/scope review of frozen external resource-band joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/resource_discussion_factual_review',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(),
    'result': result, 'status': result,
    'payload': {'path': str(after_path), 'sha256': sha(after_path)},
    'freeze': {'path': str(freeze_path), 'sha256': sha(freeze_path)},
    'target_parent': freeze['target_parent'], 'target': freeze['discussion_target'],
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': findings,
    'input_hashes': inputs,
    'resolved_prepublication_finding': 'Method reader clarified the optional contraction: uses one became uses at most one in new prose. The original shared opening and protected rule remain literal; this review binds the corrected final discussion.',
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'conclusion': 'Frozen discussion accurately transcribes the accepted current OFF facts and own scope, while preserving shared opening and provenance links. Both patches reproduce exact bytes. No change requested.' if result == 'PASS' else 'See findings; no PASS seal.',
    'scope': 'Saved accepted canonical decision/narrative/source assessment/peer and retained report records only. Bounded factual transcription and exact-byte patch/preservation check; no new proof, source audit, raw-data audit, calculator recomputation, final-point replay, test, solve or Sol gate.',
    'actions': 'Read saved records and frozen external artifacts; write only this review script, JSON and prose under the packet. No payload/shared-report/source/raw/test/solver/remote/default/merge action.',
}
(OUT / 'discussion-factual-review.json').write_text(json.dumps(record, indent=2) + '\n')
md = f'''{result}: {len(checks)} bounded factual/scope checks; {len(findings)} findings.

The reviewed payload is `discussion-after.tex`, SHA-256 `{sha(after_path)}`,
bound to frozen update `{sha(freeze_path)}`. Shared theorem, model and
publication paragraphs remain literal, as do both provenance hyperlink
commands. Forward and reverse patches reproduce the exact before/after
bytes in memory.

The current empty affected and affected-common views remain N/A while full
common-finished metrics are defined. Current AB5 BASE/noise is separate from
the old first 24-worker a767 own-BASE run. Losses, elapsed costs, adverse
quality, unchanged availability, the positive polygon bound and the new25k
unknown process risk remain without a cause or waiver. Discopt facts remain
separate. The optional at-most-one contraction, complete raw witness,
continuous carrier with exact integer value, and own copy/resource boundaries
match existing saved authority.

This is a documentary factual and scope review. No source or mathematical
reproof, raw-data or calculator replay, test or solve was performed. No
payload, shared report, code, default, remote or operational gate changed.
'''
(OUT / 'discussion-factual-review.md').write_text(md)
print(json.dumps({'result': result, 'checks': len(checks), 'findings': findings, 'json_sha256': sha(OUT / 'discussion-factual-review.json'), 'md_sha256': sha(OUT / 'discussion-factual-review.md')}, indent=2))
