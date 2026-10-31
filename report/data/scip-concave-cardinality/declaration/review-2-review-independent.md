# Independent complete native code and mathematical review

Candidate: `dda08aca5abdcdc59a718176babdf4b84dbf26ed`, branch `feat/concave-cardinality`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Reviewer: `/root/discopt_boolean`, independent of this feature's authors. No feature source, documentation or committed tests were edited during this review.

Verdict: **approved**. No unresolved mathematical, correctness, overflow, source-authority or integration finding remains in the declared bounded native scope. This is a pre-benchmark correctness review, not a performance decision.

## Complete mathematical check

I independently derived the conjugate identity `-r^2/D = min_lambda (D*lambda^2/4-lambda*r)` for positive `D`, with equality at `2*r/D`. The Boolean feasible set with a complete allowed-count interval is finite, so the joint minimum commutes and is attained. For any globally minimizing vector and its matching parameter, its selected coordinates minimize the affine scores for that count; otherwise the better affine vector would strictly improve the original objective. Every tied affine minimizer at that parameter has original objective no greater than the global minimum and therefore equal to it. This proves that a consistent adjacent open-interval order supplies an optimum even at simultaneous crossings. Identical permanent lines can keep stable index order.

The initial increasing `(u,a,index)` order is correct at negative infinity. Exact rational pair crossings cover every order interval, including both unbounded ends. The implementation groups simultaneous crossings by exact cross-products, builds components on touched endpoints, verifies equal score heights and contiguous positions, then reorders each block by decreasing weight and index. All blocks are updated before recording candidates. Prefix sums at a block's final position are unchanged, so only its internal prefixes need new consideration; all initial allowed prefixes, including count zero and the full count, are considered. The stored event/count and replay recover precisely the selected candidate. No partial sweep can authorize fixing.

The attained-chord precheck is a correct cheaper proof. Sorted weight prefixes give the minimum and maximum feasible resource totals over every allowed count. On that interval, `-r^2 >= -(l+h)*r+l*h`. Minimizing the resulting affine scores over all permitted counts is a valid lower bound on the scaled objective. An attainer with weight `l` or `h` reaches the bound. Opposite weight tie orders select the extremal attainable resource among score minimizers at each count, so any such endpoint certificate is found. If no endpoint attains the lower bound, the complete kinetic sweep remains required. Signed, zero and repeated weights, repeated intercepts, nonunique optima, and both count endpoints are covered.

I also checked the exact rank-one recognition formula. The parser retains square coefficients rather than first folding Boolean squares into affine costs. With `H_ii=2*q_ii`, `H_ij=q_ij`, a negative pivot and `u_i=H_pi`, `D=-2*H_pp`, every exact identity `H_ij*H_pp=u_i*u_j` proves the full negative rank-one quadratic, including absent coefficients and zero rows. Maximization sign normalization, original integer binary-coordinate objective coefficients, nonlinear carrier row costs, and original objective offsets are transported consistently. Offsets stay with SCIP because they do not change the optimizing vector.

## Exact native arithmetic and parser

I read the complete 919-line presolver, its header and default-plugin/build registration, all 25 committed contracts, and the entire derivation. Integer source literals, intermediate term coefficients and accumulated coefficients are checked at magnitude `2^40`. All children are visited before applying zero sum coefficients or powers, so unsupported domains are not erased. Factored and expanded forms are both supported within the term, work and depth caps. Unsupported operators, nonintegral coefficients, carrier products, extra coordinates or higher-degree terms decline.

The 128-bit arithmetic bounds are sufficient. Source Hessian/weight magnitudes are at most `2^41`, and `D <= 2^42`. For at most 70 coordinates, prefix affine costs remain below `2^47` and weight sums below `2^48`; objective and chord numerators remain far below signed 128-bit range. Rank products, rational crossing comparisons and event-height comparisons also remain far below that range. The intermediate event differences and prefix sums fit signed 64-bit integers. All casts are taken only after bounded finite integer checks, or after cardinality endpoints are known to lie inside the bounded count range. Platforms without native signed 128-bit arithmetic conservatively register the switch and decline.

Parser revisits, term copies/products, rank checks and sweep updates charge a bounded work allowance. Shared graphs cannot create unbounded path expansion because recursion depth, term-vector size and work are capped. The solving-clock guard and SCIP stop checks are cooperative; neither the proof nor this approval claims a hard wall-time bound for a fixed-size sort or native feasibility check.

## Closed source/live authority and reduction type

