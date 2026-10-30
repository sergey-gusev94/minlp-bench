# Cost-aware singleton star actions: a bounded-core result

2026-10-26. **CB0--CB7, X1--X4 and every supporting claim have completed
independent full mathematical review and parent version reconciliation.**
See `../../reviews/ACCEPTED.md` for exact coverage and agreed clarifications.
Author finite checking is additional evidence. Publication priority,
wall-time improvement and solver benefit are unestablished.

The strongest surviving contract is a parameterized algorithm for **all
eligible singleton original-coordinate action values**, with arbitrary
nonzero affine lift/recourse costs. It is near-linear in rational work
and total persistent allocation when each component's nonleaf core is a
path (including a single high-degree row). More generally its preprocessing
depends on the number of terminal vertices of that core. It does not
establish a near-linear algorithm on unrestricted affine factor forests.

The construction avoids a problematic all-directed rerooting claim.
A small number of rooted FM solves cover the needed nonleaf messages;
row queries select a resource-price threshold across stored slope lists
without forming their union. Only primitive leaf costs are subtracted.
Classical tree min-sum, consistency, continuous resource allocation and T5
are antecedents. The candidate increment is the restricted batch interface
and its complete accounting; see LOCAL-AUDIT.md.

## CB0. Exact model and input accounting

Use SA0 in `../star-local-actions/RESULTS.md`, with its explicit direct
product and aliased four-plane square convention, **replacing** its
constant objective by

    v(xbar,z) = cbar + sum_v c_v z_v.

All residual c_v are arbitrary rationals, including negative and zero.
For clarity the fixed-input slice is the bounded continuous LP

    F = {z: z_v in I_v=[l_v,u_v], sum_v a_rv z_v in R_r},       (1)

with one factor for each signed affine ranged row, and a forest incidence
graph. Products have fixed graph targets g_e=xbar_i*xbar_j; each product
has at most two distinct original labels. Bounded affine recourse has no
labels. A label i forces every product carrying i, partitioned by connected
component. A nonempty component group must be a singleton variable or a
subset of the neighbors of one row. Empty labels are eligible. Multiple
groups of one action are always in different components. Outside this
shape class return UNCLASSIFIED, rather than declaring the slice empty.
If the entire base slice is empty, every action has value +infinity.

Read every source entry. Aggregate repeated variable coefficients within
each row, discard zeros, and check constant rows. Evaluate all affine
original-input terms at xbar and the explicitly listed four McCormick
planes once. Intersect fixed unary restrictions and product bounds.
Check xbar's bounds and original-only constraints. Clip each row range
to the sum range of its initial variable intervals. This preserves the
full feasible set and makes finite ranges; an empty range fails. Never
split a ranged row into two factors. Cycles are unsupported, not proof
of infeasibility. All repair variables are continuous.

Fold every degree-one row into its variable interval, using R_r/a_rv
with the correct endpoint reversal. Remove these rows. This is exact:
a unary row is precisely that interval restriction and carries no cost.
Check empty intervals again. Every remaining row has degree at least two.
Use these tightened intervals throughout. Components below are components
of this reduced graph; removing unary rows does not disconnect variables.
Store raw rows for replay. No arbitrary elimination, row cancellation
across distinct factors, or weaker replacement formulation is permitted.

Let H be one plus the number of **all raw** indexed labels, original
coordinates, repair nodes, finite bounds, row ranges, affine entries,
objective entries, product definitions, unary restrictions and fixed-input
entries, before zero removal, coefficient cancellation, or substitution.
Include all expanded evaluation incidences of an explicit source. Let n
be the number of reported labels, D the total distinct product-label
incidences (D<=2p), and Lraw their complete binary encoding length,
including xbar, cutoff U and any supplied lower-bound certificates. Thus
n,D and the normalized size are O(H). The raw bound is not a bound in
the much smaller numerical slice. Arbitrary source arithmetic circuits
and implicit row families are outside this input contract.

