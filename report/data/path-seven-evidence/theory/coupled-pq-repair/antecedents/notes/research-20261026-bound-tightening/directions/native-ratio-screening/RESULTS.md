# Automatic singleton concentration proposals with shared native cavities

2026-10-26. **NR0--NR5, NR-X1/NR-X2 and every supporting claim have two
independent full mathematical passes for the frozen r1 package.** See
`../../reviews/ACCEPTED.md` for exact version coverage and remaining practical
objections. Author checks are additional evidence.

The defensible proposed increment is a complete acquisition-and-screening
contract for **every individual movable concentration**, with the other
original coordinates fixed. Positive throughput leaves exactly one possible
proposal: incoming quality mass divided by physical throughput. A shared
old-fiber tree computation tests all these proposals, provided boundary
tests omit the touched product's old fiber and row clipping is valid for
all proposals. The total is O(H+n) rational arithmetic and storage, with
lazy outputs and separately charged baseline/lower-certificate acquisition.

Ratio repair, arbitrary-proposal primal filtering, the MB block LP, T5
persistence and tree consistency are OLD. This is a native specialization
and operational acquisition contract, not a new protection principle or a
demonstrated new propagation algorithm. Publication priority, useful model
prevalence, passing frequencies, net savings and solver performance remain
unestablished. See LOCAL-AUDIT.md before assessing the increment.

## NR0. Literal input and complete proposal class

There are sources i, pools l, terminals j and attributes k, with no
pool-to-pool arcs. Original coordinates x include intakes a_il, physical
outlet flows f_e for e=(l,j), bypass flows b_ij, and concentrations p_lk.
Each physical arc has its own flow coordinate. Independent continuous
product lifts are w_ek=p_lk f_e. All original boxes B are finite rational
intervals and flow bounds are nonnegative. Concentration bounds may be
signed or singleton. The main decision class is continuous; use with
integer rounding has the additional witness conditions in NR3. The fixed
quality rows are exactly

```
sum_{e at l} w_ek = M_lk := sum_i C_ik a_il,
Qlo_jk t_j - sum_i C_ik b_ij <= sum_{e at j} w_ek
                            <= Qhi_jk t_j - sum_i C_ik b_ij,
t_j = sum_{e at j} f_e + sum_i b_ij.
```

A terminal specification is one ranged/equality factor; missing sides may
be absent. Fixed unary lift restrictions J_ek are permitted, including
unrestricted J. These are immutable, separately identifiable restrictions,
not a name for the whole old product fiber. The four McCormick planes use
the current B. Other rows are original-only affine mass, demand, capacity,
availability and similar rows. **Concentrations occur only in their own
declared products and bounds**; in particular there are no additional
p-containing affine rows. The objective is fixed affine flow/intake
economics v(x), with zero concentration and lift coefficients. All actual
rows must satisfy this contract. An unsupported row is not ignored.

Input includes a supplied, exactly checked zbar=(xbar,wbar) in the current
cutoff relaxation R_U(B), where U is fixed and vbar=v(xbar)<=U. A valid
Lcert<=L(B) concerns this same relaxation optimum. Here L can be defined
with the cutoff; the common-witness proof uses that convention consistently.
Finding these data and certifying Lcert are charged inputs, not free
operations. No optimal-baseline assumption is needed. Rational arithmetic
and literal indexed model data are assumed, not numerical tolerance tests.

For each label c=(l,k), consider **all complete original proposals**
x' in B with x'_-c=xbar_-c. At any such proposal a common witness means
one full lift feasible in every R_U(C), where C subset B contains x' and
has unchanged bounds outside c. Its value is necessarily vbar. The target
is the minimum over this entire proposal-and-lift class, namely vbar if
nonempty and +infinity otherwise. Thus this is MB's singleton class with
the literal native complement, not merely verification of a heuristic
ratio proposal. Only concentration labels are queried; no flow-mobility
claim is made.

The physical pool--terminal **multigraph** must be a forest for the shared
algorithm. Retain all listed outlet edges, including zero-flow edges.
Parallel physical arcs form a two-edge cycle. They cannot be collapsed
silently, since products and flows are distinct. Arbitrary bypass topology
and original-only coupling disappear as unknowns once their values are
fixed, but their complete input and validation still count. Unsupported
cycles mean UNCLASSIFIED by this algorithm, never proof of infeasibility.

## NR1. The ratio exhausts all concentration proposals

