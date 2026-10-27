# Exact constrained ordered count optimization

This derivation is specific to the implementation in the SCIP `feat/constrained-counts` worktree. It is a new derivation for this campaign; earlier R201–204 reports supplied the idea, not proof or performance authority. It concerns a finite binary assignment problem, not the continuous October 26 hull/decomposition research.

Let items be positions 0,...,N−1 on a common ordered unit grid. There are G groups, a full binary variable x[i,g] for each choice, and exactly-one rows sum_g x[i,g]=1. The minimized objective is

    constant + sum_i,g c[i,g] x[i,g]
      + sum_g sum_i<j p_g(j−i) x[i,g] x[j,g].

Each p_g is nondecreasing on {1,...,N−1}. Negative values are allowed. The unary matrix is Monge in the chosen orders:

    c[i,g]+c[j,h] <= c[i,h]+c[j,g]  for i<j and g<h.

Extra affine rows have coefficients a[i,g]=u[i]+v[g]. They therefore depend on an assignment only through its group counts, since their value is sum_i u[i]+sum_g v[g] k[g]. Finite lower/upper bounds and equalities are allowed. The implementation retains every extra row and refuses a row without this exact decomposition.

## Fixed-count optimum

Choose any assignment with k[g] items in group g and list that group's positions r[1]<...<r[k]. Strictly increasing integer positions imply r[j]−r[i]>=j−i. Monotonicity gives

    sum_i<j p_g(r[j]−r[i]) >= B_g(k)
    B_g(k) = sum_d=1..k−1 (k−d) p_g(d).

This argument uses no nonnegativity or convexity assumption. Consecutive positions attain equality in every summand.

At fixed counts, the Monge inequality permits removing every inversion of group labels without increasing total unary cost. Repeated inversion removal yields the unique sorted label pattern, up to zero-cost ties: first k[0] items in group 0, then k[1] in group 1, and so on. Thus this same consecutive-block assignment minimizes the unary part and simultaneously attains every pair-cost lower bound. It also preserves every extra count row. It is therefore an original global optimum among assignments with the prescribed counts.

Consequently a global original optimum is obtained by minimizing

    constant + sum_g ( B_g(k[g])
      + sum_i=S[g]..S[g]+k[g]−1 c[i,g] )

over integer counts summing to N and satisfying all exact count rows, where S[g]=sum_h<g k[h]. Neither B_g nor this objective must be convex. Selecting only the cheapest feasible blocks without a complete count optimization would be insufficient.

## Count algorithms

When every row reduces to bounds on a single count, dynamic programming uses the state (g,t): the minimum cost of assigning the first t items to the first g groups. A transition chooses an allowed count k, adds the exact cost of the next consecutive block and moves to (g+1,t+k). Induction on g proves the state optimum; the terminal (G,N) value and stored predecessor counts give a global optimum. Work is O(G N²) integer operations and O(G N) state storage after prefix/block preprocessing.

For general coupled count rows, the implementation enumerates all count vectors consistent with per-group bounds and total N, then checks every remaining row. It accepts only a completed search. The number of complete count vectors is capped at 20,000 and the shared work counter at 500,000. If a cap or stop condition interrupts the search, previously found candidates confer no optimum/fixing authority and the ordinary solver continues. An empty count domain also declines rather than publishing a new infeasibility certificate.

## Source recognition and exactness

The native presolver admits at most 256 binary columns plus one free continuous epigraph with objective coefficient one, at most 64 items, 8 groups and 24 count rows. It reads original constraints before ordinary simplification; source handlers must be linear or the sole nonlinear objective epigraph. The native linear objective on binary columns is added to the polynomial cost before count optimization. The epigraph attainer is the resulting assignment cost minus that native linear contribution. Any separate original objective offset stays with SCIP, changes no optimizer, and is not included in the logged assignment cost. Integer coefficients and every intermediate arithmetic result are bounded by 2^40 and hence exactly representable in binary64 and int64. Overflow, fractional coefficients, unsupported syntax, products of sums and domain-restricted operations decline. Zero scales never bypass inspection of an unsupported child. Boolean square folding is applied only to verified original {0,1} integer columns.

Nonzero pair-graph components identify the groups. Each must be a complete clique of the same size; every group must occur once in each exact assignment row. An anchor group with strictly increasing distance costs identifies an endpoint and sorts the common positions. All original pair entries in all groups are then checked for the claimed nondecreasing Toeplitz profile. Thus the endpoint heuristic supplies only a proposal, never authority without full coefficient verification. Zero-edge/disconnected or all-constant profiles may decline despite a mathematical representation.

Group ordering is proposed by sorting c[N−1,g]−c[0,g] in descending order. The implementation then checks every adjacent 2×2 Monge inequality exactly. Summing those inequalities yields every larger rectangle inequality, which is the condition used in inversion removal. Tied slopes have no special assumed property; a proposed tied order must pass the same full adjacent checks.

For an affine side row, u[i]=a[i,0]−a[0,0] and v[g]=a[0,g] are proposed and every original coefficient is checked. The constant sum_i u[i] is shifted from both finite sides. Subtracting one common coefficient from all v[g] shifts the sides by that coefficient times N. Before a row authorizes this new topic, its normalized sides are compared with N times the minimum and maximum group weights. Those are the exact extrema on the whole count simplex, so an individually tautological row is ignored. A single nonzero remaining coefficient in a nontrivial row yields exact integer count endpoints by floor/ceiling division, including negative coefficients; otherwise the row remains coupled.

An existing unconstrained uniform-unary grid count model declines: a genuine extra count row or a unary variation that cannot be removed as item potentials is required. This isolates the extension from the separate R200/grid-count feature.

## Native proof ownership and publication

The proposed binary point is independently evaluated against the original captured polynomial and every exact count row. The theorem's bound must equal this original assignment cost exactly. Before fixing anything, the presolver requires unchanged transformed variable bounds/status/objective, explicit integer/binary transformed types (weakly implied continuous types do not suffice), a bijection between all original and live constraints with active/enabled live rows, exactly equal mapped linear coefficients/sides, and an equal exactly parsed live epigraph polynomial. This is needed because weakening a transformed assignment row can invalidate the original lower bound even when the old optimizer remains feasible. Full original and live SCIP solution checks are additional guards.

The feature refuses active column pricers and active Benders decompositions: their possible columns or hidden feasibility/objective semantics need not be represented by the inspected rows. It also refuses global clique metadata, fixed/aggregated extra variables, variable lower/upper bound stores, both implication lists and original/global/local holes on all mapped columns, including the epigraph. Full solution checks do not certify these native stores. The absence check runs before and after solution callbacks, immediately before any fixing. Strong dual reductions must be enabled, which also preserves existing reoptimization restrictions. Only after all checks does optimum-preserving fixing retain one exact original/live global optimizer. The normal SCIP solve then publishes its ordinary objective/status/bounds; numerical certificate semantics are not relabeled as formal exact-arithmetic verification of SCIP.

The default-off path reads its switch and returns before source inspection, memory allocation or mathematical work. These facts require independent code/math review and deterministic baseline/off checks; this note alone is not that review.

## Limitations and measurements

No solver timing benefit is inferred from the smaller finite problem or from this derivation. Local constructed cases establish activation/correctness only; the full 60-second server comparison must decide solver benefit. Missing choices, arbitrary item coupling, continuous variables beyond the objective epigraph, all-constant profiles without a recoverable order, and models outside the explicit arithmetic/work caps decline. The independent report must distinguish every implementation restriction from the broader mathematical theorem.
