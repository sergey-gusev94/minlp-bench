# Independent GPT gpt-6.1-sol final review

Verdict: **PASS** for complete clean commit `8386e51a6c3f745a66ec283ad7ab838642eb0eb7`, relative to frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Reviewer: independent agent /root/diagonal_attainment/scip_diagonal/final_sol_review, GPT gpt-6.1-sol. Date: 2026-10-27.

I reviewed the entire seven-file baseline diff, all 741 production-source lines and 585 test-source lines, build/default-plugin wiring, header/API, handoff, earlier independent receipt and local verification script/records. This is a fresh whole-feature review, not approval inferred from an earlier SHA. I made no feature-source edits. No unresolved correctness blocker was found.

## Mathematics

For the recognized independent common positive integer box, write F=C+sum_i f(x_i)+sum_j H_j(sum_i log x_i), with H_j(s)=c_j beta_j^p_j exp(p_j s), c_j<0 and beta_j>0. H_j''<=0 for every stored real exponent, including negative or zero. Jensen on n log(x_i) yields F(x)>=sum_i F(x_i,...,x_i)/n. The identical univariate and constant contributions match exactly. Hence the smallest diagonal is globally optimal; strict uniqueness among diagonal values implies any different integer vector has strictly larger F, since at least one term of its diagonal average is strictly larger. No univariate convexity or strict product concavity is needed.

The code retains each binary64 exponent as its exact real value and evaluates the full source on diagonals rather than rounding n*p. It fixes only the unique integer coordinates and leaves the nonlinear epigraph and native objective/bound publication in place.

## Numerical authority

I independently checked the implemented series bounds. Log range reduction gives q in [0,1/3]; the 64 retained odd terms end at q^127/127 and the remaining sum is at most q^129/(129*(1-q^2)), with the outside factor two applied to the whole result. The same construction supplies log(2); multiplication by signed integral binary exponents uses directed intervals.

Exp reduces |t| exactly by powers of two to <=1/2, retains degrees 0 through 32, and bounds the omitted tail by (t^33/33!)/(1-t/34). Directed squaring and reciprocal for negative arguments preserve enclosure. General powers use positive-base log intervals and monotone endpoint exp intervals; negative exponents are correctly handled by signed interval multiplication. Nonnegative integral powers use directed multiplication.

No libm transcendental result authorizes reduction. Source children are evaluated even under zero weights/powers. Nonfinite/saturated arithmetic, undefined domains, unsupported expressions, work/depth limits, absent rounding control or nonseparated intervals refuse. Bounds are deliberately conservative; they need not recognize every mathematically eligible model.

## Model ownership and lifecycle

Current rows/objectives/expressions are read immediately before proof. The recognizer requires the sole checked/enforced active enabled nonlocal nonmodifiable nonlinear epigraph, one free real carrier with objective one and no implied integrality, explicit integer/binary coordinates with objective zero and common positive finite domains. Exact template multiset matching and complete positive products exclude hidden asymmetry. Pricing, active Benders, disabled strong dual reductions, active counting and unknown no-constraint feasibility handlers refuse. Cliques, implications, VLB/VUB and domain holes refuse. Every proved coordinate is checked against current local/global bounds and active status before the first mutation.

Crucially, the final code also scans removed variables: AGGREGATED, MULTAGGR and NEGATED extras are rejected. Genuine constant FIXED extras are admitted only after finite singleton/local/metadata checks; original mappings, raw bounds, holes and explicit integrality are checked. I inspected the native SCIPvarFix and SCIPvarFixExact transitions in var.c: integral values are rounded/asserted, implications/VBs/cliques are cleared before FIXED status. Thus avoiding the active-only SCIPvarGetNImpls getter on FIXED extras is justified by the pinned core invariant.

The bounded removed-multiaggregate regression is substantive: z=.25(x0+x1) in [.5,.75] excludes visible winner (2,2,2) even after row deletion. Final refusal closes the earlier active-box-only gap. The harmless fixed-extra control preserves three actual fixings. Earlier receipts approving active-box ownership alone do not authorize earlier commits. Legal equivalent or optimum-preserving earlier presolve transformations are covered; arbitrary callbacks that change the optimization problem while reduction events are published are outside this static-model contract.

The off callback returns immediately after reading the switch. The switch defaults FALSE. Copy/free callbacks and both build systems are wired. The first-round, bounded-work implementation makes no unsupported primal/bound publication.

## Independent validation

I checked exact HEAD and clean status and ran git diff --check against the baseline successfully. I rebuilt the Release unittest target with:

    /home/sgusev/minlp-bench-data/conda/scip-deps/bin/cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal --target unittest-presol-diagonal -j 4

The build reports clean Git marker 8386e51a6c. I independently ran both targets:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal -R '^unittest-presol-diagonal$' --output-on-failure
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal-debug -R '^unittest-presol-diagonal$' --output-on-failure

Both pass. I additionally ran the Debug executable with --verbose: 23 tests, 23 passing, zero failing or crashing. Coverage includes actual optimization/fixing, ties/domain errors, syntax/sign/product guards, source edits, hidden feasibility handlers, counting, clique/VLB metadata, removed-variable ownership and fixed-extra activation.

I inspected rather than reran the author's complete four-instance repeated baseline/candidate-off records and exact-option activation. Those records show identical status/objective/bound/nodes/LP iterations across four off records per instance, and nvs09 activation with presolving/diagonal/enabled=TRUE, ten coordinates fixed to 9, objective/bound -43.1343369180353 and zero nodes. The baseline tolerance-based objective difference remains documented. No independent timing or speed claim is made.

This receipt satisfies the whole-feature correctness review scope of PROTOCOL.md section 3.4 at the named final SHA. It does not authorize a server run, push, default flip, merge, or ready:true publication, and it does not decide performance.