Write F_l=sum_{e at l} fbar_e. At a common witness for c, consider the
smallest comparison box fixing c to its proposed value h. The McCormick
planes force every touched product to h*fbar_e. The owner pool equality
therefore requires h*F_l=M_lk. Consequently:

* If F_l>0, the unique possible proposal is r_lk=M_lk/F_l. An out-of-box
  ratio excludes this witness class. Under the checked-baseline premises
  it is actually impossible to get an out-of-box ratio, as proved below.
* If F_l=0, every incident physical flow is zero. Each old fiber is {0}
  before unary intersection; feasibility forces M_lk=0 and 0 in every
  incident J. Any in-box concentration is allowed. Choose r_lk=pbar_lk;
  the old full witness already suffices. This includes empty pool stars.

For either case, a proposed common witness is exactly: its touched products
are these graph targets, its other products retain old fibers, all unary
restrictions hold, and all native fixed rows hold. Necessity is the
smallest-box argument just given. Conversely exact touched graphs satisfy
every envelope on every containing comparison box; other envelopes have
unchanged inputs/bounds. Fixed rows and cutoff are unchanged. This proves
the characterization without assuming that the old pbar satisfied the
physical incoming ratio. Compactness of the remaining finite fibers gives
attainment whenever the class is nonempty. At zero throughput the harmless
choice of the old p avoids any division.

Original-only rows do not depend on the changed concentration by NR0, so
they retain their checked values. The candidate lies in the same old B,
and has exactly the old objective and cutoff status. Extra p-containing
rows would invalidate this automatic argument and are outside the theorem.

**Fiber containment helper.** Let concentration bounds be [a,b], physical
flow bounds [c,d] with 0<=c<=f<=d, and old concentration p in [a,b].
For its old four-plane fiber [L,H],

```
L=max(a*f+c*(p-a), b*f+d*(p-b)),
H=min(b*f+c*(p-b), a*f+d*(p-a)).
```

The first lower plane gives L>=a*f because c>=0 and p>=a. The first upper
plane gives H<=b*f because c>=0 and p<=b. The graph value p*f belongs to
this interval by direct substitution into all four planes. Thus
`[L,H] subset [a*f,b*f]`. Intersecting J preserves containment. This works
with signed a,b and positive flow lower bounds. At f=0, c=0, both bounds
collapse to zero. Summing containment over the checked baseline pool gives
`a*F_l<=M_lk<=b*F_l`. If F_l>0, the ratio is in [a,b]. The explicit box
test is a valid guard but a rejection there signals violated premises.

## NR2. Proposal-safe clipping and the correct shared cavities

Let I_ek be the old McCormick fiber at (pbar_lk,fbar_e), intersected with
J_ek. Define once, before any proposal,

```
B_ek = [pLower_lk*fbar_e, pUpper_lk*fbar_e] intersect J_ek.
```

These broad intervals are finite and nonempty: they contain I and wbar.
Each old I is contained in B by NR1. Every proposed touched graph target
that passes J also belongs to B. Therefore every proposed full slice
(one concentration or any chosen set of concentrations) is contained in
the product box B_ek: untouched coordinates belong to I and touched
coordinates belong to B. For each terminal factor intersect its **raw**
range with `[sum B.lower, sum B.upper]`, replacing missing sides by these
sums. Denote this fixed finite range R_jk. This preserves every proposed
full slice, not just the baseline. Pool range is [M_lk,M_lk]. Degree-zero
terminal sums are [0,0]. A raw terminal row or bypass contribution is still
evaluated even if it later becomes constant. Base feasibility prevents
an empty range. A completely absent terminal factor can stay absent.

Build the old-fiber system using I at every variable and these fixed
broad-clipped R ranges. For an incidence (v,r), let C_{v->r} denote the
variable-side projection including its own I, and D_{r->v} the row-side
projection **omitting v's own I**. All factors in both semantics include
the fixed broad clipping, even when the boundary I is omitted. Then

```
C_{v->r} = I_v intersect intersection_{s~v, s!=r} D_{s->v},
D_{r->v} = [Rr.lower - sum_{u~r,u!=v} C_{u->r}.upper,
            Rr.upper - sum_{u~r,u!=v} C_{u->r}.lower].       (1)
```

These are exact projections of their **normalized** subtrees. They need
not equal raw unbounded subtree projections. The normalization is safe
for the proposed *full slices* by the preceding containment proof. This
distinction is essential: old-I clipping, although safe for the baseline,
is not safe for moving p. NR-X1 gives a strict false rejection.

