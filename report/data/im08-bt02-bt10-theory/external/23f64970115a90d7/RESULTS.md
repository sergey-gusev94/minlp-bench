# An objective floor preserves the fiberwise upward closure

2026-10-27. **LI0–LI5, including all proofs, examples, cache, native-schema
and cost claims: 0/2 fresh full independent mathematical/issue reviews.**
The frozen FP package is a reviewed dependency, not review coverage for
this extension. No new LP or numerical proposal was acquired.

At a matched zero-section relaxation state, an admissible lower objective
floor leaves every q support and every non-q **lower** support unchanged.
The stronger statement preserves the explicitly defined fiberwise upward
closure of the whole feasible set. On the complete retained sppb0pq
model this screens 1,711 of 3,074 ordinary coordinate endpoint objectives
from any direct improvement caused solely by that floor. The 1,363
remaining non-q upper directions are not ruled out; no assertion that any
of their actual scalar supports improve is made.

The scope includes simultaneous non-q upper-bound tightenings and q-box
changes with ordinary McCormick rebuilding, provided all non-q lower
bounds remain zero and the declared fixed rows remain. It compares the
floor and no-floor models **at the same state**. Supports can change
between different states. This is an order consequence of FP's classical
radial construction, with an endpoint/cache contract, not a new convexity
principle, publication-priority claim or measured speed advantage.

## LI0. State, order and named sets

Let R be a compact convex set of points (q,z), with z componentwise
nonnegative, and v affine. Require the uniform same-q section

```
(q,z) in R  implies  (q,0) in R and v(q,0)=0.        (LI0.1)
```

q may have arbitrary signs abstractly. In the native application its
entries are nonnegative pool proportions. Given finite T,U with
`T<=min(U,0)`, define

```
K = {(q,z) in R : v(q,z)<=U},
B = {(q,z) in R : T<=v(q,z)<=U},
Up(X) = {(q,z+r) : (q,z) in X, r>=0}.              (LI0.2)
```

Up is an upward closure **only in z**, with q held exactly fixed. No q
order is used. The title's set is this definition; an alternative
meaning of “lower image” is not assumed. Up(X) is not constrained to R's
box, and R itself need not be downward closed. Empty X has empty Up(X).

## LI1. Equality of upward closures

**Theorem.** Under LI0, `Up(K)=Up(B)`. More constructively, every
`p=(q,z) in K` has a point `p'=(q,z') in B` with `0<=z'<=z`:

```
v(p)>=T: p'=p;
v(p)<T:  alpha=T/v(p), p'=(q,alpha*z).             (LI1.1)
```

*Proof.* In the second case `v(p)<T<=0`, so v(p)<0 and the division is
defined. Moreover `0<=alpha<1`. The segment between p and its same-q
zero section lies in the uncut convex R; the displayed point on it has
objective T and hence also satisfies the upper cutoff. Since z>=0,
`0<=alpha*z<=z`. The first case is immediate. A point `(q,z+r)` in
Up(K) is therefore `(q,z'+[z-z'+r])` in Up(B). Conversely B is a subset
of K, so Up(B) is a subset of Up(K). This also covers empty K. QED.

There is no zero division: a point of objective zero is kept. T=0 is
included, as is T=U<=0. A zero section may violate a negative U; it is
used in the uncut R, while the constructed point satisfies both cuts.

## LI2. Exact support cone and cache operation

For any linear minimization direction

```
d(q,z)=a*q+b*z,              b>=0,                 (LI2.1)
```

with arbitrary a, if K is nonempty then

```
min_K d = min_B d.                                 (LI2.2)
```

