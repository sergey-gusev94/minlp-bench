# SCIP diagonal attainment

The implementation is committed as `8386e51a6c3f745a66ec283ad7ab838642eb0eb7` on `feat/diagonal-attainment`, based directly on frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The worktree is `/home/sgusev/worktrees/minlp-scip-diagonal`.

The switch is `presolving/diagonal/enabled`, default `FALSE`. The planned decision-run option string is exactly `presolving/diagonal/enabled=TRUE`. No push, PR creation, server benchmark, or merge was performed by this author. Root handles the two required independent final reviews and publication.

## Mathematical result

Let every coordinate belong independently to the same finite positive integer set D, and let

    F(x) = C + sum_i f(x_i) + sum_j c_j (beta_j product_i x_i)^(p_j),

where beta_j > 0, c_j < 0, p_j is the exact real value of the stored binary64 coefficient, and every admitted univariate expression is defined on all of D. No convexity or monotonicity of f is required. For n coordinates, write s_i = log(x_i) and

    H_j(s) = c_j exp(p_j log(beta_j) + p_j s).

Then H_j''(s) = c_j p_j^2 exp(...) <= 0. Jensen's inequality gives

    H_j(sum_i s_i) >= (1/n) sum_i H_j(n s_i).

Combining these inequalities with the separable part yields

    F(x) >= (1/n) sum_i F(x_i, ..., x_i) >= min_{v in D} F(v, ..., v).

A diagonal point attains the last minimum. If one diagonal value d(w) is strictly smaller than every other d(v), any vector containing a coordinate different from w has average diagonal value strictly greater than d(w). Thus w repeated n times is the unique optimizing coordinate vector. Strict concavity is unnecessary; this argument also covers a zero exponent. A source exponent such as binary64 `0.2` is never replaced by the rational 1/5 or by an algebraically rounded product exponent.

For every diagonal objective value the implementation computes a containing interval. It accepts a winner only when its upper endpoint is strictly below the lower endpoint of every other candidate. Every candidate is evaluated. An undefined or unresolved domain, a saturated interval, a work-cap refusal, or overlapping intervals prevents any fixing. No objective value or global bound is published by this presolver. It fixes the proven unique integer coordinates, then lets SCIP's ordinary nonlinear machinery evaluate the remaining objective epigraph and publish the solve result.

## Certified arithmetic without new dependencies

SCIP's existing transcendental interval routines explicitly assume correctly rounded libm functions. This feature avoids that assumption and does not call libm log, exp, or pow for its proof.

For a positive binary64 endpoint x, exact binary scaling writes x = 2^k m with 1 <= m < 2. With q = (m-1)/(m+1),

    log(m) = 2 sum_{j=0}^{63} q^(2j+1)/(2j+1) + R,
    0 <= R <= 2 q^129 / (129 (1-q^2)).

The same formula with q = 1/3 encloses log(2), and k times that interval supplies the scale correction. All sums, products, and divisions use SCIP's directed basic interval arithmetic. Logarithms of interval endpoints are combined using monotonicity.

For an exponential endpoint z with |z| <= 200, exact binary scaling reduces |z| = 2^s t with 0 <= t <= 1/2. The Taylor polynomial of degree 32 has the explicit positive tail bound

    exp(t) = sum_{j=0}^{32} t^j/j! + R,
    0 <= R <= (t^33/33!) / (1-t/34).

Repeated interval squaring reverses the scaling; a reciprocal handles negative z. Nonnegative integer powers up to 32 use interval multiplication directly. Other admitted powers use exp(p log(base)), retaining p exactly as binary64 and requiring a strictly positive base interval. The parameter is refused when hardware rounding control is unavailable.

## Source ownership and bounds

The proof inspects the complete current SCIP problem at the first presolving round. It uses `SCIPgetVars`, `SCIPgetConss`, current global bounds, current objective coefficients, and the current nonlinear expression. It does not infer current authority from an obsolete original-problem snapshot. The current problem and retained inactive-variable metadata must have:

