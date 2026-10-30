# Further constraint-specific developments: C6-C11

Status updated22 October2026,02:49 UTC. Square-root prototypes for C6,C7,C8,C9 and C10 are implemented; the combined validation suite passed2099 checks. C6 multi-hole management, lattice-specialized C11 solving and generalized-power implementations remain unimplemented. These developments update the R144 status, not its preserved historical record. Majorization and resource-relaxation principles are classical; publication novelty remains unestablished.

## C6. Exact heterogeneous-cap oracle when normalized costs are identical

Let h be continuous, nondecreasing and concave on the nonnegative reals, h(0)=0. Consider 0<=z_i<=u_i, sum z_i=d, and sum h(z_i)<=B, with finite u_i>=0 and d>=0. Sort u_(1)>=...>=u_(n). If sum u_i<d, the resource row is infeasible. Otherwise fill the sorted caps in order: let k be the largest index with U_k=sum_(j<=k)u_(j)<=d; put r=d-U_k, with k=n,r=0 at full capacity. A minimum-cost vector has coordinates u_(1),...,u_(k),r,0,...,0, omitting r when zero. The exact minimum is

    C(d,u)=sum_(j<=k) h(u_(j))+h(r).

Proof. This greedy vector is sorted and its first m coordinates sum to min(d,U_m). Every feasible z, sorted decreasingly, satisfies sum_(j<=m)z_[j]<=min(d,U_m), since the m selected coordinates have caps whose sum is at most the m largest caps. Thus the greedy vector majorizes every feasible z. Concavity and the finite-dimensional majorization inequality give sum h(greedy)<=sum h(z). The greedy vector is feasible, so the bound is exact. Equivalently, the majorization inequality follows by successive equalizing transfers, each of which cannot decrease the sum of a concave function.

The same minimum is exact for sum z_i>=d: any feasible vector with larger total can be reduced to total d within the box, without increasing a nondecreasing cost. This is an exact feasibility class despite heterogeneous caps. It requires a COMMON normalized cost h; arbitrary different h_i do not satisfy the greedy rule.

With sorted caps and prefix sums of caps and costs, a new demand query is a binary search and one function evaluation. With an augmented balanced ordered tree, single-cap changes and prefix queries plausibly take O(log n) arithmetic/tree operations plus cost evaluation, but an implementation, exact arithmetic bit complexity, and performance benefit remain untested. Do not state a measured incremental speedup.

### Exact box-aware subset projections

For a subset T, let C_T(s) be this greedy value on its caps, with domain 0<=s<=sum_T u_i. The exact projection of the capped pair onto s=sum_T z_i is

    C_T(s)+C_complement(d-s)<=B,
    max(0,d-sum_complement u_i)<=s<=min(d,sum_T u_i).

Both group minima are attainable independently. On each interval between a prefix-cap sum in T and a reflected prefix-cap sum in the complement, the projected value is a constant plus h(s-a)+h(b-s), hence concave. There are O(n) such cells after sorting; each cell has at most one interval where the budget is violated. The whole projection can therefore have multiple holes, unlike the uncapped C1 projection. This is an exact one-dimensional domain representation for this class, subject to certified root isolation. No global star-shapedness claim survives arbitrary caps.

## C7. Cost normalization and a certified linear-resource relaxation

For g_i(x_i)=a_i*x_i^p, 0<p<1 and a_i>0, set c_i=a_i^(1/p), z_i=c_i*x_i. Then the cost is sum z_i^p, a common normalized shape. Given original boxes 0<=x_i<=U_i and any independently certified lower bound

    sum c_i*x_i >= d

valid for all points of a linear relaxation of the full model, apply C6 with u_i=c_i*U_i. Its value is a valid lower bound on the original concave cost over the full feasible set. The statement is a relaxation, not an exact solution of the full model. Other objective terms require their own lower bound before comparison with an incumbent. Node-local boxes or resource bounds produce node-local certificates.

For square-root costs, c_i=a_i^2 is rational whenever a_i is rational. Thus normalization can be exact without irrational coefficients. For other powers, exact algebraic arithmetic or directed bounds are needed. If positive rational 0<c_i<=a_i^(1/p), then a_i*x_i^p >= (c_i*x_i)^p, so the same C6 calculation remains a safe lower bound, though not an exact normalization.

### A tractable source of d without a general LP solve

Suppose one available linear constraint is sum r_i*x_i>=D, with r_i>0,D>0, and finite U_i. Minimize sum c_i*x_i over that one row and the box. In resource variables w_i=r_i*x_i, this is a continuous knapsack problem with price c_i/r_i per resource unit and cap r_i*U_i. Fill the lowest prices first, with at most one partially filled coordinate. Sorting and rational arithmetic give the exact minimum d in O(n log n) comparisons/arithmetic operations. If total resource capacity is below D, the linear relaxation itself is infeasible.

