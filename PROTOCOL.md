# Development protocol

This document gives the rules for developing solver improvements for SCIP and
discopt, measuring them against a frozen baseline, deciding on them and
reporting them. [README.md](README.md) describes the harness and the current
baselines. [report/decisions.csv](report/decisions.csv) records decisions.
This document holds rules only, never current status.

The goal is to solve more problems in less time. The main report covers
mathematical developments that serve this goal: proved bounds, valid
inequalities, optimum-preserving reductions and exact reformulations, each
evaluated in the solvers. Incumbent-only heuristics, backend integration and
engineering work are out of scope for the main report. An untrusted proposal is
acceptable only when a complete independent check establishes its mathematical
claim; interrupted or rejected checks must leave the ordinary solver valid.

A feature that accepts or excludes points by testing rows must agree with the solver's
feasibility tolerance. A row test has three outcomes: satisfied exactly, the point may be
accepted; violated by more than the tolerance, the point may be excluded; anything in
between, the whole attempt refuses and changes nothing. Exact tests on stored decimal data
otherwise exclude points the solver accepts.

## 1. Where things live

| Place | Contents |
| --- | --- |
| minlp-bench (this repository) | the harness, this protocol, the report and the decisions ledger |
| minlp-notes | scratch area: exploration, theory drafts, prototypes, ideas. Nothing from it counts until it is re-derived or re-measured here. |
| scip-dev, discopt-dev | solver forks: feature branches, pull requests, the solvers' own tests |

GitHub Actions are disabled in the solver repositories, so their tests run
locally. [AGENTS.md](AGENTS.md) has the working rules for agents: workspace,
disk and Git habits.

## 2. Fixed execution profile

These settings do not change:

- One self-hosted runner, so one job at a time.
- **24 workers per job**, automatic CPU placement, single-threaded solves. SCIP
  has a 16000 MB memory limit per solve.
- **Side-by-side runs:** every run solves both arms, base and candidate,
  interleaved in the same job. Base results are never reused from an earlier
  run, because drift between runs is larger than the effects we measure.

Planned runs go into the queue file and the dispatcher submits them one at a
time ([tools/README.md](tools/README.md)). This matters because GitHub cancels
a job that waits more than 24 hours for the runner. GitHub `concurrency` groups
must not be used as a queue, since they drop waiting jobs. Queue a run as soon
as it qualifies: no report, review of results or other topic comes between
"passed its local checks and diff review" and "queued". A failed artifact upload
after successful solves is recovered through an artifact-only path; the benchmark
is not rerun for it.

## 3. Baselines

Each solver repository has two tags. `official` is a pinned upstream commit.
`baseline` is `official` plus one commit per fix, the reference every feature is
measured against. `main` is `baseline` plus the merged ON features. The current
commits are in the table in [README.md](README.md).

A baseline is **frozen** by a ledger row (`kind=baseline`, `outcome=frozen`) that
names its 60 s self-comparison. No decision run for a solver starts before its
baseline is frozen. After a tag moves, clones need `git fetch --tags --force`, and
a branch's base is checked to contain `baseline` before queueing.

### When a baseline moves

Only for:

1. a wrong answer on the benchmark set (every wrong result in either arm of any
   run is investigated, and a wrong result of the base is a trigger), or
2. a bug in a code path a feature needs.

Other fixes, such as bugs seen only on constructed models or robustness
fixes that change no result, are collected and applied together at the next
move. Performance-only upstream bugs do not justify a move. Tracking upstream is
not a reason to move; a planned move to a new upstream commit needs a stated
reason.

### How a baseline moves

1. Prepare the new `baseline`: one commit per fix, each with a regression test.
   Reviews as in section 7.
2. Run `full` at 60 s with the old baseline as base and the new one as candidate,
   unless step 4 reruns everything anyway.
3. Tag the old state `epoch<N>/official` and `epoch<N>/baseline`, move the tags and
   set `main` to the new `baseline`. Run the 60 s self-comparison and add the `moved`
   and `frozen` ledger rows. Queue the 600 s self-comparison next.
