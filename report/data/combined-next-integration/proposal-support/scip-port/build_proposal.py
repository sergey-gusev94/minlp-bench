"""Assemble exact SCIP R1 publication files outside the shared report.

This reads accepted, frozen evidence. It does not run a solver or an old
capture/checking program and does not write shared files or metadata.
"""
from collections import Counter
import csv
import datetime
import gzip
import hashlib
import json
from pathlib import Path
import shutil

CAMPAIGN = Path('/home/sgusev/work/minlp-theory-speed-20261030')
ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT = CAMPAIGN / 'root-integration-next/scip-port-proposal'
PROPOSED = OUT / 'proposed'
RUN = CAMPAIGN / 'quadratic-path-cuts/scip/benchmark-41010769189'
QUAL = CAMPAIGN / 'quadratic-path-cuts/scip/native-pilot'
EVIDENCE = 'report/data/scip-path-r1-evidence'
NORMAL = 'report/data/measured-topic-extension/scip-path-r1'
GENERATED = 'report/features/generated/scip-path-r1'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    return digest(path.read_bytes())


def write(name, data):
    path = PROPOSED / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, bytes):
        path.write_bytes(data)
    elif isinstance(data, str):
        path.write_text(data)
    else:
        path.write_text(json.dumps(data, indent=2) + '\n')
    return path


def load(path):
    return json.loads(path.read_text())


def brief_ref(name):
    return {'path': name, 'sha256': sha(PROPOSED / name)}


def source_identity(path, packet=RUN):
    return {
        'source': str(path),
        'source_bytes': path.stat().st_size,
        'source_sha256': sha(path),
        'reproduction_identity': {
            'packet_root': str(packet),
            'original_relative_path': path.relative_to(packet).as_posix(),
            'rule': 'Original paths, immutable Git sources and recorded runtime/build dependencies may be required; no standalone relocated replay is promised.'
        }
    }


root_judgment = load(RUN / 'root-r1-data-judgment.json')
ready = load(QUAL / 'ready.json')
analysis = load(RUN / 'analysis/analysis.json')
identity = {
    'solver': 'scip',
    'candidate': '9db9517c01fca08d866fc548565f6a3dfd37fe5e',
    'baseline': 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',
    'run': '41010769189',
    'candidate_options': {'separating/pathcuts/enabled': 'TRUE'},
    'feature': 'scip-quadratic-path-cuts',
    'pr': 'https://github.com/sergey-gusev94/scip-dev/pull/31',
}
root_identity = {k: root_judgment[k] for k in identity}
root_identity['feature'] = root_judgment['solver'] + '-' + root_judgment['feature']
assert root_identity == identity
assert root_judgment['accepted_judgment'] == 'OFF' and root_judgment['override'] is False
assert ready['head_commit'] == identity['candidate'] and ready['base_commit'] == identity['baseline']
assert ready['ready_for_root_isolated_measurement'] and ready['default'] is False
assert analysis['full'] == root_judgment['full'] and analysis['affected'] == root_judgment['affected']
assert sha(RUN / 'analysis/analysis.json') == root_judgment['analysis_sha256']

# Only the three actual calculator outputs exist. Keep their bytes and labels.
assert sorted(p.name for p in (RUN / 'analysis').iterdir() if p.is_file()) == ['affected.tex', 'analysis.json', 'summary.tex']
for name in ('analysis.json', 'summary.tex', 'affected.tex'):
    write(GENERATED + '/' + name, (RUN / 'analysis' / name).read_bytes())

canonical = {}
for name in ('run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl'):
    rel = 'report/data/scip-quadratic-path-cuts/41010769189/' + name
    src = RUN / 'download/bench-41010769189' / name
    assert src.read_bytes() == (ROOT / rel).read_bytes()
    canonical[name] = {'path': rel, 'sha256': sha(src)}
canonical['analysis.json'] = brief_ref(GENERATED + '/analysis.json')

# Existing accepted publication inventories are exact possible references.
indexes = {}
for rel in ('report/data/next-results-evidence/copy-omission-manifest.json',
            'report/data/path-seven-evidence/copy-omission-manifest.json'):
    manifest = load(ROOT / rel)
    for item in manifest['files']:
        if item.get('destination') and item.get('action') != 'omit':
            encoding = item.get('encoding', 'gzip' if item['action'] == 'gzip' else 'identity')
            indexes.setdefault(item['source_sha256'], []).append((item['destination'], encoding, rel))
for ref in canonical.values():
    indexes.setdefault(ref['sha256'], []).insert(0, (ref['path'], 'identity', 'canonical accepted evidence'))
for name in ('analysis.json', 'summary.tex', 'affected.tex'):
    rel = GENERATED + '/' + name
    indexes.setdefault(sha(PROPOSED / rel), []).insert(0, (rel, 'identity', 'unchanged accepted calculator output'))
