# Independent review: discopt exact Boolean optimization

Reviewer: GPT gpt-6.1-sol, independent of implementation and test authors.

Reviewed candidate: `4dc4335f362113e7dd4ed5a9726743d08da84e01` (`feat/boolean-exact`).
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: **passed**. The complete code, mathematical argument, tests, and local qualification have no unresolved blocking finding. Three resource-control findings were corrected during this review. No performance decision follows from this approval.

## Mathematical certificate

Exact polynomial capture interprets stored finite binary64 constants as rationals and reduces repeated Boolean factors by `x_i^k=x_i`. This identity is restricted to the admitted integer domains contained in `{0,1}`. Fixed coordinates are substituted by their declared integer value. The one permitted continuous objective auxiliary cannot acquire Boolean idempotence. Unsupported nodes and both operands are inspected before cancellation, including zero factors and zero powers; live Parameters and undefined divisions decline.

For quadratic objectives, writing `s_i=2*x_i-1` gives the implemented Ising field `H_i=2*a_i+sum_j q_ij` and couplings `J_ij=q_ij`. If `abs(H_i)>sum_j abs(J_ij)`, flipping a violating spin strictly lowers the objective. If `abs(J_ij)>abs(H_i)+sum_(k!=i,j) abs(J_ik)`, flipping a violating endpoint strictly improves that edge despite the worst possible change elsewhere. Thus the fixed-spin and equality/complement substitutions retain every minimizer. The comparisons are strict, the signs are correct, substitutions combine coefficients exactly, and reverse replay restores the original coordinates. Higher-degree objectives skip these quadratic reductions.

The factor-elimination kernel is complete. Each monomial starts as a factor with its exact value on every Boolean scope assignment. Eliminating a variable replaces all containing factors by their exact two-way minimum over that variable at every complete neighboring assignment. The remaining factors do not depend on it, so each elimination preserves the global minimum. Minimum-degree ordering affects cost, not validity. The Gray-code projections maintain the correct table-bit positions, including a pivot gap in a previously generated factor. Reverse traceback and reverse reduction replay recover an attainer; an independent evaluation of the original integer polynomial must equal the computed minimum.

An unconstrained objective minimum is a valid lower bound for a constrained minimization problem. The implementation publishes it only when the reconstructed attainer satisfies every original scalar polynomial row exactly. An infeasible attainer causes refusal, never an infeasibility claim or a fixing in the ordinary model. This also safely handles cases where another equally optimal feasible attainer exists but the chosen one is infeasible: they decline.

The optional free continuous objective variable is restricted to a linear objective with one binding defining row. The derivative sign checks select exactly the bounded direction for minimization or maximization. Substitution transports its coefficient, objective offset, and sense exactly. The reconstructed auxiliary, every original row, and final objective are checked before publication. Original-coordinate values and objective must be exactly representable as finite binary64; sentinel-sized objectives are refused. The new closed provenance value `exact_search` correctly identifies this completed proof and attainer.

## Source authority and integration

The method captures current model expressions, variable identities, boxes, objective sense, and every ordinary row. It refuses builder-only objectives/rows, declared logic, and unlowered complementarity, so hidden model components cannot disappear from the proof. Foreign references and nonscalar indices decline. It does not reuse a stale source-file proof or install partial objective-optimal fixings after a transformation. Full ordinary objective and incumbent checks remain in the public solve wrappers.

The hook sits after existing selector validation and excludes explicit solver/MILP/NLP-BB selection, nondefault NLP backends, tree selectors, callbacks, extra options, and nondefault GDP routes. Its enabled allowance is within the whole-solve deadline, at most 0.5 seconds and five percent of the requested time. A refusal returns no result and leaves the model unchanged. Default-off execution reads its environment switch without importing the optional module. No `SolverTuning` fields were added, so there is no positional-constructor compatibility change.

## Resource findings and corrections

