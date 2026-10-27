# Independent SCIP binary-aliases review

Initial reviewed commit: `c333b028f1f608761734d898d480881ca2c75a63`.
Reviewer: independent diagonal-attainment agent; no feature files edited.
Final disposition: **APPROVE** exact commit `ada5977a9a83b4dfdf7958ef98eda272444d1eee`. The last addendum covers inactive aggregate owners and the corrected Debug-safe regression; prior source approvals remain historical and are superseded.

## BA-IR-01: objective domination ignores hidden native constraints (P1)

`quadraticDominance` admits a full binary cube from variable bounds and one explicit free-carrier row. Native clique, implication, variable-bound and hole data can restrict that cube without increasing the explicit row count. The single-spin improvement argument then need not preserve feasibility.

I independently reproduced this with legal API calls against the exact saved c333 implementation, linked to the existing Debug SCIP baseline library:

- Two binary variables x,y with global bounds [0,1], free continuous w with objective coefficient 1.
- One nonlinear row `-6*x-6*y+x*y-w <= 0`.
- After `SCIPtransformProb`, obtain transformed x,y and call `SCIPaddClique(scip,{tx,ty},NULL,2,FALSE,...)`.
- The call succeeds without any bound changes; the model still has one explicit row and one clique.
- `quadraticDominance` proposes fixing both x and y to 1. That assignment violates the stored clique x+y≤1. The actual constrained optimum is −6, while the unrestricted cube optimum is −11.

The old routine therefore issues identities that no constrained minimizer satisfies. It must decline this route when hidden native restrictions invalidate the complete-cube premise. Endpoint equalities have different authority: their identities hold at every feasible point of their source row and remain valid with extra constraints.

Reproducer and retained exact source: `review-hidden-cube.cpp`, `review-source-c333.cpp`; output: `review-hidden-cube.log`. These files are in this evidence directory. The source was compiled using the existing conda C++ compiler and Debug baseline include/library paths. Every source/model operation in the reproducer is legal at its recorded SCIP stage; no production source was edited.

## BA-IR-02: interval authority needs the rounding-control guard (P2)

The callback does not currently test `SCIPintervalHasRoundingControl()`. This plugin's exact activity alignment and strict domination proofs rely on outward interval arithmetic. Upstream `intervalarith.c` explicitly provides a build configuration where this function is false and reports that its interval arithmetic is invalid. The enabled feature should decline in that configuration. The current harness platform supports rounding control, so this is a portability correctness boundary rather than a reproduced failure of the pinned benchmark build.

The separate GPT reviewer also found explicit-type and current-row enabled/active checks missing. I read those source paths and agree that they need correction; their distinct reproductions and tests are tracked in that review rather than counted as independent checks here.

## Mathematical and implementation assessment

The endpoint theorem is correct. For the non-selector activity range [L,U], exact targets b and b−a_s equal to the two opposite endpoints force each nonzero summand to its corresponding binary endpoint. The sign/orientation mapping in `endpointAliases` agrees with this argument. The magnitude gate is necessary and is correctly followed by exact constant alignment. The theorem applies under arbitrary additional constraints.

The Ising expansion is also correct: for s_i=2x_i−1, the minimized objective satisfies 4F=K+sum H_i*s_i+sum q_ij*s_i*s_j with H_i=2a_i+sum_j q_ij. A strictly dominant field fixes s_i to its opposite sign. A strictly dominant incident bond gives s_i=−sign(q_ij)*s_j. Violating either condition permits a strictly improving single-spin flip on a genuine unconstrained cube. The implementation's field/bond substitutions match the exact reduced-spin algebra, including ignoring only the constant resulting from the eliminated mutual edge. Repeated proofs preserve every original minimizer by induction.

The free-carrier normalization, transformed objective direction, equality and one-sided epigraph/hypograph orientation, direct binary objective coefficients and constant-shift omission are correct in the inspected code. Additional current rows and finite carrier bounds conservatively decline objective domination. Original/current polynomial syntax validation visits children before zero multiplier/power simplification, protecting unsupported nonlinear domains. The degree, term and charged-operation limits bound the recursive polynomial work; repeated products do not have the uncharged traversal defect found in the separate diagonal prototype.

Interval coefficient extraction and graph updates enclose the exact binary64 source coefficients. The absolute-value lower bound for the candidate field/bond and upper bounds for all competitors imply the stated strict exact inequality. Subtracting the selected exact absolute endpoint from the outward total safely bounds the remaining competitors. Lost correlations only weaken the tests. Native fixing/aggregation and solution reconstruction retain ownership of all original constraints; a refused aggregation does not invalidate later proposals because those proposals are individually implied by every original minimizer.