for name in ('run.json', 'summary.json', 'instances.csv', 'report.md'):
    rel = 'report/data/scip-baseline-corrected-ab5d7f0d/40779254550/' + name
    if (ROOT / rel).is_file():
        indexes.setdefault(sha(ROOT / rel), []).insert(0, (rel, 'identity', 'own corrected self canonical evidence'))

inventory = []
references = {}


def published_bytes(name):
    new = PROPOSED / name
    return new.read_bytes() if new.is_file() else (ROOT / name).read_bytes()


def capture(path, relative_name, packet=RUN):
    item = source_identity(path, packet)
    source_hash = item['source_sha256']
    # ZIP containers are redundant with complete decoded files and recorded API
    # identities; Python bytecode is not a source dependency.
    if path.suffix in ('.zip', '.pyc', '.pyo', '.so', '.o', '.a') or '__pycache__' in path.parts:
        item.update(action='omit', reason='Redundant downloaded archive, compiled/cache or runtime object. Its exact original hash and recorded acquisition/build identity remain; complete decoded scientific/source inputs are preserved separately.')
    else:
        found = None
        for dest, encoding, basis in indexes.get(source_hash, ()):
            actual = PROPOSED / dest if (PROPOSED / dest).is_file() else ROOT / dest
            if not actual.is_file():
                continue
            encoded = actual.read_bytes()
            decoded = gzip.decompress(encoded) if encoding == 'gzip' else encoded
            if digest(decoded) == source_hash:
                found = (dest, encoding, encoded, basis)
                break
        if found:
            dest, encoding, encoded, basis = found
            item.update(action='reference', destination=dest, encoding=encoding,
                        destination_bytes=len(encoded), destination_sha256=digest(encoded),
                        reason='Exact identical publication bytes, decoded when gzip; '+basis)
        else:
            data = path.read_bytes()
            dest = EVIDENCE + '/benchmark-41010769189/' + relative_name
            if len(data) >= 524288 and path.suffix in ('.json', '.jsonl', '.csv', '.log', '.txt', '.stdout'):
                encoded = gzip.compress(data, compresslevel=9, mtime=0)
                dest += '.gz'
                encoding = 'gzip'
                action = 'gzip'
            else:
                encoded, encoding, action = data, 'identity', 'copy'
            write(dest, encoded)
            item.update(action=action, destination=dest, encoding=encoding,
                        destination_bytes=len(encoded), destination_sha256=digest(encoded))
            indexes.setdefault(source_hash, []).insert(0, (dest, encoding, 'earlier exact copy in this inventory'))
    inventory.append(item)
    references[str(path)] = item
    return item


# Complete current DATA packet, including raw originals, all adverse tables,
# checker/support programs, failed reviewer attempts and both immutable reviews.
run_files = sorted(p for p in RUN.rglob('*') if p.is_file())
for path in run_files:
    capture(path, path.relative_to(RUN).as_posix())

# Reuse the already-published complete native qualification inventory. All of
# its current source bytes and surviving publication bytes authenticate here.
prior_rel = 'report/data/path-seven-evidence/copy-omission-manifest.json'
prior = load(ROOT / prior_rel)
qualification_entries = [x for x in prior['files'] if x['source'].startswith(str(QUAL) + '/')]
assert qualification_entries
for old in qualification_entries:
    path = Path(old['source'])
    assert path.is_file() and sha(path) == old['source_sha256'], str(path)
    item = source_identity(path, QUAL)
    item['prior_inventory'] = {'path': prior_rel, 'sha256': sha(ROOT / prior_rel)}
    if old['action'] == 'omit':
        item.update(action='omit', reason=old.get('reason', 'Original qualification binary/runtime omission retained.'), inherited_original_omission=True)
    else:
        dest = old['destination']
        encoding = old.get('encoding', 'gzip' if old['action'] == 'gzip' else 'identity')
        encoded = (ROOT / dest).read_bytes()
        decoded = gzip.decompress(encoded) if encoding == 'gzip' else encoded
        assert digest(decoded) == item['source_sha256'], str(path)
        item.update(action='reference', destination=dest, encoding=encoding,
                    destination_bytes=len(encoded), destination_sha256=digest(encoded),
                    reason='Complete native source/qualification evidence is included byte-identically; retain its original copy/omission chain.')
    inventory.append(item)
    references[str(path)] = item

manifest_path = EVIDENCE + '/copy-omission-manifest.json'
write(manifest_path, {
    'schema': 1,
    'scope': 'Complete accepted SCIP path R1 DATA packet plus exact references to the existing complete native qualification inventory. All original files remain unchanged. No relocated runtime replay is promised.',
    'roots': [str(RUN), str(QUAL)],
    'files': inventory,
})