Indexed data permit touched-index row accumulators, forest traversal and
two counting-sort grouping passes in O(H+n+D) work/storage. The SA3
recognizer is valid here: for two group variables mark/scan their row
neighbors, find the unique common row if one exists, then scan each
remaining member for it. A product occurs in at most two groups, so all
these scans, including failed groups, total at most 2E normalized
incidences. Singleton groups require no scan. The common row is unique
because two common rows and two variables would make a four-cycle.
External strings are not free integer indexes: if not indexed, add the
actual indexing work and encoded storage (for example comparison sorting
and string comparisons) before applying the bound. There is no dense
label-by-component or row-by-variable table.

Only affine unary costs are admitted. The raw initialized PL descriptions
contain at most one positive-length piece per repair variable and, below,
one per row slack. Call this P_raw; it is O(H). A singleton has zero
positive-length pieces but still requires a domain and a value record.
Canonical equal-slope coalescence may reduce P_raw. All later piece counts
are canonical counts; they cannot pay for reading raw input. No extension
to arbitrary supplied PL/PLQ lists is claimed by silently replacing their
raw length with a smaller canonical count.

## CB1. A root cover of the nonleaf core

For a nontrivial reduced component C let K_C be its induced subgraph on
vertices of degree at least two. Since every row has degree at least two,
K_C contains every row. A variable of degree at least two retains all
its neighbors in K_C, so it cannot be a leaf of K_C. Deleting leaves from
a tree leaves a connected tree or a singleton: the unique path between
two retained vertices has all internal degrees at least two. Thus K_C
is a tree; its terminal vertices are rows. Let q_C be its number of
leaves if it has at least two vertices, or 1 if it is a singleton row.
Choose these terminal rows as roots. An isolated variable needs no root
solve and is treated directly. Let h_C count its normalized variables,
rows and incidences plus one; sum_C h_C=O(H).

**Root-cover lemma.** A run rooted at each selected row yields both
directions of every message across a core edge, with no expansion of
its PL lists. All leaf-variable-to-row messages are primitive affine
costs on the leaf's tightened interval.

*Proof.* Removing a core edge partitions K_C into two subtrees, each
containing an original terminal vertex of K_C. To see this on one side,
follow edges away from the cut until a terminal vertex is reached; if
the cut endpoint itself terminates and that side is a singleton, it
was already terminal in K_C. Root on the opposite side of an oriented
edge. Its rooted elimination pass computes that orientation toward the
root. Do this for both sides. A leaf variable's side after its incident
edge is removed contains only itself, so its conditional value is its
own affine cost. There are no other types of edges. QED.

For ranged rows use an explicit slack s_r in [-U_r,-L_r], cost zero,
and equality sum a_rv z_v+s_r=0. This adds one bounded leaf variable
per row, preserves the forest and multiplies normalized size by at most
a constant. Root at the slack of the chosen root row. This is an ordinary
variable-rooted FM solve. The original core and q_C are measured **before**
adding slacks. Every required orientation across its edges is still
computed. FM's row-to-variable messages may impose that boundary variable's
finite interval; all claims about those messages are on that interval.

FM0--FM6 (`../fast-forest-messages/RESULTS.md`) provide each complete solve,
including attaining traceback, in O(h_C log^2(2+h_C)) arithmetic and
allocated persistent nodes. Retain its old roots and provenance, not
explicit lists. All q_C runs are charged in full, even for duplicate
messages, unused temporary nodes and discarded primal vectors. Retain
references for needed directions. Choose a terminal root on each side
of each core edge with two tree passes storing representative root IDs;
in that root's pass record the corresponding message. This selection
and its references use O(h_C) graph work/storage, besides the charged
root solves. One run also supplies the component minimum mu_C and a
baseline primal. Singleton-variable components are minimized directly.

Write

    A = H + sum_nontrivial_C q_C h_C log^2(2+h_C).             (2)

Complete preprocessing and all retained solve histories cost O(A).
There is no all-message small-to-large argument across overlapping
rerooted subtrees: the disjoint-weight FM proof is used **separately**
inside each run. This is why q_C appears explicitly.

## CB2. Selecting a convolution value without merging its lists