To prove (1), delete the incidence in the forest. At a variable, branches
intersect only at that variable; extension is intersection. At a row,
other variable branches are disjoint and fill their intervals. Independent
intervals attain every sum between summed endpoints: start at the lower
endpoints and distribute any increment up to each capacity. Thus a parent
value extends iff its translated sum interval meets R, giving (1).
Induction over directed subtrees proves both necessity and sufficiency,
including attainment. Other components have the checked baseline.

One postorder and one preorder pass compute all messages. At each row
cache sums of incoming lower/upper endpoints; leave-one-out sums take two
subtractions per outgoing message. Native variables have degree at most
two, so their intersections take constant work. This is O(H) even for a
hub or a deep path, with iterative traversals if needed. Isolated factors
require 0 in R. Existing terminal messages are finite after broad clipping;
an absent terminal sends a symbolic all-real allowance, tested without
infinite subtraction. Nothing requires numerically computing infinity.

**Boundary replacement helper, including partial stars.** Delete an owner
pool factor. Each incident variable's remaining branch has projection
`J_v intersect D_{terminal->v}` when its old I is removed, or J_v alone
if no terminal factor exists. All other variables in that branch retain
their I. Distinct owner neighbors have disjoint branches in a forest.
For any subset T of these neighbors replaced by targets in B_v, check these
memberships for T, retain `C_{u->pool}` for neighbors outside T, and check

```
M - sum_{v in T} target_v belongs to
[sum_{u outside T} C_{u->pool}.lower,
 sum_{u outside T} C_{u->pool}.upper].                    (2)
```

The same interval-allocation proof makes this exact for that replacement
problem. Immutable unary restrictions are never removed. A real movement
of p requires T to be its **entire declared star**: leaving any touched
product relaxed would test the wrong common-witness class. Zero products
can be skipped operationally only after checking their exact zero targets,
unary restrictions and row contributions. This helper does not authorize
changing every product in the owner component; all nonstar products stay
inside their own old fibers.

## NR3. All singleton decisions and their objective meaning

Compute r_lk as in NR1. For each concentration, the complete test is

```
r_lk in its old concentration box;
for every e at l:
    t_ek=r_lk*fbar_e belongs to J_ek;
    t_ek belongs to D_{terminal(j,k)->w_ek}, if that factor exists;
sum_{e at l} t_ek = M_lk.                                (3)
```

The last equality is automatic from the ratio, including F=0 with M=0,
but can be replayed as a certificate check. The target is **not** tested
against `C_{w->pool}=I_w intersect D_terminal` or the full old projection.
It can lie outside I. Removing only that boundary old fiber is valid:
in a physical forest no second touched product appears farther down the
same branch. At a terminal its other incoming variable branches thus
use precisely the unchanged old fibers needed by (1).

By the boundary helper with T the full star, (3) is necessary and
sufficient for the ratio's full slice. Combining with NR1 proves
completeness among **all** original proposals changing just this p_lk.
The class minimum is vbar on PASS and +infinity on FAIL. This is stronger
than checking one guessed proposal, but is already an elementary native
specialization of MB1. Each product belongs to exactly one concentration
star. Hence the complete ratios, targets, tests, scalar minima and lazy
point/lift handles take O(H+n) arithmetic/storage in total after one shared
message computation. There is no per-concentration native repair call.

For any passing label let xhat be xbar with this concentration patched.
Its common witness is initially feasible in R_U(B). Every permitted
relaxation-sound bound update restricted to that coordinate retains xhat.
The common witness remains feasible after rebuilding on the new containing
box. Induction through any finite prefix gives

```
Lcert <= L(B) <= L(C_t) <= vbar,
0 <= L(C_t)-L(B) <= vbar-Lcert.                          (4)
```

Fixed rows, unselected bounds and cutoff remain unchanged. The proof
also permits a later cutoff at least vbar. It does not cover new cuts,
extra hulls/PQ/RLT identities, tightened other inputs/lifts, branching,
or original-valid deductions that remove nonphysical relaxation witnesses.
Integer rounding of the selected p needs an integral retained candidate.
A fractional positive-throughput ratio gives no rounding certificate.
At F=0 an integral in-box p could instead be selected if one exists; the
default old-p choice is only a continuous witness. Other enforced
integrality needs its own witness. Continuous PASS/FAIL does not solve an
integer repair problem.