qualification = {
    'original_ready': references[str(QUAL / 'ready.json')],
    'original_qualification': references[str(QUAL / 'qualification.json')],
    'original_manifest': references[str(QUAL / 'qualification-manifest.json')],
    'status': 'QUALIFIED',
    **{k: v for k, v in identity.items() if k != 'run'},
    'default_enabled': False,
    'branch': 'feat/quadratic-path-cuts',
    'base_ref': 'baseline/corrected-20261028',
    'normalization_status': 'EXACT_PATH_EQUIVALENCE_FROM_ROOT_ACCEPTED_DATA',
    'authority_scope': 'Existing exact source qualification and ROOT DATA judgment. No author source approval, new review vote or actual-report integration approval.',
    'earlier_stage_note': 'Original qualification.json says PENDING_TWO_FINAL_WHOLE_REVIEWS at its sealed author checkpoint; ready.json supplies the later two-PASS remote-publication gate without rewriting that checkpoint.',
}
write(NORMAL + '/qualification.json', qualification)
for letter, receipt in (('a', 'source-bound-receipt.json'), ('b', 'receipt.json')):
    p = RUN / ('data-review-' + letter)
    original = load(p / 'review.json')
    root_review = next(r for r in root_judgment['original_reviews'] if r['reviewer_id'] == '/root/scip_path_data_' + letter)
    assert original['verdict'] == 'PASS' and sha(p / 'review.json') == root_review['review_sha256']
    write(NORMAL + '/data-review-' + letter + '.json', {
        'reviewer_id': root_review['reviewer_id'],
        'model': root_review['model'],
        'verdict': 'PASS',
        'identity': identity,
        'evidence': canonical,
        'original_review': references[str(p / 'review.json')],
        'original_report': references[str(p / 'review.md')],
        'original_receipt': references[str(p / receipt)],
        'normalization_status': 'EXACT_PUBLICATION_PATH_EQUIVALENCE',
        'scope': 'The existing distinct independent DATA review, with its original complete files and identity. No new vote, author acceptance or actual-report integration review.',
    })
write(NORMAL + '/normalization.json', {
    'authority': 'ROOT accepted SCIP R1 DATA/OFF judgment, exactly preserved publication paths',
    'original_root_judgment': references[str(RUN / 'root-r1-data-judgment.json')],
    'review_identities': [r['reviewer_id'] for r in root_judgment['original_reviews']],
    'qualification': qualification,
    'canonical_evidence': canonical,
    'copy_manifest': brief_ref(manifest_path),
    'actual_report_integration_receipt': 'report/data/path-seven-integration/root-integration.json',
    'scope': 'Path/hash equivalence of accepted original source and DATA only. ROOT separately records actual applied content, graph, checker/build/readback, two independent final integration reviews and publication. All original absolute identities, histories and limits remain.',
})

features = r'''The measured SCIP source is
\path{9db9517c01fca08d866fc548565f6a3dfd37fe5e},
\href{https://github.com/sergey-gusev94/scip-dev/pull/31}{PR 31},
branch \path{feat/quadratic-path-cuts}, against corrected AB5
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}.
The PR targets \path{baseline/corrected-20261028}. The exact comparison
option is \texttt{separating/pathcuts/enabled=TRUE}; its default remains OFF.
All original constraints, objective terms and ordinary strengthening stay in place.

\paragraph{A small native subset of the shared theory.}
The separator uses the same nonnegative five-argument fan proved in the
shared derivation, with four bounded physical variables and one constant.
It tries both path directions, all 16 box reflections, and only the two
fixed nonnegative scale vectors $(3,3,1,3,3)$ and $(7,8,2,2,0)$.
It implements neither generic 31-support pricing nor the compact four-/one-system
or global pricing theorems. It assumes no compact moment closure, consistent
triple law or exact binary diagonal relation at the LP query.
Floating evaluation only ranks proposals; it supplies no validity authority.

\paragraph{Source, ownership and numerical export.}
Source recognition admits only active, direct transformed-variable children.
It uses existing bare square expressions, unit-coefficient products with
two variable children, and existing LP columns. Positive nonlinear locks
license upward square auxiliaries; both lock directions license the product
graph equality. General affine/aggregated maps, aliased roles and missing
columns are refused. Actual global bounds normalize the transformed children;
original names do not establish correspondence. The source screen requires
finite bounds strictly inside $(-10^8,10^8)$ and a computed width not below
$10^{-8}$. Interval certification independently requires a positive width.

Directed interval arithmetic encloses the exact dyadic physical polynomial.
After a positive power-of-two scale, coefficient-conversion errors are
compensated over valid graph ranges and the lower row side is rounded outward.
The final physical square coefficients must be nonnegative. This sign extends
graph validity to upward square slack; a finite graph square range is not
used as a bound on that slack. Product slack is not licensed.
Nonfinite or oversized intervals, nonzero scaled coefficients below $10^{-8}$,
unsupported maps or insufficient separation refuse the proposal.

The implementation avoids row cleanup and checks the actual stored row:
all variables and coefficients, nonzero count, zero row constant and lower
side must match. A directed lower bound on final-byte violation must exceed
$10^{-5}$ and SCIP's native efficacy test must pass before insertion.
All source pointers are borrowed only during the callback; rows capture
their variables and are released through the native row interface.
No expression, variable, iterator or row pointer is retained across callbacks.

\paragraph{Discovery and cost.}
The pass runs at optimal root LP checkpoints with no pending cuts. It considers
at most 16 such points, at most 5000 constraints and 20000 expression visits
per point, 128 square vertices, 512 product edges and 1024 candidate paths.
Only the best floating proposal is certified at a point. After a successful
native add-row call it stops for that solve, offering at most one row.
These are discovery limits,
not complete pricing, final ordinary-separator closure or a useful time bound.
The source scan, nested path search, interval certification, stored row and
subsequent LP/enforcement/search work all cost time. OFF avoids that scan and
separation work. The comparison below determines whether the complete method
helped; valid point separation alone does not do so.

\paragraph{Local qualification and earlier negative evidence.}
Seven focused tests and four existing minor tests pass. Twenty-four repeated
BASE/OFF/default observations match status, objective, bound, nodes and LP
signatures. Native rows were accepted and applied on nvs13, nvs17, nvs19 and
nvs24. Two fresh independent whole-source reviews bind the exact final source
and qualification manifest, including build, lifetime, source, numerical,
refusal, cost and OFF contracts. These are pre-run local observations; they
do not authenticate server activation or establish speed.

The earlier source/cost investigation remains preserved. Six directed rows
on three strengthened saved LP snapshots, including four rows jointly on
nvs24, separated points but gave no material copied-LP objective increment
(differences about $3\cdot10^{-12}$). Those numerical copies prove neither
exact redundancy nor absence of downstream benefit. ROOT released the bounded
native pilot because later enforcement, propagation, LP work or search could
still change. The earlier deferral is historical evidence, not an erased failure.

The postsolve Debug negative-time clock assertion remains with its successful
BASE control and serial retry; cause and feature attribution are unresolved.
arki0005/nvs05 did not reach the callback and elec25 reached an external
30-second timeout. The benchmark supplies no evidence attributing a current
loss or kill to that earlier clock observation. Complete source, command,
build, test, native-row, OFF and review records remain in the qualification
inventory cited in the provenance component.
'''
write('report/features/scip-quadratic-path-cuts.tex', features)

