# Independent review: SCIP integer energy

Reviewer: GPT gpt-6.1-sol, independent of implementation and test authors.

Reviewed candidate: `9c08daddb3882bd4403ae370ff2480171a8a1e6b` (`feat/integer-energy`).
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Implementation SHA-256: `7fc49cdf597a81df6e05b02bfd0e34be604a2549ea6ef05303cddee64ae4e043`.

Verdict: **passed**. The complete mathematical argument, production code, lifecycle guards, tests, and local qualification have no unresolved blocking finding. The confirmed original/live source-authority blocker at `4feb30b7` is fixed in the reviewed candidate by requiring an independently proved current-row contradiction as well. This approval does not establish a performance gain.

## Mathematical proof

For `q(x)=c+sum_i(a_i*x_i^2+d_i*x_i)+sum_(i<j)b_ij*x_i*x_j`, subtract the nonnegative square `abs(b_ij)/2*(x_i+sign(b_ij)*x_j)^2` for each cross monomial. The exact remainder is `c+sum_i(r_i*x_i^2+d_i*x_i)`, with `r_i=a_i-sum_j abs(b_ij)/2`. The implementation consistently uses single cross-monomial coefficients, rather than confusing them with symmetric matrix entries.

When each residual diagonal is positive, its univariate quadratic has its global integer minimum at the floor or ceiling of `-d_i/(2*r_i)`. A zero quadratic with zero linear term contributes zero. A negative diagonal or nonzero unbounded linear residual declines. Summing these exact minima gives a lower bound over all integer points; ignoring declared coordinate bounds is a relaxation and cannot make the lower bound too large.

If that bound exceeds a finite upper row side by more than the current SCIP feasibility tolerance, the row has no feasible integer point. Negating the polynomial and lower side proves the opposite row orientation. The strict tolerance margin is stronger than mathematical positivity and preserves tiny numerical-gap controls. A contradiction in one genuinely imposed nonmodifiable row suffices: extra rows, columns, objectives, and incumbent callbacks cannot supply a feasible point satisfying an impossible row. No whole-model optimizer or feasible witness is needed, and the plugin publishes no invented finite objective bound or variable fixing.

## Source and lifecycle authority

The parser reads retained original nonlinear syntax and sides afresh, rather than trusting a rounded quadratic extraction or cached file. Every expression child is inspected, including children beneath zero coefficients. Only values, owned original variables, sums, products, and actual squares are accepted; unsupported domains decline. Original variables must have explicit binary/integer types, and corresponding live transformed variables must retain explicit binary/integer types. Weak implied integrality cannot authorize this proof.

Both original and transformed owning rows must remain checked, enforced, nondeleted, nonmodifiable, and handled as nonlinear rows. The transformed counterpart must exist, be enabled, and be active. These checks prevent a deleted original-constraint table entry or disabled conditional row from supplying a certificate. The final code then independently captures and proves a contradiction from the current transformed expression, its own finite sides, and its own explicitly integral variables. Both original and current contradictions are required. The two captures and lower-bound passes share the fixed work allowance. A deleted/upgraded or unsupported current counterpart declines. No original-variable optimum fixing is transported into a transformed model.

This additional proof resolves a real finding. `SCIPchgLhsNonlinear`, `SCIPchgRhsNonlinear`, and `SCIPchgExprNonlinear` reject calls outside problem stage, but the public generic `SCIPsetConstantExprSum` has no equivalent restriction. After my source-authority question, the author reproduced an original integer row `x^2-x<=-0.25`, then changed the attached transformed sum constant to `-1`. The current row is feasible. At `4feb30b7`, switch-off found objective zero while switch-on falsely reported infeasible from the retained original row. The failed log is retained as `liveexpr.on-before-fix.log`. I reviewed the complete correction and independently reran the full repro: both modes now solve optimally with objective zero and no feature activation. The committed regression additionally exercises this mutation with other presolve proofs disabled. Original and current contradictions can use different algebraic forms; requiring two independently valid contradictions avoids trusting a stale correspondence or rounded coefficient comparison.

## Exact arithmetic and bounded work

Each finite binary64 literal is converted exactly with `frexp` to a dyadic mantissa and exponent. No decimal rational approximation enters the certificate. Normalized nonzero mantissas are bounded by `2^60`, exponents by `[-4096,4096]`. Construction and every arithmetic result validate these bounds. Addition checks alignment shifts and signed magnitude before evaluating the sum. Multiplication checks the product before multiplication, and bounded input exponents make their integer sum safe before its range check.