A matching vbar=Lcert certifies zero objective improvement under (4),
not zero bound movement, worthless dual information, or improved solve
time. A positive ceiling screens a tolerance only if it meets that
tolerance. FAIL excludes only this complement-fixed common-witness
class; it does not establish original infeasibility or profitable OBBT.

## NR4. Complete input, output, reconstruction and bit accounting

Let n count original coordinates and N count queried concentrations.
H counts one plus all **raw explicitly listed** variables, bounds,
product/attribute definitions, rows, coefficient entries, unary rows,
objective entries, xbar,wbar and indexing/provenance data that must be read.
Count zeros, repetitions and canceling entries before normalization.
Reading a small post-substitution matrix cannot replace this count.
If source-quality tables are compressed, add the actual expansion/
evaluation incidences, such as source--pool-arc/attribute pairs. No bound
in only the compact table size or an implicit exponential row family is
claimed. Finite original-row ranges/bounds and raw supplied certificates
keep their actual encoding lengths.

The input check verifies the literal native template, every original row,
baseline box/fiber/unary/cutoff condition, all product-owner identities,
and nonnegative physical bounds. Original-only repeated coefficients can
be evaluated directly. If algebraic template normalization is needed,
indexed touched-entry accumulators combine repetitions per row in O(H);
distinct rows are not merged to manufacture a forest. Each equality/range
is one factor. Recognizing the multigraph forest, including zero columns
and parallel edges, takes O(H) graph work. Arbitrary external strings need
their separately charged indexing cost; dense integer IDs are the linear
graph convention. Malformed/infeasible supplied baseline is INPUT INVALID;
unsupported formulation/topology is UNCLASSIFIED, not per-label FAIL.
Moving p might repair some invalid baseline, but that is outside this
supplied-feasible-baseline contract.

Fiber and RHS evaluation, F/M sums, broad clipping, two message passes,
ratios, target checks, scalars and handles then take O(H+n) rational/index
operations and O(H+n) stored rationals/words. Candidate coordinates change
only one original field, so all original-point patches together have
O(N) entries. Store targets once per product, using shared star adjacency;
all target lists total q products. Each lazy handle references immutable
input/messages/baseline plus one label and new p. These are complete
individual decisions, not N expanded primal points. Structural, primal,
and Lcert acquisition have respective additional costs; denote lower-proof
validation cost by Ccert. The complete cost is acquisition + Ccert +
O(H+n), not an assertion that optimization/certification costs O(H).

**One requested full witness.** Copy/reuse wbar on unaffected attributes
and components. Root the affected attribute component at the owner pool,
assign every root product its target, and descend into its terminal side.
At these root products impose J, never their old I. Membership in D
ensures an extension. At each later row with assigned parent value t,
choose a child sum in `R-t` intersect the interval sum of its stored
child C messages; fill child capacities from their lower endpoints and
recurse. Every later variable retains its old I. Distinct root branches
are disjoint. Greedy allocation constructs a full lift in O(H) work and
storage, with no depth bound or optimization oracle. If no terminal exists
there is no branch to fill. Replay all raw rows, original bounds, unary
restrictions, cutoff, and **rebuilt** McCormick planes at xhat, as well as
the forced graph equalities, in O(H+n). Untouched products need not be
graph-exact. An expanded original vector adds its n fields to output.

All N expanded points/lifts cost Omega(N(n+q)) scalar output if every
original field and lift is printed; even lift-only output costs Omega(Nq).
Straight repeated reconstruction costs O(N(H+n)). A sparse patch may
charge only affected work, but no constant-time arbitrary coordinate query
to a lazy lift is promised. Linear total storage holds only for flags,
ratios, scalars, shared messages/targets, and lazy handles. Input data and
clip provenance suffice for replay; no original-row dual/Farkas output
or uncharged certificate translation is claimed.

**Bits.** Lraw is the total binary encoding length of the full raw input,
including baseline, bounds/cutoff and any actual supplied certificates.
All evaluated primitives have polynomial total encoding Leval in H+Lraw:
fiber expressions are bounded-degree products, F/M/R values are explicit
sums, and each nonzero F division yields a rational ratio of polynomial
encoding. Small positive F is allowed, with its actual bits, not a hidden
conditioning assumption. Include ratios and targets among these primitives.
Let D be the product of their denominators; its binary length is at most
Leval. Subsequent native messages and traceback only add/subtract, select
endpoints and compare. All values remain in (1/D)Z. Over T=O(H+n)
operations a deliberately loose numerator-bit bound is
O(Leval+T+log(2+T)): each addition at most doubles maximum magnitude.
Thus reduced exact rationals and index words give polynomial bit time
and storage, not linear bit time. Index words use O(log(2+H+n)) bits.
Reading requires Omega(Lraw) bit work. Oversized external certificates
must be read at their actual length. Each later reconstruction starts
from immutable data and has the same per-query bit bound.