losses = load(RUN / 'data-review-a/completion-losses.json')
loss_lines = []
for row in losses:
    b, c = row['base'], row['cand']
    loss_lines.append(r'\path{' + row['instance'] + '} & ' + f"{b['wall']:.6f} & {c['wall']:.6f} & {int(b['nodes'])}/{int(c['nodes'])} & " + ('clear' if row['clear'] else 'borderline') + r' \\')

raw = [json.loads(line) for line in (RUN / 'download/bench-41010769189/results.jsonl').read_text().splitlines()]
records = {(r['name'], r['arm']): r for r in raw}
assert len(records) == len(raw) == 3218
kill_names = sorted(set(root_judgment['current_kills']['base']) | set(root_judgment['current_kills']['cand']))
kill_lines = []
for name in kill_names:
    b, c = records[name, 'base'], records[name, 'cand']
    kill_lines.append(r'\path{' + name + '} & ' + f"{b['wall']:.6f} & {c['wall']:.6f} & " + ('yes' if b['killed'] else 'no') + '/' + ('yes' if c['killed'] else 'no') + r' \\')

results = r'''\section{SCIP R1: full comparison and accepted OFF judgment}
\label{sec:scip-path-r1-results}
ROOT accepted DATA and OFF without override for run \texttt{41010769189}
at the exact source above. Both independent DATA reviews authenticate the
recorded evidence and reproduce the calculations. This is a negative measured
result, not a global correctness certificate. No merge or default change follows.

\subsection{Run, cache, declared set and precision}
The comparison is full 1609, 60 seconds, 24 workers, automatic CPU placement,
16000 MB and shift one second, with empty BASE options and no fresh BASE.
The host is \path{dantzig.ecn.purdue.edu}, harness source
\path{255831890a6a446257916e8f9e2df039976a9456}, results recipe
\texttt{ec76801e5129}. Corrected self-comparison \texttt{40779254550}
has the same source/profile/recipe. Every current raw BASE record equals
its independently downloaded self BASE object, including precise fields
and output tails. This authenticates cache identity separately from timing noise.
It supplies no per-process server executable/dependency attestation.

The prospective 295-name affected set is a source-defined nonexhaustive
expectation declared before outcomes. Its complete census and input hashes
remain. It is not native admission, local activation or a replacement for
full-set side effects. No native callback/row trace is available for any
server name. The four local activation targets and Discopt's different
45-name context cannot replace this declaration.

All 3218 raw name/arm records and all 1609 CSV names reconcile. The tables
use CSV wall times rounded to 0.01 seconds. Solved/unverified count finished;
all other classes cost 60 seconds in SGM, while finished overruns remain
uncapped. Full CSV SGM is 13.039947504 to 13.491706035, ratio 1.034644199;
the common-finished ratio is 1.096996555. Raw summary precision instead gives
13.048749052 to 13.499699999, ratio 1.034558941 and common ratio 1.096696966.
These legitimate precision differences do not alter advice.

\input{features/generated/scip-path-r1/summary}

Declared-set CSV SGM is 18.733360959 to 19.303986038, ratio 1.030460369;
119 common finishes have ratio 1.098725315. Raw counterparts are
18.740778702 to 19.310773623, ratio 1.030414687 and common ratio 1.098541240.
Own matching self has no class flips; full CSV ratio is 1.000224477 and
declared ratio 0.999789634. Side-by-side self variation does not estimate
between-run variability or identify a feature cause in a cached comparison.

\subsection{Every completion loss}
Full classes are solved 798/792, unverified 0/0, limit 800/806,
wrong 4/4 and error 7/7. There are zero gains and six losses: four clear
and two borderline. Only \path{pedigree_ex485} belongs to the declared 295.
All six BASE statuses are optimal; all CAND statuses are time-limit with
return code zero. Their incumbents are unchanged and proof bounds weaken
in the objective sense. Their causes remain unresolved.
\begin{center}\small
\begin{tabular}{@{}p{0.32\textwidth}rrrl@{}}\toprule
Loss & BASE wall & CAND wall & Nodes B/C & Scope\\\midrule
''' + '\n'.join(loss_lines) + r'''
\bottomrule\end{tabular}\end{center}
blend480 and fo8 finish above 55 seconds in BASE and are borderline;
the other four are clear losses. Often fewer reported nodes coexist with
a lost finish. No raw feature trace, exact original point or matched causal
cost decomposition explains these events. Being outside 295 does not prove
nonactivation. All losses independently prevent ON; none is waived as noise,
a shared-control event or a syntactic nonmatch. No CSV or raw row satisfies
both strictly more than twice BASE wall and more than five extra seconds.
That predicate does not erase the six completion losses.

\subsection{All correctness flags and errors}
All four wrong classifications retain the exact nonclock native tuple in
both arms and both raw corrected-self arms. They remain wrong, not finished:
\begin{center}\small
\begin{tabular}{@{}p{0.31\textwidth}rrr@{}}\toprule
Wrong-class name & Objective = bound & Ref. primal & Ref. dual\\\midrule
\path{emfl050_5_5} & 18.913598059 & 18.91165289 & 18.91340776\\
\path{ex7_3_5} & 1.205964199 & 1.20687143 & 1.206653048\\
\path{hybriddynamic_fixedcc} & 1.473526868 & 1.473777778 & 1.473777778\\
\path{hybriddynamic_varcc} & 1.535875380 & 1.536415161 & 1.536415161\\
\bottomrule\end{tabular}\end{center}
emfl050\_5\_5 has saved primal below saved dual, and its returned bound
exceeds the saved feasible reference beyond the fixed tolerance. The other
three returned values lie below saved duals beyond tolerance. Existing AB5
history describes reference/feasibility-tolerance discrepancies, but original
returned points are unavailable. No new attribution or global soundness claim
is made. The tolerance is $10^{-6}+10^{-4}\max(1,|r|)$. Unchanged flagged
tuples establish no newly introduced wrong canary, not general correctness.

All seven error identities and their nonclock native results also match both
feature arms and both self arms. Every diagnostic tail is retained:
\begin{center}\small
\begin{tabular}{@{}p{0.39\textwidth}rp{0.42\textwidth}@{}}\toprule
Error & Return code & Diagnostic\\\midrule
\path{ann_compressor_tanh} & 0 & unsupported tanh reader\\
\path{ann_cumene_tanh} & 0 & unsupported tanh reader\\
\path{ann_fermentation_tanh} & 0 & unsupported tanh reader\\
\path{ann_peaks_tanh} & 0 & unsupported tanh reader\\
\path{batchs201210m} & 255 & LPERROR $-6$, numerical cause unresolved\\
\path{fuzzy} & 0 & unsupported vararg reader\\
\path{wastewater12m2} & 255 & LPERROR $-6$, numerical cause unresolved\\
\bottomrule\end{tabular}\end{center}
A reader return code zero is not a successful native solve when no native
status exists. The two LP errors retain scalar progress, not final certified
solutions. All seven errors are outside 295; three wrong canaries are inside.
No new wrong/error identity or changed inherited canary result is established.
Missing original points and reference uncertainty remain explicit limits.
\path{ball_mk4_15} is limited in both SCIP arms, not unverified or finished.
Its primal reference is missing and dual reference is finite 58.828859;
Discopt's different classification is not transferred.

\subsection{All adverse quality rows, costs and process risk}
There are 800 paired limits and 757 finite feasible references. Incumbents
exist on 633/630 rows; sense-aware changes are one better, 65 worse, 567 same
and 167 absent in both. Bounds are one better, 334 worse, 405 same and 60
absent in both. The full directional adverse union has 360 distinct names,
59 inside 295. Every row and its counterpart remain, including favorable,
unchanged and missing values. Causes are unknown. The separate strict
increased-distance inventories have 368 full and 56 declared names; their
unions with directional adverse cases are 383 and 62. These different
disclosures must not be added or treated as extra material losses.

Declared 295 has 172 paired limits, 157 finite references and 119/116
incumbents. Incumbent changes are one better, nine worse, 109 same and 53
absent in both; bound changes are one better, 52 worse, 103 same and 16
absent in both. polygon100 improves a bound; tspn15 improves an incumbent
but worsens a bound. Neither supplies a finish gain or cancels adverse cases.
\begin{center}\small
\begin{tabular}{@{}lrr@{}}\toprule
Paired-limit mean distance & Full BASE/CAND & Declared BASE/CAND\\\midrule
Final gap & 0.646783/0.654513 & 0.748186/0.757506\\
Primal reference & 0.326066/0.333192 & 0.360338/0.375720\\
Dual reference & 0.510594/0.517613 & 0.614456/0.621849\\
\bottomrule\end{tabular}\end{center}
Final means use all paired limits; reference means use finite feasible
references. Reference distances are not original proof gaps or monotone
improvement measures beyond a nonoptimal reference.

All eleven killed records have return code minus nine and lack final native
status, objective, bound, nodes and solver time. The six-name union and
every paired counterpart are:
\begin{center}\small
\begin{tabular}{@{}p{0.46\textwidth}rrl@{}}\toprule
Name & BASE wall & CAND wall & Killed B/C\\\midrule
''' + '\n'.join(kill_lines) + r'''
\bottomrule\end{tabular}\end{center}
The feature CAND's extra kill is \path{acopf_caseactivsg25k_qcqp}.
The own-self CAND's extra kill is instead \path{acopf_caseactivsg70k_qcqp}.
These are different identities. The shared five kills and any own-self kill
do not waive the new 25k event or identify its cause. BASE 25k already reached
a time limit at about 118.159 seconds with no incumbent/bound; the CAND
kill is still adverse. Output tails identify where output stopped, not OOM,
resident memory, feature activation or an infeasibility proof.

SCIP receives its internal \texttt{limits/memory=16000}, plus one LP and
one parallel solver thread. This is not measured RSS or an independently
attested OS-hard resident-memory cap. The watchdog targets 120 seconds;
wait, kill and reap can exceed it. Summed raw process wall is
54038.048018706/54846.076740172 seconds, a concurrent-instance sum rather
than CPU or workflow elapsed time. Walls exceed 60 seconds on 800/807 rows.
CAND \path{graphpart_3pm-0444-0444} finishes at 60.160848722 seconds
(reported solver time 59.94) and remains uncapped in SGM; BASE finishes
at 54.542224955 seconds. Unfinished 60-second scoring hides actual overruns.
Reported solver time exists on 1597/1596 records. All missingness, matched
and unmatched timing sums, tails and residual costs remain in both DATA
packets; none isolates feature time, loading, host variation or search cost.

All four locally qualifying targets finish in both server arms, with
rounded wall/node observations nvs13 0.31/0.41 seconds and 21/27 nodes;
nvs17 1.97/2.17 and 90/102; nvs19 2.87/3.02 and 167/146; nvs24
11.48/12.94 and 986/701. These are endpoint observations, not server
activation or causal cost measurements. Fewer nodes in some cases do not
establish speed.

\subsection{Decision and every declared instance}
The numerical default is OFF: net finishes are minus six, full CSV ratio
exceeds 1.01, declared net is minus one, and neither relevant ratio reaches
0.98. All six unexplained losses also fail the ON loss gate. ROOT accepted
OFF without override for this exact R1 source/run. All correctness flags,
quality deterioration, costs and unknown causes remain. No repeat is justified
merely to seek a win; a later source change requires a concrete reason,
renewed qualification, two DATA reviews and ROOT's explicit source-specific
acceptance. The following unchanged calculator table prints all 295 names.
\input{features/generated/scip-path-r1/affected}
'''
write('report/results/scip-quadratic-path-cuts.tex', results)

