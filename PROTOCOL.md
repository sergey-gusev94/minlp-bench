# Development protocol

This document describes how solver improvements (features) for SCIP and
discopt are developed, measured against a frozen baseline, decided on and
reported. The harness itself is described in [README.md](README.md); this
document refers to it rather than repeating it.

The main report covers mathematical developments intended to make the
solvers faster: proved optima or bounds, valid inequalities,
optimum-preserving reductions and exact reformulations, followed by solver
evaluation of those mathematical methods. State each method's
assumptions and solver-specific numerical contract. Do not present uncertain
theory as an established result.

Incumbent-only heuristic search and repair, backend integration, unused-work
removal and implementation-specific work-refusal optimizations are outside
the main scope. Preserve their existing arguments, implementations and
measurements in [heuristics.tex](report/heuristics.tex) or
[engineering.tex](report/engineering.tex), as applicable. They do not count
as active developments in the main report. The explicit engineering scope
decision is [data/engineering-scope/scope-decision.json](report/data/engineering-scope/scope-decision.json).
Its three scope exclusions preserve the original ON/OFF performance events
and append separate not-merged ledger events. Publish the archive before
closing the corresponding PRs as not planned; retain the source branches.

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
reference every feature is measured against. The user decides when a
baseline moves and when it is frozen. A baseline is frozen by a ledger row
with `outcome=frozen` that names its completed, reviewed self-comparison.

### When the baseline moves

A frozen baseline moves to correct a wrong-answer bug or a bug in a code
path that a feature or its full experiment can reach. Before future SCIP
comparisons, include reviewed fixes for known experiment-affecting solver
defects. A feature's own admission guard does not prove that shared reader,
expression, presolve, LP or fallback paths avoid a defect. Review these paths
rather than deferring a relevant fix on that assumption.

Fixes are reported upstream. Performance-only upstream bugs, such as
time-limit overruns that both arms share, do not alone justify a move.
Distinguish repaired source defects from unresolved numerical symptoms and
unsupported capabilities. State remaining limitations; do not claim that a
finite review proves the solver globally bug-free.

### How the baseline moves

1. Preserve the old annotated tag object, baseline commit, feature heads,
   review receipts, run artifacts and decisions. Review the exact combined
   correction and its regression evidence before naming a candidate for a
   baseline comparison. Two independent whole-source reviewers, including
   GPT gpt-6.1-sol, must approve the production and test changes. Bind local
   qualification and relevant build configurations to that exact source.
2. Audit the full instance set and all relevant feature PRs for the complete
   fix set. Separate static semantic exposure, execution of changed code and
   measured performance. Record a source-bound impact and action matrix,
   including uncertainties and any justified exemption. A feature need not
   edit the fixed file to be affected by shared-core behavior. No literal
   touched-file test substitutes for this review.
3. Run `full` at 60 s with the explicit old baseline commit as base and the
   exact qualified corrected source as candidate. Use the recorded execution
   profile and empty options. Reuse a matching old base if available; do not
   use `fresh_base` for this old-to-fixed comparison. Review all results,
   correctness flags, losses, slowdowns and quality changes.
4. After that comparison is reviewed and the user authorizes the exact
   transition, move the annotated `baseline` tag. Add the actual `moved`
   ledger event, naming the old and new commits, reason and comparison run.
   Preserve the old tag object and evidence. Do not record a planned move as
   an accomplished event.
5. Run the new baseline's self-comparison as specified below. Once its
   artifacts, source, profile and outcomes are reviewed, add the `frozen`
   event naming that run and update the baseline tables in the harness and
   report. No future SCIP feature comparison starts before this source-bound
   freeze.
6. Rebase and requalify the feature branches required by the impact plan.
   Bind each new head, reviews, local checks, options and declared cohort
   before its new decision run. Keep rerun roots and artifacts in new
   baseline-epoch paths; never overwrite the old canonical judgment files.

