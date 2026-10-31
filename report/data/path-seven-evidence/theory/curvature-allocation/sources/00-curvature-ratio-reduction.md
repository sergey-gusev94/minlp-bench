# R6: a curvature-ratio criterion for one-outlier extremizers

22 October 2026. PROOF DERIVATION; a restricted square-root/signed-power prototype passed 362 checks and four independent quadratic-objective global checks. The general theorem remains without a general implementation. Generalizes R5. Independent mathematical review and prior-art comparison remain necessary; no novelty or solver-speed claim is established.

## The restricted nonconvex problem

Let f,h be twice continuously differentiable on an interval containing [L,U], with f''>0 and h''<0 throughout. Consider

    min sum_i f(z_i)
    subject to sum_i z_i=d, sum_i h(z_i)<=B, L<=z_i<=U.

The bounds and functions are common to all coordinates. Define the positive curvature ratio

    rho(z)=f''(z)/(-h''(z)).

If rho is strictly decreasing, a global minimizer can be chosen with bound-valued coordinates plus at most two interior values, the LARGER interior value occurring at most once. If rho is strictly increasing, the same holds with the SMALLER interior value occurring at most once. One interior value and bound-only cases are included.

## Proof

If the equal vector d/n is feasible, Jensen's inequality solves the objective immediately. Otherwise the h budget is active at a global minimizer: smoothing any unequal pair decreases the strictly convex objective, increases the concave sum, and remains feasible for a sufficiently small step if that budget were slack.

Fix bound coordinates and work on the free face. If all interior values coincide, the claim holds. Otherwise strict concavity makes the equality-row and h-row gradients linearly independent on that face, yielding the ordinary multiplier and second-order necessary conditions. For some mu>=0, every interior value is a zero of

    ell'(z)=f'(z)+lambda+mu*h'(z),
    ell''(z)=(-h''(z))*(rho(z)-mu).

When mu=0, ell' is strictly increasing and has one zero. When rho is strictly decreasing, ell'' changes sign at most once, from positive to negative; ell' is first increasing then decreasing and has at most two zeros. If there are two distinct zeros, the larger lies on the strictly negative-curvature branch. Two interior coordinates at that value would admit a plus/minus exchange tangent to both active constraints and produce a negative Lagrangian second-order form, a contradiction. With rho strictly increasing the signs reverse, and it is the smaller zero that has forbidden multiplicity. The dependent-gradient one-value case was separated before invoking these conditions.

Thus the many-variable global minimization reduces to bound-count patterns and one scalar root per pattern, as in R5. This is a statement about existence/form of a global minimizer, NOT convexity of the original feasible set or exactness of arbitrary local NLP solves.

## Decreasing-ratio enumeration

For r variables at L, s at U and k remaining, let D=d-rL-sU and E=B-rh(L)-sh(U). For k>=2 set m=k-1 and use m copies of a plus one b=D-ma>=a. The interval is

    a in [max(L,(D-U)/m), min(U,D/k)].

The h sum F(a)=m*h(a)+h(b) increases with a, and the objective G(a)=m*f(a)+f(b) decreases with a. Take the largest feasible a, found by endpoint checks or the unique root F(a)=E. Add the fixed-coordinate objective and minimize over O(n^2) patterns.

## Increasing-ratio enumeration

Use one a=D-mb<=b and m copies of b. The interval is

    b in [max(L,D/k), min(U,(D-L)/m)].

Here F(b)=h(a)+m*h(b) decreases with b, while G(b)=f(a)+m*f(b) increases. Take the smallest feasible b, using endpoint checks or the unique root F(b)=E. Again enumerate O(n^2) bound-count patterns. Root/evaluation and bit costs remain separate from the combinatorial pattern count.

## Examples

- f(z)=z^(-q), q>0, h(z)=z^p,0<p<1:
  rho(z)=[q(q+1)/(p(1-p))]*z^(-(q+p)), strictly decreasing. R5's one-LARGE-outlier structure extends to every positive inverse power.
- f(z)=z^q,q>1, same h:
  rho(z)=[q(q-1)/(p(1-p))]*z^(q-p), strictly increasing. The one-SMALL-outlier orientation is required; reusing R5's orientation would be wrong.
- f(z)=-log z, same h:
  rho(z)=[1/(p(1-p))]*z^(-p), strictly decreasing, so the one-large-outlier pattern applies.

Within a fixed pattern and orientation, the optimizing allocation is determined by the resource and h budget, not by the particular f within that curvature-ratio class. The globally best pattern may still depend on f, so do not assert a universal optimal vector without comparing patterns.

## Constant-ratio degeneracy

If rho(z)=rho0>0 is constant on the entire interval, integration gives f(z)=-rho0*h(z)+alpha*z+beta. Under the fixed total, minimizing the f sum is equivalent to maximizing the h sum up to B. The h sum ranges continuously over an interval on the connected box/simplex domain. For a nonempty box/simplex domain its maximum is n*h(d/n), and its minimum occurs at a vertex: after shifting L, fill as many common capacities U-L as possible, then one residual coordinate. This vertex argument does not require h to be increasing. Thus, if B is at least that minimum, the optimal objective is

    alpha*d+n*beta-rho0*min(B,n*h(d/n)).

If B is below the minimum, the pair is infeasible. Finding an explicit vector with an intermediate h sum may still require a scalar interpolation, but the objective value follows. Partially flat/nonmonotone ratios are NOT covered by the strict-monotonicity theorem or this constant-ratio case.

## Solver boundaries

This criterion could trigger exact restricted solves or infeasibility checks against an additional f-budget row, while leaving unrelated models untouched. It does not justify ignoring unequal coefficients/bounds, replacing a total inequality by equality, or deriving integer feasibility from the continuous minimizer. Continuous minima remain valid lower bounds for integer problems, but a continuous witness is not an integer witness.

A numerical sampling of rho is not a proof of monotonicity. Use a recognized analytic function family with a symbolic sign proof or a certified interval derivative check over the full declared domain. Cheap recognition and end-to-end regression testing remain prerequisites for any default solver integration.

## Restricted implementation update, 22 October 2026 04:17 UTC

curvature_sqrt1119.py now implements BOTH orientations for h(z)=sqrt(z), common rational-square bounds, and integer objective exponents q in[-16,-1] or[2,16]. This is not the full arbitrary-function theorem. test_curvature1120.py passed362 checks, including an explicit demonstration that reusing the one-large-outlier orientation for a positive quadratic objective is wrong.

An independent subdivision checker certified four n3 quadratic-objective cases to0.001 accuracy, separately from R5's four reciprocal-objective cases. The structural enumeration is not used for pruning in those independent checks. The general analytic curvature classifier, -log objective, constant-ratio solver, other concave functions and arbitrary p remain unimplemented. No solver-level timing has been run for R5/R6.