provenance = r'''\section{SCIP path R1: exact source and DATA provenance}
\label{sec:scip-path-r1-provenance}
All five unchanged canonical files, including complete raw JSONL, are at
\path{data/scip-quadratic-path-cuts/41010769189/}. Exact accepted calculator
output is at \path{features/generated/scip-path-r1/}. The declared 295-name
list, its hash, census, every input identity and the local qualification
remain under the included native-pilot evidence inventory at
\path{data/path-seven-evidence/quadratic-path-cuts/scip/native-pilot/}.
Its original source/manifest, tests, four applied rows, repeated OFF/default
checks, both whole-source reviews, build identities, limits and earlier
failed attempts retain their exact copy/reference/omission records.

The exhaustive additional inventory at
\path{data/scip-path-r1-evidence/copy-omission-manifest.json} retains the
complete DATA packet: both original reports/JSON/receipts and programs,
all adverse and favorable rows, losses, reference limits, canary/error tails,
current and own-self process comparisons, artifact/API/cache identities,
reporting replays and ROOT's exact OFF judgment. Large plain data use
deterministic reversible gzip; identical published bytes are referenced.
Redundant ZIP containers and compiled/cache/runtime objects have explicit
original hashes and omissions. Source captures and checker dependencies
remain; original paths, immutable Git objects and recorded runtime/build
facilities may still be needed. No standalone relocated replay is promised.

Normalized publication paths under
\path{data/measured-topic-extension/scip-path-r1/} preserve the two distinct
original DATA identities and hashes, the exact qualification and canonical
evidence. They translate paths; they create no new source approval or review
vote. ROOT's existing source-specific DATA/OFF judgment supplies authority.
The separate \path{data/path-seven-integration/root-integration.json}
receipt records the actually applied source/graph/content and checker,
build/readback, two fresh whole-final integration reviews and publication.
Those actual reviews are distinct from the old source and DATA reviews.
No merge, default flip or new experiment follows from this normalization.

Original author pending/no-dispatch phrases retain their dated checkpoints;
the later ready record, ROOT dispatch, accepted DATA and final integration
receipt define their later scopes. The measured source is 9db9517c, not a
later PR head, earlier source/cost deferral or a Discopt source. Full side
effects and declared 295 retain separate meanings; no server activation
list or original solution point is manufactured. All six completion losses,
four wrong flags, seven errors, eleven current kills and the distinct
feature-25k/own-self-70k histories remain part of the accepted negative result.
'''
write('report/provenance/scip-quadratic-path-cuts.tex', provenance)

