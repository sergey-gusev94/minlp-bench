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
otherwise exclude points the solver accepts. One exception: a feature that proves the optimum
may publish an objective bound m without a tolerance allowance. It needs a checked certificate
that every exactly feasible point has objective at least m, and a witness: a rational point that
satisfies the stored rows exactly, whose binary64 rounding (the point the solver stores) passes the
solver's own check of the original model, with value v such
that v - m is at most the solver's absolute objective-comparison epsilon (at most 1e-9), verified
in exact or outward-rounded arithmetic in the solver's own objective units, including the transport
of m. The result is reported as optimal within that precision. The epsilon is never enlarged to
make this work. The bound is published only together with the stored witness, after checking
that the solver will close on it; otherwise only a paid bound is published. It refuses if the
solver already holds an incumbent below m minus that epsilon.
Partial bounds and derived cuts still pay their allowance or refuse.
A feature may also rely on a premise that the baseline itself relies on in the same form, for
example the MILP dual bound of the pinned HiGHS version, if the topic chapter states the premise
and the version, the feature checks the version at run time and refuses on any other, and the
feature still pays its allowance for everything outside the premise.
An exact-optimum certificate may rest on such a premise as its only unchecked step, if the topic
chapter states the premise and the version, the feature checks the version at run time and
refuses on any other, every other step is exact, the gap the proof takes from the premise is at
most 1% of the largest gap at which the proof still holds (for an objective grid of step 1/q, at
most 1% of 1/q), and the feature publishes its paid result unchanged whenever the certificate
refuses.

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
measured against. `main` is `baseline` plus the merged features, `on` and `off`, and the
result-neutral fixes to base code that wait for the next move (section 6). The current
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

Other fixes, such as bugs seen only on constructed models, are collected and
applied together at the next move, even when they change benchmark results.
Until then a fix that changes no result may go to `main`; one that changes
results waits on its reviewed branch (section 6, *Fixing merged code*).
Performance-only upstream bugs do not justify a move. Tracking upstream is not a
reason to move; a planned move to a new upstream commit needs a stated
reason. Agents follow this rule and record the reason in the ledger note.

### Regressions against upstream

A baseline fix can break, as a side effect, something that `official` does correctly: it can give a
wrong answer, crash or hang, or lose a capability, such as a structure that `official` recognises
and the baseline no longer does. Such a regression is a bug in our code (section 7), even when no
benchmark instance shows it. Only a change that the fix's pull request states as its purpose, such
as the fix of an upstream bug, is intended; a side effect found later is a regression, not an
intended difference.

A wrong answer, crash or hang is fixed like any other bug in our code. A fix for a lost capability
keeps the original fix's regression tests passing and passes upstream's tests of the code it
touches. A screen of the whole benchmark set, for example of the presolved problems or of what the
handlers detect, finds the instances it touches. The fix is compared, in the timing-independent
setting of section 4, with the code it changes: `main` before the fix when it goes to `main`, the
baseline when it waits for the next move. Instances outside the touched set, used as controls,
must give identical results.

- A fix meant to change no result is accepted only if the touched instances give identical status,
  objective, bound and nodes, and LP iterations in SCIP, as in section 6.
- A fix that changes results is judged instance by instance. A time or memory stop is first run
  again in both arms with the same larger limit. Each result then falls in a class, from worst to
  best: a wrong answer, an error or a crash; a time or memory stop; a stop at the node limit;
  solved. The fix is rejected if its result is in one of the two worst classes while the base's
  is in a better one. Otherwise the result in the better class is better; two results in the
  worst class are equal, and two time or memory stops give no vote and are listed. Within a
  class, fewer nodes are better when both solve, and the better dual bound is better when both
  stop at the node limit, a missing bound being worse than any bound. A relative difference
  |a - b| / max(|a|, |b|) of less than 10% in nodes or of less than 1% in the bound counts as
  equal; two equal values, including two zeros, and two missing bounds are equal.
- The fix is accepted if no instance rejects it, it loses no instance that the base solves, and it
  is better on more touched instances than it is worse. It may be worse on single instances, as
  `official` itself can be.
  When the baseline moves, the test is repeated on the touched instances, with the move's other
  fixes in both arms; if the fix fails it, it is left out of the move and the regression is open
  again.

An accepted fix is handled as any fix to base code (section 6, *Fixing merged code*): it moves the
baseline only under the triggers above, and otherwise waits for the next move. Until a fix is
accepted, README.md lists the regression as open, below the baseline table, and the report's
baseline section states it and what it costs; neither calls it an intended difference. A lost
capability does not make results wrong, so no run waits for its fix; if a feature needs it, the
second trigger above moves the baseline.

### How a baseline moves

1. Prepare the new `baseline`: one commit per fix, each with a regression test.
   Reviews as in section 7.
2. Run `full` at 60 s with the old baseline as base and the new one as candidate,
   unless step 4 reruns everything anyway.
3. Tag the old state `epoch<N>/official` and `epoch<N>/baseline`, move the tags and
   set `main` to the new `baseline`. Run the 60 s self-comparison and add the `moved`
   and `frozen` ledger rows. Queue the 600 s self-comparison; the dispatcher runs it
   when nothing else is pending.
4. Decide what to rerun:

   | Old-to-new comparison | Rerun |
   | --- | --- |
   | nothing changed | nothing; decisions carry over with a ledger note |
   | some results changed | features whose A or activation overlaps the changed instances, or that directly call a changed function |
   | a new upstream commit | all features worth keeping (`on` and `off` features, and those whose note says `reconsider`), as one batch, `on` features first |

   Only what is definitely affected is rerun, however many results changed. A feature that
   is not rerun keeps its decision and its runs, and the report's summary table names the
   baseline it was measured on. After any rerun, a run of `main` against the new baseline
   checks the merged features together.

   A result **changed** if its class differs, or (SCIP) nodes or LP iterations differ
   on instances both arms finish, or the dual gap moved materially. Times alone do
   not count.

   A rerun is mechanical: rebase onto the new baseline, the feature's own tests, queue.
   New reviews are needed only when the rebase had conflicts. An `off` feature is ported
   only if its branch is merged; from then on a move handles it like any merged code.
   `not-merged` features are not ported, except that one with a `reconsider` note may be.
