# Independent review: discopt integer energy

Reviewer: GPT gpt-6.1-sol, independent of implementation and test authors.

Reviewed candidate: `79313220d892c26cfb467429cd772c05d915a4e5` (`feat/integer-energy`).
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: **passed**. No unresolved blocking findings. This is approval of the final code and local qualification, not a performance decision or permission to omit the remaining protocol stages.

## Mathematics and source authority

Write the normalized row polynomial as

`q(x) = c + sum(a_i*x_i^2 + b_i*x_i) + sum(d_ij*x_i*x_j)`.

For every cross coefficient, subtract the nonnegative square
`abs(d_ij)/2 * (x_i + sign(d_ij)*x_j)^2`. Its cross coefficient is exactly `d_ij`. The residual is separable with diagonal coefficient `a_i - sum_j abs(d_ij)/2`. When these coefficients are nonnegative, independently minimizing each residual quadratic over the declared integer interval gives a valid lower bound on the original row. A convex univariate quadratic attains its integer minimum at a clamped floor or ceiling of its rational vertex. A linear residual uses its finite minimizing endpoint; an unbounded decreasing direction declines. Both row orientations for equality are valid contradictions. The proof requires a lower bound strictly above the binary64 value of `1e-6`; zero and smaller positive margins do not publish infeasibility.

The parser reads current ordinary `Constraint` bodies, senses, variable identities, and declared boxes. These rows are globally imposed. Additional builder rows, disjunctions, lazy constraints, or an unsupported objective cannot make an already impossible global row feasible. Conditional rows are not promoted into this collection. The implementation does not use a cached QP extraction, inferred model class, stale source file, or post-reformulation bounds as certificate authority. Constants are captured as exact rational values of their stored binary64 data, rather than decimal approximations or rounded expanded coefficients.

Scalar identity and full-rank integer indexing are checked, including negative indices. Unknown or foreign variables, broadcasting, unsupported functions, live Parameters, and undefined divisions decline. Both operands are inspected before multiplication or exponent simplification, so an unsupported function cannot disappear under multiplication by zero. The proof checks integrality only for variables still involved in the residual; unrelated continuous variables are harmless. Discarded graph squares remain nonnegative regardless of those unrelated variables.

## Resource limits and integration

The DAG parser memoizes by node identity and has no recursive Python traversal. Its fixed work budget is charged before polynomial Cartesian products and summation-child allocation. Variable, row, term, and rational bit caps bound admitted work. Exact edge weights and diagonal accumulation now enforce the bit cap as well. A spent solve budget prevents launching the optional pass; an admitted pass uses fixed work caps, rather than a wall-clock interruption inside a proof. All declined rows leave the model unchanged, and later rows can still supply a certificate while budget remains.

The final hook runs only with the switch on, presolve enabled, default global solver and default NLP selectors, no explicit MILP/NLP-BB selection, no callbacks, no decomposition, no extra options, the default GDP method, and remaining solve budget. Existing solver/backend/branching/GDP validation occurs before it. Explicit route controls therefore keep their normal paths. The returned result contains infeasibility, a presolve route and termination, zero nodes, no invented objective or bound, and the exact rational lower bound in statistics.

The flag defaults off. Its field is appended after all pre-existing `SolverTuning` initializer fields, preserving existing positional argument meanings. Off mode reads the switch without inspecting source expressions.

## Findings resolved during review

- The independent mathematical review identified missing bit checks during graph-square accumulation and a summation allocation before its budget check. These were corrected in `24002b93`; I reviewed the correction and the rational-denominator regression.
- I reproduced a compatibility regression at `eb946f41`: `SolverTuning(False)` disabled `node_numerical_dual_bound` in the baseline but silently left it enabled in the candidate because the new field was inserted first. `586705e2` appends the field and adds a positional-constructor regression, resolving this finding.
- A campaign-wide route audit requested conservative treatment of explicit engine selection. `79313220` adds guards for these selectors and all callback types, with real solves proving the hook does not supersede explicit routes.

## Independently reproduced checks

From the feature worktree, using the matching baseline Rust extension and feature Python source:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-energy/python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_integer_energy.py
```

Result on the final candidate: **33 passed**. The only warning is the unavailable pytest timeout configuration option. `git diff --check` passes.

I independently built 200 small original-DAG integer quadratic rows with mixed coefficient signs and compared certificates with complete enumeration over `[-2,2]^n`, using random seed `64319`. The recognizer produced 23 certificates; every lower bound was positive and no greater than the enumerated true minimum. Additional probes verified refusal of conditional rows and live Parameters after value changes, and that presolve-off and a zero time budget do not invoke the pass. A pre-final callback probe also confirmed that an impossible global row cannot create an unsound callback certificate; the final hook conservatively excludes callbacks altogether.

With the exact planned setting `DISCOPT_INTEGER_ENERGY=1` and concurrent cross disabled, independently solved all six original targets again on the final candidate:

| Instance | Exact row lower bound | Result |
| --- | --- | --- |
| ball_mk3_10 | 7378697629483009/73786976294838206464 | certified infeasible |
| ball_mk3_20 | 3689348814739457/36893488147419103232 | certified infeasible |
| ball_mk3_30 | 3689348814740479/36893488147419103232 | certified infeasible |
| ball_mk4_05 | 1 | certified infeasible |
| ball_mk4_10 | 1 | certified infeasible |
| ball_mk4_15 | 1 | certified infeasible |

Every target uses the exact-energy presolve route, has zero nodes, and has no objective or bound. The mk3 margins are approximately `1e-4`, comfortably above the certificate threshold.

I independently repeated baseline/candidate-off comparisons on `alan`, `nvs03`, and `prob03`, verifying loaded-code markers in separate isolated processes. With deterministic mode, concurrent cross disabled, one thread, 20-node limits, and nonbinding 300-second time limits, status, objective, bound, and node count match exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | --- | --- | --- |
| alan | optimal | 2.925 | 2.9249999996590272 | 13 |
| nvs03 | optimal | 16.0 | 16.0 | 3 |
| prob03 | optimal | 10.0 | 9.999999999989 | 7 |

The supplied `local-checks.json` additionally records two repetitions per build. The final guard corrections affect enabled mode only; final tests cover the disabled source-inspection contract.

## Decision-run and report limits

Local checks support no timing claim. The frozen baseline already reports these ball targets infeasible; the new route may save setup work but does not automatically add solved instances. Frozen self-comparison data labels `ball_mk4_15` infeasible but unverified: `ref_primal` is empty and `ref_dual` is `58.828859`. That finite reference lower bound is compatible with infeasibility; no known finite feasible point conflicts with the exact proof. The existing unverified classification means the reference lacks recorded infeasibility. I checked the CSV header and row after the author corrected my earlier misreading of the lower bound as an objective.

Declare the affected subset by the admitted global integer-quadratic row structure and final route guards before the decision run. The proof is sufficient, not complete: indefinite residuals, unsupported source expressions, arithmetic caps, and weak or sub-tolerance bounds can decline even for an infeasible model. No future runtime benefit or full-set correctness result is inferred from this review.
