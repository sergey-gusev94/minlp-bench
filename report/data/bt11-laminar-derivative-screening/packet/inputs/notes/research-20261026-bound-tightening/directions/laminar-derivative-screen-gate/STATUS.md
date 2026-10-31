# Laminar derivative intervals: bounded proof/design gate

2026-10-29. **Every new LD0–LD12 statement, helper, boundary, source/status
interpretation, value, output, work/TOTAL/bit claim and WHOLE composition
below has 0/2 independent full mathematical reviews. The author supplies
ZERO votes.** This is one bounded proof/design gate, not an accepted
theorem, an author packet, an implementation or a review report.

**Disposition: a complete author-level design for the DISTINCT INEXACT
scalar contract below; promotion remains DEFERRED pending the parent's
decision and fresh independent reviews.** No gap is intentionally left in
that stated contract. A discovered gap must reopen its affected claims.
The earlier all-original EXACT value-plus-minimizing-policy engine remains
OPEN: its outside endpoint costs were not acquired. Its success criterion
is not changed here. This note returns a certified finite-budget VALUE
INTERVAL and, optionally, a three-way cutoff decision. It acquires neither
a conditional minimizing policy nor a conditional point.

No scientific or mathematical program, example, fixture, checker,
optimizer, basis/vertex/target search, native/model/source-record scan,
scientific import, external research, fetch, installation, old suite,
project-wide check or CI inspection ran. The exhausted scientific execution
budget was not reset by the date. Algorithms and existence arguments below
were analyzed in prose only. Text reads and a separate standard-library
byte/hash/line metadata pass are recorded at the end. Only this new file
is authored; no children, author/reviewer contacts or review reports.

## LD0. Complete immutable input and typed output — 0/2

The ENTIRE admitted continuous rational LP is a forest of explicitly
supplied rooted ROW trees. Every row v has bounded outgoing flow x_v,
bounded primitive terminals z_j attached to v, and exactly

    x_v = sum_(w child of v) x_w + sum_(j attached at v) z_j + b_v.    (1)

The component root flow x_r is fixed to its actual supplied h. Each
nonroot x_v occurs in its own and its parent's row; each literal terminal
occurs in its owner's row only. Retain every finite rational box I_v or
I_j, signed endpoint, singleton, original ID, raw RHS and cost. The full
objective is

    V(x,z) = c0 + sum_v d_v*x_v + sum_j c_j*z_j.                     (2)

An original fixed root keeps its ID and actual d_r. A purely formal root
boundary has d_r=0 and no invented original query ID. Intersect its box
with {h}, retaining both original restrictions. Read and validate ALL
original rows, bounds, unaries, constants, costs, zero/repeated/canceling
terms, source/evaluation maps and actual encodings before an early exit.
Duplicates may be aggregated only within their original row or objective,
with all source occurrences and replay maps retained. H counts one plus
all actual raw/evaluated/source/index fields and incidences before
cancellation, including roots and every original coordinate. L counts
their complete actual encodings. Explicit source expansion/evaluation,
arbitrary-name indexing and serialization pay their actual work and bytes;
an arbitrary compressed source circuit is not an O(H) free evaluator.

Admission checks that the supplied COMPLETE rows have exactly (1)'s
unit-coefficient rooted ownership pattern. No extra cut, floor, gain,
nonlinear or cyclic row, integrality restriction or source condition is
dropped to obtain it. There is no numerical-width, bounded-degree or
sparse-price promise. Missing restrictions make the proposed supplied
model incomplete, not newly admissible. Invalid encodings/indices/source
identity give INVALID; a valid model outside this class gives UNSUPPORTED;
an admitted contradictory base gives UNCUT EMPTY. These differ from a
valid target outside the true projection, TARGET EMPTY. A valid query
still has all its submitted fields read and checked on these branches.

After acquisition, the scalar query consists of one ORIGINAL coordinate
ID, rational target t, positive INTEGER K in its full binary encoding,
and optional rational cutoff U. With a feasible base it returns TARGET
EMPTY for t outside that coordinate's true uncut projection P; otherwise
it returns rational [LB,UB] enclosing the actual attained conditional
minimum q_x(t), including when q_x(t)>U. With U>=b, the finite output is
EXISTENCE if UB<=U, EXCLUSION if LB>U, or UNRESOLVED otherwise. A global
U<b adds the distinct flag CUTOFF EMPTY to the STILL FINITE interval;
it does not suppress its acquisition or turn t into TARGET EMPTY. K must
be positive and integral even on direct branches. Equality to U passes
only when a proved upper bound is <=U. An unresolved answer is allowed
at q_x(t)=U.
Without original coordinates there is no valid scalar ID; the empty
forest still checks constants and has objective c0.

The record binds the owned source/model/normalization identity, original
ID, actual t/K/U, status, LB/UB or exact branch value, and actual encoding.
It is an interval/predicate certificate, never a minimizing-policy handle.
Only t, K and U vary within the same acquired F.

## LD1. Cost push, original anchor and actual acquisition — 0/2

With tau_(parent(root))=0 set

    tau_v=tau_parent(v)+d_v,
    sigma_j=c_j+tau_owner(j),
    kappa=c0+sum_v tau_v*b_v.                                      (3)

Multiply (1) by tau_v and sum over the whole forest. Moving child terms
to the left gives coefficient tau_v-tau_parent(v)=d_v on each nonroot
flow and tau_r=d_r on each root. The right side contains tau_owner(j)
on z_j and tau_v*b_v. Adding the original c_j*z_j and c0 proves,
POINTWISE on every vector satisfying ALL original rows,

    V(x,z)=kappa+sum_j sigma_j*z_j.                                (4)

The root cost is already included; adding d_r*h again is wrong. Biases
keep their actual signs. Coordinates and boxes are unchanged. Original
nonzero unary support p remains the count of original priced coordinates,
including fixed ones; it is not redefined after pushing or coalescing.

