# Development protocol

This document describes how solver improvements (features) for SCIP and
discopt are developed, measured against a frozen baseline, decided on and
reported. The harness itself is described in [README.md](README.md); this
document refers to it rather than repeating it.

The main report covers mathematical developments intended to make the
solvers faster: proved optima or bounds, valid inequalities,
optimum-preserving reductions, exact reformulations, and solver algorithm
improvements with a justified correctness argument. State each method's
assumptions and solver-specific numerical contract. Do not present uncertain
theory as an established result.

Incumbent-only heuristic search and repair are outside this scope. Preserve
any existing work and measurements in a separate archival document; they do
not count as active developments in the main report.

Classify a method by the authority for its published conclusion, rather than
its callback or function name. An untrusted proposal is acceptable only when
a complete independent check establishes the claimed mathematical
consequence under the stated numerical contract. Failure or interrupted work
must leave the ordinary solver valid and must not publish an unsupported
consequence. Such a proposal does not itself supply proof authority.

## 1. Where things live

| Place | Contents |
| --- | --- |
| minlp-bench (this repository) | the harness ([README.md](README.md)), this protocol, the report ([report/](report/)) and the decisions ledger ([report/decisions.csv](report/decisions.csv)) |
| minlp-notes (separate repository) | scratch area: exploration, theory drafts, prototypes |
| scip-dev, discopt-dev | solver code: feature branches, pull requests, the solvers' own tests |

Earlier reports and studies in minlp-notes (for example `solver_improvements/`
and the `research-*` folders, such as `research-20261026-bound-tightening/`)
are a source of ideas only. Nothing from them enters the report unless it is
re-derived or re-measured under this protocol.

GitHub Actions are disabled in the solver repositories, so their tests run
locally.

Server runs are kept to what a decision needs: normally the one decision run
per pull request (section 3). A repeat or an additional run, for example a
longer time limit on a custom `sets/<name>.txt`, is made when it is needed,
and the chapter records why. Agents start server runs and merge pull requests
with the user's approval, which can be given in advance as an instruction,
for example to carry a feature through its checks and decision and merge it.

## 2. Baselines

