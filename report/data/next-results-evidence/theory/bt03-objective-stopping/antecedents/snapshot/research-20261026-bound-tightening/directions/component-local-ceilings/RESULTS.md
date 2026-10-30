# Component-local fixed-input OBBT ceilings

2026-10-26. **Through two independent full mathematical reviews of the
complete CL package**, with scope and version reconciliation recorded in
../../reviews/ACCEPTED.md. All sources are local. Ordinary
separability, component caching, interval arithmetic, LP duality and the
existing T5 persistence argument are antecedents. No solver implementation,
publication priority or runtime improvement is claimed.

The candidate improvement is to optimize only components touched by an action.
Unchanged components can keep their validated native primal values, even
when those components are cyclic. A single native primal/dual gap bounds
the loss relative to the best full fixed-input witness, uniformly over all
actions. With an optimal current point and exact local solves, this local
construction computes T5's full optimum. Near-linear graph recognition can
also ignore all unchanged cycles, using a cycle-rank subtraction identity.

## Model and charged native information

Use objective-benefit T1/T5's direct-product McCormick family on a finite
rational original input box B, finite continuous linear recourse bounds,
fixed affine rows and objective v, and one fixed objective cutoff U.
The four product planes can include square aliases and natural range bounds.
No recursive product DAG, new rows, changing recourse bounds or unmodeled
nonlinear factors are included. Let R(B) be the lifted relaxation before the
cutoff and L(B) its minimum with v<=U. Supply and validate one full rational
current cutoff-feasible point zbar=(xbar,wbar,ybar), of value Vbar, and a
certified bound Lcert<=L(B). Set gamma=Vbar-Lcert. Acquiring and validating
these is charged; numerical primal feasibility is not assumed from a solver
status string. An optimum primal or exact equality Vbar=Lcert is not needed.

At fixed x=xbar, every product has its old compact fiber interval and every
x-only row is a constant test. Normalize coefficients and form the bipartite
incidence graph of the remaining affine side rows and product/recourse
variables. Exclude the objective cutoff from this graph. Each equality is
one factor. Include isolated variables. Distinct duplicate rows remain
distinct factors. True constant rows may be separate zero-cost components;
false constants contradict the supplied primal and are rejected initially.
We do not silently perform additional elimination or propagation.

Let C be this graph's components. The uncut fixed-input feasible set is
exactly a product of compact polytopes F_c. The objective is
`v0+sum_c f_c(z_c)` with affine f_c (constants placed in v0). Write

```
b_c=f_c(zbar_c),    m_c=min_{F_c} f_c,
Vbar=v0+sum_c b_c.
```

F_c is nonempty because zbar was checked. No component minima m_c have to
be computed in order to use the method. Product e has the distinct original
factor labels lambda(e), at most two; a square has one distinct label.
Recourse nodes are unlabelled.

For any selected original coordinate set S, let I(S) contain the products
whose labels intersect S, and J(S) the components containing those products.
In each affected component impose `w_e=xbar_i*xbar_j` for its touched
products, producing F_c^S subset F_c. Untouched products retain their old
fibers. Check every imposed graph value against its declared fixed bounds;
the reduced row system and its constant rows must also be checked. Let
`t_c(S)=min_{F_c^S} f_c`, or +infinity if it is empty. These are local T5
subproblems. They can be solved by a forest oracle if deleting the forced
product columns leaves a forest, regardless of all unaffected components.

## CL1: exact local decomposition and the native-gap quality bound

**Theorem CL1.** If some affected F_c^S is empty, T5's full slice at xbar is
empty. Otherwise its finite uncut optimal value is

```
Vbest(S)=v0+sum_{c in J(S)} t_c(S)+sum_{c outside J(S)} m_c.       (1)
```

Suppose that for every affected c a supplied local feasible vector has
value u_c and a valid lower certificate ell_c<=t_c(S). Define

```
W(S)=Vbar+sum_{c in J(S)} (u_c-b_c),
delta(S)=sum_{c in J(S)} (u_c-ell_c).
```