Comparison handles signs and zeros separately; equal leading-bit positions imply its unsigned alignment shifts fit. Floor division uses bounded aligned integers and corrects negative truncated division by one when needed. An accepted floor has magnitude at most `2^60`, so `floor+1` and the two-candidate loop cannot overflow. Edge half-weights and doubled vertex denominators also validate exponent endpoints before use. Arithmetic refusal provides no certificate.

Capture memoizes complete exact polynomials by expression identity. Source visits, cached payload copies, sum scaling/merging, side copies, and lower-bound passes consume work before execution. Recursion depth, variables, polynomial terms, original rows, and total capture work have fixed bounds. Shared DAGs cannot trigger exponential re-expansion; cycles terminate by the depth cap. Temporary or failed expansion never mutates the source model. The bounded pass is not a preemptively interrupted wall-clock algorithm.

Registration is independent of PaPILO, both build systems include the plugin, and the copy callback uses standard plugin registration. Default-off execution reads its switch and returns before source inspection or allocation. The corrected C++ arithmetic test target is included by CMake.

## Independently reproduced checks

Ran both final matching-library CTest targets:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-energy/build -R '^unittest-presol-integerenergy(_arithmetic)?$' --output-on-failure
```

Both pass: **seven integration groups containing 16 model solves, plus four arithmetic/source-work groups**. Coverage includes literal dyadic weights, signed graph edges, lower-side contradictions, continuous/feasible/indefinite controls, tolerance-sized gaps, non-half-integral centers of both signs, disabled/unchecked/unenforced live rows, the attached transformed-expression mutation, exponent endpoints, nested constant squares, shared DAGs, and coefficient work refusal.

Independently reran the four current-source boundary groups compiled with undefined-behavior sanitization: all pass without a diagnostic. I also verified that the arithmetic block in `/tmp/minlp-energy-review/test-current.cpp` exactly matches the reviewed production source, then independently submitted **8,000** generated operations using seed `906317` and compared every accepted result with Python `fractions.Fraction`. Exact matches were observed for **1,828 comparisons, 511 sums, 987 products, and 464 floor quotients**; bounded refusals were allowed. No sanitizer diagnostic appeared. The other independent review additionally records a separate 48,000-operation oracle panel.

Independently reran all six original targets using the exact planned `presolving/integerenergy/enabled=TRUE`, explicit single-thread settings, a ten-node cap, and a nonbinding 600-second limit. `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`, `ball_mk4_05`, `ball_mk4_10`, and `ball_mk4_15` all activate and finish infeasible at zero nodes. These are the same source rows whose exact rational lower bounds are approximately `1e-4` for mk3 and one for mk4. SCIP's displayed `+1e20` objective/bound values are its infeasibility sentinels, not finite certificates.

Independently reran one baseline and one candidate-default-off solve for every off-check instance. Status, objective, bound, nodes, and every recorded LP iteration category match exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | --- | --- | --- |
| ball_mk3_10 | infeasible | infeasibility sentinel | infeasibility sentinel | 0 |
| ball_mk4_05 | node limit | no incumbent | -2.60553415991722 | 10 |
| nvs01 | node limit | 14.4198981 | 9.04309413567111 | 10 |
| nvs18 | node limit | -778.4 | -782.645550354020 | 10 |
| nvs23 | node limit | -1124.06741004150 | -1130.58959155392 | 10 |

No off solve activates the plugin. The author records two repetitions per build, also rerun after the final correction. The baseline executable is the same source snapshot independently checked in my SCIP Boolean review: all 1,411 tracked `src/` files match the frozen baseline. The final rerun candidate reports Git hash `9c08daddb3`, matching the reviewed clean commit and source digest. `git diff --check` passes.

## Resolved earlier defects and limits

The final code contains the corrections from the earlier independent audit: bounded exponent growth, complete source-work charging and memoization, and both live checked/enforced guards. It also resolves the confirmed live-expression mutation blocker through the independently proved current-row contradiction. All corresponding regressions were independently rerun. No unresolved finding remains at the reviewed commit. This final approval supersedes the blocking receipt for `4feb30b7`; that revision must not be treated as approved.

The graph-square condition is sufficient and incomplete. Declared bounds are intentionally unused, and finite mantissa, exponent, grammar, and work allowances may reject useful rows. Recognition and refusal overhead still need the full benchmark. The prospective affected definition is algebraic and fixed before timing. No old prototype timing, local elapsed time, or local activation count establishes a server gain or replaces the protocol correctness gate and final decision.
