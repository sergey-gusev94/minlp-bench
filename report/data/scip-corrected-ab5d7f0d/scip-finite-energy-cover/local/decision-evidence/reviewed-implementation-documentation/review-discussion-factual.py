"""Independent saved-record factual/scope review; no source or experiment replay."""
from pathlib import Path
import datetime
import difflib
import hashlib
import json
import re

OUT = Path(__file__).resolve().parent
C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
AD = C / 'campaign-adjudication/scip-finite-energy-cover-scip-corrected-ab5d7f0d-40822562687'
J = C / 'finite-energy-cover/scip-corrected-ab5d7f0d/decision-delegated-final-40822562687-v1.json'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs = {}
checks = []


def read(p, expected=None):
    p = Path(p)
    digest = sha(p)
    if expected is not None:
        assert digest == expected, (p, digest, expected)
    inputs[str(p)] = digest
    return json.loads(p.read_text()) if p.suffix == '.json' else p.read_text()


def check(name, condition, evidence):
    checks.append({'name': name, 'passed': bool(condition), 'evidence': evidence})
    assert condition, name


frozen = read(OUT / 'frozen-update.json', '2f4c11e5175f71ec7b7d01d3608f755aa38bb0c765e14d669bf1016f80b80d48')
for p, digest in frozen['input_hashes'].items():
    check('Frozen input rehash: ' + p, sha(p) == digest, digest)
for p, digest in frozen['output_hashes'].items():
    check('Frozen output rehash: ' + p, sha(p) == digest, digest)
before = read(OUT / 'discussion-before.tex')
after = read(OUT / 'discussion-after.tex', 'fcfb0e00e11711225ceefc5bc04ec734a508a17699c1755d1ff8613753a7d04e')
forward = read(OUT / 'discussion-forward.patch')
reverse = read(OUT / 'discussion-reverse.patch')
j = read(J, '7a85addcdf6cdcc8fd00d100145311e6e953a97d5dc92142daafc28b552e0632')
accepted = read(AD / 'accepted-final-packet-v1.json', 'fc082b3743c2c4f858f32bde1ad2cf6f6414ce49f4f2bcac335de510be45ecb0')
peer = read(AD / 'review-independent-v1.json', '948afc51d425ec1260f9458117ddb6bb53d887bc581d7dba9ecfabb033058b96')
source = read(AD / 'source-assessment-v1.json', '375769ec359c1662eea2d6b05fba9e5f20ecd89da463db04e0affe5f8b7ff7ab')
source_md = read(AD / 'source-assessment-v1.md', '1951e0843c93e4b748ca739946aa9bc0bdb6fb5424f603d8469d35d5d24ffd77')
static_peer = read(AD / 'static-work-peer-v1.json', 'f79169c11cdcddd0069f91287dc0f224b39c0e93e1145eab8c098ba25b8f8a2f')
dimensions = read(AD / 'pedigree-source-dimensions-v1.json', '92ec5d2c0504e5171aefe9d52a89ab8640b06f82205b7409ad128406e56bb44d')
read(AD / 'judgment-narrative-v1.md', '9123cd43079058cb657ef0120734e0f6b1b3db6121bfc461e4ce6d932f2668fe')
discopt = read(W / 'report/results/discopt-finite-energy-cover.tex', 'b3f2bed5d59fa04c300ca1439e234434b9c244ea2137ce0eff02c9188b24942e')


def apply_unified(text, patch):
    src = text.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    result = []
    pos = 0
    i = 2
    while i < len(lines):
        h = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*\n?', lines[i])
        assert h, lines[i]
        start = int(h.group(1)) - 1
        result.extend(src[pos:start])
        pos = start
        old_count = new_count = 0
        i += 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            if line.startswith(' '):
                assert src[pos] == line[1:]
                result.append(line[1:]); pos += 1; old_count += 1; new_count += 1
            elif line.startswith('-'):
                assert src[pos] == line[1:]
                pos += 1; old_count += 1
            elif line.startswith('+'):
                result.append(line[1:]); new_count += 1
            else:
                raise AssertionError(line)
            i += 1
        assert old_count == int(h.group(2) or 1)
        assert new_count == int(h.group(4) or 1)
    result.extend(src[pos:])
    return ''.join(result)