- Between 2 and 64 explicitly declared binary or integer coordinates and exactly one additional continuous objective carrier.
- Equal positive integer domains, with at most 64 values and upper endpoints no greater than 10^9.
- Zero objective coefficients on the integer coordinates and coefficient 1 on a free continuous carrier with implied-integrality type NONE.
- Exactly one checked, enforced nonlinear epigraph constraint `F(x) - carrier <= 0`, with no other rows.
- Identical exact syntactic multisets of univariate terms after renaming the coordinate variable, plus at most 16 powers of full positive products with negative coefficients. Every integer variable appears exactly once in each such product.

The source walk refuses unknown expression handlers, nonfinite data, inexact coefficient multiplication while flattening additive terms, repeated or missing product variables, and mismatched templates. Every child is evaluated before its parent, including zero-weight children. Native variable bounds, implications, cliques, and domain holes are refused because they can restrict the independent box beyond its endpoint bounds. Active pricers and Benders decompositions are refused. Registered handlers with NeedsCons=FALSE must be understood baseline handlers; unknown global feasibility owners and active countsols mode refuse. SCIP's strong-dual-reduction permission is required, which also excludes reoptimization. The final current-variable bounds and statuses are checked before any fixing.

The expression recursion depth is at most 128, additive univariate terms at most 256, and source/evaluation work counters at most 200,000 visits. Arithmetic saturation causes refusal. Source and evaluation walks check SCIP's stop flag every 64 visits, in addition to the per-diagonal stop check; the fixed series loops remain bounded. These are bounded recognition and evaluation algorithms, not name-based recognition or reference-solution lookups.

## Local checks

The candidate executable is `/home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal/bin/scip`. It was built from the worktree with the protocol's existing SoPlex, PaPILO, Ipopt, and compiler dependencies. The baseline executable is `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip`; its source was previously checked against frozen baseline a767087e.

The targeted build and test commands were:

    /home/sgusev/minlp-bench-data/conda/scip-deps/bin/cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal --target scip unittest-presol-diagonal -j 4
    /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal/tests/presol/unittest-presol-diagonal --verbose
    python3 /home/sgusev/work/minlp-campaign/diagonal/scip/check_local.py

All 23 committed Criterion tests passed in both the fresh Release build and a fresh complete Debug SCIP library build with stage checks enabled. They cover a proved unique vector and actual native presolver fixing, common positive integer domains, asymmetric templates, wrong aggregate sign, repeated product factors, undefined and zero-weight undefined domains, a tied diagonal, positive product scaling and a negative exponent, extra original constraints, maximization, implied-integrality refusal, legal PRESOLVING-stage transformed-source objective/constraint mutations, active pricing, disabled strong dual reductions, and arithmetic enclosure/refusal boundaries.

The deterministic off-check used nvs03, nvs04, nvs06, and nvs09. Each baseline solve and each candidate-OFF solve was repeated twice: 16 solves total. Status, objective, bound, node count, and every recorded LP-iteration category were exactly identical in all four records of each instance. All solved without reaching the 100-node limit or the nonbinding 600-second limit. The effective options were `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100`, and `limits/time=600`; OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS, BLIS_NUM_THREADS, and VECLIB_MAXIMUM_THREADS were each set to 1. The checks report no timing claims.

With the exact planned candidate option string, nvs09 printed `diagonal: certified unique integer optimum; fixing 10 coordinates to 9`, solved at 0 nodes with all LP-iteration categories zero, and returned objective/bound -43.1343369180353. The baseline and candidate-OFF both returned their identical tolerance-based value -43.1343377116860 at 37 nodes. The small objective difference is retained as measured; it is not evidence of a different exact integer optimizer. The candidate fixes the exact integer coordinates, and SCIP evaluates their objective through its existing epigraph mechanism.