The SCIP `baseline` tag now names allocation/ownership correction
`b4a481d944097755c652877421d4d40ba043f3fa` through annotated object
`94246651ae80fcfcb631fc4b68049caf3f1d30c7`. The new holding branch is
`baseline/corrected-20261031`; the older `baseline/corrected-20261028`
remains at AB5. Mandatory fresh self-comparison `41243606306` completed;
its two complete official DATA reviews passed, ROOT accepted its own BASE/noise/outcomes and real chronology, and the actual receipt, ledger, descriptor and independent pin record b4 frozen. Six exact qualified feature comparisons are queued; all remain unmeasured.
Solver `main` remains at `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` because
the user prohibits merges. No baseline or feature PR is merged, and a tag
update or isolated feature comparison establishes no integration result.

The six released SCIP feature PRs now target `baseline/corrected-20261031`, with exact prepared heads and feature-only diffs against b4. Other retained AB5 PRs preserve their old target. Continuing requalified PRs must use the matching source holding branch.
Verify the selected holding branch's remote head against the approved
source at every publication. Publishing a holding branch does not itself
move the baseline tag or approve a benchmark dispatch.

After the tag moves, every clone must run `git fetch --tags --force` before
branching or rebasing. Each PR description records its exact baseline and
candidate commits. Historical decisions remain evidence for their measured
source, not automatic recommendations for a corrected source. Rerun the
comparisons required by the approved impact plan and explain the new
judgments while preserving the earlier ledger events and adverse evidence.

### Self-comparison

Every new solver-source baseline needs one self-comparison: `base` and
`candidate` both `baseline`, `set=full`, `time_limit=60`, `fresh_base`.
Both arms actually run the same build. This run supplies the new source's
noise reference and cached BASE for later decisions. Review the actual
metadata and outcomes before freezing it. Do not set `fresh_base` in feature
decision runs, which reuse matching base results.

The old-to-fixed comparison and the new self-comparison have different
roles. Neither a historical-noise flag nor a worker/placement exemption can
bridge a different solver baseline SHA. New-source feature analyses name the
new source-bound self-comparison explicitly.

### Harness changes

Changing only worker count or CPU placement does not require an additional
self-comparison or freeze. Both settings are part of the cache key, so stored
base results are reused only when they match. This exception concerns the
execution profile, not a change of solver source.

The cache key does not cover every other aspect of how `bench.py` runs a
solve. Other harness changes that alter how solves run, the build recipe or
the SCIP log parser are therefore made only between features. Each is
followed by a new self-comparison with `fresh_base`, which also replaces the
stored base results, and a ledger row (`outcome=frozen`, the harness commit
in the note).

Record each run's `bench_commit`, worker count, CPU placement and build
recipe. Earlier pinned results and their noise references retain their
recorded roles; changing workers or placement does not rewrite them or move
solver tags. Already submitted runs keep their recorded settings.

The calculator normally requires matching profiles. For the user-approved
comparison with a historical noise reference on the same solver baseline,
explicitly use `--historical-noise-reference`; it records both profiles and
their differences. Only worker count, CPU placement and the explicitly
reviewed recipe difference may differ. Historical noise is context, not a
current-profile variability estimate or proof of current base identity.
Solver baseline, instance set, time, options, host, memory and shift checks
remain mandatory. This does not exempt other substantive build, execution or
parser changes from the self-comparison rule above.

Audits of older artifacts read the harness Git object named by the measured
`bench_commit`, not whichever `bench.py` is currently checked out. Raw CPU
identifiers can be null in the automatic epoch; historical pinned audits
remain applicable to their original records.

The user requested two supplementary baseline controls per solver, four
logical slots in total, separated by intervening developments. Each compares
its frozen baseline with itself on `full` at 60 s, using 24 workers,
automatic placement, empty options and no `fresh_base`. The cached BASE
stays fixed; each control CAND is a fresh later observation. Exact reviewed
authority may reschedule a slot per solver without adding a slot or
releasing another hold. Preserve the original plan and its separate
supersession or scheduling records.

