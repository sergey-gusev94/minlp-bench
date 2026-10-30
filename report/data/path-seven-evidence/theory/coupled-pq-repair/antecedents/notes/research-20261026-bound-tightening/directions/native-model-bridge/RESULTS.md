# Native pooling structure for persistent OBBT certificates

2026-10-26. **Complete NB1--NB6 package through two independent full
mathematical reviews**, including every supporting example, boundary and
cost. Exact scope/version reconciliation is in ../../reviews/ACCEPTED.md.
Publication priority, practical importance and solver speedup remain
unestablished. This directory contains research and exact checks, not a
solver implementation.

The useful model bridge is the concentration (flow or P) formulation of
standard pooling. At fixed concentrations and physical flows, its quality
product repair is a bounded circulation, separately for each attribute.
A pool--terminal forest therefore has linear-work repair, with arbitrary
bypass topology and arbitrarily many attributes. Even a cyclic pool--terminal
graph has an ordinary network-flow oracle. Standard economics is linear in
physical flows: the objective is constant during lift repair. Thus the dense
cutoff does not require convex cost messages on this family.

This is a rigorous application contract and a stronger native baseline,
not a new network-flow or consistency algorithm. Its second part constructs
a nonphysical partial witness that survives both a whole-pool hull and
separate single-terminal hulls. It avoids affinely fixed nonlinear inputs.
The small example also admits an elementary exact global solution; it
does not demonstrate superiority to the strongest cheap analysis of itself.

## NB1. Exact native fixed-input repair

Let I be sources, L pools, J terminals, and K a finite set of conserved
attributes. There are no pool-to-pool arcs. All data are rational. Physical
flows have finite nonnegative lower/upper bounds:

```
a_il : source i -> pool l;   f_lj : pool l -> terminal j;
b_ij : source i -> terminal j;   p_lk : pool concentration.
```

Concentration intervals are finite, possibly signed or singleton. Source
attribute values C_ik are constants. Put x=(a,f,b,p), and include any other
bounded variables appearing only affinely in x. Source/pool capacities,
terminal demand intervals, arc capacities, and mass conservation are fixed
affine rows in x. In particular, sum_i a_il=sum_j f_lj. The nonlinear rows
are represented using one distinct lift w_ljk=p_lk f_lj per outlet and
attribute:

```
sum_j w_ljk = M_lk(x) := sum_i C_ik a_il;                (1)
Qlo_jk t_j - B_jk(x) <= sum_l w_ljk
                     <= Qhi_jk t_j - B_jk(x),           (2)
t_j=sum_l f_lj+sum_i b_ij; B_jk(x)=sum_i C_ik b_ij.
```

Missing specifications in (2) are omitted. Exact specifications are one
ranged/equality factor, not two graph factors. Use the four McCormick rows
on a supplied box P for each product. This is an exact formulation of the
original mixing equations before relaxation: expanding sum_j p_lk f_lj
and using mass conservation gives the usual incoming quality balance.
It does not assert equivalence of different *relaxations* of pooling.

Fix rational xbar in P. Check every x-only row first. Each product now has
its independently evaluated closed fiber [L_ljk,H_ljk]. For inputs s,t
with bounds [ls,us],[lt,ut], this is

```
L=max(ls*t+lt*s-ls*lt, us*t+ut*s-us*ut);
H=min(us*t+lt*s-us*lt, ls*t+ut*s-ls*ut).                 (3)
```

Additional unary lift restrictions can be intersected into (3). For a
terminal without a lower or upper specification use, respectively, the
sum of its incident L or H values as that side of (2). Intersect any
specified interval with those sums. This makes every bound finite without
changing feasibility, and treats terminals of degree zero correctly.

**Candidate NB1.** The remaining lift feasibility problem is, for each
attribute k, exactly the bounded circulation on nodes L union J union {r}:

```
r -> l : [M_lk,M_lk]; l -> j : [L_ljk,H_ljk];
j -> r : the interval in (2).
```

Negative bounds are allowed in this mathematical circulation. Flow on
l->j is w_ljk. Consequently arbitrary cycles in the pool--terminal graph
do not obstruct exact fixed-input repair. The objective cutoff is treated
in NB3, rather than added to this incidence graph.

*Proof.* Conservation at l is (1), at j says its outgoing arc equals its
total incoming quality mass, and its arc interval is exactly (2). Root
conservation follows by summing the other conservation equations. Conversely
any feasible w extends uniquely on these root arcs and satisfies every
remaining row. Attributes have no shared unknowns once x is fixed, hence
the separate problems compose. Empty intervals or a failed x-only row
certify failure before building a circulation. QED.

