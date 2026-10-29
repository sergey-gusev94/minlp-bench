# Protocol and root README: retained prior current-summary text

Exact source: `44591c27d4471dbb220201f92168cd4068d063b4`. These blocks describe the recorded earlier exposition; they are preserved as history, not current instructions.

## PROTOCOL.md: current-baseline-and-no-merge

```text
For this campaign the user prohibits PR merges. The authorized correctness
transition is therefore a baseline-tag update only: solver `main` remains
unchanged and no baseline or feature PR is merged. This explicitly replaces
the earlier instruction to merge the baseline into `main`. No integration
result is implied by a tag move or by isolated feature reruns.

The scip-dev holding branch `baseline/corrected-20261028` points at the
approved corrected source. Rebased SCIP feature PRs will target it so
their diffs contain feature changes alone while solver `main` and the fix
PRs remain unmerged. Verify the remote holding-branch head against the
approved baseline at every publication. The published holding branch does
not itself move the baseline tag or approve a benchmark dispatch.
```

## PROTOCOL.md: completed-control-boundaries

```text
Preserve the actual execution boundaries of the existing supplementary
controls without assuming FIFO among queued jobs. For the remaining
corrected-SCIP control, queue the other qualified developments and reserve
count-frontier. Submit that control after integer energy, integer quadratic,
finite fibers and Potts elimination have each completed and their current
AB5 artifacts have been preserved with the correct profile and BASE origin.
Release count-frontier once that exact control actually starts. After a
restart, its successful completion with validated preserved metadata also
establishes this boundary; an arbitrary terminal state does not. Record the
actual order, intervening developments and workload mix. The existing local
dispatcher carries these conditions without waiting for another model turn.

Known correctness, source, profile or provenance issues hold affected work.
New-source comparison, tag move, fresh self-comparison and freeze gates
remain mandatory. These scheduling changes add no experiment, control slot,
source approval, merge or default change.

```

## PROTOCOL.md: current-source-results-and-active-port

```text
Source `820448400fca8c211672399974035ce8f2b3eeac` failed required comparison
`40742083242`: both final audits found 26 newly wrong results and two new LP
errors. Data identity passed separately. This source remains rejected for
promotion; its earlier qualifications and failed measurements are retained as
history.

Replacement source `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` is
core-qualified and published on the dedicated fix and holding branches. Its
local qualification retains four inherited diagnostics—three LP errors and
one timeout—with the recorded numerical limitation; it does not claim 62
passing native cases or global bug freedom.

Comparison `40771432260` passed the required independent DATA reviews with no
new wrong-result or error outcomes. Four inherited wrong-class
flags and seven error outcomes remain documented, together with losses, wall
costs and adverse quality. DATA acceptance does not claim a performance gain.

The annotated `baseline` tag points to AB5 through object
`b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`; the old tag is archived. Fresh
self-comparison `40779254550` passed the required independent DATA reviews,
and actual frozen ledger row 44 accepts its own BASE/cache-origin and
source-bound noise reference under the standing authority.

Future declared-cohort noise is derived from the corresponding frozen self
rows. The BASE descriptor retains `2026-10-28T20:51:00.895387` as a naive
host `run.finished` value, without a UTC label or invented arm-finish time.
Cache evidence uses the reviewed harness fresh-write contract and verified
own BASE artifacts; remote cache files were not read. Every future reused
BASE still requires exact source/profile/origin and raw/CSV identity checks.

The self retains four inherited wrong-class flags and seven errors per arm,
recorded warning/failure tuples, five BASE versus six CAND kills, one
51.949 s uncapped wall increase on `acopf_caseactivsg70k_qcqp`, and 61 adverse
paired-limit quality cases. These observations remain documented; freeze
acceptance is not a feature-performance judgment or global correctness
claim. The former frozen source
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and its 48-worker
self-comparison `40077599340` retain their historical roles and do not
substitute for the new source's BASE or noise reference.

All 20 rebased AB5 feature heads and factual PR bodies are published, open
and unmerged. Each feature needs its own recorded-DATA and independent
performance-judgment reviews; source publication alone establishes no
performance recommendation. The report records the latest incorporated
source-specific advice, pending coverage and all historical source epochs.
Earlier measurements, judgments and ledger rows remain unchanged, and no
recommendation merges a PR or changes its branch default. See
[the report guide](report/README.md) for the current incorporated view.

The first supplementary corrected-SCIP control, run 40817702688, completed.
Its full recorded-data reviews passed their stated consistency contract,
and its actual cached BASE matches accepted self 40779254550 exactly. Both
arms use AB5, empty options and the same 24-worker automatic profile. The
new candidate watchdog kill on `acopf_caseactivsg25k_qcqp` and its unknown
cause remain recorded risks; the reviews do not establish harmlessness.

The second supplementary corrected-SCIP control, run 40876751066, completed.
Its full recorded-DATA reviews passed their stated consistency contract,
and its actual cached BASE matches accepted self 40779254550 exactly. It
uses the same AB5, empty options and 24-worker automatic profile. Both
controls retain recorded proof losses, process anomalies and adverse
quality, including the new 25k watchdog kill and rejected startup candidate
with unknown cause; the reviews do not establish harmlessness.

Both existing SCIP control slots are complete. Together with fresh self
40779254550, these are three dedicated workflows: two fresh self arms and
one fresh CAND arm from each control, for four fresh arms in total. Their
shared cached BASE is counted once. The six pairwise comparisons among
those fresh arms supply descriptive context only, without automatically
rescoring earlier feature judgments or creating a noise reference, freeze
or default change.

At the recorded bulk-queue boundary, all 15 other qualified developments
were queued behind the first control, with count-frontier reserved for the
second control boundary. That boundary has executed: control2 was observed
RUNNING and the unchanged reviewed dispatcher submitted count-frontier run
40909287519. Its recorded-DATA reviews, source-specific performance judgment and PR
publication are complete. See [the report guide](report/README.md) for the
current incorporated source-specific results and publication status; earlier
queued or DATA-pending observations remain history. No report/PDF wait, PR merge or default
change is authorized.

```