4. Decide what to rerun:

   | Old-to-new comparison | Rerun |
   | --- | --- |
   | nothing changed | nothing; decisions carry over with a ledger note |
   | some results changed | features whose A or activation overlaps the changed instances, or that directly call a changed function |
   | widespread changes (over 5% of `full`, or the SGM outside the band), or a new upstream commit | all features worth keeping (ON features and those flagged inconclusive), as one batch, ON features first |

   A result **changed** if its class differs, or (SCIP) nodes or LP iterations differ
   on instances both arms finish, or the dual gap moved materially. Times alone do
   not count.

   A rerun is mechanical: rebase onto the new baseline, the feature's own tests, queue.
   New reviews are needed only when the rebase had conflicts. OFF features are not
   ported.
5. Re-merge the features that stay ON under section 6.

### Self-comparison

Every baseline gets two self-comparisons, with `base` and `candidate` both
`baseline`:

- `full` at 60 s: freezes the baseline and is the noise reference for 60 s runs.
- `full` at 600 s: the noise reference for 600 s runs, and the headroom reference
  that shows which instances are solvable within 600 s. Until it finishes, the 60 s
  data serve for headroom and the 600 s trigger uses only the 60 s signals.

`tools/noise.py` computes `report/noise/<solver>.json` from them (section 5). Single
self-comparisons are provisional estimates; add control runs if a decision hinges on
the noise level.

### Harness changes

A change to how solves run, to the build recipe or to the parsers that produce
measured values is made between features and is followed by a new 60 s
self-comparison. Changes that only touch reporting, the report or documentation
need no new run.

### Upstream bug reports

Every solver bug found during the work (wrong answer, crash, hang) is reported to
the upstream project, whether or not it affects the benchmark.

- Before reporting, reproduce it on current upstream `main` and search existing
  issues. One bug per issue.
- A report contains a minimal reproducer (a small model or a public MINLPLib
  instance, and the exact command), the expected and actual results, the upstream
  commit and platform, and optionally the likely cause and a suggested fix.
- Reports are neutral. They do not mention this repository, the solver forks,
  branches, pull requests, run IDs, feature names, internal paths or this
  campaign.
- Posting needs the user's approval, which can be given in advance. A patch is
  offered upstream only if it is small, and only with the user's approval.
- The issue link is recorded next to the fix in [README.md](README.md) and in the
  report's baseline section.

## 4. Topic and feature lifecycle

A **topic** is one mathematical idea. A **feature** is its implementation in one
solver: one branch, one pull request. Each topic is independent. Theory, code and
write-up of a topic never wait for another topic, for the report build or for a
baseline; only decision runs need a frozen baseline.

```
headroom screen → theory → (SCIP ∥ discopt implementation) → local checks
→ 60 s screen (+ 600 s on A if triggered) → decision → chapter → merge or close
```

1. **Headroom screen.** How many slow or unsolved baseline instances have this
   structure, from the best reference available? What is the time ceiling? Prefer
   ideas aimed at where the baseline actually loses time, and drop an idea whose
   ceiling cannot matter. Don't wait for a reference that isn't ready; use what
   exists.
2. **Theory.** Write the final mathematics in `report/topics/<topic>/method.tex`,
   with assumptions and the numerical contract. Reviews as in section 7.
3. **Implementation.** Branch `feat/<name>` from the `baseline` tag. Code is written
   cleanly, not copied from prototypes. The behaviour
   sits behind a switch, default off: a SCIP parameter, or a discopt environment
   variable `DISCOPT_*`. With the switch off, the code does nothing beyond reading
   the switch. The feature reports its activity: as a named SCIP plugin, whose
   statistics the harness reads, or with marker lines. Each is a line of its own in the
   solver's output, exactly in this form, with `<name>` free of spaces and `<float>` a
   non-negative number: `[feature] name=<name> applicable=<0|1> acted=<0|1> seconds=<float>`.
4. **Declare, in the pull request, before any run:**
   - the class (section 5) and the gate;
   - the affected set A, defined by structure, merged into minlp-bench as
     `sets/affected/<solver>-<name>.txt` before queueing;
   - the exact `cand_opts`.

   An empty A gives `off` with no run. If the feature acts on no A instance, fix the
   gate or A before deciding. A changes only for a structural reason, in a commit,
   followed by a new run. Do not merge `main` into a feature branch before its
   decision run.