check('Exact in-memory forward delta', apply_unified(before, forward) == after, 'No patch command, worktree mutation or source execution.')
check('Exact in-memory reverse delta', apply_unified(after, reverse) == before, 'Full original discussion is recoverable byte for byte.')
target = 'report/topics/discussion/finite-energy-cover.tex'
check('Forward patch exact unified serialization', forward == ''.join(difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True), fromfile='a/'+target, tofile='b/'+target)), 'Checked against frozen before/after strings.')
check('Reverse patch exact unified serialization', reverse == ''.join(difflib.unified_diff(after.splitlines(keepends=True), before.splitlines(keepends=True), fromfile='a/'+target, tofile='b/'+target)), 'Checked against frozen after/before strings.')
prefix = before[:before.index('Both implementations are now recommended off')]
discopt_block = before[before.index('Both implementations are now recommended off'):before.index('SCIP agrees with its mechanical OFF')]
check('Common mathematics and authority prefix literal', after.startswith(prefix), 'Original two shared paragraphs preserved byte for byte; no theorem changes.')
check('Discopt full retained paragraph literal', discopt_block in after, 'Original OFF override, two-case gains, full/common timing and mixed quality paragraph preserved byte for byte.')
check('Discopt retained measurements agree with owning result', all(s in discopt for s in ['40584616452', '1.000619', '1.001950', '0.75', 'Seven worse incumbents', '50 weaker bounds']), 'Only existing Discopt evidence is retained; no new judgment.')
check('Current source and baseline identity', j['candidate'] == accepted['candidate'] == 'ac66093de8a602f8b10c4b92c9cb5a937a3c06a2' and j['baseline'] == accepted['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf', 'Frozen prose names current ac66093d/AB5.')
check('Current run identity', j['run_id'] == accepted['run'] == 40822562687 and '40822562687' in after, 'Canonical and accepted run agree.')
check('Current accepted OFF without override', accepted['accepted_recommendation'] == 'off' and accepted['explicit_default_override'] is False and 'supports OFF, agreeing with the protocol default' in after, 'Accepted judgment; no new decision.')
check('Prior native result superseded in prose', '40590313958' not in after and '1.000163' not in after and '1.000432' not in after, 'Older native measurements are not presented as current.')
rows = j['original_cohort']['rows']
check('Exact TWO preserved', [r['instance'] for r in rows] == ['ball_mk2_10','ball_mk2_30'] and all(r['instance'] in after for r in rows), 'Original declaration, no selected new cohort.')
for row in rows:
    check('Structural target '+row['instance'], all(row[k] == val for k,val in [('base_time','0.03'),('cand_time','0.03'),('base_nodes','1.0'),('cand_nodes','0.0'),('base_objective','0.0'),('cand_objective','0.0'),('base_bound','0.0'),('cand_bound','0.0')]), 'Prose explicitly reports same rounded time and objective/bound with one-to-zero nodes.')
cm = j['original_cohort']['metrics']
check('Two timing ratios and no completion gain', cm['sgm_ratio'] == cm['both_finished_sgm_ratio'] == 1.0 and not cm['gained'] and 'no timing gain or new finish' in after, 'Structural benefit retained without speed claim.')
check('No paired-limit quality rows in TWO', cm['both_limit'] == j['paired_limit_quality']['declared_cohort']['instances'] == 0 and 'gap means are N/A' in after, 'N/A remains distinct from a measured zero quality change.')
fr = j['full_result']
check('Full finish counts', fr['finished'] == {'base':798,'cand':795} and r'798\to795' in after, 'No new completion, three losses.')
check('Full timing ratio', str(fr['sgm_ratio']) in after and fr['sgm_ratio'] == 1.0143639217964362, 'Exact saved canonical ratio; no calculator replay.')
check('Common795 timing ratio', fr['both_finished'] == 795 and str(fr['both_finished_sgm_ratio']) in after and fr['both_finished_sgm_ratio'] == 1.0397080046654208, 'Exact saved canonical ratio.')
losses = {r['instance']:r for r in j['all_actual_finish_flips']}
pedigree = losses['pedigree_ex485']
check('Pedigree clear and outside TWO', pedigree['direction']=='loss' and not pedigree['borderline'] and not pedigree['in_original_cohort'] and 'outside-TWO' in after and 'loss is clear' in after, 'Current clear loss is not relabeled borderline.')
check('Pedigree BASE scalar transcription', pedigree['csv']['base_time']=='53.43' and pedigree['csv']['base_nodes']=='1205.0' and '53.43 seconds and 1205 nodes' in after, 'Before fixed 55-second threshold.')
check('Pedigree CAND normal limit transcription', pedigree['csv']['cand_time']=='60.12' and pedigree['csv']['cand_nodes']=='1190.0' and pedigree['raw']['cand']['killed'] is False and pedigree['raw']['cand']['rc']==0 and 'ends normally at its limit after 60.12 seconds and 1190 nodes' in after, 'Saved canonical normal process; no raw replay.')
check('Pedigree incumbent and open lower bound', pedigree['csv']['cand_objective']=='-21931.57' and pedigree['csv']['cand_bound']=='-22177.7891944129' and '$-21931.57$' in after and '$-22177.7891944129$' in after, 'Minimization incumbent and bound kept distinct.')
check('Current control does not reproduce clear loss', '57.26' in json.dumps(j['completed_control1']) and '1205' in json.dumps(j['completed_control1']) and 'so it does not reproduce the loss' in after, 'Control1 closes pedigree tuple; retained clear-loss finding authoritative.')
check('Two other losses borderline and outside TWO', all(losses[n]['borderline'] and not losses[n]['in_original_cohort'] for n in ['blend480','fo8']) and 'are reproduced by current control 1' in after, 'Current control1 reproduces these two only.')
check('Old Lee history is no clear-loss waiver', 'Historical Lee losses and controls' in after and 'do not explain or waive' in after, 'No old a767/profile control substituted.')
wall = j['all_uncapped_wall_evidence']
check('Four actual costs over five seconds', len(wall['all_increases_over5s'])==4 and 'Four uncapped elapsed increases exceed five seconds' in after, 'All original costs retained in owning results, no class/cohort exemptions.')
check('No strict severe slowdown', wall['strict_severe']==[] and 'none also exceeds twice its BASE time' in after, 'Both severe predicates stated together.')
quality = j['paired_limit_quality']
check('Adverse union and outside scope', quality['adverse_union']==301 and quality['adverse_outside']==301 and quality['adverse_inside']==0 and 'All 301 adverse paired-limit cases' in after and 'are outside TWO' in after, 'Completion losses remain separate from paired limits.')
check('Adverse counts and overlap', (quality['worse_incumbents'],quality['weaker_bounds'],quality['overlap'])==(31,283,13) and '31 worse incumbents and 283 weaker bounds overlap on 13' in after, 'No summation overcount.')
check('Availability and all means', quality['paired_scalar_availability_changes']==0 and quality['full_three_mean_gaps_worse'] is True and 'Scalar availability is unchanged and all three full mean gaps worsen' in after, 'No omission of worse full quality.')
process = j['actual_current_process_evidence']
check('Initial process PASS and findings', process['initial_mechanical_result']=='PASS with empty findings' and "initial process audit is PASS with empty findings" in after, 'Prior-feature UNRESOLVED process labels not imported.')
check('Five inherited watchdog names individually reviewed', process['current_kill_counts']==[5,5] and len(process['current_kill_names'])==5 and 'five watchdog names are individually reviewed in both arms' in after, 'No harmlessness conclusion.')
check('No new kill or unmatched startup', process['current_new_kill_names']==[] and process['unmatched_retained_startup_frames']==[] and 'no new\nkill names or unmatched retained startup frames' in after, 'Current feature specific evidence.')
check('25k current normal limit', process['current25k']['cand']['rc']==0 and process['current25k']['cand']['killed'] is False and process['current25k']['cand']['status']=='time_limit' and 'Both 25k and 70k return\nnormally' in after, 'NORMAL is process return, not a successful solve.')
check('70k current normal limit', process['current70k']['cand']['rc']==0 and process['current70k']['cand']['killed'] is False and process['current70k']['cand']['status']=='time_limit', 'No other-feature risk label transferred.')
check('Six rejection frames not final certificates', process['startup_frames']==6 and 'six candidate-rejection frames match literal self lines' in after and 'not final accepted points or certificates' in after, 'Native startup rejection distinct from final accepted publication.')
check('Other-feature process evidence excluded', "Other features' new kills and\nUNRESOLVED screens are not current evidence" in after, 'Scope correction explicit.')
check('Same wrong and error identities retained', fr['counts']['base']['wrong']==fr['counts']['cand']['wrong']==4 and fr['counts']['base']['error']==fr['counts']['cand']['error']==7 and 'same four wrong flags\nand seven errors remain individually retained' in after, 'No global correctness claim.')
check('Process limitations retained', 'does not prove global correctness or make inherited process limits harmless' in after and 'their causes remain unknown' in after, 'Saved consistency remains a bounded conclusion.')
check('Source conclusion not a new audit', source['concrete_correctness_findings']==[] and source['supported_substantial_revision'] is False and 'no concrete bug or supported substantial\nrevision' in after, 'Transcription of accepted375769ec/f79169c1 only.')
check('Same-original caps exclusion scoped', 'exceeds\nthis method\'s size caps, excluding direct same-original heavy cover search' in after and 'It does not measure setup or copied-instance costs or explain the loss' in after, 'Pinned92ec inventory not proof of zero setup/copy cost.')
check('Original-counter observation scoped', 'four-ORIGINAL-counter refusal shortcut is safe but unimplemented' in after and 'no demonstrated material benefit or costly corpus trigger justifying a new\nrun' in after, 'Accepted bounded redundant-work observation; no new theorem, implementation or experiment.')
check('Both native point checks before publication', 'original and current native point checks before submission or\nfixing' in after and 'BOTH original and current native point checks BEFORE submission' in accepted['source_contract'], 'Polynomial equivalence alone does not establish native point validity.')
check('Own copied/callback scope retained', 'Plugin copies and native callbacks remain possible' in after and 'no main-only or callback-free policy is imported' in after, 'No foreign feature policy.')
check('Cooperative resources not a hard guarantee', '50\\,ms deadline and charged work budget do not bound every native call' in after, 'Current source assessment caps/budget remain unchanged.')
check('Current self and cache role retained', '40779254550' in after and 'fixed cached native\nBASE and matching two-case noise' in after and 'cached BASE counts once' in after, 'Self provides sole fixed current BASE/noise, no old native measurement substitution.')
check('Control and noise not pooled', 'Current control 1 is separate descriptive\ncontext' in after and 'replacement noise, a control-2 outcome nor a causal explanation is inferred' in after, 'No refresh/rescore/causality or second control invented.')
check('Local admission distinct from measurement', 'source censuses and constructed local cases establish admission and\nactivation separately from these server observations' in after, 'Historical local census is not a current runtime activation trace.')
check('Switch and PR state preserved', 'Both switches remain\noff and both PRs unmerged' in after, 'Accepted current source remains unmerged/default FALSE.')
check('No pooled or combined effect', 'pooled score, performance-to-activation inference or combined-feature effect' in after, 'Separate baselines/results and integration limits explicit.')
check('Accepted peer has no findings', peer['status']=='PASS' and peer['findings']==[], 'Accepted decision peer948afc51, no new decision introduced.')
check('Independent static peer accepted', static_peer['status']=='PASS within bounded static scope; no new correctness defect; one proved redundant-work observation without established material runtime benefit' and static_peer['correctness_findings']==[], 'No source code or proof replay in this review.')
check('Payload unchanged after review reads', sha(OUT/'discussion-after.tex')=='fcfb0e00e11711225ceefc5bc04ec734a508a17699c1755d1ff8613753a7d04e' and sha(OUT/'frozen-update.json')=='2f4c11e5175f71ec7b7d01d3608f755aa38bb0c765e14d669bf1016f80b80d48', 'Exact frozen payload and producer manifest remain intact.')

receipt = {
    'kind': 'Independent narrow factual and scope review of frozen external finite-energy-cover joint discussion',
    'reviewer': '/root/local_environment/matching_chapters/energy_discussion_factual_review',
    'reviewed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'PASS',
    'payload': {'path': str(OUT/'discussion-after.tex'), 'sha256': sha(OUT/'discussion-after.tex')},
    'freeze': {'path': str(OUT/'frozen-update.json'), 'sha256': sha(OUT/'frozen-update.json')},
    'candidate': j['candidate'], 'baseline': j['baseline'], 'run': j['run_id'],
    'check_count': len(checks), 'checks': checks, 'findings': [],
    'input_hashes': inputs,
    'review_script': {'path': str(Path(__file__).resolve()), 'sha256': sha(__file__)},
    'conclusion': 'Frozen discussion accurately transcribes accepted current OFF facts and own source/process scope. Shared mathematics/authority and Discopt paragraph are literal; forward and reverse patches are exact. No change requested.',
    'scope': 'Saved accepted canonical decisions, source assessments, prior report prose and frozen artifacts only. Not a source audit, new mathematical proof, fresh final-point replay, raw-data audit, calculator recomputation, experiment or Sol gate.',
    'actions': 'Only this independent external review script, JSON and prose receipt written. No shared report/source/remote/test/raw/solver actions; payload not modified.',
}
(OUT/'discussion-factual-review.json').write_text(json.dumps(receipt,indent=2)+'\n')
(OUT/'discussion-factual-review.md').write_text(
    '# Independent discussion factual and scope review\n\n'
    'PASS. The frozen finite-energy-cover discussion matches the accepted ac66093d/AB5 OFF decision for run 40822562687. '
    f'{len(checks)} checks pass with no findings.\n\n'
    'The shared mathematics and authority prefix and the full Discopt paragraph remain literal. Both in-memory patch directions reproduce the frozen files exactly. '
    'The native account keeps the TWO node savings without a timing gain; the current clear pedigree loss and non-reproducing control remain distinct from historical Lee controls. '
    'Full losses, costs and adverse quality remain charged. Current process PASS, matching watchdog identities and normally returning 25k/70k stay separate from other features\' risk labels.\n\n'
    'The saved source assessment supports no concrete bug or substantial revision. The original-size exclusion is limited to direct same-original heavy cover work, with setup/copy cost and cause unknown. '
    'The unimplemented four-ORIGINAL-counter observation is not presented as a measured benefit or reason for a new run. Both native point checks, copied plugins and possible callbacks retain this feature\'s own contract. '
    'Self, control, cached BASE and cross-solver results are not pooled.\n\n'
    'Payload SHA-256: `'+sha(OUT/'discussion-after.tex')+'`. Freeze SHA-256: `'+sha(OUT/'frozen-update.json')+'`.\n\n'
    'This is a narrow saved-record factual/transcription and scope review. No source audit, theorem reproof, raw replay, calculator, test, solve, shared-report edit or remote action was performed. '
    'The JSON receipt binds every reviewed input and each check.\n')
print(json.dumps({'status':'PASS','checks':len(checks),'payload_sha256':sha(OUT/'discussion-after.tex'),'review_json_sha256':sha(OUT/'discussion-factual-review.json'),'review_md_sha256':sha(OUT/'discussion-factual-review.md')},indent=2))