## PROTOCOL.md: current-pr-targets

```text
- Pull requests target `main`, the integration branch: `baseline` plus all
  merged features. Features merged off by default do not change the default
  behaviour of `main`.
```

## PROTOCOL.md: current-integration-limit

```text
- The historical end-of-campaign plan to compare `baseline` with `main`
  on `full` at 60 s, and once on `full` at 600 s with `fresh_base`
  (which takes several hours), is conditional on later, separate user
  authorization for integration. Those runs would measure exactly the set
  of features merged on by default. No combined-feature or `main`
  integration jobs are authorized in the current no-merge campaign.
  Separate feature results do not establish additive or combined benefit.
```

## README.md: current-baseline-table

```text
| [scip-dev](https://github.com/sergey-gusev94/scip-dev) | Frozen corrected baseline `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, through annotated tag `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`, after accepted full source comparison `40771432260` and fresh self-comparison `40779254550`. The [current baseline evidence](report/chapters/baselines.tex) retains the source qualification, actual freeze, adverse results and limitations. The earlier a767 baseline remains historical: Official SCIP `v10.1.0` (`c8e5737a847219d2811f7dfbd7cc6aa5b96df684`), committed as one snapshot commit with an identical source tree (`8e21ec6c8aba0fbaad6469140cf486dc58b15584`, tag `official`), plus fixes for [scipopt/scip#242](https://github.com/scipopt/scip/issues/242), [#243](https://github.com/scipopt/scip/issues/243), [#244](https://github.com/scipopt/scip/issues/244) and [#245](https://github.com/scipopt/scip/issues/245) (`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`) |
```

## README.md: current-wrong-flags-first

```text
- The historical a767 SCIP baseline had four more wrong-class flags in
  `full`. The earlier audit attributed them to reference or tolerance
  mismatches: emfl050_5_5,
  whose listed feasible value lies below the proven exact optimum, and
  ex7_3_5, hybriddynamic_fixedcc and hybriddynamic_varcc, where SCIP returns
  points that violate the constraints by up to about 1e-6, within its
  feasibility tolerance, with values beyond the reference. With these and
  sepasequ_convent, that historical a767 baseline had five wrong results
  in `full`. The current frozen AB5 baseline's accepted self-comparison
  `40779254550` retains four wrong-class flags in each arm: emfl050_5_5,
  ex7_3_5, hybriddynamic_fixedcc and hybriddynamic_varcc. These remain
  flagged; the source freeze neither waives them nor establishes global
  solver correctness. The [accepted AB5 self evidence](report/data/scip-baseline-transition/frozen-ab5-self/results.tex)
  retains the individual flags, inherited limitations, errors and costs.
```

