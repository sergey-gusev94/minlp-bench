"""Narrow saved-record factual review; no source/proof/DATA or solve replay."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

P = Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/report-preparation/scip-matching-docs-8a6f171d-v1')
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
AD = C / 'campaign-adjudication/scip-matching-certificate-scip-corrected-ab5d7f0d-40823044067'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}
checks = []


def read(path, digest=None):
    path = Path(path)
    actual = sha(path)
    if digest:
        assert actual == digest, path
    inputs[str(path)] = actual
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


def check(name, ok):
    assert ok, name
    checks.append({'check': name, 'result': 'PASS'})


f = read(P / 'frozen-update.json', '88ff55a932d542185603c287b29528bffc2c088e6caabdf5bff1d9cde5d7608f')
after = read(P / 'discussion-after.tex', '5ddd1f587d0bad9b8976dfa71e9aa91565f564a63184f38df4029f85906b549d')
before = read(P / 'discussion-before.tex', '4b77858b433cc60bf997eb0ad4cabc889c463778d7e9df072e5920f527fd97b3')
forward = read(P / 'discussion-forward.patch')
reverse = read(P / 'discussion-reverse.patch')
j = read(C / 'matching-certificate/scip-corrected-ab5d7f0d/decision-delegated-final-40823044067-v1.json', '37929a8b834aafa035cf46369ffde9bcf23f89394b7c78260010ca3cc08e8bce')
accepted = read(AD / 'accepted-final-packet-v1.json', '4c158c9e369d4bad408597f6b56dbaa502eff534557c2f810082120d61395648')
peer = read(AD / 'review-independent-v1.json', 'd0699bbf72280e54fcd06386d2008fe71ff3637a2190e5dfe3f3dbd64591e09b')
narrative = read(AD / 'judgment-narrative-v2.md', '2eb8298de594d6f252fb97fa25d89d2f9f6f5c9f27f1bcb69c76fc983cd823fc')
assessment = read(AD / 'source-assessment-v1.json', 'ed891377f68a987d3c0665249d3493be28d28bbab9fd52e3088dce76b73f3b58')
source_note = read(AD / 'source-assessment-v1.md', '319b32268c73496f7f803696e77fafca7af4341421f75028d4fdd10adf92832a')
static_peer = read(AD / 'source-review-local-v1.json', 'e457c72a50f1c6af1d2fa719281dd3a4035df46c88792e9d4879c56945e00026')
discopt = read(W / 'report/results/discopt-matching-certificate.tex', 'bcc729e45ee74b9e2d75bff196b7b37faeabe49843f8ad323d60803db0f7c786')
preview = read(P / 'preview/main.tex')

# Only saved documentation and receipt identities are hashed here.
check('All frozen documentary inputs retain their exact recorded hashes', all(sha(path) == digest for path, digest in f['input_hashes'].items()))
check('All eight frozen snapshot/delta outputs retain their hashes', all(sha(path) == digest for path, digest in f['output_hashes'].items()))
check('Before snapshot is the requested shared discussion bytes', before == (W / 'report/topics/discussion/matching-certificate.tex').read_text())
check('Requested parent and final native identity are bound', f['target_parent'] == '6b1f30a29de8ed8054915cfa43b04ae5c4e44fb6' and f['candidate'] == j['candidate'] == accepted['candidate'] == '8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c')
check('Current baseline and run match accepted records', j['baseline'] == accepted['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and j['run_id'] == accepted['run'] == 40823044067)
check('OFF agrees with numerical default without override', accepted['accepted_recommendation'] == accepted['numerical_default'] == 'off' and accepted['explicit_default_override'] is False and 'numerical OFF default without an override' in after)
check('Accepted exact-byte judgment review is PASS without findings', peer['result'] == 'PASS' and peer['findings'] == [])


def apply_unified(source, patch):
    src = source.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    out, cursor, i = [], 0, 2
    while i < len(lines):
        h = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n?', lines[i])
        assert h, lines[i]
        start = int(h.group(1)) - 1
        out.extend(src[cursor:start])
        cursor = start
        old_count = new_count = 0
        i += 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            if line.startswith('\\ No newline'):
                i += 1
                continue
            tag, payload = line[0], line[1:]
            assert tag in ' +-'
            if tag in ' -':
                assert src[cursor] == payload
                cursor += 1
                old_count += 1
            if tag in ' +':
                out.append(payload)
                new_count += 1
            i += 1
        assert old_count == int(h.group(2) or 1)
        assert new_count == int(h.group(4) or 1)
    out.extend(src[cursor:])
    return ''.join(out)


check('Forward patch applies exactly in memory', apply_unified(before, forward) == after)
check('Reverse patch applies exactly in memory', apply_unified(after, reverse) == before)
domain = before[before.index('\\paragraph{The original Hadamard'):before.index('The admitted proof and publication contracts')]
publication = before[before.index('The admitted proof and publication contracts'):before.index('The evidence also limits causal claims.')]
limits = before[before.index('The evidence also limits causal claims.'):]
check('Full reviewed Hadamard domain deduction and qualifications remain literal', domain in after and hashlib.sha256(domain.encode()).hexdigest() == '764fc817cbd499327a0979a25bdf5d38baa75a8ed2832bd9eecee541e61e3f19')
check('Original joint publication-contract paragraph remains literal', publication in after and hashlib.sha256(publication.encode()).hexdigest() == '7502926f7cf3c160934419a9231addc663a861fc274ea25341b51073a3fc3625')
check('Original final causal/provenance paragraph remains literal', after.endswith(limits))
refs = re.findall(r'\\hyperref\[[^]]+\]\{[^}]+\}', before)
check('Both original provenance hyperrefs remain exact', len(refs) == 2 and all(token in after for token in refs))
check('Preview includes final payload literally with both appendix targets', after in preview and all('\\label{' + name + '}' in preview for name in ['app:discopt-matching-certificate', 'app:scip-matching-certificate']))
check('No empty Discopt-cohort claim appears', 'nonempty declared cohort' in after and 'zero certificates' in after and 'EMPTY' not in after)
check('Discopt four-solved/five-limited statement matches retained result', 'four solved and five limited' in discopt and 'four solved/five limited' in after)
check('Discopt unchanged finished-case nodes retain their own scope', 'unchanged nodes on all\nfour finished cases' in discopt and 'unchanged nodes on\nthe four finished cases' in after)
check('Discopt cohort/common/self values transcribe retained evidence', all(value in discopt and value in after for value in ['1.005399', '1.016339', '1.002120']))
check('Discopt full counts and unchanged unverified scope retained', '605 to 604' in discopt and '605\\to604' in after and 'same unverified result' in after)
check('Discopt full/common ratios transcribe retained evidence', all(value in discopt and value in after for value in ['1.007688', '1.024225']))
check('Discopt clear loss and severe slowdown retain names and unresolved scope', all(name in discopt and name in after for name in ['smallinvDAXr5b100-110', 'm7_ar5_1']) and 'remain unexplained' in after)
check('Zero Discopt certificates remain distinct from census and server routes', 'no\ncertificate on any of the nine' in discopt and 'no runtime first-refusal trace' in after)

cohort = j['original_cohort']['metrics']
noise = j['current_source_bound_self_noise']['original_cohort']
check('Native declaration retains original nine metadata names/hash', j['original_cohort']['selector']['count'] == 9 and j['original_cohort']['selector']['sha256'] == '6a715131383ce0311cfabf6287e1835250f13b9aece99969c5af4539fa45f0d8' and '\\texttt{6a715131}' in after)
check('Native five-solved/four-limited counts retained in both arms', all(cohort['counts'][arm]['solved'] == 5 and cohort['counts'][arm]['limit'] == 4 for arm in ['base', 'cand']) and 'five solved/four limited' in after)
rows = j['original_cohort']['rows']
solved = [r for r in rows if r['base_class'] == 'solved']
limited = [r for r in rows if r['base_class'] == 'limit']
check('Five solved objective/bound/node tuples persist in saved rows', len(solved) == 5 and all(all(r['base_' + field] == r['cand_' + field] for field in ['objective', 'bound', 'nodes']) for r in solved) and 'five solved cases retain their objective' in after)
check('All four limited incumbent values persist with weaker recorded bounds', len(limited) == 4 and j['paired_limit_quality']['cohort_summary']['incumbent_change']['same'] == 4 and j['paired_limit_quality']['cohort_summary']['bound_change']['worse'] == 4 and 'All four limits retain incumbents but weaken proof bounds' in after)
for key, value, role in [('sgm_ratio', 1.008363999431765, 'Native nine timing'), ('both_finished_sgm_ratio', 1.0218042801234295, 'Native common-five timing')]:
    check(role + ' exactly transcribed', cohort[key] == value and str(value) in after)
for key, value, role in [('sgm_ratio', 0.9963915686492768, 'Matching-nine self'), ('both_finished_sgm_ratio', 0.9906338383993425, 'Matching common-five self')]:
    check(role + ' exactly transcribed', noise[key] == value and str(value) in after)
check('No measured native target benefit and no activation/cap-census inference', 'No measured benefit appears.' in after and 'neither nine measured activations nor a source count-cap certificate' in after)
h = next(r for r in rows if r['instance'] == 'hadamard_6')
check('Hadamard-six incumbent four and upper-bound deterioration transcribed', h['base_objective'] == h['cand_objective'] == '4.0' and h['base_bound'] == '95.8839211330186' and h['cand_bound'] == '105.824561403509' and all(value in after for value in ['incumbent 4', '95.8839211330186', '105.824561403509']))
check('Hadamard-six saved 9/25 references are not labeled exact optimum', h['ref_primal'] == '9.0' and h['ref_dual'] == '25.0' and 'references 9 and 25 leave a reference gap, not a known exact optimum' in after)
check('Full finishes decline 798 to 796 without gains', j['full']['finished'] == {'base': 798, 'cand': 796} and j['full']['gained'] == [] and '798\\to796' in after and 'with no gains' in after)
for key, value in [('sgm_ratio', 1.014838987645328), ('both_finished_sgm_ratio', 1.041134849527894)]:
    check('Full metric ' + key + ' exactly transcribed', j['full'][key] == value and str(value) in after)
check('Both actual losses remain outside-nine and borderline', j['full']['lost'] == ['blend480', 'fo8'] and j['full']['borderline_flips'] == ['blend480', 'fo8'] and 'outside NINE and borderline' in after and 'BASE proves after 55 seconds' in after)
check('Control context retains distinct progress and no cause/cost/waiver', 'different bound/node progress' in after and 'not identical progress, a unique cause, zero overhead or a waiver' in after and 'different scalar/node progress' in j['loss_interpretation'])
check('Two over-five costs and no strict severe case remain', len(j['uncapped_all_class_raw_walls']['all_increases_over5s']) == 2 and j['uncapped_all_class_raw_walls']['strict_severe'] == [] and 'Two uncapped increases above five seconds' in after and 'no strict severe' in after)
q = j['paired_limit_quality']
for key, value, wording in [('worse_incumbents', 32, '32 worse incumbents'), ('weaker_bounds', 282, '282 weaker'), ('overlap', 16, '16 names'), ('adverse_union', 298, '298 adverse'), ('adverse_inside', 4, 'four inside NINE'), ('adverse_outside', 294, '294 outside')]:
    check('Limited quality ' + key + ' retained', q[key] == value and wording in after)
check('All 800 paired limits retain separate denominator', q['summary']['instances'] == 800 and 'Across 800 paired limits' in after)
check('Availability unchanged retains exact saved transition lists', q['incumbent_appearances'] == q['incumbent_disappearances'] == q['finite_bound_disappearances'] == [] and 'Availability is unchanged' in after)
check('All three full means remain adverse', all(q['summary'][key][1] > q['summary'][key][0] for key in ['final_gap', 'primal_gap', 'dual_gap']) and 'all three full mean gaps\nworsen' in after)
check('Polygon lower-bound positive remains without source credit', q['positive_observations'][0]['instance'] == 'polygon100' and q['positive_observations'][0]['sense'] == 'min' and 'stronger \\path{polygon100} lower bound' in after and 'without\nsource-cause credit' in after)

process = j['individual_process_resolution']
check('Initial own process screen remains UNRESOLVED', process['initial_mechanical_screen']['sha256'].startswith('dcabb36d') and process['initial_mechanical_screen']['status_retained'] == 'UNRESOLVED' and '\\texttt{dcabb36d} remains UNRESOLVED' in after)
check('Current watchdog is new versus both self arms with no final tuple', process['final_raw_resolution']['newkill_remains_real_process_risk'] is True and process['current_case']['base']['killed'] is False and process['current_case']['cand']['killed'] is True and process['current_case']['cand']['objective'] is process['current_case']['cand']['bound'] is None and 'absent from both accepted self kill\nsets' in after and 'leaves no final tuple' in after)
check('Own separate process receipts are exact current identities', process['separate_author_disposition']['sha256'].startswith('457244ac') and process['independent_current_inputs'][0]['sha256'].startswith('c6720066') and all(token in after for token in ['457244ac', 'c6720066']))
check('Final raw identities support saved consistency only', process['final_raw_DATA']['sha256'].startswith('82f4589b') and j['data_acceptance']['independent_raw']['sha256'].startswith('92c17079') and all(token in after for token in ['82f4589b', '92c17079', 'settle saved consistency only']))
check('Rejected startup candidate is not a final point or certificate', process['final_raw_resolution']['startup_candidate_rejected_before_presolving'] is True and 'rejected before presolving, not a final\naccepted point or certificate' in after)
check('Unknown process risk has no prior-feature/control waiver', process['final_raw_resolution']['unknown_cause'] is True and process['final_raw_resolution']['no_knownkill_or_control_waiver'] is True and 'unknown\ncause' in after and 'no\ninherited waiver' in after)
check('Four wrong flags and seven errors retain bounded interpretation', j['correctness']['same_wrong_count'] == 4 and j['correctness']['same_error_count'] == 7 and 'same four wrong flags and seven errors' in after and 'not global correctness or\nfresh final-point replay' in after)

opportunity = j['source_opportunity_assessment']
check('No demonstrated defect or substantial source revision is claimed', opportunity['known_new_source_defect_exposed'] is False and opportunity['supported_substantial_speed_revision_found'] is False and static_peer['findings'] == [] and 'no\ndemonstrated new bug or supported substantial revision' in after)
check('No new source or run is proposed', opportunity['source_or_extra_run_requested'] is False and 'no new\nsource or run is proposed' in after)
check('Early dimension and row guards transcribe bounded source assessment', '17/26/37' in source_note and '2..16' in source_note and '17/26/37-variable and 2--16-row guards' in after)
check('Charged linear entries and cooperative limits retain scope', 'Linear rows cap4096 entries and charge exact arithmetic' in source_note and 'charged linear entries' in after and 'cooperative work limits' in after)
check('Fresh plugin has no private provenance marker', 'no private provenance marker' in source_note and 'no private copy\nmarker' in after)
check('Public depth guards do not prove universal main-only/inactivity', 'fresh enabled depth-zero factories' in after and 'No universal main-only or runtime-inactivity claim follows' in after and 'Own public positive subSCIP-depth' in source_note)
check('Setup and copied-context costs remain unmeasured', 'without measuring all setup\nor copied-context cost' in after and 'Registration, dispatch, setup, capture and refusal cost remain possible' in source_note)
check('Accepted self is current cached BASE and matching-nine noise', j['current_source_bound_self_noise']['run_id'] == 40779254550 and 'fixed cached native BASE and matching-nine noise' in after)
check('Control remains separate, BASE counts once and no replacement noise', j['completed_control1_context']['run_id'] == 40817702688 and 'current control\n1 is separate descriptive context' in after and 'Cached BASE counts once' in after and 'No replacement\nnoise, control-2 outcome' in after)
check('Old a767/820 advice is not promoted', 'no' in after.lower() and 'promotion of old a767/820 advice' in after)
check('No unsupported OPEN assertion is added to the joint discussion', 'OPEN' not in after and 'open and unmerged' not in after and 'both PR19s remain unmerged' in after)
check('No pooled or combined-feature gain is inferred', 'no pooled or combined-feature performance result' in after)

record = {
    'kind': 'Independent narrow factual and scope review of frozen current matching-certificate joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/matching_discussion_factual_review',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(),
    'result': 'PASS', 'status': 'PASS',
    'payload': {'path': str(P / 'discussion-after.tex'), 'sha256': sha(P / 'discussion-after.tex')},
    'freeze': {'path': str(P / 'frozen-update.json'), 'sha256': sha(P / 'frozen-update.json')},
    'target_parent': f['target_parent'], 'target': f['discussion_target'],
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': [], 'input_hashes': inputs,
    'review_script': {'path': str(Path(__file__)), 'sha256': sha(__file__)},
    'conclusion': 'Final discussion accurately transcribes accepted current OFF facts and distinct Discopt/native cohorts. The original Hadamard deduction, publication paragraph and causal/provenance paragraph are literal; both hyperrefs remain exact. Both patches apply and reverse exactly in memory. No change requested.',
    'scope': 'Bounded factual transcription and scope only, using saved accepted judgments, source assessments, prior report prose and nine retained cohort rows/metric summaries. No mathematical reproof, source audit, raw DATA audit, calculator replay, test, new Sol gate or solver execution.',
    'actions': 'Only this external independent review script and its JSON/Markdown receipts written. No payload, W/source/theory/raw/test/remote/default/queue/PR/solver changes or replay.',
}
(P / 'discussion-factual-review.json').write_text(json.dumps(record, indent=2) + '\n')
prose = f'''PASS: {len(checks)} bounded factual/scope checks, no findings.

Reviewed payload `{record['payload']['sha256']}` against freeze
`{record['freeze']['sha256']}` and the saved accepted current judgment.
Discopt's nine-case declaration remains four solved/five limited and is
separate from zero source certificates. Native NINE remains five solved/four
limited, with all four proof bounds weaker. Timing/noise, full losses, quality
counts, current process risk and copy/resource limitations match the records.

The full Hadamard domain deduction and its qualifications, publication
contract, final causal/provenance paragraph and both existing hyperrefs are
literal. Forward and reverse patches reproduce exact bytes in memory.

This is a factual and scope review only. No new proof, source audit, raw
replay, calculator run, tests, solver execution or Sol gate was performed.
No payload or shared file was changed.
'''
(P / 'discussion-factual-review.md').write_text(prose)
print(json.dumps({'result': 'PASS', 'checks': len(checks), 'json_sha256': sha(P / 'discussion-factual-review.json'), 'md_sha256': sha(P / 'discussion-factual-review.md')}, indent=2))
