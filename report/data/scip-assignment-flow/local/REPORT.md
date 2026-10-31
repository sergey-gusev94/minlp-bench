# Native SCIP uniform-clique assignment flow

Commit: `eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f`.
Branch: `feat/assignment-flow`, created from frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Worktree: `/home/sgusev/worktrees/minlp-scip-assignment-flow`.
Switch: Boolean `presolving/assignmentflow/enabled`, default `FALSE`.
Exact planned `cand_opts`: `presolving/assignmentflow/enabled=TRUE`.
No PR, push, merge or server run has been performed by this implementation agent.

The implementation was written from scratch. Prior idea sources are `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/theory2471.md` and research `flow_assignment2474.py`, `compact_flow2472.py`. It does not copy their code. This mechanism differs from ordered-grid consecutive-block allocation and Monge assignment: it permits arbitrary signed unary costs, arbitrary missing choices and uniform positive within-group clique weights. Singleton choices with no quadratic edge are separate zero-curvature groups.

## Mathematics

Each item i chooses one allowed group g. A variable x_ig is Boolean, each item row sums to1, and group g has a uniform positive pair coefficient b_g. Its count k_g therefore has pair cost H_g(k)=b_g*k*(k-1)/2; a singleton group has b_g=0. Unary costs c_ig may have either sign and need not obey a Monge relation or any shared order. Group capacity U_g is its number of available item choices. There are no additional count bounds in this implementation.

For any group prices p_g define

    alpha_i = min_allowed_g(c_ig+p_g),
    beta_g  = min_integer_0<=k<=U_g(H_g(k)-p_g*k).

Every feasible assignment has objective at least `constant+sum_i alpha_i+sum_g beta_g`, since the terms `p_g*k_g` cancel. A feasible assignment attains that lower bound if its selected group minimizes every item's adjusted cost and its actual count minimizes every adjusted count cost. Discrete convexity reduces the count conditions to

    k_g>0:   b_g*(k_g-1) <= p_g,
    k_g<U_g: p_g <= b_g*k_g.

Those exact conditions, an original feasible assignment and exact objective equality form the independent publication certificate. Ties certify an attaining optimum and imply no uniqueness.

Construction uses a finite integral network: source-to-item unit arcs of cost0, allowed item-to-group unit arcs of cost c_ig, and U_g group-to-sink unit arcs of costs0,b_g,...,(U_g-1)*b_g. Nondecreasing marginal costs imply that an optimal assignment uses the cheapest k_g group slots. Source-to-sink flow of value N assigns each item exactly once. Integer capacities make every augmentation integral.

The code constructs a minimum-cost flow using exact Bellman-Ford shortest residual paths, augmenting N times. The initially acyclic forward graph has no negative cycle even with negative unary costs. A shortest augmentation preserves minimum cost for its flow value. A final zero-cost super-source Bellman-Ford pass gives potentials pi satisfying `cost(u,v)+pi_u-pi_v>=0` on every residual arc, or refuses if a negative cycle or resource/arithmetic failure is encountered. Set `p_g=pi_sink-pi_group`. Residual selected/alternative item arcs and used/unused marginal arcs imply the item and adjacent count conditions above.

The publication checker does not trust shortest paths, residual arcs, potentials or flow costs. It checks only the chosen original variables, captured source coefficients and derived group prices, then independently re-evaluates the full original polynomial. Algorithm failure, a partial flow, overflow, a negative cycle or an exhausted budget never grants a bound or fixing.

The independent mathematical review is `math-review.md`; its separate `math-check.py` constructed optimal assignments by exhaustive enumeration rather than the production flow implementation and passed242 models and controls. These establish the scoped theorem, not whole-solver speed.

## Source and publication contracts

Admission requires a whole-model minimization with exactly one free nominally continuous objective epigraph variable t of native objective coefficient1. Every other original variable is explicitly binary or integer with exact original bounds[0,1]. Their native objective coefficients may be arbitrary bounded signed integers. There must be at least two disjoint nonempty unweighted one-hot linear equality rows, covering every Boolean variable exactly once, and one nonlinear epigraph `P(x)-t<=0`. Every explicit constraint is global, checked, enforced and nonmodifiable.

