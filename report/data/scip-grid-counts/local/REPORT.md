# Exact ordered-grid assignment clique counts in SCIP

Implementation commit: `fd6257cc8352f7ed0f103590f9a24d74f1de5227`.
Branch: `feat/grid-counts`, created from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Worktree: `/home/sgusev/worktrees/minlp-scip-grid-counts`.
Switch: `presolving/gridcounts/enabled`, Boolean, default `FALSE`.
Planned exact `cand_opts`: `presolving/gridcounts/enabled=TRUE`.
No PR, push, merge, or server run has been performed by this implementation agent.

The implementation is newly derived and written. R200 supplied the idea and the specific warning about hidden expression domains; its prototype code was not copied.

## Mathematics

Let N ordered grid positions be assigned to G groups. Write x_rg in {0,1} with sum_g x_rg=1. The objective, apart from a constant, is

    sum_g [ c_g sum_r x_rg + sum_{r<s} (a_g |r-s|+b_g) x_rg x_sg ],

where a_g,b_g are nonnegative and the coefficients are strictly positive for distinct positions. Every group has the same position ordering; c_g may have either sign.

For a group occupying k positions r_1<...<r_k, use the gap identity

    sum_{i<j}(r_j-r_i)
      = sum_{l=1}^{k-1} l(k-l) (r_{l+1}-r_l)
      >= sum_{l=1}^{k-1} l(k-l) = (k^3-k)/6.

The lower bound is attained by k consecutive positions, including k=0 or1. Hence the exact objective contribution at count k has lower bound

    C_g(k)=c_g k+a_g(k^3-k)/6+b_g k(k-1)/2.

For any nonnegative integer counts summing to N, placing one consecutive block per group partitions the common order and attains every lower bound simultaneously. Therefore minimizing the original objective is equivalent to minimizing sum_g C_g(k_g) over those counts.

The next marginal at current count k is

    Delta_g(k)=c_g+a_g k(k+1)/2+b_g k.

Its difference Delta_g(k+1)-Delta_g(k)=a_g(k+1)+b_g is nonnegative. Repeatedly selecting the smallest available next marginal takes N smallest marginal entries, respecting each sorted group prefix. This gives a globally optimal count allocation. Ties select an attaining optimum; no uniqueness is assumed. If all a_g=0 any common order works. At N=2, choosing a_g=0,b_g=the single pair weight gives the same count costs.

## Source and arithmetic contracts

Recognition examines every original constraint and original expression rather than a simplified objective. Admission requires:

- Minimization, one free continuous variable t of objective coefficient1, and every other variable declared integral with original domain exactly[0,1] and zero direct objective coefficient.
- Exactly N disjoint unweighted assignment equalities with RHS1 and equal row size G, covering every Boolean variable once; and one nonlinear epigraph P(x)-t<=0. All constraints are global, checked, enforced, and nonmodifiable.
- Only bounded integral coefficients and everywhere-defined polynomial expression operators: sums and monomial products, variable/value leaves, and powers0,1,2. Every operand is inspected, including an operand under multiplier0 or exponent0. Unsupported domain-sensitive operators cause refusal. The parser folds Boolean squares exactly but refuses an epigraph square or product.
- Every nonzero quadratic edge has positive weight. Its connected groups must be complete cliques with one variable per assignment row; intergroup weights must vanish, and linear coefficients must be uniform within each group.
- All pair coefficients must exactly match one verified common ordered grid with nonnegative integral a_g,b_g. Fractional coefficients are conservatively outside this native implementation's scope.
- At most512 total original variables,128 assignment rows,16 groups,200000 expression visits per original or live expression pass and depth64. Each integer arithmetic intermediate stays within2^40, making it exact in int64 and exactly representable as binary64.

Active variable pricing and Benders decomposition are outside the closed-model scope and cause refusal. Native clique entries, any fixed or aggregated extra variables, variable lower/upper bounds, implications, and original/global/local domain holes also cause conservative refusal, even when redundant. All mapped variables, including the epigraph, are checked. These restriction stores are not covered by a complete `SCIPcheckSol` call. Mapped live constraints must remain active, enabled, checked, enforced, global, nonmodifiable and not deleted. Current assignment rows must have exactly the same mapped variable sets, unit coefficients and equality sides1; an independent parse of the live epigraph must match every original polynomial coefficient exactly. Every transformed Boolean must retain an explicit binary or integer type, zero objective coefficient and original bounds; the continuous epigraph must retain a finite positive objective coefficient. Positive objective scaling and constant offsets do not change the optimum.

Before publication, the code recomputes the original recognized polynomial at the constructed point independently of the count-cost calculation, checks every assignment, and compares its exact objective with the count lower bound. It then verifies the point with SCIP in both original and transformed models. Transformed variable and constraint counts must match the original model, every transformed variable must remain loose, and all variable bounds must remain equal to their original bounds.

Publication fixes all variables, including the free epigraph, to the checked global optimum. This is an optimum-preserving strong dual reduction, so it is disabled when SCIP disallows strong dual reductions. With the feature off its execution callback reads the switch and returns.

## Affected subset declared before measurement

All MINLPLib instances whose whole model matches the structural contracts above are expected to change. The inspected official complete ordered-grid clique family is `graphpart_clique-20`, `graphpart_clique-30`, `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60`, `graphpart_clique-70`. Recognition uses no instance names or reference values. This subset is chosen from structure, before any server timing.

## Local tests

