# R8: replacing a resource interval by the correct total for inverse-power costs

22 October 2026. PROOF DERIVATION ONLY; NOT IMPLEMENTED OR TESTED. This is a separate extension of R5, not permission to replace arbitrary total inequalities by equality. Novelty remains unestablished.

Let 0<L<=z_i<=U,0<p<1,q>0 and sum z_i^p<=B. Minimize sum z_i^(-q), subject also to Dlo<=sum z_i<=Dhi. All coefficients and bounds are common. First intersect the total interval with [nL,nU]. If empty, the resource system is infeasible. If B<nL^p, the power budget is infeasible.

Define the balanced total

    d0=n*(B/n)^(1/p).

For a fixed feasible total d<=d0, the balanced vector z_i=d/n obeys the power budget and attains the reciprocal-power minimum n^(q+1)/d^q. This decreases in d.

For d>=d0, the fixed-total minimum J(d,B) is nondecreasing in d. To prove this, take any feasible vector z at total d2, with d0<=d1<d2. Transform u_i=z_i^p and let ubar=(sum u_i)/n. Consider

    u_i(t)=(1-t)*u_i+t*ubar,  0<=t<=1,
    z_i(t)=u_i(t)^(1/p).

The power budget is preserved exactly, and the transformed box [L^p,U^p] is preserved. Convexity of u^(1/p) shows the total resource is continuous and nonincreasing along this mixing toward equality; it begins at d2 and ends at n*ubar^(1/p)<=d0<=d1. Therefore some t attains total d1. Convexity of u^(-q/p) shows reciprocal-power cost is also nonincreasing under the same mixing. The resulting point at d1 costs no more than the original at d2. Taking infima gives J(d1,B)<=J(d2,B). Strict decrease/increase is not needed for the reduction.

Consequently the optimal total over the allowed interval is

    d*=clamp(d0,[max(Dlo,nL),min(Dhi,nU)]).

If the fixed-total problem at d* is infeasible, no feasible point exists anywhere in the interval. Below d0 the balanced point establishes feasibility whenever the total is inside the box; above d0 the mixing argument carries feasibility from every higher total downward. The statement also handles d0>nU: the power budget is then nonbinding on the whole box and the decreasing objective selects the largest allowed total.

For p=1/2, d0=B^2/n is rational for rational B, so the current square-root R5 kernel could be called at one exact rational total after these checks. The original fixed-total assumption is replaced by this PROVED selector, not by blindly using Dlo or Dhi.

Examples of the required distinction:
- If only sum z>=Dlo is present and Dlo<d0<nU, choosing equality at Dlo is wrong: the best total is d0, larger than the lower bound.
- If Dlo>d0, the lower total Dlo is correct despite the inverse-power objective ordinarily preferring more resource. The concave budget makes extra total require more imbalance, which worsens the inverse-power cost.
- If only sum z<=Dhi with Dhi<d0 is present, the upper total Dhi is correct and the balanced vector solves the restricted problem directly.

This extension does NOT cover unequal weights/bounds, arbitrary convex f, a lower concave-budget bound, or integer variables as an exact solve. A continuous minimum still gives a necessary lower bound for integer problems, but the transformed mixing does not preserve integrality. The proof relies on two common power transformations and their convexity; apply it only after establishing those hypotheses.
