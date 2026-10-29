"""Prepare final finite-fibers report from saved canonical joins only."""
from pathlib import Path
import datetime
import hashlib
import json
import math
import re

C = Path('/home/sgusev/work/minlp-campaign')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
P = C / 'finite-fibers/scip-corrected-ab5d7f0d'
R = P / 'root-metrics-40822498108'
AR = P / 'decision-investigation/40822498108/author-audit'
IR = P / 'decision-investigation/40822498108/independent-reader'
JD = C / 'campaign-adjudication/scip-finite-fibers-scip-corrected-ab5d7f0d-40822498108'
OUT = C / 'scip-baseline-transition/report-preparation/scip-fibers-corrected-40822498108'
PREFIX = 'data/scip-corrected-ab5d7f0d/scip-finite-fibers/local/decision-evidence/'
INPUTS = {}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path, expected=None):
    path = Path(path)
    digest = sha(path)
    if expected:
        assert digest == expected, (path, expected, digest)
    INPUTS[str(path)] = digest
    return json.loads(path.read_text())


JFILE = P / 'decision-delegated-final-40822498108-v2.json'
J = read(JFILE, '87ff1344ad0231dbdbe60e2fe632c998b4e151f79b97ca3f82fcb98e74cd606f')
ACCEPT = read(JD / 'accepted-final-packet-v1.json', 'ddd5cda7995b5495d07867121d29a3e38cf050949f7993bdeee64947f9557029')
REVIEW = read(JD / 'review-independent-v2.json', 'dcaa5722009420cedf543a984c610a50f0b57a8b7110def04433daa184624077')
NARRATIVE = JD / 'judgment-narrative-v2.md'
INPUTS[str(NARRATIVE)] = sha(NARRATIVE)
assert INPUTS[str(NARRATIVE)] == REVIEW['narrative']['sha256']
M = read(R / 'root-metrics-prejudgment-v1.json', J['prejudgment_frozen_source']['sha256'])
Q = read(R / 'root-paired-limit-quality-v1.json', J['adverse_retention']['complete_paired_limit_rows']['sha256'])
A = read(AR / 'audit-data.json', 'b8b82f6669d9875f32ccddd072f77233dec27d351d0812c331733557624bc7e9')
PD = read(AR / 'process-warning-disposition-v1.json', 'e69095bcc4f1ab5d7aa2a22fd56bb755c1633b4caba194a4d6bd9565a2d81437')
PROCESS_PEER = read(IR / 'new-kill-individual-review.json', '1f8b56761eb738306cb8e412ac8e9c66dfdf669f5b43bb1efbc030a642fa24e5')
ERRORS = read(IR / 'error-diagnostics.json')
SOURCE = read(JD / 'source-assessment-v1.json', '1636912affa98e0972a1699c4fb8745f5e888f250fa9b26702887302e4188075')
STATIC = read(JD / 'static-work-peer-v2.json', '81674a7c7cd84d97802114115c938956e6a5b2e20478098decf985f4806600b8')
for record in J['data_acceptance'].values():
    if isinstance(record, dict):
        read(record['path'], record['sha256'])
for record in J['source_qualification']['whole_reviews']:
    read(record['path'], record['sha256'])
QUAL = read(J['source_qualification']['author_qualification']['path'], J['source_qualification']['author_qualification']['sha256'])
read(J['source_qualification']['factual_reader']['path'], J['source_qualification']['factual_reader']['sha256'])
read(J['source_qualification']['publication_manifest']['path'], J['source_qualification']['publication_manifest']['sha256'])
BODY = Path(J['source_qualification']['frozen_body']['path'])
INPUTS[str(BODY)] = sha(BODY)
assert INPUTS[str(BODY)] == J['source_qualification']['frozen_body']['sha256']
COHORT_FILE = Path(J['prospective_cohort']['selector']['frozen_list'])
INPUTS[str(COHORT_FILE)] = sha(COHORT_FILE)
assert INPUTS[str(COHORT_FILE)] == J['prospective_cohort']['selector']['sha256']
CONTROL = read(J['completed_control1_context']['snapshot']['path'], J['completed_control1_context']['snapshot']['sha256'])
read(J['completed_control1_context']['DATA_receipt']['path'], J['completed_control1_context']['DATA_receipt']['sha256'])
for path in [W / 'report/main.tex', W / 'PROTOCOL.md', Path(__file__)]:
    INPUTS[str(path)] = sha(path)

assert J['accepted_recommendation'] == J['numerical_default'] == 'off'
assert J['explicit_default_override'] is False
assert REVIEW['status'] == 'PASS' and REVIEW['findings'] == []
assert ACCEPT['packet']['judgment']['sha256'] == sha(JFILE)
assert ACCEPT['packet']['independent_judgment_review']['sha256'] == INPUTS[str(JD / 'review-independent-v2.json')]
assert J['full'] == M['full']
assert J['paired_limit_quality'] == Q['summary']
assert J['cohort_paired_limit_quality'] == Q['declared_cohort']
assert len(J['all_original_cohort_rows']) == 192
assert [r['instance'] for r in J['all_original_cohort_rows']] == COHORT_FILE.read_text().splitlines()
assert len(Q['all_rows']) == 800 and len(Q['all_adverse_rows']) == 295
assert len(Q['all_worse_incumbents']) == 29 and len(Q['all_weaker_bounds']) == 281
assert not OUT.exists(), f'Preserve existing author files: {OUT}'
OUT.mkdir(parents=True)

TABLES = {}


def fmt(value, digits=10):
    if value is None or value == '':
        return '---'
    f = float(value)
    if math.isinf(f):
        return r'$-\infty$' if f < 0 else r'$\infty$'
    return format(f, f'.{digits}g')


def path(value):
    return r'\path{' + str(value) + '}'


def text(value):
    return str(value).replace('&', r'\&').replace('%', r'\%').replace('_', r'\_')


