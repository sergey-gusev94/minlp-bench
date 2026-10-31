# Independent complete native SCIP diagonal-attainment review

Reviewer: `/root/lp_unused_prework`, independent of this feature's authors.
Reviewed final commit: `8386e51a6c3f745a66ec283ad7ab838642eb0eb7`.
Whole production/mathematical review originally completed at `3514b7bfa8db4ae67c929c8a4be493656fee4abf`; subsequent exact-source lifecycle and global ownership corrections are reviewed below.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Date: 2026-10-27.
Verdict: **PASS for 8386e51a only**. Earlier approvals through `0e29a8af` are withdrawn for the incomplete active-box ownership claim: a removed bounded multiaggregate can impose a restriction not visible in active variable/row arrays. The final correction below closes that confirmed gap. This approves correctness review, not a speed or default decision.

## Complete mathematical argument

For the recognized independent common positive finite integer domain D, write the complete epigraph objective as C+sum_i f(x_i)+sum_j c_j(beta_j product_i x_i)^p_j, where beta_j>0 and c_j<0. Every admitted univariate template is defined on every value of D. Set H_j(s)=c_j beta_j^p_j exp(p_j s). Its second derivative is c_j beta_j^p_j p_j^2 exp(p_j s)<=0 for every real p_j, including zero and negative exponents. Jensen applied to the n numbers n*log(x_i) gives H_j(sum_i log(x_i)) >= sum_i H_j(n*log(x_i))/n. Adding the identical separable contributions and the constant yields F(x)>=sum_i F(x_i,...,x_i)/n>=min_v F(v,...,v). Every diagonal point is feasible for the independent box, so the lower bound is attained.

If one diagonal w is strictly better than every other diagonal, any vector containing a coordinate different from w has average diagonal value strictly larger than F(w,...,w), hence has strictly larger F. This establishes uniqueness of the integer coordinate vector without univariate convexity or strict aggregate concavity. It does not require the objective carrier value to be exactly representable. The implementation fixes only the unique integer coordinates and leaves SCIP's ordinary nonlinear epigraph solve to evaluate and publish the objective/bound.

The proof uses the exact real value of the stored binary64 exponent. No step replaces literal 0.2 with 1/5 or rounds n*p into a new exponent. Positive product constants can be absorbed into beta; repeated or missing coordinate factors are correctly outside the recognized scope.

## Analytic interval arithmetic

I independently checked the complete elementary bounds and their implementation:

- Exact binary range reduction gives x=2^k*m with 1<=m<2. For q=(m-1)/(m+1), the logarithm series retains q through q^127/127. Each omitted denominator is at least 129, so the omitted positive sum is bounded by q^129/(129*(1-q^2)); the outside factor two is applied after adding that tail. The same construction encloses log(2), and directed multiplication by the exact integer k correctly handles negative k. The slightly looser accepted rounded q upper bound remains below one and does not invalidate the tail formula.
- For t in [0,1/2], the exponential retains degrees 0 through 32. Its first omitted term is t^33/33!, and all later ratios are at most t/34. The implemented geometric tail is therefore an upper bound; zero is a valid tail lower bound. Exact binary scaling, interval repeated squaring, and reciprocal for a negative argument preserve inclusion.
- Nonnegative integer powers use directed interval multiplication. Other powers require a positive base enclosure, take directed endpoint logarithms, multiply by the exact binary64 exponent, and apply monotone endpoint exponentials. I checked the sign reversal when p<0 and aliasing when interval input/output objects coincide.
- All source children are evaluated before their parent, including under zero multipliers or zero powers. Undefined domains, overlapping winner intervals, saturated/intermediate nonfinite values, unsupported operations, exponent/range limits and exhausted work cause refusal, never a fixing.

The nontrivial arithmetic uses SCIP's directed basic interval operations, whose implementation disables unsafe optimization of rounding control. The plugin refuses at entry if hardware rounding control is unavailable. The proof does not use libm log, exp or fractional pow. frexp, exact scaling by powers of two, integer comparisons and source coefficient equality do not add an unaccounted approximation. Prior independent 1,813-case 160-digit Decimal diagnostics cover this unchanged arithmetic code; I inspected their scope/results rather than claiming to have generated those diagnostics myself.