1. Native Release build with harness SCIP dependencies (SoPlex8.1.0, PaPILO3.0.2, Ipopt3.14.20), target `scip`, four build jobs, passed. The configure/rebuild/build logs are in this folder.
2. Thirteen committed Criterion contracts passed. The same final source also passed all13 contracts linked against the matching frozen-baseline Debug library with UndefinedBehaviorSanitizer and Debug API stage checks. Contracts compare the result against exhaustive assignments on a nontrivially permuted5-position,3-group model with negative and positive linear costs; cover constant cliques and N=2; reject a non-grid edge; reject an additional restriction; reject log(x) hidden under multiplier0; refuse proof-arithmetic overflow; test default-off registration plus actual presolver fixing on a solved model; refuse active variable pricing; refuse a disabled mapped source constraint; refuse weakened live assignment sides; refuse a changed live objective applied by a higher priority presolver in the legal presolving stage; solve a public hidden-clique counterexample correctly by refusing count fixing; and refuse an epigraph implication that leaves its unconditional bound unchanged. The Debug executable compiled the new presolver directly from its final committed source. Its exact compile and run command is `bash /home/sgusev/work/minlp-campaign/scip-grid-counts/verify-debug.sh`. Tests use the Criterion `SCIP_CALL` assertion macro, so an API failure fails the test in Release and Debug builds.
3. The standard command `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts --target unittest-presol-gridcounts -j 4` passed, followed by `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts -R '^unittest-presol-gridcounts$' --output-on-failure`, which passed the selected executable with all13 contracts. Its raw verbose result is `unit-cmake-verbose.log`.
4. `python3 /home/sgusev/work/minlp-campaign/scip-grid-counts/check-local.py` passed all6 activation cases and5 deterministic off-check instances. The script and every raw log are retained here; `local-results.json` has all exact compared fields.

The activation settings in `on.set` contain exact planned `cand_opts` `presolving/gridcounts/enabled=TRUE`, plus `lp/threads=1`, `parallel/maxnthreads=1`, node limit100, nonbinding time limit1000. All6 models activated and finished optimal with objective equal to bound:147,495,1183,2312,3990,6348, respectively. They each reported0 solving nodes and0 LP iterations.

The off-check uses `off.set`: `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, `limits/time=1000`; the feature switch is omitted, preserving its default-off state. For each of `nvs01`, `nvs02`, `nvs03`, `nvs04`, and `graphpart_clique-20`, two solves of the frozen baseline binary and two solves of the feature binary gave identical status, objective, dual bound, node count and all8 LP iteration categories. No time budget bound; the node-limited cases reported node limit and the others optimality. The comparison script checks repeated same-build reproducibility before accepting the cross-build result. The frozen baseline binary was `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip`; the feature binary is `/home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts/bin/scip`.

Every final target and off-check subprocess used `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`; the report records no local timing comparison.

Independent code review found and corrected missing active-pricer and original/live model ownership guards. A trial zero-subproblem Benders mock was invalid in the baseline core lifecycle; it was removed. Its API error exposed that the original test macro could merely log errors in Release, so all fixture API calls now use Criterion assertions. A transformed-objective fixture was then moved into a legal presolving callback to satisfy Debug stage checks. The final13 tests, six activations and20 off-check solves passed after all corrections.

No solver speed claim is based on these local runs. No CI status or project-wide test was inspected or run.

## Limitations

This is a deliberately narrow whole-model presolver. Fractional coefficients, non-grid weights, extra linking restrictions, incomplete group cliques, group-count bounds and missing assignment choices are refused. It fixes one optimum and therefore does not preserve the entire feasible or optimal set. It supplies no general relaxation cut or numerical LP certificate. The exact proof concerns the integer-coefficient source model; numerical SCIP checks are an additional publication guard. Whole-solver speed and overhead remain for the protocol decision run. No feature interactions have been measured.

## Superseded implementation and run

The earlier approval of commit `83b6f2aa85ab797dfd35946b4027fc33418195d7` was withdrawn after an additional independent review found a concrete correctness bug. A legal native clique bans two literals selected by the count attainer. `SCIPcheckSol` accepts that point because its handler loop does not validate the native clique table. The old feature then fixed all11 variables and reported infeasibility, whereas the off arm and an independently constructed reversed-block point establish optimum3. Raw evidence is retained in `hidden-owner-review.c`, `hidden-clique-on.log`, and `hidden-clique-off.log`.

The correction in `fd6257cc8352f7ed0f103590f9a24d74f1de5227` conservatively refuses all native hidden restriction stores before fixing. Two committed public-API regressions cover the exact clique failure and a conditional epigraph implication with unchanged unconditional bounds. All13 Release and Debug/UBSan contracts, all6 target activations, and the20 repeated off-check solves passed again after the correction. Two independent reviews approved the corrected exact commit. GPT gpt-6.1-sol independently passed CTest13 and16 hidden-owner/proof probes, including the corrected clique example. The second reviewer independently passed CTest13, final Debug-linked UBSan13, and the corrected clique example. Both receipts explicitly withdraw the prior83b6 approval and bind only the corrected commit; see `review-gpt-6.1-sol.md` and `review-independent.md`.

Benchmark run `40461715337` was launched for the superseded implementation. The coordinator was instructed to cancel it; this implementation agent does not assert the resulting run status. It must not supply the final feature decision. The report must retain its run ID and the code-bug reason for supersession, then record the corrected decision run after fresh approvals.

The uniform signed-linear-cost theorem applies when those costs are represented inside the objective epigraph. This native admission rejects direct binary-variable objective coefficients; an NL reader that extracts nonzero unary costs into those columns will therefore cause refusal. The six intended official models have zero unary costs. No broader direct-objective route was added during the correctness correction.