For completeness, bounded circulation has an exact ordinary max-flow
reduction. Subtract each arc's lower bound l_e, leaving capacity u_e-l_e.
At v the residual flow must have outflow minus inflow
`d_v=sum_in l_e-sum_out l_e`. Add super-source->v capacity d_v when d_v>0,
and v->super-sink capacity -d_v when d_v<0. Their totals agree. A max flow
saturating their total D is equivalent to feasibility; add l back to its
original-arc flows. If D=0, zero residual flow is feasible. If maximum flow
is less than D, its cut proves failure. This proof also covers signed
quality masses. Cut necessity follows directly from conservation:
`sum_out(S) l_e <= sum_in(S) u_e` for every vertex subset S; the failed
super-source cut yields a violated inequality of this form. Network-flow
algorithms and these cut conditions are established tools, not contributions.

## NB2. Forest specialization and complete costs

Let G=(L union J,E) be the undirected graph of allowed pool--terminal arcs.
Arcs fixed to zero may be retained or removed after checking their fibers.
Parallel identical physical arcs must be combined validly or treated as
parallel edges; they are not silently declared a simple forest. Each
attribute's row--lift graph is the subdivision of G: w_ljk touches its
pool row and terminal row. Missing or absorbed rows only delete graph
nodes/edges. A ranged terminal row can also be encoded by one equality
with one bounded leaf slack. Do not duplicate it as two factors.

Let H count 1, all explicitly listed variables, rows, attribute copies,
and all nonzeros, including affine evaluation data, objective coefficients,
unary rows, and zero entries that have to be read. Let L0 be total input
encoding length, including P and xbar. Reading, x-row checks, (3), RHS
evaluation, and recognizing the graph cost O(H) rational arithmetic.

**Candidate NB2.** If G is a forest, exact repair and a full attaining lift
take O(H) arithmetic and O(H) rational storage. On arbitrary G one may use
ordinary Edmonds--Karp max flow in each attribute network, giving the loose
bound O(H^3) arithmetic and O(H) working rationals. Graph indices and output
are additional O(H) words; a lift contains one rational per product.
A failed circulation returns an O(H)-size cut and its rational deficit.
These costs include construction and traceback; no LP is a unit-cost oracle.

*Forest proof.* Root each component of the row--variable incidence forest.
A variable message is its fiber intersected with child row messages. At
a row, child contributions form the exact interval [sum lower,sum upper],
since their subtrees are disjoint. The acceptable parent interval follows
by subtracting this interval from the equality RHS, or subtracting it from
the allowed terminal-sum interval. Intersect with the parent fiber. Empty
messages certify failure. A root value in its final interval extends to
every row: intersect the desired child-sum interval with its attainable
sum interval, choose a value there, start children at their lower bounds,
and fill their capacities until that sum is reached. Then recurse. Each
incidence and row is scanned a constant number of times. Isolated variables,
isolated rows, exact ranges, and zero-degree factors follow the same rule.
This proves completeness, construction and the cost. It is the existing
interval forest algorithm specialized to native coefficients +1. QED.

*General-network cost.* Edmonds--Karp uses O(V E^2) arithmetic on a network
with V vertices and E arcs: each shortest augmenting path increases a
distance after its critical arc recurs, giving O(V E) augmentations with
O(E) work each. Summing over attribute networks is at most O(H^3).
This is a conservative alternative, not a claim that it is the best flow
algorithm or cheap enough to use in a solver.

*Bits.* Let L1 be the total encoding length of the evaluated fiber and
network rational data. Constant-degree products and explicitly listed
sums give a polynomial bound on L1 in H+L0. Use a common denominator D0
equal to the product of those denominators; its bit length is at most L1.
All flow residuals, tree interval endpoints, and reconstructed flows are
integer multiples of 1/D0. Max-flow values are bounded by total capacities
and lower-bound supplies; their numerator lengths are O(L1+log(2+H)).
For the tree routine a conservative O(H(L1+log(2+H))) bound allows all
nested interval sums and traceback. Thus elementary exact rational/integer
arithmetic gives polynomial bit time and polynomial output length. The
linear and cubic bounds are arithmetic bounds, not bit or wall-time bounds.
There is no inverse-throughput or assumed numerical feasibility tolerance.

## NB3. The native all-future objective and reservoir contracts