## Whole source and solver authority

Inspected every change against baseline, including source capture, template matching, product recognition, interval evaluation, strict winner separation, reduction lifecycle, plugin/build wiring, parameter default and tests.

The feature inspects the current active source and the inactive/original-variable ownership stores, not just a stale original snapshot or the active arrays alone: exactly one active/enabled checked/enforced nonlocal/nonmodifiable nonlinear epigraph, a free non-implied-integral continuous carrier with objective coefficient one, and zero objective coefficients on the other current columns. Those other columns now must have explicit BINARY or INTEGER type. Their finite integer domains are equal as sets, positive, at most 64 values, and bounded above before conversion to int. The final current column statuses and bounds are checked before any mutation.

The recognizer rejects extra current constraints, unknown/foreign expression variables, unequal syntactic univariate multisets, unsupported expressions, nonfinite data, inexact flattened coefficient products, repeated/missing product factors, wrong aggregate signs, and non-minimization. Evaluating all diagonal values checks the domain of every coordinate-local expression over the entire admitted set; complete positive products supply the aggregate domain on every box vector. Constant objective terms do not affect the minimizing vector and remain in the evaluated source. The external objective offset likewise does not change it.

Variable-bound relations, global holes, implications and cliques are refused so the remaining box is genuinely independent. Active pricers and Benders subproblems are refused. Strong-dual-reduction permission is required; its reoptimization restriction is respected. Current-model capture means supported transformed objective/constraint edits cannot be silently replaced by an earlier source proof.

Depth, source/evaluation visits, dimensions and term counts are bounded. The final correction polls SCIP's stop condition every 64 walk visits in addition to checks between diagonal candidates. Individual log/exp loops are fixed size. The off arm returns after reading its switch and performs no recognition or arithmetic.

## Findings resolved in the final commit

1. The old variable-type branch was broader than the declared explicit integer-domain contract. It now explicitly admits only BINARY/INTEGER, with a regression for an implied-integral continuous column. This is a scope/authority precision correction; I did not demonstrate a separate wrong answer on a valid implied-integrality model.
2. The transformed-source test called SCIPchgVarObj in the unsupported TRANSFORMED stage. The final fixture uses a higher-priority presolver and asserts PRESOLVING before changing a current objective coefficient, restores it, then adds a real live x>=3 row and verifies no diagonal fixing. All SCIP API results are checked by scip_test.h's asserting SCIP_CALL macro. It passes a fresh Debug build, where stage checks are active.
3. Added periodic stop checks inside all source/evaluation walks, limiting work between solver deadline observations.
4. Clarified the source comment: negative coefficients multiply product powers; exponents themselves may have either sign.

## Independent validation

Final worktree HEAD and clean status were checked. `git diff --check baseline` passed.

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal \
  -R '^unittest-presol-diagonal$' --output-on-failure
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal-debug \
  -R '^unittest-presol-diagonal$' --output-on-failure