Original source expressions are parsed before simplification can hide a restricted operand. The parser admits nested sums of integer polynomial monomials, products of monomial factors, value/variable leaves and powers0,1,2, with degree at most2. Scalar single-child sums inside monomials are accepted. It deliberately does not expand products of multichild sums. Every operand is visited even beneath coefficient0 or exponent0; domain-sensitive or unsupported operators cause refusal. Boolean squares are folded exactly; epigraph squares/products are refused. Fractional coefficients are outside the native scope.

Positive quadratic components must be uniform complete cliques with at most one available choice per item; every intergroup coefficient must vanish and every pair coefficient must be nonnegative. There must be at least one positive quadratic pair. Missing choices and varying assignment row sizes are supported. An isolated choice becomes its own zero-cost-curvature group, which is equivalent because it appears for only one item.

The full objective is the captured epigraph polynomial plus native unary objective columns. The flow uses their exact sum for c_ig. The published epigraph value is separately recomputed as P(x); it is not confused with the total objective when unary costs live in native columns. Constant objective offsets do not change the optimizer and are excluded from the diagnostic variable-objective log.

The code inspects a fixed snapshot of original variable identities and verifies exact original/live correspondence before construction. Mapped live variables must be loose with original Boolean domains or a free epigraph, equal local and global bounds, the captured native objective coefficients, and explicit binary/integer types for the choices. Original/live polynomial coefficients are captured independently and compared exactly. Live mapped constraints must remain active, enabled, checked, enforced, global, nonmodifiable and not deleted; current one-hot rows must retain exactly the mapped variable sets, unit coefficients and equality sides1.

Active pricing, active Benders decomposition, fixed/aggregated extra variables, a nonempty native clique table, any variable lower/upper bounds or implications, and original/global/local domain holes cause refusal. Every mapped variable, including the epigraph, is checked. Full `SCIPcheckSol` does not cover these native stores, so their absence is a separate prerequisite. The feature also requires strong dual reductions, which SCIP disables during reoptimization.

Before fixing, the original assignment point and epigraph are checked against both original and live SCIP models. After these external checker callbacks return, the code captures the original source again, rechecks exact equality with the proof's stored costs and row map, and repeats all live ownership/metadata checks. A committed regression checks a legal callback that changes the objective while reporting feasibility. This final rebind prevents the earlier proof from authorizing fixings after a callback changed its model.

Publication fixes one global optimum, including its epigraph. It preserves an optimum, not the entire feasible or optimal set. With the feature off the execution callback reads its switch and returns.

## Resource limits

Limits are256 total original variables including the epigraph,64 items,128 groups, expression depth64 and100000 expression visits per capture pass. Repeated shared DAG references count against that limit; the parser does not expand unbounded sums of products. At most four bounded expression capture passes are used on an admitted candidate: original and live before construction, then original and live after external solution checks. The network has at most194 vertices and1152 residual directed arcs. All successive shortest paths and the final price pass share a fixed5000000 residual-edge-visit budget. Exact arithmetic intermediates, source coefficients, costs, prices and published integer values must remain within2^45, safely inside int64 and exactly representable in binary64.

The code polls SCIP's cooperative stop condition at entry, every1024 expression or flow-edge visits, and immediately before fixing. Native original/live feasibility checker calls remain owning SCIP API calls, not forcibly interruptible operations. Refusal keeps ordinary SCIP search.

## Affected subset declared before measurement

Expected affected instances are all whole models satisfying the structural contracts above: disjoint one-hot assignment rows, arbitrary integer unary costs, complete positive uniform group cliques and optional missing choices, within the resource limits. Recognition inspects no model names or reference solutions.

A source-only census ran the native original-model recognizer on63 metadata-compatible members of `sets/full.txt`: original MINLPLib variable count3..255, no original continuous variables, and2..64 original constraints. The NL reader contributes the epigraph variable and constraint. No instance was admitted. This census did not transform models, construct flows, optimize or compare timing. The exact filter, every attempted instance, reader failures and admissions are in `census.py`, `census.json`, and `affected.txt`. The standard full-set decision run therefore has no expected affected member based on this inspected census. This is a material practical limitation, not a speedup claim.

Three constructed NL models exercise genuine arbitrary unary/missing-choice scopes outside the ordered-grid method. They are in `../discopt/assignment-target-{1,2,3}.nl`; the companion `../discopt/check_local.py` generates them and independently enumerates their optima. They show activation and correctness only. They do not establish a representative solver benefit.

## Local verification