Proof. An allocation using a more expensive unit while a cheaper coordinate has remaining capacity can be exchanged to reduce or preserve the objective; repeating gives the sorted fill. Demand is met exactly at a minimum because all prices are positive. This d is valid for the entire original feasible set, which is a subset of this one-row box relaxation.

This construction can be useful when the original demand weights do not match cost normalization. It combines two different relaxations, so it may be weak; it must be compared with the existing convex-envelope LP bound. A raw floating-point LP objective is not a certificate for a general replacement of the exact knapsack step.

## Implementation priority

The R144 square-root certificate and the C6/C7 extensions are now implemented and independently checked. Solver-level testing beyond C2 remains a priority: C7 introduces another relaxation whose strength and overhead need measurement. The power p=3/5 is particularly relevant to six-tenths capital costs; rational kth-root enclosures can eventually support it, but support is not yet implemented.

## C8. Shifted-node deductions and cancellation-safe joint vertex bounds

Prototype implemented after the first kernel validation;553 additional checks passed, including independent whole-vertex and affine-branch validation.

Nonzero lower bounds need not destroy C1-C5. For l_i<=x_i<=U_i, let y_i=x_i-l_i>=0. With a positive resource row sum c_i*x_i>=d, put delta=d-sum c_i*l_i. If delta>0, define

    h_i(z)=g_i(l_i+z/c_i)-g_i(l_i),
    B'=B-sum g_i(l_i).

Each h_i is continuous, nondecreasing, concave and zero at zero. Therefore C1-C5 apply to the residual resource z_i=c_i*y_i and demand delta. The resulting dominant coordinate concerns the INCREMENT above the lower bound, not the original allocation. Its linear row is

    2*c_i*x_i-sum_j c_j*x_j >= 2*c_i*l_i-sum_j c_j*l_j.

A subset-share branch similarly expands coefficients on x-l, with the corresponding nonzero right-hand side. Additional upper bounds give z_i<=c_i*(U_i-l_i). If delta<=0, the lower-bound point already satisfies this resource row; monotonicity makes its cost the minimum of this pair with the box, and no positive-residual dominance argument should be used.

### Avoid subtracting uncertain baseline costs independently

For square-root costs, B' generally contains irrational terms. It is not necessary to round B' or separately bound every increment. Let L_i(t)<=g_i(t)<=U_i(t) be certified point evaluations. For a common residual cap M, define the lower baseline and lower *surrogate differences*

    L0=sum_i L_i(l_i),
    w_i(M)=L_i(l_i+M/c_i)-L_i(l_i),
    w_i(r)=L_i(l_i+r/c_i)-L_i(l_i).

These differences need NOT individually be lower bounds on true increments. Nevertheless, for every capped-simplex vertex (full set J and residual index j),

    L0+sum_(i in J)w_i(M)+w_j(r)

is exactly the sum of lower point evaluations at that vertex, because the baseline terms cancel algebraically for selected coordinates. Thus it is a valid lower bound on that vertex's full ORIGINAL cost. Minimizing these surrogate vertex costs by C2's sort/prefix/exclusion calculation gives a valid lower bound on the true global minimum. Repeat with upper point evaluations to obtain an upper bound, possibly from a different minimizing vertex. A feasible certificate can use the upper-minimizing vertex; a lower-minimizing vertex is not automatically an exact minimizer or a feasibility witness.

The same cancellation argument gives a subset endpoint bound: use L0 plus the smallest surrogate difference for the selected group and the smallest for its complement. The groups are disjoint, so their independent minimizations enumerate whole-vertex lower estimates. This value bounds the TRUE concave projected cost at the endpoint. The computed surrogate function itself need not be concave; exclusion between endpoints relies on concavity of the true projection and certified endpoint inequalities, never on an unproved concavity property of rounded evaluations.

This supplies a path to safe node-local propagation with arbitrary positive lower bounds while comparing the original cost directly against the original rational budget. It also avoids unnecessary interval widening from repeatedly subtracting independently enclosed baseline costs. The shifted kernel has independent correctness checks; solver-level gains and implementation overhead remain unbenchmarked.

## C9. A globally solvable linear-objective subclass

Prototype implemented and independently checked at02:40 UTC; the extreme-point/reverse-convex principle is classical and overlaps the broad Kuno-Shi prior art cited in R144.

Consider minimizing a linear objective over the simplex sum z_i=d,z>=0, with one continuous separable concave budget sum h_i(z_i)<=B and no additional constraints. If feasible, an optimum exists with at most TWO positive coordinates. This is an existence statement about an optimal solution, not a claim that all feasible points have support at most two.

Proof. Let t* be the optimum value and intersect the simplex with the linear objective halfspace objective<=t*. The concave budget function attains its minimum over that compact polytope at a vertex. Since an optimal feasible point belongs to the polytope, some such vertex satisfies the budget. Its objective is at most t*, hence equals t*. Every vertex of a simplex cut by one halfspace is either an original simplex vertex or an intersection point on an original edge. Therefore its support is at most two.