The complete local records and commands are in `local-checks.json`, `check_local.py`, `tests-aggregate.log`, `tests-debug-aggregate.log`, `configure.log`, `configure-debug.log`, `build.log`, `build-debug.log`, and `rebuild-review.log`; per-solve native logs are adjacent. Earlier diagnostic attempts are retained and are not used as final evidence: an interactive shell command used the wrong menu path for the LP thread option; an initial off-check runner matched the word `Error` in the NLP statistics column header; and its fourth instance was replaced before the final four-instance run. Early numerical tests were corrected when the test harness's integer-bound rounding and expression parsing differed from the initial test assumptions. No mathematical threshold was relaxed.

## Independent implementation-stage review

The independent math reviewer checked the complete Jensen argument, exact source recognition, domain restrictions, and analytic interval tails. It found and verified fixes for stale original-source authority after transformed edits, integer-bound cast ordering, nonfinite coefficient inputs, hidden coupling/domain holes, Makefile integration, and original-stage helper activity checks. Its reviewed source hash was `e25f142f006a46e837524eab3072d50b1edf912ec1b914f2786d45ca4e781577`.

The reviewer additionally compiled an independent probe and compared 4,517 admitted log, exp, and binary64-power enclosures against 120-digit mpmath values, including subnormal and extreme finite logarithm inputs. There were zero enclosure failures. This is numerical corroboration of the analytic proof, not a substitute for it. The probe source hash predates later source guards; the arithmetic implementation was unchanged. Later commits add stronger active-pricer/Benders/strong-dual-policy guards, explicit integer type checks, periodic stop checks, and related tests after that implementation-stage review. Root's required two independent final reviews must cover the final commit before a decision run. See `review-math/review.md`, `review-math/interval-checks.json`, and the associated probe sources.

## Affected subset and limitations

Declare the affected structural subset before the decision run as independent common positive finite integer boxes with an unconstrained exchangeable objective consisting of identical univariate templates and powers of complete positive products with negative coefficients, represented by the single free objective epigraph described above. This declaration includes structurally admitted cases whose interval comparison subsequently refuses; it is not selected by measured gains. The known official MINLPLib target is nvs09. A full-library structural census has not been performed by this author.

The feature is deliberately limited to this complete native source contract. It does not support added affine constraints, heterogeneous domains, unequal weights, arbitrary opaque user functions, continuous resource couplings, or broader moment/count relaxations. It makes no novelty claim: the result is a direct Jensen consequence. Current-protocol solve-speed gains and the final on/off decision remain unknown until the full decision run.


## Protocol-review corrections at final commit

The first implementation commit was `68cf4ebb1f365bac5fc3c98119beae1dc90019b4`. Independent final review identified an implicit assumption that every non-continuous variable type is explicitly integer, and an illegal TRANSFORMED-stage objective-mutation call in a test fixture that passed a Release build because stage checks were disabled. Commit `3514b7bfa8db4ae67c929c8a4be493656fee4abf` restricts the admitted coordinates to explicit BINARY/INTEGER types, adds an implied-integrality refusal regression, and moves the live-source mutation fixture to a higher-priority presolver acting in legal PRESOLVING stage. The new source/evaluation stop helper checks every 64 visits. The final mathematical method and interval formulas are unchanged.

Final validation commands additionally included:

    /home/sgusev/minlp-bench-data/conda/scip-deps/bin/cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal-debug --target unittest-presol-diagonal -j 4
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal-debug/tests/presol/unittest-presol-diagonal --verbose

The full new Debug library enables native assertions and stage checks. All 14 tests pass in both Debug and Release. The final Release off-check and exact-option activation were repeated after these changes; their final records remain `local-checks.json`. The independent final reviewer `/root/lp_unused_prework` is re-reviewing the immutable final commit; its approval is separate from the implementation-stage mathematical receipt above.


## Generic-expression lifecycle audit