A single tree pass and explicit sums acquire (3) in O(H) arithmetic/index
work and records. Retain parent-linked traces and literal terminal/row/
cost IDs in O(H); do not materialize all ancestor lists. For the bit
proof, tau and sigma expand into at most H original cost terms each;
kappa expands into at most H^2 cost-times-original-bias terms plus c0.
This actual H^2-term, bounded-product-depth expansion, not operation count
alone, proves polynomial encodings using fixed source denominator products.
No expansion into H^2 stored records is required by the algorithm.

Subdividing each row-tree edge by its shared nonroot x_v variable and
attaching the literal terminal variables and root x_r as leaves gives
an affine factor-incidence forest. The root fix is a box restriction,
not an added coupling factor. Thus the COMPLETE admitted F is in the
actual FB scope. Pay ONE actual frozen FB4–FB5 build on that original
input for an attained global minimum b and its actual full original optimum a.
This costs O(H log(2+H)) rational/index work and TOTAL records, plus actual
source/evaluation/index/encoding/output charges. Replay every original
row, box, fixed root, source map and RAW objective, and verify (4) on that
same vector. The accepted producer's own bit proof is part of this paid
acquisition; an existential optimum or a source-hidden solver call does
not replace it. Store every a_x. Since b is the global minimum and a has
coordinate a_x, q_x(a_x)<=b and q_x(a_x)>=b, hence q_x(a_x)=b for EVERY
original coordinate. This calibrates values without evaluating outside
profiles. No target-specific optimization is hidden in the directory.

## LD2. Proper domains, gluing and finite slopes — 0/2

For interval sums use their actual finite endpoint sums. Postorder gives

    D_v = I_v intersect (b_v+sum_children D_w+sum_attached I_j).      (5)

Independent subtree/terminal intervals fill their whole sum. Necessity
and choosing summands followed by their independent extensions prove (5)
by induction, including attainment. At a root I_r includes {h}. An empty
subtree propagates emptiness without using its endpoints; an empty root
domain proves base emptiness.
When every root is nonempty, preorder gives CLIPPED proper outside domains
in r_v=-x_v and r_j=-z_j:

    E_r={-h},
    E_w=(-I_w) intersect
        (E_v+b_v+sum_(s child of v,s!=w) D_s+sum_attached I_j),
    E_j=(-I_j) intersect
        (E_v+b_v+sum_children D_w+sum_(k attached,k!=j) I_k).        (6)

Here -[l,u]=[-u,-l]. The parent's outgoing box is included in E_v; the
child/terminal's own reflected box is imposed only by its displayed clip.
Deleting that boundary separates disjoint interiors. Their independent
extensions glue at the boundary, proving exactness and

    P_v=D_v intersect (-E_v),       P_j=I_j intersect (-E_j).        (7)

All these intervals are nonempty and finite after base feasibility; the
same full feasible point witnesses every proper side. Root projection
is {h}. These are proper D/E recurrences, not an unexplained substitution
of global P into a subtree recurrence. Two endpoint totals at each row
and literal leave-one-out subtraction acquire all exclusions in O(H)
work/records; scan each adjacency list constantly many times, never once
per neighbor. This rederives the required SA1 specialization.

Define f_v(y) as the minimum pushed terminal cost inside v's subtree,
including I_v, conditional on x_v=y. Let g_v(r) be the proper outside
minimum EXCLUDING v's subtree and its outgoing box, and let bar_g_v be
g_v restricted to -I_v. At a root g_r is zero on {-h}; all other values
are infeasible. From (1), for child w,

    r_w=r_v+b_v+sum_(s!=w) x_s+sum_attached z_j.                    (8)

Thus g_w is convolution of bar_g_v, sibling f_s and attached terminal
affines, translated by b_v; bar_g_w clips to -I_w. For literal j exclude
that terminal, convolve bar_g_v, ALL row children and other terminals,
translate by b_v, then clip to -I_j. A fixed or zero-width excluded
terminal still has its actual offset removed. Equation (8) explains why
the outside price list is the SAME sigma list, not its negation.

These are compact attained convex PL profiles: affines on finite boxes,
convolution, translation and interval restriction suffice. To see their
genuine finite slopes, write each nonsingleton convex PL function as
ordered nondecreasing marginal slopes with positive capacities. An
infimal convolution fills these capacities in nondecreasing slope order:
exchanging a used dearer increment with an unfilled cheaper increment
improves cost; the ordered choice respects each input's convex precedence.
Every sum quantity is filled, proving the convolution slope-union rule.
Translation preserves slopes and clipping removes or shortens pieces.
Hence EVERY genuine finite slope of f_v or bar_g_v belongs to the GLOBAL
terminal list {sigma_j}. Singletons have no finite segment. With no
terminals, upward quantities and, under a fixed root, every original flow
are fixed by biases. The empty price list therefore needs no derivative
query. Fixed terminals retain costs and IDs even if they contribute no
positive-length segment. This proof uses no profile cost evaluation.

## LD3. Price quantities and constant-size composition — 0/2

Let X_v^-/X_v^+ be the least/greatest argmin of f_v(x)-theta*x.
Let Y_v^-/Y_v^+ be those of bar_g_v(r)-theta*r. A terminal chooses lower
before sigma_j, upper after it, and its whole box at equality. Tilting
a convolution separates, so its minimizer interval is the sum of the
input minimizer intervals. Restricting a convex function to a nonempty
subinterval clamps BOTH endpoints of that interval: the function is
nonincreasing before its first minimum and nondecreasing after its last.
This proves for either consistent endpoint sign eps,

    X_v^eps=clamp(b_v+sum_children X_w^eps+sum_attached z_j^eps,D_v),
    Y_r^eps=-h,
    Y_w^eps=clamp(Y_v^eps+b_v+sum_(s!=w) X_s^eps
                                      +sum_attached z_j^eps,E_w),
    Y_j^eps=clamp(Y_v^eps+b_v+sum_children X_w^eps
                                      +sum_(k!=j) z_k^eps,E_j).    (9)

The global theta is unchanged at every edge. These are quantities only;
no endpoint cost, cost-pair reset or outside value oracle is assumed.