Let f_1,...,f_k be nonempty compact convex PL functions represented by
canonical persistent slope sequences. Include singleton domains. Let
a_j be their lower endpoints and b_j=f_j(a_j), and represent their
positive-length segments by (d,s) with d>0 and strictly increasing s.
All lists have at most O(H) pieces. For a requested total t put

    a=sum a_j, b=sum b_j, delta=t-a,
    C_<(s)=sum_lists sum_segments_with_slope<s d,
    J_<(s)=sum_lists sum_segments_with_slope<s d*slope.

Their convolution has domain [a,a+sum d]. At delta=0 return b; at full
capacity return b+sum d*slope. Otherwise let theta be the smallest slope
in the union for which cumulative capacity **at or below** theta reaches
delta. Its value is exactly

    b + J_<(theta) + theta*(delta-C_<(theta)).                (3)

Allocate every lower-price segment fully, every higher-price segment
zero, and distribute the remaining increment among tied-price capacities.
Within each list use its nondecreasing segment order. This constructs
an attaining resource value for every child.

*Proof.* Replacing the child increments by independent bounded segments
relaxes their ordering. In an optimal segment allocation, a used dearer
segment and an unfilled cheaper segment can exchange an increment to
reduce cost. The threshold allocation therefore minimizes this relaxation.
It respects each child's order, including a consistent order among ties,
so is feasible for the original functions and proves (3) and attainment.
Endpoints, negative prices and zero prices need no perturbation. QED.

**Search cost, proved rather than assumed.** For a slope s, each list's
capacity at/below s, capacity below s and associated moment are obtained
by an FM1 slope search and subtree length/integral metadata in O(log(2+H)).
Rank selects a candidate slope in the same cost. On each nonempty list,
binary search the first rank satisfying C_<= (s)>=delta, or return absent.
The predicate is monotone; the least of the returned candidates is theta,
since theta belongs to at least one list and no smaller union slope
passes. There are at most k log(2+H) iterations, each querying all k
lists. Thus work **and allocated query nodes**, if queries expose copies,
are O((1+k)^2 log^2(2+H)). Only O(k) search scalars are simultaneously
needed; counting all transient allocations obeys the displayed bound.
No rational-coordinate bisection or rational separation oracle is used.
Empty lists contribute domain/value offsets but no candidates.

To minimize the convolution over an interval J, intersect J with its
domain. Empty intersection means +infinity. Its first unrestricted
minimizer is t0=a+sum_negative_slopes d, by the same slope ordering.
Choose t=clamp(t0,J). The function is nonincreasing to t0 and
nondecreasing thereafter (possibly flat), so this t is optimal.
Evaluate it by (3). With k=0 the convolution is zero on {0}; explicitly
test 0 in J. This proves the range-minimum operation with the same cost.

## CB3. Primitive leaf aggregates and exact action values

At a row r, let B_r be its **core-variable** neighbors and L_r its
degree-one-variable neighbors. Set k_r=|B_r|. For any neighbor v denote
its directed conditional cost by F_{v->r}; it includes c_v z_v once
and every cost on that side, but no row-side costs. Define

    f_rv(t)=F_{v->r}(t/a_rv).

The signed argument change is FM0/FM1 and is charged. For leaf v,
f_rv is affine on the sorted contribution interval a_rv I_v. If its
lower endpoint is alpha_v, its base value is c_v alpha_v/a_rv,
its capacity is d_v=|a_rv|(u_v-l_v), and its slope is c_v/a_rv.
A zero capacity contributes its alpha/base but no segment.

Preprocess one aggregate leaf convolution per row: sum lower endpoints
and base values, and a persistent balanced search tree keyed by slope
storing total capacity and price-times-capacity. Equal slopes coalesce.
Sort/build or insert all leaf records in O(H log(2+H)) arithmetic/index
work and allocated nodes. For each action group T at r, start from this
**immutable full leaf aggregate**, subtract each forced leaf's lower
endpoint and base, and remove its one capacity from the tree. This is
O(|T intersect L_r| log(2+H)) work/new nodes. At a tied key subtract the
specified capacity, deleting the key exactly at zero. Capacities never
become negative because distinct leaves are deleted at most once within
this group. Keep all original records; each new group starts afresh.

