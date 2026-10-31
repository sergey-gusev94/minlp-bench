"""External transcription of accepted saved Discopt control records only."""
from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
P = C / 'supplementary-baseline-controls/discopt/measurement-epoch-control-2/40771856920'
OUT = C / 'scip-baseline-transition/report-preparation/discopt-control2-40771856920'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = P / 'root-metrics-prejudgment-v1.json'
QFILE = P / 'root-paired-limit-quality-v1.json'
SFILE = P / 'fresh-cand-wall-context-v1.json'
M = json.loads(MFILE.read_text())
Q = json.loads(QFILE.read_text())
S = json.loads(SFILE.read_text())
A = json.loads((P / 'author-audit/audit-data.json').read_text())
KAN_ORIGIN = next(r for r in A['all_1609_actual_wall_pairs'] if r['instance'] == 'kan_peaks_h1_n2_g3')
ACCEPTFILE = C / 'supplementary-baseline-controls/discopt-2-after-cardinality-concave-counts-v1/actual-control-data-acceptance.json'
ACCEPT = json.loads(ACCEPTFILE.read_text())
PREFIX = 'data/supplementary-baseline-controls/discopt-2-40771856920/'
W = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
TEMPORAL = []
for name, feature, run in [('Cardinality', 'discopt-cardinality-core', 40749185458),
                          ('Concave cardinality', 'discopt-concave-cardinality', 40750817118),
                          ('Constrained counts', 'discopt-constrained-counts', 40757300992)]:
    f = W / feature / str(run) / 'run.json'
    data = json.loads(f.read_text())
    TEMPORAL.append({'label': name, 'run_id': run, 'metadata_path': str(f),
                     'recorded_started': data['started'], 'recorded_finished': data['finished']})
