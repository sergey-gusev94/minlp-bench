"""External LP-prework report transcription from accepted saved records."""
from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
P = C / 'lp-unused-prework'
R = P / 'root-metrics-40788712132'
AUDIT = P / 'decision-investigation/40788712132'
JD = C / 'campaign-adjudication/discopt-lp-unused-prework-40788712132'
OUT = C / 'scip-baseline-transition/report-preparation/discopt-lp-unused-prework-40788712132'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = R / 'root-metrics-prejudgment-v1.json'
QFILE = R / 'root-paired-limit-quality-v1.json'
JFILE = P / 'decision-delegated-final-40788712132-v1.json'
M = json.loads(MFILE.read_text()); Q = json.loads(QFILE.read_text()); J = json.loads(JFILE.read_text())
SCOREFILE = AUDIT / 'independent-reader/supporting-crosscheck.json'
SCORE = json.loads(SCOREFILE.read_text())['score_basis_addendum_to_sealed_DATA225a']
PREFIX = 'data/discopt-lp-unused-prework/local/decision-evidence/'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    return '---' if v is None or v == '' else format(float(v), f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:discopt-lp-prework-407887-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert J['accepted_recommendation'] == 'off' and J['numerical_default'] == 'on' and J['explicit_default_override']
assert J['full'] == M['full'] and J['prospective_cohort'] == M['prospective_cohort']
assert J['paired_limit_quality'] == Q['summary']
assert M['prospective_cohort']['selector']['count'] == 1609
assert M['prospective_cohort']['metrics']['counts'] == M['full']['counts']
assert len(Q['all_worse_incumbents']) == 5 and len(Q['all_weaker_bounds']) == 31 and len(Q['all_adverse_rows']) == 35
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s']) == 2
assert not M['uncapped_all_class_raw_walls']['strict_severe']

entries = []
for kind, key, value_key, gap_key in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'),
                                     ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_rows'][row['instance']]
        assert canonical['sense'] == row['sense']
        entries.append({'instance': row['instance'], 'sense': canonical['sense'], 'kind': kind,
                        'reference_primal': row['reference_primal'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value_key], 'cand_value': row['raw']['cand'][value_key],
                        'base_reference_gap': row[gap_key]['base'], 'cand_reference_gap': row[gap_key]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
(OUT / 'quality.tex').write_text(table(
    'All 36 directional adverse entries across 35 paired-limit cases: five worse incumbents and 31 weaker finite bounds, with oil in both groups. Every case belongs to the original conservative full coverage. Objective senses are copied directly from canonical saved rows. Reference is the feasible primal value; gaps use saved normalization. Exact source values remain in analysis.json.',
    'quality', r'@{}p{0.23\textwidth}clrrrrr@{}',
    'Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
    [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']), fmt(r['cand_value']),
      fmt(r['base_reference_gap'], 6), fmt(r['cand_reference_gap'], 6)] for r in entries]))

full = M['full']
(OUT / 'summary.tex').write_text(table(
    'Official rounded-CSV scores for the full set and its identical declared coverage. This single row describes the same 1609 observations; it is not two independent aggregates. Finished includes the unchanged one unverified result. Auxiliary precise-wall scores are kept separate.',
    'summary', r'@{}p{0.24\textwidth}rlrrrr@{}',
    'View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Full ratio & Common ratio',
    [['Full / same coverage', '1609', r'$609\to610$', fmt(full['sgm']['base'], 12), fmt(full['sgm']['cand'], 12),
      fmt(full['sgm_ratio'], 13), fmt(full['both_finished_sgm_ratio'], 13)]]))

controls = M['both_completed24_control_contexts']; flip = M['finished_flips'][0]
context = [
    {'label': 'Origin BASE', 'run_id': 40616068911, 'source': '874', 'finished': full['finished']['base'],
     'full_ratio': 1, 'common609_ratio': 1, 'maxcsp': flip['raw']['base']},
    {'label': 'D1 CAND', 'run_id': 40644002760, 'source': '874', 'finished': controls['D1_full_metrics']['finished']['cand'],
     'full_ratio': controls['D1_full_metrics']['sgm_ratio'], 'common609_ratio': controls['D1_full_metrics']['both_finished_sgm_ratio'],
     'maxcsp': controls['D1']['maxcsp']['raw']['cand']},
    {'label': 'D2 CAND', 'run_id': 40771856920, 'source': '874', 'finished': controls['D2']['full_metrics']['finished']['cand'],
     'full_ratio': controls['D2']['full_metrics']['sgm_ratio'], 'common609_ratio': controls['D2']['full_metrics']['both_finished_sgm_ratio'],
     'maxcsp': controls['D2']['maxcsp']['D2_CAND']},
    {'label': 'LP-prework CAND', 'run_id': 40788712132, 'source': 'd5fb', 'finished': full['finished']['cand'],
     'full_ratio': full['sgm_ratio'], 'common609_ratio': full['both_finished_sgm_ratio'], 'maxcsp': flip['raw']['cand']},
]
(OUT / 'control-context.tex').write_text(table(
    'Descriptive context against the same origin BASE. Each common-finished ratio uses the same 609 BASE finishes. Origin ratios of one are identities, not a measured self-comparison. The LP-prework row repeats the current observation, not an extra sample. Source abbreviations denote the full SHAs in the text.',
    'controls', r'@{}p{0.25\textwidth}lrrrrr@{}',
    'Measurement & Source & Finished & Full ratio & Common ratio & MAXCSP (s) & Nodes',
    [[r['label'] + ' ' + path(r['run_id']), r['source'], str(r['finished']), fmt(r['full_ratio'], 13),
      fmt(r['common609_ratio'], 13), fmt(r['maxcsp']['wall'], 11), fmt(r['maxcsp']['nodes'])] for r in context]))

(OUT / 'actual-costs.tex').write_text(table(
    'Both actual uncapped wall increases above five seconds. Both are normal limited returns and neither also exceeds twice BASE. All result classes remain in the scan; official score penalties do not cap these observed costs.',
    'costs', r'@{}p{0.28\textwidth}rrrrl@{}',
    'Instance & BASE (s) & CAND (s) & Increase (s) & Ratio & Nodes',
    [[path(r['instance']), fmt(r['base_wall'], 11), fmt(r['cand_wall'], 11), fmt(r['increase_seconds'], 10),
      fmt(r['ratio'], 9), fmt(r['raw']['base']['nodes']) + r'$\to$' + fmt(r['raw']['cand']['nodes'])]
     for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']]))

results = r'''\subsection{Final recommendation and completed comparison}

\textbf{Recommend OFF, overriding the numerical ON default.} Accepted
delegated judgment \texttt{dd47884d}, accepted-packet receipt
\texttt{d0681afa} and independent 32-check review \texttt{09681595}
bind this recommendation to run \texttt{40788712132}. The dependency
argument remains valid: the admitted LP consumer does not read the
discarded seed, while saved checks preserve LP data, owning options and
existing certificate verification. The branch switch remains off and
PR13 remains open and unmerged. This result changes no theory or source.

Candidate \path{d5fb5860f7352f14b4188de854523091c83e4589} uses the sole
option \path{DISCOPT_LP_UNUSED_PREWORK=1}. BASE is
\path{8740242d1688072bd9b444cc106a5b2370ccad86} with empty options.
The actual profile is harness \path{25583189}, full1609, 60 seconds,
24 workers, automatic placement, 16000\,MB and recipe \path{ef1da1dff85c}.
The recorded window is \path{2026-10-28T20:51:26.959983} to
\path{2026-10-28T21:38:02.165211}; naive timestamps are retained
without timezone conversion or inferred overlap, occupancy or cause.
Automatic placement does not establish physical affinity or isolation.
All1609 BASE raw objects and lines and16090 BASE/reference CSV fields
match the one origin BASE from \texttt{40616068911}, independently
checked by identity receipt \texttt{e3ada5fb}. Cached copies add no samples.

\subsection{Original conservative coverage and official timing scores}

The original declared coverage is all1609 full-set names, an
outcome-independent conservative superset for possible LP dispatch after
normalization or presolve. It includes every refusal, cost and adverse
row. It is not an admission or activation list. Full and coverage metrics
describe the same observations by construction, not independent samples.
The exact separately accumulated canonical metric fields remain retained;
any last-bit floating differences do not create another result set.

The separate original-source LP count is zero and its \path{source-lp.txt}
is empty. Neither makes the coverage empty nor excludes LP dispatch after
objective lowering, auxiliaries or presolve. No complete runtime LP-route
or whole-call trace is recorded. Zero original LP sources do not prove
global inactivity, zero overhead or absence of copied/internal routes.
Existing source/qualification and local evidence remain separate, without
a new census or source review here.

\input{INCLUDE_PREFIXsummary}

Verified solves change $608\to609$. Including the same one unverified
result, finishes change $609\to610$ and limits $1000\to999$.
There are zero wrong and error results in both arms, with no lost finish
or borderline flip. Official scores use rounded CSV walls,60 seconds for
each unfinished result and a one-second shift removed before division.
Full shifted time is $21.9987828741\to21.9938979239$ seconds, ratio
$0.9997779445227215$. The609 common finishes give
$3.6355079440\to3.6350927954$ seconds, ratio $0.9998858072562257$.
These are tiny descriptive timing improvements, retained in the final
decision rather than called an absence of any aggregate improvement.

The sealed independent raw-reader's auxiliary precise-wall ratios are
$0.9997926159625521$ and $0.9999329231578197$. Their basis differs from
the official rounded-CSV scores. The supporting score-basis addendum
preserves those earlier auxiliary fields without substituting them for
the decision metrics. Raw cost and severe checks use precise uncapped
walls. This basis distinction is not a classification discrepancy or
another independent measurement.

\subsection{Sole gained finish and unchanged-source controls}

\path{maxcsp-geo50-20-d4-75-36} is the sole clear gained finish and is
\emph{within} the original all1609 coverage. Origin BASE is a normal
limited return at $61.248663177$ seconds, without incumbent or bound and
with zero nodes. CAND reports optimal at $44.773625102$ seconds and one
node, objective zero and bound $-1.007105427357608\,10^{-12}$ against
saved primal/dual zero. It is below55 seconds, so the gain is clear and
stays in both full and same-coverage totals.

\input{INCLUDE_PREFIXcontrol-context}

Both unchanged-source controls finish MAXCSP with the same reported
optimal status, objective, bound and one node: D1 at $44.670272084$
seconds and D2 at $44.721387898$. This outcome-selected context weakens
the gain as evidence for enabling LP prework; it proves neither zero
effect, nonactivation, identical execution nor a timing cause. The controls
do not replace this feature measurement or create a positive subset.

The three fresh baseline arms are origin BASE, original D1 CAND
\texttt{40644002760} and D2 CAND \texttt{40771856920}, each counted
once. Administrative recovery \texttt{40655812264} adds no observation.
The origin run's feature CAND and current feature CAND are not baseline
replicates. Historical48-worker self \texttt{40441271447} remains a
separate profile, not the actual24-worker BASE or a matching-profile
variation distribution. No independence, confidence interval, unique
scheduling cause or older-decision rescore is inferred.

\subsection{Every actual wall cost}

No precise wall pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and
$t_{\rm CAND}-t_{\rm BASE}>5$ seconds. Both increases above five
seconds remain explicit:

\input{INCLUDE_PREFIXactual-costs}

Both are normal limited returns. \path{edgecross24-057} retains no
incumbent, two nodes and bound $3.999999999994982$;
\path{mpbp_07} retains no incumbent, three nodes and bound
$5279.435379698224$. The second unchanged-source control also has costs
above five seconds on these names. That context explains neither this
candidate's costs nor the controls' costs, and does not prove absent
feature overhead. Matching selected counters does not establish identical
execution. The scoring charge does not erase the elapsed increases.

\subsection{Paired-limit quality and complete directional losses}

There are999 paired limits,957 with a known feasible reference.
Parsed incumbents fall $564\to560$. Mean final gap worsens
$0.818454774004\to0.818793315082$ and mean primal-reference gap
$0.463066207814\to0.465510424110$; mean dual-reference gap improves
$0.700763295198\to0.699951059868$. Incumbents improve, worsen,
match or are missing in both on $4/5/555/435$ cases; bounds on
$40/31/668/260$ cases.

Five worse-incumbent and31 weaker-bound entries overlap on \path{oil}:
36 directional entries across35 distinct cases. Every entry is in the
original coverage and retained in Table~\ref{tab:discopt-lp-prework-407887-quality},
using canonical objective senses, reference values, actual results and
saved normalized gaps. The exact packet preserves all999 rows, including
other gap changes, statuses, nodes and processes. This directional union
does not enumerate every possible adverse gap category.

Incumbents disappear on \path{kan_r3_h1_n4}, \path{oil},
\path{p_ball_30b_10p_2d_m} and \path{sfacloc1_4_80}; none appears.
The fifth worse incumbent, \path{sfacloc1_3_80}, remains finite,
increasing $8.532742949476514\to8.77202191785124$ against reference
$8.523067051$. The four disappearances explain the net availability loss
of four. All retain finite bounds, including zero for
\path{sfacloc1_4_80}. Oil also weakens its bound, accounting for the
one overlap rather than another instance.

No finite bound disappears; all31 weaker bounds remain finite and have
known feasible references. \path{autocorr_bern50-38} gains a finite bound
$-8708688.000000006$ from absence. Finite zero, missing data and a gap
of one retain different meanings. The improved dual mean does not imply
uniform quality improvement or identify any individual cause.

\input{INCLUDE_PREFIXquality}

\subsection{Final OFF override and retained data qualifications}

The numerical ON default follows the bounded correctness gate, no lost
finish or strict severe slowdown, net gain of one and full ratio below
$1.01$. The accepted final judgment overrides it to OFF: the observed
timing changes are tiny, the controls also attain the sole gained finish,
and remaining eligible setup savings are limited by work already absent
from the baseline. LP convexity work has already been removed, while
trivial-primal preparation is off under the measured defaults. This
candidate mainly avoids QUBO gate/import work on eligible LP routes.
Archived larger LP speedups cannot be credited to this candidate again.

The valid dependency argument and existing source checks remain retained.
Scalar records do not establish complete runtime reachability or explain
individual timing and quality changes. Existing qualification and these
data expose no concrete implementation defect or supported substantial
speed revision. The accepted decision keeps the revision switched off and
unmerged, without a speculative route/policy change, variant or experiment.

Primary DATA receipt \texttt{cbf48387}, independent full reader
\texttt{225a11dc}, supporting author receipt \texttt{ac6da5aa} and
ROOT receipt \texttt{590bf931} retain their distinct roles. This report
does not repeat their3218-record raw classification. Each arm has1605
normal zero returns and the same four return-code-$-9$ kills:
\path{acopf_caseactivsg70k_qcqp}, \path{autocorr_bern30-30},
\path{watercontamination0202} and \path{watercontamination0303}.
All remain limited. The first retains parsed time-limit status before
the kill; the other three lack parsed status. Warnings and partial output
do not establish a finish.

\path{ball_mk4_15} remains unverified infeasible in both arms, with no
reference primal and finite reference dual $58.828859$; these references
do not confirm infeasibility. Version/concurrency markers are consistency
checks, not unique source identity. Complete ordinary logs, original final
points and whole-call telemetry are unavailable. Bounded DATA PASS is
neither fresh point-feasibility certification nor global correctness.
Original coverage, controls, prior judgments and historical SCIP epochs
remain unchanged. This recommendation makes no default flip, tag, freeze,
merge or scheduling action and no combined-feature or distribution claim.
'''.replace('INCLUDE_PREFIX', PREFIX)
# Keep prose readable while preserving the exact saved numeric values.
for before, after in [('full1609','all 1609 instances'),('All1609','All 1609'),('and16090','and 16090'),
                      ('all1609','all 1609'),('walls,60','walls, 60'),('The609','The 609'),('below55','below 55'),
                      ('Historical48-worker','Historical 48-worker'),('actual24-worker','actual 24-worker'),
                      ('are999','are 999'),('limits,957','limits, 957'),('and31','and 31'),('across35','across 35'),
                      ('all999','all 999'),('all31','all 31'),('their3218','their 3218'),('has1605','has 1605')]:
    results = results.replace(before, after)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External saved-value LP-unused-prework final-decision report transcription, no new data/source audit',
    'run_id': 40788712132, 'recommendation': 'off', 'numerical_default': 'on', 'explicit_default_override': True,
    'accepted_final_judgment': {'path': str(JFILE), 'sha256': sha(JFILE), 'judgment': J['judgment'],
                              'used_runs': J['used_runs'], 'used_run_roles': J['used_run_roles']},
    'official_full_CSV_metrics': M['full'], 'original_all1609_prospective_coverage': M['prospective_cohort'],
    'full_coverage_identity_note': 'Same declared names and observations; retain both separately computed canonical floating fields without overwriting either for last-bit differences.',
    'official_and_auxiliary_precision_roles': SCORE,
    'source_and_profile': M['actual_run_metadata'], 'actual_BASE_identity': M['actual_BASE_identity'],
    'all_finish_changes': M['finished_flips'], 'all_uncapped_actual_costs': M['uncapped_all_class_raw_walls'],
    'paired_limit_summary': Q['summary'], 'all36_directional_entries': entries,
    'all999_saved_quality_rows': {'path': str(QFILE), 'sha256': sha(QFILE), 'key': 'all_rows'},
    'incumbent_appearances': Q['incumbent_appearances'], 'incumbent_disappearances': Q['incumbent_disappearances'],
    'finite_bound_disappearances': Q['finite_bound_disappearances'], 'completed_control_contexts': controls,
    'four_displayed_context_rows': context, 'historical48_role': M['historical48_reference'],
    'accepted_source_opportunity_scope': J['source_opportunity_assessment'],
    'limits': 'Original full coverage remains coverage, sourceLP0 does not establish inactivity; no causal/statistical/model/source-default changes or old-decision rescore.',
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
inputs = [Path(__file__), MFILE, QFILE, JFILE, SCOREFILE,
          JD / 'accepted-final-packet-v1.json', JD / 'judgment-narrative-v1.md', JD / 'review-independent-v1.json',
          R / 'root-data-audit-receipt-v1.json', R / 'root-metrics-note-v1.md', R / 'root-evidence-index-v1.json',
          R / 'cohort-selector-v1.json', R / 'prospective-coverage-superset-v1.txt', R / 'prospective-manifest-v1.json',
          AUDIT / 'author-audit/facts.md', AUDIT / 'author-audit/audit-data.json', AUDIT / 'author-audit/data-audit-receipt-v1.json',
          AUDIT / 'author-audit/audit-receipt.json', AUDIT / 'author-audit/evidence-index.json', AUDIT / 'author-audit/all-adverse.md',
          AUDIT / 'independent-reader/data-receipt-v1.json', AUDIT / 'independent-reader/supporting-receipt-v1.json',
          C / 'scheduling-transition/review-discopt-lp-actual-40788712132.json',
          Path(controls['D1']['control_snapshot']), Path(controls['D2']['snapshot']), Path(controls['D2']['DATA_receipt'])]
w = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-lp-unused-prework')
inputs.extend(w / '40788712132' / n for n in ['summary.json', 'instances.csv', 'report.md', 'run.json'])
inputs.append(w / 'declaration/affected.txt')
if (P / 'source-lp.txt').exists(): inputs.append(P / 'source-lp.txt')
outputs = [OUT / n for n in ['results.tex','summary.tex','quality.tex','control-context.tex','actual-costs.tex','analysis.json']]
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External final-decision draft; focused independent saved/printed review pending', 'run_id': 40788712132,
    'recommendation': 'off', 'numerical_default': 'on', 'explicit_default_override': True,
    'accepted_final_judgment': analysis['accepted_final_judgment'],
    'input_hash_manifest': {str(p):sha(p) for p in inputs}, 'output_hash_manifest': {str(p):sha(p) for p in outputs},
    'integration_include_prefix': PREFIX, 'official_full_CSV_metrics': M['full'], 'quality_summary': Q['summary'],
    'coverage_checks': {'original_declared_names':1609,'mandatory_full':1609,'coverage_equals_full_observations':True,
                        'independent_second_observation':False,'original_source_LP_count':0,'source_LP0_is_not_coverage_or_runtime_inactivity':True,
                        'gains':1,'losses':0,'borderlines':0,'wrong':0,'error':0,'actual_over5_costs':2,'strict_severe':0,
                        'paired_limits':999,'known_feasible_references':957,'worse_incumbents':5,'weaker_bounds':31,
                        'directional_entries':36,'distinct_cases':35,'overlap':['oil'],
                        'incumbent_appearances':[],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':[]},
    'objective_sense_authority':"Every quality entry copies canonical all_rows[name]['sense'] directly; all36 directional entries have saved feasible references.",
    'precision_roles':J['precision_roles'],'auxiliary_score_record':{'path':str(SCOREFILE),'sha256':sha(SCOREFILE),'key':'score_basis_addendum_to_sealed_DATA225a'},
    'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},
    'source_scope':'Transcribe accepted dependency/savings limitation only. Baseline convexity work already absent and default trivial-primal off; remaining QUBO gate/import cannot inherit archived larger gains.',
    'new_audits_or_calculator':'None; all labels, directions and statistics copied from accepted saved records; no raw3218, source/census, gap or SGM reconstruction.',
    'peer_review':{'status':'pending'},'actions':['Read saved finalDATA/metrics/quality/accepted judgment/precision addendum/control records','Write external results/tables/analysis/checklist'],
    'excluded_actions':['Shared edits','Raw3218 audit','Source/theory/variant/census work','Tests','Solves','Rerun','PDF build','New feature/default/tag/freeze/merge/scheduling action'],'findings':[],
}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Discopt LP unused prework final saved-data packet

The accepted delegated decision is OFF, explicitly overriding numerical ON: canonical dd47884d, accepted packet d0681afa and independent 32-check receipt09681595. This writer transcribes that accepted recommendation without a new source or performance judgment.

| Required record | Preserved scope |
|---|---|
| Comparison | d5fb versus BASE874, sole LP-prework switch; full1609/full60/24 automatic/16000MB/harness255 |
| Original coverage | All1609 conservative names, same full observations, not independent; separate originalLP0 does not prove global inactivity |
| Official results |609→610, solely MAXCSP within coverage; official rounded-CSV ratios0.9997779445227215/common0.9998858072562257 |
| Precision roles | Sealed precise-wall auxiliary scores remain separate, not replacements for official CSV scores |
| Controls | D1/D2 attain same MAXCSP tuple; originBASE once/recovery zero; no unique effect or calibrated noise estimate |
| All quality |5 incumbent+31 bound entries=36 across35 cases, oil overlap;4 incumbent disappearances/no appearances/no lost bounds |
| All costs | Both actual increases above5s, no strict severe; counters do not establish execution or timing cause |
| Remaining work | Accepted limited QUBO gate/import scope; baseline already omits convexity and default trivial seed; no recredit of archived LP gains |
| Qualifications |4 kills per arm/unverified ball retained; final DATA bounded, no original-point/globalcorrectness proof |

The six preferred outputs preserve the complete directional adverse table, both actual cost rows, four descriptive control rows, one full/same-coverage summary row and exact saved values. Both M.full and M.prospective_cohort are retained separately in analysis.json, including last-bit floating differences from the same names. Every999 quality row remains bound to the canonical source packet. Official and auxiliary score bases have explicit separate fields.

The report include prefix is `data/discopt-lp-unused-prework/local/decision-evidence/`. No source/theory/census work, variant, rerun, raw3218 audit, tests, solves, shared edit or PDF build occurred. Focused independent saved/printed and accepted-decision prose review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