This deletion is valid because convolution adds **complete** slope-capacity
measures and starting offsets, and these particular leaf measures were
never clipped or subjected to a row transform. No subtraction of a
clipped sum, prefix, transformed cavity or missing domain tail occurs.
Every product is forced in at most two groups across the batch, hence
all such deletions total O(D log(2+H)) work and allocation.

Given a forced group T at row r, reject if any g_v is outside the domain
of F_{v->r}. Otherwise put

    beta_T = sum_forced F_{v->r}(g_v),
    t_T = sum_forced a_rv*g_v,
    J_T = R_r - t_T.                                         (4)

The group's component minimum is

    V_C(T) = beta_T + min_{t in J_T}
        [ (infconv_{v in B_r\T} f_rv)
          infconv (free-leaf aggregate) ](t).                (5)

Use CB2 on at most k_r+1 lists, ignoring the leaf list if it has no
positive pieces while retaining its singleton offsets. Enumerate the
core neighbors directly; no deletion of a huge core message is attempted.

*Proof of (5).* Removing r separates all its variable-side branches.
Each forced branch has exactly its conditional minimum at g_v; each
free branch has its indicated cost as a function of contribution. Costs
on these disjoint branches cover every variable exactly once. The only
remaining restriction is that their contribution sum belong to R_r.
Convolution and the shifted range impose exactly that restriction.
Compactness and the attaining conditional messages combine attaining
branches, proving both inequalities in (5), including infeasibility. QED.

A singleton group at a core variable v instead has component value

    M_v(g_v) = c_v*g_v + sum_{r~v} M_{r->v}(g_v),              (6)

if every domain contains g_v, and +infinity otherwise. All incident
edges here are core edges, so CB1 supplies the row messages. Conditional
branch independence proves (6); the local cost appears just once. Cache
this value once per queried product, even if it has two labels. All
evaluations for these singleton groups cost O(H log(2+H)) since the sum
of degrees of the queried core products is at most E. A singleton leaf
uses (5) at its incident row, with T={v}; no outward PL message to that
leaf is constructed. An isolated variable returns c_v*g_v when g_v belongs
to its tightened interval, and +infinity otherwise.

Let mu=sum_C mu_C exclude cbar. For eligible action i with one group
T in each affected component, its exact full optimum is

    V_i = cbar + mu + sum_affected_C [V_C(T)-mu_C].             (7)

Only finite mu_C are subtracted: base feasibility is decided first.
If any group is infeasible set V_i=+infinity without infinity arithmetic.
An empty label has V_i=cbar+mu. Independence of components proves (7).
Return both the exact value and flag [V_i<=U]; distinguish a finite
value above cutoff from an empty slice. Original-input bounds or fixed
constant-row failure makes every slice empty. No native NS corollary
is counted as a new result.

## CB4. Complete batch bound and the path-core specialization

Let Q be the groups evaluated by the row formula, **including singleton
leaves**. Charge an owner row to each such group and put

    W_Q = sum_{T in Q} (1+k_owner(T))^2.

The algorithm returns all eligible action values, cutoff flags and lazy
attainer handles in rational arithmetic/graph work and total allocated
nodes/records bounded by

    O(A + (H+n+D+W_Q) log^2(2+H)).                            (8)

The same bound applies to retained storage, since all temporary allocations
are included. This is a scalar/index bound, not a bit or wall-time bound.
It includes raw normalization, original fixed-input evaluation, eligibility
recognition, all root-solve histories, base minima/primal output, transforms,
sorting leaf prices, per-group persistent deletions, every binary search,
scalar component replacement sums, flags, and implicit-output records.

