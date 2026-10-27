# Native count-frontier source and publication contract

Candidate `cf98703939f5b3e284e123ffaeb7102f8f743319`, branch `feat/count-frontier`, starts from frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The kernel was derived and written fresh. The earlier `solver_improvements/consolidated/features/structural_oracles/count_interface.py` and chapter 22 supplied the idea of keeping one resource total, not production code or benchmark evidence. The October 26 continuous-resource work is outside this finite exact binary method.

## Imposed current model

The native source has exactly two current global, nonmodifiable, active, enabled, checked, enforced and nondeleted constraints: one nonlinear row

    L <= p(x) + a z <= U

and one linear resource row

    ell <= sum_i q_i x_i <= u.

There are 2 through 64 explicit BINARY or INTEGER variables with exact global and local bounds [0,1], and one continuous carrier z. The carrier has the sole nonzero transformed objective coefficient c. Both c and a must be exactly +1 or -1. Thus the minimized transformed objective is c*z plus an offset owned by SCIP. The source recognizer does not admit binary linear objective coefficients beside the carrier. An explicit source epigraph with objective z avoids the native NL reader splitting a nonlinear objective's linear fields into separate binary objective coefficients.

Only finite integral literal constants, sums, products and powers zero through four are supported. Binary idempotence x_i^k=x_i is valid on the declared [0,1] integer domains. Continuous carrier products are not reduced by idempotence: any surviving carrier product with a nonconstant term refuses. Every syntactic child is read, including under zero multipliers and zero powers; an unsupported logarithm or division cannot be discarded as an algebraic cancellation. Depth, visit, term and expansion limits apply. No polynomial result is cached or reused across calls.

Raw resource coefficients and finite row sides must be exact integer literals with absolute value below 2^46. Repeated variable coefficients are summed with checked arithmetic. Divide all coefficients by their positive gcd g, and set the lower total to ceil(ell/g) and the upper total to floor(u/g). The implementation performs those signed integer divisions exactly, including negative sides. Infinite sides use the full attainable range. A nonzero resource vector is required. The normalized sum of absolute weights is at most 256; every partial total therefore lies in [-256,256] and its enclosing span is at most 257. No resource prefix is clipped to the final selected interval.

## Bound and attainer are separate obligations

Choose side=U when c*a<0 and side=L otherwise. The imposed nonlinear row implies

    c*z >= f(x) = c*a*(side-p(x)).

For every feasible point the imposed resource row also gives lower <= sum_i w_i*x_i <= upper. Consequently

    c*z >= B = min { f(x): x in {0,1}^n,
                              lower <= sum_i w_i*x_i <= upper }.

This is a count-conditioned floor. An unconstrained box minimum and an arbitrary count-feasible witness do not establish B. The new DP minimizes over the selected totals themselves, which closes that gap.

The exact elimination-tree proof, local cost ownership, signed subtree message invariant M(separator,forgotten total), complete child min-plus convolutions, virtual-root filtering, traceback and independent original-polynomial/resource replay are in `../kernel-mathematics.md`. Every monomial is charged once at its earliest-eliminated variable; every resource weight is charged once when that variable is forgotten. Constants are charged once at the virtual root. The parent child subtrees are disjoint, and their separators are subsets of the parent bag. These facts prove the recurrence by induction and recover a full attaining binary point.

The bound uses the actual imposed live rows, not a stored original-source certificate. No original/live canonical polynomial equality is needed for this live inequality. The solve contract is one static mathematical problem: valid equivalent or optimum-preserving presolve transformations remain supported. Arbitrary model-changing publication callbacks are outside this contract.

The count-conditioned minimizer is only an incumbent candidate for the complete model. The carrier z*=c*B must fit all its live global/local bounds. The full point must pass both SCIPcheckSol and SCIPcheckSolOrig before SCIPtrySolFree. Native clique, implication, VLB, VUB and domain-hole stores are not all covered by the current checker, so this bounded recognizer refuses them explicitly. The scan includes the carrier. Original and active variable counts must agree, and SCIPgetNFixedVars must be zero, excluding retained fixed, aggregated, multiaggregated or negated owners of any origin, including transformed-only owners. Active pricing and Benders are refused. Unknown NeedsCons=FALSE handlers and active counting are exercised through the complete point checker. There is no individual binary fixing.