Use clamped-affine maps M(x)=clamp(x+A,[L,U]) with finite L<=U,
plus explicit identity and constant flags. A constant has its one value,
with no fabricated shift. For M2 after M1, direct substitution and
monotonicity give a map with shift A1+A2 and ends

    clamp(L1+A2,[L2,U2]),   clamp(U1+A2,[L2,U2]).                   (10)

Indeed below/above M1's linear region its output is its endpoint; in
the middle it is x+A1, subsequently clipped by M2. These describe the
same three-piece monotone function, including touching boundaries. Equal
new ends give the constant flag. Identity composes by returning the
other map; an outer constant dominates; an inner constant is evaluated
once by the outer map. All cases take O(1) exact arithmetic/records, use
no infinities or big M, and are valid for negative shifts and singletons.

## LD4. Concrete chain records, products and initialization — 0/2

Choose a heavy child at each row with children by maximum subtree ROW
count, ties by stable original row ID. A nonheavy child has at most half
its parent's row-subtree count: the heavy sibling has at least its size.
Consequently any path crosses O(log(2+H)) light edges. Compute static
parent/heavy/head/chain-ID/position/chain-parent arrays in O(H), using
explicit stacks. Terminals do not need chains. Row degree can still be H.

At a fixed terminal-choice version store at EACH row

    A_v=b_v+sum_LIGHT children X_w+sum_attached terminals z_j.      (11)

With heavy child h_v, its UP map is
T_v(x)=clamp(x+A_v,D_v); without a heavy child it is the constant
clamp(A_v,D_v). Its DOWN map is S_v(y)=clamp(y+A_v,E_(h_v)) when h_v
exists. At a chain bottom the unused DOWN entry is an identity flag.
Thus X_v=T_v(X_(h_v)), while Y_(h_v)=S_v(Y_v). Store A_v in the segment
LEAF record as well as the two maps, so queries never need a degree scan.

A chain has positions 0,...,m-1 from head to bottom. A deterministic
midpoint segment tree stores both products for every half-open [l,r):

    UP[l,r)=T_l o T_(l+1) o ... o T_(r-1),
    DOWN[l,r)=S_(r-1) o ... o S_(l+1) o S_l.                       (12)

For adjacent left/right child records, UP=UP_left o UP_right and
DOWN=DOWN_right o DOWN_left. Equation (10) implements both in constant
work; confusing their order would invalidate the outside query. Empty
query ranges are identity flags, never fake numerical maps. The whole
chain UP applied to dummy 0 is its head X: the bottom UP is constant,
so this dummy has no physical meaning and is not emitted as a coordinate.
An UP suffix for a bottom singleton obeys the same rule.

A chain record has its ID, current segment-root pointer and head X.
The global indexed persistent directory is a fixed balanced binary tree
on the next-power-of-two padded chain-ID range, with explicit unused
sentinels. Lookup descends one path; set copies one path and reuses the
untouched subtrees, O(log(2+H)) work/TOTAL records each. This is an actual
directory, not a free persistent dictionary or copied H-entry array.

Initialize every literal terminal at its lower endpoint, the choices
for any theta below min sigma when the list is nonempty. Postorder
computes all X and A once, scanning each row's children/terminals once.
Build all chain segment trees bottom-up from these leaves, then their
records and ONE base directory, in O(H) work/TOTAL. Static topology,
finite domains and source IDs are shared immutable references. A
one-row chain, singleton root, empty child list and all-fixed component
need no special infinity arithmetic. If no rows exist there is no chain
or valid flow ID; constants alone retain their separate branch.

## LD5. Entire immutable price history and its cost — 0/2

Sort all sigma_j with stable literal terminal IDs into m distinct groups
s_1<...<s_m. Sorting comparisons, every merge-buffer level, grouped and
duplicate records cost O(H log(2+H)) work/TOTAL. Store priceRank_j and
the O(m) public directory array. Version r=0 is the lower initialization;
version r means that ALL terminals with rank<=r are upper and others
lower. A query's terminal quantity is thus selected from its static box
and priceRank_j in O(1), without a persistent leaf-array copy.

Activate EACH literal terminal j once, including a zero-width one. Fetch
its owner's current chain and leaf A, replace A by A+(u_j-l_j), rebuild
that row's UP/DOWN maps, and copy the balanced segment path. Recompute
both products on every copied ancestor; compute the new chain-head X
from its UP product and dummy 0. Make its chain record and set its
directory entry by a copied directory path. Retain its old head X.

If that chain head w has light parent v, fetch v's current chain/leaf,
replace A_v by A_v+(new X_w-old X_w), rebuild that row's two maps and
segment path, make its new chain record and directory entry, and repeat
up to the root chain. Continue even when the two head numbers are equal.
There is no H-entry reset, rescan of v's degree or physical heavy-path
walk. Each stage has constant many directory/leaf reads and one segment
and directory update, O(log(2+H)) work/TOTAL; there are O(log(2+H)) stages
per terminal. Old head X is the OLD chain record's saved number, so
subtracting it requires no scan and no subtraction of infinities.

Invariant: after a row is updated, its A is exactly (11) for its current
light-child heads and terminal choices; its chain products compute (9)
for those rows. Only the light-parent chain can still be stale. Replacing
its one changed contribution restores the invariant there; induction
through the light ancestors restores it globally. The base invariant and
serial activation induction prove that every completed activation has
the exact upward quantities of its selected terminals. During propagation
some ancestor records are stale; they are not public query versions but
ALL their allocations count. Intermediate tied activations also are not
named as least/greatest endpoint versions. Only AFTER an entire group
is propagated do we save its public directory r. BEFORE group k is
public k-1; AFTER it is public k. The two represent the least and greatest
argmin endpoints at theta=s_k by (9). Every other price interval has its
single version. Queries never choose an intermediate tied state.

Hence the price directory construction costs O(H log^2(2+H)) work AND
TOTAL allocated records, not merely live space. This includes all old,
intermediate, unused, discarded and duplicate segment/directory paths,
map compositions, loops, arithmetic temporaries, sorting and public
version entries. Fixed/zero-width terminals still pay input/activation
cost. Updates at large-degree owners remain incremental. The argument
reproves this scalar engine; GQ/CQ's accepted finite-state products are
accounting antecedents, not scalar clamp-map or outside-query premises.