A cross-feature audit found stale original-source proofs in another native feature after the public `SCIPsetConstantExprSum` setter changed an attached transformed expression. Diagonal has no original-source cache: it recognizes and reevaluates complete current expressions at each callback. Tests-only commit `c7cdd8fd0299d78d5f1ba5bedc639a581fcb0c68` adds the corresponding regression. It transforms the exchangeable model, changes one coordinate's attached univariate sum through the generic setter, confirms that fresh source recognition refuses the resulting asymmetry, and verifies zero diagonal fixings in actual presolve. All 15 targeted tests pass in both Release and the full Debug build. Production code is byte-for-byte identical to independently approved commit `3514b7bfa8db4ae67c929c8a4be493656fee4abf`; the final reviewer is checking the test-only delta separately. The existing off-check/activation records therefore still validate the final production code.


## Final hidden-feasibility ownership correction

The GPT review refresh identified a genuine missing source-owner condition: a registered handler with `NeedsCons=FALSE` can impose feasibility without any constraint-table row. Visible epigraph completeness alone therefore cannot authorize optimum fixing. Also, `SCIPallowStrongDualReds` does not itself exclude active solution-counting mode.

Commit `392ebf92abf76f83a974e02c9aa5513bfd4bc0a7` adds a conservative scope guard: no-constraint handlers must be the understood baseline names integral, fixedvar, components, countsols, benders, benderslp or exactsol. Active countsols explicitly refuses; the existing active-Benders and active-pricer guards remain. Unknown no-constraint handlers cause refusal even if the visible row set looks complete. No theorem, interval formula, arithmetic implementation, or ordinary-source recognition rule was broadened.

Two public-API regression tests were added. One registers a rowless checker that rejects the visible source's unique vector (2,2,2), accepts the alternative feasible vector (3,2,2), and has valid enforcement callbacks for its x0>=3 condition. Recognition refuses and actual presolve makes zero diagonal fixings. The second activates countsols while strong-dual permission remains enabled and verifies refusal and zero fixings.

All 17 committed tests pass in Release and the fresh full Debug SCIP build, including assertions and stage checks. Final logs are `tests-owner.log` and `tests-debug-owner.log`. The four-instance, 16-solve off-check and exact nvs09 activation were repeated with the corrected production code and pass unchanged in `local-checks.json`. Both independent reviewers have been asked to refresh written receipts to this exact final SHA. Earlier reviewed/test-only SHAs remain historical evidence, not approval of this correction until the refreshed receipts arrive.


## Final review resolution and publication packet

Both independent written receipts now explicitly approve final commit `392ebf92abf76f83a974e02c9aa5513bfd4bc0a7`. The independent reviewer is `/root/lp_unused_prework`; the GPT gpt-6.1-sol follow-up reviewer is `/root/sol_protocol_review`, whose addendum honestly distinguishes its whole-current-source review from the earlier reviewer. Both independently ran all 17 Release and 17 fresh Debug tests. The GPT reviewer also repeated the exact-option nvs09 activation after refreshing the generated CLI marker to clean `392ebf92ab`: ten coordinates fixed to 9, objective/bound -43.1343369180353 and zero nodes. All hidden-owner/count-mode findings are resolved. The final receipts are `review-independent.md` and `review-gpt-6.1-sol.md`.

The normalized author packet is `manifest.json`, `affected.txt` and `final-pr-body.md` in this directory. It records the exact reviewed commit and default-off switch, predeclared structural target nvs09, local evidence, complete review paths and artifact hashes. Root retains publication/benchmark authority. This author has performed no push, PR creation, benchmark dispatch, default flip, merge or `ready:true` publication.


## Public clique and implicit-domain metadata audit

The grid feature's checker-based clique counterexample does not apply to this presolver's proof: diagonal has always rejected a nonempty global clique table, VLB/VUB and implication metadata, and global/original holes. It derives its mathematics from the complete CURRENT model and never uses `SCIPcheckSol` as proof that hidden restrictions are absent. Its positive common integer domain also means an admitted binary variable has the singleton domain {1}. A clique that excludes that sole point makes this box infeasible; it cannot supply the binary {0,1} choice that caused the grid counterexample.

