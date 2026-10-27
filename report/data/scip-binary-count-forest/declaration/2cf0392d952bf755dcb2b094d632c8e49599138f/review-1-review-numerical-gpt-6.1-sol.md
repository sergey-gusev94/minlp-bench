# Corrected independent whole-code and mathematics review

Reviewer: GPT gpt-6.1-sol. This reviewer made no production, documentation or committed-test edits and performed no remote actions.

Verdict: APPROVED at frozen clean commit `2cf0392d952bf755dcb2b094d632c8e49599138f`, relative to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No blocking finding remains. This receipt covers the whole native feature and replaces the earlier c890 approval for current-source purposes. It does not approve a report chapter, empirical timing claim, merge, publication or default change.

## Scope and corrected numerical finding

I read the entire production module, method document, all committed tests and build/registration changes, then reread the final numerical changes and the final two-line preconversion bound. The exact kernel, closed-source authority checks, default-off behavior and resource limits remain intact.

The retained raw-witness reproducer demonstrates a concrete admission gap in c890: a zero-scaled nested SUM with thirty factors 2^39 disappears from the exact polynomial, but its original native expression evaluates to SCIP_INVALID. The old plugin fixed two coordinates despite the failing original point check. Its full ordinary solve still returned an optimum near -2; this is not evidence of a wrong optimum or status. The corrected documentation states this distinction accurately.

Final source separately replays every supported original and current raw row at the rounded full witness. It visits erased operands, checks every intermediate against nonfinite values and the SCIP_INVALID magnitude, preserves sum order, and uses ordinary binary64 product/pow arithmetic. This is conservative admission: product replay may do more arithmetic after zero than the stock evaluator, which can only cause refusal. Exact canonical row feasibility and retention remain the mathematical authority. The numerical check does not claim equivalence with arbitrary solver callbacks.

The exact carrier magnitude is bounded before conversion; the rounded point is finite, below native infinity, and checked against original/global/local bounds. Raw row comparisons use SCIP feasibility predicates. All new tree work shares the existing charged operation/depth limits. There is no solution checker, custom feasibility callback or native expression callback between capture and fixing, so the correction introduces no callback mutation window or borrowed snapshot lifetime issue. Stock SCIP sum/product/pow evaluator implementations were inspected to check the replay's arithmetic and conservative differences.

## Whole mathematical review

Orienting the carrier row as a*e+p(x)<=r with sense sign s and positive k=-s*c_e/a proves a signed objective lower bound k*(p-r)+s*sum(c_i*x_i)+s*c_0, attained at the free continuous carrier endpoint. The admission rules reject wrong pressure, multiple carrier rows, nonlinear carrier terms and unsupported carrier domains. Exact dyadic capture and positive common-denominator clearing preserve this objective, including non-dyadic division by the carrier coefficient. Boolean square reduction is valid on the full admitted cube.

Interaction twins form equivalence classes; comparisons through a third member force uniform internal edges and equality to all external coordinates. A separate whole-pair check verifies that identity, including absent edges. At fixed class count all pair costs are fixed, and the sorted cheapest unary prefix attains the minimum unary cost. Thus the count objective exactly represents the full binary cube with unequal unary costs and either sign of internal/cross interactions.

For a quotient forest, conditioning on a parent count leaves only the parent-child term linking a child subtree to its complement. The implemented minimum over child count is therefore exact. Reverse traversal incorporates every child table before its parent; component root minima sum with the objective constant. Stored choices and cheapest members reconstruct an attaining binary vector. Independent exact evaluation verifies the reconstructed objective against the DP value. Singleton sparse forests and disconnected components are handled by the same recurrence.

The cube optimum is a lower bound for the constrained original model. Checking an attaining point against every original row proves a constrained optimum when admission succeeds; otherwise the feature declines. It makes no constrained-allocation or rounded-bound claim.

## Whole authority and resource review

Original admission closes explicit row semantics and refuses pricing, active Benders, exact mode, unsupported domains/handlers and active counting. Strong-dual permission also excludes reoptimization. Current admission checks supported transformed types/statuses, all active and fixed inventories, objective proportionality, nonexpanded source boxes, exact canonical retention of all source row sides and full exact witness feasibility. Unknown fixed/aggregated owners, holes, cliques, implications and variable bounds decline. Additional live rows must themselves be supported and feasible. Point checks do not replace the feasible-set containment direction of the retained original rows.

All polynomial parsing operands are visited before cancellation; degree/depth/monomial limits remain conservative. Exact arithmetic has the existing 4096-bit checks and shared 262144 charged-operation cap. Stop polling and final pre-fixing stop checks remain present. These are cooperative limits, not a hard wall-clock guarantee. Only exact binary coordinates are fixed; the carrier remains with ordinary SCIP. Default-off returns after reading its switch. Optional Boost registration and the unavailable-Boost failure branch remain coherent with CMake/Makefile and native plugin registration.

## Independent final checks

- Compiled the actual included production source at final 2cf0392 and reran the independent 280-case exhaustive original-bit rational oracle: 280 matches, zero refusals. Cases use 1-12 bits, arbitrary unary costs, mixed signs, permutations, disconnected forests and denominators 1/3/4/7. Eight binary64 literal conversions, including subnormal/normal extremes, round-tripped exactly.
- Ran the matching final native test executable: 22 passed, zero failed/crashed. This includes 32 seeded original-bit enumerations, source/live authority refusals, invalid zero-weighted original operand, finite-child activation control and cancellation whose exact value is zero but native value is nonzero before amplification. Memory checks passed.
- Independently compiled and ran the public raw producer against the final library. Both logs identify GitHash 2cf0392d95. Ordinary forest mode fixed two coordinates and passed original feasibility. Wrapped mode made zero fixings, zero bound changes and inserted zero solutions while its raw original witness was invalid and its simplified live row was valid. The later ordinary solve still returned optimal near -2. Both runs ended with zero memory bytes.
- Final source tree was clean and the baseline-to-final whitespace check passed. A CTest invocation with a nonmatching name found no tests; the successful verification above used the actual native executable directly.

## Evidence bindings

Production SHA256: `fbb8444533ca4e6120d9b6875f3d5955de2d91f0f97d5e1b06c8ac044b0a8b4e`.

Method document SHA256: `f509083283781dfd41dcfe68277363810c94ca68b7293469070ff800c1f6b7dc`.

Committed tests SHA256: `1f908f4571ae0fea1b669feb32c9c0a6f9434eb44582998ba4ec2026e9cff2ce`.

Independent final logs reside in `/home/sgusev/work/minlp-campaign/binary-count-forest/review-numerical-sol/`:

- kernel.log: `c2b8fa336c5efd8471e02a42a8428c8ba68d239c338dcbad9fac5761d44bbb6f`
- native-tests.log: `7d4514e77969d4e462b495cc91fc9d83515ba248d5f375777cf9b3d539849fc8`
- forest-0.log: `a22ebd91e04602d5daf108507e784525b9d371f382a4c4770aa38d783e5001de`
- forest-1.log: `96ef4178a29dfc2a9391242ab37367268cfdb82c56bea6515b543a462624ef81`

The oracle harness and original-bit cases are in the existing `review-sol/kernel.cpp` and `review-sol/cases.txt`; final recompilation produced `review-numerical-sol/kernel`. The independent native producer source is `/home/sgusev/work/minlp-campaign/raw-witness-crosscut/native-raw-probe.c`.