SCIP controls must use the corrected baseline and its new self BASE origin.
That self-comparison executes two arms; two later control CANDs give four
fresh arms across three dedicated workflows. Repeated cached BASE copies
count once. Discopt's unchanged-source first normal BASE plus its two
control CANDs give three fresh observations. Record source IDs, actual
windows, intervening features and workload mix. Controls add context; they
do not replace noise references, add feature-decision events or
automatically rescore old outcomes. Retain all adverse evidence.

Queue all already-qualified independent work that can run under the approved
source and execution profile. Do not limit the queue to a small buffer or
wait for model availability, final performance judgment or report/PDF work.
Use qualified work from the unaffected solver during another solver's source
hold. Preserve and review data in parallel; required data reviews still
precede accepted or published decisions.

The four requested supplementary control slots are complete. Preserve their
actual execution boundaries and source/profile/BASE bindings in the
[execution and control records](report/baselines/execution-and-controls.tex).
Do not assume FIFO among queued jobs. The completed SCIP control-boundary
sequence creates no outstanding scheduling dependency or additional run.

Known correctness, source, profile or provenance issues hold affected work.
New-source comparison, tag move, fresh self-comparison and freeze gates
remain mandatory. Scheduling adds no experiment, control slot, source
approval, merge or default change.

A failed artifact upload after successful solves is an administrative
recovery problem, not another measurement or a solver failure. Recover the
original files through an approved artifact-only path. Do not rerun a whole
benchmark job merely to export its output: that could execute missing
solves or replace original metadata and cache provenance. Keep both the
measurement ID and the recovery-workflow ID with distinct roles.

### Current status

