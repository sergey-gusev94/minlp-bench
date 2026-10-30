Zero coefficients, cancellation, exponent zero and nonlinear-row cleanup can erase an expression's domain. At `x=0`, `(x^(-1))^0` is invalid under SCIP's native child-first evaluator, yet the original solver reports an optimum of one and rejects its solution in the original problem. Retaining the reciprocal domain makes this model infeasible. Likewise, minimizing `x+y` over `x,y` in `[-1,1]` with `sqrt(x+y)<=10` has exact optimum zero; original Release reports the invalid optimum minus two. The domain-preservation problem is reported in [upstream issue #255](https://github.com/scipopt/scip/issues/255).

Write `D(E)` for the real domain of an expression and all its descendants. Then `0*E` and `E-E` equal zero on `D(E)`, while `E^0` equals one on `D(E)`. This PR keeps those obligations in a coefficient-zero product, using `1+0*E` for exponent zero when needed. Square root and entropy retain their valid zero endpoint; logarithms and reciprocal poles exclude it. Finite-child `0^0` retains SCIP's existing value-one convention. The strict `u*log(u) -> -entropy(u)` rewrite requires a positive-argument proof because entropy's extension at zero is outside the original logarithm's domain.

The complete change covers the retained representation and its consumers:

- Zero products retain locks in both directions, propagate child domains, reject output intervals excluding zero, and provide constant-zero estimators. Invalid constant fractional powers remain expressions for domain propagation.
- A conservative query checks every descendant using literal values or direct global variable bounds, enlarged by feasibility tolerance with outward rounding. Unknown handlers and composite argument bounds remain unproved. Nonlinear-row deletion and upgrades require this proof. An interval image alone does not establish that its input domain is redundant. The query certifies supported real-domain sign conditions; row feasibility and floating-point range errors are outside its contract.
- Subtrees containing retained zero products use the existing default nonlinear handler. One postorder pass marks shared expression nodes. Power distribution requires coefficient one, NL export preserves the actual coefficient and all children, unscaled quadratic/bilinear/minor identities require coefficient one, and flower normalization excludes coefficient zero.
- Product flattening multiplies nested coefficients into the parent. One-sum, two-sum and optional multi-factor expansion keep zero inside the product and use nonzero surrounding sum weights. The static `createDomainZeroProduct` helper removes only direct total VALUE children, preserving coefficient zero and every non-VALUE child, including its domains, order, multiplicity and nesting. An all-literal zero product becomes literal zero. Both early-zero simplification and expression-list construction use this canonical form.

The expansion and literal normalization are integration corrections to this PR's representation. Published candidate 820 could transform `y*(1+sqrt(x)-sqrt(x))=3`, with `x` in `[-1,1]` and `y` in `[1,2]`, into `y+y*sqrt(x)=3` in Release and assert in Debug. The original left side is `y<=2` wherever defined, so the model is infeasible. Later candidate 4148 exposed a direct VALUE-zero child in a retained product: Debug `rsyn0820m02hfsg` aborted when the default handler requested its auxiliary variable. The product-side normalization resolves that producer/consumer mismatch without changing default-handler or nonlinear-constraint production code for this correction. The Debug assertion alone establishes no Release wrong-answer claim. These integration failures are separate from the original baseline domain-erasure bugs.

Tests record original values before mutable simplification, compare domains and values, and check repeated simplification. They cover closed zero endpoints, strict poles, canceled and nested markers, expansion with negative scaling and `expr/prod/expandalways`, coefficient-preserving NL roundtrips, and product-identity eligibility. Four constructor cases and a shared DAG check require every simplified zero product to have no direct VALUE child. Two additional nonlinear cases disable presolving and heuristics, require an actual LP solve, and check optimal status and primal/dual values within `1e-6` of zero. The tiny-factor case exercises a represented floating-point zero, not an exact-real zero identity. Existing rewrite expectations carry their required positive-domain premise.

The source branch is `publication/repair407420-zero-domains` at `3aa0ac368b37f3282aac5d07495c54679713e719` on `publication/repair407420-nine-fix-foundation` at `3b05cf113b7fd13bd38311f63dece3f3e750ac0b`. Its complete tree equals candidate `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, including all 2,928 tracked entries. The foundation contains the NL variable-power reader repair, integer-log secants, logarithm and power domain locks, entropy domains/endpoints, updated PR26 power simplification, and the quotient, LP-certificate and symmetry-identity repairs. Those prerequisite changes are inherited once. The entropy negative-constant production guard and original-value power-test oracle stay with their prerequisite owners. PR26 owns the power-merging and exponent/parity changes; this PR owns the complete retained-zero representation and its consumers.

Recorded qualification is scoped as follows:

| Check | Result |
| --- | --- |
| Exact ab5 combined units | 201 groups in 22 suites pass per Debug/Release mode, including both new LP cases |
| Targeted native matrix | 58 completed correctness checks: 20 solved and 38 normal limits, with no solver errors or original-feasibility warnings |
| Sealed prior native controls | All 68 mode-model checks pass separately: 42 optimal and 26 infeasible outcomes |
| Standalone prerequisite endpoints | 123 groups per mode across quotient, LP, symmetry and updated power; PR27 zero suites are outside this packet |

The endpoint checks use their actual publication source and pinned original `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` objects, replacing only endpoint production files. All 870 original objects remain unchanged; no 820 or ab5 production objects are inherited. PR26 source equivalence is scoped to its owned changes, while this PR27 head has complete-tree equality to ab5. Compiler/linker commands, runner commands, dependency hashes and source-equivalence records are bound in the evidence manifest.

The recorded Debug and Release invocations for the zero-expression and nonlinear-zero LP suites were:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/build/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf-final-v2-unit-qualification/debug/expr-zero_domains/test --verbose -j1
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/build/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf-final-v2-unit-qualification/debug/cons-nonlinear-zero_domains/test --verbose -j1
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/build/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf-final-v2-unit-qualification/release/expr-zero_domains/test --verbose -j1
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/build/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf-final-v2-unit-qualification/release/cons-nonlinear-zero_domains/test --verbose -j1
```

Each used its recorded private working directory and pinned environment. The complete command record for all 22 suites per mode remains bound in the evidence manifest.

The previously failing `rsyn0820m02hfsg` completes normally at its 60-second limit in both ab5 modes without the assertion; this supplies no optimality or speed claim. Four separate logical numerical-diagnostic cases have three explicit LP errors and one normal limit. Their inherited numerical symptoms are documented, their backend cause remains unresolved, and their errors remain nonPASS. The original 62-run batch has no PASS disposition. The static impact review covers source, inputs and actions only.

The canonical author index and both whole-source PASS receipts now bind exact ab5, including the explicit GPT gpt-6.1-sol review. The core handoff consolidates the source, author qualification, reviews and static evidence with the documented numerical residual. These checks establish their stated correctness scope, with no full-corpus or solver-speed claim.

Upstream report: [SCIP zero-integration-followup report](https://github.com/scipopt/scip/issues/255#issuecomment-6481584572).
