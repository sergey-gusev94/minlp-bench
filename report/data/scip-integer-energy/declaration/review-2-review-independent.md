# Independent whole mathematical and final code review

Reviewer: `/root/integer_energy/math_review`, independent of the implementation author.

Final reviewed commit: `9c08daddb3882bd4403ae370ff2480171a8a1e6b`, branch `feat/integer-energy`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Reviewed implementation SHA-256: `7fc49cdf597a81df6e05b02bfd0e34be604a2549ea6ef05303cddee64ae4e043` for `src/scip/presol_integerenergy.cpp`. The worktree was clean when this binding was checked.

Verdict: **approved for protocol benchmarking, with no remaining finding in the reviewed scope**. This reviewer was not selected as the specifically required `gpt-6.1-sol` reviewer; the protocol needs that separate review receipt. This is a correctness review, not evidence of solve-speed improvement.

## Complete theorem review

For a row polynomial

`q(x)=c+sum_i(a_i*x_i^2+d_i*x_i)+sum_{i<j}b_ij*x_i*x_j`,

subtract `abs(b_ij)/2*(x_i+sign(b_ij)*x_j)^2` for every cross monomial. The exact remainder is `c+sum_i(r_i*x_i^2+d_i*x_i)`, where `r_i=a_i-sum_j abs(b_ij)/2`. When every `r_i>=0`, dropping the squares preserves a lower bound. For `r_i>0`, the global integer minimum is the smaller exact value at `floor(-d_i/(2*r_i))` and the next integer. A zero quadratic and zero linear coefficient contributes zero; a negative quadratic or a nonzero linear term with zero quadratic refuses this unrestricted bound.

The sum of these minima is valid over all integer points. Ignoring coordinate bounds is a relaxation and cannot invalidate the bound. If the result exceeds a finite upper side by more than the current SCIP feasibility tolerance, the row is impossible. Negating the polynomial handles a finite lower side. Extra constraints, extra columns and the objective cannot repair an impossible nonmodifiable source row. No objective value, incumbent, or finite objective bound is fabricated.

Cross coefficients are single monomial coefficients, not off-diagonal entries in a symmetric `x'Qx` representation. The implementation uses this convention consistently.

## Complete code scope

Reviewed the entire presolver, header, Makefile/CMake and default-plugin registration, integration regression suite, and C++ arithmetic/source-work suite. Checked original-expression authority; explicit integrality in both original and transformed variables; original and live row checked/enforced status; live active/enabled/nondeleted/nonmodifiable status; signed row sides; exact binary64 conversion; mantissa and exponent bounds; arithmetic refusal; integer division; comparison sign/zero cases; expression grammar; unsupported children under zero multipliers; source DAG memoization; charged coefficient work; bounded recursion, variables, terms and original rows; and default-off immediate return.

High-level nonlinear-handler expression and side setters are restricted to problem stage, but PUBLIC generic expression setters can mutate a live attached transformed expression. The final feature therefore proves TWO contradictions independently: the retained original row and a fresh capture of the current live nonlinear row using its own finite sides and explicit integral variables. The second capture has a fresh memo and shares the same total work allowance. It does not infer semantic identity from pointers, row correspondence, or high-level setter restrictions. The current live contradiction is sufficient to prevent cutoff of the author's feasible mutated-row counterexample.

## Findings and fixes re-reviewed

- Earlier revision `0e98c5c0eb` could overflow the exponent through repeated constant squares. The final arithmetic limits nonzero normalized exponents to [-4096,4096], validates constructors and arithmetic inputs/outputs, and refuses normalization beyond the bound. Accepted exponent sums are bounded before any integer addition can overflow. Nested-square and exponent-endpoint regressions cover the defect.
- Earlier source work accounting did not cover shared DAG expansion and all coefficient payload operations. The final code memoizes exact source polynomials and charges memo copies, scaling, merging, side copies and lower-bound work before execution. Shared-DAG and large constant-sum regressions cover these boundaries.
- This review identified that original checked/enforced flags alone did not cover live transformed flag changes. The final code requires both transformed flags as well, with separate unchecked and unenforced live-row regressions.
- The initial higher-priority test presolver was registered after transformation, causing a teardown error despite a Criterion PASS summary. The failed log is retained as `tests-liveflag-registration-failed.log`; the fixture now registers in problem stage. Final native tests were independently rerun and produced no error diagnostic.