## NR5. Strong baselines, joint proposals and the value boundary

On any physical graph, for a given candidate replace its touched fibers
by graph singletons at the **new p**, keep other old fibers, and use raw
terminal specifications (or safe clipping). Add root->pool arcs fixed
to M, pool->terminal arcs with these product intervals, and terminal->root
arcs bounded by their quality-sum ranges. Flow conservation is exactly the
native quality system. Signed quality masses are permitted: lower-bound
translation reduces feasibility to ordinary max flow. This is NB's old
bounded-circulation baseline and handles cycles and parallel arcs. The
forest method shares its special-case consistency data, not a new flow
principle or a lower bound against better shared flow algorithms.

Explicitly, subtract lower bounds l_e, leaving capacities u_e-l_e. At node
v the required residual outflow minus inflow is
`d_v=sum_in l_e-sum_out l_e`. Add super-source->v of capacity d_v if
d_v>0 and v->super-sink of capacity -d_v if d_v<0. Saturating all these
arcs is equivalent to the original conservation equations; add l back.
Their totals agree. Edmonds--Karp gives the old conservative O(H^3)
arithmetic/O(H) working-storage bound per full proposal: at most O(VE)
shortest-path augmentations, each O(E), with V,E=O(H). Sums over attribute
networks satisfy the same loose bound. A common denominator for these
evaluated rational capacities and supplies gives polynomial bit lengths
and bit time, as in NR4, including exact flow/witness output. This is a
baseline, not the best available flow complexity or a practical cost claim.

The same ratio and a complete old T5 check already produce every passing
point. MB's singleton LP also optimizes exactly this class. NS/SA already
share fixed-input queries. The possible practical increment is avoiding
externally supplied **useful repaired proposals**, and avoiding independent
per-concentration checks, under a completely checked native model contract.
The supplied LP point and lower certificate remain substantive premises.
Classical propagation with the same shape/data may expose the same answers.

Individual repairs need not compose (NR-X2). For one chosen set S of
concentrations, patch each to its own ratio (choose old p at zero F),
impose all touched graph targets, keep other I, and run one fresh forest
feasibility/reconstruction in O(H+n). Broad clipping remains safe. This
is a separate chosen-joint-set decision, not a method to choose the best
S or classify every subset. All concentrations form an independent
original product block, so MB also supplies its old joint LP baseline.

If **all** ratio proposals jointly pass, every product is graph-exact.
The point is then original feasible for this literal model and has value
vbar, provided any separately required integrality is satisfied. When also
vbar=Lcert (a certified economic LP optimum), it already
solves the node's original economic problem; a zero-ceiling screen is a
weaker conclusion. If vbar>Lcert it is an incumbent at vbar, with that
certified gap, not a proof of optimality. Do not hide this stronger primal
baseline or infer joint feasibility from all singleton flags.

## NR-X1. A connected native fixture: old NS fails, ratio passes, gap remains

One attribute, shared sources of qualities 0 and 1, pools Q and R, terminals
A,B,E,G. Physical edges are QA,QB,QE,RE,RG, a connected tree. Every outlet
has box [0,1]; pQ,pR have [0,1]. Each intake has [0,4]; pool throughput
capacities are 3 and 2, and total usage of each source (intakes plus its
bypass) is at most 4. A has demand one and quality at most 1/4; its only
bypass is quality 0. B has demand one and quality at least 3/4; its only
bypass is quality 1. Each bypass has [0,1] and unit cost. E has demand
[0,2] and no specification; G has demand [0,1] and quality at most 1.
All other economics is zero. The fixed objective is v=bA+bB, cutoff U=1.
There are no affine rows fixing an individual p or outlet to an interior
constant. Rows are exactly the native rows stated above.

Supply this LP point, with outlet order (A,B,E) for Q and (G,E) for R:

```
pQ=1/2, fQ=(3/4,3/4,1/2), wQ=(1/4,1/2,1/2),
(a0Q,a1Q)=(3/4,5/4);
pR=1/4, fR=(3/4,1/4), wR=(1/4,1/4),
(a0R,a1R)=(1/2,1/2); bA=bB=1/4.
```

