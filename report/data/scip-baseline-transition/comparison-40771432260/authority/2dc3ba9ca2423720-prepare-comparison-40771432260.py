"""External transcription of frozen validation records; no fresh data audit."""
from pathlib import Path
import datetime
import hashlib
import json
import math

C = Path('/home/sgusev/work/minlp-campaign')
B = C / 'baseline-transition-20261028'
P = B / 'scip-old-to-repaired-40771432260'
OUT = C / 'scip-baseline-transition/report-preparation/comparison-40771432260'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = P / 'root-metrics/root-metrics-prejudgment-v1.json'
QFILE = P / 'root-metrics/root-paired-limit-quality-v1.json'
AFILE = P / 'author-raw-audit/audit-data.json'
M = json.loads(MFILE.read_text())
Q = json.loads(QFILE.read_text())
A = json.loads(AFILE.read_text())
TAGFILE = B / 'promotion-self-ab5-v1/actual-moved-receipt.json'
SELFFILE = B / 'promotion-self-ab5-v1/actual-self-submission-receipt.json'
TAG = json.loads(TAGFILE.read_text())
SELF = json.loads(SELFFILE.read_text())
PREFIX = 'data/scip-baseline-transition/comparison-40771432260/'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    if v is None or v == '':
        return '---'
    x = float(v)
    if math.isinf(x):
        return r'$-\infty$' if x < 0 else r'$\infty$'
    return format(x, f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:scip-validation-407714-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert len(M['finished_flip_rows']) == len(A['all_gains_losses']) == 15
assert len(M['uncapped_all_class_raw_walls']['strict_severe']) == 9
assert len(M['uncapped_all_class_raw_walls']['every_increase_over5s']) == 22
assert len(Q['worse_incumbents']) == 29 and len(Q['weaker_bounds']) == 114
assert len(Q['all_adverse_rows']) == 131
assert Q['summary'] == A['paired_limit_summary']
assert TAG['new_baseline'] == M['actual_run_metadata']['arms']['cand']['sha'] == SELF['source']
assert TAG['new_tag_object'] == SELF['tag_object']

entries = []
for kind, key, value, gap in [('Inc.', 'worse_incumbents', 'objective', 'primal_gap'),
                              ('Bound', 'weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_paired_limit_rows'][row['instance']]
        assert row['sense'] == canonical['sense']
        entries.append({'instance': row['instance'], 'kind': kind, 'sense': canonical['sense'],
                        'reference_primal': row['reference_primal'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value], 'cand_value': row['raw']['cand'][value],
                        'base_reference_gap': row[gap]['base'], 'cand_reference_gap': row[gap]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
quality_rows = [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']),
                 fmt(r['base_value']), fmt(r['cand_value']), fmt(r['base_reference_gap'], 6),
                 fmt(r['cand_reference_gap'], 6)] for r in entries]
(OUT / 'quality.tex').write_text(table(
    'All 143 directional adverse entries across 131 paired-limit cases: 29 worse incumbents and 114 weaker bounds, with 12 overlaps. Sense is copied directly from the canonical saved row, including cases without a feasible reference. Reference is the feasible primal value; gaps use saved normalization where known. A dash denotes missing data. Printed values are rounded; the checklist and source packet retain exact values.',
    'quality', r'@{}p{0.23\textwidth}clrrrrr@{}',
    'Instance & Sense & Kind & Reference & BASE value & AB5 value & BASE gap & AB5 gap', quality_rows))

author_flips = {r['instance']: r for r in A['all_gains_losses']}
short = {'solved': 'S', 'unverified': 'U', 'limit': 'L', 'wrong': 'W', 'error': 'E'}
flip_rows = []
scalar_rows = []
for r in M['finished_flip_rows']:
    n = r['instance']; a = author_flips[n]; ref = a['reference']; raw = r['raw']; csv = r['csv']
    flip_rows.append([path(n), short[csv['base_class']] + r'$\to$' + short[csv['cand_class']],
                      fmt(raw['base']['wall'], 11), fmt(raw['cand']['wall'], 11),
                      fmt(raw['base']['nodes']), fmt(raw['cand']['nodes']), 'yes' if r['borderline'] else 'no'])
    for arm, label in [('base', 'BASE'), ('cand', 'AB5')]:
        scalar_rows.append([path(n) + ' (' + ref['objsense'] + ')' if arm == 'base' else '',
                            label + '/' + path(raw[arm]['status']) if raw[arm]['status'] else label + '/---',
                            fmt(raw[arm]['objective']), fmt(raw[arm]['bound']),
                            fmt(ref['primalbound']) if arm == 'base' else '',
                            fmt(ref['dualbound']) if arm == 'base' else ''])
(OUT / 'flips.tex').write_text(table(
    'Every finish change: three gains and twelve losses. S/U/L/W denote solved, unverified, limit and wrong under the recorded checker. Only the two marked losses are near the 55-second boundary; both remain charged losses. Walls are actual and uncapped.',
    'flips', r'@{}p{0.29\textwidth}lrrrrc@{}',
    'Instance & Class & BASE (s) & AB5 (s) & BASE nodes & AB5 nodes & Borderline', flip_rows))
(OUT / 'flip-values.tex').write_text(table(
    'Native status, original objective sense, incumbents, bounds and reference values for all fifteen finish changes. Each pair is BASE followed by AB5. Missing values and infinite reference bounds retain their separate meanings. Exact saved values remain in analysis.json.',
    'flip-values', r'@{}p{0.25\textwidth}p{0.16\textwidth}rrrr@{}',
    'Instance (sense) & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual', scalar_rows))

severe = {r['instance'] for r in M['uncapped_all_class_raw_walls']['strict_severe']}
wall_rows = []
for r in M['uncapped_all_class_raw_walls']['every_increase_over5s']:
    wall_rows.append([path(r['instance']), 'yes' if r['instance'] in severe else 'no',
                      short[r['base_class']] + r'$\to$' + short[r['cand_class']],
                      fmt(r['base_wall'], 11), fmt(r['cand_wall'], 11), fmt(r['increase_seconds'], 10), fmt(r['ratio'], 8)])
(OUT / 'wall-costs.tex').write_text(table(
    'Every actual wall increase above five seconds, including all nine severe cases. Severe requires both AB5 greater than twice BASE and more than five seconds extra, across every result class. The 60-second scoring charge does not cap these observed walls. Class abbreviations match Table~\\ref{tab:scip-validation-407714-flips}.',
    'costs', r'@{}p{0.29\textwidth}clrrrr@{}',
    'Instance & Severe & Class & BASE (s) & AB5 (s) & Increase (s) & Ratio', wall_rows))

wrong = [r for r in A['all_wrong_error_cases'] if r['instance'] in ['emfl050_5_5', 'ex7_3_5', 'hybriddynamic_fixedcc', 'hybriddynamic_varcc']]
wrong_rows = []
for r in wrong:
    for arm, name in [('base', 'BASE'), ('cand', 'AB5')]:
        wrong_rows.append([path(r['instance']) if arm == 'base' else '', name,
                           fmt(r[arm]['objective']), fmt(r[arm]['bound']), fmt(r[arm]['nodes']),
                           fmt(r['reference']['primalbound']) if arm == 'base' else '',
                           fmt(r['reference']['dualbound']) if arm == 'base' else ''])
(OUT / 'residual-wrong.tex').write_text(table(
    'The four retained wrong-class reference/tolerance flags. All four are minimization cases, reported optimal with normal zero returns in both arms; flags are retained under the recorded checker. Each pair is BASE followed by AB5. These scalar observations do not reconstruct original returned points.',
    'residual-wrong', r'@{}p{0.25\textwidth}lrrrrr@{}',
    'Instance & Arm & Incumbent & Bound & Nodes & Ref. primal & Ref. dual', wrong_rows))

error_rows = []
for n in ['ann_compressor_tanh', 'ann_cumene_tanh', 'ann_fermentation_tanh', 'ann_peaks_tanh', 'fuzzy', 'batchs201210m', 'wastewater12m2']:
    r = next(x for x in A['all_wrong_error_cases'] if x['instance'] == n)
    diag = 'unsupported tanh' if n.startswith('ann_') else 'unsupported vararg' if n == 'fuzzy' else r'LPERROR $-6$'
    error_rows.append([path(n), diag, fmt(r['base']['rc']) + '/' + fmt(r['cand']['rc']),
                       fmt(r['base']['objective']), fmt(r['base']['bound'])])
(OUT / 'error-diagnostics.tex').write_text(table(
    'All seven retained errors. Each arm has the same error class, return code and displayed incumbent/bound for these cases. A zero return does not make an unsupported-reader result successful. LP error numbers below are native return codes; the separate node/LP counters are described in the text.',
    'errors', r'@{}p{0.28\textwidth}p{0.25\textwidth}lrr@{}',
    'Instance & Native diagnostic & Return BASE/AB5 & Incumbent & Bound', error_rows))

full = M['full']; qs = Q['summary']
summary_rows = [[name, str(full['counts']['base'][name]), str(full['counts']['cand'][name])]
                for name in ['solved', 'unverified', 'limit', 'wrong', 'error']]
summary = r'''% Saved-record transcription of immutable root metrics; no self/noise/feature comparison.
\begin{table}[htbp]
\centering\small
\caption{Recorded classes for the old-to-repaired SCIP baseline validation.}
\label{tab:scip-validation-407714-summary}
\begin{tabular}{@{}lrr@{}}
\toprule
Class & Old BASE & Repaired AB5 \\
\midrule
'''
summary += ''.join(' & '.join(r) + r' \\' + '\n' for r in summary_rows)
summary += '\\bottomrule\n\\end{tabular}\n\\end{table}\n'
(OUT / 'summary.tex').write_text(summary)

results = r'''\subsection{Repaired-source validation and actual baseline promotion}

Run \texttt{40771432260} validates repaired SCIP
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf} (AB5) against the old
\path{a767087e2e1cc3908eb4fbb9581b2336a9a4529b} baseline. Both arms use
empty options. The two final data reviews pass within their recorded
scalar, reference, process, parser and provenance contract. No newly wrong
or error-class name appears. This is a correctness-baseline validation,
not a feature ON/OFF decision or proof that the solver is globally correct.

The separate actual-move receipt \texttt{5eeae15a} records the completed
baseline-tag move under standing authority after both data reviews.
The new annotated tag object is
\path{b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb}, peeling to AB5;
the old tag and annotation remain archived. No main or PR merge and no
feature-default change accompanied the move. The separate submission
receipt \texttt{08984d92} records fresh same-source self-comparison
\texttt{40779254550} as queued, with AB5 in both arms, fresh BASE,
full60, 24 workers, automatic placement and empty options. That recorded
submission is not a self-comparison result or a freeze; the global feature
hold remains in that receipt. The numerical comparison below neither
authorizes nor substitutes for those operational gates.

The actual validation profile is harness \path{25583189}, all 1609
instances, 60 seconds, 24 workers, automatic placement, 16000\,MB and
recipe \path{ec76801e5129}. Automatic placement does not identify observed
affinity, isolation or machine occupancy. All 1609 BASE raw objects and
lines and all 16090 BASE/reference CSV fields match origin run
\texttt{40616061160}. This is one cached BASE measurement, not a new
sample for each copy. Historical 48-worker self-comparison
\texttt{40077599340} is neither the actual BASE nor a source bridge,
current-profile variability estimate or substitute for fresh AB5 self-data.

\input{INCLUDE_PREFIXsummary}

Verified solves fall $806\to798$ and finished results $807\to798$,
including the old unverified finish that is now limited. Limits change
$790\to800$, wrong flags $5\to4$ and errors remain seven. The scoring
rule uses rounded CSV walls, a one-second shift removed before division,
and 60 seconds for every unfinished result. Full shifted time worsens
$12.9160662424\to13.0434268370$ seconds, ratio $1.009860633435$.
For 795 common finishes it changes $2.1256961646\to2.1355397049$
seconds, ratio $1.004630737243$. These deficits remain measured costs of
this comparison despite the correctness-driven source replacement. They
are not a numerical feature-OFF judgment, an intrinsic-speed estimate or
an attribution to any one correction.

The historical 503/1101/5 semantic partition remains descriptive
original-source history. Its finish counts are $266\to259$,
$541\to539$ and $0\to0$, respectively. Its recorded full ratios are
$1.030375790948$, $1.000576831059$ and $1$, with common-finished
ratios $1.010725059886$, $1.001224271794$ and N/A. These labels
create no current execution, activation, cost, correctness or timing
exemption. All 1609 cases remain primary; no new feature cohort is declared.

\subsection{All finish changes and actual elapsed costs}

Tables~\ref{tab:scip-validation-407714-flips} and
\ref{tab:scip-validation-407714-flip-values} retain every gain and loss
with the original senses, actual walls, nodes, native statuses and saved
scalar/reference values. There are three gains and twelve losses, for a
net loss of nine finishes. Eleven losses are solved-to-limit and
\path{mpbp_06} is unverified-to-limit. Only
\path{gastrans582_cool14_95} and \path{netmod_dol2} are 55-second
borderline losses; neither is dismissed as noise.

\input{INCLUDE_PREFIXflips}
\input{INCLUDE_PREFIXflip-values}

\path{ex1244} and \path{ex8_4_5} change from limits to accepted optimal
results. \path{sepasequ_convent} changes from a wrong reference-classified
result to an accepted optimum, with value $481.120332550933\to
482.499765916913$. Its actual wall rises $27.901278285\to33.815585742$
seconds at seven nodes in both arms. It is a correctness-class and
finished-count gain, not a raw runtime speedup. Its scoring charge improves
because the old wrong result is unfinished and charged 60 seconds.

\path{gastrans582_freezing27} loses a reference-verified infeasibility
finish (missing primal, saved dual $+\infty$), not an incumbent.
\path{mpbp_06} has no primal or dual reference and loses an unverified
completion. \path{nvs05} retains essentially the same incumbent
$5.47093407438$, but its repaired lower bound $5.47091524748$ leaves
an absolute proof gap about $1.88\,10^{-5}$ at 201391 nodes, versus 75
nodes for the old finish. The CSV gap is tolerance-snapped to zero by the
harness. It is not SCIP's stopping gap and does not establish that SCIP
should have terminated. A close incumbent or displayed zero gap does not
remove the recorded limit.

The precise uncapped scan includes every result class, including kills.
Nine cases exceed both twice the old wall and five extra seconds.
Table~\ref{tab:scip-validation-407714-costs} retains all 22 increases above
five seconds and marks all nine severe cases. Six severe cases lose a
finish; \path{ex6_2_6}, \path{gastrans582_freezing30} and
\path{smallinvDAXr5b150-165} remain solved while taking more than twice
as long. Score penalties do not erase actual elapsed costs or overruns.

\input{INCLUDE_PREFIXwall-costs}

The bounded final performance assessment \texttt{b35ad73f}, with receipt
\texttt{451cc87c}, finds more reported nodes on all nine severe cases.
That does not support an equal-tree, uniform per-callback overhead account.
It also does not profile root, presolve, LP or other work. In contrast,
\path{mpbp_06} and \path{netmod_dol2} lose finishes with fewer nodes.
Selected successful and limited records lack native stdout, LP iteration
totals, presolve reductions, detected symmetries, handler choices and
rejected-certificate traces. Individual cost causes remain unknown.
The assessment finds no demonstrated avoidable defect, substantial
supported repair or new correctness finding; it supplies no rollback,
tolerance retune, speculative variant, new experiment or operational gate.

\subsection{Paired-limit quality and every directional loss}

There are 788 paired limits, 747 with a known feasible reference.
Incumbent availability remains $624\to624$. The mean final gap worsens
$0.645395268256\to0.648091290432$, the mean primal-reference gap
improves $0.330999203702\to0.327665249714$, and the mean dual-reference
gap worsens $0.509698732988\to0.513320441018$.
Incumbents improve, worsen, match or are missing in both on
$29/29/567/163$ cases; bounds on $68/114/547/59$ cases.

The 29 worse-incumbent and 114 weaker-bound entries overlap on twelve
cases: 143 directional entries across 131 distinct cases.
Table~\ref{tab:scip-validation-407714-quality} preserves every entry,
using each canonical saved row's objective sense even when no reference
exists. All exact values, availability, statuses, nodes and process fields
remain in the saved quality packet and quantitative checklist. This
directional union is not a list of every possible adverse gap change.

\path{deb7} actually loses incumbent $326.824379601359$, against feasible
reference $116.5845592$. The other 28 worse incumbents remain finite.
An incumbent appears on \path{4stufen}, reaching $122699.681397086$
against reference $116329.6706$; these opposing changes explain unchanged
availability. None of the 788 paired rows loses a finite bound, so all
114 weaker bounds remain finite. Of those, 112 have a feasible reference;
\path{ball_mk4_10} and \path{ball_mk4_15} do not, and their missing
reference gaps remain absent. A finite zero, missing value and gap of one
retain different meanings. Mean improvements do not establish uniform
quality improvement, and no source or timing cause is assigned.

\input{INCLUDE_PREFIXquality}

\subsection{Retained wrong flags, errors and audit limits}

The four retained wrong flags are \path{emfl050_5_5}, \path{ex7_3_5},
\path{hybriddynamic_fixedcc} and \path{hybriddynamic_varcc}.
Table~\ref{tab:scip-validation-407714-residual-wrong} records their actual
values and references. Emfl's saved primal is below its saved dual; the
other three returned values fall below their saved reference bounds.
Existing catalog explanations concern saved-reference or feasibility
tolerance mismatches and do not reconstruct returned original points.
The flags remain under the recorded checker. In particular,
\path{ex7_3_5} changes value and nodes but remains wrong-class; it is not
called fixed or numerically identical. The other three objective/bound
pairs remain identical.

\input{INCLUDE_PREFIXresidual-wrong}

\input{INCLUDE_PREFIXerror-diagnostics}

The five unsupported-reader cases have no parsed completed status,
incumbent or bound. A zero return code is not a successful solve.
\path{batchs201210m} and \path{wastewater12m2} retain native
LPERROR $-6$ and return code 255. Their retained diagnostics identify
node 688/LP 2021 and node 1616/LP 8016, respectively; 2021 and 8016
are LP counters, not return codes. Their numerical cause and a repair
are not established. The inherited numerical-LP qualification policy is
bounded and permits neither a new changed failure nor a contradictory
certificate.

Each arm has 1601 nonkilled zero returns, two nonkilled return-code-255
errors and the same six return-code-$-9$ kills:
\path{acopf_case13659pegase_qcqp}, \path{acopf_caseactivsg70k_qcqp},
\path{arki0018}, \path{parabol_p},
\path{radar-3000-10-a-8_lat_7} and \path{saa_2}.
All kills remain limited, with no completed status. Retained progress
or warnings do not establish a finish.

The recorded SCIP\_PARSE2 parser and actual harness are bound by the
audits; all 3218 classifications and scalar/process/reference checks
reconcile. Available truncated error/kill tails were reparsed, without
claiming full stdout or fresh original-point feasibility certificates.
The predecision metric snapshot's raw-audit-pending text remains immutable;
additive final receipts \texttt{5e0bb413}, \texttt{07d4f979} and
\texttt{c9ea6210} bind the completed data reviews. Data PASS does not
remove the inherited flags, reader limitations, LP errors, kills or
bounded unfixed checked-flag API disposition.

The rejected source-820 run \texttt{40742083242}, its 26 new wrong flags,
two new errors and blocked receipts remain intact. The separate saved
comparison lists current outcomes for all 28 names: eleven solved and
seventeen limited, with no wrong/error flag on those names. Limits retain
uncertainty. This repaired-source validation does not relabel or rescore
the failed measurement, establish global bug freedom or erase historical
feature decisions. Its performance losses and unknown causes remain
explicit alongside the mandatory correctness-baseline transition.
'''.replace('INCLUDE_PREFIX', PREFIX)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External saved-record baseline-validation transcription; not feature advice, new raw audit or calculator self/noise bridge',
    'run_id': M['run_id'], 'full': M['full'],
    'source_and_profile': M['actual_run_metadata'], 'cached_BASE_identity': M['actual_BASE_identity'],
    'historical_partition': M['descriptive_prior_semantic_partition'],
    'all_finish_changes': M['finished_flip_rows'], 'all_finish_changes_with_direct_sense': A['all_gains_losses'],
    'uncapped_all_class_wall_costs': M['uncapped_all_class_raw_walls'],
    'paired_limit_summary': Q['summary'], 'all143_directional_entries': entries,
    'all788_saved_quality_rows': {'path': str(QFILE), 'sha256': sha(QFILE), 'key': 'all_paired_limit_rows'},
    'incumbent_appearances': {n: Q['all_paired_limit_rows'][n] for n in Q['incumbent_appearances']},
    'incumbent_disappearances': Q['incumbent_disappearances'], 'finite_bound_disappearances': Q['finite_bound_disappearances'],
    'all_inherited_wrong_error_cases': A['all_wrong_error_cases'],
    'all_rejected820_28_case_context': A['prior_rejected_source820_26wrong_2error_actual_current_context'],
    'actual_tag_event': TAG, 'fresh_self_submission_snapshot': SELF,
    'historical_old_self_role': 'Old48worker sourcea767 self remains history; not a bridge, current variation estimate or substitute for freshAB5self.',
    'limits': 'Saved recorded-contract DATA PASS is not original-point certification, global correctness, per-fix cost attribution, statistical independence, feature judgment or freeze.',
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
inputs = [Path(__file__), MFILE, QFILE, AFILE, TAGFILE, SELFFILE,
          P / 'author-raw-audit/facts.md', P / 'author-raw-audit/evidence-index.json',
          P / 'author-raw-audit/data-audit-receipt-v1.json', P / 'author-raw-audit/audit-receipt.json',
          P / 'author-raw-audit/all-outcomes-and-costs.md', P / 'author-raw-audit/all-adverse.md',
          P / 'independent-reader/receipt.json', P / 'root-metrics/root-data-audit-receipt-v1.json',
          P / 'root-metrics/root-evidence-index-v1.json',
          P / 'performance-assessment/assessment.md', P / 'performance-assessment/assessment-receipt.json',
          P / 'performance-assessment/assessment-v2.md', P / 'performance-assessment/assessment-receipt-v2.json',
          B / 'promotion-self-ab5-v1/comparison-data-gate.json']
reportdata = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-transition-repaired-407420/40771432260')
inputs += [reportdata / n for n in ['summary.json', 'instances.csv', 'report.md', 'run.json']]
outputs = [OUT / n for n in ['results.tex', 'quality.tex', 'summary.tex', 'flips.tex', 'flip-values.tex',
                            'wall-costs.tex', 'residual-wrong.tex', 'error-diagnostics.tex', 'analysis.json']]
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External complete draft; independent printed/saved-value review pending',
    'kind': 'Correctness-baseline validation data; no feature ON/OFF decision, no self result or freeze',
    'run_id': 40771432260,
    'input_hash_manifest': {str(p): sha(p) for p in inputs},
    'output_hash_manifest': {str(p): sha(p) for p in outputs},
    'integration_include_prefix': PREFIX,
    'full': M['full'], 'quality_summary': Q['summary'],
    'coverage_checks': {'primary_instances': 1609, 'audited_arm_classes': 3218,
                        'all_finish_changes': 15, 'gains': 3, 'losses': 12, 'borderline_losses': 2,
                        'strict_severe_allclasses': 9, 'all_uncapped_over5': 22,
                        'worse_incumbents': 29, 'weaker_bounds': 114, 'directional_entries': 143,
                        'distinct_adverse_cases': 131, 'overlap_cases': 12,
                        'appearing_incumbents': Q['incumbent_appearances'], 'disappearing_incumbents': Q['incumbent_disappearances'],
                        'lost_finite_bounds': Q['finite_bound_disappearances'],
                        'unknown_feasible_reference_weaker_bounds': [r['instance'] for r in Q['weaker_bounds'] if not r['has_reference']]},
    'objective_sense_authority': "Every quality cell copies canonical all_paired_limit_rows[name]['sense'] directly, with no reference-dependent default. Finish references copy trusted author saved reference['objsense'].",
    'saved_exact_values': {'path': str(OUT / 'analysis.json'), 'sha256': sha(OUT / 'analysis.json'),
                           'quality_key': 'all143_directional_entries', 'finish_key': 'all_finish_changes_with_direct_sense',
                           'wall_key': 'uncapped_all_class_wall_costs', 'failures_key': 'all_inherited_wrong_error_cases'},
    'new_correctness_flags': {'wrong': [], 'error': []},
    'residual_semantics': 'Four inherited wrong-class cases, seven inherited errors and six kills remain explicit; ex7_3_5 changed but remains flagged; sepasequ resolves a wrong-class result while wall increases.',
    'nvs05_gap': 'Reported CSV gap0 is harness tolerance-snapping, not mere decimal rounding or SCIP stopping gap. Same incumbent and actual remaining proof gap retain LIMIT.',
    'performance_assessment': {'final_version': 'v2', 'path': str(P / 'performance-assessment/assessment-v2.md'),
                               'role': 'No demonstrated avoidable defect/substantial supported repair; all9severe have more nodes; other losses have fewer; no traces or individual causal attribution.'},
    'baseline_event': {'path': str(TAGFILE), 'sha256': sha(TAGFILE), 'new_source': TAG['new_baseline'],
                       'new_annotated_tag_object': TAG['new_tag_object'], 'event': 'moved', 'main_or_PR_merge': False},
    'fresh_self': {'path': str(SELFFILE), 'sha256': sha(SELFFILE), 'run_id': SELF['run_id'],
                   'recorded_status': SELF['workflow']['status'], 'snapshot_only': True, 'self_result_or_freeze_established': False},
    'historical_scope': 'Old503/1101/5 partition supplies no current-source execution/cost/quality exemption. Old failed820 data and all historical decisions remain intact. No historical-self noise bridge.',
    'calculator_use': 'None: baseline-validation summary directly transcribes immutable root metrics; no feature calculator, affected-list substitute, self/noise bridge or new numerical classification.',
    'peer_review': {'status': 'pending'},
    'actions': ['Read saved final audits, metrics, operational receipts and finalv2 assessment', 'Transcribe exact saved rows and displayed rounding into external tables and analysis'],
    'excluded_actions': ['Raw JSONL reading or classification', 'Source/math review', 'Tests', 'Solves', 'Experiments', 'Dispatch', 'Tag changes', 'Shared report edits', 'PDF build'],
    'findings': [],
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Repaired SCIP baseline validation input checklist

This external packet transcribes run40771432260 and its final saved audits. It is baseline-validation data, not a feature ON/OFF judgment, new raw audit, fresh-self result or freeze. It binds the actual baseline tag move and separately queued self-submission as recorded snapshots.

| Required record | Retained scope |
|---|---|
| Sources/profile | Olda767 toAB5, empty options, full1609/full60/24 automatic/16000MB/harness255 |
| BASE identity | All1609 original objects/lines and16090 CSV fields match one cached origin40616061160 |
| Full results | Verified806→798, finishes807→798; full ratio1.0098606334351552/common795 ratio1.0046307372427123 |
| Finish changes | All15:3gains/12losses, including old unverifiedmpbp_06; two borderline losses retained |
| Actual costs | Every22 over5s includes all9 strict severe across every class; no cap erases cost |
| Quality | All788 paired limits/747 known feasible references;29inc+114bound=143 entries over131 cases/12 overlaps |
| Availability |4stufen appears/deb7 disappears;624→624; no finite bound disappears |
| Correctness limits | No newly wrong/error name; inherited4wrong/7errors/6kills remain, ex7_3_5 changed flag retained |
| Gains | Sepasequ wrong→solved raises actual wall; correctness-class gain is not raw speedup |
| Proof gap | Nvs05 CSV gap zero is harness tolerance-snapping, not SCIP termination evidence |
| Source-history partition |503/1101/5 unchanged descriptive history; no current execution/quality/timing exemption |
| Actual promotion | Annotatedb017 tag peels toAB5; no main/PR merge or feature default change |
| Separate fresh self |40779254550 queued in08984d92 snapshot; not a result or freeze |
| Cost explanation | Final assessmentv2: search-node differences and absent native traces leave individual causes unknown |

`quality.tex` retains every143 directional entry using canonical senses directly, including missing-reference cases. All15 finish changes have both an outcome table and a scalar/status/reference table. All22 actual wall costs are printed with severe flags; four retained wrong cases and seven errors have separate tables. `analysis.json` carries exact saved values and provenance, including all28 rejected-source820 case contexts. Source packets retain every788 quality row and the failed820 history. No classification or mathematical derivation is repeated.

The summary is a saved-record transcription of immutable root metrics, not a feature-calculator self/noise table. The output include prefix is `data/scip-baseline-transition/comparison-40771432260/`. Parent owns integration and current global status. Final DATA receipts resolve the predecision pending label additively; old snapshot bytes stay unchanged. Initial performance assessment is preserved, whilev2 is authoritative for current prose.

Independent printed/saved-value draft review is pending. No raw JSONL, source, tests, solves, experiments, shared report edits or PDF work occurred.
''')
print(json.dumps({'outputs': checklist['output_hash_manifest'], 'checklist_json_sha256': sha(OUT / 'checklist.json'),
                  'inputs': len(inputs), 'quality_entries': len(entries)}, indent=2))