5. Re-merge the features that stay `on` or `off` under section 6.

### Self-comparison

Every baseline gets two self-comparisons, with `base` and `candidate` both
`baseline`:

- `full` at 60 s: freezes the baseline and is the noise reference for 60 s runs.
- `full` at 600 s: the noise reference for 600 s runs, and the headroom reference
  that shows which instances are solvable within 600 s. Until it finishes, the 60 s
  data serve for headroom and the 600 s trigger uses only the 60 s signals.

`tools/noise.py` computes `report/noise/<solver>.json` from them (section 5). Single
self-comparisons are provisional estimates; add control runs if a decision hinges on
the noise level. An instance wrong in both arms of a self-comparison goes on the file's
`known_wrong` list, and the report's baseline section explains it.

### Harness changes

A change to how solves run, to the build recipe or to the parsers that produce
measured values is made between features and is followed by a new 60 s
self-comparison. Changes that only touch reporting, the report or documentation
need no new run.

### Upstream bug reports

Every solver bug found during the work (wrong answer, crash, hang) is reported to
the upstream project, whether or not it affects the benchmark.

- Before reporting, reproduce it on the latest upstream release or `main` and search
  existing issues. One bug per issue.
- A report contains a minimal reproducer (a small model or a public MINLPLib
  instance, and the exact command), the expected and actual results, the upstream
  commit and platform, and optionally the likely cause and a suggested fix.
- Reports are neutral. They do not mention this repository, the solver forks,
  branches, pull requests, run IDs, feature names, internal paths or this
  campaign.
- Agents prepare each report as a draft, and the user approves each draft before it is
  posted. A patch is offered upstream only if it is small. If an upstream maintainer objects
  or asks for a change in how we report, stop and tell the user.
- The issue link is recorded next to the fix in [README.md](README.md) and in the
  report's baseline section.

## 4. Topic and feature lifecycle

A **topic** is one mathematical idea. A **feature** is its implementation in one
solver: one branch, one pull request. Each topic is independent. Theory, code and
write-up of a topic never wait for another topic, for the report build or for a
baseline; only decision runs need a frozen baseline.

```
headroom screen → theory → (SCIP ∥ discopt implementation) → local checks
→ 60 s screen → recommendation (+ investigation if it asks) → decision → chapter → merge or close
```

1. **Headroom screen.** How many slow or unsolved baseline instances have this
   structure, from the best reference available? What is the time ceiling? Prefer
   ideas aimed at where the baseline actually loses time, and drop an idea whose
   ceiling cannot matter. Don't wait for a reference that isn't ready; use what
   exists.
2. **Theory.** Write the final mathematics in `report/topics/<topic>/method.tex`,
   with assumptions and the numerical contract. Reviews as in section 7.

   **Both solvers.** A topic is implemented in both solvers when there is a justification
   for each: a measured benefit in either solver, or target instances that time out or are
   slow in that solver's baseline. It is left out of a solver only for a reason from data,
   recorded in the chapter:
   - The method was tried there and doesn't apply, for example because it finds nothing to
     act on.
   - That solver already solves the targets quickly.
   - Too little room for a benefit: a comparison on the targets shows that the method's
     result, as measured in the other solver, could change too few of this solver's own
     results at the same limit to meet any route of section 5, *A benefit*. For example, a
     bound reported at return cannot speed up targets this solver finishes, and on the
     targets it leaves unfinished it does not exceed this solver's own bound by the material
     threshold of section 5, *Metrics*. The comparison is an estimate.
   - A feature merged there already applies the method to the targets, and the chapter
     names that feature and its measured activity on them.

   If the data show that no reason holds, the topic is implemented in that solver too. If
   the available data cannot show whether a reason holds (for example, the other solver has
   no usable results on the targets), the chapter reports the reason as not established and
   names the measurement that would settle it. A topic left out of a solver is a case of
   section 5, *When the solvers differ*.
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

   An empty A gives `not-merged` with no run. If the feature acts on no A instance, fix the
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
   - Discopt: the full test suite with the feature's switch on (a run with it on shows
     what turning it on by default would break), in the test environment of section 6. No
     test may fail outside the baseline's saved list; rerun a new failure once to rule out
     timing, then fix it. SCIP: the feature's unit tests; SCIP's full suite isn't run,
     because the benchmark's `full` run and the periodic `main` comparison cover real solves.
   - All of these pass before a decision run is queued, because a server run costs far
     more than they do.
   - Local runs support no timing claims, except the frame-layout tests of section 5.
6. **Review** of the diff (section 7).
7. **Decision runs** (section 5), then **decide** (section 5), **write the
   chapter** (section 8) and **merge or tag** (section 6).

Fix concrete bugs and repeat the run; do not force a gain through speculative
variants. Section 5, *When the solvers differ*, says when a later fix is not a bug fix but
one of the topic's rounds. Changes meant to leave the search unchanged (refactors, data
structures) with no possible switch follow the same steps. The off-check compares the branch
as is, and the run uses no options; they are class B, and SCIP must also keep nodes and LP
iterations identical.

## 5. Measuring and deciding

### Feature classes

| Class | What it is | Judged on |
| --- | --- | --- |
| **G** | a cheap exact gate, then an action | the affected set A. Outside A: identity, and the gate's cost. |
| **C** | a costly gate or detection | the affected set A, and the trade-off on all of `full`: gate time on every instance against gains on A. A work budget on the gate often turns C into G. |
| **B** | a broad action with no gate | all of `full` with noise-aware thresholds: A = `full`. |

### Runs

| Run | When |
| --- | --- |
| `full`, 60 s | every baseline (self-comparison) and every feature: a screen for correctness, errors, activation, identity and overhead |
| `full`, 600 s | once per baseline (self-comparison), in idle time: the dispatcher submits it only when no other run is pending |
| Investigation steps, up to 600 s | when the next action asks for them |
| `main` vs `baseline`, `full`, 60 s | after every 5 `on` merges, and once per batch of fixes merged to `main`, to features or to base code (section 6); catches interactions |
| `baseline` vs `main`, `full`, 600 s | at the end of the campaign, after the gate below |