After the attaining point is validated and submitted, B yields a lower bound on z when c=+1 or an upper bound when c=-1. SCIP retains objective offsets and original sense conversion. An empty selected-total set, refusal, overflow, failed check or interrupted kernel yields no bound or infeasibility claim. The wrapper does not search alternative tied minimizers when its chosen point fails a complete check.

## Arithmetic, allocation and stopping

The kernel admits polynomial coefficient absolute sum below 2^46. Each finite local or message cost is a sum of disjoint source terms; its absolute value is below this limit. Checked signed 64-bit additions are used, and INT64_MAX is a distinct infinity sentinel that is never added. Source integer additions and multiplications refuse before overflow and before exceeding the source magnitude cap. The 64-bit assignment representation never shifts by 64; the carrier uses a separate monomial flag.

The kernel limits separators to 11 variables, all output cells to 100,000, predecessor entries to 200,000, convolution candidates to 1,000,000, metered work to 4,000,000 and explicit array reservations to 32 MiB. Array accounting includes graph/plan metadata and simultaneously live prefix arrays and traces. This is a bounded allocation contract for explicit data structures, not a portable hard RSS theorem. Source extraction separately caps depth 64, visits 8,192, polynomial terms 4,096 and metered expansion work 300,000. No generic cache, node reservoir, OBBT or hull is introduced.

Source extraction and kernel work poll SCIPisStopped periodically, and the wrapper checks around complete point validation and submission, including immediately after SCIPtrySolFree before bound tightening. A stop during submission can leave an already validated incumbent stored; it yields no subsequent carrier tightening. Raw solution storage is freed on checker/stop refusal. Cooperative polling does not preempt an individual SCIP or user callback.

With presolving/countfrontier/enabled=FALSE, the callback returns immediately after reading that switch, before source recognition, allocations, random draws or model mutation. Default plugin registration is independent of PaPILO. Make and CMake both include the plugin; production source and the core tests support C++11.

## Local evidence and its limits

Eight committed core groups include 360 independent exhaustive original-assignment comparisons, signed prefixes outside the final interval, disconnected components, zero weights, 64-bit paths, exact resource and coefficient boundaries, stopping, width and each work/storage cap. Seven native integration groups cover constrained versus unconstrained minima; both bit declaration types; signed primitive rows; row sides and objective senses; exact bound/point publication; disabled, unchecked and unenforced rows; native carrier implication/VLB/VUB and clique refusal; counting and NeedsCons=FALSE checks; bounded inactive original owners; unsupported domains and coefficients; and the 64-variable half-count path.

The isolated zero-node integration tests disable other presolvers and inspect the exact tightened carrier bound and feasible stored original point; SCIP need not yet refresh its global dual bound in that artificial configuration. The separate normal default-route NL targets do prove primal=dual at zero nodes.

Two freshly generated explicit-epigraph NL targets use

    128*sum_{i=0}^{62}(x_i-x_{i+1})^2 - sum_i field_i*x_i,
    sum_i x_i=32,

with 64 bits. Positive fields are 1+i mod 3; signed fields are repeated choices from [-3,-2,-1,1,2,3] with Python Random seed 711257. An independent two-state chain recurrence gives constrained optima 64 and 139. The candidate, using exactly presolving/countfrontier/enabled=TRUE, publishes those exact primal/dual values at zero nodes. With a one-node cap the baseline and candidate-off retain the same incumbents but weaker bounds 0.500000000000966 and 20.4000000000001. Each off-check target and nvs03/nvs06 is run twice with each build; statuses, objectives, bounds, node counts and every LP-table call/iteration count agree. These are activation, correctness and proof-completion checks, not local timing or speedup claims.

The prospective full-set cohort is a metadata predicate, not a list chosen by improvement: 2 <= nbinvars+nintvars <= 64, nsemi=0, ncontvars<=1, 1<=ncons<=3, nlincons>=1. All ten matches, including structural refusals, are listed in affected.txt. Non-[0,1] integer domains are retained in the broad predicate because metadata alone does not expose the source bounds. Every one of the ten official cohort members was also run with the exact enabled option under a zero-node limit; none activates. The retained actual-source census is `census/source-census.json`. No official positive admission or solver-speed conclusion follows from the old prototype's 55/96 functional count or from these constructed targets. The protocol full-set decision, retained results, correctness investigation and recommendation remain pending.
