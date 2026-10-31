# R15: eliminate singular mixed-bound optima, then locate one active pattern

22 October 2026. PROOF DERIVED; implementation/comparison pending. No publication novelty claim. This sharpens the R6/R9/R10 candidate theorem for one common positive box, one fixed total and one common strictly concave budget. It does not cover heterogeneous bounds/functions, integer variables or extra arbitrary constraints as a complete solver.

Assume f''>0, h''<0 on [L,U], with f,h twice continuously differentiable. Let rho=f''/(-h'') be strictly monotone. Minimize sum f(x_i), subject to L<=x_i<=U, sum x_i=d and sum h(x_i)<=B.

## The missing singular-face argument

R9 excludes lower-bound coordinates from a nondegenerate two-interior-level optimum when rho decreases. It did not exclude them when all k free coordinates have the same value a, because the two free-face constraint gradients then coincide.

Suppose rho decreases, at least one coordinate is L, and k>=2 coordinates are free at the common a. The budget must be active unless the completely balanced point is feasible and already optimal. Increase one lower coordinate by epsilon, decrease all k free coordinates by epsilon/k, and add +t and -t to two of those free coordinates. The total remains exact. The budget change is

(h'(L)-h'(a))*epsilon + h''(a)*t^2 + o(epsilon+t^2).

The implicit-function theorem gives an exact budget-preserving epsilon(t)>0, with

epsilon(t) = -h''(a)/(h'(L)-h'(a))*t^2 + o(t^2).

All perturbed free variables remain interior for sufficiently small t. The corresponding objective change divided by t^2 tends to

(-h''(a)) * [rho(a) - integral_L^a (-h''(v))*rho(v) dv / integral_L^a (-h''(v)) dv],

which is strictly negative because rho decreases. This contradicts local optimality. Thus a singular optimum with at least two free coordinates cannot contain L.

If rho increases, apply the reflected construction: decrease one U coordinate by epsilon and increase the free coordinates by epsilon/k, again adding +/-t. The coefficient is (-h''(a)) times rho(a) minus the weighted average of rho on [a,U], again strictly negative. Thus singular optima cannot contain U in this orientation.

The cases with zero or one free coordinate are vertices of the box/total polytope. Every such vertex has the same multiset: as many U values as allowed by the total, as many L values as possible, and at most one intermediate value. They minimize the concave sum. If B exceeds that minimum, a small move toward the balanced point lowers the strictly convex objective while staying feasible, so a vertex cannot be optimal. If B equals that minimum, strict concavity excludes nonvertices and the vertex solution is exact. If B is smaller, the problem is infeasible.

## Only one active count remains

For decreasing rho, the remaining candidates have s copies of U, m=n-s-1 copies of a, and one b=d-sU-ma with a<=b. Define

H_s = s*h(U)+(n-s)*h((d-sU)/(n-s)),
0<=s<=floor((d-nL)/(U-L)).

These H_s decrease strictly while the resource is nondegenerate. In the two-level pattern, increasing a toward (d-sU)/(n-s) raises the concave budget and lowers the convex objective. Its minimum budget equals H_(s+1) when the outlier reaches U, except for the last pattern, whose minimum is the box/total vertex value.

Thus adjacent pattern budget ranges meet at their endpoints without overlap of their interiors. When the balanced point is infeasible and B exceeds the vertex minimum, choose the largest s with H_s>=B. Smaller counts cannot attain the budget; larger-count balanced endpoints have larger convex objectives and are dominated by the selected pattern. Only one monotone scalar equation remains: solve its concave budget equality. At H_s=B, the remaining coordinates are equal and no scalar search is needed.

For increasing rho, use r copies of L, one small outlier and n-r-1 copies of a larger common free value. Define H_r=r*h(L)+(n-r)*h((d-rL)/(n-r)), with r<=floor((nU-d)/(U-L)). The same decreasing count thresholds and adjacent-range argument apply. Raising the common large value lowers the concave budget and raises the convex objective, so again the budget equality selects the optimum.

The integer count can therefore be found with O(log n) scalar comparisons, followed by ONE monotone root problem. The certificate/point has at most three distinct values and constant-size multiplicity storage. Expanding a full point still costs O(n). This is an oracle-operation statement, not constant bit complexity or a universal wall-time guarantee.

The selected optimizer is independent of the particular f within the same strict curvature-ratio orientation, although its objective value changes. This supplies a useful additional cross-check across negative-power objectives or across positive integer powers greater than one.

## Square-root specialization and unresolved comparisons

For h=sqrt and rational-square L,U, all threshold comparisons to rational B reduce to sign checks and exact rational squaring. The one remaining root has the existing quadratic radical formula, evaluated outward. Hence this subclass avoids an unresolved transcendental count comparison.

For a general rational exponent, directed evaluation may not decide an exact threshold equality. An implementation must retain unresolved possibilities or decline to the previous safe algorithm; the mathematical binary-search statement is not a license to discard an uncertain count. The general-power implementation is not yet revised to use this theorem.

The proof relies on the prior nondegenerate KKT/SOSC result from R6/R9 plus the singular-face perturbation above. It should be checked against full candidate enumeration and independent global subdivision before solver use.