discussion = r'''\section{Joint evidence, improvements and recommended decision}
Both solver-specific R1 comparisons have accepted OFF judgments without
override. Each decision belongs to its own source, baseline, options, cohort
and DATA reviews. Neither local activation nor the other solver's results
supplies missing evidence. Finish changes and timing ratios are not pooled,
and no combined-configuration result exists. All PRs remain unmerged and
runtime defaults remain OFF.

\subsection{What was tested and what the theory does not promise}
The shared fan derivation remains unchanged. Discopt prices a bounded
uniform scalar on $[0,8]$ over a capped path/reflection search and retains
up to eight rows. SCIP ranks two fixed scale vectors at bounded pending-zero
root points and accepts at most one row. Source contracts, numerical export,
baseline strengthening and reoptimization owners differ. Neither bounded
discovery proves absence of all violated fan rows, normalized-optimal pricing
or complete hull separation.

Bare graph squares/products and an optimal LP query do not establish compact
PSD/RLT closure, exact consistent triples or binary-tree marginal promises.
The generic pricing theorem and cheaper promise-dependent theorems remain
separate. Ordinary aggregate OA or a pending-zero checkpoint must not be
renamed full cheap-strength closure. The numerical row certificates use
actual source ownership, graph-range conversion reserves and final square
recession signs; finite graph bounds are not epigraph-slack bounds.

\subsection{Why no solve-speed improvement was accepted}
Each comparison has no new finishes, unexplained completion losses and
time/quality deterioration in its own views. Local accepted rows and fewer
nodes on selected server endpoints do not establish faster solves. Possible
costs include source discovery, proposal/certification, extra stored rows,
LP reoptimization and changes in later enforcement or search. Earlier cached
BASE measurements, host variation and inherited time-budget or numerical
behavior can also affect endpoints. The supplied data do not identify those
contributions or prove feature activation/nonactivation on an adverse name.
The causes remain unknown. An unchanged copied LP objective is neither a
proof of uselessness nor evidence of useful downstream work.

SCIP's four inherited wrong and seven error canaries keep their exact nonclock
tuples and classifications; missing original points prevent global exoneration.
Its new 25k process kill is distinct from the own-self 70k kill. Discopt has
its own unverified/reference and process limits. Neither shared-control
history, equal counts, syntax screening nor self noise waives an unexplained
loss or new risk. The full adverse records and every declared instance stay
with their owning solver result.

\subsection{Supported improvements and next work}
The shared theory's improvement dispositions and the separate native cost
investigations are retained. Discopt's completed saved-query investigation
proves an exact query-local moment-cache simplification and identifies one
missed stronger physical row among its retained candidates. It does not
qualify identical extreme-input/refusal/deadline behavior or measured whole-solver
gain. Wider discovery, physical-efficacy ranking, a warm root transaction,
generic independent-scale pricing, new moments and unsupported compact/global
shortcuts remain separately costed or deferred. A cache-only experiment is
not released by these operation counts.

The later reviewed cheap native square/pair-minor follow-up supports conditional
consideration of a small Discopt root-only pilot; it does not supply a new
path-source result or performance recommendation. A duplicate SCIP port is
deferred because its existing registered minor and ordinary square owners
already provide relevant strengthening; no missing useful native consumer
was established there. These engineering developments do not increase the
45-family inventory or measured counts. OT02 caps and JC04 cubic rows are
other source-specific hypotheses under their own report and release gates.

A future bounded pilot need not first reverse the entire R1 OFF verdict or
enforce a hypothetical stronger baseline. It does need a credible native
source/solve-work case, complete mathematics and numerical authority,
bounded costs, actual report validation and ROOT's separate release. Production
changes then require meaningful tests, exact-option activation, repeated
deterministic OFF checks, two fresh whole-source reviews, a prospective
structural declaration and a qualified source-specific measurement. Failed
or negative evidence must remain. No outcome-selected guard or repeated
benchmark merely in search of a win is justified.

The installed source-history tooling preserves old authority and explicit
source/judgment successors. With \texttt{HISTORY\_SHA256=None}, no successor
is admitted here. Both path solver ports enter by first admission in this
publication. Later multi-solver-topic successors and interleaved new admissions
remain outside that migration's documented scope and fail closed; they need
a separately reviewed extension. No fake feature ID, count bump or discarded
R1 result can substitute for that authority. The separate qualified book
refusal repair and its comparison remain source-specific evidence, not a
path improvement or automatic change to the old book R1 judgment.
'''
write('report/topics/discussion/quadratic-path-cuts.tex', discussion)

