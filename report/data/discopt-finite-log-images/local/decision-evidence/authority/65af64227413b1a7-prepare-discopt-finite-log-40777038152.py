"""Report transcription from final saved DATA and accepted judgment records."""
from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
P = C / 'finite-log/discopt'
R = P / 'root-metrics-40777038152'
AUDIT = P / 'decision-investigation/40777038152'
OUT = C / 'scip-baseline-transition/report-preparation/discopt-finite-log-40777038152'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = R / 'root-metrics-prejudgment-v1.json'
QFILE = R / 'root-paired-limit-quality-v1.json'
M = json.loads(MFILE.read_text())
Q = json.loads(QFILE.read_text())
JFILE = P / 'decision-delegated-final-40777038152-v1.json'
J = json.loads(JFILE.read_text())
JDIR = C / 'campaign-adjudication/discopt-finite-log-40777038152'
PREFIX = 'data/discopt-finite-log-images/local/decision-evidence/'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    return '---' if v is None or v == '' else format(float(v), f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:discopt-finite-log-407770-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert M['recommendation'] is None
assert J['accepted_recommendation'] == 'off' and J['numerical_default'] == 'on' and J['explicit_default_override']
assert J['full'] == M['full'] and J['prospective_cohort'] == M['prospective_cohort']
assert J['paired_limit_quality'] == Q['summary']
assert M['prospective_cohort']['selector']['count'] == 0
assert M['prospective_cohort']['metrics']['sgm_ratio'] is None
assert len(Q['all_worse_incumbents']) == 4 and len(Q['all_weaker_bounds']) == 35
assert len(Q['all_adverse_rows']) == 39
assert not ({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']})
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s']) == 3
assert not M['uncapped_all_class_raw_walls']['strict_severe']

entries = []
for kind, key, value_key, gap_key in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'),
                                     ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_rows'][row['instance']]
        assert row['sense'] == canonical['sense']
        entries.append({'instance': row['instance'], 'sense': canonical['sense'], 'kind': kind,
                        'reference_primal': row['reference_primal'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value_key], 'candidate_value': row['raw']['cand'][value_key],
                        'base_reference_gap': row[gap_key]['base'], 'candidate_reference_gap': row[gap_key]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
(OUT / 'quality.tex').write_text(table(
    'All 39 directional adverse entries across 39 paired-limit cases: four worse incumbents and 35 weaker bounds, without overlap. All are outside the original empty cohort. Objective senses come directly from canonical saved rows. Reference is the feasible primal value; normalized reference gaps are shown where known. A dash denotes missing data. Exact values remain in analysis.json.',
    'quality', r'@{}p{0.23\textwidth}clrrrrr@{}',
    'Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
    [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']),
      fmt(r['candidate_value']), fmt(r['base_reference_gap'], 6), fmt(r['candidate_reference_gap'], 6)] for r in entries]))

full = M['full']
(OUT / 'summary.tex').write_text(table(
    'Saved full-set results and the unchanged empty prospective cohort. Finished includes solved and unverified. Shifted times use the recorded rounded-CSV rule. N/A is undefined for an empty cohort, not zero or one. No historical self/noise row is substituted.',
    'summary', r'@{}p{0.22\textwidth}rlrrrr@{}',
    'View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Full ratio & Common ratio',
    [['Full', '1609', r'$609\to610$', fmt(full['sgm']['base'], 12), fmt(full['sgm']['cand'], 12),
      fmt(full['sgm_ratio'], 13), fmt(full['both_finished_sgm_ratio'], 13)],
     ['Original cohort', '0', r'$0\to0$', 'N/A', 'N/A', 'N/A', 'N/A']]))

controls = M['both_completed24_control_contexts']
flip = M['finished_flips'][0]
d1 = controls['D1']['maxcsp']['raw']['cand']
d2 = controls['D2']['maxcsp']['D2_CAND']
context = [
    {'label': 'Origin BASE', 'run_id': 40616068911, 'source': '874', 'finished': full['finished']['base'],
     'full_ratio_to_origin': 1, 'common609_ratio_to_origin': 1, 'maxcsp': flip['raw']['base']},
    {'label': 'D1 CAND', 'run_id': 40644002760, 'source': '874', 'finished': controls['D1_full_metrics']['finished']['cand'],
     'full_ratio_to_origin': controls['D1_full_metrics']['sgm_ratio'],
     'common609_ratio_to_origin': controls['D1_full_metrics']['both_finished_sgm_ratio'], 'maxcsp': d1},
    {'label': 'D2 CAND', 'run_id': 40771856920, 'source': '874', 'finished': controls['D2']['full_metrics']['finished']['cand'],
     'full_ratio_to_origin': controls['D2']['full_metrics']['sgm_ratio'],
     'common609_ratio_to_origin': controls['D2']['full_metrics']['both_finished_sgm_ratio'], 'maxcsp': d2},
    {'label': 'Finite-log CAND', 'run_id': 40777038152, 'source': 'fb07', 'finished': full['finished']['cand'],
     'full_ratio_to_origin': full['sgm_ratio'], 'common609_ratio_to_origin': full['both_finished_sgm_ratio'],
     'maxcsp': flip['raw']['cand']},
]
(OUT / 'control-context.tex').write_text(table(
    'Descriptive context against the same fixed origin BASE. The 609 common finishes are the same reference set for these recorded rows. Origin ratios of one are identities, not a measured self-comparison. The finite-log row repeats the current observation, not another sample. Sources 874 and fb07 denote the full baseline and candidate SHAs stated in the text.',
    'controls', r'@{}p{0.25\textwidth}lrrrrr@{}',
    'Measurement & Source & Finished & Full ratio & Common ratio & MAXCSP (s) & Nodes',
    [[r['label'] + ' ' + path(r['run_id']), r['source'], str(r['finished']), fmt(r['full_ratio_to_origin'], 13),
      fmt(r['common609_ratio_to_origin'], 13), fmt(r['maxcsp']['wall'], 11), fmt(r['maxcsp']['nodes'])] for r in context]))

(OUT / 'actual-costs.tex').write_text(table(
    'Every actual uncapped wall increase above five seconds. All three are normal limited returns; none also exceeds twice BASE. Limits and killed records remain in the all-class scan, and the 60-second scoring charge does not erase actual cost.',
    'costs', r'@{}p{0.28\textwidth}rrrrl@{}',
    'Instance & BASE (s) & CAND (s) & Increase (s) & Ratio & Nodes',
    [[path(r['instance']), fmt(r['base_wall'], 11), fmt(r['cand_wall'], 11), fmt(r['increase_seconds'], 10),
      fmt(r['ratio'], 9), fmt(r['raw']['base']['nodes']) + r'$\to$' + fmt(r['raw']['cand']['nodes'])]
     for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']]))

results = r'''\subsection{Final recommendation and completed comparison}

Run \texttt{40777038152} compares Discopt finite-log candidate
\path{fb07c4b8fa65517722616e3d56b06ec6d22518a8}, with the sole option
\path{DISCOPT_FINITE_LOG_IMAGES=1}, against baseline
\path{8740242d1688072bd9b444cc106a5b2370ccad86} with empty options.
The full raw and independent ROOT data reviews pass within their recorded
scalar, reference, class, process and provenance contract.
\textbf{Recommend OFF, overriding the numerical ON default.} The accepted
delegated final judgment \texttt{4f6f45be}, accepted-packet receipt
\texttt{12e630f8}, final narrative \texttt{6a3de2b1} and independent
31-check review \texttt{4124caca} bind this recommendation to the completed
data. The switch remains off and PR12 remains open and unmerged. The
mathematical method and existing source qualification remain valid;
earlier decisions and the immutable predecision metrics are retained.

The actual profile is harness \path{25583189}, all 1609 instances,
60 seconds, 24 workers, automatic placement and 16000\,MB, recipe
\path{ef1da1dff85c}. The recorded execution window is
\path{2026-10-28T18:48:49.193786} to
\path{2026-10-28T19:35:25.964902}; these naive timestamp strings are
retained without timezone conversion or inferred overlap, occupancy or
cause. All 1609 BASE objects and lines and all 16090 BASE/reference CSV
fields match one origin BASE from \texttt{40616068911}, as separately
checked by identity receipt \texttt{bc763a2c}. Cached copies do not create
new observations. Automatic placement does not establish observed
affinity, isolation or identical machine activity.

\subsection{Full outcomes and the original empty cohort}

The exact original affected declaration is empty. Affected shifted times,
common-finished and noise ratios remain N/A/null, not zero or one. No
full-1609 affected list or post-outcome positive subset replaces it.
All 1609 measured cases remain mandatory primary scope, including costs,
refusals, killed records and adverse quality changes. Existing source,
proof, qualification and local activation evidence remain separate; no
source or census work is repeated here.

\input{INCLUDE_PREFIXsummary}

Verified solves increase $608\to609$. Including the same one unverified
result, finishes increase $609\to610$ and limits change $1000\to999$.
Both arms have zero wrong and error results, with no lost finish or
borderline flip. Rounded CSV walls, a one-second shift removed before
division, and 60 seconds for every unfinished result give full shifted
time $21.9987828741\to22.0113374406$ seconds, ratio
$1.000570693685$. The 609 common finishes give
$3.6355079440\to3.6443931797$ seconds, ratio $1.002444014929$.
Both timing ratios are slightly above one; the gain and costs remain
recorded in the final recommendation.

\subsection{The sole gain and completed baseline-control context}

\path{maxcsp-geo50-20-d4-75-36} is the sole clear gained finish,
outside the original empty cohort. Origin BASE is a normal limited return
at $61.248663177$ seconds, with no incumbent or bound and zero nodes.
Finite-log CAND reports optimal at $44.728398882$ seconds and one node,
objective zero and bound $-1.007105427357608\,10^{-12}$, against saved
primal/dual zero. The finished arm is below 55 seconds, so the gain is
clear under the recorded rule and stays in every full-set total.

\input{INCLUDE_PREFIXcontrol-context}

Both completed unchanged-source controls also finish MAXCSP: D1 at
$44.670272084$ seconds and D2 at $44.721387898$, with the same reported
optimal status, objective, bound and one node. This is outcome-selected
descriptive context, not a prospective positive subset, activation
certificate or feature-effect estimate. It establishes neither identical
execution, zero feature effect nor a timing cause. The context table
retains the slight full and common timing differences without a calibrated
noise estimate, distribution or statistical-independence claim.

The three fresh baseline arms are origin BASE, original D1 CAND
\texttt{40644002760}, and D2 CAND \texttt{40771856920}. Each counts
once. D1's administrative recovery \texttt{40655812264} adds no
measurement. Neither origin run's feature CAND nor this finite-log CAND
is a baseline replicate. Historical 48-worker self-comparison
\texttt{40441271447} remains a separate profile, not the actual 24-worker
BASE, a fourth fresh baseline arm or a source/profile guard bypass.
No older judgment is rescored.

\subsection{All actual elapsed costs}

The precise uncapped wall scan covers every result class. No pair meets
both $t_{\rm CAND}>2t_{\rm BASE}$ and
$t_{\rm CAND}-t_{\rm BASE}>5$ seconds. All three increases above
five seconds remain explicit:

\input{INCLUDE_PREFIXactual-costs}

\path{ndcc16persp} takes about 24.18 seconds longer and also loses its
parsed incumbent $135.248555584$, against feasible reference
$113.5459483$. It retains three nodes and unchanged finite lower bound
$43.834080298519936$. \path{faclay70} retains zero nodes and no
incumbent or bound. \path{mpbp_07} retains three nodes, no incumbent
and bound $5279.435379698224$. All three are normal limited returns.
Equal selected counters do not establish identical execution or explain
the timing. The scoring charge does not erase these actual costs, and
no feature or hardware cause is assigned.

\subsection{Paired-limit quality and all directional adverse entries}

There are 999 paired limits, 957 with a known feasible reference.
Parsed incumbents fall $564\to562$.
Mean final gap worsens $0.818454774004\to0.818620055111$ and mean
primal-reference gap worsens $0.463066207814\to0.463783545016$;
mean dual-reference gap improves $0.700763295198\to0.699809973217$.
Incumbents improve, worsen, match or are missing in both on
$8/4/553/434$ cases; bounds on $52/35/653/259$ cases.

Four worse-incumbent and 35 weaker-bound cases have no overlap, giving
39 directional entries across 39 distinct cases.
Table~\ref{tab:discopt-finite-log-407770-quality} retains every entry,
with objective sense copied directly from the canonical saved row, actual
values and reference gaps where known. All are outside the empty declared
cohort and remain primary. The exact saved packet preserves all 999 rows,
including other gap changes, statuses, process fields and nodes. This
directional union does not list every possible adverse gap category.

Incumbents disappear on \path{kan_r3_h1_n4}, \path{ndcc16persp} and
\path{sfacloc1_4_80}. The fourth worse incumbent,
\path{sfacloc1_3_80}, remains finite, increasing
$8.532742949476514\to8.77202191785124$ against reference
$8.523067051$. An incumbent appears on \path{sepasequ_complex}, reaching
$490.1454315007419$ against reference $368.7616155$.
Three disappearances and one appearance explain the net loss of two.
All lost-incumbent cases retain finite lower bounds, including zero for
\path{sfacloc1_4_80}. Missing an incumbent is distinct from missing a bound.

Only \path{autocorr_bern35-35fix} loses a finite bound,
$-1479592.0000000007\to$ missing. The other 34 weaker bounds remain
finite. Of 35 weaker-bound cases, 34 have a feasible reference;
\path{mpbp_33} has none, and its reference gaps remain absent.
Its canonical sense is maximization, so the increased finite upper bound
is weaker despite missing reference values. \path{waterno2_24}'s newly
available near-zero bound is finite, not missing. Finite zero, absence
and a gap equal to one remain different facts. The improved mean dual gap
does not establish uniform quality improvement or explain an individual loss.

\input{INCLUDE_PREFIXquality}

\subsection{Completed data checks and final decision limits}

Final primary DATA receipt \texttt{1b8da9ce}, independent full reader
\texttt{255c7e0f} and ROOT receipt \texttt{9f4028d4} complete the saved
data review. This report does not repeat their 3218-record classification.
Each arm has 1605 normal zero returns and the same four return-code-$-9$
kills: \path{acopf_caseactivsg70k_qcqp}, \path{autocorr_bern30-30},
\path{watercontamination0202} and \path{watercontamination0303}.
All remain limited. The first retains a parsed time-limit status before
the kill; the other three lack parsed status. Warnings and partial output
do not establish a finish.

\path{ball_mk4_15} remains unverified infeasible in both arms, with no
reference primal and finite reference dual $58.828859$; these references
do not confirm infeasibility. Version/concurrency markers are consistency
checks, not unique source identity. Complete ordinary stdout, original
final points and whole-call telemetry are unavailable. Bounded scalar and
reference DATA PASS is not a fresh point-feasibility or global solver
correctness proof.

The numerical ON default follows the bounded correctness gate, no lost
finish or strict severe slowdown, the net gain of one and full ratio below
$1.01$. The accepted final judgment explicitly overrides it to OFF:
there is no aggregate timing gain, and both controls attain the same sole
gained finish without finite-log. The original empty cohort stays empty;
all three actual costs and 39 adverse cases remain charged. The controls
weaken the gained finish as enabling evidence without proving zero effect,
nonactivation or a timing cause.

The saved original-source census records zero admissions among 454
checked sources and 1155 header skips. It is bounded recognition evidence,
not exhaustive runtime telemetry, zero overhead or a new affected subset.
Existing source reviews and bounded original-source evidence expose no
concrete implementation defect or supported substantial speed revision.
The accepted decision therefore preserves the method switched off without
a speculative admission/resource-policy change, source variant or repeat
experiment. Scalar records leave individual cost causes unknown.

The final recommendation changes no source/theory text, original
declaration, control or prior judgment. Failed and repaired SCIP source
epochs remain unchanged. It establishes no calibrated noise model,
statistical independence, distribution or unique cause, and performs no
default flip, tag, freeze, merge or scheduling action. Only narrative-v2
is final; the earlier unpublished formatting draft is not another event.
'''.replace('INCLUDE_PREFIX', PREFIX)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External saved-value finite-log report with accepted delegated final judgment; no new raw audit or metric reconstruction',
    'run_id': 40777038152, 'final_judgment': 'accepted delegated OFF overriding numerical ON', 'recommendation': 'off',
    'accepted_judgment': {'path': str(JFILE), 'sha256': sha(JFILE), 'numerical_default': J['numerical_default'],
                           'accepted_recommendation': J['accepted_recommendation'], 'explicit_default_override': J['explicit_default_override'],
                           'judgment': J['judgment'], 'used_runs': J['used_runs'], 'used_run_roles': J['used_run_roles']},
    'source_and_profile': M['actual_run_metadata'], 'actual_BASE_identity': M['actual_BASE_identity'],
    'full': M['full'], 'original_empty_prospective_cohort': M['prospective_cohort'],
    'all_finish_changes': M['finished_flips'], 'all_actual_wall_costs': M['uncapped_all_class_raw_walls'],
    'paired_limit_summary': Q['summary'], 'all39_directional_entries': entries,
    'all999_saved_quality_rows': {'path': str(QFILE), 'sha256': sha(QFILE), 'key': 'all_rows'},
    'incumbent_appearances': {n: Q['all_rows'][n] for n in Q['incumbent_appearances']},
    'incumbent_disappearances': Q['incumbent_disappearances'], 'finite_bound_disappearances': Q['finite_bound_disappearances'],
    'completed_control_contexts': controls, 'four_displayed_context_rows': context,
    'historical48_reference_role': M['historical48_reference'],
    'baseline_observation_roles': {'origin_BASE': 1, 'D1_CAND': 1, 'D2_CAND': 1, 'admin_recovery': 0, 'repeated_cached_BASE': 0,
                                  'current_feature_CAND_is_baseline_replicate': False},
    'limitations': 'Empty cohort stays empty/N_A. Accepted final OFF is transcribed, not inferred by this writer. No activation certificate, unique cause, matching noise reference, independence/distribution, old-decision rescore or freeze.',
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
inputs = [Path(__file__), MFILE, QFILE, R / 'root-data-audit-receipt-v1.json', R / 'root-metrics-note-v1.md',
          R / 'root-evidence-index-v1.json', R / 'prospective-affected-empty-v1.txt', R / 'cohort-selector-v1.json',
          R / 'prospective-manifest-v1.json', R / 'author-quality-crosscheck-v1.json',
          AUDIT / 'author-audit/facts.md', AUDIT / 'author-audit/audit-data.json', AUDIT / 'author-audit/data-audit-receipt-v1.json',
          AUDIT / 'author-audit/evidence-index.json', AUDIT / 'author-audit/all-adverse.md', AUDIT / 'independent-reader/data-receipt-v1.json',
          C / 'scheduling-transition/review-discopt-finite-log-actual-40777038152.json',
          Path(controls['D1']['control_snapshot']), Path(controls['D2']['snapshot']), Path(controls['D2']['DATA_receipt'])]
inputs.extend([JFILE, JDIR / 'accepted-final-packet-v1.json', JDIR / 'judgment-narrative-v2.md', JDIR / 'review-independent-v1.json'])
w = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-finite-log-images')
inputs.extend(w / '40777038152' / n for n in ['summary.json', 'instances.csv', 'report.md', 'run.json'])
inputs.append(w / 'declaration/affected.txt')
outputs = [OUT / n for n in ['results.tex', 'summary.tex', 'quality.tex', 'control-context.tex', 'actual-costs.tex', 'analysis.json']]
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External final-decision draft; focused independent saved/printed review pending',
    'run_id': 40777038152, 'final_judgment': 'accepted delegated OFF overriding numerical ON', 'recommendation': 'off',
    'accepted_final_judgment': analysis['accepted_judgment'],
    'input_hash_manifest': {str(p): sha(p) for p in inputs}, 'output_hash_manifest': {str(p): sha(p) for p in outputs},
    'integration_include_prefix': PREFIX, 'full': M['full'], 'quality_summary': Q['summary'],
    'coverage_checks': {'full': 1609, 'assigned_raw_classes_not_replayed': 3218, 'original_affected_count': 0,
                        'affected_SGM_common_noise_ratios': None, 'gains': 1, 'losses': 0, 'borderline_flips': 0,
                        'wrong': 0, 'error': 0, 'strict_severe': 0, 'all_actual_over5_costs': 3,
                        'paired_limits': 999, 'known_feasible_references': 957, 'worse_incumbents': 4,
                        'weaker_bounds': 35, 'directional_entries': 39, 'distinct_cases': 39, 'directional_overlap': 0,
                        'incumbent_appearances': Q['incumbent_appearances'], 'incumbent_disappearances': Q['incumbent_disappearances'],
                        'finite_bound_disappearances': Q['finite_bound_disappearances'],
                        'weaker_bounds_without_feasible_reference': [r['instance'] for r in Q['all_weaker_bounds'] if not r['has_reference']]},
    'objective_sense_authority': "Every quality entry copies canonical all_rows[name]['sense'] directly, including max mpbp_33 without a reference.",
    'exact_values': {'path': str(OUT / 'analysis.json'), 'sha256': sha(OUT / 'analysis.json')},
    'baseline_observation_roles': analysis['baseline_observation_roles'],
    'calculator_or_new_audit_use': 'None; all metrics, labels, directions and values transcribed from final saved records. No raw3218 replay or class/gap/SGM reconstruction.',
    'boundaries': analysis['limitations'], 'peer_review': {'status': 'pending'},
    'actions': ['Read final saved DATA/metrics/quality/declaration/control context', 'Write external result/summary/quality/cost/context tables and exact saved-value analysis/checklist'],
    'excluded_actions': ['Source/theory/census edits or review', 'Raw reclassification', 'Tests', 'Solves', 'Experiments', 'Shared report edits',
                         'PDF build', 'Independent new feature judgment/default inference', 'Tag/freeze/merge/scheduling action'], 'findings': [],
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Discopt finite-log final saved-data and decision packet

Run 40777038152 has completed DATA reviews and an accepted delegated final recommendation: OFF, explicitly overriding numerical ON. Canonical judgment4f6f45be, accepted packet12e630f8, narrative-v2 6a3de2b1 and independent31-check receipt4124caca are bound. This writer transcribes that final recommendation without making a separate judgment or changing defaults.

| Required record | Retained scope |
|---|---|
| Exact comparison | Candidate fb07, sole finite-log switch; BASE874 empty options; full1609/full60/24 automatic/16000MB/harness255 |
| Original affected declaration | Empty and unchanged; affected SGM/common/noise ratios remain N/A/null, not a replacement full1609 cohort |
| Full results | Verified608→609, finishes609→610; full ratio1.0005706936848393/common609 ratio1.0024440149286564 |
| Finish change | Sole clear MAXCSP gain, outside empty cohort; same scalar tuple also observed in both baseline controls |
| All costs | Three uncapped increases above5s; no strict severe pair; ndcc16persp's lost incumbent and24.18s extra remain explicit |
| All quality | Four worse incumbents +35 weaker bounds =39 entries/39 distinct cases, no overlap |
| Availability | Three incumbents disappear/one appears;564→562;one finite bound disappears |
| Reference/sense | Canonical senses copied directly; mpbp_33 remains MAX with missing feasible reference/gaps |
| Control roles | Origin BASE counted once, D1 CAND once,D2 CAND once; recovery adds zero; current feature is not a baseline replicate |
| Decision | Numerical ON explicitly overridden to accepted OFF; no aggregate timing gain and both controls attain same sole gained finish |
| Limits | No activation/zero-effect/cause/independence/distribution/noise-model/rescore/freeze inference |

All six preferred outputs preserve full results, original empty-cohort N/A, all 39 directional quality entries, all three actual costs, four explicitly labeled context rows and exact saved values. `analysis.json` carries canonical references, finite/missing flags, senses, original source rows, controls and the exact metadata. The accepted quality file retains all 999 paired limits; no raw classification or new quality/SGM calculation is repeated.

The report include prefix is `data/discopt-finite-log-images/local/decision-evidence/`. Existing source, theory and cohort declarations are untouched. No raw3218 audit, new source/census work, tests, solves, shared edits, PDF build or independent judgment occurred. Immutable data snapshots retain their original predecision roles. Only narrative-v2 is final; the earlier unpublished formatting draft adds no event. Focused independent saved/printed and final-decision transcription review is pending.
''')
print(json.dumps({'inputs': len(inputs), 'outputs': checklist['output_hash_manifest'], 'checklist_sha256': sha(OUT / 'checklist.json')}, indent=2))
