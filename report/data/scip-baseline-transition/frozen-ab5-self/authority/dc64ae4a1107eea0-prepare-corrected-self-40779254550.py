"""External descriptive transcription of final corrected-self/freeze records."""
from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
B = C / 'baseline-transition-20261028'
P = B / 'scip-corrected-self-40779254550'
R = P / 'root-metrics'
OUT = C / 'scip-baseline-transition/report-preparation/corrected-self-40779254550'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = R / 'root-metrics-prejudgment-v1.json'
QFILE = R / 'root-paired-limit-quality-v1.json'
AFILE = P / 'author-raw-audit/audit-data.json'
WARNINGFILE = P / 'author-raw-audit/retained-warning-reconciliation-v1.json'
OWNFILE = R / 'actual-own-BASE-reference-v1.json'
FREEZEFILE = B / 'promotion-self-ab5-v1/actual-self-freeze-receipt.json'
ACKFILE = B / 'promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json'
M = json.loads(MFILE.read_text())
Q = json.loads(QFILE.read_text())
A = json.loads(AFILE.read_text())
WARN = json.loads(WARNINGFILE.read_text())
OWN = json.loads(OWNFILE.read_text())
FREEZE = json.loads(FREEZEFILE.read_text())
ACK = json.loads(ACKFILE.read_text())
PREFIX = 'data/scip-baseline-transition/frozen-ab5-self/'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    return '---' if v is None or v == '' else format(float(v), f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:corrected-self-407792-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert 'base_reused_from' in M['actual_metadata'] and M['actual_metadata']['base_reused_from'] is None
assert M['source_both_arms'] == FREEZE['baseline'] == OWN['source']
assert FREEZE['event'] == 'frozen' and FREEZE['result'] == 'PASS'
assert FREEZE['comparison_BASE_source']['measured'] == M['actual_metadata']['finished']
assert len(Q['worse_incumbents']) == 3 and len(Q['weaker_bounds']) == 59 and len(Q['all_adverse_rows']) == 61
assert len(M['all_uncapped_wall_gates']['every_increase_over5s']) == 1
assert not M['all_uncapped_wall_gates']['strict_severe']
assert len(A['known_AB5_wrong_error_frames_both_fresh_arms']) == 11
assert len(WARN['warning_frames']) == 7

entries = []
for kind, key, value_key, gap_key in [('Inc.', 'worse_incumbents', 'objective', 'primal_gap'),
                                     ('Bound', 'weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_paired_limit_rows'][row['instance']]
        assert row['sense'] == canonical['sense']
        entries.append({'instance': row['instance'], 'sense': canonical['sense'], 'kind': kind,
                        'reference_primal': row['reference_primal'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value_key], 'cand_value': row['raw']['cand'][value_key],
                        'base_reference_gap': row[gap_key]['base'], 'cand_reference_gap': row[gap_key]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
(OUT / 'quality.tex').write_text(table(
    r'All 62 directional adverse entries across 61 paired-limit cases: three worse incumbents and 59 weaker bounds, overlapping on autocorr\_bern35-09. Original objective senses come directly from canonical saved rows. Reference is the feasible primal value; gaps use saved normalization. Every weaker-bound case has a known reference. Exact saved values remain in analysis.json.',
    'quality', r'@{}p{0.23\textwidth}clrrrrr@{}',
    'Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
    [[path(r['instance']), r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']), fmt(r['cand_value']),
      fmt(r['base_reference_gap'], 6), fmt(r['cand_reference_gap'], 6)] for r in entries]))

full = M['full']
(OUT / 'summary.tex').write_text(table(
    'Recorded classes in the fresh corrected-source self-comparison. Both arms use AB5 with empty options. Wrong and error rows remain outside finished counts.',
    'summary', r'@{}lrr@{}', 'Class & Fresh BASE & Fresh CAND',
    [[name, str(full['counts']['base'][name]), str(full['counts']['cand'][name])]
     for name in ['solved', 'unverified', 'limit', 'wrong', 'error']]))

wrongs = [r for r in A['known_AB5_wrong_error_frames_both_fresh_arms'] if r['base']['class'] == 'wrong']
wrong_rows = []
for row in wrongs:
    ref = row['reference']
    for arm, label in [('accepted_AB5_comparison_CAND', 'History'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = row[arm]
        assert x['objective'] == x['bound']
        wrong_rows.append([path(row['instance']) if arm == 'accepted_AB5_comparison_CAND' else '', label,
                           fmt(x['objective']), fmt(x['nodes']),
                           fmt(ref['primalbound']) if arm == 'accepted_AB5_comparison_CAND' else '',
                           fmt(ref['dualbound']) if arm == 'accepted_AB5_comparison_CAND' else ''])
(OUT / 'wrong-canaries.tex').write_text(table(
    'Each retained wrong-class case in accepted AB5 comparison CAND (History, run 40771432260), fresh BASE and fresh CAND. All are minimization cases reported optimal, nonkilled and return code zero, with objective equal to bound. Each fresh tuple is checked against accepted AB5 individually; equality of fresh arms alone does not excuse a failure. Values remain flagged under the recorded reference/tolerance checker.',
    'wrong-canaries', r'@{}p{0.27\textwidth}lrrrr@{}',
    'Instance & Observation & Objective = bound & Nodes & Ref. primal & Ref. dual', wrong_rows))

errors = [r for r in A['known_AB5_wrong_error_frames_both_fresh_arms'] if r['base']['class'] == 'error']
error_rows = []
for row in errors:
    ref = row['reference']
    for arm, label in [('accepted_AB5_comparison_CAND', 'History'), ('base', 'BASE'), ('cand', 'CAND')]:
        x = row[arm]
        error_rows.append([path(row['instance']) if arm == 'accepted_AB5_comparison_CAND' else '', label,
                           fmt(x['rc']), fmt(x['objective']), fmt(x['bound']),
                           fmt(ref['primalbound']) if arm == 'accepted_AB5_comparison_CAND' else '',
                           fmt(ref['dualbound']) if arm == 'accepted_AB5_comparison_CAND' else ''])
(OUT / 'error-canaries.tex').write_text(table(
    'Each of the seven retained errors in accepted AB5 comparison CAND (History), fresh BASE and fresh CAND. All are minimization cases, nonkilled, with missing parsed native status and node count. A dash is an absent scalar/reference. The five unsupported-reader cases have return code zero, not a successful solve. The two numerical LP errors retain return code 255 and their parsed scalars.',
    'error-canaries', r'@{}p{0.25\textwidth}lrrrrr@{}',
    'Instance & Observation & Return & Incumbent & Bound & Ref. primal & Ref. dual', error_rows))

warning_rows = [[path(r['instance']), r['arm'].upper(), str(r['raw_line']), r['warning_lines'][0],
                 'yes' if r['literal_warning_lines_equal_accepted_AB5_comparison'] else 'no']
                for r in WARN['warning_frames']]
(OUT / 'warnings.tex').write_text(table(
    "All seven retained initial-solution warning frames. Every frame is a limit record and contains the further literal line ``all 1 solutions given by solution candidate storage are infeasible''. Both literal lines match the accepted AB5 same-instance tail. These reject initial candidates before presolving; they do not publish final feasible points or prove infeasibility. Raw line numbers identify saved audit anchors, not a new replay.",
    'warnings', r'@{}p{0.27\textwidth}crp{0.38\textwidth}c@{}',
    'Instance & Arm & Raw line & Literal violation line & Matches history', warning_rows))

kill_rows = []
for row in A['all_kill_case_frames_including_recovered_BASE']:
    values = []
    for arm in ['accepted_AB5_comparison_CAND', 'base', 'cand']:
        x = row[arm]
        values.append(fmt(x['rc']) + (' / killed' if x['killed'] else ' / normal'))
    kill_rows.append([path(row['instance'])] + values)
(OUT / 'kill-processes.tex').write_text(table(
    'All six known kill identities, with accepted AB5 comparison CAND as history. Every current arm is limited. Only the large acopf case has a normal BASE return versus killed CAND in this self; no new kill name appears. Return codes and killed flags are process outcomes, not completed mathematical certificates.',
    'kill-processes', r'@{}p{0.38\textwidth}lll@{}',
    'Instance & History exit & Fresh BASE exit & Fresh CAND exit', kill_rows))

cost = M['all_uncapped_wall_gates']['every_increase_over5s'][0]
b = cost['raw']['base']; c = cost['raw']['cand']
cost_rows = [
    ['Wall (s)', fmt(b['wall'], 13), fmt(c['wall'], 13)],
    ['Native status', path(b['status']) if b['status'] else '---', path(c['status']) if c['status'] else '---'],
    ['Return code', fmt(b['rc']), fmt(c['rc'])],
    ['Killed', str(b['killed']).lower(), str(c['killed']).lower()],
    ['Nodes', fmt(b['nodes']), fmt(c['nodes'])],
    ['Incumbent', fmt(b['objective']), fmt(c['objective'])],
    ['Bound', fmt(b['bound']), fmt(c['bound'])],
    ['Parsed solver time (s)', fmt(b['solver_time']), fmt(c['solver_time'])],
]
(OUT / 'actual-cost.tex').write_text(table(
    r'The sole actual wall increase above five seconds: acopf\_caseactivsg70k\_qcqp. BASE returns at its native time limit; CAND is hard-killed without a parsed final native status or nodes. The extra 51.949208084 seconds remains a cost although the ratio 1.760618080 is below two and both score as limited.',
    'cost', r'@{}p{0.42\textwidth}rr@{}', 'Field & Fresh BASE & Fresh CAND', cost_rows))

results = r'''\subsection{Accepted corrected-source self and freeze}

Fresh SCIP self-comparison \texttt{40779254550} uses
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf} (AB5) in both arms,
through annotated tag \path{b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb},
with empty options and the same AB5 build. Final raw, independent full and
ROOT data receipts \texttt{ae96c54a}, \texttt{3bab4d55} and
\texttt{3fc98c34} pass within their recorded native/reference/scalar/
process/provenance contract. The later actual coordinator receipt
\texttt{aefbdd9f} records the accepted \emph{frozen} event for the new
AB5 BASE/cache-origin and source-bound self/noise reference.

The owner acknowledgement \texttt{cf7d1adb} records the appended actual
frozen ledger event at row 44, preserving its prior 43 rows. These actions
are already recorded separately from this report; report/PDF production
adds no operational waiting gate. This is a descriptive source-epoch
reference acceptance, not a new feature ON/OFF or speed recommendation.

The declared \path{fresh_base=true} and actual \path{run.json} have
distinct roles: the reuse key is present and explicitly null, and both
complete arms belong to this self run. The actual profile is harness
\path{25583189}, all 1609 instances, 60 seconds, 24 workers, automatic placement,
16000\,MB and recipe \path{ec76801e5129}. Metadata records
\path{2026-10-28T19:35:34.475171} to
\path{2026-10-28T20:51:00.895387}. These are naive strings, without UTC
conversion, an invented per-arm finish time or an independence assumption.
Automatic placement does not establish physical affinity, occupancy or
isolation.

\subsection{Full self outcomes and observed variation}

\input{INCLUDE_PREFIXsummary}

Each arm has 798 verified finishes, no unverified results, 800 limits,
four wrong flags and seven errors. No class change, finish gain, loss or
borderline flip occurs. The one-second-shifted score uses rounded CSV walls
for finished cases and 60 seconds otherwise, removing the shift before
division. Full shifted time is $13.0399475042\to13.0428746773$
seconds, ratio $1.0002244773630575$; the 798 common finishes give
$2.1550644117\to2.1563908599$ seconds, ratio $1.000615502819398$.
Near-one ratios do not establish identical execution or individual quality.

All 1609 precise walls remain uncapped in the all-class cost scan.
No pair exceeds both twice BASE and five extra seconds. The only increase
above five seconds is \path{acopf_caseactivsg70k_qcqp}:

\input{INCLUDE_PREFIXactual-cost}

Its actual wall increases $68.2986763950903\to120.24788447911851$
seconds, by $51.94920808402821$ seconds at ratio $1.7606180796757376$.
The BASE native solver-time field is 60.11 seconds. CAND lacks a final
summary after its retained tail reaches symmetry computation at 58.6
seconds, and its watchdog kill is not a normal completed solve. The same
instance was already killed in accepted AB5 comparison CAND; that history
does not explain this pair's process exits or timing. The scoring charge
does not erase the 51.95-second cost.

\input{INCLUDE_PREFIXkill-processes}

BASE has 1602 nonkilled zero returns, two nonkilled return-code-255 errors
and five return-code-$-9$ kills. CAND has 1601 zero returns, two
return-code-255 errors and six kills. Five zero-return records per arm
are unsupported-reader errors. Every killed record remains limited.
The equal class counts do not conceal the process difference.

\subsection{Both fresh arms and the accepted AB5 qualifications}

Each fresh arm was checked individually against accepted AB5 comparison
CAND from run \texttt{40771432260}. That observation supplies only
correctness/process/warning history. It is neither this self's BASE nor a
cache or noise sample. The four wrong flags and seven error identities,
and their supported nonclock native fields and diagnostics, match that
accepted AB5 history in both arms. Equality of the fresh arms alone does
not excuse a new BASE defect.

\input{INCLUDE_PREFIXwrong-canaries}

All four wrong flags remain under the recorded checker. The saved primal
for \path{emfl050_5_5} lies below its saved dual; the other three returned
values fall below their saved reference bounds. Existing explanations
concern saved-reference or feasibility-tolerance mismatches, without
reconstructing original returned points. In particular, \path{ex7_3_5}
remains at the accepted AB5 value $1.20596419925727$ and 6695 nodes;
it is not called repaired or compared only with the other fresh arm.

\input{INCLUDE_PREFIXerror-canaries}

The four \path{ann_*_tanh} cases retain unsupported tanh diagnostics;
\path{fuzzy} retains unsupported vararg. They have no parsed native status,
incumbent, bound or nodes, even with return code zero.
\path{batchs201210m} retains native LPERROR $-6$ at node 688/LP 2021,
with parsed primal 2295891 and dual 2287345. \path{wastewater12m2}
retains LPERROR $-6$ at node 1616/LP 8016, primal 2354.342 and dual 693.0847.
The LP numbers 2021 and 8016 are counters, not error codes. Both cases
retain process return 255 and their unresolved numerical producer.
The inherited numerical policy does not waive new or changed failures.

\input{INCLUDE_PREFIXwarnings}

All seven retained startup warning frames literally match the accepted
AB5 same-instance lines, as documented by reconciliation
\texttt{e3314d0f} and warning addendum \texttt{4960a957}. These reject
initial solution candidates before presolving; they are not accepted final
infeasible incumbents or infeasibility certificates. Available truncated
tails were checked, without claiming replay of unpreserved ordinary stdout
or original final points. All 28 rejected-source-820 introduced-failure
contexts were also inspected in both fresh arms: each has eleven solved
and seventeen limited cases there, with no wrong/error flags on those 28.
Limits retain uncertainty, and failed source-820 data remains unchanged.

The accepted source qualification remains bounded: MAIN58 and the actual
prior 68 native controls, with the honestly classified extra diagnostics
under the inherited policy. It is not 62 PASS or a global bug-free theorem.
The retained checked-flag API disposition remains a bounded limitation;
this self proves neither complete reachability exclusion nor an API repair.

\subsection{Paired-limit quality and every directional adverse entry}

There are 800 paired limits and 757 known feasible references.
Parsed incumbents remain $633\to633$; no incumbent appears or disappears,
and no finite bound disappears. Mean final gap worsens
$0.646783187144\to0.646880693142$, mean primal-reference gap
$0.326066380144\to0.326090727494$, and mean dual-reference gap
$0.510594467222\to0.510762736748$. Incumbents improve, worsen,
match or are missing in both on $3/3/627/167$ cases; bounds on
$60/59/621/60$ cases.

Three worse-incumbent and 59 weaker-bound entries overlap on
\path{autocorr_bern35-09}: 62 directional entries across 61 cases.
Table~\ref{tab:corrected-self-407792-quality} retains every entry in its
canonical original sense. The three worse incumbents all remain finite:
\path{autocorr_bern35-09} changes $-4856\to-4828$ against reference
$-5108$; \path{faclay80} changes $2698736.5\to3092369.5$ against
$2161525.5$; maximization case \path{toroidal3g7_6666} changes
$32757994\to32744732$ against $33611981$.
Every weaker bound remains finite and has a feasible reference. Finite
zero, missing values and a gap of one retain different meanings. The
exact saved packet preserves all 800 rows, statuses, processes and nodes;
this directional union does not enumerate every possible adverse gap change.

\input{INCLUDE_PREFIXquality}

\subsection{Own BASE, cache evidence and source-bound noise acceptance}

The frozen own BASE comes from
\path{/local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full}
with exact measured string \path{2026-10-28T20:51:00.895387}.
That is the naive recorded \path{run.finished}, not a new UTC or per-arm
timestamp. The descriptor \texttt{52f64e9f} and actual freeze retain the
canonical BASE raw-object, BASE/reference CSV and documented raw-line
identities. Different name-order/final-newline line-hash definitions are
explicitly distinguished; different representations are not different data.
Every future reused BASE must match the exact accepted origin and raw/CSV
identity before its comparison is accepted.

Cache storage evidence is the successful measured harness-255 fresh-run
cache-write contract, together with independently verified own BASE
artifacts and descriptor. It is not a remote cache-file read, a second
cache-key engine or a manual cache write. The actual coordinator freeze,
rather than workflow success or the earlier pending descriptor alone,
accepts this new AB5 epoch's BASE/cache-origin and source-bound self/noise
reference. Future declared-cohort noise must be derived from these same
frozen rows; the full-set ratio is not substituted for a different selector.

Old a767 BASE/noise, rejected source-820 data, historical 48-worker self and prior
AB5 comparison CAND are not substituted as fresh measurements. All old
epochs, tag archives and prior feature decisions remain intact and are not
rescored. This acceptance is no feature speed decision, statistical
independence or variability-distribution claim, unique-cause account or
global correctness proof. The immutable predecision metric/descriptor
pending labels retain their historical roles; the later completed DATA
receipts and actual frozen event establish the current accepted state.
No source/PR merge or feature-default flip follows from this report.
'''.replace('INCLUDE_PREFIX', PREFIX)
(OUT / 'results.tex').write_text(results)

analysis = {
    'kind': 'External descriptive accepted AB5 self/freeze report transcription, not a new audit or feature judgment',
    'run_id': 40779254550, 'full': M['full'], 'actual_metadata': M['actual_metadata'],
    'actual_fresh_own_BASE': M['actual_fresh_own_BASE'], 'own_BASE_descriptor': OWN,
    'actual_freeze': FREEZE, 'actual_ledger_acknowledgement': ACK,
    'all62_directional_entries': entries, 'paired_quality_summary': Q['summary'],
    'all800_saved_quality_rows': {'path': str(QFILE), 'sha256': sha(QFILE), 'key': 'all_paired_limit_rows'},
    'incumbent_appearances': Q['incumbent_appearances'], 'incumbent_disappearances': Q['incumbent_disappearances'],
    'finite_bound_disappearances': Q['finite_bound_disappearances'], 'allclass_changes': M['allclass_changes'],
    'all_uncapped_walls_and_single_cost': M['all_uncapped_wall_gates'],
    'all11_failure_canaries_in_history_and_both_fresh_arms': A['known_AB5_wrong_error_frames_both_fresh_arms'],
    'all_six_kill_process_contexts': A['all_kill_case_frames_including_recovered_BASE'],
    'all_seven_literal_warning_frames': WARN,
    'all28_rejected820_contexts_in_both_arms': A['both_fresh_arms_prior_rejected820_28_correctness_context'],
    'limits': 'AB5 source/profile-bound acceptance only; no old-source substitution, rescore, new feature judgment, independent variation distribution, remote cache-file read,62PASS or global bug-freedom claim.',
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
inputs = [Path(__file__), MFILE, QFILE, AFILE, WARNINGFILE, OWNFILE, FREEZEFILE, ACKFILE,
          R / 'root-data-audit-receipt-v1.json', R / 'root-metrics-note-v1.md', R / 'root-warning-history-addendum-v1.md',
          R / 'root-evidence-index-v1.json', R / 'author-quality-crosscheck-v1.json',
          R / 'actual-self-submission-snapshot-v1.json',
          P / 'author-raw-audit/facts.md', P / 'author-raw-audit/data-audit-receipt-v1.json',
          P / 'author-raw-audit/all-adverse.md', P / 'author-raw-audit/all-correctness-canaries.md',
          P / 'independent-reader/data-receipt-v1.json',
          C / 'scheduling-transition/review-scip-fresh-self-actual-40779254550.json']
w = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')
inputs.extend(w / n for n in ['summary.json', 'instances.csv', 'report.md', 'run.json'])
outputs = [OUT / n for n in ['results.tex', 'summary.tex', 'quality.tex', 'wrong-canaries.tex', 'error-canaries.tex',
                            'warnings.tex', 'kill-processes.tex', 'actual-cost.tex', 'analysis.json']]
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'External descriptive accepted-self/freeze draft; focused independent saved/printed review pending',
    'run_id': 40779254550, 'source_epoch': FREEZE['source_epoch'], 'event': 'frozen',
    'input_hash_manifest': {str(p): sha(p) for p in inputs}, 'output_hash_manifest': {str(p): sha(p) for p in outputs},
    'integration_include_prefix': PREFIX, 'full': M['full'], 'quality_summary': Q['summary'],
    'coverage_checks': {'full': 1609, 'assigned_raw_classes_not_replayed': 3218, 'finished': [798,798],
                        'class_completion_flips': 0, 'wrong_each_arm': 4, 'error_each_arm': 7,
                        'kill_counts': [5,6], 'all_known_failure_canaries': 11, 'wrong_table_rows': 12,
                        'error_table_rows': 21, 'literal_warning_frames': 7, 'kill_identity_rows': 6,
                        'strict_severe': 0, 'actual_over5_costs': 1, 'paired_limits': 800, 'with_feasible_reference': 757,
                        'worse_incumbents': 3, 'weaker_bounds': 59, 'directional_entries': 62,
                        'distinct_adverse_cases': 61, 'overlap': ['autocorr_bern35-09'],
                        'incumbent_appearances': [], 'incumbent_disappearances': [], 'finite_bound_disappearances': []},
    'objective_sense_authority': "Quality copies canonical all_paired_limit_rows[name]['sense'] directly. Canary references copy accepted saved per-instance reference fields.",
    'freshness': {'declared_fresh_base': True, 'actual_reuse_key_present': True, 'actual_reuse_value': None,
                  'source_both_arms': M['source_both_arms'], 'old_source_or_prior_AB5_CAND_substituted': False},
    'actual_cache_tuple': FREEZE['comparison_BASE_source'], 'timestamp_role': FREEZE['timestamp_role'],
    'cache_evidence': FREEZE['cache_storage_evidence'], 'cache_noise_acceptance': FREEZE['cache_noise_acceptance'],
    'future_cohort_noise': 'Derived from same frozen self rows under source/profile/selector guards, not replaced with full-set ratio.',
    'freeze_authority': {'path': str(FREEZEFILE), 'sha256': sha(FREEZEFILE)},
    'ledger_acknowledgement': {'path': str(ACKFILE), 'sha256': sha(ACKFILE), 'row': ACK['row'],
                              'PDF_commit_or_root_wait_required': ACK['PDF_commit_or_root_wait_required']},
    'immutable_pending_snapshots': 'Earlier ROOT metrics and descriptor pending labels preserved; later finalDATA/actual freeze establish current state additively.',
    'exact_values': {'path': str(OUT / 'analysis.json'), 'sha256': sha(OUT / 'analysis.json')},
    'no_new_numerical_audit': 'All metrics, labels, senses and values transcribed from final saved records; no raw3218, gap direction or SGM reconstruction.',
    'peer_review': {'status': 'pending'}, 'actions': ['Read saved self DATA/metrics/quality/canaries/warnings/ownBASE and actual freeze/ack records',
        'Write external descriptive results, complete tables and exact saved analysis/checklist'],
    'excluded_actions': ['Shared report edits', 'Raw3218 re-audit', 'Source/kernel/theory work', 'Tests', 'Solves', 'New math', 'PDF build',
                         'Runtime/tag/cache/freeze action', 'Feature judgment/default flip/rescore'], 'findings': [],
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Accepted corrected SCIP self and freeze: saved report checklist

Actual freeze aefbdd9f accepts the new AB5 own BASE/cache-origin and source-bound self/noise reference from40779254550. Ledger acknowledgement cf7d1adb records its actual frozen event at row44. Earlier metric/descriptor pending labels remain immutable historical snapshots. No PDF, commit or report gate is added.

| Required record | Retained scope |
|---|---|
| Freshness/profile | Both AB5, empty options, declared fresh=true; actual reuse key present/null; full1609/full60/24 automatic/16000MB/harness255 |
| Timing identity | Exact naive run.finished2026-10-28T20:51:00.895387, not UTC or an invented per-arm timestamp |
| Full self |798→798, full ratio1.0002244773630575/common798 ratio1.000615502819398; no class/finish flips |
| Wrong/error canaries | All4wrong and7errors each individually compared in both fresh arms against accepted AB5CAND;12wrong table rows+21error rows |
| Warning frames | All7 literal retained startup warning pairs match accepted same-instance lines; rejected initial candidates, not final certificates |
| Process differences | Known kills5→6; all6 identities printed; normalBASE limit→knownCAND watchdogkill retained |
| Actual cost | Sole+51.949208084s cost, ratio1.76061808 below2; no strict severe; missing final CAND summary not called normal completion |
| Quality |800 paired/757references,3worseinc+59weakbound=62 entries across61 cases, overlapautocorr35-09;no availability losses |
| Cache proof | Successful measured harness write contract+verified own BASE; not remote cache-file read/manualwrite/secondkey engine |
| Future noise | Only new AB5source/profile epoch; future cohort metrics derive same frozen rows, not fullratio substitution |
| Limits | Inherited4wrong7errors/checkedAPI/numerical producer remain; no62PASS/globalcorrectness/oldrescore/featurejudgment/distribution claim |

The nine preferred outputs preserve self-contained prose, full classes, all62 directional quality entries, history/BASE/CAND tuples for every known wrong/error case, all7 warning frames, all6 kill identities, the single actual cost and exact saved analysis values. `analysis.json` also retains all28 rejected820 contexts in both fresh arms and the full operational freeze/ack/ownBASE records. Every800 saved quality row remains bound by file/hash. No raw reclassification or new numerical/mathematical audit is performed.

The report include prefix is `data/scip-baseline-transition/frozen-ab5-self/`. No shared edits, source/kernel work, tests, solves, new math, PDF build or runtime action occurred. Focused independent saved/printed review is pending.
''')
print(json.dumps({'inputs': len(inputs), 'outputs': checklist['output_hash_manifest'], 'checklist_sha256': sha(OUT / 'checklist.json')}, indent=2))