*Proof.* CB0 and CB1 pay O(A). Cache signed contribution roots on each
core edge in O(H log(2+H)) extra allocation. All (4) evaluations visit
at most D forced incidences. Primitive deletion scans also total D.
CB2 charges the group at r by (1+k_r)^2 log^2(2+H); summing is W_Q,
without charging the sizes of its core messages. Equation (6) costs the
degree sum just proved. Grouping and (7) need O(n+D) scalar operations.
A handle stores group references, targets, a reference to its free leaf
root, value, chosen total and price if any. Free core neighbor lists
need not be copied into handles: retain the row adjacency and forced
group records and regenerate the list in O(k_r+|T|). This uses O(n+D)
handle records besides the charged persistent roots and their copies.
CB2 needs O(1+k_r) live scratch and its transient copies are already
charged in W_Q. These terms give (8). QED.

**Path-core corollary.** If every nontrivial K_C is a path or a singleton
row, then q_C<=2 and k_r<=2. Also |Q|<=D for nonempty groups. Consequently
(8) is

    O((H+n+D) log^2(2+H))                                   (9)

work and all allocations, including all values, flags and lazy handles.
It also returns all single-node min-marginal **values at one prescribed
target per repair node**, if those target records are included in H:
evaluate core nodes by (6), leaves by (5), and isolates by their bounded
affine cost, returning +infinity outside their tightened interval. With
one query per leaf, |Q|<=V, so the same bound holds. This is not the full
function output of every marginal.

An arbitrarily high-degree row with arbitrarily many product leaves is
included, as are arbitrarily long resource chains with leaf recourse.
The path is in the bipartite nonleaf core, not necessarily the primal
variable graph. Unary-row folding is part of recognition. For arbitrary
cores, k_r can be large and q_C can be linear. Bound (8) can then lose
all advantage over independent FM calls, or be worse. It is not a claimed
unrestricted near-linear theorem. A user can select independent solves
instead; that observation supplies no stronger asymptotic proof.

## CB5. Lazy attaining primals and actual output

For a requested finite action value, expand one attainer as follows.
At each affected component's root group use (6)'s fixed variable value,
or (5)'s fixed branch values and CB2's chosen free total. For each free
core function the threshold allocation specifies a contribution in its
domain. In the leaf aggregate assign each actual free leaf its full
capacity below the threshold, zero above, and distribute the remaining
tied-price amount in fixed leaf-index order. Include all lower offsets.
Undo each signed a_rv scaling. All of these choices attain (5).

Trace each assigned branch value through its stored **directed subtree**
provenance from CB1 using FM3. At a variable root pass the same value to
all its incident row branches and count its own affine cost once. At a
row root traverse the disjoint variable branches; its virtual range
slack equals minus the chosen full row sum. An assigned boundary value
is in that message's domain, so the FM3 conditional traceback proof
applies even when it is not the root message's minimizer. Each branch's
variable set and internal row set are disjoint from the others, because
the graph is a tree. Consequently at most O(h_C) expression records are
visited in the **selected** provenance trees per affected component,
although q_C complete histories remain retained. Unary slacks add only
O(h_C) records. Choose canonical tied allocations as above; no uniqueness
of an optimizer is required.

Keep the checked baseline on unaffected components. Replaying all bounds,
raw affine rows, graph targets and objective validates one expanded
primal in O(H+n+D) arithmetic. The total construction plus replay and
writing its V repair coordinates costs O(H log^2(2+H)+n+D). Do not scan
all retained q_C histories during reconstruction. The original input
projection xbar can be shared by reference; serializing it is additional
actual output. A finite value above U still has an optimizer, but is not
a cutoff-feasible witness. An infinite value has no attainer handle.

Expanding s full vectors costs O(s(H log^2(2+H)+n+D)) and emits sV
repair scalars, with an unavoidable Omega(sV) scalar-output cost. Retain
those vectors only if requested, charging their encoding. A patch-only
interface can avoid copying unaffected components, but no fast arbitrary
coordinate-access claim is made. Values/handles, not n full primals, are
the output in (8). No implicit certificate is asserted checkable in
linear work: checking every expanded primal is charged separately, and
optimality rests on the proved exact algorithm. Dual/Farkas extraction
and mapping to raw source rows are not batch output claims here.

## CB6. Polynomial bits, raw sources, and T5 meaning

