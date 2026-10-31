# Independent whole-proof review: pressure-compatible carrier endpoint

Reviewer: `/root/integer_energy/math_review`, independent of the author.

Complete reviewed note: `carrier-endpoint-proof.txt`, SHA-256 `da59e65046ddc0f48c92f96231d8d4fb5000638f45005ea7d3f4d7386362f442`.

Verdict: **accepted under the full stated source and domain contract**. No mathematical gap found. This is a whole-proof review; implementation and measured speed are separate. No novelty claim is established.

For fixed remaining coordinates, the free carrier and nonzero coefficient make z=a*tau+r(x) a bijection onto the real line. The source row is exactly the interval constraint L<=z<=U. After multiplying the objective by s for its original sense, its slope in z is rho=s*k/a. A positive nonzero slope has the unique minimum at the finite lower endpoint; a negative slope has the unique minimum at the finite upper endpoint. The selected endpoint is feasible under L<=U. Substitution recovers the stated raw reduced objective g(x)+(k/a)*(z*-r(x)). Every original feasible point is bounded by its endpoint fiber optimum, while every reduced feasible x lifts to that endpoint. This proves equality of optimization values and preservation of attained optima in both directions, without assuming compactness or attainment beforehand.

Checked both signs of a and k, both original senses, normalized <= and >= rows, equality, a genuine band, missing endpoints, and inconsistent bands. If the improving endpoint is missing, a feasible x would provide an improving carrier ray; the route correctly declines without claiming global unboundedness before proving feasible x exists. Finite carrier bounds, extra carrier occurrences, nonlinear carrier dependence and unrecognized source domains invalidate this particular elimination contract and must be refused.

For a one-sided or genuine-band carrier, only the optimal carrier is unique. The original feasible fiber need not be a singleton. The note explicitly distinguishes this from independent-coordinate uniqueness in the singleton energy theorem. Thus composition with a complete finite cover proves an original optimum, rather than incorrectly claiming uniqueness of all original feasible coordinates. Recovered carrier values and all original rows/bounds/types/objective still require exact checking and exact finite binary64 round trips for direct publication.

Independent exact check covered every a in {-3,-1,1,3}, k in {-2,-1,1,2}, both senses, and four endpoint patterns: upper-only, lower-only, finite band and equality. There were 96 supported sign/interval cases and 32 missing-improving-endpoint refusals. Across seven independent-coordinate values and exact interior/boundary fiber samples, all 2,464 objective comparisons agreed with the endpoint minimization identity and strict uniqueness away from the selected endpoint. These finite checks support the proof and are not solver performance evidence.

No code implementing this extension was reviewed under this receipt. In particular, an implementation must use the effective sign s*k/a, preserve the independent objective remainder g(x), and require the sole source carrier occurrence and complete exact verification; an assumed epigraph spelling is insufficient.