## LD6. Actual all-oriented quantity queries — 0/2

Fix ONE public version r throughout the following operations. To query
X_v, directory-lookup its chain, compose UP[pos(v),bottom+1) from its
O(log(2+H)) canonical segment ranges, in their actual top-to-bottom UP
order, and apply to dummy 0. Directory lookup plus range composition
costs O(log(2+H)) work/TOTAL scratch. Fetching A_v is a point descent
in the same chain record with that same bound.

For Y_v gather the O(log(2+H)) static light-chain steps on root-to-v,
using chain-parent pointers and a stack, not row-parent walking. Start
with Y_r=-h. In each entered chain with known Y at its head, to reach a
row u at position p apply DOWN[0,p) from its CURRENT directory record;
this composes S_head through S_parent(u), in the DOWN order in (12),
and excludes S_u. An empty prefix is identity.

If the next step crosses a LIGHT edge u->w, fetch A_u and X_w from the
same public directory and X_(h_u) by its UP suffix if h_u exists; use 0
when no heavy child exists. Then set

    Y_w=clamp(Y_u+A_u+X_(h_u)-X_w,E_w).                            (13)

Since w is light, (11) contains its X_w exactly once. Equation (13)
removes that literal contribution and restores the heavy child's,
therefore equals (9), including b_u with its unchanged sign. Within-chain
and crossing operations each cost O(log(2+H)); at most logarithmically
many stages give Y_v in O(log^2(2+H)) work/TOTAL. A stage does not scan
all row children or all chain positions. The last stage ends at v.

For literal terminal j owned by v use its priceRank to select z_j and

    Y_j=clamp(Y_v+A_v+X_(h_v)-z_j,E_j),                            (14)

again with 0 for a missing heavy child. This excludes the actual terminal
even if fixed or sharing its price with others. It costs O(log^2(2+H)).
Root Y, singleton intervals, zero/negative quantities, absent lists,
identity prefixes and one-row chains obey these same finite formulas.
All accessed chain/side/domain/source/version IDs refer to the same owned
F and public r. No new map, cost or terminal choice becomes future
geometry. These prove the outside quantity interface required by the
next step, without either missing outside endpoint costs or cost pairs.

## LD7. Discrete price inversion and conditional derivatives — 0/2

For any nonsingleton profile h among f_v and bar_g_v, let Z_h^+(s_k)
be its greatest minimizer at price s_k, acquired from public version k.
Its least minimizer there is public version k-1. The slope-union proof
shows that this is true even when a global s_k is irrelevant to h:
then the two quantities coincide unless it is a genuine slope of h.
Repeated original prices were grouped; unused keys are still legitimate
monotone search keys. For finite inward derivatives,

    h'_+(y) = FIRST s_k with Z_h^+(s_k)>y,
    h'_-(y) = FIRST s_k with Z_h^+(s_k)>=y.                        (15)

For the right derivative, y is strictly before the upper domain end.
The first slope whose entire equal-slope capacity passes y is precisely
the segment immediately to its right; STRICT > skips a segment ending
at y. For the left derivative y is strictly after the lower domain end;
>= includes the segment ending at y. Earlier irrelevant keys can only
return a quantity below y in this left case. Later keys cannot alter
the first qualifying price. The actual right/left segment exists and its
slope belongs to the list, so these inward searches always succeed.
No numerical outward normal-ray slope is returned. A singleton profile
has no derivative query. If the global price list is empty all permitted
original targets are fixed, as LD2 proved.

Binary-search the sorted global prices, using the specified strict or
nonstrict predicate and each probe's public directory. There are
O(log(2+H)) probes. LD6's worst-case O(log^2(2+H)) probe cost gives an
actual finite one-sided derivative in O(log^3(2+H)) work/TOTAL scratch;
upward-only probes can be cheaper but this common bound suffices.

For a coordinate in component C, write m_C for its minimum pushed
terminal cost at the root and C_other=kappa+sum_(D!=C)m_D. Cutting its
boundary and gluing conditional side minimizers proves

    q_xv(y)=C_other+f_v(y)+g_v(-y),
    q_zj(y)=C_other+sigma_j*y+g_j(-y).                             (16)

These are equalities of attained conditional functions, NOT requested
outside value evaluations. Replacing g by bar_g leaves (16) unchanged
on P, since the reflected own box is satisfied there. On a nonsingleton
P, all derivatives into P use the same functions on an actual adjacent
interval; clipping therefore leaves them unchanged too. Thus

    q'_+(y)=f'_+(y)-bar_g'_-(-y),
    q'_-(y)=f'_-(y)-bar_g'_+(-y),                                (17)

with f'=sigma_j for a terminal. Reflection reverses the one-sided
direction and contributes a minus sign HERE; it did not negate outside
price keys in (8). A nonsingleton P ensures all the requested one-sided
arguments of f/bar_g are finite inward cases. An original root or other
singleton P has sole coordinate a_x and conditional value b. Additive
profile constants, C_other and all missing outside endpoint costs cancel
from (17); the actual FB anchor supplies the remaining scalar calibration.

## LD8. Finite-budget value interval — 0/2

After full query validation and membership testing, if t=a_x or P is a
singleton return LB=UB=b. Otherwise let ell=|t-a_x|>0, e=sign(t-a_x),
r(u)=q_x(a_x+e*u) on [0,ell], and Delta=ell/K. The conditional function
is convex by convex combinations of feasible points, PL and attained
by compactness; r(0)=b is a global minimum. For 0<=u<v, convex secants
from 0 and r(u)>=r(0) imply r(v)>=r(u), so r is nondecreasing. For e=+1
its one-sided derivatives are q's at a_x+u. For e=-1,

    r'_+(u)=-q'_-(a_x-u),      r'_-(u)=-q'_+(a_x-u).               (18)

Only r'_+ at u<ell and r'_- at u>0 are requested. These are finite
inward derivatives, including when a or t is an endpoint of P. Construct
EVERY grid target directly as

    y_i=a_x+(i/K)*(t-a_x),           i=0,...,K,                    (19)

