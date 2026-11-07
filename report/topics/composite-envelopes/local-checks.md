# Composite bounds: local checks

Both implementations are default off and class C. These checks establish activation,
contracts and regressions. They support no timing claim. No decision benchmark has
been submitted. Candidate Python checks set `PYTHONPATH` to the candidate checkout's
`python` directory explicitly.

- SCIP PR: https://github.com/sergey-gusev94/scip-dev/pull/45
- Discopt PR: https://github.com/sergey-gusev94/discopt-dev/pull/47
- SCIP candidate options: `nlhdlr/composite/enabled=TRUE`.
- Discopt candidate options: `DISCOPT_COMPOSITE_ENVELOPES=1`.
- Plugin/marker name: `composite`. Discopt markers require the harness's
  `DISCOPT_FEATURE_MARKERS=1`; that is an output option, not a mathematical option.

The affected sets contain 331 SCIP models and 305 discopt models. Unresolved capped
captures are retained conservatively. Unsupported native SCIP reader constructs that
cannot reach a nonlinear handler are excluded by that structural condition.

## Feature and integration checks

SCIP's standalone `unittest-composite` source passes. It checks outward elementary
intervals, unsupported powers, two carrier groups in one sum, propagation through
separate retained columns and a linear user-variable link, and a known maximum of
`x*exp(-x) + z*exp(-z)`. The recognized but unbounded-carrier case submits nothing:
status, bound, node count and LP iterations match switch-off exactly. SCIP declares
ACTIVITY participation only and leaves enforcement and default propagation active.

Discopt's feature tests and flag/work-inventory audits pass: **51 tests**. They cover
independent elementary enclosures, exact proportionality and refusal, bounded
recognition on shared expression graphs, partially undefined domains, missing
objectives, unusable bounds, interrupted covers, scope containment, scalar-column
propagation through a retained linear row, exact radial identities and centre-safe
bounds, quadratic face minima, native gap handling and native atom interactions.
Switch-on and switch-off solves match outside the target structure.

On `kriging_peaks-full050`, SCIP's activity-only root bound is approximately
`-4.9407457`; discopt's LP bound from the original model is `-4.9426646`. Discopt's
retained linear-row probe bounds the user variable above by less than `0.369`, while
enclosing `1/e`. On `kriging_peaks-red010`, the literal radial cover certifies
`0.2910247`, below the independently checked `0.2911208` incumbent, with 1251 leaves
and 25010 atom-centre evaluations. Missing-incumbent paths are exercised as well.

## Off-checks

Baseline, candidate with the switch off, and baseline repeat agree on status,
objective, bound and node count for `gear`, `ex6_2_6`, and one kriging model in each
solver. SCIP also agrees on LP iterations. The profile is single-threaded, five-node
limited, with a nonbinding 120-second solver limit. Discopt uses deterministic mode
and `DISCOPT_MILP_CONCURRENT_CROSS=0`. Its additional switch-on `gear` solve agrees
exactly outside the structure. The SCIP refusal case above checks the stronger
recognized-but-no-action contract.

## Repository checks

The minlp-bench suite passes: **295 tests and 58 subtests**. `tools/check_repo.py`
reports no problems. `make report` succeeds, and the topic's method also compiles
separately with its proposition and lemma environments.

## Complete affected-set check

Both complete sets were exercised with the switch on, using two workers, one solver
thread, a one-node/one-second solver profile, a 5 GB address-space limit and a
15-second external cap. Every short-cap failure was replayed on baseline. If baseline
completed, both arms were retried with a 45-second external cap.

- SCIP: 331 attempted, 321 normal returns, 10 cases also resource-limited on baseline.
  The marker reports 161 applicable cases and 119 with an action.
- Discopt: 305 attempted, 283 normal returns after retries, 22 cases also
  resource-limited on baseline. The marker reports 42 applicable cases and 35 with an
  action. Twenty-nine short-cap timeouts completed normally on retry.

There are no unmatched exceptions or crash codes. Resource-limited cases remain
validation limits; they are not counted as completed solves. The
[detailed resource cases](local-checks.json) are retained with the profile. This run
checks bounded execution and invalid/missing-bound paths, not optimality of every
MINLPLib instance.

## Full discopt suite with the switch on

The full suite completed with four workers and the switch on: **18910 passed,
4 failed, 124 skipped, 3 xfailed, 1 xpassed**. Native numerical libraries use one
thread, and each worker has one CPU affinity. Three failures need unavailable
`cyipopt` and are in the
[saved baseline list](../../../solvers/known-test-failures/discopt.txt).

The fourth failure was a worker segmentation fault inside HiGHS
`feasibility_problem` during
`test_1494_piecewise_large_offset.py::test_offset_sweep_against_interp[100000.0-sos2]`.
The exact test passed on the required switch-on rerun: **1 passed**. All 32 solves
reported `applicable=0 acted=0`; the test is a pure MILP. No source change was made
for this non-reproducing failure. There is no persistent new failure, but the native
crash remains part of the validation record.