def table(filename, caption, columns, heads, rows, group=None):
    columns = columns.replace('p{', r'>{\raggedright\arraybackslash}p{')
    header = ((group + r' \\' + '\n') if group else '') + heads + r' \\' + '\n'
    tex = (
        r'\begingroup\scriptsize' + '\n'
        r'\setlength{\tabcolsep}{2.5pt}' + '\n'
        r'\begin{longtable}{' + columns + '}\n'
        r'\caption{' + caption + r'}\label{tab:scip-fibers-ab5-' + filename + r'}\\' + '\n'
        '\\toprule\n' + header + '\\midrule\n\\endfirsthead\n\\toprule\n'
        + header + '\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
        + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
        + '\\end{longtable}\n\\endgroup\n'
    )
    (OUT / (filename + '.tex')).write_text(tex)
    TABLES[filename] = {'caption': caption, 'head': heads, 'group': group, 'rows': rows}


noise = J['current_AB5_self_noise']
cohort = J['prospective_cohort']['metrics']
control = J['completed_control1_context']
metric_views = [
    ('Feature full', J['full']),
    ('Feature original 192', cohort),
    ('Feature outside 192', J['prospective_cohort']['outside_metrics']),
    ('AB5 self full', noise['full']),
    ('AB5 self same 192', noise['original_cohort']),
    ('Control 1 full', control['full']),
    ('Control 1 same 192', control['current_original_cohort_metrics']),
]
table('summary', 'Official rounded-CSV scores. Accepted OFF agrees with the protocol default. The matching original-192 self calibration is distinct from full self. Control 1 is descriptive context only; all views reuse one actual BASE and are not independent repetitions.',
      r'@{}p{0.22\textwidth}rlrrrr@{}', 'View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
      [[name, str(m['instances']), str(m['finished']['base']) + r'$\to$' + str(m['finished']['cand']), fmt(m['sgm']['base'], 12), fmt(m['sgm']['cand'], 12), fmt(m['sgm_ratio'], 13), fmt(m['both_finished_sgm_ratio'], 13)] for name, m in metric_views])
table('classes', 'All full-set recorded classes, with no new wrong/error name. The two actual losses remain in the finished and limited totals.',
      r'@{}lrr@{}', 'Class & BASE & Feature CAND',
      [[name, str(J['full']['counts']['base'][key]), str(J['full']['counts']['cand'][key])] for name, key in [('Solved', 'solved'), ('Unverified', 'unverified'), ('Limit', 'limit'), ('Wrong', 'wrong'), ('Error', 'error')]])