## Independent checks and observed evidence

Final native commands, independently run against the final source-equivalent build:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-energy/build/tests/presol/unittest-presol-integerenergy --jobs=1
/home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-energy/build/tests/presol/unittest-presol-integerenergy_arithmetic --jobs=1
```

Both exited zero: **7 integration groups passed** and **4 arithmetic/source-work groups passed**, with no failure, crash or error diagnostic. The integration groups contain 16 model solves; this is separate from the four kernel groups.

Independently extracted the current bounded dyadic implementation into `/tmp/minlp-energy-review/test-current.cpp`, compiled with `-fsanitize=undefined -fno-sanitize-recover=all`, and compared 48,000 generated arithmetic operations with a Python `fractions.Fraction` oracle. Inputs included zero, signed cap endpoints, broad exponents and +/-4096, +/-4097, +/-8192 boundaries. Every accepted result agreed exactly: 6,228 comparisons, 1,821 sums, 2,124 products and 659 floor quotients. Refusal is allowed by the bounded arithmetic contract. UBSan produced no finding. The later live-row flag guard does not change this arithmetic.

Independent original-DAG rational calculations established lower bounds approximately 1e-4 on all three `ball_mk3_*` models and exactly 1 on all three `ball_mk4_*` models. A separate 600-case rational quadratic check never exceeded the fully enumerated integer optimum. Exact fractions are retained in the companion discopt review receipt.

Inspected and programmatically checked `local-evidence.json`: all six declared target models activated and returned infeasible; all five off-check instances had four identical result records (two baseline, two default-off candidate), including status, objective, bound, node count and every recorded LP iteration count. None activated in the off-check. Settings use one LP thread, one total solver thread, ten nodes and a nonbinding 600-second limit. Those runs are the author's evidence, separately checked here; they are not new timing claims.

## Limits

The graph-square test is sufficient and incomplete. Bounds are deliberately unused. Bounded dyadic arithmetic can refuse useful rows; no small-denominator approximation is substituted. Recognition and refusal cost need the server run. Existing numerical solver tolerances and reference-data limitations remain separate from exact row infeasibility. No prior prototype performance result is attributed to this implementation.

This final receipt supersedes the earlier scoped review bound to source hash `ac45a9c18c746c12a775c314c2c860eb67289f030f2a1ef8117de32c8de6e05e` and the earlier commit `daef95a826468d54f67f3c0ee77f4d5ef1dd6676`.

## Additional source-authority defect and final correction

The author independently demonstrated that the legal public generic `SCIPsetConstantExprSum` setter can change a transformed attached row while the retained original expression is unchanged. On the example original row `x(x-1)+y(y-1)<=-1/4`, changing the live sum constant to -1 makes the live row feasible. Revision `4feb30b7` incorrectly cut it. That approval was withdrawn immediately; the obsolete receipt is retained in `review-independent-4feb-superseded.md`. The initial assumption about all public mutation APIs being problem-stage-only was wrong.

Final commit `9c08daddb3882bd4403ae370ff2480171a8a1e6b` factors the existing exact row-side logic into `rowContradiction`, first proves the original contradiction, then creates a NEW Capture and proves a contradiction in the current live row's own expression and sides. It also verifies the live handler is nonlinear. The same shared 50,000-work allowance covers both proofs. Failure of either capture, arithmetic, integrality or contradiction refuses the cutoff. Independent scoped review found the corrected authority argument sound; no semantic-equality assumption remains.

The new public-setter regression and the complete native suites were independently run on the final source-equivalent build: 7 integration groups plus 4 kernel groups passed with no error or crash. The author's full reproduction now reports ON optimal objective 0, matching OFF. All six actual target activations and all twenty off-check solves were repeated by the author and their complete result identities independently checked here. This receipt supersedes every earlier integer-energy SCIP approval.