with exact rational arithmetic; do not iterate a rounded step, perturb
by epsilon or feed a previous query value into later geometry. Acquire
the slopes with (15)–(18) and output

    LB=b+Delta*sum_(i=0..K-1) r'_+(i*Delta),
    UB=b+Delta*sum_(i=1..K) r'_-(i*Delta).                         (20)

For each cell [u_i,u_(i+1)], the defining one-sided derivatives of a
convex function bound its secant:

    Delta*r'_+(u_i) <= r(u_(i+1))-r(u_i)
                         <= Delta*r'_-(u_(i+1)).                 (21)

Summing telescopes the MIDDLE increments to q_x(t)-b and proves
LB<=q_x(t)<=UB. Subtracting the two sums gives

    UB-LB = Delta*(r'_-(ell)-r'_+(0)
                +sum_(i=1..K-1)[r'_-(i*Delta)-r'_+(i*Delta)])
          <= Delta*(r'_-(ell)-r'_+(0)),                           (22)

because each interior jump is nonnegative. The actual gap is nonnegative
by the already proved enclosure. This is the classical 1/K Riemann
bound, NOT 1/K^2. A constant derivative on the segment makes it exact.
K=1 has no interior sum. No integral, slope-capacity area query, outside
endpoint cost or conditional optimizer is evaluated internally: (20)
is a finite sum of acquired slopes, anchored at the actual b.

The numeric work is O(K log^3(2+H)) plus actual query/source/index/bit/
output charges. K is UNCAPPED and numeric work is explicit; a binary
encoding of a huge K does not imply polynomial work in log K. No finite
K is promised to decide an equality cutoff or to terminate an exact
boundary search. There is no coordinate-root or minimizing-policy API.

## LD9. Three-way screening and exact authority limits — 0/2

For a valid target in P, first acquire its finite interval even if U<b.
In particular t=a_x and singleton P return [b,b] on that branch too.
U<b proves globally empty cutoff and adds CUTOFF EMPTY; the finite q_x(t)
interval remains part of the answer. Otherwise U>=b. UB<=U proves
q_x(t)<=U. Compact attainment of q then proves
EXISTENCE of a cutoff-feasible continuous LP point at x=t. It does not
acquire that point or its minimizing choices. LB>U proves q_x(t)>U.
Convexity and the minimum at a_x show that q is nondecreasing away from
a_x on either side, so EVERY more extreme feasible coordinate on that
side is excluded too. For t>a_x, x<=t is an ordinary safe upper bound;
for t<a_x, x>=t is a safe lower bound. Equality at t itself is excluded
but the weak closed bound is safe. Targets beyond P are already empty.
When neither comparison succeeds the result is UNRESOLVED; a high upper
bound alone is never a rejection. Exact branches compare their b directly.

Conversely EXISTENCE says that the current cutoff projection reaches t.
On a current box [l,u], its lower endpoint is <=t and upper endpoint is
>=t; hence ordinary frozen-round lower movement is at most t-l and upper
movement at most u-t. This has the current-round witness-ceiling meaning
of the manuscript and R2, despite no dense point being output. Exclusion
provides a valid new bound on its appropriate side; existence provides
a ceiling, not that new bound. Repeated finite probes can maintain safe
ordinary brackets with their actual costs and unresolved gaps; this note
promises neither exact endpoint completion nor an automatic probing rule.

For a requested ACTUAL conditional point, a separate FRESH target-pinned
FB4–FB5 build costs O(H log(2+H)) plus complete target/source/index/bit/
copy/replay/output charges. It acquires an exact minimum WITH primal and
replays every original row/box/root/target/raw objective; at EXISTENCE its
minimum is <=U. That is a new paid solve, not a saved handle whose decoder
will optimize later. No such solve belongs to (20)'s scalar promise.

Authority is only the COMPLETE supplied current continuous LP, or the
explicit fixed-input slice if that is what was actually acquired. Source
row validity for an original model is a separate premise. No original
integer/nonlinear incumbent, dual/LVB/Farkas/basis certificate, joint
action guarantee, Cartesian feasible box, protected rebuilt region,
all-future ceiling or changed-model reuse follows. Independent target
existence certificates need not describe one common vector.

## LD10. Separate actual-number and bit closure — 0/2

Reduce exact fractions after every operation. The following semantic
argument bounds actual intermediates, not just final outputs or counts.

For geometry, take for PROOF ONLY the product Q_g of denominators of all
original bounds, h and b_v, including evaluated data. Its binary length
is O(L). Unit-coefficient sums, differences, min/max and clamps retain
the 1/Q_g lattice. More than a lattice argument is needed for numerators:
(5) selects either an original own-box end or a sum of endpoint choices
from DISJOINT child subtrees plus the original bias. Unfolding terminates
at original bounds/biases, with at most O(H) signed source terms. The
outside recurrence similarly unfolds over a proper outside cutset,
terminating at -h, reflected original bounds and disjoint sibling pieces.
No physical original term is copied recursively down multiple paths
within one endpoint expression. Thus D/E endpoints have polynomial
magnitudes and encodings. This is a semantic endpoint argument, not an
executed model/vertex search.

At every public price, an X or Y selects such a cutset using terminal
bound choices and clips; it has the same bounded source geometry. Every
A_v is (11), a sum of CURRENT disjoint light-subtree quantities, terminal
bounds and b_v, not an accumulated activation counter detached from
semantics. During activation, A_old+(new head-old head) is a constant-size
extra sum of such bounded quantities; after that operation the semantic
identity restores the tighter bound. Intermediate stale ancestor records
are historical bounded instances. No update multiplies a history by itself
or creates denominator powers. Zero changes and canceled partials obey the
same argument; all are charged even when discarded.

A composite clamp shift is the SUM of constituent row A's in its actual
chain subpath. A composite endpoint is one constituent bound or initial
constant value plus a subpath shift, selected through min/max/clamp.
The bottom UP constant is clamp(A_v,D_v), hence either its finite bound
or A_v itself; this supplies the constant case without an invented bound.
Flattening a product tree
for proof therefore gives at most O(H) such A/bound terms, each already
a bounded source-cutset sum; allowing O(H^2) primitive terms is safe,
including overlap in an outside-bound expression. Products are of maps,
not multiplications of their numerical shifts. Identity/constant flags
need no artificial denominators. Composition scratch uses a fixed number
of sums/comparisons of these bounded fields. This bounds old, rejected,
intermediate and unused UP/DOWN records, not only current public heads.