An algorithm can consequently inspect all feasible pure vertices and all n(n-1)/2 edges. On edge(i,j), the budget is h_i(t)+h_j(d-t)<=B, a one-dimensional concave sublevel set with at most two endpoint intervals. A linear edge objective takes its minimum at an endpoint of an allowed interval. This gives O(n^2) univariate subproblems. It is not a general polynomial algorithm for arbitrary extra constraints: for a general polytope the same argument refers to its edges, whose enumeration can be exponential. Arbitrary additional boxes likewise invalidate the simplex edge count.

For square-root costs with rational normalized squared coefficients, C10 below makes edge boundaries quadratic algebraic numbers. Exact algebraic comparisons or certified interval refinement can evaluate candidates. A complete implementation must handle equal objective values, empty/singleton intervals, strict versus nonstrict boundaries and feasible rounding of returned points. The prototype returns a rational feasible point and a certified objective interval to a requested positive tolerance. No broad performance or bit-complexity claim is made.

## C10. Exact algebraic form of square-root projected domains

For lambda_i,lambda_j,d>0 and B>=0, define

    F(t)=sqrt(lambda_i*t)+sqrt(lambda_j*(d-t)),  0<=t<=d,
    A=lambda_i-lambda_j,  C=B^2-lambda_j*d.

Then F(t)<=B is EQUIVALENT to BOTH

    C-A*t >=0,
    (lambda_i+lambda_j)^2*t^2
      -(2*C*A+4*lambda_i*lambda_j*d)*t+C^2 >=0.

Proof. Square the nonnegative F and B, isolate the remaining radical 2*sqrt(lambda_i*lambda_j*t*(d-t)), retain the necessary nonnegative right-hand side C-A*t, and only then square again. The side condition is essential; dropping it admits extraneous roots.

The maximum of F occurs at t_peak=d*lambda_i/(lambda_i+lambda_j), with squared value d*(lambda_i+lambda_j). Thus B^2 below d*min(lambda_i,lambda_j) means the entire edge is infeasible, whereas B^2>=d*(lambda_i+lambda_j) means the entire edge satisfies the budget. In the remaining range the quadratic roots are

    t_plus/minus = [(lambda_i-lambda_j)*B^2
                    +lambda_j*d*(lambda_i+lambda_j)
                    +/-2*B*sqrt(lambda_i*lambda_j*(d*(lambda_i+lambda_j)-B^2))]
                   /(lambda_i+lambda_j)^2.

Which roots delimit actual feasible pieces depends on the side condition and the endpoints. If both endpoint costs are <=B, the forbidden interval lies between the two roots. If only t=0 is feasible, only the smaller root is a true budget crossing and the other root is extraneous. If only t=d is feasible, only the larger root is the true crossing. Equality at an endpoint can leave a singleton feasible piece.

This suggests a cheap, exact-data generator of subset projection bounds/disjunctions rather than generic root finding. A rational enclosure of each radical can generate interior excluded endpoints, and the existing C1 endpoint verifier can recheck them before issuing any deduction. If one endpoint of the whole projection is already infeasible, the corresponding empty alternative can be removed to yield ordinary bound tightening, rather than introducing a useless branch. Certified inner/outer domain enclosures are now implemented and tested. Native branch/bound materialization and automatic recognition remain pending.

## C11. Integrality-compatible resource lattices

Derived but not implemented or experimentally tested as an integer solver. This is a consequence of the vertex/majorization results, not a novelty claim.

If every resource coordinate z_i is restricted to a common lattice Delta*Z_+, and d and a common cap M are multiples of Delta, the C2 minimizing vertex has q full caps and an integer-lattice residual d-qM. Consequently a continuous minimizing vertex is also lattice-feasible: C2 gives the exact minimum concave cost and exact budget feasibility for this integer class. For C6, the same conclusion holds with heterogeneous caps, provided every cap and d is a multiple of Delta and the normalized costs are identical.

For an inequality sum z_i>=d, replace d by Delta*ceil(d/Delta). Arbitrary upper caps can be replaced by Delta*floor(u_i/Delta) before the relevant theorem. An equality with d off the lattice is infeasible. These transformations use exact rational arithmetic. General coefficients c_i with integer x_i do not usually produce a COMMON independently attainable resource lattice; one must not infer applicability merely because all coefficients are rational. Different lattices per coordinate or additional coupling rows can destroy the no-integrality-gap conclusion.


## Prior-art clarification

C6 uses classical majorization, not a newly claimed inequality. Standard reference: Albert W. Marshall, Ingram Olkin and Barry C. Arnold, Inequalities: Theory of Majorization and Its Applications, second edition, Springer,2011, https://link.springer.com/book/10.1007/978-0-387-68276-1 . The C9 edge principle is likewise established reverse-convex optimization structure, already described by Kuno and Shi(2004). The research opportunity being evaluated is safe structure recognition, certified deductions and useful solver integration; novelty of the complete proposed combination remains unestablished.