The source consists of every original coordinate and constraint: full `[0,1]` binary/integer domains, exactly one free continuous carrier with objective coefficient one, full unit-weight cardinality rows, and one correctly oriented nonlinear epigraph/hypograph row. Every admitted row must be global, enforced, checked and nonmodifiable. The code then audits every original-to-live mapping, loose status, full domain, original/global/local bounds and holes, live objective coefficient, constraint handler/flags/sides, full cardinality row identity and exact nonlinear polynomial.

The visible-row census alone is not the authority premise. The presolver also refuses active pricing, active Benders, reoptimization, native cliques, variable-bound relations, implications, original/global/local holes, changed local bounds, unknown handlers operating without explicit constraint objects, and active solution counting. The source/live variable and constraint counts, plus each required mapping, exclude unaccounted active restrictions. These checks address models whose feasible set is owned partly by native stores outside the visible rows. The proof uses SCIP's ordinary built-in linear/nonlinear handler contract and unique handler names; it does not assume arbitrary foreign feasibility callbacks are harmless.

The completed exact calculation proves an optimizing Boolean vector for that closed complete model. Full original and live solution checks run before any change, with the carrier evaluated by SCIP's native expression evaluator. Only Boolean coordinates are fixed, and only with strong dual reduction permission. The feature intentionally retains one optimum and can remove other optima; it does not claim uniqueness. It supplies no native objective bound, objective cutoff row or incumbent and leaves the carrier and objective evaluation to ordinary SCIP processing. The distinction matters: a valid additional cut only strengthens a relaxation, while fixing one optimizing vector requires the closed feasible-set authority and strong dual permission checked here.

The switch is false by default. Its off execution returns before any recognition. Standard CMake and Make builds, exported header, plugin copy/free lifecycle, and platforms without the required integer type were inspected. The final worktree is clean and its CLI identifies GitHash `dda08aca5a`.

## Independent verification on the final SHA

Release contracts:

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-concave-cardinality -R '^unittest-presol-concavecardinality$' --output-on-failure
```

The targeted CTest passed. I separately rebuilt and ran the committed contracts against the frozen baseline's Debug library with undefined-behavior sanitization, using the same source and a separate reviewer output directory:

```sh
bash /home/sgusev/work/minlp-campaign/concave-cardinality/scip/independent/verify-debug.sh
```

Result: **25 tested, 25 passing**, no failures, crashes, UBSan diagnostic or memory leak. These contracts cover rank/source grammar, min/max and offsets, direct coordinate objective costs and NL-style integer domains, simultaneous crossings, count endpoints, arithmetic boundaries, actual native fixings, changed live rows/objectives, native cliques and variable bounds, inactive coordinates, pricing, strong dual permission, active counting, hidden owner handlers, work limits, and shared-domain refusals.

I authored a separate C oracle and compiled it with the final feature source and UBSan, linked to the baseline Debug library. It checked **500** independent signed integer rank-one/cardinality models against every Boolean assignment. Curvature and pivot scaling vary, producing positive denominators beyond one. Both the complete sweep and the combined chord/sweep route return the independently enumerated optimum and an attaining original vector. The final source was recompiled for this probe after the commit was frozen. Result: all cases passed; no undefined behavior or memory leak.

Sources and logs: `independent-oracle.c`, `independent/independent-oracle`, and `independent/independent-oracle.log` beside this receipt. This oracle is separate from the committed 160-model exhaustive loop and is not added to its coverage count.

I independently replayed the actual solver checks into separate reviewer paths:

```sh
python3 /home/sgusev/work/minlp-campaign/concave-cardinality/scip/independent/check_local.py
```

All **six natural NL activations** pass with exact planned `presolving/concavecardinality/enabled=TRUE`: minimization, maximization, count interval, small kinetic fallback, 70-coordinate chord and 70-coordinate kinetic targets. Three use the chord and three the full sweep. They return the known optimal objective/bound, zero nodes and zero LP iterations, and print the native certificate activation record.

The same script ran **16 fresh-process off-check solves**: two frozen-baseline and two feature-off repetitions on each of `rank4-min`, `nvs01`, `nvs02`, and `ex4_1_1`. One LP thread, one maximum parallel thread, a 100-node limit and a nonbinding 600-second limit were used. Status, objective, bound, node count and all recorded LP-iteration categories match exactly within and across builds. No off solve prints feature activation.

Review artifacts are `independent/tests-release.log`, `independent/tests-debug-ubsan.log`, `independent/independent-oracle.log`, `independent/local-checks.log`, `independent/local-results.json` and individual solver logs. I also checked `git diff --check` and the clean final commit identity. No repository source edits, network action, PR publication, benchmark dispatch or merge was performed by this reviewer. These local checks establish no timing claim or official-library speed benefit.