For costs, tau/sigma/kappa have LD1's actual H^2 bounded-depth expansion.
Native price keys are those FIXED source-derived sigma; derivative
queries SELECT keys and form at most two-key differences with signs.
They never integrate a cost profile or make a cost-valued coefficient of
later geometry. The actual FB producer supplies actual a/b encodings at
its accepted FB5 allowance, including replay and original costs.

Let B_q count the actual submitted target/K/U/ID encodings. Each grid
point (19) has fixed arithmetic depth in a_x,t,i,K; i has at most
log(2+K) bits. Its denominators divide the product of their fixed seed
denominators and K. It is not the output of iterative midpoint geometry.
For PROOF ONLY take a common denominator of the original cost inputs.
Each sigma is a sum of at most H original costs; each derivative in
(17)–(18) is a signed sum of at most 2H such costs. Every partial sum
in (20) is thus on that SAME cost lattice with coefficient magnitudes
at most 2HK. Its numerator length grows with log K and the actual
original operand lengths, not an iterated denominator product. Multiplying
once by |t-a_x|/K and adding b has bounded depth in these seeds. This
covers partial/rejected arithmetic sums, both interval bounds, comparisons
to actual U, unreduced single-operation cross-products and gcd operands.
Direct branches and fixed roots are simpler cases.

Consequently there is a polynomial per-number encoding allowance in
H, actual L, the actual FB acquisition allowance, B_q and log(2+K),
independent of the number of previous queries. Schoolbook integer and
gcd work may conservatively be charged cubically in an enlarged such
allowance per rational operation. This gives polynomial bit closure in
the EXPLICIT charged work, not polynomial time in log K, constant-word
arithmetic, near-linear bit time or a runtime claim. Every growing
source/version/query ID pays its ACTUAL length; actual bytes read and
every serialized LB/UB/status record are additional, even if numbers are
shared. Oversized supplied source/certificate/target data retain their
actual costs. An unowned source hash requires reading its full bytes.

## LD11. Whole finite history, boundaries and review obligations — 0/2

Write lambda=log(2+H). Including admission, raw source/evaluation/index
work, cost pushing, SA-style domains, the actual FB optimum/primal/replay,
topology, every sorted/tied/segment/directory version and all discarded
paths, once-paid work/TOTAL is O(H lambda^2) PLUS actual extra source/
index/byte/encoding/output costs. For a finite sequence of scalar queries
on the SAME owned complete F, the full bound is

    O(H lambda^2) + sum_nontrivial_queries O(K_j lambda^3)
      + sum_all_queries O(1)
      + actual input/source/ID/bit/copy/serialization charges.        (23)

The direct branches still pay their full submitted encodings/validation.
Each separately requested dense point adds its own fresh FB cost and
complete raw replay/output. TOTAL includes every old, intermediate,
temporary, rejected, unused, discarded, duplicate and freed allocation,
all loops/numerators/denominators/sort buffers, query searches, stacks,
range compositions, directories and actual output. These are not merely
live-space counts. Keeping arbitrarily many replies is not finite storage.

Dependency induction proves reuse: immutable geometry, prices, public
versions, source IDs, a and b depend only on F. Queries select those
versions and create terminal scratch/results. No target, cutoff, grid
point, computed derivative/value or output is inserted into future maps,
domains, prices or source identity. Costs, boxes, roots, biases, rows,
source data/evaluation or normalization changes require paid reacquisition.
Bounds certified for the old frozen F are not a license to reuse its
engine after changing/rebuilding F. No input-free hash identity is assumed.

The following table is exhaustive at the claim-family level. Every
supporting helper, source bridge, status distinction and WHOLE inherits
ZERO votes; source hashes and author self-reading add none.

| Obligation | Required content and critical boundaries | Full reviews |
|---|---|---|
| LD0 | Complete raw source/model admission, original IDs, finite boxes, root restriction, typed query/status/output | 0/2 |
| LD1 | Pointwise original cost identity, root term once, O(H) acquisition, H^2 expansion, ACTUAL FB a/b/replay | 0/2 |
| LD2 | Proper D/E, O(H) high-degree exclusions, global P, gluing, same-price finite slopes, empty/fixed branches | 0/2 |
| LD3 | Argmin endpoint sum/clamp, outside signs, finite composition and identity/constant/singleton flags | 0/2 |
| LD4 | ROW-heavy topology, actual indices, opposite product orders, O(H) base and indexed directory | 0/2 |
| LD5 | Literal once-only activations, incremental A, full propagation, tie-publication rule, ALL historical paths | 0/2 |
| LD6 | UP suffix, DOWN prefix, light exclusions, terminal literal exclusion, no degree/path/dictionary oracle | 0/2 |
| LD7 | Strict > versus >= inversion, duplicate/unused keys, finite inward cases, reflection and source/version binding | 0/2 |
| LD8 | Actual FB calibration, direct grid, e=-1 signs, finite sums, 1/K width, numeric K and no exact termination | 0/2 |
| LD9 | Existence versus acquired point, exclusion-side safe bounds, U<b/equality/unresolved, frozen authority | 0/2 |
| LD10 | Actual geometry/cost/history/FB/grid/sum operands, discarded copies, gcd/cross-products/IDs/output bytes | 0/2 |
| LD11 | Whole finite-history WORK/TOTAL, all direct/empty/root/zero-width boundaries, immutable reuse | 0/2 |
| LD12 | Strong actual baselines, equal precision/output, mandatory comparisons, classical credit/value limits | 0/2 |
| WHOLE | Composition of every row above; DISTINCT inexact interval/screen contract only | 0/2 |

