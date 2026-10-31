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

For coupled count rows not admitted by the interval method below, the implementation enumerates all count vectors consistent with per-group bounds and total N, then checks every remaining row. It accepts only a completed search. The number of complete count vectors is capped at 20,000 and the shared work counter at 500,000. If a cap or stop condition interrupts the search, previously found candidates confer no optimum/fixing authority and the ordinary solver continues. An empty count domain also declines rather than publishing a new infeasibility certificate.

## Interval-quota frontier

The existing sorted-block theorem and source/live/native ownership contract are unchanged. The new step replaces complete count-vector enumeration when every retained count row has the required interval form. All references to group positions below use the already verified Monge order, not declaration order.

Let a retained row have coefficient vector a and integer sides l,u. Find two distinct levels base and base+delta, delta nonzero, whose second level occupies exactly one contiguous group interval [s,t]. Try the complementary level as well. When both choices are intervals, prefer the prefix interval (s=0), since its initial prefix total is known and needs no memory. A row with more than two coefficient levels or neither contiguous choice is not eligible for this DP. Since total group counts equal N, the row is exactly

    l - base*N <= delta * sum_{g=s}^t k_g <= u - base*N.

Signed integer ceiling and floor division normalize this to L <= sum_[s,t] k_g <= U, intersected with [0,N]. Infinite source sides remain absent. A contradictory interval produces no attaining point; it does not authorize an infeasibility result. The source row remains retained for the final exact original quota check.

Write S_j=sum_{g<j} k_g. An interval row is L <= S_(t+1)-S_s <= U. At the boundary before processing group j, keep the used total S_j and the saved S_s for each distinct nonzero start s<j whose row has not yet closed (some corresponding end is at least j). S_0=0 is implicit. A start equal to j uses current S_j directly. Rows sharing a start share one saved value. Before optimization, compute these start sets at every boundary; more than two saved starts makes the interval method inapplicable and preserves the old complete-enumeration fallback.

A transition chooses the next count k_j within existing per-group bounds and N-S_j. Add the exact existing block cost

    phi_j(S_j,k_j) = B_j(k_j) + P_j(S_j+k_j)-P_j(S_j).

Test every row ending at j using the new used total minus its remembered start prefix. Reject an invalid transition. At the next boundary, remember S_j for newly opened starts and forget any start whose final row has closed. Store the cheapest cost for each resulting tuple (new used total, retained start prefixes).

This merge is exact. At a fixed boundary, equal tuples give the same future block costs because their used total is equal. They give the same future quota tests because every past start still needed by an unclosed row is retained. Closed rows have already been tested, and starts not yet opened will receive future used totals. Their feasible continuations are therefore identical. Retaining the cheapest prefix loses no global optimum, even when the monotone pair profiles are signed and count costs are nonconvex. A 7-bit count per group preserves one full attaining history; there are at most eight groups and each count is at most 64, so 56 bits suffice.

The tuple key uses base N+1, with used total followed by at most two saved values. Thus it is injective and below 65^3, within uint32. Fixed open addressing stores frontier entries; hash collisions affect work only, not equality. Each transition attempt pays one work checkpoint covering its initial hash lookup; each additional collision probe pays another checkpoint. The shared interval budget is 5,000,000 such checkpoints, with periodic SCIP stop polling. Each frontier has at most 100,000 states and the hash has 262,144 slots, so insertion has an empty slot and no unbounded allocation. Two bounded frontier arrays and one hash table are freed before returning. Allocation, work or state exhaustion returns no point, bound or infeasibility claim and does not switch to enumeration after a partial DP. The earlier 500,000-checkpoint source/ordinary-search budget remains separate.

At the final boundary, only a state using all N items supplies a candidate. Reconstruct its counts, recheck every retained original count row exactly, build the same sorted blocks, and verify the original polynomial and exact objective carrier as before. All original/live source and native metadata checks still precede fixing; an explicit final SCIP stop check now also precedes publication.

The original 64-item/eight-group caps remain. The total-column cap increases from 257 to 513, so a full 40-by-eight assignment and the objective carrier are representable. The original 96-row cap remains. The retained-quota cap rises from 24 to 32 because a native NL reader represents the eight two-sided group bounds and five two-sided interval quotas as 26 separate genuine affine rows. The integer arithmetic limit 2^40, expression syntax/depth and native ownership boundaries remain. General weighted/noninterval count rows and more than two saved starts use the existing bounded complete enumeration, decided before interval optimization begins.

## Source recognition and exactness

The native presolver admits at most 512 binary columns plus one free continuous epigraph with objective coefficient one, at most 64 items, 8 groups and 32 count rows. It reads original constraints before ordinary simplification; source handlers must be linear or the sole nonlinear objective epigraph. The native linear objective on binary columns is added to the polynomial cost before count optimization. The epigraph attainer is the resulting assignment cost minus that native linear contribution. Any separate original objective offset stays with SCIP, changes no optimizer, and is not included in the logged assignment cost. Integer coefficients and every intermediate arithmetic result are bounded by 2^40 and hence exactly representable in binary64 and int64. Overflow, fractional coefficients, unsupported syntax, products of sums and domain-restricted operations decline. Zero scales never bypass inspection of an unsupported child. Boolean square folding is applied only to verified original {0,1} integer columns.