**Gate for the final 600 s comparisons.** They run only when no bug in our code is open
(section 7), apart from lost capabilities that section 3 leaves open, and the reviews section 7
requires are done. They run after the last change to
`main`. After a later change to `main` they run again, unless every later commit is a fix whose
equivalence check (section 6) found identical results; then the report names the commits they
measured and lists the later fixes.

**No run has a time limit above 600 s.** When 600 s data leave the question open, the
ledger note says `reconsider: <what could change it>`, the chapter says what a longer run
might show, and the decision stands on the 600 s evidence.

Run a decision with `tools/dispatch.py add` using `set=full`, `time_limit=60`,
`feature`, `affected` and `cand_opts`. The run produces `report.md` with the A and
outside-A sections. Copy the data right away with `tools/collect.py`; artifacts
expire.

### Instance classes in a 60 s run on A

`tools/decide.py` prints a class for each A instance, for the reader. The next action, not
the class, says what to run.

| Situation | Class |
| --- | --- |
| Solved in both arms, or a clear gain or loss | final |
| Finished after 11/12 of the limit in either arm | promising |
| Both time out, feature acted, gap or dual bound improved materially | promising |
| Both time out, feature acted, nothing improved | no-movement |
| Feature never acted | never-acted |

With `--reference`, it also lists the instances where the feature acted, that time out at
60 s and that the baseline's 600 s self-comparison solves.

### Metrics

`tools/decide.py` computes these from `instances.csv`. They are computed per time
limit and never mixed. `full` at 60 s supplies correctness and outside-A evidence. On
A, an instance is judged at the longest limit it ran.