No fresh worked example or numerical checker is evidence for this gate.
No review is supplied here. If any quantity-directory/derivative/bit bridge
fails, its disposition becomes OPEN/DEFER; Riemann bounds cannot repair an
unacquired derivative oracle. No author is automatically selected.

## LD12. Strong comparisons, attribution and value limit — 0/2

The accepted status of the actual frozen sources below is the parent's
reconciled scope, not their unchanged historical candidate headers. BR's
whole 80-row scope and CQ's whole 108-row scope are supplied as accepted
2/2; every new use, comparison and bridge HERE stays 0/2. No CURRENT,
WORK, review, audit or design gate is a mathematical premise.

| Accepted frozen interface | Complete paid comparator and distinction |
|---|---|
| BR0–BR12 | On the full rational affine forest, A=H+sum_C q_C h_C log^2(2+h_C); setup O(A+H log(2+H)); exact original scalar or BOTH cutoff endpoints WITH compact minimizing policies O(log^2(2+H)); all-original batch and EACH dense exact minimizer O(H log^2(2+H)). Every original root run remains paid. New setup may have a different formal order on this narrower row-tree class, but the new output is approximate and policy-free. |
| IR0–IR11 | Setup O(H log(2+p)+p^2 log(2+p)); exact original scalar/endpoints WITH minimizing choices O(log^2(2+p)); batch O(H log^2(2+p)); EACH dense exact attainer O(H+p log(2+p)). p is ORIGINAL nonzero unary support, including fixed prices. It is already degree independent and supports more general signed affine forests. |
| QP0–QP8 | A paid shared forest producer at capped mesh resolution K, at most 2K-1 pieces/profile, whole node/eligible-star brackets WITH real policies and error E<=B/K^2, work/TOTAL O(K(H+n+D)log(2+KH)); actual-knot cap K=N_aug is exact. A requested full exact-policy-cost point has its separately paid O((K+1)H log(2+KH)) route. This is stronger output and faster error order than (22), not the same K promise. |
| HG0–HG9 | SAME retained profile/resources, S=sum_i K_i, setup/profile work O((H+S)log(2+H+S)) plus actual FB optimum and its one endpoint-batch charges; conservative Gamma=sum_i B_i/K_i^2 and actual cap/selector costs remain. Its current-boundary full feasible point route costs O(H log(2+H+S)) and gives actual cost <= recorded W; exact-W decoding keeps its distinct charge. No cheap policy or source acquisition is removed for comparison. |
| FB4–FB5 | One fresh prescribed-target exact economic minimum WITH full primal costs O(H log(2+H)), plus actual input/source/replay/encoding/output. It needs no new directory setup and can win for few queries, stringent precision or requested dense points. Its retained upward native profiles already provide genuine upward values; this gate does not improve that job. |
| SA1/SA4/SA6 | Exact interval feasibility, true projections and reconstruction cost O(H), including high-degree signed cases. Constant/simple-price cases retain stronger simple routes. Feasibility intervals alone do not supply nonconstant economic derivatives/values. |
| GQ4–GQ6 and CQ4–CQ7 | Actual indexed persistent chain directories, paid propagation through equal values and total-history accounting are antecedents. Their integral-bound, numeric-width, finite-state joint-flow tables and minimizing splits are DIFFERENT objects; no matrix, state or continuous outside-value API is imported here. CQ pays D^2 log(2+D) per product and keeps dense D^2 tables. |

BR11 additionally retains ES r2's ACTUAL support S comparator: setup
O(H log(2+H)+(H+S)log(2+H+S)), EACH retained local-universe whole-root
batch O(H+S), dense output O(H log(2+H+S)). Small actual S and simple
costs can favor it; an inflated fabricated bound is not used. The new
engine's global pushed-price list is not a sparse ORIGINAL cost promise.

The formal tradeoff is shared O(H log^2 H) price preprocessing followed
by O(K log^3 H) scalar interval work, avoiding BR's actual A or IR's p^2
profile acquisition on this RESTRICTED rational row-tree class, while
accepting weaker 1/K certification and no minimizing policy. Against
fresh FB, only enough repeated scalar requests with sufficiently small
ACTUALLY useful K could amortize that setup. Equal numerical K is not
equal error between this method and QP/HG. Compare actual measured
interval widths and cutoff margins, actual B/Gamma/caps, full source
work and matching output types. No meaningful native application regime
has been established beyond this formal tradeoff. No native frequency,
benchmark, automatic selector, strict uniform advantage, runtime/search
saving or publication priority is claimed.

Relevant consumer: inexact scalar face/action screening in ONE current
LP whose complete actual source has the admitted structure. No native
model or label-to-this-structure acquisition is supplied. This is not a
new generic convex-integration principle. Exact tree conditional DP,
sorted marginals, clamp-map composition, heavy chains, balanced persistence,
monotone binary search and derivative Riemann bounds are classical. The
retained Wainwright–Jaakkola–Willsky primary text, lines 385–407, explicitly
credits tree max-marginals and exact min-sum. De Givry–Schiex–Verfaillie,
61–76, describes separator-conditioned independent subproblems, caching
their optimal costs and storage dependence; its discrete hard-limit
setting is not a continuous oracle here. Neither primary is assumed to
contain this directory or these rational bounds. Elementary new bridges
are proved above. No missing external algorithm is assumed and local
absence establishes no novelty or lower bound.

Direct mandatory comparisons: constraints.tex 26–98 distinguishes the
same frozen LP/cutoff family from box-dependent rebuilt coefficients and
separates exact LP certificates from original-problem row authority.
certificates.tex 127–160 supplies current-round movement ceilings and
charges point acquisition/checking; a witness coordinate is not a new
bound. cutoff.tex 112–140 mixes KNOWN points inside one frozen convex
relaxation; it neither acquires our conditional value nor protects its
mixed hull. effort.tex 1–43 charges admission, construction, validation,
bookkeeping and actual cost beyond LP counts. October 3 remaining-benefit
68–138, R2–R3, separates current screening from protected rebuilt-box
all-future guarantees and pays witness acquisition. September 22
iterated-obbt theory 31–90 defines the box-dependent operator and separates
frozen/Jacobi from sequential rebuilding. This static scalar kernel
changes none of those protection, persistence, convergence or rate claims.