Assume the ordinary pooling objective `v(x)=c0+c*x`, with no lift cost.
Let zbar=(xbar,wbar) be an exactly checked current relaxation point, and
let Lcert be a certified lower bound on that same relaxation optimum L(B).
Producing this primal/lower-bound pair is an input cost, not part of NB2.
Select original coordinates S whose bounds alone are allowed to change.

In the fixed-input network replace the fiber of every product incident
to S by the singleton `{pbar_lk*fbar_lj}`. Keep the other fibers at B.
This is the T5 slice, rather than only T1's repair of touched products:
untouched products may move to balance a pool. Coordinates a,b or other
purely affine inputs touch no envelopes, so their selection changes no
product interval, though their retained values still matter for persistence.

**Candidate NB3(a).** NB1/NB2 decide exactly whether there is a common
fixed-input witness for every C subset B containing xbar with unchanged
coordinates outside S. If repair succeeds and v(xbar)<=U, every allowed
future OBBT sequence restricted to S satisfies

```
L(B) <= L(C_t) <= v(xbar),
0 <= L(C_t)-L(B) <= v(xbar)-Lcert.                      (4)
```

In particular, a current optimal xbar with a feasible slice certifies zero
objective improvement, even when residual graph errors remain elsewhere.
It says nothing about information from directional duals, conditioning,
other coordinates, future cuts, or search time. Failure rules out only
this fixed-input common-witness class, not all useful screening witnesses.

*Proof.* The smallest box in the class fixes each S coordinate to xbar.
Exactly its incident products become graph values; other fibers stay at
B. NB1 therefore decides the T5 slice. A feasible repair has the same
objective as zbar. In every containing C its changed envelopes accept the
exact products and unchanged envelopes accept the old fibers. Fixed rows
continue to hold. If its projection survives one bound update, the same
argument puts it in the next rebuilt cutoff relaxation. Each sound update
retains its projection because it is cutoff-feasible; induction proves
persistence. Monotonicity and minimization give (4). QED.

**Candidate NB3(b).** For witness discovery on any P and fixed projection x,

```
q(P,x)=v(x) if native repair succeeds; +infinity otherwise. (5)
```

Thus forest models supply the witness-discovery R1 and face-first FD1/FD4
exact oracles in O(H) arithmetic per call. For n original coordinates
and k distinct supplied projections, the existing face-first bound gives
O(nkH) oracle arithmetic plus O(nk log(2+k)) face/list maintenance. Reservoir
storage is O(nk); storing O(nk) full witnesses additionally costs O(nkq)
rationals for q products. A one-cutoff return stores at most 2n lifts,
O(nq) output rationals, besides the reservoir and O(H) working data.
At most k all-cutoff box records can be retained; include their O(nk)
box entries and actual witness output/copy costs. Reconstruction rather
than retaining witnesses requires charging fresh repair calls. Finite
cutoff transition levels belong to the original scores {v(x):x in V}.
Equality at a level is included. Hull endpoints come from the immutable
reservoir, so NB2's polynomial bit statement transfers with total reservoir
encoding length counted. These are consequences of the existing discovery
theorems, not new call-count theorems.

There is no dense cost-message minimization to accelerate on this standard
objective. The pending FM results are neither needed nor promoted here.
Quality-mass prices in the objective would instead give a min-cost flow,
and affine recourse can change the network or its objective. Those are
different input contracts and are not covered by (5).

## NB4. Robustness to separate whole-block convexification

The network characterization concerns exactly the specified termwise
P-formulation. It cannot certify added rank-one, PQ/RLT, or cross-attribute
rows by ignoring them. Here is a stronger, explicitly verifiable sufficient
contract for a supplied witness when local whole-block hulls are present.

For each local nonlinear block Q, define its exact feasible set E_Q(C)
including the block's retained coordinates, its exact products and its
listed fixed local rows, using bounds C on original variables. Suppose
the relaxation requires the corresponding projected z to belong to
conv(E_Q(C)). Supply rational weights lambda_Qh>=0 summing to one and
exact block points z_Qh in E_Q(B) such that

```
sum_h lambda_Qh z_Qh = z restricted to Q;
(z_Qh)_i=xbar_i for every selected original i in Q.      (6)
```

Check all global affine rows, bounds and the cutoff at z. Different blocks
may use different decompositions; their averages must agree with the
same z on every shared coordinate. Any additional non-hull row must also
have its own check and persistence justification.