5. **Local checks.**
   - Unit and regression tests, committed.
   - A few instances showing the feature activates and the answers are correct,
     with the exact `cand_opts`.
   - Off-check: baseline and branch with the feature off must reproduce status,
     objective, bound and nodes (and LP iterations for SCIP) in a timing-independent
     setting. SCIP: single-threaded with a node limit and a non-binding time limit.
     discopt: `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, a node limit
     and a non-binding time limit. An instance that doesn't reproduce between two solves
     of the same build is not usable.
   - Local runs support no timing claims.
6. **Review** of the diff (section 7).
7. **Decision runs** (section 5), then **decide** (section 5), **write the
   chapter** (section 8) and **merge or close** (section 6).

Fix concrete bugs and repeat the run; do not force a gain through speculative
variants. Changes meant to leave the search unchanged (refactors, data structures) with no
possible switch follow the same steps. The off-check compares the branch as is, and
the run uses no options; they are class B, and SCIP must also keep nodes and LP
iterations identical.

## 5. Measuring and deciding

### Feature classes

| Class | What it is | Judged on |
| --- | --- | --- |
| **G** | a cheap exact gate, then an action | the affected set A. Outside A: identity and negligible gate time. |
| **C** | a costly gate or detection | the trade-off on all of `full`: gate time on every instance against gains on A. A work budget on the gate often turns C into G. |
| **B** | a broad action with no gate | all of `full` with noise-aware thresholds: A = `full`. |

### Runs

| Run | When |
| --- | --- |
| `full`, 60 s | every baseline (self-comparison) and every feature: a screen for correctness, errors, activation, identity and overhead |
| `full`, 600 s | once per baseline (self-comparison), right after freezing |
| A, 600 s | when the triage below triggers it |
| `main` vs `baseline`, `full`, 60 s | after every 5 ON merges; catches interactions |
| `baseline` vs `main`, `full`, 600 s | at the end of the campaign |

**No run has a time limit above 600 s without the user's approval.** When 600 s
data are inconclusive, the ledger note says `inconclusive-600s`, the chapter says
what a longer run might show, and the decision stands on the 600 s evidence.

Run a decision with `tools/dispatch.py add` using `set=full`, `time_limit=60`,
`feature`, `affected` and `cand_opts`. The run produces `report.md` with the A and
outside-A sections. Copy the data right away with `tools/collect.py`; artifacts
expire.

### Triage of the 60 s run on A

`tools/decide.py` classifies each A instance:

| Situation | Class | Action |
| --- | --- | --- |
| Solved in both arms, or a clear gain or loss | final | judged at 60 s |
| Finished after 11/12 of the limit in either arm | promising | counts toward the 600 s trigger |
| Both time out, feature acted, gap or dual bound improved materially | promising | counts toward the 600 s trigger |
| Both time out, feature acted, nothing improved | no-movement | no long run |
| Feature never acted | never-acted | belongs to the identity check |

Queue the 600 s run on all of A when at least 3 instances (or all of A, if smaller) are
promising, or when the feature acted on an A instance that times out at 60 s and the
baseline's 600 s reference solves it.

### Metrics

`tools/decide.py` computes these from `instances.csv`. They are computed per time
limit and never mixed. `full` at 60 s supplies correctness and outside-A evidence. On
A, an instance is judged at the longest limit it ran.

1. **Correctness.** Every wrong result in either arm is investigated; an unresolved
   flag blocks merging. Wrong results attributed to the MINLPLib reference (see
   [README.md](README.md#how-results-are-judged)) do not block. Both arms finishing with
   objectives that differ beyond tolerance counts as a wrong result until investigated.
   Errors are counted.
2. **Completions on A.** Clear gains and clear losses. Clear means finished within 11/12
   of the time limit (55 s at 60 s, 550 s at 600 s) and the instance is not on the flaky
   list. When activity is known, a gain counts only if the feature acted on the instance
   in the candidate; a loss counts either way.
3. **Speed on A.** SGM time ratio on instances both arms finish, with a shift of 1 s at
   60 s and 10 s at 600 s. Node and LP-iteration ratios support it, since they have no
   timing noise. For small A, the per-instance table and seconds saved say more than an
   SGM.
4. **Progress on A.** For instances neither arm finishes, the dual gap to the reference.
   A change is material when it is at least 10% of the base gap and at least 0.005. With
   a zero reference, a sign change or no reference, material means a dual-bound change of
   at least 0.005·max(1, |reference or base bound|). The dual side counts more than
   incumbents, which vary with luck.
5. **Primal-dual integral on all of A,** as an SGM ratio. It covers solved and unsolved
   instances in one number. Where a solver doesn't provide it, it is unknown.
6. **Outside A.** SCIP identity: on instances outside A, and A instances where the feature
   did not act, that both arms finish, nodes and LP iterations must be equal, except
   instances that already differ in the self-comparison. A difference means the gate leaks, which is a bug. Discopt identity is
   checked locally, since discopt has wall-clock sub-budgets; on the server, the SGM
   outside A within the band stands in for it. Gate overhead comes from the solver's
   statistics or marker lines.

**Noise.** `report/noise/<solver>.json` holds, per time limit: `s`, the standard deviation
of per-instance shifted log time ratios in self-comparisons; `r`, the rate of material
changes among both-timeout instances; the flaky list (instances whose class differs
between identical arms or that finish after 11/12 of the limit in one arm); and the
instances that are not reproducible between arms. For a subset S, the band is
**max(0.01, 2s/√|S|)**. A change inside the band means nothing.

**Empty or unavailable metrics.** A safety or harm condition on an empty or unavailable
metric passes, and the output says so. A benefit condition on one fails.

### Default rule

The default outcome is `on` when all of these hold.

- **Safe.**
  - No new wrong result and no new errors.
  - No clear loss outside A, in any class.
  - Class G: SCIP identity holds outside A (discopt: SGM outside A within the band), and
    gate overhead is negligible (at most 0.1 s on any instance and 0.1% of total solve
    time).
  - Class C and B: finished-by-both SGM outside A within the band. Class C's gate cost is
    part of this.
- **No harm where we finish.**
  - Class G and C: no clear loss on A. Class B: clear losses at most a third of clear
    gains.
  - SGM on finished-by-both A instances at most 1 + band.
  - No slowdown over 2× that costs more than 1/12 of the limit, unless explained in the
    chapter.
- **A benefit**, any one of:
  - at least one clear gain on A (class B: net clear gains of at least 3);
  - SGM on finished-by-both A instances at most min(0.95, 1 − band);
  - at least 3 materially better unfinished A instances, more than the noise allows
    (⌈r·|U|⌉, with U the unfinished A instances), and a primal-dual integral ratio at most
    0.95 when known.
- **No hidden harm.** On every benefit route: materially worse unfinished A instances at
  most max(better/3, ⌈r·|U|⌉), and a primal-dual integral ratio at most 1 + band when known.

Otherwise a correct feature defaults to `off`. A new wrong result attributed to the feature
gives `fail-correctness`: it is not merged until fixed, and the fix needs a new run.

The rule gives a default, not the decision. The decision is a short written judgement in
the chapter, which can differ for reasons the rule does not capture (how general the
structure is, maintenance cost, an important instance). When it differs from the default,
the chapter says why.

A feature that helps a few instances and harms nothing is ON.

### Outcomes

| Outcome | When | Code | Report |
| --- | --- | --- | --- |
| `on` | decided on | merged into `main` with the default flipped to on | chapter |
| `off` | correct, no benefit shown | not merged; branch tagged `off/<name>`, PR closed with a link to the chapter | chapter |
| `withdrawn` | the idea itself is wrong | branch tagged `withdrawn/<name>`, PR closed | one ledger row with the reason |
| `fail-correctness` | a new wrong result attributed to the feature | not merged until fixed; the fix needs a new run | one ledger row until fixed |

Older ledger rows may also say `not-merged`.

An implementation bug is fixed and the run repeated; it is not a reason to withdraw.

## 6. Merging

- Feature branches start from `baseline`, and runs compare against `baseline`. PRs
  target `main`.
- Update a branch by merging `main` into it, not by rebasing, so the measured commit
  stays in history. Merge PRs with a merge commit, never squash.
- Flip the default to on in a separate commit before merging.
- **Equivalence check** before merging: on a sample of A (up to 5 instances), `main` plus
  this feature with earlier ON features switched off must reproduce the measured
  candidate (status, objective, bound, nodes, and LP iterations for SCIP) in the
  timing-independent setting of section 4. Interactions with earlier features are
  measured by the periodic `main` comparison.
- **Conflicts.**
  - None: merge after the solver's tests pass on the merge result.
  - Mechanical (for example, adjacent lines in a plugin list): resolve, run the
    tests and the equivalence check, one reviewer checks the resolution.
  - Semantic (the resolution needs a design choice, or the equivalence check
    fails): stop and ask the user. The usual answer is to adapt the later feature on
    `main` and repeat its decision run with `main` as base.
- Agents merge on their own when the default rule gives `on`, the judgement agrees,
  and there is no conflict or only a mechanical one. They ask the user when the
  judgement overrides the default in favour of `on`, on a semantic conflict, or when
  the periodic `main` comparison shows a regression.

## 7. Reviews

Reviews are proportional and independent.

- **Important work** (harness, protocol, baselines, solver fixes, feature code and ports,
  report mathematics) gets one Opus review and one GPT gpt-6.1-sol review.
- A **mechanical merge resolution** gets one review.
- A reviewer sees the diff and what it affects. There are no whole-report reviews and no
  review of results before a decision: `tools/decide.py` computes the numbers and the
  author writes the judgement.
- Cleanups and mechanical reruns need no review.

## 8. Report

The report is [report/main.tex](report/main.tex); `make report` in `report/` generates
the tables and builds `report/build/main.pdf`, which is not committed. It shows the
current state:

1. a summary table per solver;
2. methods: the harness, this rule and the measured noise;
3. one short section per baseline;
4. one chapter per measured topic;
5. a run index appendix, the only place with commit IDs.

Unmeasured theory is in the separate roadmap document, [report/roadmap.tex](report/roadmap.tex).

Each topic lives in `report/topics/<topic>/` and has the same structure:

1. **What the method does and why it should help.**
2. **Mathematics:** the final version, with assumptions and the numerical contract.
3. **Per solver:** PR, switch, class and gate, with the generated results table and
   affected-instance table.
4. **Decision:** the default outcome, the decision and the reasons, including possible
   reasons when there was no gain.
5. **History:** a generated table, one row per earlier run.

Chapters are rewritten to their final state and never appended to. History goes in
the ledger and the generated history table, not in prose. Tables are generated, never
typed. Prose has no hashes, receipts or process narrative.

### Run data

For each decision or baseline run, `tools/collect.py <run-id> <solver>-<name>` copies
`summary.json`, `instances.csv`, `run.json` and `report.md` into
`report/data/<solver>-<name>/<run-id>/`. Nothing else goes under `report/data/`;
`tools/check_repo.py`, run locally before every PR, checks this and a 5 MB limit per file. `results.jsonl` stays in
the artifact and on the server. Solver output stays on the server under
`~/minlp-bench-data/runs/<run-id>-<solver>-<set>/work/`.

### Ledger

[report/decisions.csv](report/decisions.csv) has one row per decision or baseline event.
Rows are appended, never edited. A later row for the same feature replaces the earlier
decision.

| Column | Contents |
| --- | --- |
| `date` | date of the decision or event (YYYY-MM-DD) |
| `solver` | `scip` or `discopt` |
| `kind` | `feature` or `baseline` |
| `name` | feature name, or `<solver>-baseline` |
| `pr` | pull request URL; empty for baseline rows |
| `commit` | feature: the measured commit; `moved`, `frozen`: the new baseline commit |
| `baseline` | feature: the baseline commit it was measured on; `moved`: the previous baseline commit; `frozen`: empty |
| `runs` | run IDs, space separated, in chronological order |
| `outcome` | `on`, `off`, `not-merged`, `withdrawn`, `fail-correctness` (features); `moved`, `frozen` (baselines) |
| `chapter` | chapter folder, relative to `report/`; empty for withdrawn features |
| `note` | one plain sentence: the reason, the default if it differs, `inconclusive-600s` if flagged |

### Limitations stated in the report

- `full` has been seen during development, so there is no held-out set.
- Each arm is solved once per run; replicates are made only for close calls.
- Interactions between features are measured only by the periodic and final
  comparisons of `main` with `baseline`.
- Other users' jobs can run on the server and affect wall-clock times of both arms.