table('cohort', 'All 192 unchanged prospective cases, printed once in this table. Refusals, unchanged limits and adverse timings remain; this is not an activation list. Times and gaps are recorded CSV fields, nodes are native totals, and a dash denotes an absent gap rather than a reconstructed zero.',
      r'@{}p{0.26\textwidth}llrrrrrr@{}', 'Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',
      [[path(r['instance']), r['base_class'], r['cand_class'], r['base_time'], r['cand_time'], fmt(r['base_gap'], 6), fmt(r['cand_gap'], 6), fmt(r['base_nodes']), fmt(r['cand_nodes'])] for r in J['all_original_cohort_rows']],
      r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Time (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}')

gear_controls = {r['instance']: r for r in control['current_original_cohort_rows'] if r['instance'] in ('gear', 'gear2', 'gear3')}
table('gear-benefits', 'Three positive examples within the original 192, not a new gear-only cohort. Rounded feature times total 15.31 to 0.12 seconds, saving 15.19 seconds; control-1 CAND totals 16.26 seconds. Both feature and control use the same actual BASE.',
      r'@{}lrrrrrr@{}', 'Instance & BASE (s) & Feature (s) & Control 1 (s) & BASE nodes & Feature nodes & Control nodes',
      [[path(r['instance']), r['base_time'], r['cand_time'], gear_controls[r['instance']]['cand_time'], fmt(r['base_nodes']), fmt(r['cand_nodes']), fmt(gear_controls[r['instance']]['cand_nodes'])] for r in J['positive_observations']['gear_cases']])
gear_values = []
for r in J['positive_observations']['gear_cases']:
    for arm, label in [('base', 'BASE'), ('cand', 'Feature CAND')]:
        gear_values.append([path(r['instance']) if arm == 'base' else '', label + '/' + r[arm + '_status'], r[arm + '_objective'], r[arm + '_bound'], r['ref_primal'] if arm == 'base' else '', r['ref_dual'] if arm == 'base' else ''])
table('gear-values', 'Saved native optimal scalar tuples for all three gear examples, all minimization. Small negative scalars remain exactly as recorded; solved classification uses the pinned reference/check tolerance. This is not fresh original final-point replay or a claim of separate presolver incumbent/bound publication.',
      r'@{}lp{0.20\textwidth}rrrr@{}', 'Instance & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual', gear_values)

loss_rows = []
for r in J['finished_flips']:
    assert r['direction'] == 'loss' and r['borderline'] and not r['in_original_cohort']
    for arm, label in [('base', 'BASE'), ('cand', 'Feature CAND')]:
        x = r['raw'][arm]
        loss_rows.append([path(r['instance']) + ' (' + r['reference']['objsense'] + ')' if arm == 'base' else '', label + '/' + path(x['status']), fmt(x['wall'], 13), fmt(x['nodes']), fmt(x['objective'], 13), fmt(x['bound'], 13), r['reference']['primalbound'] if arm == 'base' else ''])
table('losses', 'Both actual proof losses, outside the original 192. Both BASE proofs finish after 55 seconds and are borderline. Unchanged incumbents do not erase open candidate bounds, reduced node progress or either raw loss. Causes and marginal feature costs remain unknown.',
      r'@{}p{0.15\textwidth}p{0.20\textwidth}rrrrr@{}', 'Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal', loss_rows)
control_losses = []
for r in control['finished_flip_context_rows']:
    control_losses.append([path(r['instance']), r['cand_class'], r['cand_time'], fmt(r['cand_nodes']), r['cand_objective'], r['cand_bound'], fmt(r['cand_gap'], 6)])
table('control-losses', 'The same two proof-loss names in completed control 1, using its own recorded CAND tuples and rounded times. This descriptive context does not explain either feature loss or refresh the matching self noise.',
      r'@{}l l r r r r r@{}', 'Instance & Class & Time (s) & Nodes & Incumbent & Bound & Gap', control_losses)

entries = []
for kind, key, value, gap in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'), ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for r in Q[key]:
        canon = Q['all_rows'][r['instance']]
        assert r == canon
        entries.append({'instance': r['instance'], 'in_original192': r['in_original_cohort'], 'sense': canon['sense'], 'kind': kind, 'reference_primal': r['reference_primal'], 'reference_dual': r['reference_dual'], 'has_reference': r['has_reference'], 'base_value': r['raw']['base'][value], 'cand_value': r['raw']['cand'][value], 'base_reference_gap': r[gap]['base'], 'cand_reference_gap': r[gap]['cand']})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
assert len(entries) == 310 and len({r['instance'] for r in entries}) == 295
table('quality', 'All 310 directional entries across 295 adverse paired-limit cases: 29 worse incumbents and 281 weaker bounds, with 15 overlaps. There are 25 adverse cases inside the original 192 and 270 outside. Senses copy canonical rows even when references are absent. Reference is feasible primal; analysis retains both references, complete processes, availability and all 800 paired-limit rows.',
      r'@{}p{0.19\textwidth}cclrrrrr@{}', 'Instance & In 192 & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
      [[path(r['instance']), 'yes' if r['in_original192'] else 'no', r['sense'], r['kind'], fmt(r['reference_primal']), fmt(r['base_value']), fmt(r['cand_value']), fmt(r['base_reference_gap'], 6), fmt(r['cand_reference_gap'], 6)] for r in entries])
quality_summary = []
for scope, q in [('Full', Q['summary']), ('Inside 192', Q['declared_cohort']), ('Outside 192', Q['outside_cohort'])]:
    for label, b, c in [('Paired limits', q['instances'], q['instances']), ('Known references', q['with_reference'], q['with_reference']), ('Incumbents', *q['incumbents']), ('Mean final gap', *q['final_gap']), ('Mean primal gap', *q['primal_gap']), ('Mean dual gap', *q['dual_gap'])]:
        quality_summary.append([scope, label, fmt(b, 12), fmt(c, 12)])
table('quality-summary', 'Saved paired-limit summaries. All three full, inside-cohort and outside-cohort gap means worsen. The 43 inside paired limits are not an adverse count. Paired parsed incumbent and finite-bound availability is unchanged; this does not erase the new watchdog loss of final status/nodes.',
      r'@{}lp{0.33\textwidth}rr@{}', 'Scope & Quantity & BASE & Feature CAND', quality_summary)

wrong_rows, error_rows = [], []
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
    ref = r['reference']
    target = wrong_rows if r['base']['class'] == 'wrong' else error_rows
    for arm, label in [('frozen_AB5_self_BASE', 'Self BASE'), ('base', 'BASE'), ('cand', 'Feature CAND')]:
        x = r[arm]
        target.append([path(r['instance']) if arm == 'frozen_AB5_self_BASE' else '', label, fmt(x['objective'], 13), fmt(x['bound'], 13), fmt(x['nodes']), fmt(x['rc']), fmt(ref['primalbound'], 13) if arm == 'frozen_AB5_self_BASE' else '', fmt(ref['dualbound'], 13) if arm == 'frozen_AB5_self_BASE' else ''])
table('wrong-canaries', 'All four inherited wrong flags, individually matched to accepted AB5 self nonclock tuples and checker conditions. All are minimization, optimal, nonkilled, return zero and objective equal to bound. Their recorded reference/tolerance limitations remain; agreement is not a fresh final-point or global correctness proof.',
      r'@{}p{0.20\textwidth}lrrrrrr@{}', 'Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual', wrong_rows)
table('error-canaries', 'All seven inherited errors, individually matched to accepted self diagnostics. All are minimization, nonkilled and lack final parsed native status/nodes. Five unsupported-reader cases return zero without a successful solve; two numerical LP errors return 255 with parsed scalars. A dash remains missing.',
      r'@{}p{0.20\textwidth}lrrrrrr@{}', 'Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual', error_rows)
diagnostics = []
for r in ERRORS:
    line = r['cand']['diagnostic_lines'][0]
    if 'unsupported:' in line:
        detail = 'Unsupported reader construct: ' + line.split('unsupported: ', 1)[1]
    else:
        detail = line.split('ERROR: ', 1)[1]
    diagnostics.append([path(r['instance']), text(detail), str(r['same_native_scalar_fields']).lower(), str(r['same_diagnostic_lines_after_reader_line_normalization']).lower()])
table('error-diagnostics', 'Saved error diagnoses for both current arms. Native field and normalized diagnostic agreement do not identify numerical/backend causes or turn reader return-zero failures into solved results.',
      r'@{}p{0.25\textwidth}p{0.47\textwidth}cc@{}', 'Instance & Retained diagnosis & Scalars match & Lines match', diagnostics)
table('warnings', "All seven retained startup-warning frames: six literal self matches and one newly retained 25k frame. Every frame also rejects all stored initial candidates. Rejection precedes presolving and is neither an accepted final incumbent nor an infeasibility certificate. Missing retained normal-self stdout cannot prove first occurrence.",
      r'@{}p{0.25\textwidth}crp{0.35\textwidth}p{0.14\textwidth}@{}', 'Instance & Arm & Raw line & Literal violation & Matching self arm(s)',
      [[path(r['instance']), r['arm'].upper(), str(r['raw_line']), text(r['literal_lines'][0]), '/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']])

costs = J['uncapped_wall_costs']['all_increases_over5s']
table('actual-costs', 'Both all-class uncapped wall increases above five seconds, outside the original 192. Neither satisfies both strict severe conditions. Both return normally without kill; truck remains limited with missing scalars and zero nodes, while kriging remains optimal with identical scalar/node tuples.',
      r'@{}p{0.22\textwidth}rrrrrr@{}', 'Instance & BASE (s) & CAND (s) & Increase (s) & Ratio & BASE solver (s) & CAND solver (s)',
      [[path(r['instance']), fmt(r['base_wall'], 11), fmt(r['cand_wall'], 11), fmt(r['increase_seconds'], 11), fmt(r['ratio'], 10), fmt(r['raw']['base']['solver_time']), fmt(r['raw']['cand']['solver_time'])] for r in costs])


def fieldval(x, key):
    if key == 'status':
        return path(x[key]) if x[key] else '---'
    if key == 'killed':
        return str(x[key]).lower()
    return fmt(x[key], 13)


fields = [('Wall (s)', 'wall'), ('Native status', 'status'), ('Return code', 'rc'), ('Killed', 'killed'), ('Nodes', 'nodes'), ('Incumbent', 'objective'), ('Bound', 'bound'), ('Parsed solver time (s)', 'solver_time')]
table('new-process', r'New watchdog identity on acopf\_caseactivsg25k\_qcqp relative to both accepted self kill sets. Current BASE is exact self BASE reuse. The additional 1.96777543705 seconds is below the wall gate; lost normal return and final parsed status/nodes remain adverse. No final accepted solution tuple or known-kill waiver exists.',
      r'@{}p{0.27\textwidth}rrrr@{}', 'Field & Self BASE & Self CAND & Current BASE & Feature CAND',
      [[label, *[fieldval(x, key) for x in [PD['accepted_self_both_arms']['base'], PD['accepted_self_both_arms']['cand'], PD['current']['base'], PD['current']['cand']]]] for label, key in fields])
process_rows = []
for r in A['all_kill_case_frames_including_recovered_BASE']:
    for arm, label in [('base', 'BASE'), ('cand', 'Feature CAND')]:
        x = r[arm]
        process_rows.append([path(r['instance']) if arm == 'base' else '', label, fmt(x['wall'], 13), str(x['rc']), str(x['killed']).lower(), path(x['status']) if x['status'] else '---', fmt(x['nodes'])])
table('process-context', 'Every identity killed in either current arm, including recovery at acopf70k and the new 25k kill. BASE has five kills and CAND six; recovery does not cancel the new adverse identity. Complete saved frames retain scalars, parser and startup context in analysis.',
      r'@{}p{0.28\textwidth}lrrcl r@{}', 'Instance & Arm & Wall (s) & Return & Killed & Status & Nodes', process_rows)

authority_rows = [
    ('Final judgment v2', sha(JFILE), 'Accepted OFF; same single event'),
    ('Accepted packet', sha(JD / 'accepted-final-packet-v1.json'), 'Binds final judgment and reviews'),
    ('Independent judgment review v2', sha(JD / 'review-independent-v2.json'), 'PASS, 42 saved-evidence checks'),
    ('Narrative v2', sha(NARRATIVE), 'Final narrative for this judgment'),
    ('Initial mechanical screen', sha(AR / 'audit-data.json'), 'UNRESOLVED; preserved unchanged'),
    ('Author process disposition', sha(AR / 'process-warning-disposition-v1.json'), 'Separate current saved-data consistency'),
    ('Independent process disposition', sha(IR / 'new-kill-individual-review.json'), 'Separate individual new-kill review'),
    ('Final author DATA', J['data_acceptance']['full_raw']['sha256'], 'Binds additive process disposition'),
    ('Final independent DATA', J['data_acceptance']['independent_raw']['sha256'], 'Saved scalar/process/provenance scope'),
    ('Final numerical DATA', J['data_acceptance']['independent_numerical']['sha256'], 'Saved exact numerical reconciliation'),
    ('Bounded source assessment', sha(JD / 'source-assessment-v1.json'), 'No concrete bug or supported revision'),
    ('Independent static peer v2', sha(JD / 'static-work-peer-v2.json'), 'Bounded static scope, no new defect'),
]
table('authority', 'Exact authority and review roles. Full hashes are retained here and in the checklist. The original UNRESOLVED screen is not overwritten by later consistency receipts. Formatting predecessors are unpublished history, not additional decisions.',
      r'@{}p{0.24\textwidth}p{0.40\textwidth}p{0.27\textwidth}@{}', 'Record & SHA-256 & Role',
      [[name, path(digest), role] for name, digest, role in authority_rows])

results = r'''\subsection{Corrected SCIP finite-fibers recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default; no override.}
Final judgment v2 \texttt{87ff1344}, accepted packet \texttt{ddd5cda7},
independent final review v2 \texttt{dcaa5722} and narrative v2
\texttt{9c871268} bind one corrected-source decision for run
\texttt{40822498108}. The branch switch remains \texttt{FALSE};
\href{https://github.com/sergey-gusev94/scip-dev/pull/5}{PR 5}
stays open and unmerged. Earlier a767 ON advice remains unchanged history,
not advice for this corrected source. The v1 judgment, narrative and
static/judgment reviews are unpublished prose predecessors of this same
event, rather than extra decisions.

Candidate \path{cc69bfab3193ca142479335e0ccbdc97fcf086de} on
\path{feat/finite-fibers} is compared with frozen baseline
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf} (AB5), using exactly
\path{presolving/finitefibers/enabled=TRUE} and empty BASE options.
Harness \path{255831890a6a446257916e8f9e2df039976a9456} records all
1,609 cases, 60 seconds, 24 workers, \path{cpus:null}, 16,000 MB and
recipe \path{ec76801e5129} on \path{dantzig.ecn.purdue.edu}, with no
\path{fresh_base}. CPU null requests automatic placement; it establishes
neither measured affinity nor isolation. The recorded window
\path{2026-10-29T02:19:01.972768} to
\path{2026-10-29T02:57:14.567658} consists of naive metadata strings,
without timezone conversion, occupancy or timing-cause inference.

All 1,609 actual BASE objects and original lines and all 16,090
BASE/reference CSV fields match accepted own BASE from self-comparison
\texttt{40779254550}. Reuse retains its measured string
\path{2026-10-28T20:51:00.895387}; no new BASE is solved here. Actual freeze
\texttt{aefbdd9f}, annotated tag object
\path{b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb} and ledger-row-44
acknowledgement \texttt{cf7d1adb} remain authoritative. Old a767 noise,
rejected 820 data and historical controls supply no current BASE credit.

\subsection{Mathematical and native publication contract}

The reviewed method proves a complete optimum on admitted finite
polynomial/Laurent images and rational fibers. Exact finite-domain
screening, isolated decoding, unique affine rational lifts, finite
monomial-image tables and conditional quadratic-coordinate minimization
provide complete proofs. Unsupported syntax, incomplete work or resource
refusal returns to ordinary SCIP without an unsupported consequence.

This source fixes \emph{only original integer coordinates}, after complete
exact optimization and separate original/current native numerical checks
of the full rounded witness. Continuous rational-fiber coordinates remain
unfixed. It submits no separate incumbent or objective bound. A canonical
exact zero can conceal a numerically invalid canceled source intermediate,
so the native point checks are additional filters, distinct from the exact
optimizer. Temporary solutions are freed on native error paths. Live source
authority, cancellation and strong-dual permission are checked again after
both native calls and before the integer fixings. Publication assumes a
static problem; arbitrary callback mutation lies outside this contract.

The own-source admission guards include hidden restrictions, native
ownership, positive objective scaling and full original/current witness
feasibility. Heavy capture rejects more than 48 original variables or 32
original rows before variable/row recognition. Entry declines for later
presolve rounds, positive public sub-SCIP depth, disabled strong-dual
reductions or exact mode; capture excludes active pricing/Benders.
These exclusions bound ordinary copied work, without excluding every
fresh manually rebuilt depth-zero instance or proving zero dispatch cost.

One cumulative million-operation budget, 4,096 captured expression nodes
and rational numerator/denominator bit lengths at most 2,048 bound the
optional work. Stop polling occurs every 1,024 charged operations and
latches. Generic enumeration permits at most six varying integer-core
coordinates, at most 257 values each and 65,536 complete assignments.
Product-image half tables cap combinations at 65,536; conditional quadratic
fibers cap other-coordinate combinations at 4,096. Fallbacks and both
live checks share the budget. These are cooperative computational limits,
not a hard wall-time bound for rational work or native feasibility calls.

Current exact-head Debug and Release qualification each passed 29 groups,
including the retained-cancellation case. Each mode has eleven enabled
targets: ten activations and \path{nvs12} as an intentional refusal with
its ordinary optimum. Five OFF instances have two AB5 and two disabled
candidate observations per mode, 20 OFF observations per mode and 62 main
native records overall. Required status, objective, bound, nodes, nine LP
table rows and integer columns, first/final root LP and conditional safe
bounding counters match in each four-observation OFF group. Two final
independent exact-head reviews, including GPT gpt-6.1-sol, pass; the unchanged
feature patch binds the retained mathematical reviews. These are saved
qualification results, not new tests or timing evidence.

The qualification retains inherited core numerical LP errors, a normal
limit, an unclassified historical clock assertion and documented public
checked-status/lock-lifecycle API limitations. Its separate 62-case core
diagnostic is not an overall PASS. No current campaign trigger or Release
wrong answer was established for those API defects, without proving global
unreachability. Custom-handler and fixed-variable graph bookkeeping limits
remain. No claim of comprehensive callback coverage or global bug freedom
is made.

\subsection{Full results, original 192 and matching self}

The unchanged prospective screen is \path{nvars<=48}, \path{ncons<=32},
\path{nbinvars+nintvars>=1}. Its 192 pinned names retain hash
\texttt{4ba879f5}. Syntax, resource and reader-carrier refusals and unchanged
cases stay in the cohort. It is neither an activation list nor an
outcome-selected subset.

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXclasses}

Full verified finishes fall $798\to796$, with no gain and two actual proof
losses. Full SGM rises $13.039947504235268\to13.174417485348838$ seconds,
ratio $1.0103121566302238$, above $1.01$. Common-796 SGM rises
$2.1318369435888203\to2.192597357212063$ seconds, ratio
$1.0285014357247024$. The original 192 retain 149 finishes and 43 limits;
their full/common ratios are $0.9809418078363347$ and
$0.9615701331939182$. The full cohort ratio remains above $0.98$.
Neither default threshold branch holds, regardless of clear-credit
treatment of the borderline losses. Their individual causes also remain
unknown, so the recommendation agrees with OFF without an override.

Official scores use rounded CSV times for finished results, 60 seconds for
unfinished results and a one-second shift removed before ratios.
Precise-wall summary scores remain separate. Matching same-192 AB5 self
ratios are $0.9995964346040322$ and $0.9991845514423190$; full-self ratios
$1.0002244773630575$ and $1.000615502819398$ are a distinct view and do
not replace the cohort calibration. These are recorded observations,
not a sample distribution, confidence interval or unique-cause estimate.

\input{INCLUDE_PREFIXcohort}

\subsection{Three concrete gear benefits within the same cohort}

\input{INCLUDE_PREFIXgear-benefits}
\input{INCLUDE_PREFIXgear-values}

\path{gear}, \path{gear2} and \path{gear3} improve from 4.87, 5.72 and 4.72
rounded seconds to 0.03, 0.06 and 0.03 seconds: $15.31\to0.12$ seconds
in total, saving 15.19 seconds. Nodes fall from 14,765/14,756/14,866
to 0/1/0. The unchanged-source control retains those searches at
5.17/6.17/4.92 seconds, 16.26 seconds total, and the original node counts.
These measured benefits support the intended mechanism without making a
new gear-only cohort, proving corpus-wide activation, replacing the
fixed-BASE comparison or quantifying marginal feature cost. The recorded
small negative objective/bound scalars remain; no idealized zero replaces
them or supplies a fresh final-point validation.

\subsection{Both proof losses and descriptive control 1}

\input{INCLUDE_PREFIXlosses}

Both losses lie outside 192. The maximization model \path{blend480}
finishes in BASE at $58.99145361990668$ seconds and 7,357 nodes; CAND is limited at
$60.04744880297221$ seconds and 6,770 nodes. The incumbent stays
$9.2266004024255$; its candidate upper bound is $9.64136620021135$.
Minimization \path{fo8} changes from optimal at $58.48289264505729$
seconds and 65,082 nodes to limited at $60.065759896999225$ seconds and
61,591 nodes. The incumbent stays $22.3818959431557$; its candidate lower
bound is $20.1861035475133$. Both BASE proofs exceed 55 seconds and are
borderline, without erasing their actual loss, reduced progress or open
proof bound. Runtime and marginal feature causes remain unknown.

\input{INCLUDE_PREFIXcontrol-losses}

Completed same-source control 1, run \texttt{40817702688}, also loses these
two proofs, with its own node/bound tuples. Its full/common ratios are
$1.0137072547810155$ and $1.0379713986314822$; its matching original-192
ratios are $1.0158950238766664$ and $1.032175090768306$. This weakens
a unique feature-cause interpretation but does not identify a cause,
waive either actual loss, refresh noise or automatically rescore another
decision. Both control sources are AB5 with empty options. Cached BASE
counts once: self BASE, self CAND and control-1 CAND are three actual fresh
baseline observations, not independent repeats. No control-2 outcome is
used or assumed. Source-bound self and the official feature comparison
retain their original roles.

\subsection{Both elapsed costs and the new watchdog risk}

The all-class uncapped scan finds no pair satisfying both
$t_{\rm CAND}>2t_{\rm BASE}$ and
$t_{\rm CAND}-t_{\rm BASE}>5$ seconds. It retains both real increases
above five seconds:

\input{INCLUDE_PREFIXactual-costs}

\path{truck} costs an additional $5.86063323193230$ seconds and
\path{kriging_peaks-full050} costs $5.455009741010145$ seconds. A ratio
below two is not an exemption. Their causes and marginal feature costs
are unknown. Raw CPU fields are null; summed wall times are not CPU
measurements or a fixed-duration parallel makespan.

\input{INCLUDE_PREFIXnew-process}
\input{INCLUDE_PREFIXprocess-context}

The new \path{acopf_caseactivsg25k_qcqp} watchdog kill is absent from
\emph{both} accepted self kill sets. Current BASE returns normally at
$118.15945666702464$ seconds; CAND is killed at
$120.12723210407421$ seconds, return $-9$, without final parsed status,
scalars, nodes or solver time. The additional $1.9677754370495677$ seconds
falls below the wall gate, but loss of normal return and final fields
remains adverse. Recovery on the separate 70k case does not erase it.
Earlier feature/control kills give no inherited-kill or harmlessness waiver.

The retained 25k frame rejects a startup candidate for a linear right-side
violation of $0.0361582299280353$, then enters presolving and symmetry
processing. Rejection precedes presolving. It is neither an accepted final
finite-fiber witness nor an infeasibility certificate, and the killed
record supplies no final solution tuple. Full normal self stdout is
unavailable; a newly retained frame does not prove first occurrence.

The original mechanical screen \texttt{b8b82f66} remains
\texttt{UNRESOLVED}. Separate author process disposition
\texttt{e69095bc} and independent disposition \texttt{1f8b5676} settle
the saved classification, parser and process consistency within their DATA
scope. Final author \texttt{168ba7cd}, independent \texttt{d2a38c4e}
and numerical \texttt{f81e4e4e} DATA seals bind those additive roles;
they do not overwrite the primary screen. Harness-255 watchdog and
parser rules are consistent with the killed limited classification.
Recorded consistency neither identifies its cause nor waives the new
process risk, establishes source inactivity or proves global correctness.

\subsection{Every paired-limit deficit}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}

Among 800 paired limits, retain 29 worse incumbents and 281 weaker bounds:
310 directional entries across 295 adverse cases, with 15 overlaps.
Twenty-five adverse cases lie inside the original cohort and 270 outside.
The cohort's 43 paired limits are \emph{not} its adverse count. All three
full and cohort means worsen. There is one better incumbent and one better
bound outside the cohort; these do not erase the adverse rows. Paired
incumbent and finite-bound availability is unchanged, with 633 incumbents
in each arm. That scalar fact does not erase the new watchdog's missing
final status and nodes. Objective senses copy canonical rows even when
reference bounds are missing; no missing-reference case defaults to
minimization. Exact analysis retains both references, finite/missing
distinctions, processes and all 800 rows. Gap means and scalar comparisons
do not certify original point feasibility or explain their causes.

\subsection{Inherited failures, warnings and bounded assessment}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXerror-diagnostics}
\input{INCLUDE_PREFIXwarnings}

Both arms retain the same four reference-classified wrong identities and
seven errors, individually matched to accepted AB5 self nonclock tuples,
checker conditions and diagnostics. Reference/check tolerance limitations,
unsupported reader constructs, numerical LP errors and documented native
API limitations remain explicit. Six retained startup frames match self
literally; the new 25k frame has its own disposition. No new wrong/error
name or saved parser/provenance contradiction is established. DATA
acceptance is not fresh original final-point replay or global bug freedom.

The complete 1,030-line exact-source assessment \texttt{1636912a} and
independent static review v2 \texttt{81674a7c} found no concrete
implementation/publication bug or supported substantial speed revision.
Recorded original main models \path{blend480} (312 variables, 884 rows),
\path{fo8} (146, 273) and 25k ACOPF (328,044, 365,035) exceed heavy-capture
size guards. This bounded source fact supplies no complete callback/copy
trace, zero-overhead proof or timing explanation. Ordinary own-source
copy and publication contracts remain; no other method's policy is
imported. No cap, admission, search-order, copy, publication or tolerance
variant, and no extra experiment, is supported by this diagnosis.

\input{INCLUDE_PREFIXauthority}

\subsection{Final reasoning and measurement limits}

The three gear benefits are concrete, but the full comparison has no new
finish, both required timing thresholds are missed, both actual proof
losses remain unexplained, and the new watchdog and quality deficits stay
primary. OFF agrees with the fixed protocol default. This is a
recommendation only: it changes no source, branch default, merge state,
cache, tag or historical decision. The frozen pending-data body and v1
prose retain their earlier stage roles; only the accepted v2 judgment and
narrative supply this final single event.

Used current runs are \texttt{40822498108} (feature),
\texttt{40779254550} (accepted own BASE and matching self) and
\texttt{40817702688} (descriptive control 1). Old-to-AB5 comparison
\texttt{40771432260} is transition provenance only; old a767 self
\texttt{40077599340}, historical fibers run \texttt{40568108998} and its
ON advice remain historical, while \texttt{40742083242} is rejected 820
comparison history. Unmeasured 820 feature packages are not server results.
No second-control outcome is assumed. The new current advice does not
rescore or delete those historical records.

Both development and full sets have been seen; there is no held-out set.
Each arm is measured once. Reused BASE was measured earlier, and
side-by-side self variation does not measure between-run variation.
No independence, confidence interval, unique timing cause, marginal cost,
corpus-wide activation or combined-feature speed claim follows. This
reversible external preparation introduces no experiment, merge, queue,
root-availability or PDF approval gate.
'''
assert sha(NARRATIVE).startswith('9c871268')
(OUT / 'results.tex').write_text(results.replace('INCLUDE_PREFIX', PREFIX))

analysis = {
    'kind': 'External final corrected AB5 finite-fibers report from accepted saved joins; no new judgment or experiment',
    'run_id': J['run'], 'source_epoch': J['source_epoch'], 'candidate': J['candidate'], 'baseline': J['baseline'],
    'recommendation': 'off', 'numerical_default': 'off', 'explicit_default_override': False,
    'accepted_authority': {k: ACCEPT['packet'][k] for k in ['judgment', 'narrative', 'independent_judgment_review']},
    'source_and_profile': M['actual_run_metadata'], 'metadata_verification': J['metadata_verification'],
    'actual_BASE_identity': M['actual_BASE_identity'], 'full': J['full'],
    'original192_cohort': {k: J['prospective_cohort'][k] for k in ['selector', 'metrics', 'outside_metrics', 'scope']},
    'all192_original_cohort_rows': J['all_original_cohort_rows'],
    'current_AB5_self_noise': J['current_AB5_self_noise'], 'completed_control1_context': J['completed_control1_context'],
    'positive_observations': J['positive_observations'], 'both_actual_borderline_losses': J['finished_flips'],
    'paired_quality_summary': Q['summary'], 'inside192_quality': Q['declared_cohort'], 'outside192_quality': Q['outside_cohort'],
    'all800_paired_limit_rows': Q['all_rows'], 'all295_adverse_case_rows': Q['all_adverse_rows'],
    'all310_directional_entries': entries, 'adverse_retention': J['adverse_retention'],
    'all11_failure_frames_self_and_current': A['known_AB5_wrong_error_frames_both_current_arms'],
    'all7_error_diagnostics': ERRORS, 'all7_warning_frames': PD['retained_startup_frames'],
    'all7_process_identity_frames': A['all_kill_case_frames_including_recovered_BASE'],
    'new_process_and_warning_disposition': PD, 'uncapped_wall_costs': J['uncapped_wall_costs'],
    'initial_and_final_DATA_roles': {'initial_UNRESOLVED': PD['initial_primary_screen'], 'separate_author_process': ACCEPT['packet']['individual_process_disposition'], 'separate_independent_process': ACCEPT['packet']['independent_process_disposition'], 'final_DATA': J['data_acceptance']},
    'source_qualification': J['source_qualification'], 'source_opportunity_assessment': J['source_opportunity_assessment'],
    'static_assessment': SOURCE, 'independent_static_peer': STATIC,
    'source_contract': 'Complete exact optimizer and both native point checks precede fixing only original integer coordinates; continuous rational-fiber coordinates remain unfixed, no separate incumbent/bound. Stable captured native model; no callback/copy trace or zero-cost conclusion.',
    'used_runs': J['used_runs'], 'used_run_roles': J['used_run_roles'],
    'printed_tables': TABLES,
    'precision_roles': J['precision_roles'],
    'transitively_bound_original_input_hashes_not_reopened': J['audit_input_hashes'],
    'limits': J['limits'],
}
(OUT / 'analysis.json').write_text(json.dumps(analysis, indent=2, allow_nan=False) + '\n')
preferred = [f'{name}.tex' for name in TABLES] + ['results.tex', 'analysis.json']
issues = []
for filename in preferred:
    if not filename.endswith('.tex'):
        continue
    for number, line in enumerate((OUT / filename).read_text().splitlines(), 1):
        clean = re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$', '', line)
        if re.search(r'(?<!\\)_', clean):
            issues.append([filename, number])
assert not issues, issues
checklist = {
    'prepared_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'Final accepted-OFF external report prepared; independent saved/printed peer pending',
    'run_id': J['run'], 'source_epoch': J['source_epoch'],
    'accepted_recommendation': 'off', 'numerical_default': 'off', 'explicit_default_override': False,
    'candidate': J['candidate'], 'baseline': J['baseline'], 'pr': J['pr'], 'branch_default': 'FALSE', 'pr_state': 'open and unmerged',
    'accepted_authority': analysis['accepted_authority'], 'integration_include_prefix': PREFIX,
    'input_hash_manifest': INPUTS,
    'output_hash_manifest': {str(OUT / name): sha(OUT / name) for name in preferred},
    'coverage_checks': {'full': 1609, 'original192_rows_printed_once_in_cohort_table': 192, 'full_finished': [798, 796], 'cohort_finished': [149, 149], 'new_finishes': 0, 'both_losses_outside192_and_borderline': True, 'gear_base_times': ['4.87', '5.72', '4.72'], 'gear_candidate_times': ['0.03', '0.06', '0.03'], 'gear_base_nodes': [14765, 14756, 14866], 'gear_candidate_nodes': [0, 1, 0], 'gear_total_seconds': [15.31, 0.12], 'gear_saved_seconds': 15.19, 'control1_gear_total': 16.26, 'all_adverse_cases': 295, 'directional_entries': 310, 'worse_incumbents': 29, 'weaker_bounds': 281, 'overlap': 15, 'adverse_inside': 25, 'adverse_outside': 270, 'inside_paired_limits_not_adverse': 43, 'paired_limit_rows_saved': 800, 'all_three_full_and_cohort_means_worsen': True, 'scalar_availability_changes': 0, 'actual_costs_over5': 2, 'strict_severe': 0, 'inherited_wrong_each_arm': 4, 'inherited_errors_each_arm': 7, 'warnings': 7, 'new_watchdog': 'acopf_caseactivsg25k_qcqp', 'initial_screen_UNRESOLVED_preserved': True, 'new25k_final_tuple_absent': True},
    'initial_and_final_DATA_roles': analysis['initial_and_final_DATA_roles'],
    'source_contract': analysis['source_contract'],
    'source_and_profile': M['actual_run_metadata'],
    'tex_preflight': {'bare_underscore_issues': issues, 'compile': 'pending standalone current-package compile'},
    'peer_review': {'status': 'pending independent saved and printed evidence check'},
    'excluded_actions': ['No shared W file edit.', 'No raw3218 read or calculator rerun.', 'No source/proof/test replay.', 'No solve/probe/experiment.', 'No remote/PR/default/tag/cache/ready/merge change.', 'No new judgment, waiver, cohort or control2 outcome.', 'No new gate.'],
}
(OUT / 'checklist.json').write_text(json.dumps(checklist, indent=2, allow_nan=False) + '\n')
(OUT / 'checklist.md').write_text('''# Corrected AB5 finite-fibers final report preparation

This external packet renders accepted final judgment v2 `87ff1344`, accepted packet `ddd5cda7`, final independent review v2 `dcaa5722` and narrative v2 `9c871268`. Final OFF agrees with the fixed full protocol default; no override. PR 5 stays open/unmerged and its switch FALSE. Historical a767 ON remains unchanged. Formatting predecessors belong to the same single event.

`results.tex` is the preferred integrated section. All table inputs and exact saved values are present beside it; `analysis.json` retains all 192 original rows, all 800 paired-limit records, all 295 adverse cases and 310 directional entries, reference senses, processes, missing/finite fields, source/DATA/review roles and matching self/control context. Every prospective name appears exactly once in `cohort.tex`, including refusals. The three gear highlights remain inside that cohort and save 15.19 rounded seconds, with no new gear-only affected subset.

Preserve both outside-cohort borderline proof losses, both actual elapsed costs, all 295 adverse cases, the new 25k watchdog and its absent final tuple. The 43 inside paired limits are not the adverse count. The original b8b82 mechanical UNRESOLVED record remains distinct from additive e690/1f8b process dispositions and final 168b/d2a3/f81 DATA seals. Recorded consistency is not harmlessness, unique cause, source inactivity, fresh point proof or global bug freedom.

Own source contract: complete exact optimization and both native point checks before fixing original integer coordinates only; continuous rational coordinates remain unfixed and no separate incumbent or bound is submitted. Static size guards do not trace every callback/copy or prove zero overhead. Existing bounded source assessment and independent static peer support no concrete defect, substantial revision or extra experiment. Control 1 is descriptive, counts reused BASE once, refreshes neither BASE nor matching self noise, and supplies no cause or waiver. No control2 outcome is assumed.

Exact profile is harness 255831890a6a446257916e8f9e2df039976a9456, full/60 seconds, 24 workers, cpus null, 16000 MB, empty BASE options, exact candidate option presolving/finitefibers/enabled=TRUE, no fresh BASE, recipe ec76801e5129 and actual BASE 40779254550. All direct input and preferred output SHA-256 values are in checklist.json; original upstream input hashes are transitively retained without reopening raw data/source/calculators. Include prefix: `data/scip-corrected-ab5d7f0d/scip-finite-fibers/local/decision-evidence/`.

No shared report, source or remote was edited. No new data, experiment, source revision, judgment, waiver, cohort, merge or operational gate was introduced. Independent saved/printed peer review and current-package standalone compile are pending here; they validate this reversible preparation, not a new campaign decision.
''')
preview = OUT / 'preview'
preview.mkdir()
preamble = (W / 'report/main.tex').read_text().split('\\title{', 1)[0]
(preview / 'main.tex').write_text(preamble + '\\begin{document}\n\\chapter{Corrected SCIP finite fibers: final evidence}\n\\section{Current corrected-source results}\n' + results.replace('INCLUDE_PREFIX', str(OUT) + '/') + '\n\\end{document}\n')
print(json.dumps({'directory': str(OUT), 'preferred_outputs': len(preferred), 'direct_inputs': len(INPUTS), 'table_rows': {name: len(t['rows']) for name, t in TABLES.items()}, 'checklist_sha256': sha(OUT / 'checklist.json')}, indent=2))