1. The initial source-validation walk memoized nodes but queued repeated summation children without charging edges or bounding pending storage. I reproduced **59,941** queued references with only 70 work units remaining using 60 shared 1,000-way sum layers. The final code charges child edges before queuing, returns the existing term list rather than copying it, caps pending frames, and distinguishes active nodes from completed nodes to reject cycles.
2. Exact original-row evaluation used an unchecked rational sum. A ten-variable chain objective with nine individually admitted divisors `float((2**52-2*i-1)*2**200)` produced a **663-bit** residual denominator despite the 512-bit allowance. The final evaluator charges each term and checks every rational accumulator. Auxiliary products, divisions, scaling, and accumulated constants also enforce the cap. This resource case now declines without a partial result.
3. Building factor adjacency charged one unit per factor despite constructing a clique on its full scope. The final code refuses initial scopes above `frontier+1` before that work and charges scope-squared work before clique construction. No useful admitted solve is lost by this early refusal: a larger initial scope cannot meet the frontier limit, and high-degree terms already disable quadratic reduction.

The corrective diff and four new regressions resolve these findings. Remaining table, frontier, term, coefficient, work, and storage bounds are conservative refusals. The allowance is polled rather than preemptive; a bounded inner operation can cross a deadline poll. No unbounded shared-DAG expansion remains in the admitted path.

## Independent verification

Ran on the final SHA with the matching baseline native extension:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-boolean/python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_boolean_exact.py python/tests/test_1244_bound_valid.py
```

Result: **46 passed, 49 deselected**: all 31 feature tests and 15 selected existing bound-contract tests. The only warning is the unavailable pytest timeout configuration option. The committed feature suite includes 240 exhaustive kernel comparisons and covers strict/tied dominance, traceback, small-frontier chains, source cancellation and domains, fixed coordinates, auxiliary signs/scaling/senses, side-row rejection, builder refusal, budgets, provenance, default-off behavior, and explicit-route preservation.

Independently tested 240 original-DAG rational-dyadic Boolean models using seed `842773`, including random side rows, fixed coordinates, offsets, and both objective senses. Complete constrained enumeration found 235 feasible models. The optional method returned 163 certificates, 83 minimization and 80 maximization; every reported objective, bound, and original witness matched the exact constrained optimum. This probe preceded the resource-only correction; its small scopes and rational coefficients lie well inside the corrected limits.

Independently reran all six real target activations on the final SHA using the exact planned `DISCOPT_BOOLEAN_EXACT=1`, deterministic mode, concurrent cross disabled, one thread, a 10-node limit, and a nonbinding 600-second limit:

| Instance | Objective and bound | Nodes |
| --- | --- | --- |
| autocorr_bern20-03 | -72 | 0 |
| autocorr_bern20-05 | -416 | 0 |
| autocorr_bern25-03 | -92 | 0 |
| autocorr_bern20-10 | -2936 | 0 |
| autocorr_bern25-06 | -960 | 0 |
| autocorr_bern30-04 | -324 | 0 |

Every result is optimal, uses `exact_search`, records activation, and passes independent `verify_point` on the original model.

Independently repeated baseline/candidate-off pairs on four instances, verifying loaded-source markers in isolated processes. Status, objective, bound, and nodes match exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | --- | --- | --- |
| autocorr_bern20-03 | optimal | -72 | -72 | 1 |
| autocorr_bern20-05 | feasible | -416 | -1896 | 10 |
| autocorr_bern25-03 | optimal | -92 | -92 | 1 |
| nvs03 | optimal | 16 | 16 | 3 |

All reported off-check points pass `verify_point`. The author records two repetitions per build and reran them after the resource correction, which only changes the enabled module. `git diff --check` passes and the final worktree is clean.

The prospective source-only cohort remains 114 instances after the correction. It is independent of optimization outcomes, frontier success, attainer feasibility, and measured gains. Dense or expensive cases may decline after charged overhead; all full-set side effects still need the protocol decision run. The local checks support correctness and activation, not timing claims.