Final commit `0e29a8af634d1c80fb9d653a89e32e20457fdd34` closes the remaining local-domain representation boundary explicitly: local hole lists are refused, and the proved winner must lie within every current local as well as global bound before any fixing. Three committed public-API regressions add a real global clique and verify refusal/no fixing, show the singleton positive-binary conflicting clique is reported infeasible by `SCIPaddClique`, and add a variable lower bound through `SCIPaddVarVlb` at a legal higher-priority PRESOLVING callback and verify refusal/no fixing.

The initial audit incorrectly treated all removed variables as already substituted without retained constraints. A bounded MULTAGGR variable can retain a coupling outside current active arrays, so that active-box-only closure was too broad. The final removed-variable correction below replaces this assumption; only separately verified genuine constant FIXED extras are admitted. This feature fixes a proved unique coordinate vector; it does not infer a new bound from a full-solution checker.

All 20 tests pass in Release and the full Debug library after an incremental build at the clean final marker `0e29a8af63`. The repeated four-instance off-check and exact-option nvs09 activation were rerun successfully with the final code. Final logs are `tests-aggregate.log`, `tests-debug-aggregate.log`, and `local-checks.json`. Both independent reviewers have been asked to refresh their exact-SHA written receipts; publication remains pending that review closeout.


## Final metadata review closeout

The authoritative final commit is `0e29a8af634d1c80fb9d653a89e32e20457fdd34`. Both whole-current-source review receipts now explicitly bind that SHA, including the local-hole and local-attainer-bound correction. The independent LP reviewer and GPT gpt-6.1-sol reviewer each ran all 20 tests in Release and full Debug, with no failures. The GPT reviewer repeated nvs09 activation at the clean `0e29a8af63` marker: all ten coordinates fixed to 9, zero nodes, and objective/bound -43.1343369180353. The clique smoke and singleton-binary tests are described narrowly; no inadmissible binary {0,1} example is represented as a diagonal proof.

`manifest.json`, `affected.txt` and `final-pr-body.md` have been normalized and refreshed with both current review receipts and artifact hashes. The feature remains default off and unmerged. No push, PR creation, server rerun/dispatch, default flip, merge, or `ready:true` action has been performed by this author; the coordinator and root retain publication authority.


## Corrected retained inactive-variable ownership

The coordinator supplied a concrete additional source-owner counterexample: a legitimate earlier presolver can multiaggregate a bounded z as x0+x1 and delete its now-redundant linking row. Current active arrays then show only independent-looking coordinates and the objective epigraph, while the removed MULTAGGR z still carries a bound restricting their combinations. No clique or VLB/VUB is required. Thus the previous claim that complete active-box rederivation alone handled all fixed extras was incorrect and is retracted.

