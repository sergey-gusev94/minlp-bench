# R54: monotone interval-valued transitions and bounded investment

Status: derived after R160, not implemented or benchmarked. Existing reachability/constraint-propagation principles are not claimed as novel. This is a possible route beyond the whole-model growth signature.

Suppose each scalar predecessor k permits a successor interval [g(k),h(k)]. Assume g,h are continuous nondecreasing and g(k)<=h(k) throughout an allowed predecessor interval. The union of successor intervals over [L,U] is exactly [g(L),h(U)]. One proof is to map the connected set [L,U] times [0,1] continuously through (k,s)->(1-s)g(k)+s*h(k); its image is connected and has those extrema. Monotonicity alone does not guarantee that the set where g<=h is an interval. That condition must be independently established, not assumed.

For capital accumulation k_next=k+i and production p(k), with independent investment bounds i in [iL,iU] and consumption bounds c in [cL,cU], and balance c+i=p(k), the allowed successor interval is

g(k)=max(k+iL,k+p(k)-cU),
h(k)=min(k+iU,k+p(k)-cL).

For increasing continuous production p, both maps are continuous increasing. Their nonempty-fiber condition reduces to

p(k)>=iL+cL and p(k)<=iU+cU,

in addition to valid investment/control intervals. Monotone inversion therefore trims the predecessor to one interval. Intersect this with the previously reachable state interval, then apply g at its lower endpoint and h at its upper endpoint, and intersect the next original state bounds. With no additional coupling constraints, exact interval reachability continues to apply, even when the full trajectory feasible set is nonconvex.

This is a plausible structural bridge to Ramsey-type investment models. It does not yet constitute a parser or an optimizer for the official Ramsey instance. That model's terminal investment/growth condition must also be retained. For concave positive-power production and a positive terminal growth requirement i>=gamma*k, one terminal condition is p(k)-gamma*k>=cL, a concave superlevel set and hence an interval. Additional investment/consumption bounds impose further monotone interval restrictions. Verified root isolation or exact special cases would be needed to compute that terminal interval, including two-root/empty/tangent cases.

A backward predecessor construction can provide a feasible trajectory after terminal feasibility, but arbitrary forward endpoint choices are not generally consistent. Direct optimality requires additional theory, such as a strict convex primal-dual certificate, a proved singleton trajectory, or an independently verified dual bound. No performance gain, automatic applicability, or no-regression result is asserted.