Unit-box fibers are [max(0,p+f-1),min(p,f)]. Both Q pool balances and R
pool balances hold. Source usages are 3/2 and 2, below 4. E receives 3/4,
G receives 3/4, and its w=1/4 satisfies the quality cap. Thus vbar=1/2.
A genuine same-current-LP lower certificate adds four nonnegative slacks:

```
[wQA-(pQ+fQA-1)] + [1/4-wQA]
+ [pQ-wQB] + [wQB-(fQB-1/4)] = v-1/2 >= 0.
```

So Lcert=L(B)=1/2. This is an exact row-combination certificate, not an
inferred bound from a primal value or from the nonlinear optimum.

For R, F=1,M=1/2, so the unique ratio is rR=1/2. Its targets (3/8,1/8)
pass; Q's supplied lifts may stay unchanged. Old NS at xbar fails because
the old graph star sums to 1/4 rather than M=1/2. Moreover RG's old I is
[0,1/4]; both `C_{RG->pool}` membership and old-terminal clipping would
reject target 3/8. The raw G row allows [0,3/4], broad B_RG=[0,3/4], and
the correct D_G->RG=[0,3/4] accepts it. This one fixture checks both cavity
and clipping failures. NR3 gives zero persistent improvement for future
R-concentration-only updates, at the new original point.

The Q ratio is (5/4)/2=5/8, whose QA target is 15/32>1/4. Q fails, so
there is no all-ratio original-feasible point at these flows/intakes.
A genuine residual economic gap remains. For any original Q concentration
0<p<1, exact terminal products give

```
v >= max(0,1-1/(4p)) + max(0,(3/4-p)/(1-p)).
```

For p in [1/4,3/4], the right side minus 2/3 equals
`(4p-1)(3-4p)/(12p(1-p))>=0`. Below 1/4 its second term is at least
2/3; above 3/4 its first term is at least 2/3. At p=0 or 1 the other
terminal needs bypass at least 3/4. The bound 2/3 is attained with
pQ=1/4, fQA=1,fQB=1/3,fQE=1/2, bA=0,bB=2/3,
a1Q=11/24,a0Q=11/8; retain R at its repaired exact values and the
displayed R intakes/flows. All capacities and demand/quality rows hold.
An incumbent of value one also exists: pQ=1/2,
fQA=fQB=fQE=1/2, a0Q=a1Q=3/4, bA=bB=1/2, with exact repaired R.
Thus original optimum 2/3 exceeds LP optimum 1/2, and U=1 is genuine.

This extends NB5's elementary gap mechanism by a small native repair
gadget. It is not a hard or practically unresolved instance. The ratio
produces R immediately, old T5 verifies it, and the displayed one-variable
algebra solves the original problem. NB4's two-feed hull producer is a
different sufficient construction, chiefly for outlet-flow actions; no
extra hull robustness is claimed here. Stronger original feasible-point
and endpoint reservoirs can protect more than this singleton certificate.
The example proves a class distinction and clipping boundary, not useful
solver overhead, priority, or a fair runtime advantage.

## NR-X2. Native movable concentration flags do not compose

Two pools P,Q have unit-box concentrations and outlets of flow 1/2 on
each of PT,PA,QT,QB, with each flow's old box [0,1]. Their shared terminal
T receives one unit with exact quality 7/8. Private terminals A,B each
receive 1/2 and have no quality restrictions; all demands may have [0,1].
Each pool has quality-0 intake 1/4 and quality-1 intake 3/4, with capacity
one per intake and pool capacity two. Shared source capacities two
suffice. Economics is zero, cutoff U=0 and Lcert=0. The graph is a tree.

At pbarP=pbarQ=1/2 every old product fiber is [0,1/2]. Baseline shared
products are 7/16 each and private products 5/16 each, satisfying pool
mass 3/4 and terminal sum 7/8. Each ratio is 3/4, so each repaired shared
and private product is 3/8. Repair P alone by assigning Q shared=1/2,
Q private=1/4; Q retains its old p and both values are in its old fibers.
The symmetric repair works for Q. Thus both singleton flags pass with
concentrations actually changed. Joint repair forces the T sum to 3/4,
contradicting 7/8. No union is licensed. Zero economics demonstrates no
objective gain and makes this only a witness-class boundary. The generic
NS/SA example is not being reused as though its different labels proved
this native concentration-movement claim.