## Read record, exact source identity and stop

Local text operations were pwd, cat, sed -n and rg -n on NAMED proof
sources/section headings only. The attempted directions/AGENTS.md read
reported no such file; root and topic AGENTS.md were read completely.
The old laminar-price STATUS was read completely. Some combined baseline
outputs were truncated; decisive contract/proof passages were reread in
bounded outputs. No claim uses an omitted passage and no baseline full-text
read is asserted. The named passages were FM0/FM1 and FM4–FM6; FB0,
FB3–FB6; SA0–SA1; BR's contract/source/whole/comparison passages;
IR0–IR2 and IR8–IR11 passages; CQ0–CQ2/CQ11–CQ12 passages; QP0–QP7;
HG0/HG2 and opening HG6; GQ4–GQ6; and the primary/mandatory locators
specified above. No mutable authority record was inspected for premises.

The separate standard-library pathlib/hashlib pass read each of these
20 UNIQUE files once for bytes, lines and SHA-256. It imported/executed
no source code, mathematical program or scientific library. Lines count
newlines plus a final unterminated line if present. These totals concern
that metadata pass ONLY, not all text I/O, printed output, source-record
scans, mathematical execution or independent review. Hashing a complete
source does not assert that every proof passage was read as text.

Abbreviations: T=research-20261026-bound-tightening;
F=T/reviews/inputs; P=paper-adaptive-obbt/sections.

| Source | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| AGENTS.md | 472 | 9 | 5600589262ae170d8ae6ac74bf2ebcd93e768b84a598ecd2fa2d54c204060c54 |
| T/AGENTS.md | 2011 | 34 | 3182ccee5271c496bf8a570bf9ce34e2eb1f321380f37d74d0396f9fed658204 |
| F/fast-forest-messages-r1/RESULTS.md | 38512 | 708 | 6ba78d3689afaa758321d26051ebd8e43297e47462f7bc83ae82f0dc1c7dbafb |
| F/fast-forest-bulk-r1/RESULTS.md | 39141 | 693 | 6bfa96503841d3e78d202b41b2b1a84b329d245be8fdfafe8a061ed4e66386ea |
| F/branch-compiled-forest-responses-r1/RESULTS.md | 46984 | 277 | 463fdf26c5074189c38a1ae1af9839fae2c2be7a298abced03932e89d38c3e4c |
| F/implicit-economic-core-responses-r1/RESULTS.md | 50165 | 178 | f9d8f229ece7b8fc2d211b6afb7ce3a51221565648170df263140e4217047abc |
| F/star-local-actions-r1/RESULTS.md | 28282 | 500 | 6575f6c7fb12f83dd35ad13e1c00c93788497ec70e8cc8de800a7c103216dc39 |
| F/convex-chain-flow-queries-r1/RESULTS.md | 36700 | 663 | 4b946e677c3e530ec2300df989c0eaa7278f9dbbbabde375418054026ce69583 |
| F/quadratic-accuracy-forest-profiles-r1/RESULTS.md | 41927 | 323 | c38a04db54d5263d2d7d1aa39bd97b19ee63329821b7414056f81da5f6d794ae |
| F/heterogeneous-forest-endpoint-budgets-r1/RESULTS.md | 50864 | 943 | 8660a7129e54be4641cbf33a83206bad8730e3f26e2aae47346ee8f75998092a |
| F/few-arc-flow-queries-r1/RESULTS.md | 53422 | 945 | 7d9836d4bde472a53829117f844c74f6c140df5f51a9c4ddbca95c8a5e242122 |
| P/constraints.tex | 55911 | 1106 | 1506f7c8e0e765ec0694edab086c5dd2ac424f596b891dff6e43559efa6feee7 |
| P/certificates.tex | 34239 | 629 | a4373749b2d769e600d364c4ae67f173a5fafbc966e95ce89647f71cbcbbb9db |
| P/cutoff.tex | 19224 | 368 | ca8717986aad87156b02328832adbe13765b973ac98b9acfb3f779a26318e318 |
| P/effort.tex | 9075 | 160 | 1a75a74507989ac98cddf6815993175d66540e10154dda24916a406117951e82 |
| research-20261003-adaptive-obbt/theory/remaining-benefit.md | 22638 | 435 | 25a088de19b16c7fa87ace876624f6b0ee42acd0710a510740b43ec557257385 |
| research-20260922/iterated-obbt/theory.md | 32183 | 553 | 31b9bcf7fcd373e35213d3c3bdf61a90c267f9a131a801f28c6ab6231daa300a |
| literature/papers/wainwright2005-map-estimation-via-agreement-on/fulltext.md | 109942 | 1022 | e893551128489329255020861cd68d24ae7c710da6ecaf3521382a269f5e28cb |
| literature/papers/givry2006-exploiting-tree-decomposition-and-soft/fulltext.md | 34827 | 243 | 181b935e5b0f240083bd343820c44c4c7bc7646dcc2d6ac50911776c165f60a4 |
| T/directions/laminar-price-value-exploration/STATUS.md — HISTORY ONLY, ZERO votes, NO mathematical premise | 28450 | 481 | 97f98fd074fc68233b1e201eec14c1fcbbca7fb5a1346e947cd7efc2a961b0a2 |

Metadata totals: **20 unique files, 734969 bytes, 10270 lines**. The old
laminar STATUS is pinned LAST for historical provenance only. Every new
model, quantity, directory, derivative, integration, source and bit bridge
was rederived here. The final own-file FULL self-read and byte/line/SHA
identity are reported separately in the parent handoff; embedding a
self-referential hash here is not attempted. Self-read and metadata are
ZERO review votes.

**STOP.** This finishes one bounded gate only. The original exact
all-original value-plus-minimizing-policy engine stays OPEN. This distinct
inexact candidate and every LD0–LD12/helper/WHOLE remain 0/2. The parent
must fully read and decide before any possible four-file author packet,
then freeze and arrange fresh paired FULL mathematical/issue reviews if
it chooses to proceed. No automatic author selection, review contact,
review report, next direction or broad-goal completion follows here.
