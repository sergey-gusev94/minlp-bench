# Star-local coordinate actions on affine factor forests

2026-10-26. **SA0--SA6, SA-X1--SA-X5 and every supporting, certificate,
example and cost claim have completed two independent full mathematical
reviews.** Exact frozen identities, the minor component-policy clarification
and remaining objections are reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). Author checks and sibling reviews
remain separate from this package's own pair. No publication priority,
practical speedup, or solver performance is established.

The strongest surviving candidate is an exact batch of **individual**
original-coordinate feasibility decisions at one fixed original point.
If each coordinate's forced products in each component form one node or
part of one factor star, one shared interval computation decides all
eligible actions in linear total rational/graph work. The same data give
a verifiable implicit certificate and lazy witness handles. Arbitrary
signed coefficients, ranged factors, high degrees and affine recourse
are allowed. The objective must be constant during repair.

This is an action-shape and complete cost contract built on classical
exact interval tree consistency and T5. Native pooling NS is its
specialization, not another independent mathematical contribution.
General nonconstant-cost all-forest batching remains open here.

## SA0. Model, normalization and precise output

Original coordinates x have an explicitly indexed finite rational box B.
Fix one rational xbar in B. There are p distinct continuous direct-product
lift nodes w_e=x_i*x_j, with i=j permitted, and bounded continuous affine
recourse nodes. A product's distinct original labels form lambda(e), of
size one for a square and at most two otherwise. Recourse has no labels.
No recursive factor DAG or merged aliases of different product expressions
are included. Distinct lifts of the same expression may remain distinct.

Use the four McCormick planes. At fixed xbar their interval is

```
I_e = [max(li*xbar_j+lj*xbar_i-li*lj,
           ui*xbar_j+uj*xbar_i-ui*uj),
       min(ui*xbar_j+lj*xbar_i-ui*lj,
           li*xbar_j+uj*xbar_i-li*uj)].                 (1)
g_e = xbar_i*xbar_j.
```

For a square use the same formula with the same input in both positions;
this specifies the aliased four-plane model, not an unspecified square
relaxation. Fixed unary lift restrictions and explicitly supplied natural
product bounds are intersected into I_e. Recourse nodes use their own
finite intervals I_v. Empty bounds fail. For all boxes in the future
comparison, unary restrictions are unchanged. Natural product ranges may
be recomputed: they contain graph targets on touched products, and are
unchanged on untouched products.

All other constraints are explicitly listed fixed affine rows in x,w,y.
Evaluate their x terms once. Combine repeated coefficients of each remaining
variable **within a row**, then drop zeros. An equality or ranged row is
ONE factor, never two factors with the same neighbors. Do not combine
distinct duplicate rows or eliminate arbitrary variables to manufacture a
forest. The resulting system is

```
F = {z : z_v in I_v, sum_v a_rv z_v in R_r for each r},    (2)
```

where z comprises products and recourse, and all retained a_rv are nonzero
rationals of either sign. Let G be its row--variable incidence graph.
The main theorem assumes G is a forest, including isolated vertices.
Recognize this promise; a cycle means unsupported input, not infeasibility.
No integrality of the repair variables is enforced.

Ranges can initially be one-sided, two-sided, equalities, or unrestricted.
Intersect R_r once with the finite initial-box sum interval

```
[sum_v min(a_rv*l_v,a_rv*u_v),
 sum_v max(a_rv*l_v,a_rv*u_v)].                          (3)
```

This changes no full feasible point. It makes every numerical row range
finite; an empty intersection fails. A degree-zero row uses sum interval
[0,0], so it passes exactly when its original range contains zero. Its
constant x contribution was already moved to its range. Symbolic missing
endpoints require no infinite arithmetic. Clipped factors define the
subtree messages below; they need not equal the messages of an unclipped
subtree with its boundary box removed. Full feasibility is unchanged.

Check original-only rows, xbar's bounds and every listed model restriction.
Use a fixed objective v(x)=c0+c*x with **zero residual lift/recourse cost**.
An alternative representation is allowed only after a supplied exact
identity proves it constant on every permitted repair; producing and
checking that identity is additional input work. The basic theorem simply
checks the zero residual coefficients. Set vbar=v(xbar) and require vbar<=U.
The objective cutoff thus adds no factor to G.

