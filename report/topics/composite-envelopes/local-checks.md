# Composite bounds: local checks

Both implementations are default off and class C. The fork PRs are
[SCIP #45](https://github.com/sergey-gusev94/scip-dev/pull/45) and
[discopt #47](https://github.com/sergey-gusev94/discopt-dev/pull/47).
No decision benchmark has been submitted.

- SCIP candidate options: `nlhdlr/composite/enabled=TRUE`.
- Discopt candidate options: `DISCOPT_COMPOSITE_ENVELOPES=1`.
- Plugin/marker: `composite`. `DISCOPT_FEATURE_MARKERS=1` requests output only.
- A: 333 SCIP models and 305 discopt models. Capped unresolved captures
  remain included. The final SCIP grouping revision was also checked outside the
  previous inventory with the production detector.

## Contracts and integration

The SCIP standalone tests pass, including elementary enclosures, multiple carrier
groups, retained internal/user-column propagation, a known maximum, recognized
refusal identity for unbounded exponential and polynomial carriers, the actual FALSE
parameter default, original-row tolerance before
coefficient division, and global callbacks during local probing. The native-interval boundary regression checks both signs beyond the sentinel and
ordinary infinite-ended intervals. Nonrepresentable private intervals refuse
publication, and infinite endpoints do not claim a tightening. The side/equality audit found no row-side reads or equality inference: reverse
propagation preserves SCIP's supplied infinite-ended interval directly. The narrow and
wide accepted-point tolerance reproductions no longer cut off the accepted point.
The handler participates only in ACTIVITY and leaves native enforcement and default
propagation active. It declines unusable carriers before registering activity, so
registration cannot perturb native handler selection on the unbounded polynomial
reproducer. The final ex8_1_5 pair also agrees exactly on 140364 nodes.

Discopt's 33 feature tests pass, including the native-accepted endpoint and its
installed column bound, complete recognition of shared/deep expressions, root-box
containment, interrupted covers followed by native search, scalar and radial bound
delivery, stopping stalled continuation, completed native search and sense recapture.
Flag/work-inventory audits are included in the full suite. The feature enables no
unrelated solver behavior.

Captured marker lines from both solvers were fed to `bench.parse_features` from the
primary minlp-bench checkout. Both parsed. Native producer tests and a harness
regression require termination after `seconds=<float>`; appended counters are
rejected. Every complete composite marker in the final sweep was checked too.

Baseline, switch-off candidate and baseline repeat agree on status, objective,
bound and nodes for `gear`, `ex6_2_6` and one kriging model in each solver. SCIP also
agrees on LP iterations. These checks use five nodes, one solver thread and a
nonbinding time limit. Discopt uses deterministic mode and
`DISCOPT_MILP_CONCURRENT_CROSS=0`. Switch-on identity without the structure and
SCIP's recognized-but-no-action identity pass.

Four inactive SCIP cases that reached 60 seconds locally also pass a
5000-node control: `sssd16-07`, `sssd18-08`, `sssd20-08` and `sssd22-08`.
Baseline, switch-off, switch-on and baseline repeat agree exactly on objective,
bound, native node count, LP iterations and root bound in each case.

Two additional inactive discopt cases were checked with baseline, switch-off,
switch-on and baseline repeat. At a fixed 500-node limit, `ex6_1_4` agrees exactly
on objective, bound and the native reported count of 517 nodes. The pure MILP
`maxcsp-geo50-20-d4-75-36` is optimal in all four arms, with identical objective,
bound and one node. Both had reached the time limit in the original feature-on
60-second sweep. These controls check search identity, not fixed-time performance.

## Complete 60-second affected-set sweep

The production code was exercised over both affected sets with the switch
on, up to four workers, one thread per solver and numerical library, a 5 GiB
address-space cap and an 85-second external limit. Per-solve settings match the
benchmark's single-thread settings; local concurrency is four rather than the
server's 24. These local runs support no controlled timing claim. Frozen 60-second
baseline results supply reference statuses and optima, with local paired replays
for failures and the requested sample.

- SCIP: 333 attempted; 322 normal returns after retries; 11 failures or resource limits also seen on baseline. The marker reports 123 applicable and 67 acting cases.
- Discopt: 305 attempted; 301 normal returns after retries; 4 failures or resource limits also seen on baseline. The marker reports 75 applicable and 57 acting cases.

The final SCIP head also checks configured variable infinity explicitly. This
check is redundant under the benchmark's `numerics/infinity=1e20`: the existing
usability test already refuses every endpoint with magnitude at least `1e19`.
The full sweep covers that default-equivalent code. The final-head refusal unit
passes. A conditional `1e12` infinity case is provided for non-thread-safe builds;
this thread-safe build requires the default and skips that case. The measured and final heads
and the exact production difference are retained in the detailed record.

The SCIP `parabol5_2_4` control hit the same allocation failure with baseline,
switch-off, switch-on and baseline repeat under the 5 GiB cap. An earlier baseline
replay had reached its time limit normally; this resource sensitivity is retained
rather than counted as a completed solve.

The discopt `portfol_robust200_03` control returns normally in all four arms
with the same feasible objective, absent dual bound and 16 nodes. Its feature marker
is inactive. `telecomsp_nor_sun` reaches the external limit in all four arms.
Their earlier candidate timeouts and the earlier normal baseline replays remain in
the detailed record.

Resource-limited cases are validation limits, not completed solves. The
[detailed record](local-checks.json) lists statuses, activity, maximum feature costs,
baseline replays and unresolved cases. No reference-wrong result or unmatched failure was observed.

## Cost and activation probes

The paired sample uses the same 60-second native limit and single-thread settings.
SCIP's work cap is deterministic; its marker measures process CPU time. Discopt's
marker measures elapsed feature work. The sample was repeated after the cost fixes:

| Model | Baseline → candidate wall (s) | Feature (s) | Status |
| --- | ---: | ---: | --- |
| scip: hs62 | 35.74 → 36.54 | 0.115 | optimal → optimal |
| scip: sssd25-08 | 45.48 → 46.88 | 0.001 | optimal → optimal |
| scip: ex8_1_5 | 15.46 → 15.65 | 0.000 | optimal → optimal |
| scip: kriging_peaks-full050 | 46.49 → 38.95 | 0.945 | optimal → optimal |
| discopt: pricing050 | 60.63 → 60.69 | 1.466 | feasible → feasible |
| discopt: kriging_peaks-red200 | 61.61 → 63.71 | 2.616 | feasible → feasible |
| discopt: mathopt5_4 | 1.04 → 1.29 | 0.277 | optimal → optimal |

The SCIP full500 single-node probe retains a root bound of `-50.52`, compared with
baseline `-1649.9`. At 60 seconds, discopt red200 has an incumbent near `-3.8902` and
bound `-180.81`, versus baseline `-707.40`; the feature takes about `2.6` seconds.
At 600 seconds, discopt red200 and red500 both return optimal locally, in about
119 and 310 seconds. Their bounds are `-3.8904722` and `-4.9284520`, below incumbents
`-3.8901988` and `-4.9279787`. This verifies the retained long-run benefit while the
short profile reserves time for native search.

The retained linear-row user-column probe still encloses `1/e` with an upper bound
below `0.369`. No new scalar rows are installed.

## Full suite and repository checks

The final discopt switch-on suite completed with four workers:
**18920 passed, 3 failed, 124 skipped, 3 xfailed, 1 xpassed**. The three
failures need unavailable `cyipopt` and are in the
[saved baseline list](../../../solvers/known-test-failures/discopt.txt).
No native worker crash recurred in this final suite.

The previous panel's native HiGHS crash in the pure-MILP large-offset SOS2 test
remains recorded. Its exact switch-on test passed three consecutive reruns; all
32 markers in each rerun were inactive. The cause of that earlier crash is still
uncertain; passing reruns do not establish an upstream baseline bug.

Minlp-bench passes **296 tests and 60 subtests**. `tools/check_repo.py`, `make report`
and the separate method build pass. Raw local logs remain in the topic scratch
folder. No local job is left running. The PRs stop here for the re-check panel.
