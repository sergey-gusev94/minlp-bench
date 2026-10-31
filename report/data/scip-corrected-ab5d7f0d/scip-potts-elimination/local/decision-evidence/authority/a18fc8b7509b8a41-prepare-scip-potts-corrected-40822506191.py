"""Transcribe accepted saved AB5 Potts records into an external final report packet.

This producer does not read raw JSONL, execute a score calculator, inspect source,
classify records, run solvers/tests, or change the report worktree or remote state.
"""
from pathlib import Path
import datetime
import hashlib
import json
import math
import re
import shutil

C = Path('/home/sgusev/work/minlp-campaign')
P = C / 'potts-elimination/scip-corrected-ab5d7f0d'
R = P / 'root-metrics-40822506191'
AR = C / 'potts/scip-corrected-ab5d7f0d/decision-investigation/40822506191/author-audit'
IR = AR.parent / 'independent-reader'
J = C / 'campaign-adjudication/scip-potts-elimination-scip-corrected-ab5d7f0d-40822506191'
OUT = Path(__file__).parent / 'scip-potts-corrected-40822506191'
SAVED = OUT / 'saved-records'
PREFIX = 'data/scip-corrected-ab5d7f0d/scip-potts-elimination/local/decision-evidence/'
OUT.mkdir(parents=True, exist_ok=True)
SAVED.mkdir(exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
read = lambda p: json.loads(Path(p).read_text())

D_FILE = P / 'decision-delegated-final-40822506191-v1.json'
ACCEPTED = J / 'accepted-final-packet-v1.json'
assert sha(D_FILE) == 'a999a54bb8d552a1fd0a405a2e2edb422d305ece96b7bc15c20f9c6b5dd12c2a'
assert sha(ACCEPTED) == 'a89d018d84e2372dd4a47d034874fbc78417dce3e0aca2bce45312d6dd5c8a3c'
D = read(D_FILE)
AC = read(ACCEPTED)
M = read(R / 'root-metrics-prejudgment-v1.json')
Q = read(R / 'root-paired-limit-quality-v1.json')
A = read(AR / 'audit-data.json')
PD = read(AR / 'process-warning-disposition-v1.json')
SA = read(J / 'source-assessment-v1.json')
JR = read(J / 'review-independent-v1.json')
assert sha(J / 'review-independent-v1.json') == 'c7b5a5b5a066397082686c808706f40134977868d98b697c9a95ab5c5cbfedc4'
assert JR['status'] == 'PASS' and JR['check_count'] == 44 and not JR['findings']
assert D['accepted_recommendation'] == D['numerical_default'] == AC['accepted_recommendation'] == 'off'
assert D['explicit_default_override'] is False
assert M['recommendation'] is None  # Preserve frozen pre-judgment role.
assert A['correctness_gate'] == 'UNRESOLVED'  # Do not retarget/overwrite initial screen.
assert D['candidate'] == '09d2c421b14dce42a09ca6b8b4d18f6548b4ed83'
assert D['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert D['full'] == M['full']
assert D['prospective_cohort']['metrics'] == M['original_cohort']['metrics']
assert len(D['all_original_cohort_rows']) == 31
assert D['all_original_cohort_rows'] == D['prospective_cohort']['rows'] == M['original_cohort']['rows']
assert len(Q['all_rows']) == 800 and len(Q['all_adverse_rows']) == 307
assert len(Q['all_worse_incumbents']) == 31 and len(Q['all_weaker_bounds']) == 290
assert not Q['incumbent_appearances'] and not Q['incumbent_disappearances'] and not Q['finite_bound_disappearances']
assert len(D['finished_flips']) == 2 and not D['full']['gained']
assert len(D['uncapped_wall_costs']['all_increases_over5s']) == 5 and not D['uncapped_wall_costs']['strict_severe']

# Hash-bound inputs are verified as bytes only; raw records and source are not replayed.
input_hashes = dict(D['audit_input_hashes'])
input_hashes.update(SA['input_hashes'])
input_hashes[str(D_FILE)] = sha(D_FILE)
input_hashes[str(ACCEPTED)] = sha(ACCEPTED)
input_hashes[str(J / 'review-independent-v1.json')] = sha(J / 'review-independent-v1.json')
input_hashes[str(J / 'judgment-narrative-v1.md')] = sha(J / 'judgment-narrative-v1.md')
assert input_hashes[str(J / 'judgment-narrative-v1.md')] == '4904931a415e3f3fe0ed1083297eb674c48e5b48f946b63be9676fb63357add5'
for p, expected in input_hashes.items():
    assert sha(p) == expected, (p, expected, sha(p))

# Portable source records needed to regenerate every preferred table without W.
# Original raw JSONL and source bodies stay in their existing custody; hashes bind them.
copy_paths = {
    'accepted-final-packet-v1.json': ACCEPTED,
    'decision-delegated-final-40822506191-v1.json': D_FILE,
    'judgment-narrative-v1.md': J / 'judgment-narrative-v1.md',
    'review-independent-v1.json': J / 'review-independent-v1.json',
    'source-assessment-v1.json': J / 'source-assessment-v1.json',
    'source-assessment-v1.md': J / 'source-assessment-v1.md',
    'root-metrics-prejudgment-v1.json': R / 'root-metrics-prejudgment-v1.json',
    'root-paired-limit-quality-v1.json': R / 'root-paired-limit-quality-v1.json',
    'root-data-audit-receipt-v1.json': R / 'root-data-audit-receipt-v1.json',
    'root-metrics-note-v1.md': R / 'root-metrics-note-v1.md',
    'root-adverse-quality-v1.md': R / 'root-adverse-quality-v1.md',
    'root-evidence-index-v1.json': R / 'root-evidence-index-v1.json',
    'initial-author-audit-data.json': AR / 'audit-data.json',
    'author-data-audit-receipt-v1.json': AR / 'data-audit-receipt-v1.json',
    'author-process-warning-disposition-v1.json': AR / 'process-warning-disposition-v1.json',
    'independent-new-process-frame-review.json': IR / 'new-process-frame-review.json',
    'independent-data-receipt-v1.json': IR / 'data-receipt-v1.json',
    'independent-data-receipt-v2.json': IR / 'data-receipt-v2.json',
    'independent-receipt-role-addendum-v1.json': AR / 'independent-receipt-role-addendum-v1.json',
    'actual-input-config-v1.json': R / 'actual-input-config-v1.json',
    'actual-self-freeze-receipt.json': C / 'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',
    'report-ledger-actual-frozen-ack.json': C / 'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',
}
for i, record in enumerate(D['source_qualification']['whole_reviews'], 1):
    copy_paths[f'whole-review-{i}-receipt.json'] = Path(record['path'])
for key in ['author_qualification', 'factual_reader', 'frozen_body', 'publication_manifest']:
    rec = D['source_qualification'][key]
    copy_paths['source-' + key.replace('_', '-') + Path(rec['path']).suffix] = Path(rec['path'])
for name, p in copy_paths.items():
    assert str(p) in input_hashes and sha(p) == input_hashes[str(p)]
    shutil.copyfile(p, SAVED / name)
    assert sha(SAVED / name) == sha(p)

# Formatting only; official scores and classifications copy saved authority.
def fmt(v, n=10):
    if v is None or v == '':
        return '---'
    f = float(v)
    if math.isinf(f):
        return r'$-\infty$' if f < 0 else r'$\infty$'
    return format(f, f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, cols, heads, rows, group=None):
    h = (group + r' \\' + '\n' if group else '') + heads + r' \\' + '\n'
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + cols + '}\n' + r'\caption{' + caption
            + r'}\label{tab:scip-potts-ab5-408225-' + label + r'}\\' + '\n\\toprule\n'
            + h + '\\midrule\n\\endfirsthead\n\\toprule\n' + h
            + '\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

full = D['full']
cohort = D['prospective_cohort']['metrics']
noise = D['current_AB5_self_noise']
control = D['completed_control1_context']
views = [('Feature full', full), ('Feature original 31', cohort),
         ('AB5 self full', noise['full']), ('AB5 self same 31', noise['original_cohort']),
         ('Control1 full', control['full']), ('Control1 same 31', control['current_original_cohort_metrics'])]
(OUT / 'summary.tex').write_text(table(
    'Official rounded-CSV feature, accepted AB5 self and descriptive control1 scores. Original 31 is fixed. The shared cached BASE counts once; these overlapping views are not independent repetitions. Accepted recommendation: OFF, without an override.',
    'summary', r'@{}p{0.23\textwidth}rlrrrr@{}',
    'View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
    [[name, str(x['instances']), str(x['finished']['base']) + r'$\to$' + str(x['finished']['cand']),
      fmt(x['sgm']['base'], 12), fmt(x['sgm']['cand'], 12), fmt(x['sgm_ratio'], 13),
      fmt(x['both_finished_sgm_ratio'], 13)] for name, x in views]))
cohortrows = D['all_original_cohort_rows']
(OUT / 'cohort.tex').write_text(table(
    'All 31 unchanged prospective cases, once. Recorded CSV times and gaps remain separate from uncapped wall costs. Six already-solved cases reach zero nodes; no new case finishes. Refusals and unchanged or adverse observations remain. This declaration is not an activation list. A dash denotes an absent recorded gap, not zero.',
    'cohort', r'@{}p{0.25\textwidth}llrrrrrr@{}',
    'Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',
    [[path(r['instance']), r['base_class'], r['cand_class'], r['base_time'], r['cand_time'],
      fmt(r['base_gap'], 6), fmt(r['cand_gap'], 6), fmt(r['base_nodes']), fmt(r['cand_nodes'])] for r in cohortrows],
    r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Time (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}'))
lossrows = []
for r in D['finished_flips']:
    assert r['direction'] == 'loss' and r['borderline'] and not r['in_original_cohort']
    for arm, label in [('base', 'BASE'), ('cand', 'CAND')]:
        x = r['raw'][arm]
        ref = r['reference']
        lossrows.append([path(r['instance']) + ' (' + ref['objsense'] + ')' if arm == 'base' else '',
                         label + '/' + path(x['status']), fmt(x['wall'], 12), fmt(x['nodes']),
                         fmt(x['objective']), fmt(x['bound']), fmt(ref['primalbound']) if arm == 'base' else ''])
(OUT / 'losses.tex').write_text(table(
    'Both actual proof losses, outside the original 31. Both BASE finishes exceed 55 seconds and are borderline under the fixed protocol. Actual losses, changed nodes and open CAND bounds remain. Equal incumbents and the descriptive control do not erase a loss or identify its runtime cause.',
    'losses', r'@{}p{0.18\textwidth}p{0.18\textwidth}rrrrr@{}',
    'Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal', lossrows))

entries = []
for kind, key, value, gap in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'),
                              ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for r in Q[key]:
        canonical = Q['all_rows'][r['instance']]
        assert canonical['sense'] == r['sense']
        entries.append({'instance': r['instance'], 'in_original31': r['in_original_cohort'],
                        'sense': canonical['sense'], 'kind': kind, 'reference_primal': r['reference_primal'],
                        'reference_dual': r['reference_dual'], 'has_reference': r['has_reference'],
                        'base_value': r['raw']['base'][value], 'cand_value': r['raw']['cand'][value],
                        'base_reference_gap': r[gap]['base'], 'cand_reference_gap': r[gap]['cand'],
                        'saved_source_row': r})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
overlap = sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']})
assert len(entries) == 321 and len({r['instance'] for r in entries}) == 307 and len(overlap) == 14
assert sum(bool(r['in_original_cohort']) for r in Q['all_adverse_rows']) == 4
(OUT / 'quality.tex').write_text(table(
    'All 321 adverse directions across 307 paired-limit cases: 31 worse incumbents and 290 weaker bounds, with 14 overlapping names; four cases are inside 31 and 303 outside. Objective sense copies canonical rows, including cases without references. Reference is feasible primal; exact analysis retains both references, process fields and every canonical quality row. No mean removes these individual deficits.',
    'quality', r'@{}p{0.21\textwidth}cclrrrrr@{}',
    'Instance & In 31 & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
    [[path(r['instance']), 'yes' if r['in_original31'] else 'no', r['sense'], r['kind'],
      fmt(r['reference_primal']), fmt(r['base_value']), fmt(r['cand_value']),
      fmt(r['base_reference_gap'], 6), fmt(r['cand_reference_gap'], 6)] for r in entries]))
qrows = []
for name, q in [('Full', Q['summary']), ('Inside 31', Q['declared_cohort']), ('Outside 31', Q['outside_cohort'])]:
    for field, b, c in [('Paired limits', q['instances'], q['instances']),
                        ('Known references', q['with_reference'], q['with_reference']),
                        ('Incumbents', *q['incumbents']), ('Mean final gap', *q['final_gap']),
                        ('Mean primal gap', *q['primal_gap']), ('Mean dual gap', *q['dual_gap'])]:
        qrows.append([name, field, fmt(b, 12), fmt(c, 12)])
(OUT / 'quality-summary.tex').write_text(table(
    'Saved paired-limit summaries. All three mean gaps worsen in the full set and original-cohort limits; outside-cohort means also worsen. Availability is unchanged. These views share observations and are not independent samples.',
    'quality-summary', r'@{}lp{0.34\textwidth}rr@{}', 'Scope & Quantity & BASE & CAND', qrows))

wrongrows, errorrows = [], []
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
    ref = r['reference']
    target = wrongrows if r['base']['class'] == 'wrong' else errorrows
    for arm, label in [('frozen_AB5_self_BASE', 'Self BASE'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = r[arm]
        target.append([path(r['instance']) if arm == 'frozen_AB5_self_BASE' else '', label,
                       fmt(x['objective']), fmt(x['bound']), fmt(x['nodes']), fmt(x['rc']),
                       fmt(ref['primalbound']) if arm == 'frozen_AB5_self_BASE' else '',
                       fmt(ref['dualbound']) if arm == 'frozen_AB5_self_BASE' else ''])
assert len(wrongrows) == 12 and len(errorrows) == 21
for name, rows, caption in [
    ('wrong-canaries', wrongrows, 'All four inherited wrong flags in frozen AB5 self BASE and both current arms. Each is minimization, optimal, nonkilled, return zero and incumbent equal to bound. Saved nonclock tuples match individually. Reference/tolerance flags remain; no fresh final original-point reconstruction is claimed.'),
    ('error-canaries', errorrows, 'All seven inherited errors, individually matched to accepted self. Each is minimization, nonkilled and lacks final parsed status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 with retained scalars. A dash is missing data, not a successful solve.')]:
    (OUT / (name + '.tex')).write_text(table(caption, name, r'@{}p{0.23\textwidth}lrrrrrr@{}',
        'Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual', rows))
warningframes = PD['retained_startup_frames']
assert len(warningframes) == 7
(OUT / 'warnings.tex').write_text(table(
    "All seven retained startup frames. Six match literal accepted-self lines; the newly retained 25k frame has a separate disposition. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. These reject initial candidates before presolving, not final points or certificates. Unavailable normal full stdout prevents a first-ever-warning claim.",
    'warnings', r'@{}p{0.25\textwidth}crp{0.36\textwidth}l@{}',
    'Instance & Arm & Raw line & Literal violation & Matching self arm(s)',
    [[path(r['instance']), r['arm'].upper(), str(r['raw_line']), r['literal_lines'][0],
      '/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in warningframes]))

costs = D['uncapped_wall_costs']['all_increases_over5s']
(OUT / 'actual-cost.tex').write_text(table(
    'All five actual uncapped wall increases above five seconds, all outside 31. No pair meets both strict conditions of more than twice BASE time and more than five additional seconds. Real elapsed costs remain despite ratios below two. Causes and marginal Potts costs are unknown.',
    'actual-cost', r'@{}p{0.28\textwidth}llrrrr@{}',
    'Instance & BASE class & CAND class & BASE (s) & CAND (s) & Extra (s) & Ratio',
    [[path(r['instance']), r['base_class'], r['cand_class'], fmt(r['base_wall'], 12),
      fmt(r['cand_wall'], 12), fmt(r['increase_seconds'], 12), fmt(r['ratio'], 12)] for r in costs]))
costscalars = []
for r in costs:
    for arm, label in [('base', 'BASE'), ('cand', 'CAND')]:
        x = r['raw'][arm]
        costscalars.append([path(r['instance']) if arm == 'base' else '', label + '/' + path(x['status']),
                            fmt(x['nodes']), fmt(x['objective']), fmt(x['bound']), fmt(x['solver_time'])])
(OUT / 'actual-cost-values.tex').write_text(table(
    'Status, nodes, scalars and native solver times for every above-five-second cost. Optimal scalar/node tuples match for the two finished cases, but that does not identify elapsed-time cause. Three limits retain their missing or weak scalars.',
    'actual-cost-values', r'@{}p{0.29\textwidth}p{0.2\textwidth}rrrr@{}',
    'Instance & Arm/status & Nodes & Incumbent & Bound & Solver time (s)', costscalars))

def fieldval(x, key):
    if key == 'status':
        return path(x[key]) if x[key] else '---'
    if key == 'killed':
        return str(x[key]).lower()
    return fmt(x[key], 13)
fields = [('Wall (s)', 'wall'), ('Native status', 'status'), ('Return code', 'rc'), ('Killed', 'killed'),
          ('Nodes', 'nodes'), ('Incumbent', 'objective'), ('Bound', 'bound'), ('Solver time (s)', 'solver_time')]
current = PD['current']
self25 = PD['accepted_self_both_arms']
(OUT / 'new-process.tex').write_text(table(
    r'New watchdog identity on acopf\_caseactivsg25k\_qcqp, absent from both accepted self kill sets. Current BASE is exact reused self BASE. Extra $1.962096711155$ seconds is below the wall gate; loss of normal return and final parsed status/nodes remains adverse. Missing scalars do not waive process risk.',
    'new-process', r'@{}p{0.27\textwidth}rrrr@{}',
    'Field & Self BASE & Self CAND & Current BASE & Potts CAND',
    [[label, *[fieldval(x, key) for x in [self25['base'], self25['cand'], current['base'], current['cand']]]]
     for label, key in fields]))
processrows = []
for arm in ['base', 'cand']:
    for x in A['process_counts'][arm]:
        processrows.append([arm.upper(), str(x['rc']), str(x['killed']).lower(), str(x['count'])])
(OUT / 'process-counts.tex').write_text(table(
    'All saved process counts. Kills remain limited observations under the recorded classifier, separate from the seven error flags. The added candidate 25k kill is not accepted as an inherited self kill.',
    'process-counts', r'@{}lrrr@{}', 'Arm & Return code & Killed & Count', processrows))
killrows = []
for r in A['all_kill_case_frames_including_recovered_BASE']:
    for arm, label in [('frozen_AB5_self_BASE', 'Self BASE'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = r[arm]
        killrows.append([path(r['instance']) if arm == 'frozen_AB5_self_BASE' else '', label,
                         fieldval(x, 'status'), fmt(x['wall'], 11), fmt(x['rc']), fieldval(x, 'killed'), fmt(x['nodes'])])
(OUT / 'process-cases.tex').write_text(table(
    'Every current kill or recovered-self-BASE process identity, individually. Normal return on a different model does not offset the new 25k kill or establish a unique runtime cause. Exact saved frames retain scalars and diagnostics.',
    'process-cases', r'@{}p{0.29\textwidth}llrrrr@{}',
    'Instance & Observation & Status & Wall (s) & Return & Killed & Nodes', killrows))

source_rows = [
    ['Whole source/math review 1', path('ad437314'), 'Exact 09d2/AB5 PASS'],
    ['Whole source/math review 2', path('bbcc6720'), 'Exact 09d2/AB5 PASS'],
    ['Author qualification', path('f556be4d'), 'Exact source and local qualification'],
    ['Factual publication reader', path('105572fe'), 'Completed exact-head role'],
    ['Bounded source assessment', path('9584dba0'), 'No concrete defect or supported substantial revision'],
    ['Independent narrow judgment/static-fact review', path('c7b5a5b5'), '44 saved-evidence checks; no new source proof'],
]
(OUT / 'source-authority.tex').write_text(table(
    'Distinct accepted source and final-judgment authorities. Earlier preparation fields remain historical; exact-head PASS receipts supply completed source roles. The bounded assessment and independent static-fact check do not replace whole source reviews or prove global bug freedom.',
    'source-authority', r'@{}p{0.37\textwidth}lp{0.4\textwidth}@{}', 'Role & SHA-256 prefix & Scope', source_rows))

results = r'''\subsection{Current corrected-source Potts recommendation}

\textbf{Recommend OFF, agreeing with the protocol default; no override.}
Canonical judgment \texttt{a999a54b}, accepted packet \texttt{a89d018d},
independent 44-check review \texttt{c7b5a5b5} and narrative
\texttt{4904931a} bind this advice to run \texttt{40822506191}.
There is no gained finish: full verified solves fall $798\to796$.
The full shifted-time ratio $1.0138153829222047$ exceeds the required
$1.01$ guard, and the actual finish change is negative. The original
31-case ratio below $0.98$ does not override either condition.
Both outside-cohort borderline proof losses, five elapsed costs, new
watchdog risk and all 307 adverse quality cases remain explicit.
This is a performance recommendation about the measured revision,
not a mathematical rejection or a claim that the method has no benefit.
PR 4 remains open and unmerged; its branch switch remains FALSE.

Candidate \path{09d2c421b14dce42a09ca6b8b4d18f6548b4ed83} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}. The only CAND
option is \path{presolving/pottselimination/enabled=TRUE}; BASE options
are empty. Harness \path{255831890a6a446257916e8f9e2df039976a9456}
uses all 1609 cases, 60 seconds, 24 workers, automatic placement and
16000\,MB, with recipe \path{ec76801e5129}. CPU null requests automatic
placement; it does not establish observed affinity, isolation or occupancy.
The recorded window \path{2026-10-29T02:58:17.425600} to
\path{2026-10-29T03:36:31.918449} retains naive metadata strings,
without an inferred timezone or overlap cause.

No fresh BASE is measured. Accepted AB5 self \texttt{40779254550}
supplies the single cached actual BASE and the matching current-source
noise observations. All 1609 raw BASE objects and lines and all 16090
BASE/reference CSV fields match that accepted own BASE. The recorded
reuse time is \path{2026-10-28T20:51:00.895387}. Actual profile/identity
\texttt{14a0fd73}, freeze \texttt{aefbdd9f}, annotated tag object
\texttt{b0175d15} and ledger-row-44 acknowledgement \texttt{cf7d1adb}
have distinct roles. Historical a767 measurements and advice, rejected
820 source history and old self/control records remain unchanged;
they supply no current-source or noise credit.

\subsection{Full results, unchanged original 31 and matching self}

The exact original graphpart declaration remains 31 names under hash
\texttt{b1acc2a3}. It includes refusals, unchanged cases and adverse
observations; it is not a runtime-activation list or an outcome-selected
positive cohort. All 1609 cases remain primary.

\input{INCLUDE_PREFIXsummary}

Full verified solves change $798\to796$, limits $800\to802$, with
four wrong flags, seven errors and no unverified result in either arm.
There are no gains and two actual borderline losses, both outside 31.
Full shifted time worsens $13.0399475042\to13.2200993723$ seconds,
ratio $1.0138153829222047$; common-796 time worsens
$2.1318369436\to2.2134297975$, ratio $1.0382734965731544$.
The original 31 retain 27 solved and four limited cases. Their shifted
time is $2.8916376092\to2.8234369330$, ratio $0.976414514753292$;
common-27 time is $1.5886068968\to1.5365889331$, ratio
$0.9672556100334326$. Outside 31, solves fall $771\to769$,
with full/common ratios $1.0144399193457831$/$1.0405840527278296$.

Official scores use rounded CSV times for finished results, 60 seconds
for unfinished results and a one-second shift removed before ratios.
Precise-wall auxiliary arithmetic remains separate. Matching AB5 self
on the same 31 has ratios $1.0016182358891703$ and
$1.0022497774430126$; full-self ratios $1.0002244773630575$ and
$1.000615502819398$ do not replace that cohort reference. These are
observed comparisons, not independent repetitions, a variation
distribution, confidence interval or unique-cause estimate.

\input{INCLUDE_PREFIXcohort}

Six already-solved cases change positive node totals to zero:
\path{graphpart_2g-0044-1601}, \path{graphpart_2g-0055-0062},
\path{graphpart_2pm-0044-0044}, \path{graphpart_2pm-0055-0055},
\path{graphpart_3g-0234-0234} and \path{graphpart_3pm-0234-0234}.
Their rounded total time falls $1.76\to0.18$ seconds, saving $1.58$
seconds; unchanged-source control1 totals $1.93$ seconds on those same
six. Each CAND time is $0.03$ seconds. These scoped node/time observations
are retained without calling them new completions, a replacement cohort,
complete presolver/copy telemetry or a timing-cause proof.

\subsection{Both actual proof losses and descriptive control1}

\input{INCLUDE_PREFIXlosses}

\path{blend480}, maximization, changes from optimal at
$58.99145361990668$ seconds and 7357 nodes to limited at
$60.0620864611119$ seconds and 6696 nodes. Its incumbent remains
$9.2266004024255$; the CAND upper bound is $9.67339233812196$,
against feasible reference $9.2266$. \path{fo8}, minimization,
changes from optimal at $58.48289264505729$ seconds and 65082 nodes
to limited at $60.101780699100345$ seconds and 59754 nodes.
Its incumbent remains $22.3818959431557$, with CAND lower bound
$19.7088427321875$ and feasible reference $22.38189652$.
Both BASE proofs finish after 55 seconds and are borderline under the
fixed protocol. This classification preserves the actual lost proofs,
open bounds and changed node progress. Individual runtime causes and
marginal Potts cost remain unknown.

Completed unchanged-source AB5 control1 \texttt{40817702688} also loses
these two proofs, with full/common ratios
$1.0137072547810155$/$1.0379713986314822$. Its original-31 ratios
are $1.0471111280154732$/$1.0656592992221701$. This is descriptive
context only: it does not identify a cause, prove zero feature overhead,
measure marginal Potts cost, delete either feature loss or waive a risk.
Cached BASE counts once; control1 adds one fresh baseline CAND.
It replaces neither frozen BASE nor matching self noise. No control2
outcome is used or assumed, and no earlier advice is rescored.

\subsection{Five actual elapsed costs and the new watchdog}

The all-class saved scan finds no pair satisfying both strict conditions
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
The five real above-five-second costs remain:

\input{INCLUDE_PREFIXactual-cost}
\input{INCLUDE_PREFIXactual-cost-values}

These observations do not identify recognition time, table work, copy
work, LP trajectories or marginal Potts overhead. Equal scalar/node
records on the finished cases do not make their actual elapsed costs
zero. The unfinished overruns remain measured wall observations even
though official shifted-time scores charge unfinished cases 60 seconds.

\input{INCLUDE_PREFIXnew-process}
\input{INCLUDE_PREFIXprocess-counts}
\input{INCLUDE_PREFIXprocess-cases}

\path{acopf_caseactivsg25k_qcqp} changes from a normal limited BASE
at $118.15945666702464$ seconds to CAND SIGKILL at
$120.12155337817967$ seconds, return $-9$, with no final parsed status,
incumbent, bound or nodes. The additional $1.9620967111550272$ seconds
is below the elapsed gate; the new process identity and lost final
status/nodes remain separate adverse risks. It is absent from both
accepted self kill sets. Recovery or normal return on a different case
provides no offset, and previous aliases/control occurrences supply no
known-kill waiver or unique-cause diagnosis.

The retained linear violation $0.0361582299280353$ rejects a startup
candidate before presolving and symmetry. It is not a published final
point, accepted incumbent or infeasibility certificate. The recorded
watchdog rule $1.5\times60+30=120$ seconds is consistent with the kill,
limited classification and missing final fields; that consistency does
not establish harmlessness or source inactivity. Full normal self stdout
is unavailable, so newly retained is not a first-ever-warning claim.

\input{INCLUDE_PREFIXwarnings}

Initial mechanical author screen \texttt{46760304} remains
\texttt{UNRESOLVED}, unchanged. Separate author disposition
\texttt{174c7049} and independent frame review \texttt{760dc936}
resolve recorded consistency only. Complete author DATA
\texttt{7c28011c}, independent final v2 \texttt{7f291aec} and packaging-role
addendum \texttt{504b8f4d} retain distinct roles. The earlier independent
v1 and frozen ROOT numerical/pre-judgment records are preserved, not
retargeted to v2. Numerical receipt \texttt{e65ba1d2} is not a new full
raw audit. Acceptance of saved class/reference/parser/process consistency
neither waives the new kill nor proves global bug freedom, fresh original
final-point feasibility or a release of source qualifications.

\subsection{Inherited correctness and every adverse quality case}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

The four wrong flags and seven errors retain individually matched
nonclock scalar/process tuples and error signatures against accepted
AB5 self. Unsupported readers, reference/tolerance differences, numerical
LP failures and documented API limitations remain explicit. No new
wrong/error flag is established. Startup warning frames, rejected points,
watchdog processes and final scalar classifications have separate roles.

There are 800 paired limits with 757 known references. Incumbent counts
remain $633\to633$: zero better, 31 worse, 602 same and 167 missing.
Bounds have zero stronger, 290 weaker, 450 same and 60 missing.
There are no parsed incumbent appearances/disappearances or finite-bound
disappearances. This availability does not remove worse finite values
or the separate watchdog loss of final status/nodes.

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}

All 307 adverse cases remain, containing 321 directions: 31 incumbent
and 290 bound deficits, with 14 overlapping names. Four cases are inside
the original 31 and 303 outside. All three mean gaps worsen in the full,
inside and outside paired-limit views. Objective sense is copied from
canonical rows, including MAX models without usable references; a
missing reference never silently becomes MIN. Individual scalar/reference
context remains in exact analysis, without a causal credit or blame claim.

\subsection{Accepted source authority and bounded assessment}

\input{INCLUDE_PREFIXsource-authority}

The accepted signed Potts gauge, complete labeled elimination and
label-permutation quotient remain mathematically justified. Complete
traceback, exact polynomial replay, carrier-domain checks and native
original/current point checks protect carrier-bound publication.
No individual Boolean fixing or incomplete-table bound is asserted.
The current source contracts and earlier source-specific history remain
unchanged by this performance recommendation.

Bounded assessment \texttt{9584dba0} read the exact 438-line producer
and both 180/224-line kernels, owning copy/publication paths, documentation
and current reviews. The independent 44-check review confirms the saved
static facts within its stated scope; it is not a new whole source proof.
No concrete implementation or mathematical-publication defect or
supported substantial speed revision was found.

Enabled entry rejects current variables outside 5--1025, current
constraints outside 3--129 and unsupported ownership/native stores before
capture. The saved large 25k main states exceed these caps; they do not
support a heavy main-source capture explanation for that watchdog.
They are not complete callback/copy traces. Ordinary copied instances
can include the plugin under its own guards; no Boolean/grid main-only
policy is imported, and no global absence or zero-overhead claim follows.

Capture and syntax guards bound supported work. Deterministic min-fill
chooses an order without a minimum-width guarantee. The 16384-state,
262144 charged-entry and two-million counted-work limits cause refusal
rather than publication of an incomplete minimum. Capture has a
cooperative 200\,ms allowance with periodic checks and final checks before
publication; kernel loops charge work without polling the wall clock
at every operation. These are bounded cooperative limits, not hard
preemption or measured marginal cost. Available records lack complete
recognition, refusal, table-size and copy traces.

There is no trace-supported source, elimination-order, table-cap,
copy-policy, polling, tolerance or additional-experiment change requested.
Keep this valid revision switched off and unmerged. Preserve its small
benefits, both actual proof losses, real elapsed/process risks and broad
quality deficits with unknown individual causes. This external report
packet adds no source, run, queue, PDF, prose or operator gate, changes no
BASE/cache/freeze/noise role, and makes no combined-feature claim.
'''.replace('INCLUDE_PREFIX', PREFIX)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External final accepted AB5 Potts report transcription; saved authority, no new performance adjudication',
    'run_id': 40822506191, 'source_epoch': D['source_epoch'],
    'accepted_recommendation': 'off', 'numerical_default': 'off', 'explicit_default_override': False,
    'accepted_judgment': {'path': str(D_FILE), 'sha256': sha(D_FILE), 'record': D},
    'accepted_packet': {'path': str(ACCEPTED), 'sha256': sha(ACCEPTED)},
    'independent_final_judgment_review': {'path': str(J / 'review-independent-v1.json'), 'sha256': sha(J / 'review-independent-v1.json'), 'check_count': 44},
    'source_and_profile': M['actual_run_metadata'], 'actual_BASE_identity': M['actual_BASE_identity'],
    'full': full, 'original31_cohort': D['prospective_cohort'], 'all31_original_cohort_rows': cohortrows,
    'no_gained_finishes': [], 'both2_actual_borderline_losses': D['finished_flips'],
    'six_small_already_solved_observations': D['positive_observations'],
    'current_AB5_self_noise': noise, 'descriptive_completed_control1': control,
    'used_runs': D['used_runs'], 'used_run_roles': D['used_run_roles'],
    'paired_quality_summary': Q['summary'], 'inside31_quality': Q['declared_cohort'], 'outside31_quality': Q['outside_cohort'],
    'all321_adverse_directional_entries': entries, 'all307_adverse_rows': Q['all_adverse_rows'],
    'all307_adverse_names': sorted({r['instance'] for r in entries}), 'overlap_names': overlap,
    'all800_canonical_quality_rows': Q['all_rows'], 'incumbent_appearances': Q['incumbent_appearances'],
    'incumbent_disappearances': Q['incumbent_disappearances'], 'finite_bound_disappearances': Q['finite_bound_disappearances'],
    'all11_failure_canaries': A['known_AB5_wrong_error_frames_both_current_arms'],
    'all7_startup_warning_frames': warningframes,
    'all_process_counts': A['process_counts'], 'all_process_case_frames': A['all_kill_case_frames_including_recovered_BASE'],
    'all_uncapped_wall_costs': D['uncapped_wall_costs'],
    'initial_mechanical_screen': {'path': str(AR / 'audit-data.json'), 'sha256': sha(AR / 'audit-data.json'), 'status': 'UNRESOLVED', 'preserved_unchanged': True},
    'separate_process_disposition': PD, 'final_data_acceptance_roles': D['data_acceptance'],
    'source_qualification': D['source_qualification'], 'bounded_source_assessment': SA,
    'precision_roles': D['precision_roles'], 'scope_limits': D['limits'],
    'generation_limits': 'Only saved-record transcriptions, hash verification and TeX formatting. No raw classification, calculator/source/math/test/solver replay, shared report edit or remote/state action.'
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
(OUT / 'adverse-names.txt').write_text('\n'.join(analysis['all307_adverse_names']) + '\n')
(OUT / 'original31.txt').write_text('\n'.join(r['instance'] for r in cohortrows) + '\n')

tex_issues = []
for f in OUT.glob('*.tex'):
    for line_no, line in enumerate(f.read_text().splitlines(), 1):
        clean = re.sub(r'\\(?:path|texttt|label|ref|setlength|input)\{[^}]*\}|\$[^$]*\$', '', line)
        if re.search(r'(?<!\\)_', clean):
            tex_issues.append((f.name, line_no, 'unescaped underscore'))
assert not tex_issues, tex_issues

checks = {
    'full': 1609, 'original_cohort': 31, 'full_finished': [798, 796], 'cohort_finished': [27, 27],
    'new_finishes': 0, 'raw_losses': 2, 'both_losses_borderline': True, 'both_losses_outside31': True,
    'six_already_solved_positive_to_zero_node_cases': 6, 'six_rounded_seconds': [1.76, 0.18], 'six_control1_seconds': 1.93,
    'wrong_each': 4, 'errors_each': 7, 'failure_canary_names': 11, 'failure_observation_rows': 33,
    'warning_frames': 7, 'historically_matched_startup_frames': 6, 'new_startup_frames': 1,
    'new_watchdog_name': 'acopf_caseactivsg25k_qcqp', 'not_accepted_self_kill_waiver': True,
    'actual_over5_costs': 5, 'strict_severe': 0, 'paired_limits': 800, 'known_refs': 757,
    'worse_incumbents': 31, 'weaker_bounds': 290, 'directional_entries': 321,
    'distinct_adverse_cases': 307, 'adverse_overlap': 14, 'inside_adverse': 4, 'outside_adverse': 303,
    'all_three_full_and_cohort_gap_means_worsen': True, 'paired_scalar_availability_changes': 0,
    'initial_UNRESOLVED_unchanged': True, 'final_v2_and_role_addendum_distinct': True,
    'frozen_ROOT_v1_not_retargeted': True,
}
input_hashes[str(Path(__file__))] = sha(__file__)
(OUT / 'input-manifest.json').write_text(json.dumps({
    'scope': 'Exact saved input bytes; originals remain authoritative and unchanged. Raw/source bodies are hashed only, not replayed.',
    'input_hash_manifest': input_hashes,
    'portable_saved_records': {name: {'original_path': str(p), 'sha256': sha(p), 'saved_path': 'saved-records/' + name} for name, p in copy_paths.items()},
}, indent=2) + '\n')
preferred = [p.name for p in sorted(OUT.glob('*.tex'))] + ['analysis.json', 'adverse-names.txt', 'original31.txt', 'input-manifest.json']
output_hashes = {name: sha(OUT / name) for name in preferred}
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External final accepted OFF packet; independent saved/printed peer review pending',
    'run_id': 40822506191, 'feature': 'potts-elimination', 'solver': 'scip',
    'accepted_recommendation': 'off', 'numerical_default': 'off', 'explicit_default_override': False,
    'accepted_judgment': {'path': str(D_FILE), 'sha256': sha(D_FILE)},
    'accepted_packet': {'path': str(ACCEPTED), 'sha256': sha(ACCEPTED)},
    'independent_final_judgment_review': {'path': str(J / 'review-independent-v1.json'), 'sha256': sha(J / 'review-independent-v1.json'), 'checks': 44},
    'input_hash_manifest': input_hashes, 'output_hash_manifest': output_hashes,
    'portable_saved_record_hashes': {name: sha(SAVED / name) for name in copy_paths},
    'integration_include_prefix': PREFIX, 'preferred_outputs': preferred,
    'coverage_checks': checks, 'used_runs': D['used_runs'], 'used_run_roles': D['used_run_roles'],
    'source_authority': D['source_qualification'], 'bounded_source_assessment': D['source_opportunity_assessment'],
    'data_acceptance_roles': D['data_acceptance'],
    'initial_mechanical_screen_preserved': analysis['initial_mechanical_screen'],
    'objective_sense_authority': 'Canonical Q all_rows, never inferred from reference availability. mpbp_19/mpbp_31 remain MAX.',
    'precision_roles': D['precision_roles'],
    'TeX_preflight': {'bare_underscore_issues': tex_issues, 'repeated_group_headers': True, 'build_performed': False},
    'peer_review': {'status': 'pending'}, 'findings': [],
    'excluded_actions': ['Raw3218 reclassification', 'Calculator/source/math/tests replay', 'Solver/experiment/census run',
                         'Shared report/source edit', 'Remote/PR/queue/freeze/cache/default/merge mutation', 'Old advice rescore'],
    'no_new_source_run_queue_operator_PDF_gate': True,
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Final corrected AB5 Potts report packet

Accepted recommendation **OFF**, agreeing with the protocol default; no override. Canonical judgment a999a54b, accepted packet a89d018d, independent 44-check review c7b5a5b5 and narrative 4904931a bind exact 09d2/AB5/run 40822506191. PR 4 remains open/unmerged and switch FALSE. Old source-specific history is unchanged.

| Record | Scope retained |
|---|---|
| Full | 798→796 finishes, no gain, both outside-31 borderline blend480/fo8 losses; full/common ratios 1.0138153829222047/1.0382734965731544 |
| Original cohort | All 31 rows once, 27→27; ratios 0.976414514753292/0.9672556100334326; no post-hoc replacement cohort |
| Small benefits | Six already-solved positive-node→zero observations total 1.76→0.18 s; control1 totals 1.93 s; not completions |
| Matching self | Only 40779254550 supplies current AB5 cached BASE and same-31 noise 1.0016182358891703/1.0022497774430126; freeze aefbdd9f and ledger row 44 retained |
| Control1 | Completed 40817702688 descriptive context repeats both losses/similar full timing; no unique cause, marginal cost, waiver, BASE/noise replacement or control2 assumption |
| Quality | All 321 directions/307 cases: 31 worse incumbents + 290 weaker bounds/14 overlaps; four inside, 303 outside; all three full/cohort means worse; no scalar availability change |
| Elapsed cost | All five costs above 5 s; no strict >2x AND >5 s slowdown; two finished costs keep scalar/node equality without cause inference |
| Process | New 25k kill absent both accepted-self kill sets; missing finalstatus/nodes remain adverse; initial 46760304 UNRESOLVED untouched |
| DATA roles | Separate 174c/760d process dispositions, author 7c28011c, independent FINALv2 7f291aec and 504b role addendum; retained ROOTv1 never retargeted |
| Failures/warnings | All four wrong flags + seven errors in 33 observations, all seven warning frames and all seven process identities retained individually |
| Source | Whole reviews ad437314/bbcc6720; bounded 9584dba0 + independent 44-check saved/static facts; no concrete bug or supported substantial revision |
| Limits | Ordinary copies eligible; counted work/cooperative 200 ms, not hard preemption; min-fill not minimum-width; unknown marginal cost/causes retained |

Preferred tables and exact analysis use include prefix `data/scip-corrected-ab5d7f0d/scip-potts-elimination/local/decision-evidence/`. `input-manifest.json` binds originals and portable byte-identical saved records. Raw JSONL and source bodies remain in existing custody and are hash-bound, not recopied or replayed. The exact saved analysis includes all 800 canonical paired-limit rows, all 307 adverse rows and both references/sense/process fields.

This is a formatting/transcription packet, not a new source/proof/calculator/data adjudication. No raw reclassification, calculator replay, source/math/test/solver run, shared edit, remote/state/queue action or PDF build was performed. Independent saved/printed review is pending; it adds no execution gate.
''')
print(json.dumps({'status': 'prepared-final-OFF-peer-pending', 'inputs_verified': len(input_hashes),
                  'saved_records': len(copy_paths), 'preferred_outputs': len(preferred),
                  'checklist_sha256': sha(OUT / 'checklist.json'), 'analysis_sha256': sha(OUT / 'analysis.json')}, indent=2))