**Candidate NB4.** Such a z persists and satisfies (4), for the relaxation
with these whole-block hulls, under the same selected-coordinate updates.
Verification costs the total explicit support size, exact product/row
evaluations at every support point, and all weighted coordinate sums.
For support lists of lengths r_Q and explicit local descriptions of size
H_Q, a conservative bound is O(H+sum_Q r_Q H_Q) arithmetic and matching
explicit storage/output. Supplied rational encodings are counted. No cheap
general decomposition discovery or bounded support encoding is assumed.

*Proof.* On every C in the class, every support point stays within its
original-variable bounds: selected coordinates equal xbar and others
have unchanged bounds. All its exact graph equations and fixed local rows
remain valid, so it belongs to E_Q(C). Its same convex combination gives
z_Q in conv(E_Q(C)). Fixed global rows hold at z, not necessarily at each
block support point. This proves common-witness feasibility; the induction
in NB3 applies. Convexification, mixtures, and this persistence principle
are classical. This explicit local-support construction is an application
extension, not a new convex-hull theorem. QED.

**Candidate NB4(b): native two-feed hull producer.** There is a simple
producer for the whole-pool part of (6), rather than an assumed hull
membership oracle. For one attribute, take two physical feed qualities
0 and 1, concentration bounds [a,b] subset [0,1], pool mass/quality rows,
and arbitrary explicitly listed fixed local rows and capacities. Start
with a proposed pool point satisfying its McCormick rows, bounds and
listed fixed local rows, including both pool balance rows. Suppose
`a<pbar<b`. For each outlet set

```
f^a_j=(b*fbar_j-w_j)/(b-pbar);
f^b_j=(w_j-a*fbar_j)/(pbar-a);
lambda_a=(b-pbar)/(b-a), lambda_b=(pbar-a)/(b-a).        (10)
```

At support a use exact products a*f^a, h1=a*sum f^a,
h0=(1-a)*sum f^a; at b use the corresponding b expressions. Check
every bound and local row at both states. If they pass, these states
give the proposed full pool point as their weighted average: average
flows are fbar, average products are w, and pool conservation makes
average intakes exactly the proposed h0,h1. For every selected outlet
flow whose product has been repaired to pbar*fbar, (10) gives
`f^a_j=f^b_j=fbar_j`. Thus (6) is automatic for selected outlet flows.
Selected pool concentration or intake coordinates require the same
support-equality test separately; no automatic claim applies to them.

If pbar is a concentration bound endpoint, including a=b, McCormick
forces every product exact; the proposed feasible pool point itself
is the singleton support. No division is used there. In the interior,
formulas (10) and the two checks cost O(H_pool) arithmetic, including
support output; encodings stay polynomial in the supplied rationals.
Very small denominators are allowed with their actual bit costs, not
a bounded conditioning constant. A failed check does not prove hull
nonmembership: this is a sufficient producer, not a full hull algorithm.

This gives a native model subfamily with a complete cheap recipe:
NB2 redistributes the lifts; (10) certifies the whole-pool hull; supplied
local terminal supports or explicitly checked persistent terminal rows
complete NB4. The full network alone remains insufficient in the presence
of hull constraints. Affine changes of the two feed quality values require
transforming the concentration and quality-mass variables consistently;
only the normalized 0/1 statement is asserted here.

## NB5. Connected pooling example with a genuine residual gap

All statements in this example and its baseline comparisons are covered
by the completed scoped pair; their practical importance remains unestablished. One pool has two sources of qualities 0 and 1,
intakes h0,h1 in [0,4], concentration p in [0,1], and four outlets
A,B,E,F with f in [0,1]. There are no affine rows fixing p or any outlet
to an interior constant. Source capacities are four; pool capacity is four.
Mass balance is h0+h1=sum f, quality balance is sum w=h1. Products are
w_j=p*f_j. Outlet E and F have no quality restrictions, zero demand lower
bounds, and zero unit revenue/cost. Their allowed demand interval is [0,1].

Terminal A has demand one and quality at most 1/4. Its only bypass has
quality zero and flow bA=1-fA. Terminal B has demand one and quality at
least 3/4. Its only bypass has quality one and flow bB=1-fB. Each bypass
has capacity one and costs one per unit; the pool and its source flows
are free. Retain source-usage capacities h0+bA<=4 and h1+bB<=4.
All displayed global points and endpoint witnesses satisfy them. Thus
the other fixed rows and objective are