Let Leval be the complete binary length after direct affine/four-plane
evaluation and raw normalization, including targets, slack bounds and
retained raw provenance. It is polynomial in H+Lraw: every evaluated item
is a sum of at most H products of a fixed number of raw rationals, and
row sums/clipping use at most H such items. Cancellation can make the
slice tiny; it cannot remove the charge for reading its sources. For
example M*z+(1-M)*z normalizes to z while raw bits grow with M.

Here is a conservative encoding bound tied to the specified operations.
Put N0=O(H log^2(2+H)),

    B0=O(H^2(Leval+log(2+H)+1)),
    Q0=O((N0+H+1)^2 B0).

FM5 bounds every rational and tag in any one rooted solve by Q0 bits.
The q_C solves do not compose their tags chronologically with one another;
they just retain distinct historical roots. One signed contribution
transform appends a tag using a primitive coefficient. Each root has
at most O(H) semantic pieces, with FM5's canonical coordinates/slopes
and metadata bounds; rank, slope and integral queries use its original
finite history with one added primitive transform. Thus the same bound
up to a fixed polynomial factor applies to all query operands, including
old copies exposed while searching.

The leaf aggregate stores sums of at most H primitive capacities or
price-capacity products. Its persistent updates remove those exact
primitive quantities. Every semantic subtree sum is still a sum over
a subset of the same leaves; no repeated squaring or subtraction of an
unboundedly growing derived expression occurs. Offsets obey the same
subset-sum bound. CB2/CB3 compute sums of at most O(H) queried endpoints,
capacities, moments or values and products of a fixed number of such
numbers and primitive coefficients. Binary searches select ranks; they
do not generate new numerical separation denominators. These statements
give, for example, the loose common bound

    Qbits=O((H+1)^4 (Q0+Leval+1))                             (10)

on batch intermediates and values: a sum of H Q0-bit fractions has
O(H(Q0+1)) bits and a fixed number of products/divisions multiplies
that bound only by a constant; the fourth power also covers nested
metadata evaluation and component sums. Reduce fractions after every
operation. No arbitrary arithmetic circuits or extra collinear message
partitions are part of this implementation.

Traceback starts at query totals and contributions bounded as above.
FM3 chooses endpoints/knots or reflected knots and applies primitive
affine maps; along a path of O(H) records a coordinate is a sum of
O(H) offsets times products of O(H) primitive factors. The FM5 argument
with the larger starting bound (10) gives O(H^2(Qbits+Leval+1)) bits
per expanded coordinate. Include this larger bound, say Qout, when
expanding witnesses. This is a polynomial bound, not a claim of optimal
bit complexity. With T equal to (8), elementary rational arithmetic
costing conservatively O(Qout^3) per operation gives polynomial bit
work O(T Qout^3) for the batch and O(T Qout) stored numeric bits as a
safe upper bound; add index bits O(T log(2+H)), raw input bits and any
actual later output. The algorithm first must read Omega(Lraw) bits.
Per requested witness add its construction operations and V*Qout bits
if the full vector is serialized. Arbitrarily oversized supplied
certificates are charged by actual encoding, not (10).

For eligible i, (7) equals T5's Vslice({i},xbar). Indeed, in the smallest
comparison box fixing x_i at xbar_i every touched direct product's four
planes collapse to g_e, including the explicitly aliased square; untouched
fibers and fixed rows remain unchanged. Lifted nesting then identifies
this slice with the common fixed-input witness class. Thus a common
cutoff witness exists exactly when V_i<=U. Given a separately acquired,
valid lower bound Lcert on the same current relaxation, its permitted
restricted future sequences satisfy

    0 <= L(C_t)-L(B) <= V_i-Lcert.

The witness retains xbar inductively under sound updates of this one
selected coordinate, fixed rows/objective/cutoff and unselected bounds.
Integer rounding additionally needs integrality of selected xbar.
Discovery/checking of Lcert, xbar or a stronger original feasible point
is not free. These are singleton certificates and do not combine into a
certificate for their union. New rows, different input proposals, recursive
product DAGs, stronger rebuilt nonlinear hulls, or a changed cutoff need
new checks. An empty slice rules out this witness class only; a finite
high ceiling establishes neither profitable OBBT nor absence of actual
improvement. It supplies no guarantee about useful dual information or
search time. The nonzero-cost theorem supplies a producer, not a new
persistence principle.