Then the local vectors plus the unchanged native components give a full
T5 common witness, before its cutoff check, and

```
0 <= W(S)-Vbest(S) <= gamma+delta(S).                          (2)
```

Proof. After conditioning on xbar there are no cross-component side rows.
Forcing touched columns only restricts the components in J(S); hence the
full slice is the product of F_c^S there and F_c elsewhere. Compactness
and additive minimization prove (1), including emptiness. Concatenate the
local feasible vectors with zbar_c outside J(S) to get a feasible full
slice point of value W(S).

Let M0=v0+sum m_c be the uncut fixed-input optimum. The supplied current
cutoff witness implies that the uncut current LP minimum is at most U,
so it equals L(B). Fixing its input to xbar can only raise that minimum:
`M0>=L(B)>=Lcert`. Consequently

```
sum_c (b_c-m_c)=Vbar-M0 <= gamma,
each b_c-m_c >= 0.
```

Every local bracket gives `0<=u_c-t_c(S)<=u_c-ell_c`. Subtract (1) from
W(S) and sum these inequalities and the untouched native gaps. This gives
(2). No component lower bound for an unchanged cyclic component is needed.
QED.

For exact local optima take u_c=ell_c=t_c, giving delta=0. If the supplied
global primal/dual pair matches, gamma=0 and local optimization returns
**the complete T5 optimum**, not merely a restricted upper bound. More
generally the native gap gamma controls the possible overestimate for
every selected set. The identity does not assert that an inexact supplied
lower certificate is optimal or that a cheap local producer exists.

## CL2: cutoff decisions, persistence and safe composition

If W(S)<=U, the assembled vector is a cutoff witness. T5's existing
retention induction applies to every relaxation-sound future sequence changing only
input bounds in S, with all other data fixed. Thus

```
L(B)<=L(C)<=W(S),
0<=L(C)-L(B)<=W(S)-Lcert,    U-L(C)>=U-W(S).
```

The output-quality bracket for the best witness is
`W(S)-gamma-delta(S)<=Vbest(S)<=W(S)`. If its lower end is strictly above
U, no T5 common cutoff witness at xbar exists. If W(S)>U but the lower end
is at most U, cutoff existence remains unresolved; this does not authorize
discarding a valid original point or claiming the actual OBBT path is
infeasible. Certified slice infeasibility has the same limited interpretation;
an unverified numerical status is not such a certificate.

For selected integer rounding, xbar_S must be integral; any other integrality
enforced by the support routine needs its own witness. Unrestricted future
coordinates, changing rows/cutoff, new cuts and branching are outside this
certificate. To exclude pruning at L>=U-tau require W(S)<U-tau.

**Disjoint-component composition.** Suppose precomputed actions S_1,...,S_q
use the same immutable data and xbar, and their J(S_j) are pairwise disjoint.
Their local patches combine into a witness for the union S, with

```
W(S)=Vbar+sum_j (W(S_j)-Vbar),
0<=W(S)-Vbest(S)<=gamma+sum_j delta(S_j).                     (3)
```

Proof. A component changed by one action contains no product touched by any
other, so its imposed graph equations are exactly those already validated.
No side row crosses components. Apply CL1 to their union; each native gap
is counted once, so gamma is not multiplied by q. Check the **combined**
cutoff before claiming persistence. Overlapping component supports need a
joint repair and are not licensed by (3). This preserves the earlier C1
counterexample to composing arbitrary singleton ceilings. No efficient
optimal choice of a disjoint batch is claimed.

## CL3: all singleton local-forest flags without rescanning each component

Let G be the base fixed-input graph. Compute its components once, with
cycle ranks beta_c, and beta0=sum beta_c. For queried original label i,
let G_i delete the edges incident to products labelled i, retaining those
vertices as isolated. Let beta_i be its total cycle rank. Let J_i=J({i}).
Then

```
rho_i = beta_i-beta0+sum_{c in J_i} beta_c                    (4)
```