TEMPORAL.append({'label': 'Control D2', 'run_id': 40771856920, 'metadata_path': str(W / 'discopt-baseline-control-2/40771856920/run.json'),
                 'recorded_started': M['actual_run_metadata']['started'], 'recorded_finished': M['actual_run_metadata']['finished']})

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    return '---' if v is None or v == '' else format(float(v), f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:discopt-control2-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert len(Q['all_worse_incumbents']) == 4 and len(Q['all_weaker_bounds']) == 33
assert len(Q['all_adverse_rows']) == 36
assert not M['uncapped_all_class_raw_walls']['strict_severe']
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s']) == 2
assert len(S['strict_severe']) == 1 and len(S['every_increase_over5s']) == 3
assert M['baseline'] == M['candidate'] == ACCEPT['source_both']

entries = []
for kind, key, value_key, gap_key in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'),
                                     ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_rows'][row['instance']]
        assert row['sense'] == canonical['sense']
        entries.append({'instance': row['instance'], 'sense': canonical['sense'], 'kind': kind,
                        'reference_primal': row['reference_primal'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value_key], 'D2_value': row['raw']['cand'][value_key],
                        'base_reference_gap': row[gap_key]['base'], 'D2_reference_gap': row[gap_key]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
(OUT / 'quality.tex').write_text(table(
    'Every directional adverse entry in the primary origin BASE to D2 comparison: 4 worse incumbents and 33 weaker bounds give 37 entries across 36 cases, with oil appearing twice. Objective senses are copied directly from canonical saved rows. Reference is the feasible primal value; gaps use saved normalization. A dash is missing data. Exact saved values remain in analysis.json.',
    'quality', r'@{}p{0.23\textwidth}clrrrrr@{}',
    'Instance & Sense & Kind & Reference & BASE value & D2 value & BASE gap & D2 gap',
    [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']),
      fmt(r['D2_value']), fmt(r['base_reference_gap'], 6), fmt(r['D2_reference_gap'], 6)] for r in entries]))

comparisons = [('Origin BASE to D1', 'D1_fixedBASE_to_CAND'), ('Origin BASE to D2', 'D2_fixedBASE_to_CAND'),
               ('D1 CAND to D2 CAND', 'D1_CAND_to_D2_CAND')]
summary_rows = []
for label, key in comparisons:
    r = M['three_fresh_arm_context'][key]['full']
    summary_rows.append([label, str(r['finished']['base']) + r'$\to$' + str(r['finished']['cand']),
                         fmt(r['sgm_ratio'], 13), str(r['both_finished']), fmt(r['both_finished_sgm_ratio'], 13)])
(OUT / 'summary.tex').write_text(table(
    'Descriptive full-set comparisons of three fresh unchanged-source arms. Every row uses the same recorded shifted-CSV formula. The common set and denominator differ by pair; rows are not pooled or independent estimates. Cached BASE is counted once.',
    'summary', r'@{}p{0.36\textwidth}lrrr@{}',
    'Comparison & Finished & Full ratio & Common $n$ & Common ratio', summary_rows))

(OUT / 'timeline.tex').write_text(table(
    'Saved execution windows for the three intervening Discopt feature measurements and the second control. These naive timestamp strings are retained verbatim without assigning a timezone. They establish recorded sequence only, not machine occupancy, isolation, overlap or a cause of measured differences. D1 retains its separate earlier window in the first-control section.',
    'timeline', r'@{}p{0.32\textwidth}p{0.28\textwidth}p{0.28\textwidth}@{}',
    'Measurement/run & Recorded start & Recorded finish',
    [[r['label'] + ' ' + path(r['run_id']), path(r['recorded_started']), path(r['recorded_finished'])] for r in TEMPORAL]))

context_rows = []
for r in M['three_fresh_arm_context']['fixed3_case_contexts']:
    for key, arm in [('origin_BASE', 'Origin'), ('D1_original_CAND', 'D1'), ('D2_CAND', 'D2')]:
        x = r[key]
        context_rows.append([path(r['selector']['name']) if key == 'origin_BASE' else '', arm,
                             path(x['status']) if x['status'] else '---', fmt(x['wall'], 11),
                             fmt(x['nodes']), fmt(x['objective']), fmt(x['bound'])])
(OUT / 'context.tex').write_text(table(
    'The same three fixed, prior outcome-selected contexts across origin BASE, D1 CAND and D2 CAND. Walls are uncapped. MAXCSP finishes in both controls; ortez and util remain limited. These selected observations are not a prospective positive cohort, activation evidence or cause estimate.',
    'fixed-contexts', r'@{}p{0.27\textwidth}llrrrr@{}',
    'Instance & Arm & Native status & Wall (s) & Nodes & Incumbent & Bound', context_rows))

primary_cost_rows = []
for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']:
    primary_cost_rows.append([path(r['instance']), fmt(r['base_wall'], 11), fmt(r['cand_wall'], 11),
                              fmt(r['increase_seconds'], 10), fmt(r['ratio'], 9),
                              fmt(r['raw']['base']['nodes']) + r'$\to$' + fmt(r['raw']['cand']['nodes'])])
(OUT / 'origin-costs.tex').write_text(table(
    'All primary origin BASE to D2 actual wall increases above five seconds. Both are normal limited returns and neither also exceeds twice the origin wall. This table does not compare D1 with D2.',
    'origin-costs', r'@{}p{0.28\textwidth}rrrrl@{}',
    'Instance & Origin (s) & D2 (s) & Increase (s) & Ratio & Nodes', primary_cost_rows))

supp_severe = {r['instance'] for r in S['strict_severe']}
fresh_cost_rows = []
for r in S['every_increase_over5s']:
    fresh_cost_rows.append([path(r['instance']), fmt(r['D1_CAND_wall'], 11), fmt(r['D2_CAND_wall'], 11),
                            fmt(r['increase_seconds'], 10), fmt(r['ratio'], 9),
                            'yes' if r['instance'] in supp_severe else 'no',
                            fmt(r['D1_CAND']['nodes']) + r'$\to$' + fmt(r['D2_CAND']['nodes'])])
(OUT / 'fresh-costs.tex').write_text(table(
    'All separate D1 CAND to D2 CAND actual wall increases above five seconds. Kan peaks alone satisfies both severe thresholds. These counts have a different denominator arm from the primary origin comparison.',
    'fresh-costs', r'@{}p{0.27\textwidth}rrrrcl@{}',
    'Instance & D1 (s) & D2 (s) & Increase (s) & Ratio & Severe & Nodes', fresh_cost_rows))

results = r'''\subsection{Second unchanged-source Discopt control}

Run \texttt{40771856920} is a separate unchanged-source temporal control.
Both arms use Discopt
\path{8740242d1688072bd9b444cc106a5b2370ccad86} with empty options.
The final raw-data and independent ROOT reviews pass within the recorded
scalar, reference, class, process and provenance contract. The separate
operational acceptance \texttt{14c9497b} records completed control data
acceptance only. It makes no feature recommendation, matching noise
reference, new freeze, release of other control slots or global hold release.
This section changes no earlier feature judgment or score.

The temporal-control context retains the intervening cardinality run
\texttt{40749185458}, concave-cardinality run \texttt{40750817118} and
constrained-counts run \texttt{40757300992}. The D2 recorded execution
window is \path{2026-10-28T18:01:48.551920} to
\path{2026-10-28T18:48:23.900345}. Table~\ref{tab:discopt-control2-timeline}
retains their saved start/finish strings. These naive metadata timestamps
are not assigned a timezone; no concurrency, overlap, occupancy or causal
claim follows. D1's earlier recorded window remains in its own section.

\input{INCLUDE_PREFIXtimeline}

The actual profile is harness \path{25583189}, all 1609 cases,
60 seconds, 24 workers, automatic placement and 16000\,MB, with recipe
\path{ef1da1dff85c}. Automatic placement does not establish physical
affinity, occupancy or isolation. All 1609 BASE objects and lines and
16090 BASE/reference CSV fields match the single origin BASE from
\texttt{40616068911}; independent identity receipt \texttt{a8b49cac}
records that match. Repeated cache copies are not fresh observations.

There are exactly three fresh same-source baseline arms in this context:
the origin BASE, original D1 CAND from \texttt{40644002760}, and D2 CAND
from \texttt{40771856920}. D1's administrative recovery
\texttt{40655812264} transports original data and adds no measurement.
The feature CAND of origin run \texttt{40616068911} is not a baseline
replicate. Historical 48-worker self-comparison \texttt{40441271447}
remains a separate profile, rather than a fourth fresh 24-worker arm or a
calibrated variability estimate. No independence, confidence interval,
distribution, unique scheduling/hardware cause or feature effect is inferred.

\input{INCLUDE_PREFIXsummary}

In the primary origin BASE to D2 comparison, verified solves change
$608\to609$, unverified results remain one, and finishes change
$609\to610$. Limits change $1000\to999$, with zero wrong and error
results in both arms, no lost finish and no borderline flip. The one-second
shifted-CSV score charges every unfinished result 60 seconds and removes
the shift before dividing. Full shifted time is
$21.9987828741\to21.9846879749$ seconds, ratio $0.999359287314$;
the 609 common finishes give $3.6355079440\to3.6301976867$ seconds,
ratio $0.998539335542$. These are descriptive results for the stated pair.

The original 848-name aggregate exposure screen remains descriptive,
without becoming an admitted-source, activation or positive feature cohort.
Its primary finish count remains $268\to268$, full ratio
$0.999556786986$ and common ratio $0.998365934188$ over 268 finishes.
The corresponding D1 ratios are $0.998821053469$ and
$0.995656726057$; direct D1-to-D2 ratios are $1.000736601932$ and
$1.002721026293$. The quality packet's inherited field names
\path{declared_cohort} and \path{outside_cohort} refer only to that screen
and its complement. There is no affected-control threshold or new
feature-affected list, and all 1609 cases remain primary.

\subsection{Fixed descriptive contexts and the two different wall comparisons}

MAXCSP, \path{ortez} and \path{util} were selected from already observed
aggregate outcomes before D2. Their selection is outcome-based, not a
prospective positive cohort. No names were added after viewing D2.
Table~\ref{tab:discopt-control2-fixed-contexts} retains all three arms.

\input{INCLUDE_PREFIXcontext}

\path{maxcsp-geo50-20-d4-75-36} is the sole clear finish gain against
origin BASE, outside the 848-name screen. Origin is a normal limited
return at $61.248663177$ seconds with no incumbent or bound and zero
nodes. D2 reports optimal at $44.721387898$ seconds and one node,
objective zero and bound $-1.007105427357608\,10^{-12}$ against saved
primal/dual zero. D1 also finishes with the same status, objective, bound
and one node at $44.670272084$ seconds. Both finished controls are below
55 seconds. The gain stays in the full totals without becoming a feature
activation signal or proof of identical execution.

Ortez and util remain limited in every arm. Ortez keeps its incumbent while
the D2 lower bound is weaker than origin; util's displayed
incumbent/bound/node tuple matches origin and D1. Matching these selected
values does not establish matching whole execution or a timing cause.

The primary origin BASE to D2 scan has no pair meeting both
$t_{\rm D2}>2t_{\rm origin}$ and $t_{\rm D2}-t_{\rm origin}>5$ seconds.
Its two uncapped increases above five seconds remain explicit:

\input{INCLUDE_PREFIXorigin-costs}

Both are normal limited returns. \path{edgecross24-057} retains no
incumbent, bound $3.999999999994982$ and two nodes;
\path{mpbp_07} retains no incumbent, bound $5279.435379698224$ and
three nodes. Score charges do not erase these elapsed costs, and selected
counter equality does not identify their cause.

The separate D1 CAND to D2 CAND scan uses another pair. It has three
increases above five seconds, one of which is severe:

\input{INCLUDE_PREFIXfresh-costs}

\path{kan_peaks_h1_n2_g3} changes $13.483966101\to27.450106878$
seconds, an increase $13.966140777$ and ratio $2.035759114$.
Both runs report optimal, normal zero returns and three nodes, but their
objective/bound tuples differ:
\[
(-3.7242999626289435,-3.724299989060532)
\quad\hbox{and}\quad
(-3.724299952695965,-3.7243000066685275).
\]
Its origin BASE wall is $27.601890654$ seconds, so the primary
origin-to-D2 pair is not severe. Thus the two severe counts do not
conflict. The retained D1/D2 solver-time fields are about
$13.1320/27.0820$ seconds, with load times about $0.0103170/0.0103426$;
these record different intervals without identifying an execution or
hardware cause. All three supplemental cost rows remain in their own pair,
not added to the primary count or pooled into a distribution.

\subsection{Primary paired-limit quality and every directional loss}

The primary origin BASE to D2 review contains 999 paired limits, 957 with
a known feasible reference. Parsed incumbents fall $564\to562$.
Mean final gap worsens $0.818454774004\to0.818632943087$ and mean
primal-reference gap worsens $0.463066207814\to0.463584493677$;
mean dual-reference gap improves $0.700763295198\to0.699862008784$.
Incumbents improve, worsen, match or are absent in both on
$8/4/553/434$ cases; bounds on $53/33/654/259$ cases.

Four worse-incumbent and 33 weaker-bound entries overlap on \path{oil}:
37 directional entries across 36 distinct cases.
Table~\ref{tab:discopt-control2-quality} preserves every entry with its
canonical original objective sense, reference, actual values and saved
normalized gaps. All exact rows, statuses, process fields and nodes remain
in the saved 999-pair quality packet and \path{analysis.json}. These are
primary origin-to-D2 losses, not a D1-to-D2 quality assessment. The
directional union does not enumerate every possible adverse gap category.

Incumbents disappear on \path{kan_r3_h1_n4}, \path{oil} and
\path{sfacloc1_4_80}. The fourth worse incumbent,
\path{sfacloc1_3_80}, remains finite, increasing
$8.532742949476514\to8.77202191785124$ against reference
$8.523067051$. An incumbent appears on \path{faclay35}, reaching
$69662.0000000091$ against reference $69439$.
Three disappearances and one appearance explain the net loss of two.
The lost-incumbent cases retain finite bounds, including zero for
\path{sfacloc1_4_80}; oil also weakens its bound and therefore appears
twice in the directional table.

Two finite bounds disappear: \path{autocorr_bern35-35fix} loses
$-1479592.0000000007$ and \path{chp_shorttermplan2d} loses
$-1877077.0502644856$. The other 31 weaker bounds remain finite.
All 33 weaker-bound cases have feasible references. Newly available
near-zero bounds, including \path{qap}'s, are finite rather than missing.
Finite zero, missing data and a gap of one remain distinct. Neither the
improved mean dual gap nor unchanged source implies uniform quality or
identifies a cause for an individual loss.

\input{INCLUDE_PREFIXquality}

\subsection{Data acceptance and retained limits}

The final recorded-data reviews \texttt{b993a12a} and \texttt{3bbeeb2e}
find no unresolved correctness or provenance discrepancy within their
contract. The current report does not repeat their 3218-record raw
classification. Each arm has 1605 normal zero returns and the same four
return-code-$-9$ kills: \path{acopf_caseactivsg70k_qcqp},
\path{autocorr_bern30-30}, \path{watercontamination0202} and
\path{watercontamination0303}. All remain limited. The first retains a
parsed time-limit status before the kill; the others lack parsed status.
Retained warnings or partial output do not establish a finish.

The unchanged unverified case \path{ball_mk4_15} reports infeasible in
both arms but has no feasible reference primal; finite reference dual
$58.828859$ does not confirm infeasibility. Version and concurrency markers
are consistency checks, not unique source identity. Complete ordinary
stdout, final original points and whole-call traces are unavailable, so
scalar/reference DATA PASS is not a fresh point-feasibility or global
solver-correctness proof.

The separate accepted-control record neither changes Discopt source 874
nor promotes, freezes or releases corrected SCIP. The origin BASE is
counted once, D1's recovery adds zero observations, and historical 48-worker
self-data remains separate. No earlier control, feature decision,
source-820 failure or repaired-source validation is relabeled or rescored.
No feature effect, matching noise estimate, independence, distribution,
unique cause, new source fix or additional experiment follows from this
descriptive packet.
'''.replace('INCLUDE_PREFIX', PREFIX)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External saved-record unchanged-source Discopt control2 transcription, no new audit or performance judgment',
    'run_id': 40771856920, 'source_and_profile': M['actual_run_metadata'], 'actual_BASE_identity': M['actual_BASE_identity'],
    'primary_origin_to_D2_full': M['full'], 'primary_origin_to_D2_all_finish_changes': M['finished_flips'],
    'primary_origin_to_D2_uncapped_costs': M['uncapped_all_class_raw_walls'],
    'primary_origin_to_D2_quality_summary': Q['summary'], 'primary_origin_to_D2_all37_directional_entries': entries,
    'all999_exact_primary_quality_rows': {'path': str(QFILE), 'sha256': sha(QFILE), 'key': 'all_rows'},
    'incumbent_appearances': {n: Q['all_rows'][n] for n in Q['incumbent_appearances']},
    'incumbent_disappearances': Q['incumbent_disappearances'], 'finite_bound_disappearances': Q['finite_bound_disappearances'],
    'separate_D1_to_D2_uncapped_costs': S, 'three_fresh_arm_context': M['three_fresh_arm_context'],
    'kan_primary_origin_pair_context': KAN_ORIGIN,
    'original848_exposure_screen': M['original_848_exposure_screen'],
    'prior_fixed3_context': M['fixed3_descriptive_context_metrics'], 'historical48_role': M['historical48_reference'],
    'operational_control_acceptance_only': ACCEPT,
    'recorded_temporal_context': TEMPORAL,
    'pair_boundary': 'Primary originBASE→D2=2over5/0severe; separateD1CAND→D2CAND=3over5/1severe. Primary quality37entries36cases never relabeled as supplemental pair.',
    'observation_count': {'origin_BASE': 1, 'D1_CAND': 1, 'D2_CAND': 1, 'admin_recovery': 0, 'repeated_BASE_copies': 0},
    'limits': 'No feature advice, old-decision rescore, matching noise reference, freeze, cause, distribution, independence or new experiment.',
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
inputs = [Path(__file__), MFILE, QFILE, SFILE, ACCEPTFILE,
          P / 'root-data-audit-receipt-v1.json', P / 'root-metrics-note-v1.md', P / 'root-evidence-index-v1.json',
          P / 'author-audit/facts.md', P / 'author-audit/audit-data.json', P / 'author-audit/data-audit-receipt-v1.json',
          P / 'author-audit/evidence-index.json', P / 'author-audit/all-adverse.md',
          P / 'author-audit/fresh-arm-context-addendum-v1.json', P / 'author-audit/fresh-arm-context-addendum-v1.md',
          P / 'independent-reader/receipt.json', P / 'author-quality-crosscheck-v1.json',
          P / 'original-848-exposure-screen-v1.txt', P / 'prior-fixed-context-selectors-v1.json',
          C / 'scheduling-transition/review-discopt-control2-actual-40771856920.json',
          C / 'supplementary-baseline-controls/discopt/measurement-epoch-control-1/40644002760/root-metrics-prejudgment-v1.json']
inputs.extend(Path(r['metadata_path']) for r in TEMPORAL[:3])
w = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline-control-2/40771856920')
inputs.extend(w / n for n in ['summary.json', 'instances.csv', 'report.md', 'run.json'])
outputs = [OUT / n for n in ['results.tex', 'summary.tex', 'timeline.tex', 'quality.tex', 'context.tex',
                            'origin-costs.tex', 'fresh-costs.tex', 'analysis.json']]
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External draft complete; independent printed/saved-value and prose peer pending',
    'run_id': 40771856920, 'input_hash_manifest': {str(p): sha(p) for p in inputs},
    'output_hash_manifest': {str(p): sha(p) for p in outputs}, 'integration_include_prefix': PREFIX,
    'primary_full': M['full'], 'primary_quality_summary': Q['summary'],
    'coverage_checks': {'full': 1609, 'assigned_raw_classes_not_replayed_here': 3218, 'primary_gains': 1,
                        'primary_losses': 0, 'primary_borderlines': 0, 'primary_wrong': 0, 'primary_errors': 0,
                        'primary_over5_costs': 2, 'primary_strict_severe': 0,
                        'primary_paired_limits': 999, 'with_feasible_reference': 957,
                        'primary_worse_incumbents': 4, 'primary_weaker_bounds': 33,
                        'primary_directional_entries': 37, 'primary_distinct_adverse_cases': 36,
                        'primary_incumbent_appearances': Q['incumbent_appearances'],
                        'primary_incumbent_disappearances': Q['incumbent_disappearances'],
                        'primary_lost_finite_bounds': Q['finite_bound_disappearances'],
                        'supplement_D1_to_D2_over5_costs': 3, 'supplement_D1_to_D2_strict_severe': 1,
                        'fixed_context_table_rows': 9, 'full_comparison_summary_rows': 3},
    'temporal_context': {'saved_windows': TEMPORAL, 'naive_timestamps_preserved': True,
                         'no_timezone_overlap_occupancy_or_cause_inferred': True},
    'objective_sense_authority': "Quality copies canonical all_rows[name]['sense'] directly with no default from reference availability.",
    'exact_values': {'path': str(OUT / 'analysis.json'), 'sha256': sha(OUT / 'analysis.json')},
    'three_observation_roles': analysis['observation_count'], 'pair_boundary': analysis['pair_boundary'],
    'operational_acceptance': {'path': str(ACCEPTFILE), 'sha256': sha(ACCEPTFILE), 'kind': ACCEPT['kind'],
                               'no_new_freeze_noise_reference_or_global_hold_release': not ACCEPT['new_freeze_noise_reference_or_global_hold_release']},
    'calculator_or_raw_audit_use': 'None: all metrics/labels/values transcribed from accepted saved records; no new class, gap-direction, SGM or raw classification calculation.',
    'causal_statistical_limits': analysis['limits'], 'peer_review': {'status': 'pending'},
    'actions': ['Read accepted saved audits, root metrics/quality, fixed context and separate fresh-CAND wall supplement',
                'Transcribe external TeX tables and exact saved values/checklist only'],
    'excluded_actions': ['Raw JSONL reading/reclassification', 'Source/proof/census work', 'Tests', 'Solves', 'Dispatch',
                         'Shared report edits', 'PDF build', 'Decision/default/tag/freeze/rescore changes'], 'findings': [],
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Discopt control 2 saved-data report checklist

This external packet describes accepted unchanged-source run 40771856920. It is not a feature/performance decision, matching noise reference, freeze, rescore or causal/statistical model.

| Comparison or record | Preserved scope |
|---|---|
| Primary origin BASE to D2 | Full 1609, finishes 609→610, sole clear MAXCSP gain; no loss, borderline, wrong or error |
| Primary actual costs | Both increases above 5s retained, with zero strict severe pairs |
| Primary quality | All 999 paired limits/957 references, 4 incumbent + 33 bound entries = 37 across 36 cases; oil overlaps |
| Primary availability | One incumbent appears, three disappear; 564→562; two finite bounds disappear |
| Separate D1 CAND to D2 CAND | All three increases above 5s retained; kan_peaks alone is severe; this is another denominator arm |
| Three fresh arms | Origin BASE once, original D1 CAND once, D2 CAND once; recovery and copied BASE add zero |
| Fixed contexts | Three prior outcome-selected names, all nine arm rows; no post-outcome new selector |
| Historical exposure | Original 848 screen stays descriptive, not a feature admission/activation cohort |
| Historical self | Old 48-worker data remains separate, not a fourth fresh 24-worker observation or calibrated noise |
| Data boundary | Final raw and ROOT DATA PASS used without replaying 3218 classifications; inherited four kills/unverified ball remain |
| Operational record | Completed control acceptance only; no release of other slots, new freeze or global hold release |

The eight preferred outputs contain self-contained result prose, four recorded temporal windows, three full-set comparison rows, nine fixed-context rows, both primary cost rows, all three supplemental cost rows, all 37 directional quality entries and exact saved analysis values. The intervening cardinality, concave-cardinality and constrained-counts run metadata and D2's naive timestamp strings remain explicit without inferred timezone, overlap, occupancy or cause. Quality objective senses come directly from canonical rows even when references are absent. `analysis.json` and the accepted quality packet preserve every missing/finite distinction and all 999 rows. Primary and supplemental pair roles remain separate throughout.

All tables transcribe saved records. No calculator, raw classification, source work, tests, solves, shared report edits or PDF build occurred. The report include prefix is `data/supplementary-baseline-controls/discopt-2-40771856920/`. Independent focused saved/printed review is pending.
''')
print(json.dumps({'inputs': len(inputs), 'outputs': checklist['output_hash_manifest'],
                  'checklist_json_sha256': sha(OUT / 'checklist.json')}, indent=2))