The native Release build used the harness SCIP dependency versions: SoPlex8.1.0, PaPILO3.0.2 and Ipopt3.14.20. The exact configure invocation is reflected in `configure.log` and the build's CMake cache at `/home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow`. Four build jobs were used. Both the CLI and matching shared library were built from the feature source.

Commands and outcomes:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow --target scip unittest-presol-assignmentflow -j 4`: passed; `final-build.log` has no compiler warnings or errors.
- `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow -R '^unittest-presol-assignmentflow$' --output-on-failure`: passed the selected executable,12 committed contracts. Raw output: `ctest.log`.
- `bash /home/sgusev/work/minlp-campaign/assignment-flow/scip/verify-debug.sh`: passed12 contracts with Debug SCIP API stage checks and UndefinedBehaviorSanitizer. The script gives the exact compiler/link command against the matching frozen-baseline Debug library and directly compiles the final feature source. Raw output: `unit-debug.log`.
- `python3 /home/sgusev/work/minlp-campaign/assignment-flow/scip/check-local.py`: passed all3 constructed NL target activations and five repeated deterministic off-checks. Exact compared fields are in `local-results.json`, with every solve's raw statistics retained here.
- `python3 /home/sgusev/work/minlp-campaign/assignment-flow/scip/census.py`: source-only census63 attempted,0 admitted, no read failure.

The12 committed contracts cover exhaustive assignment agreement with arbitrary signed unary costs and missing choices; native unary-column epigraph publication and default-off behavior;48 additional randomized exhaustive models, alternating native and epigraph unary representations; rejection of an incorrect compact price certificate; nonuniform cliques and hidden logarithmic domains under a zero multiplier; hidden clique refusal; conditional epigraph implications; weakened current assignment rows and a legally changed current objective; active pricing; generic transformed-expression mutation; model mutation inside a solution checker; and work/arithmetic refusal.

Exact activation settings were `presolving/assignmentflow/enabled=TRUE`, `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100`, `limits/time=1000` (nonbinding). All3 NL cases activated and finished optimal with objective equal to bound, respectively−15,−11,−55, each with0 nodes and0 LP iterations. Native unary columns were preserved and correctly removed from the epigraph value before publication.

The off-check uses the default-off switch, `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and nonbinding `limits/time=1000`. Each of `nvs01`, `nvs02`, `nvs03`, `nvs04`, and `graphpart_clique-20` was solved twice by the frozen baseline and twice by the feature CLI. Every status, objective, bound, node count and all8 LP iteration categories were identical across each instance's four solves. Same-build reproducibility was checked explicitly.

All final local subprocesses set `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`. No local timing comparison, project-wide verification or CI inspection was performed.

## Review and protocol status

Two independent whole-code/mathematics reviewers approved the exact frozen candidate `eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f`. GPT gpt-6.1-sol independently passed the12 standard contracts and14 scratch tests, including120 additional exhaustive models, native/poly unary representations, missing choices, ten objective-offset checks, constraint authority flags and Debug/UBSan. The second reviewer independently passed14 Debug/UBSan scratch tests, including180 additional exhaustive cases, expired-budget, strong-dual and row-flag refusals, and the three final CLI activations; they also checked the five four-arm off-check records. Receipts are `review-gpt-6.1-sol.md` and `review-independent.md`. These distinct suites are not summed as unique coverage. The separate `math-review.md` covers the theorem and242 independent mathematical models; it does not replace either whole-feature review.

The protocol decision run remains to be scheduled by the root coordinator after reviews: `solver=scip`, `candidate=feat/assignment-flow`, `base=baseline`, `set=full`, `time_limit=60`, exact candidate option above and every other input default. Do not use `fresh_base`. Record all wrong results, losses, significant slowdowns, full-set and structurally affected-subset views, and the actual code-maintenance tradeoff. No decision is asserted here. The user has prohibited merging PRs.

## Limitations

The method supports a narrow whole-model structure, exact integer coefficients, no additional count bounds, no nonunit loads and no negative or heterogeneous pair curvature. Coefficient fractions, unsupported expression shapes, stronger current restrictions, native hidden stores and exhausted budgets conservatively decline. A complete flow is not a general MINLP certificate; only its independently checked original-source price proof and witness authorize the fixed optimum. No official-library admission or whole-solver speed improvement was observed locally. Full and dev are development-exposed; a protocol run has one solve per arm and normally reuses an earlier baseline. Interactions with other features remain unmeasured.