| Solver | Current `baseline` tag commit | Operational status | Self-comparison |
| --- | --- | --- | --- |
| SCIP | `b4a481d944097755c652877421d4d40ba043f3fa`, annotated object `94246651ae80fcfcb631fc4b68049caf3f1d30c7` | Frozen after two complete official DATA PASS receipts and ROOT source/profile/outcome/own-BASE/noise acceptance. Holding branch `baseline/corrected-20261031` points to b4. | Completed fresh [run `41243606306`](https://github.com/sergey-gusev94/minlp-bench/actions/runs/41243606306); [actual frozen receipt and release evidence](report/data/scip-b4-actual-freeze-20261031/README.md). |
| discopt | `8740242d1688072bd9b444cc106a5b2370ccad86` | Old baseline retained; new production feature comparisons remain held pending practical recovery of the correction. | Historical self `40441271447` remains source-bound evidence, not a correctness endorsement or release of the practical hold. |

The [published ROOT transition record](report/chapters/evidence/scip-b4-baseline-transition-20261031.tex)
and its [actual moved receipt](report/data/scip-baseline-transition-b4a481d9/actual-moved-receipt.json)
govern the current SCIP source. The move followed reviewed correction source
and accepted old-to-fixed comparison `41167673425`; it is not a speed result.
The mandatory new self completed. Its [complete evidence](report/data/scip-baseline-corrected-b4a481d9/README.md) retains the exact artifact, original ZIP/logs, own BASE, source-bound noise and adverse results. Two complete independent DATA reviews passed, ROOT accepted the recorded outcomes/limits, own BASE, descriptive noise and real self-after-move chronology, and the actual receipt/ledger/descriptor/pin now record the freeze. The prior preliminary PDF and changed bound inputs are preserved for both DATA reviews. The six exact requalified feature heads are published and queued; their new-source performance remains UNMEASURED. Queued identity is not DATA acceptance.

Dispatch uses `bench/measurement-25583189` at measured harness `255831890a6a446257916e8f9e2df039976a9456`, full/60s/16000MB/24 workers/automatic CPUs/shift 1, empty BASE options, exact candidate option and `fresh_base=false`. Report-only `main` merges do not change that execution pin or qualify new runtime files.
Solver `main` and runtime defaults remain unchanged. Six exact feature PR heads are now published against b4; all solver PRs remain unmerged.

Old AB5 self `40779254550`, its noise, raw DATA and controls `40817702688`
and `40876751066` remain preserved only for their old source and profile.
They cannot supply b4's BASE origin or noise reference. Their four inherited
wrong-class flags, seven errors per arm, five BASE versus six CAND kills,
`acopf_caseactivsg70k_qcqp` wall increase, 61 adverse paired-limit quality
cases, control losses, adverse quality and watchdog/startup risks retain their
original evidence and unknown causes. Local baseline LP errors/timeouts and
historical provenance gaps are not waived. No global correctness, causal
performance explanation or automatic rescore follows from DATA acceptance.

The [immutable prior status block](https://github.com/sergey-gusev94/minlp-bench/blob/0fd23af7dcd271a5c9aac4b4121fabed2994548d/PROTOCOL.md#L229-L295)
preserves every earlier detail, including its historical totals and no-rerun
statements. The [AB5 baseline history](report/baselines/frozen-references.tex),
[execution and controls](report/baselines/execution-and-controls.tex), and
[earlier failed sources](report/baselines/history/failed-820.tex) retain the
source/profile/BASE, timing, cache, failure and adverse-result boundaries.
The former naive host `run.finished` value is not relabeled UTC or promoted
to b4 provenance. Reused BASE artifacts still require exact source, profile,
origin and raw/CSV identity checks under the unchanged protocol.

All 23 continuing SCIP implementations require plan-specific new-source
qualification and measurements under the
[source-impact/action plan](report/data/more-corrected-preparations-20261031/transition-inputs.json)
before b4 performance advice. Six priority preparations are locally complete:
grid counts, Boolean low-reach, integer energy, binary aliases, integer
quadratic and reflection rescue. Their
[local preparation chapter](report/chapters/scip-corrected-feature-preparation-20261031.tex)
records bounded evidence and limits. The additional
[JC04 ordinary-build pilot](report/chapters/evidence/jc04-ordinary-build-context-20261031.tex)
fixes local build applicability; it remains unmeasured, with the old OFF
decision and all adverse evidence retained. Local SOURCE, runtime and
activation checks do not authorize benchmark dispatch or transfer historical
ON advice to b4. All prepared features remain default OFF. Their exact author leaves retain `dispatch=false` at the preparation checkpoint. ROOT's accepted self/freeze, publication and final revalidation are now recorded for the six queued heads; performance remains unmeasured.
New-source comparisons and reviewed DATA/outcome decisions remain required
for new-source performance advice.

The [current report inventory](report/chapters/development-status.tex) is the
canonical source for measured topics, implementation assessments and
source-specific ON/OFF counts. Historical accepted judgments remain bound to
their own source, baseline and settings. No count, measurement, recommendation,
DATA judgment or default changes in this operational prose correction. The
Discopt practical hold remains separate from SOURCE acceptance of its correction
modules and from Model activation. Isolated results do not qualify combined
features or authorize integration experiments. All existing protocol gates,
including prospective cohorts, local OFF checks, independent reviews and
baseline controls, continue to apply.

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
- The six newly published SCIP candidates target `baseline/corrected-20261031`; retained AB5 feature PRs still target `baseline/corrected-20261028`. Discopt
  feature PRs target `main`. Both repositories remain unmerged in this
  campaign, and ON advice does not flip branch defaults. Any later integration
  must use the tested corrected source and needs separate user authorization.
- Conflicts are resolved at merge time. When a conflict is resolved, the
  affected local tests and the off-check are repeated on the merge result
  (with the feature off, it must reproduce `main` before the merge), and the
  resolution edits are reviewed. This needs no server run.
- No combined-feature or `main` integration jobs are authorized in this
  no-merge campaign. If the user later authorizes integration, compare
  `baseline` with the resulting `main` on `full` at 60 s and at 600 s with
  `fresh_base`. Those runs would measure exactly the features merged on by
  default; separate feature results establish no additive or combined benefit.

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