Each solver repository has two tags, described in the table in
[README.md](README.md#solver-repositories-and-baselines): `official`, the
official commit the work starts from, which never moves, and `baseline`, the
reference every feature is measured against.

The user decides when a baseline moves and when it is frozen. A baseline is
frozen by a ledger row with `outcome=frozen` that names its self-comparison
run.

### When the baseline moves

A frozen baseline moves only for:

1. a wrong-answer bug in the baseline, or
2. a bug in a code path that a feature needs.

Fixes are reported upstream. Performance-only upstream bugs, such as
time-limit overruns that both arms share, do not justify a move.

### How the baseline moves

1. Add a ledger row (`kind=baseline`, `outcome=moved`) with the reason.
2. Run `full` at 60 s with the old baseline commit as base and the new one
   as candidate. Give the old baseline by its commit, since the `baseline`
   tag will point to the new one. Stored results of the old baseline are
   reused if present.
3. Move the `baseline` tag, run the self-comparison of the new baseline
   (next section), and add the `frozen` ledger row naming that run.
4. Update the table in [README.md](README.md#solver-repositories-and-baselines).
5. Merge the new baseline into `main`, and rebase the open feature branches
   that have no decision yet onto it.

After the tag moves, every clone must run `git fetch --tags --force` before
branching or rebasing. Each pull request description records the baseline
commit its branch was created from.

Decisions already made stay valid; the ledger and each chapter record which
baseline they were measured on. A decided feature is re-run only if it
touches the fixed code.

### Self-comparison

Every baseline needs one self-comparison run: `base` and `candidate` both
`baseline`, `set=full`, `time_limit=60`, `fresh_base`. Both arms run the
same build, so every difference between them is run-to-run variation. This
run is the noise reference for decisions (section 4).

Because `fresh_base` replaces the stored base results, the self-comparison
also provides the stored base results that later decision runs reuse. Do not
set `fresh_base` in decision runs: it would replace the base results that all
decisions on that baseline share.

No decision run for a solver starts before its baseline is frozen.

### Harness changes

Changing only worker count or CPU placement does not require an additional
self-comparison or freeze. Both settings are part of the cache key, so stored
base results are reused only when they match.

The cache key does not cover every other aspect of how `bench.py` runs a
solve. Other harness changes that alter how solves run, the build recipe or
the SCIP log parser are therefore made only between features. Each is
followed by a new self-comparison with `fresh_base`, which also replaces the
stored base results, and a ledger row (`outcome=frozen`, the harness commit
in the note).

Record each run's execution profile: its `bench_commit`, worker count, CPU
placement and build recipe. Earlier pinned results and their noise
references remain valid; changing workers or placement does not move solver
baseline tags, rewrite prior decisions or require another self-comparison.
Already submitted runs keep their recorded settings.

The report calculator normally requires matching profiles. For the
user-approved comparison with the historical noise reference, explicitly use
`--historical-noise-reference`; it records both profiles and their differences.
Only worker count, CPU placement and the explicitly reviewed recipe
difference may differ. The historical noise is contextual evidence, not an
estimate of current-profile variation or proof of current base-result
identity. Solver baseline, instance set, time, options, host, memory and
shift checks remain mandatory. This does not exempt other substantive build,
execution or parser changes from the self-comparison rule above.

Audits of older artifacts read the harness Git object named by the measured
`bench_commit`, not whichever `bench.py` is currently checked out. Raw CPU
identifiers can be null in the automatic epoch; historical pinned audits
remain applicable to their original records.

For this campaign, the user requested two supplementary baseline controls
per solver, four workflows in total, after the aggregate-row stage and after
the constrained-counts stage. Each compares the frozen baseline with itself
on `full` at 60 seconds, using 24 workers, automatic placement, empty options
and no `fresh_base`. The matching cached BASE stays fixed; each control CAND
is a fresh later observation. Existing jobs finish before each pair, and
further feature submissions resume after its data and profiles are audited.
These temporal controls do not replace noise references, add freeze or
feature-decision events, or automatically rescore earlier outcomes. Record
source IDs, actual windows, intervening features and workload mix in the
baseline methodology and measurement registry, preserving all adverse data.

### Current status

| Solver | `baseline` commit | Status | Self-comparison |
| --- | --- | --- | --- |
| SCIP | `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` | frozen | run 40077599340 (`full`, 60 s) |
| discopt | `8740242d1688072bd9b444cc106a5b2370ccad86` | frozen | run 40441271447 (`full`, 60 s) |

These self-comparisons used 48 workers pinned one per physical core and remain
the noise references for their frozen baselines.

## 3. Feature lifecycle

One feature is one pull request in one solver repository. Grouping related
features in a topic chapter (section 6) does not combine their pull requests,
checks, decision runs or decisions.

1. **Explore** in minlp-notes.
2. **Implement** cleanly on a branch `feat/<name>` created from the
   `baseline` tag. The code is written and reviewed from scratch, not copied
   from prototypes. The new behaviour sits behind a switch whose default on
   the branch is off: a SCIP parameter, or a discopt environment variable
   (`DISCOPT_*`). The harness passes discopt options only as environment
   variables, so a Python option (for example a `SolverTuning` field) may
   expose the switch as well, but the decision run uses the environment
   variable. With the switch off, the feature code does nothing beyond
   reading its switch, and the off-check below gives results identical to
   the baseline.
3. **Check locally.** Agents have no server access, so these checks are their
   feedback:
   - unit or regression tests for the new code, committed in the pull
     request;
   - a few target instances showing that the feature activates and that the
     answers are correct, run with the exact `cand_opts` string planned for
     the decision run, so that a misspelled option shows up as a feature that
     does not activate;
   - the off-check: build the baseline and the branch locally and solve a
     handful of instances with both, the feature off, in a setting where the
     result does not depend on timing:
     - SCIP: single-threaded as the harness runs it (`lp/threads = 1`,
       `parallel/maxnthreads = 1`), with a node limit (`limits/nodes`) and a
       time limit that does not bind;
     - discopt: deterministic mode (`deterministic=True` in `Model.solve`, or
       `DISCOPT_DETERMINISTIC=1`), `DISCOPT_MILP_CONCURRENT_CROSS=0` as the
       harness sets it, a node limit (`max_nodes`) and a time limit that does
       not bind. A node limit alone is not enough, because discopt carves
       wall-clock sub-budgets inside a node. Deterministic mode removes most
       of them, but some timing dependence remains (the docstring of
       `SolverTuning.deterministic` lists what it does not cover), so a solve
       reproduces only if no time budget binds.

     Status, objective, bound and node count must be identical (for SCIP also
     the LP iterations). An instance that does not reproduce between two
     solves of the same build is not usable for the off-check.

   Record the commands and outcomes in the pull request description. Local
   runs support no timing claims.
4. **Review.** Two independent reviewers review the pull request before any
   server run; one of them is GPT gpt-6.1-sol.
5. **Declare the affected subset** in the pull request description before
   the decision run: the instances the feature is expected to change, defined
   by structure (for example families or constraint types), not by which
   instances improved.
6. **Decision run.** One run of the Benchmark workflow:

   | Input | Value |
   | --- | --- |
   | `solver` | `scip` or `discopt` |
   | `candidate` | `feat/<name>` |
   | `base` | `baseline` |
   | `set` | `full` |
   | `time_limit` | `60` |
   | `cand_opts` | the setting that switches the feature on |
   | everything else | default (no `base_opts`, no `fresh_base`, 24 workers, `cpus` blank for automatic placement) |

   Stored base results are reused only if the base commit, build recipe, base
   options, instance list, time limit, workers, CPU placement, memory limit
   and host match (and, for SCIP, the version of the log parser), so the defaults above
   matter. With reuse, only the candidate is solved. Earlier runs with 48
   pinned workers took roughly 20–25 minutes for SCIP and 25–30 minutes for
   discopt; worker count, CPU placement and competing server load can change
   these times.

   The topic chapter reports two views of this solver's run, both from its
   `instances.csv` (section 6):
   - `full` shows side effects: new wrong results, and losses or overhead on
     instances the feature should not change. A feature that targets few
     instances cannot show an improvement here.
   - The declared affected subset shows the effect: a table with every
     affected instance (class, time, final gap and nodes of both arms), and
     totals and shifted geometric means only when the subset is large enough
     for them to mean something.

   The chapter or its linked supporting sections list every run used, its
   role, and superseded runs with the reason; their data are retained.
7. **Copy the run data** into the report right away (section 6), because
   artifacts expire.
8. **Decide** (section 4), **document** (section 6), and **merge or close**
   (section 5).

### Investigation and revision

Investigate missing expected speedups and regressions against the method's
expected effect, implementation and activation evidence. Fix concrete bugs
and make substantial improvements supported by a diagnosis; do not force a
gain through speculative variants. If the cause remains unknown, state what
was checked and what is unresolved.

After a source revision, renew the two independent reviews and the applicable
local tests, exact-options activation checks and off-checks above. Repeat the
decision run when the revision affects the code on which decision evidence
depends. Preserve earlier runs, data and decisions in the report's supporting
sections (section 6).

### Changes without a switch

Some changes are meant to leave the search unchanged and only make it
faster: refactors, data structures, caching. When a switch is impossible for
such a change, it gets no switch. The off-check then compares the baseline
with the branch as is and must give identical results. The decision run uses
no options and is judged like any feature: the correctness gate, and classes
and times compared with the self-comparison. Objectives of solves stopped at a
limit vary between identical runs, so identical objectives are not required on
the server. The outcome is merged (ledger outcome `on`, note "no switch") or
not merged.

## 4. Decision rules

The rules below are fixed before looking at the decision run. They give a
default outcome, not the decision. The decision is a judgement, explained in
the chapter whatever the rules give: why this outcome is right for this
feature, including anything the rules do not capture, such as gains or losses
concentrated in one family, an important instance lost, better bounds on
instances neither arm solves, memory use, or the cost of maintaining the
code. Such considerations can change the decision either way; when the
decision differs from the default outcome, the chapter says so and why.

### Reading the decision run

The results are read in this order.

1. **Correctness gate.** Every wrong result in either arm is investigated. A
   new wrong result is a wrong result of the candidate that the investigation
   attributes to the solver. Wrong results attributed to the MINLPLib
   reference or the check tolerance, as documented in
   [README.md](README.md#how-results-are-judged), are recorded in the chapter
   and do not block. A feature with new wrong results is not merged, not even
   switched off, until it is fixed; the fix needs a repeat run.
2. **Solved instances.** The net gain on `full`: instances finished only by
   the candidate minus instances finished only by the base. On the declared
   affected subset, instance by instance. An instance finished after 55 s in
   either arm is borderline: a flip there is noted, not counted as a clear
   gain or loss.
3. **Time.** The ratio of shifted geometric means, candidate over base, on
   `full` over all instances (unfinished solves counted at the time limit),
   and over the instances finished by both arms, which measures speed alone.
   The same ratios on the declared affected subset when it is large enough
   for them to mean something.
4. **Instances neither arm finishes.** The counts of better and worse
   incumbents and bounds, from the report's section on solves stopped at a
   limit.

The number of solved instances comes before time because the shifted
geometric mean undervalues newly solved instances (an unsolved instance
already counts as 60 s) and, with a 1 s shift, gives sub-second instances
much weight.

Shifted geometric means of a subset are computed from `instances.csv` the
same way `bench.py` computes them for the whole set: with a shift of 1 s,
taking each solve's time if its class is `solved` or `unverified` and the time
limit otherwise. (`instances.csv` rounds times to 0.01 s.)

**Losses.** Every instance lost, and every slowdown of more than 2× that costs
more than 5 s, is explained in the chapter. An unexplained loss blocks `on` and
is investigated.

### Default outcome

The default outcome is `on` when the correctness gate passes, every loss is
explained, and either

- the net gain in solved instances on `full` is positive and the ratio on
  `full` over all instances is at most 1.01, or
- the net gain is not negative and the ratio over all instances is at most
  0.98 on `full` or on the declared affected subset, while the ratio on `full`
  stays at most 1.01.

Otherwise a correct feature defaults to `off`.

Scale: in the self-comparisons, where both arms run the same build in one
run, no instance changed class and the ratios moved by at most 0.001. A
decision run reuses base results from an earlier run, and the variation
between runs has not been measured, so the thresholds are modest; they may
be revised for later decisions when it is known.

| Outcome | When | Code | Report |
| --- | --- | --- | --- |
| Merged, on by default (`on`) | correct, and the judgement finds a real improvement with every loss explained | merged into `main`; the default is flipped to on in the pull request before merging, so the merged code and setting are the ones measured | full chapter |
| Merged, off by default (`off`) | correct, but the judgement does not find it should be on | merged into `main` behind its switch | full chapter, including the instances it helps |
| Not merged (`not-merged`) | correct, but it helps nothing and only costs time, or it is large, invasive code for no benefit | branch kept and tagged `rejected/<name>`; pull request closed with a link to the chapter | full chapter as a negative result |
| Withdrawn (`withdrawn`) | the idea itself is wrong (for example, a derivation fails) | branch tagged `withdrawn/<name>`; pull request closed | no chapter; one ledger row with the reason |

An implementation bug is not a reason to withdraw: it is fixed and the
decision run is repeated. Not merging should be rare; merging off by default
is the normal outcome for a correct feature that does not win.

## 5. Branches and merging

- Feature branches start from `baseline`, so every comparison isolates one
  feature against the same reference and reuses the stored base results.
- Pull requests target `main`, the integration branch: `baseline` plus all
  merged features. Features merged off by default do not change the default
  behaviour of `main`.
- Conflicts are resolved at merge time. When a conflict is resolved, the
  affected local tests and the off-check are repeated on the merge result
  (with the feature off, it must reproduce `main` before the merge), and the
  resolution edits are reviewed. This needs no server run.
- At the end of the campaign, compare `baseline` with `main` on `full` at
  60 s, and once on `full` at 600 s with `fresh_base`, which takes several
  hours. These runs measure exactly the set of features merged on by default.

## 6. Report

The report is [report/main.tex](report/main.tex), with the compiled
`report/main.pdf` committed; [report/README.md](report/README.md) describes
how to build it. Organize it by mathematical topic, with shared theory and
separate evidence for each solver, rather than separate SCIP and discopt
chapters for the same topic. Every feature that is merged on, merged off or
not merged is covered in its topic chapter, written from
[report/features/TEMPLATE.tex](report/features/TEMPLATE.tex):

1. shared mathematical theory and the conditions under which it holds;
2. a plain explanation of what the method does, why it should speed up the
   solve, and which problem structures it targets;
3. solver-specific implementations and checks: pull requests, branches,
   commits, switches, local test commands and outcomes, exact-options
   activation checks and off-checks;
4. solver-specific results and decisions: the runs used for the current
   decision, baseline commits, settings, declared affected subsets, tables
   built from the copied data, default outcomes, judgments and limitations;
5. a joint discussion of the measured results and acceptance differences,
   including known causes, missing expected speedups, regressions and
   unresolved causes;
6. supporting sections or appendices preserving all used and superseded
   run provenance and data links, the reasons for revisions and supersession,
   and the append-only decision history.

Share only theory that applies to the implementations being discussed.
State solver-specific mathematical variants, numerical contracts and
ownership assumptions explicitly. When variants have different assumptions or
algorithms, give their derivations separately within the topic. Compare the
solvers' results without adding isolated gains or claiming combined
performance without integration evidence (section 5).

When a method is revised, make the main exposition self-contained around the
final method, its evidence and current decision. Keep the development history
and obsolete versions in linked supporting sections or appendices, with enough
detail to trace every measurement and earlier decision. They must remain
available without dominating the explanation of the final method.

When work is removed from scope, preserve its source, measurements and
decision history in the separate archival document, with links from the
scope record and ledger. Keep earlier ledger events unchanged and append the
scope decision. A pull request closed as not planned because its method is
outside scope is recorded as `not-merged`, with the scope reason stated
explicitly. This does not withdraw a sound derivation or reinterpret an
earlier performance decision. Report closure as completed only after remote
verification.

### Run data

After each decision run (and each baseline run), download the artifact with
`gh run download <run-id> -R sergey-gusev94/minlp-bench` and copy
`summary.json`, `instances.csv`, `report.md` and `run.json` into
`report/data/<name>/<run-id>/` right away, because GitHub deletes artifacts
after their retention period. `results.jsonl` stays in the artifact and on the
server.

The artifact does not contain the solvers' output, so it does not show where
a feature activated. If a chapter needs that evidence, the user extracts it
from the solver output on the server, under
`~/minlp-bench-data/runs/<run-id>-<solver>-<set>/work/`, and it is stored as
`activated.txt` (one instance per line) next to the copied data, with a note
in the chapter on how it was obtained.

### Ledger

[report/decisions.csv](report/decisions.csv) has one row per decision or
baseline event. It starts with the baselines in place when this protocol was
adopted; their earlier history is in [README.md](README.md) and the git log.
Append a new row when a decision changes; retain earlier events and their
order. Current summaries use the latest decision for each (`solver`, `name`)
pair within the active document scope. Archived work retains its earlier
performance decision separately from its later scope disposition and is not
counted as an active recommendation. Several solver or feature rows may
point to the same topic chapter.

A chapter-path migration may update the `chapter` references while all other
ledger fields and the row order remain unchanged, including earlier outcomes,
runs, commits and baseline commits. Preserve an immutable pre-migration ledger
snapshot and a receipt mapping old chapter paths to new ones. Legacy chapter
files need not remain solely to preserve their old paths.

| Column | Contents |
| --- | --- |
| `date` | date of the decision or event (YYYY-MM-DD) |
| `solver` | `scip` or `discopt` |
| `kind` | `feature` or `baseline` |
| `name` | feature name (`<name>` of `feat/<name>`), or `<solver>-baseline` |
| `pr` | pull request URL; empty for baseline rows |
| `commit` | feature: the measured commit; `moved`: the new baseline commit; `frozen`: the frozen baseline commit |
| `baseline` | feature: the baseline commit it was measured on; `moved`: the previous baseline commit; `frozen`: empty |
| `runs` | run IDs, space separated, in chronological order |
| `outcome` | `on`, `off`, `not-merged`, `withdrawn` (features); `moved`, `frozen` (baselines) |
| `chapter` | topic chapter file, relative to `report/`; may be shared by several solver or feature rows; empty for withdrawn features |
| `note` | reason or remark |

### Limitations stated in the report

- `dev` and `full` have both been seen during development, so there is no
  held-out set.
- Each arm is solved once per run.
- With reuse, the base was measured in an earlier run, not side by side with
  the candidate. The self-comparison measures variation between arms solved
  side by side in one run, not between runs.
- Interactions between features are measured only by the final comparison of
  `baseline` with `main`, and only for features merged on by default.
  Features merged off by default are tested only alone against the baseline;
  their combinations are untested.