```
fA+bA=1, fB+bB=1, wA<=1/4, wB+bB>=3/4;
v=bA+bB; U=1.
```

U is a genuine incumbent: p=1/2, fA=fB=1/2, bA=bB=1/2,
fE=fF=1/2, exact w, h0=h1=1 gives cost one.
Here is an optimal termwise LP point and its repaired witness:

```
p=1/2; (fA,fB,fE,fF)=(3/4,3/4,1/2,1/2);
bA=bB=1/4; h0=h1=5/4;
wbar=(1/4,1/2,0,1/2);   wrepair=(1/4,1/2,1/4,1/4).      (7)
```

Every fiber on the unit boxes is [max(0,p+f-1),min(p,f)]. Both vectors
in (7) lie in these fibers, have sum 5/4, meet terminal bounds, and have
objective 1/2. A dual-free exact LP lower certificate is

```
wA>=p+fA-1 and wA<=1/4  => fA<=5/4-p;
wB<=p and wB>=fB-1/4   => fB<=p+1/4;
fA+fB<=3/2 => bA+bB>=1/2.                              (8)
```

Select S={fE}. Original wbar fails when fE is fixed to 1/2. Changing
wE from 0 to 1/4 and the *unselected* wF from 1/2 to 1/4 repairs it.
NB3 certifies zero further objective improvement from every allowed
sequence on fE, including a degenerate fE interval {1/2}. It also certifies
S={fE,fF}. Selecting fA, fB, or p instead makes the fixed-input slice
infeasible: exact wA=3/8 violates 1/4, or exact wB=3/8 violates 1/2.
This proves a strict action boundary for this supplied projection.

There remains a true original gap. For any exact original point and
0<p<1, terminal constraints require

```
bA>=max(0,1-1/(4p));
bB>=max(0,(3/4-p)/(1-p)).                              (9)
```

On p in [1/4,3/4], the sum minus 2/3 is
`(4p-1)(3-4p)/(12p(1-p))>=0`. On p<=1/4 the B bound alone is
at least 2/3; on p>=3/4 the A bound alone is at least 2/3. At p=0 or
p=1 the original rows directly require, respectively, bB>=3/4 or
bA>=3/4. The bound 2/3 is attained at p=1/4, fA=1, fB=1/3,
bA=0,bB=2/3, fE=fF=1/2, h1=7/12,h0=7/4.
Thus original optimum=2/3, LP bound=1/2, while the selected action's
all-future objective ceiling is 1/2. The witness is nonphysical; it is
not an incumbent or an upper bound on the original optimum.

**Full local hull checks.** Let the whole-pool block include source intakes,
p, all outlets, all products, pool mass/quality balance and their bounds,
but exclude terminal quality/demand rows. The repaired point is the average
of the following two *exact* pool states:

```
p=0: f=(1,1/2,1/2,1/2), w=(0,0,0,0), h0=5/2,h1=0;
p=1: f=(1/2,1,1/2,1/2), w=f,         h0=0,h1=5/2.
```

Both states have fE=fF=1/2. NB4 therefore proves persistence under the
whole-pool hull, including any valid pool-only rank-one/aggregate cuts.
The separate A terminal block (p,fA,wA,bA plus demand/specification) has
the decomposition of (7) with weights 2/3 and 1/3 at
`(1/4,1,1/4,0)` and `(1,1/4,1/4,3/4)`. The B terminal block has
weights 1/3 and 2/3 at `(0,1/4,0,3/4)` and `(3/4,1,3/4,0)`.
These are exact local states, so their *full* hulls, not only tangent
cuts, accept (7). E,F blocks accept their exact products. These separate
hulls can be imposed simultaneously with the common affine rows and
retain bound 1/2 by (8). Convexifying a block containing the entire pool
and both terminal specifications is stronger and eliminates this gap.
No claim is made against that full coupled hull or PQ formulations.

**Cheap propagation comparison.** Each endpoint of p,fA,fB,fE,fF has an
original feasible witness at cutoff one. For p=0 choose fA=1,fB=1/4,
bB=3/4; for p=1 use the reversed pair. To attain fA=0 use p=1,
bA=1,fB=1; to attain fB=0 use p=0,bB=1,fA=1. The other core flow
endpoints occur in these same states. Easy outlet endpoints are arbitrary
in [0,1] in those states, with corresponding intakes inside [0,4]. Thus
no sound original-row interval propagation or exact cutoff-bound reduction
can narrow these five coordinates' full intervals. Other flow/intake
bounds may narrow; no assertion of a whole-model propagation fixed point
is made. This excludes the earlier affinely fixed-half-input explanation.