is nonnegative and is **exactly** the sum of the residual cycle ranks
inside the affected base components. Thus every affected residual is a
forest if and only if rho_i=0. Unaffected cycles do not reject this flag.

Proof. Deletion does not merge different base components. In an untouched
component no edge is deleted and its rank stays beta_c. Therefore
`beta_i=sum_{c in J_i} beta_c(i)+sum_{c outside J_i} beta_c`.
Subtract beta0 and add the affected base ranks to get (4). Each summand
beta_c(i) is nonnegative, proving the criterion. Isolated deleted vertices
raise the vertex and component counts equally and do not alter any rank.

For completeness, all beta_i can be obtained by the classical offline
algorithm specialized in action-induced-forests AF1. Order d distinct query
labels. Every incidence edge belongs to a product with at most two query
labels, or an unlabelled recourse variable. It is active on at most three
index intervals. Store each interval in O(log(2+d)) canonical segment-tree
nodes. Traverse with rollback DSU, union by size and no path compression.
Increment a counter on every edge whose endpoints already share a root;
save and undo each insertion. At each leaf all and only its active edges
appear once. The counter equals E-V+kappa, the cycle rank. Root depth is
O(log(2+H)); rollback insertion/undo and all placements cost
`O((H+d)log(2+d)log(2+H))` word operations and
`O(H+d+E log(2+d))` words, including output, on the normalized graph.
Initial ungrouped row entries additionally need their charged grouping;
sorting costs O(H log(2+H)) comparisons and is covered by this bound.
The d=0 case returns empty arrays without traversal. This is old offline
connectivity, not a new graph algorithm; the local-rank subtraction is the
contract used here.

Construct J_i by mapping each product to its base component and at most
two queried labels, deduplicating component-label pairs. A mark array per
label and stage, or grouping these O(p) pairs, takes O(H+d) indexed work
or O(H log(2+H)) comparison work. Total distinct pairs is at most 2p,
and all sums in (4) take linear work in that list. Rank/index counters have
O(log(2+H+d)) bits. This recognition is purely structural: forcing graph
values can still make an eligible component numerically infeasible. The
criterion is complete for the chosen literal pattern, not for every possible
propagation, elimination, reformulation or cheap repair method.

## CL4: local work, immutable patches and bit costs

Let H include original-coordinate data, products/recourse bounds, fixed
rows including constants and raw listed coefficients before zero removal;
let H_c count the side-component data, with sum H_c=O(H). Charge initial
RHS/fiber evaluation, graph normalization, full primal validation and Vbar,
b_c construction once, O(H) rational operations on indexed grouped input.
Native-point production and production/validation of the lower certificate
Lcert are additional; full native primal validation is already included
above. H_c measures the cached conditioned data: evaluating the original
x-coefficients at xbar was paid once and its exact RHS substitutions are
reused, rather than rereading those coefficients per query.
Freeze this evaluated instance,
the baseline point, component data and objective; a version change invalidates
the cache until revalidated.

For query i, visit I({i}) and J_i by the supplied indexes. Build and validate
only its affected local systems and returned patches, including all rows,
bounds, fixed graph equalities, objective shifts and constants in them.
Untouched components were already checked and use exactly their stored
values and data. Thus full-witness verification can reuse that proof; it
need not read the immutable unaffected rows again. With h_i=sum_{c in J_i}H_c
and local producer costs T_ci, a value plus sparse patch costs

```
O(1+|I({i})|+h_i) + sum_{c in J_i} T_ci                       (5)
```

rational/graph operations after preprocessing, with actual local lower-
certificate production/checking added. Each exact forest solve can use FC's
explicit-list bound, or **conditionally** the separately reviewed FM bound
`O(H_c log^2(2+H_c))`, with constant rows/substitution/output charged in h_i.
No forest solve is claimed for a cyclic affected residual. Another supplied
valid local repair is always allowed, with its actual cost.