Commit `8386e51a6c3f745a66ec283ad7ab838642eb0eb7` now scans `SCIPgetFixedVars`, which SCIP documents as containing both fixed and aggregated problem variables. Any nonconstant status, including AGGREGATED or MULTAGGR, refuses. Genuine constant FIXED extras remain supported only when their value is finite (also below SCIP's infinity sentinel), their global domain is a singleton, their local bounds contain the value, and no VLB/VUB/global/local-hole metadata remains. Every original variable is mapped to its current transformed variable: nonconstant inactive mappings refuse; constant mappings are checked against original bounds and holes and any declared integrality. These metadata walks share the source work cap and periodic stop checks. The free objective carrier additionally requires implied-integrality type NONE.

Three new regression tests provide distinct confidence. A legal earlier PRESOLVING callback eliminates z=.25*x0+.25*x1 with z in [.5,.75], exactly equivalent to x0+x1 in [2,3], and deletes its linking row. The active coordinates still have endpoints [1,2], the current row count is one, and no clique or VLB/VUB remains; the visible unique diagonal (2,2,2) violates z's upper bound. The feature now refuses and makes no fixing. A positive control genuinely fixes an independent extra variable to 2 and confirms that all three diagonal coordinates are still fixed, avoiding an unnecessary blanket fixed-list refusal. A valid integer-valued objective with a weak implied-integral carrier is conservatively refused by the declared free-real-carrier contract.

The first unscaled version z=x0+x1 in [2,3] reached the existing native Debug `cons_fixedvar.c:542` small-violation assertion after the feature had already refused. Exact quarter scaling preserves the same integer-coordinate feasible set while avoiding that unrelated baseline assertion. No source constraint or mathematical comparison was weakened, and no baseline moved. The final regression runs fully under native Debug assertions and API stage checks.

All 23 committed tests pass in Release and fresh full Debug at clean marker `8386e51a6c`. The 16 repeated baseline/candidate-off solves and exact-option nvs09 activation also pass unchanged. Final logs are `tests-aggregate.log`, `tests-debug-aggregate.log` and `local-checks.json`. Both independent whole-current-source reviewers are refreshing written receipts for this corrected exact SHA; publication remains pending their closeout. Earlier approvals of active-box-only closure are superseded.


## Native FIXED-state invariants used by constant extras

The final constant-extra path does not call `SCIPvarGetNImpls` on a FIXED variable: that public getter requires an active variable and asserts this in Debug. Instead it relies on the verified native state transition. In frozen SCIP `var.c`, `SCIPvarFix` checks integral fixing feasibility, rounds integral values (including implied-integral types), clears clique/implication/VLB/VUB stores, asserts those stores empty, and only then assigns FIXED status. Its exact counterpart likewise asserts integrality and empties the stores before that status transition. A legal FIXED extra therefore cannot retain a deferred implication store. The independently inspected source ranges are approximately var.c 4814--4930 and 5050--5100; `SCIPvarIsIntegral` includes implied types in pub_var.h. This is a core representation invariant, not a claim that nonconstant aggregates are safe.

The independent reviewer confirmed this invariant and accepted the narrower constant-fixed-extra path. The explicit metadata checks remain for bounds, holes, VLB/VUB, original declared domains and integrality; every nonconstant inactive mapping is refused. No active-only getter, unsupported direct memory inspection or new fallback was added.


## Final retained-owner review resolution

The authoritative final commit is `8386e51a6c3f745a66ec283ad7ab838642eb0eb7`. Both required independent whole-current-source and mathematical receipts now explicitly approve it: `/root/lp_unused_prework` and GPT gpt-6.1-sol `/root/sol_protocol_review`. A fresh third independent GPT gpt-6.1-sol reviewer `/root/diagonal_attainment/scip_diagonal/final_sol_review` also reviewed the complete final feature and approved it. All independently ran the 23 committed tests in Release and full Debug. The canonical current receipts are `review-independent.md` and `review-gpt-6.1-sol.md`, with supplemental `review-gpt-6.1-sol-final.md`. The final GPT activation at clean marker `8386e51a6c` again fixed ten nvs09 coordinates to 9 and solved optimally at zero nodes with objective/bound -43.1343369180353.

The earlier active-box-only closure is explicitly withdrawn; the final proof authority includes retained inactive-variable domains and original mappings. Pure finite constant FIXED extras are supported under verified native fixing invariants and explicit domain checks, while nonconstant aggregates refuse. The carrier has implied-integrality type NONE. The static mathematical model is preserved during publication; legitimate equivalent/optimality-preserving earlier native presolve transformations are supported, while arbitrary callbacks changing the mathematical objective or feasible set during fixing events are outside the coordinator's declared contract.

The final normalized manifest, predeclared affected file and PR body have been refreshed with all three final review receipts and artifact hashes. No author push, PR creation, server rerun/dispatch, default flip, merge or `ready:true` publication has occurred. Root retains publication and benchmark authority.
