# Discopt exact integer quadratic feature

Ready for the root campaign's required reviews and decision run. Nothing has been pushed or merged.

- Repository worktree: `/home/sgusev/worktrees/minlp-discopt-integer-quadratic`
- Branch: `feat/integer-quadratic`
- Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`
- Commit: `be321d7d363e479be17501eb2e7cc208d78f958b`
- Candidate options: `DISCOPT_INTEGER_QUADRATIC=1`
- Default: off (`0`). The disabled integration only reads this environment switch.
- Native extension: unchanged. Tests use freshly compiled baseline extension from `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv`, with branch Python sources selected through `PYTHONPATH`.

## Method and derivation

`docs/dev/integer-quadratic.md` contains the complete derivation and limits. For signed minimization objective q(x)=x^T Q x+b^T x+c, exact LDL factorization Q=L D L^T with positive pivots proves positive definiteness. Solve Q u=-b/2 and set m=c+b^T u/2. Then q(x)=m+sum_i D_i (x_i-u_i+sum_{j>i} L_ji(x_j-u_j))^2.

The first feasible point among clipped coordinate floor/ceil combinations around u supplies an incumbent v. Search descends from the last coordinate. For conditional center a/b and remaining squared radius r/s, integer coordinate candidates obey |b*x_i-a| <= isqrt(floor(b*b*r/s)). This yields an exact containing interval without floating square roots. Search visits all candidates whose exact accumulated squared terms are strictly below v-m. Every improving full point is tested against every original row; improving feasible points reduce the radius. Since each omitted squared term is nonnegative, a completed search excludes every better feasible integer point. Equality ties require no further visit because a feasible incumbent already exists. Maximize by negation. No convexity assumption is needed for the constraint rows.

Source capture checks scalar integer/binary variables, exact dyadic coefficients, supported degree-at-most-two grammar, complete rows, builder/GDP/logical exclusions, and nonempty finite integer boxes. Parsing both children before algebraic cancellation rejects hidden domain restrictions such as `0*log(x)`. Source descriptor and all captured polynomials are captured again and compared before publication. Neither a seed refusal nor resource refusal makes any feasibility/bound claim.

The result rounds the original-sense objective outward as a primal value and the exact optimum outward in the opposite direction as a dual bound. Nonfinite/sentinel-scale pairs and pairs outside requested gap tolerances decline. Bounds carry `bound_source="exact_search"`, shared with the campaign's other complete finite methods. This is an additive provenance value, not a tuning field.

The hook preserves explicit solver/tuning/callback choices and rejects all nondefault algorithm arguments by comparing the received arguments to the authoritative solve signature. Budget, thread and deterministic controls are allowed. `incumbent_time_extension` is included among budget controls because Model.solve supplies it internally on its normal default path; the exact producer uses only the existing remaining time_limit. Optional import/setup is charged to that solve clock.

## Targeted tests

Commands run from the worktree:

```
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-quadratic/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_integer_quadratic.py -q
ruff check python/discopt/_relax/integer_quadratic.py python/tests/test_integer_quadratic.py
ruff format --check python/discopt/_relax/integer_quadratic.py python/tests/test_integer_quadratic.py
git diff --check
```

All 19 tests passed. One existing environment warning says pytest's configured `timeout` option is unknown because pytest-timeout is not installed in this venv. No test failed. Lint, formatting and whitespace checks passed. `pytest.txt` preserves the final output.

Tests compare exact search to exhaustive finite domains, including quadratic rows and both objective senses; check original-row changes to the optimum; refuse unsupported domains/builder rows/nonpositive pivots; check outward reporting and strict-zero gap requests; exercise operation/time refusal, source mutation, explicit invalid selector validation, explicit tuning preservation, and no feature import while switched off.

An independent delegated mathematical/code review found and corrected explicit-option bypasses, sentinel/nonfinite publication and time-accounting details. Final receipt: `review/review.json` (see directory for exact filename). Reviewer additionally ran 1,000 rational SPD problems of dimensions 1-4 with nonuniform boxes and random affine rows: 864 complete exact optimum/witness matches against exhaustive enumeration, 136 safe seed refusals, no incorrect results. This developmental review does not replace the root campaign's mandated two independent pre-server reviews.

## Real target activation

`activation.py` runs `model.solve(time_limit=60, threads=1)` with the exact candidate string and the harness's single-thread environment. Command:

```
env -u DISCOPT_DETERMINISTIC DISCOPT_INTEGER_QUADRATIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-quadratic/python nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/integer-quadratic/discopt/activation.py
```

All three return certified optimal, zero B&B nodes, `algorithm_route="integer-quadratic"`, and `integer_quadratic/closed=1`:

| Instance | Objective | Bound | Completed search leaves | Counted operations |
| --- | ---: | ---: | ---: | ---: |
| nvs18 | -778.4 | -778.4000000000001 | 12 | 8114 |
| nvs23 | -1125.1999999999998 | -1125.2 | 44 | 37317 |
| nvs24 | -1033.1999999999998 | -1033.2 | 40 | 52218 |

The exact feasible witnesses and complete records are in `activation.jsonl`. These runs support activation/correctness, not speed claims.

## Off-check

`check_instances.py` repeats each of nvs03, nvs04, nvs06, nvs08 and nvs10 twice with deterministic=True, threads=1, time_limit=300 (nonbinding), max_nodes=5, DISCOPT_MILP_CONCURRENT_CROSS=0, and the feature switch 0. The existing convex-kernel route on nvs10 reports 22 nodes despite the outer node limit; both arms follow it identically and terminate without binding the time budget.

Baseline command uses the fresh baseline Python with `-I`; branch command uses the same interpreter/unchanged extension with branch PYTHONPATH. Single-thread OMP/OPENBLAS/MKL environment and nice15 applied to both. Commands are in the transcript and the script documents exact solve arguments. Both repetitions within both builds and all four compared fields (status, objective, bound, nodes) match exactly on all five instances. `off-baseline.jsonl`, `off-feature.jsonl` and `off-check.json` preserve this evidence.

## Affected subset declared before the decision run

All full-set instances whose original source has 1-10 scalar declared integer/binary coordinates, finite nonempty integer boxes with bounds within [-1e6,1e6], at most16 supported quadratic rows, and a supported quadratic objective positive definite in the signed minimization direction. This includes candidates that later fail seed/resource admission. The subset is independent of measured improvements.

The independent exact Schur-complement census (`census.py`, `affected.json`, `affected.txt`) identifies15 instances:

nvs03, nvs10, nvs11, nvs12, nvs13, nvs15, nvs17, nvs18, nvs19, nvs23, nvs24, st_miqp1, st_test6, st_testgr1, st_testph4.

## Limits

The producer caps n at10, original rows at16, bounds at1e6 magnitude, rational bit lengths at4096, counted work at200000, and optional work at0.5 seconds within the remaining solve budget. It does not expose partial frontier bounds. A nearby feasible seed is required. It neither proves general constrained infeasibility nor handles semidefinite/indefinite objectives, array variables, or degree>2 source expressions. Earlier Model.solve routes can finish before reaching this optional solve_model hook. Full-library effects and outcome remain unmeasured until the protocol server decision run. No existing study timing is reused as a fresh result.
