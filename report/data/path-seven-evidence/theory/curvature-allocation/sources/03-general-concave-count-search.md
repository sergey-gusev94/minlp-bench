# R10: monotone count search for general concave budgets

22 October 2026. THEORY ONLY, no implementation or tests. Extends R6/R9 beyond square roots. Novelty remains unestablished. Operation counts assume exact function/comparison oracles; finite-precision ambiguity and root costs are not suppressed.

## Avoid quadratic enumeration of one-level patterns

R9 reduces TWO-interior-level candidates to one-sided active-bound patterns for any strictly monotone curvature ratio. Its square-root algebra separately makes singular ONE-level patterns linear in count. For a general strictly concave h, those one-level patterns can instead be searched monotonically, without enumerating every lower/upper count pair.

Fix s coordinates at U. Let m=n-s>0 and D=d-sU. Suppose mL<=D<=mU. Assign r of the m coordinates to L and the other k=m-r>0 to their common mean

    a(r)=(D-rL)/(m-r).

The admissible integer range is

    0<=r<=min(m-1, floor((mU-D)/(U-L))).

The D=mL case represents the same all-L remainder for every count; choose r=0. The all-U vector is already covered by the balanced-vector check.

For real r in the admissible interval define

    H(r)=s*h(U)+r*h(L)+(m-r)*h(a(r)),
    F(r)=s*f(U)+r*f(L)+(m-r)*f(a(r)).

Differentiation gives

    H'(r)=h(L)-h(a)+h'(a)*(a-L)<=0,
    F'(r)=f(L)-f(a)+f'(a)*(a-L)>=0.

The signs follow from the concave tangent upper bound for h and convex tangent lower bound for f. They are strict when a>L under strict curvature. Thus adding more lower-bound coordinates makes the concave budget easier but the convex objective worse.

Therefore the best FEASIBLE one-level pattern for this s is the SMALLEST admissible integer r with H(r)<=B. Endpoint checks and binary search find it in O(log n) h evaluations/comparisons. No equality test against B is required: a slack-budget one-level candidate is harmless and may provide a feasible upper bound, even though a nonbalanced global optimum must have an active budget.

## Combined candidate algorithm

For n choices of s, retain at most one best one-level candidate each. Combine these with R9's O(n) one-sided two-level patterns, using the correct large/small exceptional orientation. The global minimum is still attained in this combined family: any one-level global optimum can be replaced by the least feasible r for its s with no larger objective, while every two-level optimum is covered by the one-sided KKT argument.

The resulting general-function algorithm uses O(n log n) function/comparison operations for the count searches, plus O(n) one-dimensional monotone root problems for the two-level patterns and O(n) final output. It does NOT provide a fixed runtime or bit bound for arbitrary analytic functions. With directed interval arithmetic, an unresolved H(r) versus B comparison must be refined, conservatively bracketed, or cause the optional procedure to decline; guessing its sign could remove the true global pattern.

## Relation to the square-root specialization

When h=sqrt and the common bounds are rational squares, H(r)<=B can be checked exactly by E>=0 and E^2>=(m-r)*(D-rL), where E=B-s*sqrt(U)-r*sqrt(L). The squared expression is linear in r after cancellation, as in R9. This supplies a constant-sized threshold computation with sign guards, rather than binary search, and preserves the O(n) candidate calculation for that subclass.

The monotone-count proof avoids an impractical algebraic detour for exponents such as a stored binary64 0.6: its exact rational denominator can be enormous, so treating it as a low-degree rational-power polynomial would be unjustified. It uses the actual h function and its proved concavity, not a silent replacement of the model exponent by3/5.

## Scope

Common f,h and common bounds, fixed total, strict convexity/concavity, and strictly monotone curvature ratio remain essential to the full reduction. The one-level monotone-count argument alone needs only the convexity/concavity and common bounds. It does not prove that a one-level candidate is globally best without the separate two-level theorem. Unequal coefficient classes and arbitrary heterogeneous bounds are not covered by this operation-count claim.