Nonzero pair-graph components identify the groups. Each must be a complete clique of the same size; every group must occur once in each exact assignment row. An anchor group with strictly increasing distance costs identifies an endpoint and sorts the common positions. All original pair entries in all groups are then checked for the claimed nondecreasing Toeplitz profile. Thus the endpoint heuristic supplies only a proposal, never authority without full coefficient verification. Zero-edge/disconnected or all-constant profiles may decline despite a mathematical representation.

Group ordering is proposed by sorting c[N−1,g]−c[0,g] in descending order. The implementation then checks every adjacent 2×2 Monge inequality exactly. Summing those inequalities yields every larger rectangle inequality, which is the condition used in inversion removal. Tied slopes have no special assumed property; a proposed tied order must pass the same full adjacent checks.

For an affine side row, u[i]=a[i,0]−a[0,0] and v[g]=a[0,g] are proposed and every original coefficient is checked. The constant sum_i u[i] is shifted from both finite sides. Subtracting one common coefficient from all v[g] shifts the sides by that coefficient times N. Before a row authorizes this new topic, its normalized sides are compared with N times the minimum and maximum group weights. Those are the exact extrema on the whole count simplex, so an individually tautological row is ignored. A single nonzero remaining coefficient in a nontrivial row yields exact integer count endpoints by floor/ceiling division, including negative coefficients; otherwise the row remains coupled.

Admission requires a genuine extra count row or unary costs that cannot be written as item potentials plus group weights. Additive costs c[i,g]=u[i]+v[g] alone do not authorize this extension. This isolates the extension from the separate R200/grid-count feature.

## Native proof ownership and publication

The proposed binary point is independently evaluated against the original captured polynomial and every exact count row. The theorem's bound must equal this original assignment cost exactly. Before fixing anything, the presolver requires unchanged transformed variable bounds/status/objective, explicit integer/binary transformed types (weakly implied continuous types do not suffice), a bijection between all original and live constraints with active/enabled live rows, exactly equal mapped linear coefficients/sides, and an equal exactly parsed live epigraph polynomial. This is needed because weakening a transformed assignment row can invalidate the original lower bound even when the old optimizer remains feasible. Every checked-handler constraint must belong to the fully captured live inventory. Unknown row-free feasibility handlers and active solution counting decline; the understood row-free handler names have pinned stock semantics. The exact assignment rows, quota values and captured polynomial establish the point directly, without invoking SCIP solution-check callbacks between source validation and fixing.

The feature refuses active column pricers and active Benders decompositions: their possible columns or hidden feasibility/objective semantics need not be represented by the inspected rows. It also refuses global clique metadata, fixed/aggregated extra variables, variable lower/upper bound stores, both implication lists and original/global/local holes on all mapped columns, including the epigraph. Full solution checks do not certify these native stores. The absence check runs before source revalidation and again immediately before fixing; no solution-check callbacks run between those steps. A final SCIP stop check also precedes fixing. Strong dual reductions must be enabled, which also preserves existing reoptimization restrictions. Only after all checks does optimum-preserving fixing retain one exact original/live global optimizer. The normal SCIP solve then publishes its ordinary objective/status/bounds; numerical certificate semantics are not relabeled as formal exact-arithmetic verification of SCIP.

The default-off path reads its switch and returns before source inspection, memory allocation or mathematical work. These facts require independent code/math review and deterministic baseline/off checks; this note alone is not that review.

## Limitations and measurements

No solver timing benefit is inferred from the smaller finite problem or from this derivation. Local constructed cases establish activation/correctness only; the full 60-second server comparison must decide solver benefit. Missing choices, arbitrary item coupling, continuous variables beyond the objective epigraph, all-constant profiles without a recoverable order, and models outside the explicit arithmetic/work caps decline. The independent report must distinguish every implementation restriction from the broader mathematical theorem.

## Callback-authority correction before publication

Full review of R204 candidate 6b638881 reproduced an inherited wrong answer: an unknown row-free checker weakened live exactly-one rows during SCIPcheckSol after source identity had already been validated. The old optimizer was then fixed although the weakened live model had a better point. The corrected candidate no longer calls SCIPcheckSolOrig or SCIPcheckSol during publication. It requires all checked owners to belong to the captured live set, understands only pinned stock row-free handlers, and explicitly refuses active countsols. All earlier exact source, native-store and strong-dual guards remain. A final stop check precedes fixing. The contract is a static model with pinned stock semantics; arbitrary source mutation during fixing and custom plugins impersonating stock handler names remain outside it.

## Bounded raw objective witness

Polynomial collection alone is not a raw numerical witness. Under a zero outer scale, a long chain of otherwise supported SUM coefficients can expand to zero while its hidden child overflows native floating-point evaluation. The corrected source independently walks the original and live objective ASTs at the exact candidate, with explicit variable values from its binary point and exact carrier. It evaluates each child before applying its parent coefficient, including zero coefficients. Integer values, sums, products and powers1/2 must stay within2^40, with existing depth64 and shared500,000-checkpoint limits. Unknown operations decline; no SCIP evaluation or feasibility callbacks grant authority. Both epigraph residuals must equal zero exactly. Thus each accepted raw evaluation has bounded, exactly represented integer operations, not only a zero collected polynomial. The extra pass is a sufficient conservative scope check; it grants no authority if interrupted.