I also inspected the feature header, CMake/Makefile/default-plugin integration, all 17 committed contracts, the structural affected-subset definition, activation evidence and repeated off-check records. No server speed conclusion follows from those local records.

No feature files were changed during this review.


## Final correction review: APPROVE

Final reviewed commit: `d9dcaac10e269d251754b2542e6caa703174b857`. The worktree was clean and its HEAD matched this exact SHA during review. I read the complete correction diff and retained the initial full-code/theorem assessment above.

BA-IR-01 is resolved. Objective domination now declines a nonempty global clique table, global domain holes, variable lower/upper bounds, binary implications and binary clique memberships. The free carrier is included in the domain/variable-bound checks, so an implication into the carrier cannot silently restrict the cube. I rebuilt the independent legal-API hidden-clique reproducer against the exact final source and the Debug baseline library: the same one-row/full-bound model now produces zero relations. Its output is in `review-hidden-cube-fixed.log`, with source in `review-hidden-cube-fixed.cpp` and the exact saved final implementation in `review-source-d9dc.cpp`.

BA-IR-02 is resolved by the enabled-path `SCIPintervalHasRoundingControl()` refusal. The correction also requires explicit BINARY/INTEGER source types and active, enabled, undeleted source rows. Charging each scanned current/original row closes the separately identified uncharged linear-row scan boundary. These are conservative restrictions on the proved contract and do not weaken any source condition.

Independently executed checks at the final SHA:

- The exact final 24-contract Criterion executable passed with zero failures/crashes. It includes 112 exhaustive quadratic models, the new legal hidden-clique and carrier-implication cases, explicit-type/current-row controls, finite/free-carrier orientation and live-row weakening. Command: `LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/tests/presol/unittest-presol-binaryaliases --verbose`. Output: `review-independent-tests.log`.
- An additional independent Debug-linked source-level check generated 300 four-binary dyadic equality models with mixed signs, zero coefficients, both selector orientations and off-endpoint constants. Exact enumeration visited every one of the 16 binary assignments for every model. The implementation proposed aliases on 198 models; all 1,402 proposed-relation checks on 750 feasible points were valid. Source/output: `review-endpoints.cpp`, `review-endpoints.log`. This check exercises the actual final `endpointAliases` implementation, not a reimplementation of its decision rule.
- The independently preserved hidden-clique counterexample now refuses. Its legal API calls and Debug checking avoid the illegal-stage testing problem found in another campaign feature.

No unresolved correctness, mathematical, native-source-authority or tested contract issue remains in this review. This approval does not claim solver-speed improvement. The final protocol run, copied data and loss/correctness investigation remain required. No feature files were edited by this reviewer.


## Final implicit-owner correction: APPROVE

Exact final commit: `7a9e750b134c45e718e8239c9491a3fbf0a2e193`; worktree HEAD matched and the tree was clean. I read the complete production and test delta from the previously approved d9dcaac1 source.

A constraint handler with `NeedsCons=FALSE` can enforce a genuine global restriction without appearing in `SCIPgetConss`. The author preserved a counterexample on the old source: a custom handler enforces x0+x1≥1, installs and removes the correct downward MODEL locks in its init/exit callbacks, and independently rejects the zero vector through `SCIPcheckSol`. The old objective reduction nevertheless fixed both coordinates to zero. I inspected the retained failing test output and the complete legal-API regression; the model is supported by the handler, rather than relying on omitted variable locks.

The new `hasSupportedImplicitHandlers` guard closes this gap on the objective-domination route. It inspects all current handlers that do not need constraint objects and permits only the declared standard handler owners. Active Benders, exact-solving and noncube-native data already have separate refusals. An active countsols handler now causes refusal even when `SCIPallowStrongDualReds` remains true. Counting needs preservation of the feasible set, not merely its minimizers. The endpoint-equality route remains unchanged because its identities hold at every feasible point of the visible equality, including points also restricted by a hidden owner.

This correction narrows admission; the complete endpoint, strict Ising, interval-arithmetic and iterative substitution proofs from the earlier review are unchanged. I found no new production-code issue in the guard or its placement before objective proofs.

Independent final checks:

- Re-ran all 26 committed Criterion contracts using the final Release feature library: 26 passed, zero failures/crashes. Output: `review-independent-final-tests.log`.
- Independently compiled the exact final production C++ and committed C test source with `-O0 -g -UNDEBUG`, linked them against the existing full Debug baseline SCIP library and Criterion, and ran all 26 contracts again. All 26 passed, including the proper-lock custom handler and active-counting tests. This checks the public API stages and native assertions rather than relying on Release checks. Objects/executable: `review-final-debug-feature.o`, `review-final-debug-tests.o`, `review-final-debug-tests`; output: `review-independent-final-debug-tests.log`.
- The custom-handler regression confirms its check callback rejects the constructed zero vector before presolve, the feature publishes zero reductions after refusal, and the complete native solve returns the constrained optimum 6. The counting test confirms strong dual permission is true while the feature still refuses.

The two final regression contracts give distinct confidence at the new owner boundary. Previous arithmetic, exact endpoint enumeration and repeated off-check evidence remain applicable because their production paths did not change, while the author repeated actual target activation and off-checks on the new source. No feature files or remote state were changed by this reviewer. The exact final commit is approved for the protocol decision run; this is not a performance decision.


## Inactive aggregate owner correction and Debug fixture finding

Reviewed correction: `f70526f0d1d3bc0a7aa7f167ec810e19f79f94a5`, clean worktree. The retained old-source reproducer `review-bounded-extra.c` uses a legal earlier presolver to multiaggregate a bounded original variable z=x0+x1, then delete its defining equality. The implicit fixedvar owner retains the original z≤1 restriction although only the free-carrier objective row remains visible. The previous active-cube guards were insufficient: old source fixed both x and y to 1, violating that restriction.

The production correction conservatively declines objective domination when `SCIPgetNFixedVars` is nonzero, which includes the inactive MULTAGGR owner. It also refuses original/global/local holes and local/global bound mismatches, applies native implication/clique metadata checks to the carrier too, and rejects an implied-integral continuous carrier. These restrictions restore the particular full-cube/free-carrier premises used by the unchanged Ising proof. The feasibility-implied endpoint route remains unchanged.

Independently ran the 28 committed tests: all passed with the Release library. A separate independent `-O0 -g -UNDEBUG` build of the exact final production and test source, linked to the full existing Debug baseline SCIP library, passed 27 tests and crashed in the new bounded-extra test during its complete solve. The assertion is in baseline `cons_fixedvar.c:286`: the LP reconstructed z=2 against its upper bound 1, exceeding the handler's asserted maximum violation 0.5. The optional alias feature had correctly refused. This is not a new production-code rejection failure.

The author is correcting only the regression's scale: z=.25*x0+.25*x1 with z∈[0,.25] imposes exactly the same hidden x0+x1≤1 restriction and preserves the reference optimum −6, while its maximum possible bound violation is .25. This keeps the complete-solve regression and all public API stage checks, without exercising the unrelated baseline large-violation assertion. The unscaled failed Debug log remains `review-independent-final-owner-debug-tests.log`. Release evidence is `review-independent-final-owner-tests.log`.


## Final scaled-regression rebind: APPROVE

Exact final commit: `ada5977a9a83b4dfdf7958ef98eda272444d1eee`, clean worktree. Its production source is byte-identical to the reviewed f70526f0 correction. I inspected the entire test-only delta: the retained extra now has bounds [0,.25] and the legal presolver substitutes z=.25*x0+.25*x1 before removing its defining equality. Every coefficient and bound in this rescaling is exactly representable. Consequently the remaining hidden restriction is still exactly x0+x1≤1, its constrained objective minimum is still −6, and the regression still checks zero optional reductions and the complete native solve's correct optimum. The independent baseline Debug assertion is avoided without weakening the feature contract being tested.

Independently re-ran the final committed 28-contract Release executable: all 28 passed. Then rebuilt the exact final C++ production and C tests with `-O0 -g -UNDEBUG`, linked against the existing full Debug baseline SCIP library and Criterion, and ran all 28 contracts: all 28 passed, zero failures/crashes. This includes the bounded inactive MULTAGGR owner, implied-integral carrier, proper-lock no-constraint handler and active-counting mode. Outputs: `review-independent-final-scaled-tests.log` and `review-independent-final-scaled-debug-tests.log`; executable: `review-scaled-debug-tests`.

The unchanged endpoint theorem, strict Ising domination, outward interval arithmetic and native publication proofs remain accepted. The final production refusals address the concrete hidden-owner cases while leaving the feasibility-implied endpoint rule intact. No mathematical, correctness or tested native-API issue remains open in this review. Final exact commit is approved for the protocol run; performance/default disposition remains unmeasured. No feature files or remote state were changed by this reviewer.