## CB7. Failed general routes and precise surviving scope

1. **Delete a clipped cost.** Values outside an intersection are lost.
   X1 below proves clipped subtraction cannot reconstruct a larger cavity
   domain. Retaining linear extensions and domain intersections separately
   can repair pointwise addition algebra, but does not prove cheap global
   all-message construction. This note makes no such deletion.
2. **Use bounded product labels to charge all cavity pieces.** X2 has
   quadratic total explicit message pieces even with a path core and
   constant label multiplicity. The label bound only pays for forced
   target scans and primitive leaf removals. CB1 sharing and CB2 selection
   are essential to (9).
3. **Reroot with one-root FM's immutable-weight doubling.** Opposite
   cavities overlap across rerooted computations. A large aggregate can
   be recomputed for many small branches; there is no single expression
   tree in which the same atom's weight doubles each time. Likewise a
   prefix/suffix plan that merges two long complementary functions for
   every child has no proved near-linear charge here. Neither this
   failure nor X2 is a lower bound against another persistent algorithm.
4. **Generalize path queries by merging the free core complement.** This
   can rescan long lists. CB2 retains an explicit dependence on k_r and
   CB1 on q_C. On a heavily branching core these terms are not polylogarithmic.
   Heavy/light complement constructions on arbitrary cores remain open
   in this package. No assumption is made about the active bulk-FM or
   forest-to-network authors' results, and their files were not edited.

### Exact examples (all 0/2)

**X1, lost tails.** f(x)=0 on [0,2], and h(x)=max(0,x-1) on [0,2].
Let g=0 on [0,1]. Both clipped sums f+g and h+g are the same zero
function on [0,1]; the domains of f and h are also identical. Subtracting
g from that stored sum and knowing only those domains cannot decide
whether the omitted operand has value 0 or 1 at x=2. Keeping the original
unclipped operand would resolve it, but that is additional retained data.

**X2, quadratic explicit messages on the favorable core.** For j=1,...,m,
let y_j in [0,1] have cost j*y_j, let z_0=0 and z_j in [0,m] have cost
zero, and impose z_(j-1)+y_j-z_j=0. The nonleaf core is a path.
The prefix conditional cost at z_j=t is the resource allocation of the
first j unit capacities with distinct slopes 1,...,j, so on [0,j]
it has exactly j pieces, by the exchange proof in CB2. For j<m this
is the variable-to-next-row message. Their explicit size is
sum_(j=1)^(m-1) j = m(m-1)/2 with O(m) raw data records. Raw coefficient
encodings also include the O(log m)-bit costs; no bit-linear claim follows.
This proves an obstruction to explicit lists only. Two complete FM runs
plus scalar/list searches still satisfy (9).

**X3, signed proper star and nonzero recourse.** w1,w2 in [0,1/2] have
graph targets 1/4, unlabelled y in [-1,1], row
-2*w1+3*w2-4*y in [1,2], objective 2*w1-w2+3*y.
For the label shared by w1,w2, its positive cost requires the smallest y:
at the upper row endpoint 2, y=(1/4-2)/4=-7/16. Thus the exact forced
value is 1/2-1/4-21/16=-17/16. A cutoff -1 accepts; -9/8 rejects this
finite slice. Choosing y=-3/16 merely proves feasibility at row value 1
and gives a strictly worse objective -5/16. These products can be x1*x2
and x1*x3 at unit-box half inputs. The checker tests both cutoffs.

**X4, noncomposition with genuine cost.** w1,w2 in [0,1/2], targets
1/4, row w1+w2=3/4, objective w1+2*w2. Selecting either product alone
is feasible, with values 5/4 and 1 respectively. Their union is empty.
The base minimum is 1 at (1/2,1/4). At cutoff 5/4 both singleton flags
pass but their union has no witness. No actual OBBT trajectory or solver
gain is asserted by this example.

The exact checker and its limitations are recorded in VERIFICATION.md.