```

Both exact final targets pass: **14 committed tests in Release and 14 in fresh Debug**, zero failures or crashes. Coverage includes actual fixing/full solve, common finite positive domains, template asymmetry, aggregate sign/factors, domain failures hidden by zero weights, ties, negative exponents and positive scales, additional constraints/maximization, live objective/row edits at a legal stage, active pricing/strong-dual policy, explicit integer-type authority and arithmetic limits.

I also authored `independent-exact-models.c` outside the candidate tree, compiled it against the final Debug library with `-fsanitize=undefined -fno-sanitize-recover=all`, and ran its one additional reviewer test. It constructs **36 complete three-coordinate models** with quadratic separable terms, different centers/weights, positive full-product scales, and integer powers two or three. Every model is compared with all 27 box assignments using integer arithmetic. The global minimum equals the best diagonal; acceptance agrees with strict diagonal uniqueness; each accepted vector is the unique full-model optimum. **All 36 checks passed** with no sanitizer/API error. Initial scratch variants used parser forms whose coordinate templates were not syntactically identical, or whose power-one form was normalized away; these were safe recognition refusals. The final controls use explicitly matching template syntax. No mathematical threshold or feature source was changed to pass them.

I inspected the author's final activation/off-check records: nvs09 activates with the exact declared setting, while repeated feature-off solves match the baseline on status, objective, bound, nodes and LP iterations. The small difference between the candidate's fixed-point objective and the baseline's tolerance-based objective is retained. These are local correctness/activation checks, not timing claims.

## Limits

This review covers the narrow complete current epigraph contract and certified uniqueness fixing. It does not establish a performance gain, external novelty, constrained or heterogeneous-domain extensions, algebraically complete recognition, or an exact global certificate for SCIP's later floating objective evaluation. The prescribed benchmark and written decision remain separate protocol steps.


## Final tests-only commit re-review

Final exact commit `c7cdd8fd0299d78d5f1ba5bedc639a581fcb0c68`: **PASS**. Compared the complete delta with the previously approved `3514b7bfa8db4ae67c929c8a4be493656fee4abf`: only 37 lines in `tests/src/presol/diagonal.c` change; production source and mathematical/arithmetic implementation are identical.

The added test finds a coordinate-local shifted sum in the small synthetic current expression, mutates that attached transformed expression through the public generic `SCIPsetConstantExprSum` setter, verifies fresh recognition rejects the now asymmetric templates, and runs actual presolve with zero diagonal fixings. The helper is bounded by this fixed synthetic fixture and does not modify production recognition. The public setter has no SCIP-stage argument; every fallible SCIP call still uses the asserting test macro. This covers an actual expression-identity boundary rather than an unsupported solver-stage mutation.

Independently reran the final Release and full Debug CTest targets: **15 tests pass in each**, zero failures or crashes. `git diff --check` against the previous reviewed commit passes and the final worktree is clean. The complete prior production/theorem/interval/source-authority review remains applicable unchanged. No unresolved blocker.


## Final global-owner correction re-review

Final exact commit `392ebf92abf76f83a974e02c9aa5513bfd4bc0a7`: **PASS**. I inspected the entire 111-line delta from the prior reviewed `c7cdd8fd0299d78d5f1ba5bedc639a581fcb0c68`. The new production code restricts admission further; arithmetic, the Jensen/uniqueness proof, interval separation and coordinate fixing are unchanged.

A constraint handler declared NeedsCons=FALSE can enforce feasibility without any stored constraint object. Counting visible constraints alone therefore did not establish complete feasibility ownership. The final helper rejects every unknown such handler and admits only the pinned baseline's understood `integral`, `fixedvar`, `components`, `countsols`, `benders`, `benderslp` and `exactsol` handlers. The existing no-active-Benders guard remains required; these known handlers either enforce the visible model's integrality/fixed values or implement baseline solver machinery. The guard also explicitly refuses active solution counting, because preserving an optimum is insufficient for enumerating every feasible integer solution, even when strong dual reductions have not been disabled by the caller.

The new hidden-owner regression registers a real NeedsCons=FALSE checker/enforcer imposing x0>=3 with no extra constraint objects. It demonstrates that the visible source's diagonal winner is rejected by actual SCIPcheckSol, another visible-feasible point is accepted, the visible constraint count remains one, and the final presolver makes zero diagonal fixings. The counting regression enables counting while asserting strong dual permission is still true, then checks recognition and actual fixing both refuse. All fallible API calls use the asserting test macro, and both fixtures pass the fresh Debug target with stage assertions active.

Independently reran the exact final Release and full Debug CTest targets: **17 tests pass in each**, zero failures or crashes. `git diff --check` against the prior reviewed commit passes and the worktree is clean. The newly exposed complete-owner precondition is now enforced conservatively before recognition; no unresolved blocker remains. The earlier whole mathematical/arithmetic review and independent exhaustive controls continue to apply to the unchanged proof/evaluator.


## Final local-domain hardening review

Final exact commit `0e29a8af634d1c80fb9d653a89e32e20457fdd34`: **PASS**. Inspected the complete delta from `392ebf92`: six changed production lines conservatively add local-hole refusal and check that the proved winner lies in every current local bound before any fixing. The existing global clique, VLB/VUB, either-value implication and global-hole refusals are unchanged. The analytic arithmetic, Jensen/uniqueness proof, ownership whitelist and actual fixing mechanism are unchanged.

The reasoning remains valid: the proof's global independent box gives a lower bound on any local restriction, and the same unique global attainer remains optimal if it is admitted locally. A local hole is conservatively refused; local scalar bounds are checked directly for the winner. No source restriction is silently ignored and no new proof authority is introduced.

Reviewed the three added public-API regressions. The legal higher-priority PRESOLVING callback adds a genuine native variable lower bound that conflicts with the visible source's optimizer, then demonstrates recognition refusal and no feature fixing. The clique smoke case exercises the no-clique-store path with additional binary columns; it is conservative coverage rather than an isolated proof that the positive-domain source could otherwise admit that case. The admitted positive binary domain is necessarily the singleton {1}; its conflicting native clique correctly reports infeasibility immediately to the caller. All API results use the asserting test macro; output variables are initialized where required.

Independently reran both exact current CTest targets: **20 committed tests pass in Release and 20 in full Debug**, with zero failures or crashes. The final worktree is clean and `git diff --check` passes. Earlier complete mathematics, interval and source-ownership reviews remain applicable. No unresolved blocker.


## Corrective inactive-variable ownership review

Final exact commit `8386e51a6c3f745a66ec283ad7ab838642eb0eb7`: **PASS**. Reviewed the complete 174-line delta from `0e29a8af`: inactive-variable closure, original-variable mapping, non-implied carrier authority and three committed regressions. The arithmetic, source-expression evaluator and Jensen/uniqueness theorem are unchanged. The prior active-box-alone ownership approval is withdrawn; historical acceptance paragraphs above describe the versions at that time and do not authorize an earlier run.

A removed MULTAGGR variable may retain its own bounds and integrality. The legal fixture introduces z=.25*x0+.25*x1 with z in [.5,.75], then an earlier presolver multiaggregates z and removes the defining row. This leaves four active variables, one epigraph row, no cliques or active variable-bound records, and unchanged coordinate box [1,2]. Nevertheless the visible diagonal winner (2,2,2) gives z=1, outside its retained upper bound. Thus active variable and row arrays alone do not define the independent feasible box. The final owner check rejects every inactive variable whose status is not genuinely FIXED, covering AGGREGATED, MULTAGGR and NEGATED cases rather than trying to partially validate their retained conditions.

Genuine finite constant FIXED extras remain supported. The final code checks equal finite global bounds, consistency with local bounds, absence of variable-bound and hole records, and maps every original variable: hidden aggregate status is rejected; fixed values must obey original bounds/holes and original explicit integrality. A free carrier additionally has to have implied type NONE, so an epigraph integrality promise cannot change the relationship between its minimum and the real objective.

I investigated whether an inactive FIXED extra could retain unexamined implication records. In the pinned core, `SCIPvarFix` (var.c around 4898--4915) rounds values for `SCIPvarIsIntegral`, assigns fixed bounds, removes clique/implication/variable-bound records and asserts their absence before assigning FIXED status. The exact path around 5070--5094 likewise asserts rational integrality and clears these stores. `SCIPvarIsIntegral` includes explicit and implied types (pub_var.h around 1208). This core invariant justifies the genuine-constant case. Calling `SCIPvarGetNImpls` on FIXED extras would itself violate that getter's active-variable precondition (var.c around 24600), so the implementation correctly avoids that unsupported check. No hypothetical incomplete getter safeguard was added.

The new bounded-multiaggregate regression demonstrates all of the old active-box admission conditions while the retained bound excludes the source winner; final recognition refuses and actual presolve makes zero diagonal fixings. The constant-fixed-extra control preserves actual three-coordinate activation. The implied-carrier control verifies refusal independently. The first unscaled fixture triggered an unrelated Debug fixed-variable assertion; the final exactly equivalent .25 scaling preserves the relevant constraint and violates the retained bound by .25, so the intended public-API ownership boundary can be tested without that unrelated assertion.

Independently reran the exact final Release CTest target and full Debug test target: **23 committed tests pass in each**, zero failures or crashes. The worktree is clean and `git diff --check` passes. Checked the final native transition invariants directly in the pinned source as described above. The unchanged arithmetic and mathematical components retain their earlier full review coverage and independent exhaustive controls. No unresolved blocker remains at the final SHA; the old active-box-alone approval is not restored.
