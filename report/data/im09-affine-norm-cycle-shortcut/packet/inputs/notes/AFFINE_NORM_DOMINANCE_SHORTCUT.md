# Dominance shortcut for decreasing affine gradient norms

Status 23 October 2026: theoretical derivation only. No implementation, executed correctness tests, native benchmark, or novelty claim. This supplements AFFINE_NORM_PARAMETRIC_TWO_PHASE.md without changing its published bytes.

## Main result

A narrower subclass can avoid the count dynamic program altogether. Suppose the already source-verified free-fiber reduction has uniform g>0, reachable counts j, exact norm N_j=alpha+sigma*j>=0 with sigma<0, and center objective H(b)=a+bcoef*V(b) as an exact binary-cube polynomial identity. If

bcoef >= -sqrt(-g*sigma),

then the smallest reachable violation count r minimizes the reduced objective for EVERY feasible budget beta>=g*r. Only that count's continuous support value is needed:

F(beta)=a+bcoef*r-sqrt((beta-g*r)*(alpha+sigma*r)).

If beta<g*r, the source energy constraint is infeasible. This infeasibility conclusion does not depend on objective attainment. Equality of the value formula to the ORIGINAL optimum requires the established unrestricted continuous fiber and original-model attainment contract. Extra constraints can invalidate attainment; they do not authorize silently discarding candidates.

For a full unfixed binary signed simple cycle, r=0 if the preference parity is consistent and r=1 otherwise. A corresponding binary assignment is obtained by propagating edge preferences, flipping one selected edge in the inconsistent case. Thus this subclass needs coefficient-identity checks, a parity traversal, and one support evaluation, not all-count DP. The identity check and point construction still cost work; this is not a zero-overhead claim. General graphs are not covered by the easy parity traversal: computing minimum frustration can be hard.

## Proof through a common minimum

For reachable i<j, write D_ij(beta)=F_j(beta)-F_i(beta). The preceding memo proves that D_ij decreases up to beta0=-g*alpha/sigma and increases afterward, on the common domain beta>=g*j. Every reachable count activates by beta0.

At beta0, beta0-g*j=g*N_j/(-sigma). Therefore

sqrt((beta0-g*j)*N_j)=N_j*sqrt(g/(-sigma)),

including N_j=0. Consequently the global minimum pair difference is exactly

min_{beta>=g*j} D_ij(beta)
 = h_j-h_i+(j-i)*sqrt(-g*sigma).

When h_j=a+bcoef*j this is (j-i)*(bcoef+sqrt(-g*sigma)), which is nonnegative under the stated condition. The smallest reachable r is available whenever any larger j is available, so F_r is a global envelope minimizer for every budget. At budgets where larger counts are unavailable there is nothing to compare.

The rational input predicate needs no numerical square root: accept bcoef>=0; otherwise accept precisely bcoef^2<=-g*sigma. The latter equivalence requires bcoef<0 and positive -g*sigma. An unchecked squared inequality is not a general sign test.

The proof also covers zero norm for the largest reachable count by direct continuity. The smallest count can have zero norm only if there is no larger reachable count with nonnegative norm under sigma<0. Treat that single-count case directly.

## More general post-DP pruning

For arbitrary rational h_j, define score s_j=h_j+j*sqrt(-g*sigma). An earlier i dominates j for the ENTIRE domain of j if and only if s_i<=s_j. Necessity follows by evaluating at the common turn; sufficiency follows from the global minimum above.

In increasing count order, retain only strict prefix minima of s_j to preserve optimal VALUES for all budgets. Each discarded count has an earlier retained witness with no greater score; dominance is transitive. This requires O(m) exact comparisons after count optima are already known, not O(m^2) pairwise screening. Since each score difference is a rational plus a rational multiple of one common radical, sign-aware rational squaring suffices. Bit complexity remains additional.

This does NOT prove that every retained count appears on the envelope, nor does it reduce the cost of initially computing arbitrary h_j. Equality pruning can remove an alternative optimal assignment or a larger-count tie winner. Preserve equal records if those outputs matter, or explicitly use the smaller-count convention for the value-only shortcut. No solution enumeration equivalence is claimed.

## Analytic boundary examples

Use the earlier inconsistent four-cycle, g=1, alpha=4, sigma=-1, with complementary gradients and center q=a+bcoef*V. Reachable counts are 1 and 3.

- bcoef=0: count 1 dominates count 3 for every beta>=3 and is the only feasible count below 3.
- bcoef=-1: the pair difference has minimum zero at beta=4. Count 1 suffices for the value at every budget, but count 3 is also optimal at the turn.
- bcoef=-9/8: the predicate fails. The earlier exact example gives the switchback 1,3,1 at budgets 3,4,8. This demonstrates why a weaker unconditional smallest-count rule is unsound.

These examples were checked analytically, not executed as code experiments.

## Proposed implementation and testing priority

Use a NEW opt-in source adapter, preserving all frozen implementations. Verify the exact Schur/source contract, norm identity, center identity, cycle coverage and rational predicate before taking the shortcut. Recover a binary witness, evaluate one symbolic support term, and construct a rational point only when the required root is rational; otherwise keep the value-only status explicit. For N_r=0 use a feasible fiber center instead of dividing by the norm.

First tests should compare against complete binary enumeration on small original models, including threshold equality, both cycle parities, zero norm, irrational support, extra-constraint nonattainment, and coefficient/domain tampering. Only afterward compare inclusive preprocessing plus solve costs with both the general DP pipeline and native solver, including unsupported controls. No tests or timings have yet been run for this shortcut. Storage constraints currently prevent safe larger experiments; no evidence was deleted.

The potential gain is eliminating count DP within an explicitly recognizable affine-center/decreasing-norm class. The user goal of speed without drawbacks is not established: recognition, source checking, arithmetic, memory, inactive paths, and native integration all remain to be measured.
