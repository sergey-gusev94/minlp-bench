"""Seal bounded saved-record discussion findings on the final frozen bytes."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

OUT = Path(__file__).parent
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}


def read(path):
    path = Path(path)
    inputs[str(path)] = sha(path)
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()


checks = []


def check(name, condition, evidence):
    assert condition, name
    checks.append({'check': name, 'result': 'PASS', 'evidence': evidence})


def apply_patch_in_memory(source, patch):
    src = source.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    result = []
    pos = 0
    for line in lines:
        if line.startswith(('--- ', '+++ ')):
            continue
        if line.startswith('@@ '):
            match = re.match(r'@@ -(\d+)(?:,\d+)? \+\d+(?:,\d+)? @@', line)
            assert match
            start = max(0, int(match.group(1)) - 1)
            assert start >= pos
            result.extend(src[pos:start])
            pos = start
        elif line.startswith(' '):
            assert src[pos] == line[1:]
            result.append(src[pos])
            pos += 1
        elif line.startswith('-'):
            assert src[pos] == line[1:]
            pos += 1
        elif line.startswith('+'):
            result.append(line[1:])
        else:
            raise AssertionError(line)
    result.extend(src[pos:])
    return ''.join(result)


before = read(OUT / 'discussion-before.tex')
after = read(OUT / 'discussion-after.tex')
freeze = read(OUT / 'frozen-update.json')
forward = read(OUT / 'discussion-forward.patch')
reverse = read(OUT / 'discussion-reverse.patch')
jpath = C / 'assignment-flow/scip-corrected-ab5d7f0d/decision-delegated-final-40823070096-v1.json'
ad = C / 'campaign-adjudication/scip-assignment-flow-scip-corrected-ab5d7f0d-40823070096'
j = read(jpath)
accepted = read(ad / 'accepted-final-packet-v1.json')
read(ad / 'review-independent-v1.json')
narrative = read(ad / 'judgment-narrative-v1.md')
assessment = read(ad / 'source-assessment-v1.md')
read(ad / 'source-assessment-v1.json')
read(ad / 'static-work-peer-v1.json')
discopt = read(W / 'report/results/discopt-assignment-flow.tex')
historical_native = read(W / 'report/results/scip-assignment-flow.tex')

check('Exact unchanged final discussion payload', sha(OUT / 'discussion-after.tex') == '4e79ec78c7384151a13faf04f409db9729582448cf805d414fa0f4e19fd5047b', 'Parent final frozen pin')
check('Final freeze rebind only', sha(OUT / 'frozen-update.json') == 'cffbaa7da5cd44c4ec3e558f22e55f5c14a26871ee05ec5bd020b8ee2401036c', 'Method-only terminology successor; discussion bytes unchanged')
check('Original discussion snapshot', sha(OUT / 'discussion-before.tex') == '31d6f55fddd560b4c9a63b8ef54a149022a532dd62b7773dcebba3d1f30f99c8', 'Owning before snapshot')
check('Final freeze binds discussion output', freeze['output_hashes'][str(OUT / 'discussion-after.tex')] == sha(OUT / 'discussion-after.tex'), 'Frozen output manifest')
check('Exact forward patch applies in memory', apply_patch_in_memory(before, forward) == after, 'No filesystem patch application')
check('Exact reverse patch applies in memory', apply_patch_in_memory(after, reverse) == before, 'Complete original bytes recovered')
prefix = before[:before.index('The reported local activations')]
check('Shared theorem and solver publication opening remains literal', after.startswith(prefix), 'Original first two paragraphs and comment unchanged')
local = before[before.index('The reported local activations'):before.index('The plausible speed mechanism')]
check('Original local activation and 69/63 source-screen paragraph remains literal', local in after, 'Historical scope label is additive')
check('Retained source screens clearly scoped to history', 'These are historical source-screen observations, not a current AB5' in after, 'No native runtime census inference')
check('Constructed activations are not a post-outcome cohort', 'do not create an official affected cohort after measurement.' in after, 'Historical qualification role retained')
links = lambda s: re.findall(r'\\hyperref\[[^\]]+\]\{[^}]+\}', s)
check('Both existing hyperlink commands literal', links(before) == links(after), 'Two owning provenance links retained exactly')
check('Both provenance targets remain', links(after) == [r'\hyperref[app:discopt-assignment-flow]{Discopt provenance}', r'\hyperref[app:scip-assignment-flow]{SCIP provenance}'], 'Live discussion navigation')
check('Exact current native candidate and baseline', j['candidate'] == '3d2bfa9824bdc76a2117b50c673908171dd5300d' and j['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf', 'Canonical f4a667ab')
check('Current run identified', j['run_id'] == 40823070096 and r'\texttt{40823070096}' in after, 'Current comparison distinct from historical native run')
check('Accepted OFF without override', accepted['accepted_recommendation'] == 'off' and accepted['explicit_default_override'] is False, 'Accepted 3e1669f4')
check('Both numerical OFF defaults retained', 'Both measured recommendations remain OFF, agreeing with their numerical' in after, 'Discopt saved result and current canonical')
check('Native affected declaration remains empty', j['original_cohort']['selector']['count'] == 0 and j['original_cohort']['rows'] == [], 'No subgroup rows')
check('Original empty-file identity', j['original_cohort']['selector']['sha256'] == 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'Unchanged original selector')
for role, metrics in [('feature', j['original_cohort']['metrics']), ('accepted self', j['source_bound_noise']['original_cohort']), ('control 1', j['completed_control1']['original_EMPTY'])]:
    check(role + ' affected and affected-common means/ratios remain null', metrics['sgm'] == {'base': None, 'cand': None} and metrics['sgm_ratio'] is None and metrics['both_finished_sgm'] == {'base': None, 'cand': None} and metrics['both_finished_sgm_ratio'] is None, 'Saved empty metrics, no calculator replay')
check('N/A qualification does not erase full common-finished score', 'affected or affected-common\nmean and ratio is null/N/A' in after and '$1.0404084502215938$' in after, 'Empty-subgroup and full common roles distinguished')
check('All full instances remain primary', j['full']['instances'] == 1609 and 'all 1609 full cases remain primary.' in after, 'No outcome-selected subset')
check('Full finish loss and no gain', j['full']['finished'] == {'base': 798, 'cand': 796} and j['full']['gained'] == [], 'Current canonical full result')
check('Both current timing ratios exact', j['full']['sgm_ratio'] == 1.014579222414257 and j['full']['both_finished_sgm_ratio'] == 1.0404084502215938, 'Saved official means, not recomputed')
check('Two current losses and borderline roles', j['full']['lost'] == ['blend480', 'fo8'] and j['full']['borderline_flips'] == ['blend480', 'fo8'], 'No historical Kall/Lee loss promotion')
check('Control reproduces loss classes only', j['completed_control1']['full']['lost'] == ['blend480', 'fo8'] and 'with its own bound/node progress.' in after, 'Descriptive current unchanged-source control')
check('Control is no cause/cost/noise/waiver claim', 'replacement noise or an automatic waiver.' in after and 'identical execution, zero marginal cost,' in after, 'Canonical control scope')
check('Two uncapped costs retained', [v['instance'] for v in j['all_uncapped_walls']['all_increases_over5s']] == ['telecomsp_nor_sun', 'truck'], 'Both are zero-node normal limits in saved canonical')
check('No strict severe slowdown', j['all_uncapped_walls']['strict_severe'] == [] and 'Neither solver has a strict actual-wall severe slowdown.' in after, 'Current native and retained Discopt records')
q = j['paired_limit_quality']
check('Adverse incumbent direction count', q['worse_incumbents'] == 31, 'Current saved quality summary')
check('Adverse bound direction count', q['weaker_bounds'] == 288, 'Current saved quality summary')
check('Overlap and union retained', q['overlap'] == 17 and q['adverse_union'] == 302, 'Saved quality summary; no raw recomputation')
check('319 directional outcomes distinguished from 302 cases', '319 adverse directions: 31 worse incumbent outcomes' in after and 'giving 302 adverse cases' in after, 'Separate directional and distinct-case counts')
check('All adverse cases outside empty selector', q['adverse_inside'] == 0 and q['adverse_outside'] == 302, 'Empty original cohort preserved')
check('All three full gap means worsen', all(pair[1] > pair[0] for pair in [q['summary']['final_gap'], q['summary']['primal_gap'], q['summary']['dual_gap']]), 'Comparison of retained summary values only')
check('Parsed incumbent availability loss retained', q['summary']['incumbents'] == [633, 632] and q['incumbent_disappearances'] == ['radar-2000-10-a-6_lat_7'], 'Availability distinct from finite incumbent comparison')
radar = q['lost_incumbent_full_row']['raw']
check('Radar missing incumbent distinguished from finite zero bound', radar['base']['bound'] == 1334.79232539396 and radar['cand']['objective'] is None and radar['cand']['bound'] == 0.0, 'Current saved radar row')
check('No finite bound disappears', q['finite_bound_disappearances'] == [] and 'zero is not a missing bound' in after, 'Finite zero is a value')
check('Positive optmass/polygon observations retained without cause credit', [r['instance'] for r in q['positive_rows']] == ['optmass', 'polygon100'] and 'without completion or feature-cause\ncredit.' in after, 'Canonical positive rows')
check('Old rocket200 finite-bound correction kept historical', r'\path{rocket200}' in after and 'very weak finite lower bound' in historical_native and 'not imported into\nthe current counts.' in after, 'Old native source/run remains separate')
process = j['current_new_process_risk']
check('Current new watchdog is killed with no final tuple', process['current_case']['cand']['killed'] is True and process['current_case']['cand']['objective'] is None and process['current_case']['cand']['bound'] is None, 'Current own process record')
check('Initial unresolved screen retained', process['initial_mechanical_screen']['sha256'].startswith('db2a8b37') and r'\texttt{db2a8b37} remains UNRESOLVED' in after, 'Immutable screen remains distinct from disposition')
check('Own current author and independent dispositions identified', r'\texttt{4ad9341e}' in after and r'\texttt{5841ea1f}' in after, 'Canonical current process receipt roles')
check('Final raw/independent/ROOT consistency receipts identified', all(v in after for v in ['ee1539c0', '7b66bd19', 'd712a227']), 'Current own DATA receipt roles')
check('Startup candidate is not final authority', 'stored startup candidate is rejected before presolving' in after and 'final accepted point or certificate' in after, 'Current process disposition')
check('No inherited or recovery waiver', 'or another case\'s recovery supply no inherited waiver.' in after, 'Unknown risk remains real')
check('No global correctness or final-point replay claim', 'global correctness or fresh final-point replay.' in after, 'Bounded recorded consistency only')
check('Current four wrong/seven errors retained', j['full']['counts']['cand']['wrong'] == 4 and j['full']['counts']['cand']['error'] == 7, 'Saved current full classes')
check('Flow constructor not publication authority', 'Exact flow construction is not\npublication authority' in after, 'Saved own source assessment')
check('Independent price certificate/full attainer roles retained', 'independent prices and a complete original/current\nfeasible attainer' in after, 'Not a new price proof')
check('Genuine native callbacks precede fresh bindings', 'genuine native callbacks run, and fresh\nbindings' in after and 'native feasibility checks are genuine callbacks.' in assessment, 'Assessment explicitly states genuine original/current native feasibility callbacks')
check('Strong dual/static/stop guards before fixing', 'strong-dual permission, static-model and stop guards precede' in after, 'Own source publication contract')
check('Assignment and epigraph fixings remain authorized', 'authorized assignment and epigraph fixings.' in after and 'it may fix assignment columns and the reconstructed epigraph' in assessment, 'No Boolean-only import')
check('No callback-free/matching-bound/main-only/copy policy import', 'No callback-free, binary-only,\nmatching-bound or universal main-only/copied-instance policy is imported.' in after, 'Own contract kept distinct')
check('Both original continuous categories required', 'sum of the original ordinary and implied\nCONTINUOUS counts differs from one' in after and 'Both getters permit PRESOLVING' in assessment, 'Saved two-counter observation')
check('No impltype-NONE criterion imported', 'does not require an impltype-NONE carrier' in j['bounded_source_investigation']['bounded_work_observation'], 'Own method counts all CONTINUOUS vartypes')
check('512 KiB cap applies after variable cap', 'at most 512\\,KiB pair\nstorage after the variable cap' in after, 'Pair allocation only, not whole callback memory')
check('Shortcut unimplemented and unmeasured', 'It remains unimplemented and unmeasured;' in after, 'No revised-source credit')
check('Incidence/time/materiality remain unknown', 'incidence, elapsed cost and material benefit are unknown.' in after, 'Not a supported substantial speed revision')
check('No source or run requested from shortcut', 'source revision or run.' in after and 'It explains\nneither losses, radar availability nor the watchdog' in after, 'No source-cause or operational gate')
check('Source and peer diagnose no demonstrated bug/substantial revision', j['bounded_source_investigation']['concrete_bug_found'] is False and j['bounded_source_investigation']['supported_substantial_revision'] is False, 'Saved whole-source assessment and peer remain authority')
check('Fixed cached BASE and full noise roles retained', j['source_bound_noise']['run_id'] == 40779254550 and 'cached BASE counts once.' in after, 'No duplicate baseline replicate')
check('No control2/adjusted score/pooled noise/old-advice promotion', 'control-2 result, adjusted score, pooled noise or old a767/820 advice' in after, 'Current source-bound epoch remains separate')
check('Setup/copied/reconstructed cost remains unmeasured', 'reconstructed contexts and their costs remain unmeasured.' in after, 'No inactivity or zero-cost deduction')
check('No topic-completion or combined-feature claim', 'topic-completion claim or pooled/additive performance conclusion follows.' in after, 'No new operational or mathematical gate')
check('Separate Discopt counts and ratios retained', 'same 605 finished cases' in after and '$1.001218/1.003837$' in after and 'Full and\ncommon-finished SGM ratios are 1.001218 and 1.003837' in discopt, 'Retained Discopt result')
check('Discopt empty declaration remains separate', 'Its separate empty declaration supplies no affected timing or noise' in after and 'zero original sources among 69' in discopt, 'Not native subgroup evidence')
check('Discopt process positive/cost/quality context retained without cause', 'shorter normal limited exit replacing a hard kill, three' in after and 'none is assigned a feature cause.' in after, 'Retained Discopt facts, not native risk waiver')
check('Deployment remains switches off and PRs unmerged', 'Both switches stay\noff and both PRs unmerged.' in after, 'No unsupported joint OPEN assertion')

script_hash = sha(__file__)
receipt = {
    'kind': 'Independent bounded factual and scope review of frozen external assignment-flow joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/assignment_discussion_factual_review',
    'reviewed_utc': datetime.now(timezone.utc).isoformat(),
    'result': 'PASS', 'status': 'PASS',
    'payload': {'path': str(OUT / 'discussion-after.tex'), 'sha256': sha(OUT / 'discussion-after.tex')},
    'freeze': {'path': str(OUT / 'frozen-update.json'), 'sha256': sha(OUT / 'frozen-update.json')},
    'target_parent': freeze['target_parent'], 'target': freeze['discussion_target'],
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': [], 'input_hashes': inputs,
    'review_script': {'path': str(Path(__file__)), 'sha256': script_hash},
    'final_freeze_rebind': 'Discussion bytes unchanged; final freeze changes only method wording from affected/common to affected and affected-common. Existing bounded discussion findings carry.',
    'conclusion': 'PASS. Current OFF facts, empty N/A calibration, finite-zero availability distinction, own callback/fixing contract and unimplemented two-counter observation are faithfully scoped. Shared opening and retained local/source-screen paragraph are literal; both provenance hyperlinks and exact patch reversal remain.',
    'scope': 'Saved accepted canonical judgment, narrative, source assessment/peer and existing report records only. No new mathematical proof, source audit, raw-data audit, calculator recomputation, final-vector replay or solver qualification.',
    'actions': 'Wrote only this external review script and its JSON/Markdown receipts. No payload, shared-report, source, raw, tests, proof, solver, remote, default or queue actions; no new Sol gate.',
}
(OUT / 'discussion-factual-review.json').write_text(json.dumps(receipt, indent=2) + '\n')
(OUT / 'discussion-factual-review.md').write_text(
    f"PASS: {len(checks)} bounded factual/scope checks, no findings.\n\n"
    "The shared mathematical/publication opening and retained local activation/source-screen paragraph remain literal, with the latter explicitly historical. Both provenance hyperlink commands remain exact. The forward and reverse discussion patches apply in memory and recover the exact snapshots.\n\n"
    "The current native empty affected declaration keeps all feature/self/control subgroup means and ratios N/A while the full 1609-case result remains primary. Current losses, costs, 302 adverse cases, radar's missing incumbent and finite-zero bound, and the new unresolved 25k risk remain distinct. Discopt's retained result and old finite-bound corrections keep their own source/run roles.\n\n"
    "The prose preserves assignment-flow's real native callbacks followed by fresh bindings before assignment and epigraph fixings. The two-counter allocation observation is unimplemented and unmeasured; no source, timing, materiality or topic-completion credit follows. The final freeze rebind changes method terminology only; discussion bytes are unchanged. No source/raw/proof/test/calculator/solver review or replay was added.\n\n"
    f"Payload SHA256: `{sha(OUT / 'discussion-after.tex')}`.\n\n"
    f"Freeze SHA256: `{sha(OUT / 'frozen-update.json')}`.\n"
)
print(json.dumps({'result': 'PASS', 'check_count': len(checks), 'json_sha256': sha(OUT / 'discussion-factual-review.json'), 'md_sha256': sha(OUT / 'discussion-factual-review.md')}, indent=2))