record_fields = {
    'schema': 'ROOT metadata fragment only; not a normalized acceptance or source/content seal',
    **identity,
    'accepted_recommendation': 'off', 'numerical_default': 'off',
    'judgment_override': False,
    'judgment_reason': root_judgment['reason'],
    'merged': False, 'branch_switch_default': 'off',
    'runs': ['41010769189', '40779254550'],
    'full': analysis['full'], 'affected': analysis['affected'],
    'artifacts': 'report/data/scip-quadratic-path-cuts/41010769189',
    'title': 'Quadratic path cuts', 'display_name': 'SCIP quadratic path cuts',
    'qualification': brief_ref(NORMAL + '/qualification.json'),
    'data_reviews': [brief_ref(NORMAL + '/data-review-' + x + '.json') for x in 'ab'],
    'evidence': canonical,
    'correctness_passed_scope': root_judgment['correctness_passed_scope'],
    'losses_explained': False,
    'original_root_judgment': references[str(RUN / 'root-r1-data-judgment.json')],
    'root_must_seal': ['actual topic/feature map', 'actual six-layer source record', 'exact transitive graph dependencies', 'record/ledger content and receipt links', 'root acceptance and descriptor pin', 'final actual report integration'],
}
(OUT / 'metadata-fragment.json').write_text(json.dumps(record_fields, indent=2) + '\n')
(OUT / 'feature-map-fragment.json').write_text(json.dumps({
    'id': identity['feature'], 'solver': 'scip', 'feature': 'quadratic-path-cuts',
    'implementation': 'report/features/scip-quadratic-path-cuts.tex',
    'implementation_labels': ['ch:scip-quadratic-path-cuts'],
    'results': 'report/results/scip-quadratic-path-cuts.tex',
    'provenance': 'report/provenance/scip-quadratic-path-cuts.tex',
}, indent=2) + '\n')