For all singleton queries, the summed assembly/patch work is
`O(d+p+sum_c d_c H_c)`, where d_c is the number of distinct queried labels
occurring in that component. Include CL3's shared recognition cost and all
local producer/certificate costs. If every touched component has size at
most h, then `sum_c d_c H_c<=2ph`; one large shared component can still
make this quadratic. This is not an unqualified near-linear numeric theorem.

Store one immutable baseline plus each sparse patch; an original-coordinate
xbar vector can be shared. Materializing every full p+r-coordinate lift
costs Theta(d(p+r)) coordinate fields even for empty patches, and explicitly
repeating original xbar adds Theta(dn) fields. These costs cannot be hidden
by (5). Patches are individual
certificates; combine them only under CL2's rule or a new joint validation.

Finite rational substitution and objective sums have polynomial encoding
length in the full input/native-point/lower-certificate length. Each supplied
local point and bound has its own encoded size, also charged. Exact arithmetic
counts are not bit counts; all rational operations cost polynomial work in
the operand lengths. Under the FC bit theorem, or conditionally FM5, exact
local production and reconstruction have polynomial bit complexity in their
evaluated local inputs. This does not bound an indefinitely growing sequence
of new boxes in the initial model's bit length alone.

## CL-X1: many unchanged cycles and a uniformly small action ceiling

Take r independent copies of action-induced-forests AF4's N=5 simplex cycle:
unit input bounds, sum of five inputs one, five products on a chordless
cycle, adjacent lifted-product sums at most 1/4, objective minus the sum of
all products. Use global cutoff U=-r/4. Each original block has optimum
-1/4 by the classical clique/simplex argument and a feasible equal-edge
incumbent, so this is a valid incumbent cutoff. At xbar_j=1/5 and every
old product 1/8, the current LP has value Vbar=Lcert=-5r/8. Its fixed-input
side graph is r disjoint cycles, each of rank one.

A singleton coordinate touches one block and forces its two incident
products to 1/25. In that block the remaining three products form a path
with optimum free sum 9/20, attained at (1/5,1/20,1/5), so its slice value
is -53/100. Every unaffected cyclic block retains its original optimal
lift 1/8. Consequently

```
Vbest({i})=W({i})=-5r/8+19/200,
all-future improvement ceiling = 19/200,
(ceiling)/(U-L(B)) = 19/(75r).
```

For r>=2 the global residual is cyclic and the whole-graph AF1 flag rejects
every singleton; CL3's local rank is zero for all of them. Each local
numeric problem has constant size as r grows, so the all-singleton local
producer/patch work is linear in r for these exact fixed-size blocks, plus
shared graph recognition. An approach explicitly copying the full H-sized
system for each of d=5r queries already writes order r^2 fields. This is
an output/assembly comparison, not a lower bound against a component-aware
native LP method. Classical component decomposition can implement the same
sharing and must be credited as a strong baseline.

The N=5 local values and original optimum are proved again in the companion
audit/check record and independently checked on small LPs; the family is
not a solver benchmark. Global clique reasoning solves these original
blocks outright and is stronger than these relaxation-only ceilings.
The example establishes scope and the limited work contract, not priority
or practical advantage over strong global quadratic reasoning.

## CL-X2: the native-gap term cannot be removed

One untouched component has variable z in [0,1], objective z, no side rows,
and supplied value zbar=1. Take Lcert=0, cutoff U=2; other selected inputs
can be absent from every product. Then gamma=1, J is empty, W=1 and the
best fixed-input lift/recourse witness value is zero. Thus W-Vbest=gamma.
This is a continuous recourse component, not a changed original input.
For the local-gap term take unit-box inputs x,t, product w=x*t, recourse
z in [0,1], row w-z<=0 and objective z. At xbar=(0,0), wbar=zbar=0,
Lcert=0, U=1, the base component contains w and z (we did not eliminate
base singleton fibers). Selecting x forces w=0. A proposal z=epsilon,
0<=epsilon<=1, is feasible, its true local optimum and lower bound are
zero, and it incurs exactly delta=epsilon while gamma=0. Both terms in
(2) have a mathematical role;
no lower bound on every possible cache algorithm is claimed.
