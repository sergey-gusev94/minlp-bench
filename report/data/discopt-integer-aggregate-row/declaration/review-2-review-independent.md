# Independent review: Discopt integer aggregate-row cuts

Verdict: **APPROVE** `32625d85c40617f7976871ee53bfb7a08f90db8b`.

Reviewer: `/root/diagonal_attainment`, independent of both implementation authors. The exact reviewed worktree was clean. This review changed no solver source, published nothing and dispatched no benchmark. It approves the mathematics, implementation and local contracts; it makes no performance decision.

## Mathematical review

I read the complete feature, both lazy solve hooks, solve ownership/timing context and committed tests. I re-derived the exact reduction independently. For a normalized chosen row side `q(x) = x^T M x + l^T x + c <= 0`, a positive diagonal pivot gives `r_i = M_pi/M_pp`. Exact tests of all matrix and linear coefficients establish `M = M_pp*r*r^T` and `l = l_p*r`. Positive denominator LCM and numerator GCD scaling give primitive integer weights `w` and positive rational `s` with `r^T x = s*(w^T x)`. Since the referenced coordinates are model-owned declared integer/binary variables, `t = w^T x` is integer. No independent-domain or attainability assumption is used.

Positive denominator clearing reduces the chosen side to `a*t^2+b*t+c <= 0`, with integer `a > 0`. Completing the square gives `(2*a*t+b)^2 <= D`, where `D = b^2-4*a*c`. Negative D is empty; otherwise exact `isqrt(D)` supplies the integer absolute-value bound. I checked that the Python floor-division formulas implement `ceil((-b-k)/(2*a))` and `floor((-b+k)/(2*a))` for all signs. Primitive scaling, signed weights, irrational roots, repeated roots and empty intervals are handled correctly. Convex upper sides and concave lower sides have the correct orientation. Equality retains its source row; an interval is only a necessary implication of a two-root equality.

## Source, publication and solve contracts

The bounded parser captures binary64 constants as exact fractions, validates both operands before zero multiplication, cancellation or power zero can remove a child, and refuses unsupported functions/domains, parameters, continuous factors and ambiguous array operations. Scalar and array coordinates use model identity and the existing exact flat-index resolver, including negative indices. Exact rank-one and linear-alignment tests use no floating tolerance.

Each added row is an implication of one retained source row. Unrelated nonlinear rows, objectives, continuous coordinates, builder rows, decomposition, callbacks and other restrictions remain with the ordinary solve. No full-box optimum proof, whole-model fixing, separate incumbent or independently exact global certificate is published. Coefficients and endpoints are restricted to exactly representable binary64 integers. The mathematical notes correctly distinguish exact source implications from native floating feasibility and certificate semantics.

Both public `Model.solve` and direct `solve_model` hooks run inside the existing ownership scope. The default-off path only reads its environment switch. A per-context/per-model guard prevents duplicate augmentation. The owning scope restores source constraints and other model state on success and exceptions. Named routes, solver options, callbacks and initial-point arguments reach their original functions; native validation still runs. Warm starts, sensitivity requests and explicit `presolve=False` skip the feature. Row-dependent duals, KKT data, infeasibility certificates and POUNCE reports/iterates are withheld after augmentation. The original primal, objective and native bound retain their normal authority.

I reviewed the final correction from `17ced171`: full bound-request extraction honors `presolve=False` both through public `**kwargs` and the direct named argument. Both entrypoints add preprocessing time exactly once and deduct it from the solve time limit. The final tests cover these corrections. The actual outer timing wrapper retains an existing nonzero reported wall time, so adding elapsed preprocessing is required on the direct entry too.

Variable, monomial, expression-depth, arithmetic-bit and total-work caps bound recognition. Accepted arithmetic operands are bounded; denominator products and discriminants are checked; exact integer square root has bounded input. Deadline checks precede publication, with refused sources left to ordinary solving. There is no new dependency.

## Independent validation

- Final targeted command: `PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-aggregate-row/python DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_integer_aggregate_row.py`. All **27 tests passed**; see `reviewer2-tests.log`. The environment reports the known missing pytest-timeout configuration warning; no tests were skipped.
- My separate `reviewer2-oracle.py` constructs **240** signed dyadic three-coordinate rows mixing scalar and two-dimensional array references, including negative indices, shifted aggregates and upper/concave-lower/equality sides. All **82,320** comparisons of returned cuts against a scaled-integer polynomial oracle passed. The oracle uses neither rank factoring nor root calculations.
- The same independent script verifies supported shared-DAG depth refusal, four actual repeated public/direct native solves whose retained equality excludes the interior interval points, row/objective restoration and withheld diagnostics. Both invalid-selector exception paths preserve the source model. See `reviewer2-oracle.log`.
- I checked all four arms of each deterministic off-check record: baseline twice and candidate-off twice agree exactly on status, objective, bound and nodes for four instances. The author confirmed the complete local runner was rerun after the final commit. Exact option `DISCOPT_INTEGER_AGGREGATE_ROW=1` emits one interval on each constructed mixed NL target; ordinary complete solves agree with the independent reference objectives 8, 17 and -18.
- `git diff --check` passed and the exact final worktree had no uncommitted changes.

The refreshed mathematical notes accurately describe the proof, final options/timing behavior, 27-test result and completed source census. The declared affected file is a conservative structural superset of 848 nonlinear/integer headers. Zero source recognitions are reported separately; these 848 names are not claimed activations. The protocol full run and actual activation evidence must determine any speed benefit. Local times are not performance evidence.

No unresolved mathematical, correctness, API, ownership or resource-control blocker was found.