These physical face witnesses are also a stronger screening baseline when
available: they protect all five nonlinear-input intervals, not just the
selected easy outlets. The core slice failures above therefore do not
establish useful actual tightening on the core. The example does not
separate the proposed certificate from an original-feasible face reservoir.

Nevertheless (9) is the strongest cheap baseline for this particular
example: elementary normalization and a single-parameter calculation
already solve it exactly. NB5 demonstrates a real residual gap and a
robust local witness, not useful unsolved optimization or runtime savings.
It must not be promoted as evidence of practical superiority.

## NB6. Usefulness boundaries and recommended native contract

The target *family* is broader than NB5: arbitrary supplies/demands,
arbitrary bypass network and economics, multiple pools and independent
attributes, with pool--terminal forest incidence when linear repair is
required. The important distinction is that bypass rows may couple many
original flows, but disappear as unknowns after fixing their projection.
Thus a simple lift oracle does not solve the nonlinear model. The local
one-pool upper-bound hardness construction cited in LOCAL-AUDIT.md already
has a star pool--terminal graph and nonconstant economic decisions. Its
bypass structure and coefficient encoding are essential restrictions to
retain when invoking that antecedent; this note supplies no new hardness
reduction. Conversely, the local two-source-vector convex feasibility
result applies only under its exact-contract/capacity premises and is
a stronger baseline whenever those premises hold.

The concrete candidate use is: take an already available primal projection
and lower certificate; check whether proposed coordinates can be made
exact by native bounded-flow redistribution while residual products stay
relaxed; use (4) to cap their objective value. For cached projection pools,
use NB2 and (5) to discharge the exact discovery oracle. This can be
meaningful without all inputs being fixed by affine rows, and without
solving a new generic LP to find a witness. It does not prove that checks
are cheaper than warm-started directional LPs or simple existing filters.
The strongest fixed-input baseline is precisely bounded circulation or
tree propagation: the proposed contract does not beat that baseline; it
uses its complete output to certify an all-future action decision.

Complete limitations:

- Fixed rows, objective, cutoff, product representation, and unselected
  bounds stay unchanged. New cuts, new pool links, tightened recourse or
  unselected bounds, and incompatible cutoff changes require reverification.
  A failed repair heuristic cannot authorize deletion in FD or R1.
- Zero throughputs cause no division. Nonnegative zero total flow forces
  physical arcs zero; graph products with zero outlet flow are zero in
  (3). Concentrations at an inactive pool follow the declared box convention.
  Degree-zero pool rows require M=0; degree-zero terminals check their
  bypass mass directly. Empty sets, zero qualities, singleton fibers,
  repeated qualities, zero objective coefficients and redundant rows are
  included. False constant rows fail immediately.
- Multiple independent attributes replicate the network. Cross-attribute
  lift identities, extra sum-of-products rows, source-proportion PQ/RLT
  links, and arbitrary recourse are not automatically network rows. Check
  them explicitly; general failures return the model outside NB1, not a
  false infeasibility result. NB4 is sufficient when supplied supports
  certify the actual extra hull rows.
- Lift variables are continuous. If bounds are rounded using integrality,
  the persistent projection must be integral on every rounded coordinate.
  NB5's fE=1/2 does not survive binary rounding. Binary arc installation
  variables can be retained as fixed integral inputs if every installed-
  capacity row is checked. No completeness for an integer slice is claimed.
- Standard linear economics makes (5) hold. Objective-only quadratic
  models, whole convex quadratic objectives, and linearizable physical
  special cases should use their stronger native baseline. A whole convex
  function is not replaced by termwise lifts to manufacture a benefit.
- A tiny protected box may give weak movement ceilings. Objective ceilings
  and protected-bound ceilings are separate outputs. NB3 needs no face
  coverage; FD discovery does. Neither computes the actual OBBT limit in
  general, nor justifies setting the search domain to a protected box.
- Acquisition, exact checking, output and later invalidation costs matter.
  There is no automatic favorable amortization or runtime interpretation.

The principal unresolved contribution objection is value: these are native
specializations of existing persistence plus classical flow/convexification.
The local literature comparison cannot establish novelty. The evidence
supports a concrete application contract and a better oracle choice, not
a headline new global pooling algorithm. A later study would need actual
cached projections from a declared formulation and a fair measured baseline;
such experiments and solver work are outside this assignment.
