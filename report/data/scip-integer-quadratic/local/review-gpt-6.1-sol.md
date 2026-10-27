Latest disposition: **APPROVED at `b67082bb0c61ccc71269f28c00b6e3eb228eb4c1`** after the ownership correction. See [the final follow-up review](closed-model-followup/review-gpt-6.1-sol-b67082bb.md). The historical review below records the revoked `d6e669fe` approval and its blocker; it is not approval of that old SHA.

# Independent review: SCIP integer quadratic

Reviewer: GPT gpt-6.1-sol, independent of implementation and the other reviewer. No solver code or committed tests authored or edited by this reviewer.

Verdict: REQUEST CHANGES; approval revoked for `d6e669feec207000de2a7373b81c4aa286f71bd8`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This supersedes the initial review target `eae96216f33b24b840bef5e0dfdde569d42da5d6`, which required publication-authority fixes. This is a correctness/code review, not a performance or merge decision.

## Scope and mathematical conclusion

Reviewed the complete baseline-to-final diff, original expression capture, carrier elimination, exact arithmetic, LDL proof and search, native publication guards, build integration and committed regression tests. Also reviewed the protocol, affected subset and supplied local off-check evidence.

The signed objective and carrier orientation are correct: the accepted carrier row gives a finite attained carrier optimum for each admitted integer point. Exact positive LDL pivots establish positive definiteness. The triangular solve computes the exact center; completed-square terms are nonnegative. Reverse enumeration visits integer values monotonically away from each conditional center, so each side can stop at the strict incumbent cutoff. Box clipping, incumbent improvements and equality pruning preserve completeness. An exactly feasible incumbent exists before search. Nonconvex original rows are checked exactly; failure to seed or finish safely declines.

Binary64-to-rational capture preserves finite normal and subnormal coefficients. Supported powers and both operands are parsed before algebraic cancellation, so unsupported domains are refused. Depth, expansion, rational-size and operation caps bound capture/search; stopped checks use SCIP's existing solve deadline. Bounded integer coordinates are exactly representable when passed to SCIPfixVar. Active pricing and Benders are refused. SCIPallowStrongDualReds also excludes reoptimization, as verified in scip_var.c.

## Publication-authority findings and resolution

The initial implementation proved the original source but checked only live bounds before fixing. The other reviewer identified a transformed-only added/tightened row counterexample. I independently identified the converse problem in a proposed winner-only repair: deleting or weakening an original transformed row could leave the original winner feasible while invalidating its lower bound for the live problem. My compiled reproducer used `x^2-0.8*x` with original `x>=1`, then deleted the transformed restriction; the incomplete repair accepted winner x=1 even though the live optimum was x=0.

The final code now requires every canonical original inequality, including the carrier inequality, among the captured live inequalities; live boxes cannot expand. It checks the recovered full exact witness against every live row and bound, retains integer domains and a continuous carrier, refuses domain holes and unknown extra live variables, and verifies compatible objective coefficients. This proves that the live feasible set remains within the original proof region and that its original optimum is attained in the live model. Only then are the integer coordinates fixed. SCIP retains responsibility for solution/bound publication.

The final code also preserves builds without Boost and rejects an explicit unsupported enable request with a propagated SCIP_INVALIDCALL after resetting the switch. An earlier callback return of SCIP_PARAMETERWRONGVAL was silently converted to SCIP_OKAY by SCIP's parameter code; that was corrected before approval.

## Independent checks

- Reran the final CMake-built `build/tests/presol/unittest-presol-integerquadratic`: 16 tests passed, no failures or crashes. `review-sol/unit-cmake.log` preserves output. The weakened-row regression now has an original feasible nearby seed, so it exercises publication validation.
- Independently authored and ran `review-sol/oracle.cpp`, compiling the final source. With seed 701983, 350 SPD problems of dimensions 1–4, nonuniform boxes and bilinear constraint rows were compared with a separate direct-formula exhaustive oracle: 270 exact matches, 80 safe refusals, no wrong answers.
- Recompiled and reran `review-sol/live_delete.cpp` against the repaired source: safe refusal, replacing the earlier incorrect acceptance.
- Compiled and ran the no-Boost branch through `review-sol/no_boost.cpp`: default off; explicit enable returns SCIP_INVALIDCALL. This checks the fallback source path, not a full clean build with headers physically absent.
- Reran real targets with `presolving/integerquadratic/enabled=TRUE`, one LP thread, one solver thread and a 60-second limit. Final compiled source activated and native SCIP reported optimal with equal primal/dual bounds: nvs18 -778.4 (6 fixings), nvs23 -1125.2 (9), nvs24 -1033.2 (10). Logs are `review-sol/nvs*-final.log`.

The supplied repeated five-instance disabled off-check matches baseline status, objective, bound, nodes and LP counts. The final changes are guarded behind enable or build availability; the disabled solve callback still returns immediately after reading its switch. No local timing claim is made. Benchmark-wide behavior remains for the decision run.

The later hidden-handler finding below blocks this SHA and supersedes the earlier approval.

Documentation follow-up: reviewed the final standalone `MATHEMATICS.md` and report-ready `HANDOFF.md`; their mathematical proof and stated source/publication scope match the approved implementation. `MATHEMATICS.md` SHA-256: `d16e296356d58939adbd2a6725ccd075cdc5828315352301d414db6475b2dc95`. Reviewed HANDOFF snapshot SHA-256: `9b9379d8918c1877318f7091f2f6f9acc0f72945adb0e956e63fabf32b0139c9`; operational log refreshes may update that handoff without changing code or the mathematical verdict.


## Later blocking native ownership finding

A legal constraint handler with `NeedsCons=FALSE` can impose feasibility without owning any `SCIP_CONS`. Such a handler is absent from `SCIPgetConss`, and final `validateLive` neither rejects it nor calls its solution checker. A complete row enumeration therefore does not establish complete live source authority.

Independent legal API reproducer: `review-sol/hidden_handler.c`. It registers an always-active handler enforcing x>=1 through its check/enforcement callbacks and installs conservative transformed-variable model locks. There are no handler-owned constraints. The visible source is x integer in [0,2], free continuous e with objective 1, and x^2-e<=0. On the same exact candidate build:

- Feature OFF: SCIP optimal objective 1, no feature fixings.
- Feature ON: exact feature fixes x=0, and SCIP reports optimal objective 100000.

This is a demonstrated new wrong answer, not an unsupported source mutation or numerical tie. The proof optimized a relaxation that omitted hidden feasibility and then fixed its infeasible winner. Hold the native decision run. Add conservative admission for no-constraint handlers, including explicit counting-mode assessment, and rerun the legal regression before binding a corrected final SHA. Root, benchmark coordinator and author were notified.