*Proof.* Compactness gives an old minimizer p. LI1 constructs p' in B
with d(p')<=d(p), since q is unchanged and b>=0. Because B is a subset
of K, `min_K d <= min_B d <= d(p') <= d(p) = min_K d`. Thus all these
inequalities are equalities. In particular, if an exact old minimizer is scaled with
alpha<1, `(1-alpha)*b*z=0`; a strict improvement would contradict its
old optimality. QED. For empty K both feasibility problems are empty;
there is no finite attained endpoint to report.

An exact cached old lower certificate and attaining feasible primal
therefore give an exact new certificate without an LP: retain the old
lower bound, retarget the primal by LI1, and sandwich its new value
between that bound and its old optimal value. For a no-floor LP dual,
the old dual embeds after adding the floor row with multiplier zero.
This does not claim arbitrary floor-dependent dual or LVB prices survive
floor replacement. Exact support values do survive replacement of one
admissible floor by another at the same R,U, via the no-floor comparison.

For an approximate-optimality cache, let a valid old lower certificate be
ell and a **validated feasible** old primal have value d(p). Retargeting
gives `ell<=min_B d<=d(p')<=d(p)`, preserving or improving its certified
bracket. It does not certify old approximate row feasibility, nor force a
later numerical solve to return the same bracket. An old valid outer
bound keeps its certified precision; the true exact support is unchanged.
No acquisition of exact old optima is free or promised. Support/bracket
values transfer semantically after state/cache validation; materialize
scaled full witnesses only when those witnesses are requested.

The direction cone is universally maximal: if any b_j<0, fix q and all
other z to zero, take `0<=z_j<=1`, v=-z_j, U=-1/2,T=-3/4. The old minimum
of b_j*z_j is b_j, but the new minimum is 3*b_j/4>b_j. Thus no direction
outside b>=0 has the same universal guarantee under just LI0.

## LI3. Complete retained native class, including upper-bound events

Use the frozen CP constructor and the frozen FP0/FP2 full raw/template
audit listed in dependencies.json. The matrix fingerprint is
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
All 1,537 fields, 804 raw affine rows, 1,153 product roles, 115 columns
and 174 fixed pool-capacity RLT rows remain. The nominal LP has 5,705
rows, including 4,612 ordinary McCormick planes. There are 174 q and
1,363 z coordinates. This is the complete retained coupled model, not a
forest, single pool or subset of its quality rows.

The extended state family is specified without acquiring any optimum:

1. Each q interval [l,u] is any closed subinterval of its nominal [0,1].
2. Each z box is [0,d_j], with `0<=d_j<=nominal_upper_j`. This includes
   simultaneous tightening of physical-flow and W upper bounds.
3. Keep every raw affine, column and fixed capacity-RLT row unchanged.
   Rebuild each ordinary product envelope W=q*y on its current q box
   and partner box `[0,d_y]`. No additional cuts are silently inherited.
   Optional natural W upper clipping `min(d_W,u*d_y)` also fits (2).

For any q that occurs in such a state's R, (q,0) satisfies its q boxes
and all 17 disjoint unit q-simplexes. The other 787 raw affine rows have
no q terms and admit z=0; all changed z boxes still admit zero. Each
column is `sum W-y=0`. Each RLT is `sum W-P*q<=0`, with fixed P>=0 and
q>=0; it becomes -P*q<=0. The four ordinary McCormick planes at y=W=0
reduce, for q in[l,u] and d=d_y>=0, to

```
0>=0;       0>=d*(q-u);
0<=d*(q-l); 0<=0.
```

All hold, even for d=0 or l=u. Independent W upper bounds and optional
natural clipping contain zero. Every q cost and the objective constant
are zero, so the section's objective is exactly zero. The model stays
compact and convex. Thus LI0, and hence LI1/LI2, apply separately at
**every** such state. Infeasible q simplexes cause no exception.

The frozen FP checker verifies the nominal row identities exhaustively;
the displayed symbolic inequalities prove the extended family, not a
finite sampling inference. The new checker also independently rebuilds
all 4,612 planes in several changed-upper fixtures and replays all boxes
and rows at their zero sections. These are supplemental regressions.

Zero throughput with arbitrary quality/proportion choices is classical
pooling structure. Positive terminal demands, positive partner or W
lower bounds, changed side rows or extra hulls must be revalidated; a
pooling filename alone does not establish this contract.

## LI4. Endpoint screen, limits and paid work

Minimizing either q_i or -q_i has b=0. Minimizing any z_j has b=e_j>=0.
Consequently, at any matched state in LI3, adding an admissible floor
cannot directly change any of

```
2*174 + 1363 = 1711 of 2*1537 = 3074
```

ordinary coordinate endpoint objectives. Exactly 1,363 ordinary non-q
upper directions remain outside this screen. They **may** improve; this
is not evidence that any one of their retained-model scalar supports
actually does. Joint feasible-set loss alone does not prove scalar loss.
The economic objective can improve because its z coefficients include
negative entries. This is consistent with unchanged lower supports.

This is matched-state invariance, not equality across upper boxes,
upper cutoffs, rows or policies. Upper-OBBT values can change and change
subsequent states. A trajectory involving positive non-q lower bounds
or their rebuilt envelopes is not covered. One may reapply the screen
at a later state only after checking its premises. There is no new
mixed-variable trajectory theorem and no claim that OBBT is unnecessary.

Let N be fields, M expanded LP rows, P products, H the expanded sparse
coefficient incidence including box/objective data, and Bsrc total bytes
of all pinned inputs read. After validated decoded data and product/row
roles are available, the schema/template scan costs O(H+N+P) rational
operations, plus explicit row-identity lookups; memory O(H+N+P). The
symbolic section argument is then reusable for any declared LI3 state;
checking supplied new bounds costs O(N), and materializing its changed
planes costs O(P). The arithmetic cost of retargeting one already
validated dense point is O(N), including its objective evaluation;
classifying a dense direction as b>=0 costs O(N). Full untrusted point
replay adds O(H+N) rational operations. Expanding k dense output points
costs at least Omega(kN) fields and their actual encoded bytes. No LP
acquisition, primal/dual optimality verification or initial decoding is
hidden in these construction bounds.

The actual inherited constructor is **not** advertised as linear: it
searches all raw-row supports per pool and scans a pool's paths per q
when making RLT rows. With raw incidence Hr, pools G and per-pool counts
Q_g,P_g, a conservative additional arithmetic/index-work charge is
`O(G*(Hr+Rraw)+sum_g Q_g*P_g+H+N)`, plus product/column sorting and matrix
fingerprinting/serialization and exact-decimal parsing. Hash checks read
O(Bsrc) bytes. The supplied checker pays these inherited steps anew;
there is no claim that its wall-clock cost equals just the schema scan.

Bit costs are separate. If inputs to a retarget have rational numerator
and denominator length <=B, an objective with s nonzero coefficients has
a conservative O(sB) bit bound on a common-denominator sum; alpha and
each scaled coordinate have O((s+1)B) bits. Exact arithmetic/gcd costs
must be charged at those lengths. For a row of t terms with coefficient
and point lengths bounded by L, direct residual summation has O(tL)-bit
intermediates; sum the corresponding multiplication/addition/gcd costs
over rows. Template building only makes bounded-length products of input
endpoints. This is polynomial bit accounting, not unit-cost rationals.
Already expanded rational points, source bytes, sorting and output
length remain separately paid. No net savings or solver runtime claim
follows from the endpoint count or absence of new LP calls.

## LI5. Exact boundaries checked without numerical optimization

All examples are geometric LP scope examples, not demonstrations that
their floors are original-valid. A native original-valid floor is supplied
by frozen FP/OG. These examples are small compact convex sets; their
inequalities prove the endpoints. q is fixed at zero when omitted. The
checker verifies explicit rational attaining primals and raw-row duals.

* **Upper directions / cone sharpness:** `z in[0,1],v=-z,U=-1/2,T=-3/4`.
  K has z in[1/2,1], B has z in[1/2,3/4]. Their lower endpoints agree
  but upper endpoints differ; any negative z coefficient has the LI2
  strict change. Thus the screen does not cover economic improvement.
* **Signed z:** `z in[-1,0],v=z,U=-1/4,T=-1/2`. The zero section exists,
  but min z increases from -1 to -1/2. Scaling is upward in this signed
  coordinate, so the nonnegative-z premise is necessary for this cone.
* **No zero section:** `x,y in[0,1],x+y=1,v=-y,U=-1/4,T=-1/2`.
  Old min x is0 at(0,1); new min x is1/2 at(1/2,1/2). The affine demand
  excludes (0,0), and an actual non-q lower direction improves.
* **Positive-bound event:** initially `q,x,y in[0,1],x>=q+y-1,v=-x`.
  It has the same-q zero section. After installing y>=1, compare at
  U=-1/4,T=-1/2: old q projection is[0,1], new is[0,1/2], since x>=q
  and the floor says x<=1/2. This event invalidates LI3; the theorem
  cannot be propagated through arbitrary positive-lower-bound changes.
* **Changed U:** on `q,z in[0,1],z<=q,v=-z,T=-1`, changing U from0
  to-1/2 changes min q from0 to1/2 although each state has the zero
  section and matched-state floor invariance.
* **Changed rows:** start with independent q,z unit boxes, v=-z,
  U=-1/2,T=-3/4. Adding z<=q changes min q from0 to1/2. Both models
  separately have the zero section; cross-row reuse does not follow.
* **Changed upper bounds:** `q,x,y in[0,1],x<=q,y<=1-q,v=-x-y,U=T=-1`.
  Feasibility forces x=q,y=1-q. Initially max q=1; tightening only
  x's upper endpoint to1/2 makes max q=1/2. Both states still satisfy
  LI0's abstract zero-section premise. This prevents a claim of
  identical upper-OBBT trajectories or supports across upper boxes.

The restrictions `T<=0`, `T<=U`, zero section objective0 and fixed U are
also material: with v=-z in[−1,0], a positive floor empties the band; a
floor above U can prune. The q-cost example already proved in frozen
FP6 changes q projection despite a geometric zero section when its
objective is not uniformly0. No result here licenses a new cut without
checking its validity for the original problem. LI1 is a geometric LP
comparison and does not itself supply an original-valid floor.
