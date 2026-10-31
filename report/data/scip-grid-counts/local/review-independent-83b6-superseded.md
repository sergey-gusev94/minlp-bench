**WITHDRAWN:** approval of83b6f2aa was withdrawn after the native-clique wrong-answer case. This file preserves the historical review; use review-independent.md for the corrected exact SHA.

# Independent complete code and mathematics review

Reviewer: `/root/lp_unused_prework` (not an author of either grid-count implementation).
Date: 2026-10-27.
Reviewed commit: `83b6f2aa85ab797dfd35946b4027fc33418195d7`.
Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Verdict: **PASS** for the implemented closed-model structural contract. All blocking findings below are resolved at the reviewed commit.

## Whole mathematical argument

For selected positions p_1<...<p_k in a common unit grid, each distance p_j-p_i is at least j-i. The complete distance sum is therefore at least (k^3-k)/6. Adding the group-uniform signed linear cost c_g*k and nonnegative constant pair cost b_g*k*(k-1)/2 gives the stated group bound. Nonnegative a_g preserves the bound's direction.

Given any nonnegative integer group counts summing to the row count, disjoint consecutive blocks in the common order assign every item exactly once and attain every group bound simultaneously. Thus minimizing the count objective solves the full recognized model. The marginal c_g+a_g*k*(k+1)/2+b_g*k has nonnegative successive difference a_g*(k+1)+b_g. Greedily taking the least next marginal is a minimum-cost prefix-closed allocation, including negative c_g, zero slopes, n=2, zero counts and ties.

Ties need not give unique variables. The native reduction instead preserves one proved globally optimal point, so SCIP's strong-dual-reduction permission is required and checked. The full original and live feasibility checks add a final gate; they are not substitutes for the complete-source proof.

## Whole native code contract

Inspected all changes against baseline, including plugin registration/build wiring, source recognition, exact arithmetic, group/grid reconstruction, count optimizer, live-model matching, feasibility checks, reduction publication and tests.

The source must contain one free continuous epigraph variable with source objective coefficient +1, every other variable integral on the full [0,1] domain, disjoint complete unweighted exactly-one rows, and exactly one nonlinear epigraph inequality F(x)-t<=0. All source constraints must be checked/enforced and nonlocal/nonmodifiable. The complete polynomial objective, including its constant and binary-square contributions, is collected without skipping operands under a zero factor or exponent. Unsupported functions and noninteger coefficients decline. Positive complete pair cliques, uniform group linear costs, and every common-grid pair identity are checked before the theorem is applied. No instance name or reference optimum is used.

All integer proof arithmetic is bounded by 2^40. Inspected addition/multiplication and casts: admitted operands stay within that bound, products are tested before multiplication, and row/group/variable dimensions bound all dense and stack indices. The reconstructed assignment is independently evaluated against the captured polynomial. Since the epigraph value is an integer within 2^40, its floating transport is exact.

The final live guard checks a closed problem with no active pricing or Benders subproblems, unchanged dimensions, loose transformed columns with unchanged types/bounds, zero live objective coefficients on binary columns, and a finite positive live epigraph objective coefficient. A positive epigraph rescaling and an objective offset preserve the optimizer. The diagnostic message correctly calls the proved integer value an epigraph optimum; final SCIP objective/bound transport still includes its offset/scale.

Each original constraint must map to a live constraint that is active, enabled, not deleted, checked/enforced and nonlocal/nonmodifiable, with the same handler. Every mapped assignment row has exactly the same mapped variable set, unit coefficients, and both sides equal to one. The live epigraph expression is independently parsed with the same bounded everywhere-defined grammar, and its constant/linear/pair coefficients must match the original proof source exactly. Both original and live point checks run before any fixing.

The off arm returns immediately after reading its switch. Work on enabled but unsupported models is bounded by dimensions, recursion and expression-visit caps. CMake, Makefile and default-plugin wiring are complete.

## Blocking findings resolved

1. Earlier source lacked the finite-column guard: SCIPallowStrongDualReds does not reject active pricing. The final source explicitly rejects active pricers and active Benders subproblems. An active-pricer regression passes.
2. Checking only a point against the live model did not establish continued validity of original assignment assumptions. In particular, supported changes to a transformed linear row can weaken [1,1] to [0,2], leaving the original attainer feasible while allowing a cheaper point. The final exact mapped-row/epigraph guard resolves this; the weakened-live-assignment regression passes.
3. A transformed objective can differ from its original column coefficients. The final positive epigraph/zero binary objective pattern preserves the proof's optimizer; changed-live-objective regression passes. Its mutation runs from a higher-priority presolver in the legally supported PRESOLVING stage, rather than relying on Release-disabled stage checks.
4. Disabled/deleted/inactive source rows are refused. The disabled-source regression passes.
5. Tests used SCIP_CALL_ABORT, which is insufficient as a release-test assertion. Every committed test API call now uses scip_test.h's asserting SCIP_CALL macro. I inspected the replacements and ran the final target. The final source also restricts both original and live Boolean columns to explicit BINARY/INTEGER types, excluding merely implied-integral columns from the source contract.

## Independent validation

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts \
  -R '^unittest-presol-gridcounts$' --output-on-failure
```

Result: **target passed**. The exact final branch target also reports **11 tests passed, zero failures or crashes**. Those tests cover exhaustive assignment agreement, signed linear costs and a permuted grid, constant cliques/ties/two positions, malformed grids, extra rows, hidden logarithmic domains under zero factors, arithmetic refusal, default-off integration, active pricing, disabled source rows, weakened live assignments and changed live objectives. `git diff --check baseline` passed. The author also compiled the exact final test source against the existing baseline Debug library with undefined-behavior sanitization (verify-debug.sh, -fsanitize=undefined -fno-sanitize-recover=all). I inspected that recipe and independently ran its final unit-test-ubsan binary: **11 passed**, with no sanitizer or API errors.

Separately, this reviewer wrote and ran `/home/sgusev/work/minlp-campaign/grid-counts/independent_second_check.py`: **50 exact exhaustive complete-model checks passed** for the common theorem, using 2--6 items, 2--3 groups, shuffled declarations/rows/grid order, dyadic coefficients, signed linear costs, offsets, binary squares and negative-scaled assignment rows. These support the shared mathematics; the native implementation deliberately admits only its stricter integer-coefficient/unit-row scope.

I inspected the author's local six-instance activation and repeated deterministic five-instance off-check records, including status, objective, bound, node count and LP iterations. They support activation and disabled-path equivalence, not timing claims.

## Limits

This is a narrow integer-coefficient presolver, not a general graph-partition solver, continuous quadratic hull, arbitrary assignment reformulation or uniqueness certificate. Its hard caps may refuse valid larger models. The review establishes the stated code/proof contract, not a speedup or default decision. The protocol's other independent review and full decision run remain separate requirements.