1. **Correctness.** Every wrong result in either arm is investigated, except one in both arms
   on a `known_wrong` instance where the arms agree within tolerance on objective and bound
   (and any candidate primal `fail` is also a base primal `fail`),
   which belongs to the baseline and is only noted; an unresolved flag blocks merging. Wrong results attributed to the MINLPLib reference (see
   [README.md](README.md#how-results-are-judged)) do not block. Both arms finishing with
   objectives that differ beyond tolerance counts as a wrong result until investigated.
   When a run captures primal solutions, an external post-run check (`tools/nl_check.c` via
   `tools/check_solutions.py`, linked against AMPL's Solver Library `ampl-asl`) evaluates
   each returned point against the exact `.nl` file after all timed solves finish. Constraint
   residuals use the term scale `max(1, |rhs|, max_j |g_j x_j|)` (with unscaled and
   `max(1, |rhs|)` residuals also recorded). One tier ladder is applied to the raw vector and,
   when the raw point is within solver bound (1e-6 relative), integrality (1e-5) and SOS
   (1e-6) tolerances, also to the MINLPLib-polished vector, taking the better tier (`zero_fp`
   at exact binary64 zero unscaled; `minlplib` at the benchmark's 1e-8 unscaled bar; `solver`
   at the benchmark tolerance of 1e-6 term-scaled row/bound/SOS and 1e-5 integrality, equal to
   the scale of Discopt's verifier and looser than SCIP's default test on rows with
   cancellation; `marginal` up to 1e-4, or 1e-4 + 1e-6 on bounds; and `fail` above the
   marginal bar or on domain errors or objective mismatch). Optimal solves require two-sided
   objective agreement within `tol()`; unfinished solves fail optimistic claims (`obj_eval`
   worse than reported) and accept conservative epigraph slack (`obj_eval` strictly better
   than reported, as with SCIP's nonlinear-objective epigraph inequality), flagging it in the
   report and still rejecting any evaluated objective that contradicts the dual bound. A `fail` tier marks the solve
   `wrong`, including on unfinished solves that hold an incumbent; `marginal`, `missing`,
   `unsupported` and `check_error` checks, as well as raw failures rescued by admissible
   polishing and passing points with `max_cons_rel > 1e-4`, are reported for inspection
   without blocking automatically.
   Errors are counted.
2. **Clear gains and clear losses on A.** One rule at every time limit. A **clear gain**: the
   candidate finishes at least 2× faster than the base, (candidate time + 1 s) / (base time +
   1 s) ≤ 0.5, and saves at least 5 s. A base stopped by a limit counts at the limit, even when
   it stopped early, so finishing where the base did not is a clear gain when the candidate
   takes at most about half the limit. A base error or wrong result gives no gain. A **clear
   loss**: the base finishes within 11/12 of the limit (55 s at 60 s, 550 s at 600 s) and the
   candidate does not finish, or both finish and the candidate is at least 2× slower by the
   same ratio, losing at least 5 s. Instances on the flaky list count as neither. When
   activity is known, a gain counts only if the feature acted on the instance in the
   candidate; a loss counts either way, except a frame-layout loss (below). Speedups and
   slowdowns below 2× count only through the speed and harm conditions on the SGM. In the
   self-comparisons, single instances differ by at most 1.4× in SCIP; in Discopt, one instance
   in about 5,000 pairs differs by 1.98× with the same search, and none by 2×. Gains are counted by family as well as by instance; a family is the instance name up to the first digit, `_` or `-`. A
   gain's base time is a minimum when the base stopped at a limit, so report tables show it as
   one: the nominal limit if the base ran that long, otherwise its observed time, because some
   solves stop early, for example "≥ 60" or "≥ 39.73". They show the seconds saved on gains
   (that minimum less the candidate time) as "at least".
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
   checked locally, since discopt has wall-clock sub-budgets. Gate seconds come from the
   solver's statistics or marker lines.

**Noise.** `report/noise/<solver>.json` holds, per time limit: `s`, the standard deviation
of per-instance shifted log time ratios in self-comparisons; `r`, the rate of material
changes among both-timeout instances; the flaky list (instances whose class differs
between identical arms or that finish after 11/12 of the limit in one arm); the
instances that are not reproducible between arms; `known_wrong`, the instances wrong in
both arms of a self-comparison; and `fairness`, per self-comparison, the numbers of the fairness check
below. For a subset S, the band is **max(0.01, 2s/√|S|)**. A change inside the band means nothing.

**Empty or unavailable metrics.** A safety or harm condition on an empty or unavailable
metric passes, and the output says so. A benefit condition on one fails.

### Run fairness

Load from other jobs can slow one arm more than the other, so every run is checked. On the
**identical-search** instances, which both arms finish with equal nodes, equal LP iterations when both
are known, and a base time of at least 1 s, candidate time over base time should be 1. Only
**controls**, instances the feature cannot have changed, count: those where the feature is known not to
have acted, and those outside A where its activity is unknown and its gate seconds are zero or unknown.
Known gate seconds are subtracted from the candidate time. A self-comparison has no feature, so all its
identical-search instances count. The check takes the median and the 10th and 90th percentiles (p10,
p90) of the ratio over these instances. With at least 50 of them, the run is **disturbed** when either:

- the median lies outside [0.98, 1.02], or
- p10 or p90 lies more than 0.03 beyond the widest p10 or p90 of the self-comparisons at that limit,
  from `fairness` in the noise file. Without that entry only the median is tested.

With fewer than 50, fairness is unknown and blocks nothing. Every run is checked on its own rows,
repeats too.

A decision may rest only on runs that pass. For a disturbed run the next action is "repeat the run:
disturbed (median X, p10 Y, p90 Z)", ahead of everything except correctness: wrong results and failed
correctness checks come first, and a failed Safe check waits for the repeat. The recommendation is
still computed and shown, marked as resting on a disturbed run. A disturbed run is repeated once, with
the same instances and the same options, so the same seed: a **fairness repeat**. Give `decide.py` both
runs. If the repeat is not disturbed, it replaces the original as the measurement. If it is also
disturbed, the original stays the measurement, the next action is "decide with reconsider note (both
runs disturbed)" (except in the second reading after a later fix round, section 5), the decision uses
both runs and the chapter says so; the ledger note then says
`reconsider: <what an undisturbed run could change>`. A fairness repeat is not a seed repeat and does
not end step 4.

### Frame-layout losses (Discopt)

Discopt runs on CPython 3.12, which keeps Python call frames in chunks of memory, 16 KB at first,
and frees a chunk as soon as it empties. When the frame of a frequently called function starts a
new chunk, every call allocates the chunk and every return frees it, which costs system time and
minor page faults rather than computation. A change in the depth of the calls around the solve,
such as a feature's wrapper, moves frames onto or off such boundaries, so a single instance can
become much slower or faster with the same search. A self-comparison cannot show this, since both
arms share one layout.

A Discopt clear loss on an instance where the feature is known not to have acted is a
**frame-layout loss** when all three tests hold. [tools/README.md](tools/README.md) gives the
commands.

1. **The loss comes with extra system time.** In a pair of solves with the default layout, the
   candidate's time exceeds the base's, and its system time exceeds the base's by at least half
   that difference. Times here are observed elapsed times from the start to the end of each
   process, not capped at the limit, so that they cover the same span as the system time. A run
   that records system time is such a pair. For one that does not, a local pair with the run's
   builds, options and time limit, solved through the unchanged `solvers/discopt_worker.py`, must
   reproduce the loss.
2. **Another layout removes it.** Both arms solve the instance locally on Discopt's worker thread,
   which starts the solve on a fresh thread without the caller's frames, with the run's builds,
   options and time limit. All of these hold:
   - both finish within 11/12 of the limit, and the candidate's time is at most 1.1 times the base's;
   - the extra system time is gone: the candidate's system time exceeds the base's by less than a
     tenth of its excess in test 1. A solve that already ran on the worker thread by default keeps
     its excess, so this also shows that the layout changed;
   - the search covers the slow part: both node counts are at least the candidate's node count in
     test 1, and within 10% of each other. Discopt's search length varies between runs of one
     commit, and this keeps a shorter search from passing the test.

   If only the node condition fails, the pair is solved once more; if it fails again, so does the
   test.
3. **The feature did not act.** For a feature decision, its activity in the run says so. For a
   comparison of `main`, the marker lines of the default-layout pair show that no merged feature
   acted.

A loss that fails any test counts as a loss. A frame-layout loss is left out of the clear-loss
counts only: Clear gains and clear losses on A, Safe, No harm on A, and the regression trigger of section 6. The
instance stays in every other number (speed, cost, the time ratio outside A, run fairness), and
correctness and the flaky list apply to it as usual. These local runs are the one use of local
times in a decision, and they only decide whether a loss is excused.

`tools/decide.py` cannot run the checks, so its recommendation still counts the loss. The agent
decides as if the loss were absent, gives both arms' times, system times and node counts from all
three tests in the decision paragraph, and the ledger note says `frame-layout loss on <instance>`.
The second agent of "Who decides" rechecks these numbers for every frame-layout loss, whether or
not the decision differs from the recommendation. The report's final comparison lists every
frame-layout loss of `main`, because a user of `main` still pays it.

### Who decides

`tools/decide.py` gives the numbers, flags, a **recommended outcome** and a **next action**.
An agent reads them, answers these questions and writes the decision as a short paragraph in
the chapter:

1. Correctness: is anything unexplained?
2. Does the gain fit how the method works, and did the feature act there?
3. Does it depend on one family, a flaky instance or borderline timing?
4. Could the cost hurt problems outside the benchmark?
5. Is there anything the numbers miss, such as generality or maintenance?

**Reasons must cite data.** "Seems small" is not a reason. When the decision differs from
the recommendation, the chapter says why.

**A second independent agent**, on the other model (Opus or GPT gpt-6.1-sol), checks when the
decision differs from the recommendation or the case is a close call. `tools/decide.py` marks
close calls. If the two agents disagree, the result is `off` if both accept a measured benefit,
and `not-merged` otherwise, with a `reconsider` note in both cases.

**Nothing in the normal process waits for the user** except upstream bug reports, which the
user approves before they are posted (section 3). Agents decide, merge and move baselines
under these rules.

### Recommendation

**Safe.** A failure means the recommendation is not `on`.
- No new wrong result or error. A failure here gives `fail-correctness`.
- No clear loss outside A, flaky instances and frame-layout losses aside.
- SCIP identity outside A and on A rows known not to have acted, in every class. A run that
  declares a feature name which matches no solve also fails class G, since activity and gate
  seconds are then unmeasured.

**Cost.** Detection time is not a safety matter; it is weighed here. With gate seconds outside
A, from the `full` run:
- **Small cost:** total gate seconds are at most 0.1% of total solve time outside A, and on
  every instance outside A they are at most max(5% of that instance's candidate solve time,
  0.1 s). Gate seconds must be known on all instances outside A except an allowance, the
  larger of 2% of them and 15, such as solves that were killed. Otherwise the cost is unknown,
  and the outside slowdown must be at most 1.05 instead. The output reports the coverage.
- **Outside slowdown:** the SGM ratio on all instances outside A, unfinished ones counted at
  the limit.
- **Full ratio:** the same SGM ratio on all of `full`.

**A benefit**, any one of:
- at least one clear gain on A (class B: net clear gains of at least 3);
- **speed:** SGM on finished-by-both A instances at most 1 − band, and total seconds saved on
  them at least 1 s (10 s at the 600 s limit);
- **progress:** at least 3 materially better unfinished A instances where the feature acted or
  its activity is unknown, more than noise allows (⌈r·|U|⌉, with U the unfinished A instances),
  and a primal-dual integral ratio at most 0.95 when known.

**No hidden harm.** A condition for `on`, not for the benefit: materially worse unfinished A
instances at most max(better/3, ⌈r·|U|⌉), and a primal-dual integral ratio at most 1 + band
when known.

**No harm on A.**
- Class G and C: no clear loss on A. Class B: clear losses at most a third of clear gains.
  Frame-layout losses are not counted here.
- SGM on finished-by-both A instances at most 1 + band.

**The recommended outcome.**

| Recommended | When |
| --- | --- |
| `fail-correctness` | a new wrong result or error, or arms that finish with different objectives |
| `not-merged` | no benefit route met. This includes a feature that acted but whose numbers are inside noise, and an empty A. If the feature never acts on A, the notes say "fix the gate or A". |
| `on` | Safe, no harm on A, a benefit, no hidden harm, and a cost that passes: small cost with an outside slowdown at most 1.06; or unknown cost with a slowdown at most 1.05; or, above the small limits, a full ratio below 1 with a slowdown at most 1.05, where the notes say "on with cost" and give the numbers. |
| `off` | a benefit that fails any condition for `on`. If hidden harm or cost ruled out `on`, the case is a close call. If Safe failed, a flag says the failure must be investigated before merging. |

A feature that helps a few instances and harms nothing is `on`.

### Next action

The next action is "decide now", "investigate: \<reasons\> -> step N", "repeat the run: disturbed
(...)" (see *Run fairness*) or "decide with reconsider note".

Correctness cannot wait for the agent to notice it. A wrong result in either arm, a failed
correctness check or a failed Safe check always gives "investigate", with no step: the agent
finds the cause before deciding. The one exception is a wrong result in both arms on a
`known_wrong` instance at that time limit, where the arms agree within tolerance on objective and
bound: the output notes it and the next action ignores it. An instance the base finishes and the
candidate has no result for, on A or outside it, also gives "investigate"; the recommendation does
not change.

It also asks for an investigation when the answer could change the recommendation:

- **Close calls:**
  - speed SGM within the band above its limit, with at least 2/3 of the seconds the route needs;
  - hidden harm or cost that rules out `on`, with a benefit;
  - outside slowdown from 1.04 to 1.06, with a benefit;
  - materially worse instances outside A above what noise allows (⌈r·|U|⌉, with U the
    unfinished instances outside A), with a benefit;
  - gate cost within a factor of 1.5 of a small-cost limit, with a benefit;
  - the materially better count exactly at the number the progress route needs, with no
    other benefit in time;
  - one clear gain of unknown activity, as the only clear gain, on an A of at least 100
    instances.
- A materially better gap or dual bound on an unfinished A instance where the feature acted or
  its activity is unknown, when the recommendation is not `on`.
- A node or LP-iteration ratio on A of at most 0.8 with no benefit in time.
- An A instance that finished after 11/12 of the limit in either arm, when the recommendation
  is not `on`.
- An A instance that the candidate finishes where the base stopped at a limit, without a clear
  gain, when the recommendation is not `on`: a longer run can show the gain.
- Clear gains, with a cost above the small limits.
- With a benefit, a lost completion that could be noise: the instance is flaky, or its base
  time is above 5/6 of the limit.

Steps, printed as suggestions:

1. Reduce the cost: time budget or deferred detection, then repeat `full` at 60 s.
2. Whole affected family at 600 s, side by side.
3. The slowed instances outside A at 600 s: the 20 with the largest time ratio.
4. Repeat with a different random seed (SCIP) on the instances in question. Discopt has no
   step 4: its possible noise goes to step 2 on A and step 3 outside A.

The output names the instances of each step. A step counts as done only for its own instances:
step 2 or 3 when they all ran at 600 s, step 4 when they all have a repeat run. An unrelated
longer run ends nothing. If no step is left to run, the next action is "decide with reconsider
note".

Give `tools/decide.py` every decision run of the commit being decided, with its repeats; runs
of earlier commits and diagnostic runs (*When the solvers differ*) are not given. Runs at one
limit that share no instance are merged, as steps 2 and 3 can be. A run that shares an instance
with a larger one is a repeat, as a seed repeat is: the larger run stays the measurement, so a
smaller or repeat run never replaces `full`. A repeat is reported apart and counts only for
correctness, and only its options may differ. There are two exceptions: a fairness repeat
that passes, which replaces a disturbed run (*Run fairness*), and the second reading after a
later fix round, which is read on its own (*When the solvers differ*).

### Investigation

Agents run each step at most once; the second reading after a later fix round is not a step.
The tool cannot see whether step 1 ran, so it may print that
step again; the agent then does not repeat it. The question and the rule for reading the
outcome are written before the run. The runs are normal queue entries, nothing waits on them,
and they add no review layer. An investigation always ends with a decision. Nothing runs
above 600 s: the note records what a longer run could show.

### The numbers

5%, 0.1%, 0.1 s and 1 s, and the other limits and margins above, are judgement calls. They are
kept in one place at the top of `tools/metrics.py`.

### Outcomes

| Outcome | Default | When | Code | Report |
| --- | --- | --- | --- | --- |
| `on` | on | safe, with a real benefit | merged into `main` with the default flipped to on | chapter |
| `off`, called "off, available" | off | correct, no effect when switched off, and a measured benefit on an identifiable type of problem, but not suitable as a default | merged behind its switch | chapter, which names the problems to switch it on for |
| `not-merged` | none | no measured benefit, never activates, or too invasive for its benefit | branch tagged `not-merged/<name>`, PR closed with a link to the chapter | chapter |
| `withdrawn` | unchanged | the idea itself is wrong | branch tagged `withdrawn/<name>`, PR closed | one ledger row with the reason |
| `fail-correctness` | unchanged | a new wrong result attributed to the feature | not merged until fixed; the fix needs a new run | chapter |

An implementation bug is fixed and the run repeated; it is not a reason to withdraw.

### When the solvers differ

The solvers **differ** on a topic when their current outcomes are not the same, or when the
topic is declared for one solver only. Once every declared solver has a decision, the
difference is investigated and explained before the chapter is final. A `withdrawn`
feature has no chapter, so its ledger row gives the explanation.

**Find the cause.** Compare the two features on the instances of both affected sets: where
each recognizes the structure and acts, what each baseline already achieves there, and where
the gain or the cost arises. Use the existing runs, the solvers' statistics and marker lines,
the code and local checks first.

For a topic in one solver, compare the feature on its affected set with the other solver's
baseline results there, or with the measured activity of an existing feature in the other
solver. State which section 4 reason for leaving that solver out the evidence supports. A
comparison across solvers is an estimate, not a measurement. If the data show that no reason
holds, the other solver gets a feature through the normal lifecycle, which is not a round.
Only if the available data cannot show whether a reason holds is the cause not established.

A server run for this question is a **diagnostic run**. It follows *Investigation*: the
question and the reading rule are written before it, and it runs at most 600 s. It runs at
most once per feature, and it changes no decision.

The cause is stated with the data that show it, as one of:

- **Implementation problem.** One feature falls short of the chapter's method, the runs show
  it on named instances, and the code shows where: the feature refuses or never acts where
  the structure is present; the solver never receives a result the method produces; or the
  feature spends its own seconds on work it could know in advance to be unused, or that the
  other solver's feature avoids. A result on the wrong side of a limit is not by itself a
  problem. Nor is a slower search that the feature's own seconds do not account for, unless
  a specific cause in the code is shown.
- **Solver-dependent.** Both features do what the method says and the solvers still differ:
  for example, one baseline already solves the targets or reaches the same consequence by
  other means, its tolerances allow only a weaker form of the result, or the action slows
  its search.
- **Not established.** The data do not separate the two. The chapter says so and names the
  measurement that would.

**Fix rounds.** A round fixes an implementation problem and measures the feature again.
A topic has at most three rounds per solver, counted across all feature names, modes and
pull requests. Once every declared solver has a decision and the solvers differ, fixing any
shortfall of the kinds listed above is a round, whatever it is called. Fixes made before
then are ordinary development (section 4), not rounds.

- Every round fixes each problem known when its rerun is queued that a fix of the
  implementation can remove, and its pull request names each one. The first round needs at
  least one implementation problem shown as above. A problem whose fix was not kept is still
  known: a later round includes that fix again, but it is not the later round's new problem.
- A later round needs a new problem: one first shown by the previous round's runs or by
  local checks made after that round's rerun was queued, with its place in the code and a
  cause different from every problem an earlier round named. A problem that an earlier round
  named but did not remove is not new, nor is the same change retuned or a result on the
  wrong side of a limit.
- Correctness comes first. If a reading of a round recommends `fail-correctness`, the bug
  rule applies before the rules below. For an unmerged feature the row records `fail-
  correctness` for the fix's commit, with that reading under `runs`. For a merged feature
  the fix is not kept and the row follows the last bullet; a bug that also affects the
  merged code is fixed on `main`. The rerun after the bug is fixed uses no round and, after
  a second or later round, is again decided with both readings. Any other evidence of a bug,
  such as a leaking gate, and every other correctness flag of either reading are
  investigated as for any run before the fix can be kept.
- After a second or later round, the benefit must be seen twice. The round's rerun is
  decided as usual, and that first reading gives the recommendation, every other condition
  and the next action. Once it recommends `on` or `off` and no fairness repeat or permitted
  investigation step remains for it (step 1 is not run after a round), each run it measured,
  one per set and limit, is queued once more with the same commits, set, limit and options,
  before the ledger row is written. This second reading is given to `tools/decide.py` alone,
  with the same flags; it gets at most one fairness repeat per run, its runs are collected
  like any other, and it is read only for its benefit routes and for correctness. The fix is
  kept only if at least one route appears in the `benefit_routes` of both readings. If a run
  of the second reading stays disturbed after its fairness repeat, or the repeat's fairness
  is unknown, the benefit is not confirmed and the fix is not kept; the note says so, and
  the fix can return only within a later round.
- For a merged feature, a fix is also kept only if its outcome is at least as favourable as
  the current one (`on` before `off`), so a weaker fix never turns the feature down.
- A fix that is not kept leaves the feature as it was: merged code stays on `main` unchanged
  and an unmerged feature stays unmerged. Except for `fail-correctness` above, the new
  ledger row repeats the earlier row's commit, runs, `recommended` and outcome, and its note
  names the rejected commit and each of its readings that ran; a fix dropped under these
  rules is not a departure from the recommendation. When the fix is kept, the row lists the
  first reading under `runs` and its `recommended`, and names any second reading in its
  note, so the report's tables and recount show the first reading. A later round's rerun
  list is the full 60 s screen plus the runs under the current row's `runs`.

Bugs use no round and are fixed under the existing rules whenever they are found. A bug is
exactly one of: a demonstrated wrong result, crash or hang; a leaking gate as defined in
*Metrics* (item 6); or a violation of the method's numerical contract. A clear loss
alone triggers this investigation, not the bug rule.

A round is spent when the first decision rerun of its reviewed fix is queued, even if the
rerun does not keep the fix. Before the run, the pull request states each problem and the
data that show it, the change,
the effect expected on the named instances, and the rule for reading the outcome.

- The fix changes the implementation, not the method. The affected set, the options and the
  limits in `tools/metrics.py` stay, and the pull request states the source of every new
  constant, which is never a benchmark result. A problem that needs new mathematics is named
  as an open extension instead.
- A fix that only removes cost must reproduce the unfixed feature's status, objective, bound
  and nodes (and LP iterations for SCIP) in the timing-independent setting of section 4, on
  up to five reproducible instances. They are drawn first from the instances that show the
  problem, including instances outside A for a fix to gate cost. A fix meant to change
  results says which, and why, before the run.
- The fix is reviewed as feature code (section 7) before its run, and adds a regression test
  where it changes behaviour. A merged feature is fixed on `main`, and the fix also passes
  the check on the merge result of section 6 (the equivalence check for an `on` feature),
  with every other feature set on both sides as in the measured candidate.
  No earlier decision carries over: the round's rerun decides, with the confirmation and
  the rules for a fix that is not kept above.
- The rerun compares one build with the switch off and on. For a change with no switch
  (class B), it compares the fixed build against the same revision with only this feature
  removed, all other code and options identical, so its outcome is that of the whole feature,
  subject to the rules for a fix that is not kept.
- Before queueing, the pull request lists the runs and repeats it will rerun, each by set,
  limit and options: the full 60 s screen, plus every run and repeat whose evidence the
  feature's current decision relies on. A fairness repeat is not queued in advance; it is
  queued again only if the new run it would replace is disturbed. They run even when the
  search is unchanged, since identical results in a timing-independent check say nothing
  about cost. Investigation steps 2–4 that have not run may follow if the rerun's next
  action asks for them; step 1 is not run after the round.
- Only the fixed commit's decision runs and their valid repeats go to `tools/decide.py`.
  Earlier runs and diagnostic runs stay as history and explanation. The new ledger row's
  note names the problem that was fixed.

A rule written before an earlier run says how that run is read; it does not bar a round.
A round is available whether or not step 1 ran. A difference that remains after a round
is reported as solver-dependent, as not established, or as an **implementation
limitation**: a shortfall shown and located but not removed, stated with its measured
effect. A limitation that is a new problem in the sense above may get a later round while
rounds remain; the ledger row's `reconsider` note names it. Any of these ends the round. For
each feature whose `reconsider` condition changes, a row is appended that repeats its
current outcome with `reconsider: <what could change it>`.

## 6. Merging

- `on` and `off` features are merged. An `off` feature keeps its switch default off. A
  `not-merged` feature's branch is tagged `not-merged/<name>` and its PR is closed with a
  link to the chapter.
- Feature branches start from `baseline`, and runs compare against `baseline`. PRs
  target `main`.
- Update a branch by merging `main` into it, not by rebasing, so the measured commit
  stays in history. Merge PRs with a merge commit, never squash.
- For an `on` feature, flip the default to on in a separate commit before merging.
- **Checks on the merge result.**
  - `on`: the **equivalence check**. On a sample of A (up to 5 instances), `main` plus this
    feature with earlier `on` features switched off must reproduce the measured candidate
    (status, objective, bound, nodes, and LP iterations for SCIP) in the timing-independent
    setting of section 4. Interactions with earlier features are measured by the periodic
    `main` comparison.
  - `off`: the off-check of section 4, with `main` as the reference.
- **Tests before merging.** The suite already ran before the decision run (section 4), so it
  isn't repeated for code that hasn't changed. An `on` feature's default flip does change code,
  so its own tests run, with the check above. A conflict resolution beyond plugin lists and
  build files also runs the tests of the features it touches. How merged features interact is
  measured by the periodic `main` comparison.
- **Conflicts.**
  - None: merge after the tests above and the check above pass.
  - Mechanical (for example, adjacent lines in a plugin list): resolve, run the tests and
    the check above, one reviewer checks the resolution.
  - Semantic (the resolution needs a design choice, or the check above fails): adapt the
    later feature on `main`, measure it with `main` as base, and let the normal process
    decide.
- **Regression in the periodic `main` comparison:** stop merging, find the feature
  responsible, and turn its default off or remove it, with a ledger row saying why. Then
  resume. A frame-layout loss of `main` (section 5) is not a regression: the report lists it with
  its tests, and merging goes on.
- Agents merge on their own once the decision is written and, where section 5 asks for it, checked.

### Fixing merged code

A bug in a merged feature is fixed on `main`. The fix gets reviews (section 7), a regression
test that fails before it, and an equivalence check. The check compares `main` before the fix
(the base) with `main` with the fix, in the timing-independent setting of section 4, on the
instances the fix can touch and a few controls. It compares status, objective, bound and nodes,
and LP iterations for SCIP; any difference in these counts as changed.

- A feature that is `off` is compared with its switch on in both arms, because the defaults never
  reach its code.
- Each feature whose code the fix changes needs at least one instance on which it acts.
- An instance on which `main` does not reproduce its own result is replaced by another, not
  dropped.

The outcome:

- Identical results: the decision carries over. One ledger row per feature whose code the fix
  changed repeats the outcome, names the fix's pull request, keeps the decision's run IDs in
  `runs`, and its note says that the decision carries over and why.
- Changed results: the decision is taken again on the fixed `main`, with the feature's switch
  off against on, and the normal process decides.

A fix to base code (a baseline fix or upstream code) that changes no result goes to `main`
under the same checks. One that changes results moves the baseline at once if it meets a trigger
of section 3; otherwise it waits on its reviewed branch, off `main`, for the next move, and counts
as fixed under section 7. Both kinds are listed for the next move in README.md, below the
baseline table.

Fixes to features and to base code are collected and merged in batches. Each batch is followed
by one periodic `main` comparison (section 5), in addition to the one after every 5 `on` merges.
A difference beyond noise in that comparison is investigated as a wrong result or a regression
before the batch closes.

### Running tests

Before running anything, check whether an existing result already answers the question. Upstream's
CI and the self-comparison say whether a baseline is healthy, so a baseline isn't tested again to
explain something they cover.

| When | What runs |
| --- | --- |
| While developing a feature | that feature's tests and the off-check |
| Before queueing a decision run | Discopt's full suite with the switch on; SCIP's feature tests (section 4) |
| Before each merge | only what the merge changed, as above |
| Once per baseline | Discopt's full suite on the baseline, in the test environment below; the list of failures is saved as `solvers/known-test-failures/discopt.txt` |

Discopt's test environment adds the optional packages upstream's CI installs, such as JAX. It is
separate from the benchmark build, which stays as it is.

## 7. Reviews

Reviews are proportional and independent.

- **Important work** (harness, protocol, baselines, solver fixes, feature code and ports,
  report mathematics) gets one Opus review and one GPT gpt-6.1-sol review.
- A **mechanical merge resolution** gets one review.
- A reviewer sees the diff and what it affects. There are no whole-report reviews. Results
  get no review before a decision, apart from the second agent of section 5.
- Cleanups and mechanical reruns need no review.
- **The measured commit is the reviewed commit.** A commit added after a review, such as a
  fix for a finding or a follow-up, gets its own Opus and GPT review before the decision run
  it enters. A default flip (section 6) and commits that only add tests need none. A commit
  that changes or removes an assertion or a skip, or changes the test build, gets its reviews.
- **Every finding gets a disposition** before the run it could affect: fixed, shown not
  to be a bug, or, for the exceptions below, deferred and listed. A bug in our code (baseline
  fixes, including their regressions against upstream (section 3), features, the harness) is never
  deferred because the benchmark does not reach it. A lost capability without an accepted fix stays
  open as section 3 says; that is its disposition. A failing or order-dependent test of our code
  is a bug in our code. Only these may be deferred: upstream bugs (reported under section 3, or
  drafted and awaiting the user's approval), failures of upstream's own tests kept on the saved
  list (`solvers/known-test-failures/`) with their cause, and cleanups. A deferred finding is
  listed in the PR or the report.

## 8. Report

The report is [report/main.tex](report/main.tex); `make report` in `report/` generates
the tables and builds `report/build/main.pdf`, which is not committed. It shows the
current state:

1. a summary table per solver, with the recommended outcome and the final decision,
   differences marked, a table that classifies the topics, and a count of topics by
   mechanism and outcome;
2. methods: the harness, this rule, the measured noise and the classification of topics;
3. one short section per baseline;
4. one chapter per measured topic, for every outcome except `withdrawn`, in Parts by
   mechanism;
5. one bibliography;
6. appendices: the implementation details of the topics, and a run index, the only place
   with commit IDs.

Unmeasured theory is in a separate document, [report/theory.tex](report/theory.tex), built by the same
`make report`: one chapter per new result in `report/theory/<name>/`, in Parts by mechanism. Nothing in it is
measured. An entry is deleted in the pull request that makes its idea a measured topic.

[Supplement C](report/verification.tex) links the mathematical results of both documents
to the [Lean library](formal/README.md). Each chapter's `lean.tex` describes what the
proofs establish under their hypotheses. The formal checks took place after development
and have no role in the benchmark decision rule.

Each topic lives in `report/topics/<topic>/` and has the same structure:

0. **At a glance:** a generated box with the classification and the decision per solver.
1. **Contribution:** the structure, the central claim with its conditions, the main measured
   result, and the difference from the closest prior work.
2. **Prior work:** the cited works the topic builds on or is close to, and what SCIP,
   Discopt and other solvers already do.
3. **Method:** the final mathematics, with assumptions and guarantees.
4. **Implementation:** how each solver recognizes and uses it, the gate in brief, then the
   generated declaration table (PR, switch, class). The full gate, its cost and long
   derivations are in the appendix.
5. **Results:** the generated results table and affected-instance table per solver.
6. **Decision:** the recommended outcome, the decision and the reasons, including possible
   reasons when there was no gain. An `off` chapter names which problems to switch the
   feature on for. When the solvers differ (section 5), a paragraph *Why the solvers differ*
   gives the cause with its data, and says when the method can help and when it may not.
7. **History:** a generated table with every ledger row of the topic's features, the current one included.

[report/README.md](report/README.md) gives the files of a topic, the section contents, the
classification, the citation rules and the prose checks. Chapters not yet moved to this
structure keep the older one (method, per-solver results with the gate, decision, history)
until they are rewritten.

Chapters are rewritten to their final state and never appended to. History goes in
the ledger and the generated history table, not in prose. Tables are generated, never
typed. Prose has no hashes, receipts or process narrative.

### Run data

For each decision or baseline run, `tools/collect.py <run-id> <solver>-<name>` copies
`summary.json`, `instances.csv`, `run.json` and `report.md` into
`report/data/<solver>-<name>/<run-id>/`. Nothing else goes under `report/data/`;
`tools/check_repo.py`, run locally before every PR, checks this and a 5 MB limit per file. `results.jsonl` and `primal_check.jsonl` stay in
the `bench-<run-id>` artifact and on the server. Solver output and full solution archives (`solutions.tar.gz`) stay on the server under
`~/minlp-bench-data/runs/<run-id>-<solver>-<set>/`, and `solutions.tar.gz` is uploaded as a separate `solutions-<run-id>` artifact (milestone runs may be archived on a GitHub Release so they do not expire). Points at tier `zero_fp` or `minlplib` that improve the reference (or finish `optimal` with no reference `primalbound`) exported to `notable_solutions/` can be copied permanently into `report/solutions/` with `tools/collect.py <run-id> <solver>-<name> --solutions`.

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
| `recommended` | feature: what the code recommended at decision time, or for a fix that was not kept the earlier row's value (section 5, *Fix rounds*); empty for baseline rows and for rows older than the column |
| `outcome` | feature: the agent's final decision, `on`, `off`, `not-merged`, `withdrawn` or `fail-correctness`; baseline: `moved` or `frozen` |
| `chapter` | chapter folder, relative to `report/`; empty for withdrawn features |
| `note` | one plain sentence: the reason; when more could be learned, it includes `reconsider: <what could change it>` |

In a row with an empty `recommended`, `off` means not merged: the feature stays on its branch
until a new decision.

### Limitations stated in the report

- `full` has been seen during development, so there is no held-out set.
- Each arm is solved once per run; replicates are made only for disturbed runs, close calls
  and a decision after a second or later fix round (section 5).
- Interactions between features are measured only by the periodic and final
  comparisons of `main` with `baseline`.
- Discopt's times depend on where Python's call frames fall in memory (section 5): a change in
  call depth can make single instances slower or faster with the same search, in the baseline
  too, and self-comparisons do not show it.
- Other users' jobs can run on the server and affect wall-clock times. This load is outside our
  control. Side-by-side runs share it between the arms, every run records the server load in
  `run.json`, and the fairness check sends a run whose arms were timed unequally back for a repeat.