For original label i define T_i={e:i in lambda(e)}. Its action restricts
F by z_e=g_e for all e in T_i. Partition T_i by **base** connected component
of G. A nonempty group is star-local if it is one node, or if every member
is adjacent to a single common factor r. A proper subset of r's neighbors
is allowed. An action is eligible when every group is star-local. A label
with no products is eligible with an empty group list. Multi-node groups
have at most one common row: two common rows and two distinct variables
would make a four-cycle.

Outputs are PASS/FAIL for eligible actions and UNCLASSIFIED for others.
FAIL is exact emptiness of this action's fixed-input slice. If the complete
base slice or constant checks fail, every action slice is empty, so all
labels may instead receive FAIL irrespective of shape. Otherwise an
outside-class action remains UNCLASSIFIED, even if another method could
decide it. No necessary-test failure is used to change that convention.

## SA1. Shared exact intervals: classical ingredient

Suppose the base slice is feasible. For adjacent v,r let C_{v->r} be the
exact possible values of v on its side after deleting edge vr, including
v's bound. Let M_{r->v} be the possible boundary values of v on the r side
(v's bound is not imposed there). All factors here include clipping (3).
Then

```
C_{v->r} = I_v intersect intersection_{s != r, s~v} M_{s->v},
J_{ru} = a_ru C_{u->r} = [b_ru,d_ru],
M_{r->v} = (R_r - sum_{u != v, u~r} J_{ru}) / a_rv,
P_v = I_v intersect intersection_{r~v} M_{r->v}.          (4)
```

For intervals A-B means [Alo-Bhi,Ahi-Blo]; negative multiplication or
division reverses endpoints. P_v is the exact full projection of F.
All numerical directed intervals are finite. Empty input messages are
handled as emptiness, never as endpoints to subtract.

*Proof.* In a tree, deleting vr separates its sides. Conditional on v,
the other factor branches at v are independent, proving intersection.
At r, different variable-side branches are disjoint. Their signed
contributions independently fill their entire intervals, whose sum is
exactly the endpoint sum interval. A boundary value extends precisely
when its contribution plus that interval intersects R_r, proving (4).
Induction over the directed subtrees proves exactness and attainment.
Merging all branches at v proves P_v, and other components can be filled
because base feasibility was assumed. QED.

Root each nonconstant component at a variable. A postorder pass computes
messages toward the root and its final intersection. A nonempty root
interval is necessary and sufficient for that component's feasibility
by the same induction. Check isolated factors separately. On failure
stop before computing reverse messages. Otherwise a preorder pass computes
the remaining messages and P_v. This establishes base feasibility without
assuming a supplied primal, and can also construct one as in SA4.

At a factor, form total sums of all incoming signed lower and upper
endpoints. Each outgoing message excludes its own contribution by two
subtractions. At a variable, prefix/suffix maxima of lower endpoints and
minima of upper endpoints give each leave-one-out intersection in O(1).
Anchor each result with I_v; the empty intersection can use an absent-entry
sentinel, without numerical infinities. Top-two extrema must count ties
if used instead. A postorder partial scan and preorder full scan cost
O(degree) per node. Consequently all messages, projections and one base
primal require O(H) arithmetic/index work and storage, with H defined in
SA3. No high-degree row or variable incurs squared-degree work.

The proof is the familiar two-pass exact tree-consistency argument.
R3/FCERT0 already contain its feasibility/reconstruction specialization.

## SA2. Exact node and partial-star action tests

**Candidate theorem.** Under SA0 and a feasible base, a star-local group
in one component extends to a feasible vector exactly under these tests:

* Node group {v}: g_v belongs to P_v.
* Multi-node group T at factor r: g_v belongs to C_{v->r} for every v in T,
  and the following [Lnew,Unew] intersects R_r:

```
L_r = sum_{u~r} b_ru,       U_r = sum_{u~r} d_ru,
t = sum_{v in T} a_rv*g_v,
Lnew = L_r - sum_{v in T} b_rv + t,
Unew = U_r - sum_{v in T} d_rv + t.                      (5)
```

An eligible action passes if and only if all its groups pass. Empty group
lists pass. A singleton could also use the row test when a row exists;
the node convention avoids making such a choice or rejecting isolates.

*Proof.* Node exactness is SA1. For a row star, necessity follows by
restricting any feasible vector to the disjoint variable-side branches.
The forced branches must attain g_v in their cavities. Free branches can
contribute exactly the intervals J_ru. Replacing forced contributions
by singletons therefore gives exactly (5). Row feasibility is precisely
intersection with R_r. Conversely choose a row sum in that intersection,
allocate its remaining contribution among the free intervals, and extend
every branch using SA1. Removing r separates **all** its neighbors in a
forest, including those not forced. Thus the extensions combine. Other
components keep a base solution. Groups in distinct components impose
independent restrictions, so their conjunction is exact. QED.

Testing g_v against its full P_v for every v is necessary but does not
replace a joint test. No claim says every original-coordinate action in
an arbitrary labeled forest has star-local support.

**Native NS specialization (same reviewed core, counted once).** In the direct native
P-form, each product w_ek=p_lk*f_e has labels {p_lk,f_e}. After fixing x,
attribute k has its own quality row--product graph, a subdivision of the
physical pool--terminal forest. Missing rows only delete nodes/edges.
A flow f_e forces one product in each independent attribute graph, so
each nonempty component group is a node. A concentration p_lk forces
neighbors of its pool quality factor, all in one component, so it is a
row star (or singleton/empty). Source intakes, bypasses and affine-only
coordinates have no targets. Thus every native singleton is eligible.
All a_rv=1; for the full concentration star (5) becomes the graph-target
sum singleton, which must equal its pool mass M_lk. The node test is the
native flow rule. Standard affine physical-flow economics makes the
objective constant. Therefore SA0--SA5 give NS's all-singleton flags,
linear total cost and lazy output contract directly. This argument does
not subsume NB's stronger bounded-circulation treatment of cycles or
its separate whole-block convex-hull checks.

## SA3. Automatic recognition and total input cost

Let n be the number of original labels to report, V the number of repair
nodes, m the number of factors, E the number of normalized nonzeros, and
D=sum_e |lambda(e)|<=2p. Let H count one plus all raw listed variables,
labels, bounds, rows, objective entries, direct-product definitions and
coefficient entries, including explicit zeros and repetitions, original
x terms, unary restrictions, and xbar. Include actual evaluation incidences
if the input is expanded from a compressed source. Thus V+m+E+p<=O(H).
Keeping n and D in formulas makes output and label access explicit; the
complete convention already counts them in H. Source circuits of arbitrary
complexity and compressed implicit row families are outside this input.

**Candidate total bound.** On indexed data, preprocessing, forest
recognition, SA1, exhaustive eligible-shape recognition, all SA2 flags,
and lazy handles take O(H+n+D) rational operations/comparisons and graph
operations, and O(H+n+D) rational/index storage. This counts each raw
entry before cancellation; it is not a bound in a tiny normalized slice.

*Preprocessing proof.* Dense-index row accumulators with a touched-index
list combine repeated coefficients in linear total work: initialize once,
reset only the entries touched in each row, and delete only final zeros.
An index accumulator is scratch, not a dense row-by-variable matrix.
Evaluate affine original terms directly and (1) with constant work per
product. Check every raw bound/row/objective item. Graph traversal recognizes
cycles and computes component IDs in O(V+m+E). All these costs are O(H).
Arbitrary external names require charged indexing first; the theorem does
not assert deterministic linear comparison-sorting of arbitrary strings.

*Grouping proof.* Make one record (label,component,variable) per distinct
label occurrence. Stable counting-sort first on component then on label,
or use the reverse order and scan the corresponding lexicographic runs.
Both key ranges have size O(n+V+m); two passes cost O(H+n+D) work/space
with no dense label-by-component array. Every run is one nonempty group.
Absent labels still receive an output entry.

*Recognition proof.* For a multi-node run choose its first two distinct
variables v1,v2. Mark all factor neighbors of v1 using a group timestamp
and retain the edge index with each mark. Scan v2's adjacency to find the
common row, if any. There is at most one by the four-cycle argument.
If none exists, the group is outside class. Otherwise scan each remaining
member's adjacency for that row; failure means outside class. The scans
also recover each selected coefficient, cavity and edge index. Each
variable is in at most two groups over the entire batch because its
product carries at most two distinct labels; recourse is never scanned
for recognition. Each role scans its adjacency at most once per group.
Hence the total scan length is at most 2 sum_product degree(v)<=2E.
Timestamp updates and group bookkeeping cost O(D+m). This argument covers
failed groups too; stopping early cannot increase cost. Singleton groups
use P_v and need no adjacency scan. No factor's whole neighbor list is
rescanned per group. Cached L_r,U_r make (5) cost O(|T|), not degree(r).

The bounded label multiplicity is essential to this proof. For arbitrary
externally supplied action sets the honest bound includes the sum of
their scanned target degrees; D alone would not suffice. Preassigned owner
factors are an easier verified interface, but are unnecessary here.

## SA4. Lazy witnesses and an implicit batch certificate

A handle for a passing action stores its group types, forced targets and
owner rows/node roots, with references to one immutable input, messages,
and optional base primal. All handles together use O(n+D) extra words and
rationals; graph targets can be shared once per product. They represent
different witnesses and make no claim that those witnesses coincide.

For one requested action, root each affected component at its node or
owner row. For a node root choose its required g_v in P_v. For a row root
fix T to g, choose s in R_r intersect [Lnew,Unew], and allocate the free
contributions to sum s-t. For any descending row with assigned parent
value z_v, choose its child sum in

```
(R_r-a_rv*z_v) intersect
[sum_child b_ru, sum_child d_ru].                       (6)
```

Start child contributions at their lowers and add the remaining amount
up to each capacity in turn. Divide each assigned contribution by its
signed nonzero coefficient to obtain a child variable value in its cavity,
and descend. Empty child lists have sum zero. At an assigned variable,
membership in its cavity proves compatibility with every descendant row.
The same construction at a free variable root produces a baseline.
Every incidence is visited constantly often, so reconstruction and exact
row/forced-target replay of **one full vector** cost O(H+n+D), or O(H)
on the complete input convention. Unaffected components reuse baseline
values; copying/outputting them is still charged. Patches can charge only
actual affected-component work plus setup, but arbitrary entry queries
are not promised to be fast.

Explicitly materializing all successful vectors costs at least
Omega(V times number_of_successful_actions) scalar output. Repeating the
original projection would add its own output; a shared xbar avoids this.
The linear theorem returns handles, not those vectors.

**Candidate implicit certificate contract.** The finite directed message
endpoints, full projections, per-row totals, grouped shape records and
PASS/FAIL flags are a jointly verifiable certificate of the *individual*
decisions in O(H+n+D) rational/index operations. A checker reads the raw
input, reproduces normalization and clipping, recognizes the forest,
checks nonempty directed intervals, checks every equation (4) using the
linear leave-one-out aggregates, then checks totals, complete grouping,
targets, shapes and (5). It may reconstruct/check one baseline in O(H).
For base failure a baseline-positive certificate is inapplicable; the
checker can run the SA1 postorder decision directly in O(H).

Why simultaneous local equations cannot self-support a false certificate:
their dependency graph has one vertex per oriented incidence and an edge
for each nonbacktracking predecessor. A directed dependency cycle would
be a closed nonbacktracking walk in G, impossible in a forest. Thus the
recurrences have an acyclic evaluation order and unique finite values.
Induction in that order identifies the checked endpoints with exact
subtree projections. SA2 then proves every checked decision. Topological
dependencies need not be explicitly expanded: the recognized forest and
two passes suffice. Intermediate prefix/suffix work is linear even when
the conceptual dependency DAG has quadratically many pairs at a hub.

This certificate can verify existence of many different full vectors
without listing them. It is **not** a certificate for their joint union.
There is no original-row dual/Farkas output claim or general fast witness
coordinate-query data structure in this result.

## SA5. T5 meaning and constant-objective ceiling

For a selected singleton i let C_i fix x_i to xbar_i and leave the other
original bounds at B. This is the smallest comparison box C subset B
containing xbar and unchanged outside i. Touched four-plane products,
including squares, have exactly their graph targets at xbar on C_i;
untouched fibers and all other constraints remain unchanged. Therefore
the action slice is exactly the fiber of R(C_i) at xbar. Lifted nesting
shows that a lift feasible there is feasible on every comparison box,
and necessity follows by taking C=C_i. This is T5's smallest-box argument,
derived directly here without requiring any sibling's review status.

Consequently SA2 is sound and complete for this common-witness class on
eligible actions. Its optimal objective is vbar when feasible and
+infinity otherwise. Let Lcert<=L(B) certify a lower bound on the **same**
current cutoff relaxation. Acquisition and exact validation of xbar,
Lcert, a primal proposal and any optimality proof are charged separately.
Then every relaxation-sound future sequence restricted to that one label,
with fixed rows/objective/unselected bounds/cutoff, satisfies

```
L(B) <= L(C_t) <= vbar,
0 <= L(C_t)-L(B) <= vbar-Lcert.                         (7)
```

Indeed its cutoff-feasible witness ensures each bound update retains xbar;
the common-lift property makes the same witness feasible after rebuilding.
Induction proves persistence and minimization gives (7). A matching current
primal/lower pair vbar=Lcert gives zero objective improvement. A positive
gap must actually meet the requested tolerance to justify a tolerance
screen. No general gain, pruning or solve-time conclusion follows.

Integer rounding additionally requires xbar integral on every selected
rounded coordinate; enforced integrality in support routines requires an
appropriate witness for that operator. FAIL rules out this fixed-input
common-witness class, not profitable OBBT, another projection's witness,
or feasibility of the actual trajectory. New cuts, stronger hulls,
changed rows, nonconstant repair objectives, changed recourse bounds,
mixed future coordinates and a cutoff below vbar are not covered.

Passing all singleton flags does **not** authorize stopping a whole OBBT
round. Given one chosen set S, impose the union of its graph targets and
run one additional O(H) forest feasibility/reconstruction check (and
the same constant/cutoff checks). If it passes, T5's identical proof
gives (7) for future sequences restricted to that joint S. Shape eligibility
is unnecessary for this one joint rerun. No optimal batch selection
algorithm or linear simultaneous decision procedure for every subset
is claimed.

## SA6. Rational encodings and a small component extension

Let Lraw count binary encodings of **all** raw data, xbar, bounds,
objective, cutoff, labels and any certificates supplied for checking.
Normalized slice length cannot replace Lraw or H. Direct-product and
explicit affine evaluation have polynomial bit size. Let Leval include
all evaluated rational bounds, finite ranges, coefficients, targets,
objective data and explicitly stored source/provenance coefficients.
Then Leval is polynomial in H+Lraw for the explicit model in SA0.

The rational-operation bound is not a linear bit-time bound. Here is a
deliberately loose polynomial bound. Let Q be the product of denominators
of all evaluated primitive rationals and the absolute nonzero numerators
of all evaluated a_rv (ignore unit factors). Its **binary length** is
O(Leval). After preprocessing, arithmetic multiplies/divides derived
values only by primitive coefficients; all other operations are addition,
subtraction, selection and comparison. Targets times coefficients are
primitive products for this purpose. In T=O(H+n+D) steps, every denominator
divides Q^(T+1): one such multiplication/division increases the exponent
by at most one, while addition preserves the larger lattice. Magnitudes
grow by at most a factor 2 or 2^O(Leval) per step. Numerator/denominator
binary lengths are thus O((T+1)(Leval+1)); exact gcd reduction and rational
comparison give polynomial bit time and storage. The same bound applies
to one reconstruction, or separately to each later reconstruction from
the immutable data. It does not assume a small common numerical denominator.
An externally supplied malicious or oversized message certificate must
have its own actual encoding length counted when read and checked.

Indexes need O(log(2+H+n+D)) bits per word. Certificate storage in scalar
counts is O(H+n+D); encoded storage includes those indexes and the actual
endpoint bit lengths. At least Omega(Lraw) bit work is needed just to
read the raw data. Repetitions such as M*z+(1-M)*z cannot be charged to
the much smaller normalized coefficient 1. No strongly polynomial or
wall-time bound is asserted.

Optional component extension, derived directly: permit cyclic components
and supply one immutable baseline primal there. Verify every raw row,
bound and cutoff, including those components, once. A failed proposed
baseline is an invalid proposal, not proof of cyclic infeasibility.
Apply the following policy separately to each queried label: an action
touching a cyclic component is UNCLASSIFIED; every other action retains
the checked cyclic baseline and uses SA1--SA5 only in forest components.
No constraint crosses connected components. This per-action exclusion
policy makes explicit what counts as an untouched cached component.
All input/verification cost remains O(H+n+D), including the cycles.
This is ordinary component caching, not an independent novelty claim.
The main author checker focuses on the all-forest case; the optional
component product proof is covered by both full independent reviews.

## SA-X1--SA-X5. Boundaries and useful stress cases

**SA-X1: noncomposition.** Four unit-box inputs are all 1/2. Products
w1=x1*x2 and w2=x3*x4 have fibers [0,1/2], graph targets 1/4, and one
equality w1+w2=3/4. Baseline w1=w2=3/8 is feasible. Selecting x1 alone
allows (1/4,1/2); selecting x3 alone allows (1/2,1/4). Both pass. Their
union forces (1/4,1/4), whose sum is 1/2 rather than 3/4. The two single
targets are in full projections [1/4,1/2]. With objective zero and U=1,
this proves witness noncomposition only: actual objective gain is zero.
No positive benefit or OBBT trajectory infeasibility is claimed. This is
the abstract version of NS5, not a second distinct contribution.

**SA-X2: signed proper-subset star with recourse.** Let z1,z2 in [0,1/2]
have targets 1/4, and let unlabelled y in [-1,1]. One ranged factor is
-2*z1+3*z2-4*y in [1,2]. Assign one action label to both products (for
example products x1*x2 and x1*x3 at unit-box half inputs). Cavities are
the bounds. Old contribution range is [-5,11/2]. Replacing the two
products gives [1/4-4,1/4+4]=[-15/4,17/4], which intersects [1,2].
For example y=-3/16 gives row value 1. With y instead fixed to -1/8,
the same two targets give 3/4, outside [1,2]. The row test rejects,
although the base is feasible at (z1,z2,y)=(0,1/2,-1/8), of row value 2.

**SA-X3: outside star can still be feasible.** z1,z2,z3 in [0,1/2]
with rows z1-z2=0 and z2-z3=0 form a path. One label on z1,z3 gives
targets 1/4 at both. There is no common factor, so the action is
UNCLASSIFIED, although the joint vector (1/4,1/4,1/4) is feasible.
These targets can be x1*x2 and x1*x3 at half inputs; z2 can be unlabelled
recourse. This is a sufficient class, not all labeled forests.

**SA-X4: hub costs and degenerate input.** A single row may contain
arbitrarily many products or recourse nodes, and a product may touch
arbitrarily many distinct rows in a forest. Totals and variable
leave-one-out extrema, together with the bounded-label scan proof, give
linear work in both cases. Empty n,p,V,m, absent labels, isolated nodes,
zero-width intervals, repeated square labels, all-zero/canceling rows,
and degree-zero true/false ranges use the same checks. Distinct repeated
rows sharing two neighbors correctly create a cycle; explicit zeros
and repeated entries within a row must be normalized before recognition.

**SA-X5: why cost is a real boundary.** With nonzero repair cost, feasibility
intervals alone do not tell whether a feasible star reaches the cutoff
or its best objective. Changing the cost can change that answer without
changing any interval message. One isolated free z in [0,1] with minimum
cost z has value 0; minimum cost 2-z has value 1, and cutoff 1/2 separates
them despite identical feasibility data. Cost-aware messages or another
exact optimization method would be required. This does not prove a
lower bound or rule out a future fast batching theorem. General
nonconstant-cost all-forest batching is not solved by this note.

## Value and novelty disposition

The increment over doing n independent R3/FCERT0/T5 slice solves is a
complete O(H+n+D) batch decision/implicit-output contract with automatic
recognition of direct-product action supports, allowing signed partial
stars and recourse. It is potentially useful when a checked xbar and
valid lower bound are already available and eligible supports are common.
It has no demonstrated advantage over a shared classical propagation
implementation supplied with the same query shapes. Acquisition, exact
rational arithmetic, stronger model rows and existing primal filters can
erase any practical advantage. Forest structure can be destroyed by
otherwise useful extra constraints. Passing already-exact products may
yield only trivial flags. Useful passing frequencies and fair solver
comparisons are unmeasured.

This is supporting theory unless the parent identifies a concrete
practical gap it closes. Treat native NS1/NS2/NS4 as corollaries of this
same core, subject to reconciling frozen versions and both review pairs.
No shared lemma, noncomposition example or complexity result should be
counted twice. See LOCAL-AUDIT.md and VERIFICATION.md for source and
finite-evidence boundaries.
