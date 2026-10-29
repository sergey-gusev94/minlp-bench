"""Independent bounded documentation transcription and byte-preservation review."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

P = Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/report-preparation/scip-resource-docs-c72ff8c1-v1')
C = Path('/home/sgusev/work/minlp-campaign')
AD = C / 'campaign-adjudication/scip-resource-band-scip-corrected-ab5d7f0d-40823078294'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}
checks = []


def read(path):
    path = Path(path)
    inputs[str(path)] = sha(path)
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


def check(name, passed, authority):
    assert passed, name
    checks.append({'check': name, 'result': 'PASS', 'authority': authority})


def apply_unified(source, patch):
    src = source.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    out, cursor, i = [], 0, 2
    while i < len(lines):
        m = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', lines[i])
        assert m
        start = int(m.group(1)) - 1
        old_count = int(m.group(2) or '1')
        new_count = int(m.group(4) or '1')
        assert start >= cursor
        out.extend(src[cursor:start])
        cursor = start
        seen_old = seen_new = 0
        i += 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            if line.startswith(' '):
                assert src[cursor] == line[1:]
                out.append(line[1:]); cursor += 1; seen_old += 1; seen_new += 1
            elif line.startswith('-'):
                assert src[cursor] == line[1:]
                cursor += 1; seen_old += 1
            elif line.startswith('+'):
                out.append(line[1:]); seen_new += 1
            else:
                raise AssertionError(line)
            i += 1
        assert seen_old == old_count and seen_new == new_count
    out.extend(src[cursor:])
    return ''.join(out)


freeze = read(P / 'frozen-update.json')
before = read(P / 'method-before.tex')
after = read(P / 'method-after.tex')
forward = read(P / 'method-forward.patch')
reverse = read(P / 'method-reverse.patch')
j = read(C / 'resource-band/scip-corrected-ab5d7f0d/decision-delegated-final-40823078294-v1.json')
accepted = read(AD / 'accepted-final-packet-v1.json')
narrative = read(AD / 'judgment-narrative-v1.md')
assessment = read(AD / 'source-assessment-v1.json')
assessment_md = read(AD / 'source-assessment-v1.md')
static_peer = read(AD / 'source-review-local-v1.json')
read(AD / 'review-independent-v1.json')
check('Final method exact frozen pin', sha(P / 'method-after.tex') == '7296c3c0303f670f8e28a01a29741534bf51521c9d48c898254bd1720d00b276', 'task pin')
check('Final freeze exact pin', sha(P / 'frozen-update.json') == 'a6f1081e602f784f096a2172171a2a0b36044b634a1c279101b9c4f1e6378a6e', 'task pin')
check('Original method snapshot exact pin', sha(P / 'method-before.tex') == '858bf61f55eafaca60f866bbd3cedf829b04cf1097f5c85855543931e307ef4e', 'frozen original report file')
check('All declared input artifact hashes remain bound', all(sha(p) == h for p, h in freeze['input_hashes'].items()), 'frozen input manifest; hashes only, no source replay')
check('All declared output artifact hashes remain bound', all(sha(p) == h for p, h in freeze['output_hashes'].items()), 'frozen output manifest')
check('Target parent is exact declared report parent', freeze['target_parent'] == 'e9ea6651ad6b86e3bed334f6d1b22229ccd6525f', 'task parent')
check('Forward unified patch applies exactly in memory', apply_unified(before, forward) == after, 'independent patch application')
check('Reverse unified patch applies exactly in memory', apply_unified(after, reverse) == before, 'independent patch application')
rebuilt = before
for change in freeze['method_changes']:
    if change['before']:
        assert rebuilt.count(change['before']) == 1
        rebuilt = rebuilt.replace(change['before'], change['after'], 1)
    else:
        rebuilt += change['after']
check('All six declared changes reproduce final method', len(freeze['method_changes']) == 6 and rebuilt == after, 'declared exact delta')
undone = after
for change in reversed(freeze['method_changes']):
    assert undone.count(change['after']) == 1
    undone = undone.replace(change['after'], change['before'], 1)
check('All six declared changes fully reverse', undone == before, 'declared exact delta')
old_block = before[before.index('\\subsection{Native realization}'):before.index('\\subsection{Local tests and evidence}')]
new_block = after[after.index('\\subsection{Native realization}'):after.index('\\subsection{Original a767 local tests and evidence}')]
check('Complete original realization, mathematics, admission, publication and resource block is literal', old_block == new_block, 'direct byte comparison')
old_history = before[before.index('All 31 committed tests pass.'):]
new_history = after[after.index('All 31 committed tests pass.'):after.index('\n\\subsection{Renewed AB5 qualification and measurement}')]
check('Original 31-case commands, evidence, UBSan and review body remains literal', old_history == new_history, 'direct byte comparison')
check('Protected raw842 correction remains literal', 'The earlier revision \\texttt{842a7f9f}' in old_block and old_block == new_block, 'direct byte comparison')
prior = P.parent / 'scip-resource-docs-c72ff8c1-contraction-wording-v0/method-after.tex'
prior_text = read(prior)
check('Only intended at-most contraction wording changes final method from prior draft', prior_text.replace('with exactly one residue contraction', 'with at most one residue contraction', 1) == after, 'prior immutable draft and resolved terminology finding')
check('Canonical current candidate and baseline match header', j['candidate'] in after and j['baseline'] in after and j['candidate'] == freeze['candidate'] and j['baseline'] == freeze['baseline'], 'canonical judgment')
check('Current run and exact decision option match accepted source', '\\texttt{40823078294}' in after and '\\path{presolving/resourceband/enabled=TRUE}' in after, 'canonical judgment and accepted packet')
check('Current OFF agrees with numerical default without override', accepted['accepted_recommendation'] == accepted['numerical_default'] == 'off' and accepted['explicit_default_override'] is False and 'supports OFF without an override' in after, 'accepted packet')
check('Current branch default and native PR state remain unchanged', 'default \\texttt{FALSE}' in after and 'PR 16 remains open and unmerged' in after and 'PR 16 OPEN/unmerged' in narrative, 'accepted final narrative')
check('Stale outside-report and decision-pending comments removed', 'outside the shared report' not in after and 'decision pending' not in after, 'original/final metadata comparison')
check('Original a767 qualification has explicit historical scope', '\\subsection{Original a767 local tests and evidence}' in after and '5b026aa999f5fec5029928487342f79e13831bbc' in after, 'frozen original and historical source role')
check('First24 a767 own-BASE result is not bridged into AB5', '40616061160' in after and 'does not bridge that solver source to AB5' in after and 'different solver source cannot supply this AB5 BASE or noise' in narrative, 'canonical/narrative used-run role')
check('Unmeasured842 history carries no wrong optimum/status claim', 'raw-witness gap was unmeasured and demonstrated no\nwrong optimum or status' in after and 'No wrong optimum/status' in accepted['historical842_scope'], 'accepted historical842 scope')
reviews = [read(r['path']) for r in j['source_qualification']['whole_reviews']]
qual = read(j['source_qualification']['author_qualification']['path'])
read(j['source_qualification']['factual_reader']['path'])
check('Two exact-current-head whole-feature review approvals are retained', all(r['result'] == 'PASS' for r in reviews) and all(r['candidate'] == j['candidate'] for r in j['source_qualification']['whole_reviews']), 'saved current source qualification')
check('Current qualification explicitly includes required Sol authority', reviews[0]['reviewer'] == 'GPT gpt-6.1-sol' and 'gpt-6.1-sol' in after, 'saved Sol receipt')
check('31 committed plus one marker per Debug and Release matches records', reviews[0]['tests_per_mode'] == {'release': 32, 'debug': 32} and [(x['mode'], x['criterion_summary']['tested']) for x in qual['tests']] == [('release', 31), ('release', 1), ('debug', 31), ('debug', 1)], 'saved qualification metadata only')
check('Native scope is Release-only', qual['required_native_modes'] == ['release'] and 'Native qualification is Release-only' in after, 'saved qualification')
check('Three ON targets and four OFF quartets give the retained19 invocation scope', reviews[1]['actual_native_counts']['ON'] == 3 and reviews[1]['actual_native_counts']['OFF'] == 16 and reviews[1]['actual_native_counts']['four_arm_OFF_groups'] == 4 and len(qual['native_records']) == 19 and '19 invocations' in after, 'saved independent qualification counts')
check('Old instrumentation is not promoted into new Debug-native or UBSan coverage', 'no new AB5 native Debug parity or UBSan coverage is claimed' in after and 'historical\nscope' in after, 'current qualification scope versus literal old qualification')
check('Known core LP and global-correctness limits remain', 'Separate inherited core LP diagnostics remain' in after and 'no\nofficial timing benefit or global correctness claim' in after and 'global bug freedom' in qual['known_core_limits'], 'saved core qualification limits')
check('Every minimizing resource is retained in the containing relaxation', 'retains every minimizing resource' in after and 'retain every minimizing resource' in accepted['source_assessment_result'], 'accepted source assessment; transcription only')
check('Contraction scope is an upper bound, not unconditional', 'with at most one residue contraction' in after and 'at most one local contraction' in accepted['source_assessment_result'] and 'At most one residue-based local contraction' in assessment_md, 'accepted source scope and resolved wording')
check('At most three canonical points and safe tied-side refusal are explicit', 'at most three canonical points' in after and 'side-row-feasible tied point and safely\nrefuse' in after and 'Canonical prefix selection can miss a tied point' in assessment_md, 'saved source assessment')
check('Complete original/live and raw all-child including zero checks precede fixing', 'Full original/live source and all-child raw witness checks,\nincluding children under zero, precede fixing all mapped Boolean' in after and 'every child, including zero-scaled children' in assessment_md, 'saved source/publication assessment')
check('Carrier vartype remains CONTINUOUS and value is integer-valued', "carrier's source vartype\nis CONTINUOUS; its accepted value is exactly integer-valued" in after and 'no explicit continuous carrier impltypeNONE restriction' in accepted['copy_and_resource_scope'], 'accepted source scope and parent terminology clarification')
check('No blanket carrier impltypeNONE restriction is imported', 'no\nexplicit carrier implied-integrality type NONE check' in after and 'noncarrier Boolean-domain\nadmission' in after, 'accepted source scope; noncarrier original explicit finite-domain rule stays literal')
check('No callback proof authority or failed-work partial/infeasibility result is added', 'Expression or solution callbacks supply no proof authority' in after and 'failed or incomplete work grants no partial result or infeasibility' in after and 'No callback authority, partial failed-point result or infeasibility claim' in accepted['source_assessment_result'], 'accepted publication scope')
check('SCIP keeps result and objective-offset ownership', 'SCIP retains result and objective-offset ownership' in after and 'SCIP retains final result and offset ownership' in assessment_md, 'saved source assessment')
check('Own source dimensions precede bounded capture', '3--33 variables and 2--64 rows are checked before\nbounded capture' in after and 'Original3..33 variables and2..64 rows' in assessment_md, 'saved source assessment')
check('Linear and raw witness work is charged', 'Linear entries and raw witness work are charged' in after and 'Linear entries are individually charged' in assessment_md, 'saved source assessment')
check('Own200000 depth64 integer2^40 and four-direction limits remain cooperative', '200,000 checkpoints, depth 64, integer $2^{40}$ bound' in after and 'first four affine directions are cooperative limits' in after and 'not hard elapsed\ntime or total parent/copy CPU bounds' in after, 'literal original resource limits and saved source assessment')
check('No public depth guard or private copy marker is imported', 'neither a public\nsubSCIP-depth guard nor a private copy marker' in after and 'no explicit public subSCIP-depth guard or private copy marker' in accepted['copy_and_resource_scope'], 'accepted copy scope')
check('Enabled copies remain possible without a main-only or zero-cost claim', 'Fresh registered copies\nand inherited settings may enable eligible models' in after and 'no main-only or zero\nsetup/copy/refusal-cost rule follows' in after, 'accepted copy scope')
check('25k cap exclusion is not used as cause or auxiliary-work exclusion', 'exceeds\nthe entry cap, which does not identify its watchdog cause or exclude\nauxiliary work' in after and 'does not explain copies or the process change' in assessment_md, 'saved source assessment')
check('Empty affected file is retained without post-result replacement', 'affected file remains empty' in after and 'empty' in j['empty_cohort_role'].lower(), 'canonical empty-cohort role')
check('Only affected AND affected-common feature/self/control metrics are N_A', 'all feature, self and control affected and\naffected-common means and ratios are null/N/A' in after and 'All feature/self/control affected and affected-common means and ratios stay null/N_A' in j['empty_cohort_role'], 'canonical empty-cohort role')
check('Full common-finished metrics remain defined and full1609 primary', 'Full common-finished\nmetrics remain defined, and all 1609 full cases remain primary' in after, 'canonical full-set versus empty affected scope')
check('Only current AB5 self407792 provides BASE/noise', 'Only\naccepted AB5 self \\texttt{40779254550} supplies current BASE and noise' in after and accepted['actual_BASE_and_noise']['self_run'] == 40779254550 and accepted['actual_BASE_and_noise']['old_source_or_noise_substituted'] is False, 'accepted BASE/noise authority')
check('No demonstrated bug or supported substantial source revision is claimed', assessment['new_source_defect_established'] is False and assessment['supported_substantial_speed_revision_found'] is False and not static_peer['findings'] and 'no demonstrated bug or supported substantial revision' in after, 'saved source assessment and independent static peer')
check('No new source variant, run or operational gate is introduced', assessment['source_or_extra_run_requested'] is False and 'requested no\nsource variant or run' in after, 'saved source assessment')

receipt = {
    'kind': 'Independent bounded frozen resource-band implementation factual/scope review',
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': '/root/local_environment/matching_chapters/resource_method_factual_review',
    'independent_of_doc_author': True,
    'result': 'PASS', 'findings': [],
    'payload': {'path': str(P / 'method-after.tex'), 'sha256': sha(P / 'method-after.tex')},
    'freeze': {'path': str(P / 'frozen-update.json'), 'sha256': sha(P / 'frozen-update.json')},
    'target_parent': freeze['target_parent'], 'target': freeze['method_target'],
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'input_hashes': inputs,
    'protected_method': {'bytes': len(old_block.encode()), 'sha256': hashlib.sha256(old_block.encode()).hexdigest(), 'literal': True},
    'historical_qualification_body': {'bytes': len(old_history.encode()), 'sha256': hashlib.sha256(old_history.encode()).hexdigest(), 'literal': True},
    'patches': {'forward_exact_in_memory': True, 'reverse_exact_in_memory': True, 'six_declared_changes_forward_and_reverse_exact': True},
    'resolved_prepublication_finding': {'initial': 'Added scope said exactly one contraction, although the protected algorithm and saved assessment permit a local pass only when needed.', 'resolution': 'Final added scope says at most one residue contraction; no protected method or other method fact changed.', 'prior_payload_sha256': sha(prior), 'final_payload_sha256': sha(P / 'method-after.tex')},
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'review_scope': 'Factual transcription and scope review of saved accepted records, literal method preservation and reversible deltas only. No source audit, theorem reproof, fresh DATA audit, tests, calculator or solver replay.',
    'actions': 'Read frozen external documents and saved accepted records; write only this external review script, JSON and Markdown. No payload, shared report, source, raw data, tests, remote, default or merge changes.',
    'limits': 'This documentary review adds no source, mathematical, Sol, execution, queue, publication, default or merge gate; it establishes no global correctness, runtime activation, causal attribution or marginal cost.'
}
(P / 'method-factual-review.json').write_text(json.dumps(receipt, indent=2) + '\n')
(P / 'method-factual-review.md').write_text(f'''PASS: {len(checks)} bounded factual/scope checks, no findings.

The final method payload is `{receipt['payload']['sha256']}` and the freeze is `{receipt['freeze']['sha256']}`. The complete original realization, mathematics, algorithm, admission, raw-witness correction, publication and resource block remains literal ({receipt['protected_method']['bytes']} bytes, SHA256 `{receipt['protected_method']['sha256']}`). The original 31-case qualification body also remains literal. Both unified patches and all six declared changes reproduce and reverse exact bytes in memory.

The current c72f/AB5 source, OFF advice, exact qualification scope, historical a767 first-24-worker own-BASE separation and empty affected metrics match the saved accepted authority. Full common-finished metrics remain defined. The carrier remains CONTINUOUS at source with an exact integer-valued witness; no blanket carrier impltype-NONE, depth, private-copy or main-only restriction is imported. Canonical ties can safely refuse. All-child original/live raw checks precede full fixing; callbacks provide no proof authority. Cooperative limits do not prove hard elapsed bounds or zero costs.

One narrow terminology finding was corrected before sealing: “exactly one residue contraction” is now “at most one residue contraction,” matching the protected conditional pass and accepted source assessment. No broader proof or source review was added.

Only frozen documentation and saved records were read. This review wrote only its external script and receipts; no payload, shared report, source, raw, test, calculator, solver, remote, default or merge operation was performed. This is a bounded documentary factual review, not global bug freedom, runtime telemetry, causal proof or a new Sol/operational gate.
''')
print(json.dumps({'result': 'PASS', 'checks': len(checks), 'json_sha256': sha(P / 'method-factual-review.json'), 'md_sha256': sha(P / 'method-factual-review.md'), 'protected': receipt['protected_method']}, indent=2))