application = []
for path in sorted(p for p in PROPOSED.rglob('*') if p.is_file()):
    name = path.relative_to(PROPOSED).as_posix()
    target = ROOT / name
    application.append({
        'source': str(path), 'destination': name,
        'bytes': path.stat().st_size, 'sha256': sha(path),
        'required_input_sha256': sha(target) if target.is_file() else None,
        'action': 'replace' if target.is_file() else 'add',
    })
retained = [{**ref, 'action': 'retain-and-include-in-publication', 'source': str(ROOT / ref['path'])}
            for name, ref in canonical.items() if name != 'analysis.json']
(OUT / 'application-manifest.json').write_text(json.dumps({
    'schema': 1,
    'scope': 'Exact disjoint SCIP R1 publication additions; ROOT applies/reseals metadata and reviews actual integration. No shared edits performed here.',
    'files': application,
    'retained_canonical_publication_inputs': retained,
    'root_owned_not_edited': ['topics/quadratic-path-cuts.tex wrapper and implementation label', 'topic/source/performance/ledger registries', 'acceptance/source dependency/descriptor pins', 'actual integration receipt and global counts'],
}, indent=2) + '\n')

summary = {
    'source_files': len(run_files), 'qualification_reference_entries': len(qualification_entries),
    'inventory_records': len(inventory), 'actions': dict(Counter(i['action'] for i in inventory)),
    'application_files': len(application),
    'new_bytes': sum(i['bytes'] for i in application),
    'analysis_output_sha256': {p.name: sha(p) for p in (RUN / 'analysis').iterdir() if p.is_file()},
    'no_shared_writes': True,
    'no_acceptance_or_metadata_seal_authored': True,
}
(OUT / 'assembly.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
