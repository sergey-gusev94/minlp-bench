# All singleton native pooling screens from one interval computation

2026-10-26. **NS0--NS6 and every supporting, example and cost claim have
completed two independent full mathematical reviews.** Frozen identities,
minor clarifications and remaining value objections are reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). Author checks and sibling reviews
remain separate from this package's own pair. No agents were spawned by
the author. No publication priority, solver
performance, or practical importance is established.

The candidate result is an exact **batch of singleton original-coordinate
decisions**, including each concentration's joint star of product fixings.
On the direct native P-form pooling model with a pool--terminal forest,
all these fixed-input T5 decisions take `O(H+n)` rational arithmetic and
storage in total. This improves the stated repeated `n` native repair
calls, each `O(H)`, as a batch-computation contract. It uses classical
tree consistency; it is neither a new graph algorithm nor evidence that
the screen beats existing propagation or directional LPs in practice.

Here `H` includes the raw data that must be read, before fixing the
original inputs or dropping zero entries. The outputs are flags and lazy
witness handles, not `n` explicit primal vectors. Passing singleton flags
cannot be combined into a selected set without another joint check.

## NS0. Literal native model and the decision being computed

Use the direct, **uneliminated concentration P-form**. Sources are I,
pools L, terminals J, and conserved attributes K. There are no pool-to-pool
arcs. Original coordinates are source--pool intakes `a_il`, outlet physical
flows `f_e` for physical arcs `e=(l,j)`, bypass flows `b_ij`, concentrations
`p_lk`, and any explicitly declared coordinates appearing only affinely.
Each physical arc has its own flow coordinate, even for parallel arcs.
All original boxes are finite rational intervals; physical flow bounds
are nonnegative. Concentration bounds may be signed or singleton. All
product lifts are continuous and distinct:

```
w_ek = p_lk f_e,                  e=(l,j).
sum_{e incident to l} w_ek = M_lk(x) := sum_i C_ik a_il.
Qlo_jk t_j - B_jk(x) <= sum_{e incident to j} w_ek
                     <= Qhi_jk t_j - B_jk(x),
t_j = sum_{e incident to j} f_e + sum_i b_ij,
B_jk(x) = sum_i C_ik b_ij.
```

Mass balance `sum_i a_il=sum_{e incident to l} f_e`, capacities, demands,
source availability, other original-only affine rows and all original
bounds are checked. They can couple many original coordinates. Use all
four termwise McCormick rows, with any fixed unary lift restrictions
intersected into the fibers. Pool quality balance is one equality factor;
each terminal specification is one ranged factor, including an equality
specification. The objective is the ordinary fixed affine physical-input
objective `v(x)=c0+c*x`, with no lift cost, and cutoff `v(x)<=U`.
Zero coefficients are allowed. No other coupled lift rows are included.

Fix rational `xbar` and nominal box B. For inputs `s=p_lk`, `t=f_e`, with
bounds `[ls,us]`, `[lt,ut]`, evaluate the initial product fiber

```
I_ek=[L_ek,H_ek],
L_ek=max(ls*tbar+lt*sbar-ls*lt, us*tbar+ut*sbar-us*ut),
H_ek=min(us*tbar+lt*sbar-us*lt, ls*tbar+ut*sbar-ls*ut),
g_ek=pbar_lk*fbar_e.
```

Intersect all supplied fixed unary restrictions with I. Check x-only rows,
boxes and `v(xbar)<=U`; an empty interval or false test makes the base
cutoff slice infeasible. A graph value may fail a unary restriction even
when the base slice is feasible; the later target test retains this case.
Missing terminal lower/upper sides are replaced by the sums of incident
initial L/H. Intersect specified sides with these implied sum bounds.
This gives a finite range `R_jk` without changing feasibility: every vector
in the initial fibers already has its terminal sum in the implied range.
For degree zero this implied range is `[0,0]`. Pool range is `[M_lk,M_lk]`.
Empty ranges fail. No division by throughput is used.

After x is fixed, attributes share no unknowns. Their quality problems are
exactly variables in I and the displayed pool/terminal sum factors. This
follows directly by substitution, independently of any NB1--NB6 conclusion.
Equivalently, each is bounded circulation: add root arcs `r->l` fixed to
M, quality arcs `l->j` bounded by I, and `j->r` bounded by R. Signed quality
masses are allowed. Conservation at pools and terminals gives precisely
the two native rows; root conservation follows by summing them. Classical
bounded flow is thus a stronger baseline on cyclic graphs, too.

Let G be the undirected **physical multigraph** on L union J. Assume G is
a forest. Two parallel arcs form a cycle of length two and violate this
promise; replacing them by a simple edge is invalid. The incidence graph
for each attribute subdivides G, with w variables between pool and terminal
factors, and is therefore a forest. We retain even zero-flow/singleton
columns when recognizing this sufficient promise. Deleting them can enlarge
the eligible family, but is not needed by this theorem.

The query labels are the n original coordinates in their literal form:

1. `f_e` forces **one** product `w_ek=g_ek` in each attribute k.
2. `p_lk` forces **all** products `w_ek=g_ek` incident to pool l in that
   single attribute k.
3. `a_il`, `b_ij`, and other affine-only labels force no products.

A query does not change xbar: it tests whether the indicated graph
equalities can hold while all other lifts may move inside their base
fibers. These are joint fixings *within one original-coordinate action*.
Aliases, a flow shared by distinct physical arcs, eliminated coordinates,
recursive products, PQ/source-proportion variables, extra coupled quality
rows and cross-attribute identities do not satisfy this label contract.
An unsupported model must be reported as outside the theorem, not as an
infeasible slice. Audet's flow model motivates the native semantics; its
feed elimination is not silently applied to this direct representation.

For a set S, call this feasible set F(S,xbar), including cutoff and x-only
checks. The target output for every singleton i is exactly
`flag_i = [F({i},xbar) is nonempty]`. No optimization over xbar is claimed.

## NS1. Exact directed intervals in both directions

This is the classical interval tree argument, written out to fix the
numeric and cost contract. All subtree projections refer to the fixed
normalized factor system after NS0 clipping. In an attribute incidence
forest, deleting incidence `(v,r)` separates two subtrees. Let `C_{v->r}`
be the projection on v of the variable-side subtree, including v's own
fiber. Let `D_{r->v}` be the allowed values of v from the factor-side
subtree, omitting v's own fiber but retaining the normalized row range
and its fixed clipping constants. With all other directed messages known,

```
C_{v->r} = I_v intersect intersection_{s incident v, s != r} D_{s->v},
D_{r->v} = [rlo - sum_{u != v} upper(C_{u->r}),
            rhi - sum_{u != v} lower(C_{u->r})].          (1)
```

Define the full feasible projection

```
P_v = I_v intersect intersection_{r incident v} D_{r->v}. (2)
```

**NS1(a), exactness.** On a feasible base problem, every directed set in
(1) is exactly the indicated subtree projection, and P is exactly the
global feasible projection of that variable. In particular, it contains
every value in its interval, not just its endpoints. Conditional on removing
one pool factor, the variable-side subtrees at its distinct neighbors are
independent, with exact projections `C_{v->pool}`.

*Proof.* At a variable, different factor branches intersect only at that
variable, so a value extends to their union iff it extends to all of them
and belongs to I. At a factor, different child-variable subtrees are
disjoint. Their sums attain every point of the interval from summed lower
endpoints to summed upper endpoints: start at the lowers and distribute
any required increment among their interval capacities. A parent value t
extends iff `[t+sum lower,t+sum upper]` intersects `[rlo,rhi]`, which is
exactly (1). Induction on each directed subtree proves the formulas.
For (2), merge all factor branches at a fixed variable value. Other
components can be filled using base feasibility. Removing a factor in a
forest leaves its distinct neighbors in distinct components, proving the
last statement. QED.

**NS1(b), two-pass work and infeasibility.** First root every nonconstant
component at a variable and compute messages toward its root. Empty child
intervals make that whole component infeasible; do not form sums of empty
endpoints. A nonempty root intersection is necessary and sufficient by
the preceding induction. Check every isolated factor against `0 in R`.
Thus one upward pass decides global base feasibility, including components
with no products. If any base component fails, return all flags false.
Otherwise a preorder pass computes all reverse messages and all P.

At a high-arity factor, assemble prefix/suffix sums of incoming lower and
upper endpoints. Each leave-one-out sum in (1) then takes constant work.
At a variable, assemble prefix/suffix intersections, anchored by its own
finite I. The empty intersection identity may be symbolic all-real; no
infinite subtraction is performed. In the native model variables have
degree at most two, so these intersections also have an immediate
constant-size implementation. An upward row scan and a downward complete
prefix/suffix scan cost `O(degree(r))`, not squared degree. All factors
are scanned a constant number of times. Total work/storage is linear in
the supplied incidence data. Every directed endpoint used numerically is
finite after the initial terminal clipping; leaf rows simply send R.

Unary, equality, proper range, degree-zero, isolated-variable, empty-attribute,
singleton and signed-value cases are covered by the same argument. In a
feasible base system no directed subtree projection is empty. Terminal
clipping remains exact in the cavity proof: it was implied by initial
fibers in every full solution, and is now part of the fixed factor system.

## NS2. All singleton decisions in linear total work

**Candidate NS2.** With the literal NS0 model and physical forest promise,
after the one NS1 computation the exact flags are:

```
flow e:      for every k, g_ek belongs to P_ek;
pool p_lk:   for every e at l, g_ek belongs to C_{ek->pool(l,k)},
             and sum_{e at l} g_ek = M_lk;
affine-only: true.
```

These rules apply only if the complete base cutoff slice passed. A failed
box, x-row, cutoff, constant row, or component makes **every flag false**,
including affine-only and empty-star labels. An empty pool star passes
precisely when its already checked equality has M=0.

*Proof.* A flow action fixes one variable in each independent attribute
network. Its fixed value extends exactly when it lies in that variable's
full projection P. Attribute witnesses can be chosen independently and
combined because their only shared data are the fixed xbar. A concentration
action fixes an entire star at one pool factor. Necessity of all cavity
memberships follows by restriction; necessity of the star sum is the pool
row. Conversely, the memberships give extensions into each variable-side
branch. Those branches are disjoint by the forest property, so these
extensions can be combined. Their specified root values satisfy the
removed pool row by the sum test. All other components and attributes
reuse any base solution. An affine-only action adds no lift equalities;
it is feasible exactly when the base slice is. Every forcing query is a
restriction of that base slice, proving the all-false rule. QED.

Each product is inspected once in the flow tests and once in the pool
star tests. Each original label incurs constant output work, including
labels without products. All degrees of all pool stars sum to q, the
number of product lifts. Hence the total decision work is `O(H+n)` after
including the `O(H)` initial evaluation/message computation. A path of
arbitrary depth and many pools/products needs no extra hub/private-product
promise. Constant physical-flow economics is essential to replacing
conditional cost functions by scalar feasible intervals.

This is not a general theorem about arbitrarily labeled forest variables:
forcing several separated nodes in a tree can create joint conditions
that their independent projections miss. Here each multi-node action is
exactly one factor star, and each cross-attribute action has one node in
each independent attribute. It is also not a linear-time algorithm for
arbitrary subsets of passing labels; see NS5.

## NS3. Exact T5 meaning and restricted future objective ceiling

**Candidate NS3.** A true flag is sound and complete for a common cutoff
witness with this fixed xbar, over every original box C contained in B,
containing xbar, and unchanged outside this *one* selected coordinate i.
Every nonempty slice has the same objective `vbar=v(xbar)`; its exact
minimum is vbar, otherwise `+infinity`. If `Lcert<=L(B)` is a certified
lower bound for the current relaxation optimum, every future sequence
of relaxation-sound OBBT updates restricted to i satisfies

```
L(B) <= L(C_t) <= vbar,
0 <= L(C_t)-L(B) <= vbar-Lcert.                         (3)
```

If xbar is the original projection of a certified current LP optimum,
then every true singleton flag certifies zero objective improvement for
that singleton's allowed future sequence. The same point need not witness
different true flags; their union is not licensed. A nonzero ceiling only
authorizes an epsilon screen when its actual value meets that tolerance.

*Proof.* Let C_i fix coordinate i to xbar_i and leave other bounds at B.
This is the smallest box in the comparison collection and belongs to it.
At xbar the McCormick interval of a product touched by i collapses to its
graph value; untouched product fibers remain I. Fixed unary/affine rows
are unchanged. Thus the slice on C_i is exactly F({i},xbar). McCormick
lifted monotonicity gives inclusion in the relaxation on every containing
C. Necessity follows by taking C=C_i. This proves the common-witness
equivalence directly, rather than inheriting NB3. The objective is constant
on each slice since all original coordinates remain fixed.

Choose a successful slice lift. If a current box contains xbar and differs
only on i, that lift is cutoff feasible in it. Every permitted bound update
retains the projection of every cutoff-relaxation feasible point, hence
retains xbar. The same lift is feasible after rebuilding. Induction proves
persistence; minimization and lifted monotonicity give (3). The gap to a
certified current optimum is zero. This is the existing T5/primal-persistence
argument specialized to this computed batch, not a new persistence theorem.
QED.

Fixed rows, unselected bounds, lift restrictions and the objective remain
unchanged. A later cutoff is allowed only if it stays at least vbar.
New cuts, whole-block hulls, different formulation/aliases, or tightening
other inputs require another argument/check. Relaxation-sound here means
preserving *relaxation* projections; arbitrary original-valid deductions
can remove these nonphysical witnesses. Integer rounding is allowed only
when xbar is integral on every selected coordinate that is rounded (and
other relevant integer rows are checked). Lifts remain continuous.
Indeed, if an integral xbar_i lies between the unrounded support bounds,
it also lies between their ceiling and floor, so the persistence induction
survives that rounding. A fractional selected xbar has no such guarantee.

Failure is only failure of this supplied fixed-input witness class. It is
not evidence that an OBBT call is profitable, that another witness fails,
or that the actual OBBT trajectory is infeasible. Even a zero objective
ceiling says nothing about coordinate widths, useful dual/LVB information,
conditioning, other actions or search time.

## NS4. Acquisition, reconstruction, input bits and output costs

Let H count one plus **all raw listed variables, labels, bounds, rows,
attribute entries, objective entries and matrix entries** that must be
read, including explicit zero/repeated/canceling original-only coefficients,
unary restrictions and the supplied xbar. Let n count reported original
coordinates, q count products, and Lraw be the full binary encoding length
of this input, U and any supplied primal/lower certificate. Native IDs and
incidence lists are explicit indexed data; graph recognition uses a linear
traversal retaining multiedges. No sorting or general symbolic elimination
is required. Raw x-only rows can be evaluated in their stored order, even
with repeated entries. Coupled lift rows must be the stated native template;
recognizing unsupported additional rows is part of input checking.

Quality-balance RHS terms and terminal bypass terms are explicitly listed
in their attribute rows, and these repeated evaluation incidences count
in H. If an input instead compresses them into shared source-quality tables,
charge the expansion/evaluation incidences separately (for example one
term per source--pool-arc/attribute pair). The theorem does not bound this
work by the size of a compact source table alone.

**Candidate NS4(a), costs.** Reading, native contract checks, fiber/RHS/
objective evaluation, forest recognition, both message passes, all flags
and all lazy handles cost `O(H+n)` rational arithmetic/comparisons and
index work, and `O(H+n)` rational/index storage. This is a unit-cost
rational-arithmetic bound, not a linear bit or wall-time assertion.
Scanning explicitly dense attribute/source data is included in H, even
when its products later vanish. Post-substitution size cannot replace H
or Lraw. Finding xbar by optimization, obtaining an exact current optimum
or Lcert, and validating a supplied optimality certificate have their own
acquisition/certification costs. No free lower certificate is presumed.

**Candidate NS4(b), baseline and witnesses.** If the base passes, construct
one base primal in `O(H)` additional arithmetic, or validate a supplied
one in `O(H)` (and its own encoding length). For each successful fixed
query, reconstruct a full lift in `O(H)` arithmetic/output; one or a fixed
number of requested queries therefore retains total linear arithmetic.

*Construction proof.* Root a feasible component at a variable, choose a
value in its full P and descend using stored variable-to-factor intervals.
With parent variable fixed to t at row r, child sum must lie in
`[rlo-t,rhi-t] intersect [sum child lowers,sum child uppers]`.
The message proves this intersection nonempty. Choose its lower endpoint,
start children at their lowers, and greedily fill capacities to that sum.
Then descend. Each incidence is scanned once; no search/tolerance is used.

For a flow query, reroot its touched component in each attribute at the
forced edge variable and set it to g. For a concentration query, root at
the forced pool factor and set its neighboring variables to their g values.
Use their stored cavity intervals and descend away from this factor.
These values satisfy the root row by NS2. Other components/attributes can
reuse base values; a scan copying them still costs at most O(H). Rooting
and traversal can be iterative, with no bounded-depth assumption. Check the
completed point against every row of the declared relaxation, fiber, forced graph equality,
bound and cutoff in O(H). Baseline feasibility is independently certifiable
this way; optimality additionally needs its own certificate. QED.

A lazy handle stores the action label/type, success flag and a reference
to immutable input/messages/baseline, with target lists shared through the
native adjacency data. Handles for all n queries take O(n), not n copies
of the message data. Explicitly outputting n full q-entry lifts costs
`Omega(n*q)` scalar output; straightforward reconstruction costs O(nH).
Repeating the original n-vector in every full point costs another O(n²)
output. A shared projection avoids that repetition. Linear decision cost
does not hide either output convention or later reconstruction work.

**Candidate NS4(c), bits.** All arithmetic is exact over rationals. The
evaluated primitive data (fibers, finite row ranges, targets, objectives,
cutoff and lower certificate, and any supplied primal coordinates used)
have total encoding length Leval polynomial in H+Lraw: they are explicitly
listed sums of bounded-degree products of raw rationals. Let D be the
product of their denominators, so its **binary length**, not its numeric
value, is at most Leval. After preprocessing, message and traceback
operations use only addition/subtraction, min/max and comparisons. Their
values remain in `(1/D) Z`. Implement sums by binary additions. One
complete batch and a fixed number of reconstructions use O(H+n) such
operations; a deliberately loose bound on intermediate numerator length
is `O(Leval+H+n+log(2+H+n))`: along an arithmetic dependency path, each
addition/subtraction at most doubles the largest magnitude; min/max only
chooses operands. Initial magnitudes have O(Leval) bits. Flags/handles add
no rational magnitudes; separately reconstructing many queries repeats the
same per-query bound rather than feeding one solution into the next.

Normalized rational arithmetic, including gcd reduction and comparisons,
therefore gives polynomial bit time/storage in H+n+Lraw; actual index
storage has `O(log(2+H+n))` bits per word. At least Omega(Lraw) bit work
is needed merely to read the input. No bound in only a canceled numerical
slice's encoding is claimed. Supplied certificates with longer encodings
must have that length counted separately as well.

The arithmetic baseline `n` independently rebuilt exact native forest
repairs is O(nH). The present argument shares the same classical tree
information. It does not prove a lower bound against another shared
implementation, beat the strongest native bounded-flow baseline, or
establish savings after exact acquisition/checking and solver warm starts.

## NS5. Native noncomposition on a tree

**Candidate NS5.** Passing singleton flags do not license their union,
even on one pool, two terminals and one attribute.

Take two feeds with qualities 0 and 1, intakes `a0=1/4`, `a1=3/4`, and
total pool mass F=1. Concentration p and both outlet flows have unit
boxes. Supply `pbar=1/2`, `fbar1=fbar2=1/2`; demands may range over `[0,1]`
and terminal qualities are unrestricted. Source/intake capacities one
suffice; no bypass is required. Mass balance holds, M=3/4, and both
McCormick fibers are `[0,1/2]`. The relaxed lift `(3/8,3/8)` is feasible.
Use zero affine economics and cutoff U=1.

Each flow singleton forces its product to 1/4. The other product can be
1/2; thus both singleton flags pass. Full variable projections are
`[1/4,1/2]`. Forcing both flows instead requires product sum 1/2, which
contradicts M=3/4. The concentration star also forces both to 1/4, and
NS2 correctly rejects it by its sum test, although both targets lie in
their cavity intervals `[0,1/2]`. These calculations prove the example
and its exact singleton/joint outcomes. They show a fixed-input witness
boundary, not actual objective profit, original infeasibility, or any
algorithmic lower bound. All economics is zero, so no actual objective
gain is demonstrated or possible here.

## NS6. Cyclic correlations survive exact arc projections and star balance

**Candidate NS6.** Even **true** full variable projection intervals plus
pool-star balance do not suffice to extend NS2 to cyclic native graphs.
This example uses no purported tree/cavity messages on a cycle.

There are pools A,B,C and terminals 1,2,3,4. A connects to all four, B to
1,2, and C to 3,4. All eight physical outlet flows are 1 in boxes `[0,2]`.
Concentration boxes are `[0,1]` with supplied values
`pA=1/2,pB=7/10,pC=3/10`. Qualities 0/1 feeds have intakes

```
           a0      a1      F       M
A           2       2      4       2
B         3/5     7/5      2     7/5
C         7/5     3/5      2     3/5
```

All feeds can have bounds `[0,4]` and source capacities four. Each terminal
has physical demand two and exact quality 1/2, so its quality sum is one.
There are no bypasses. Use zero affine economics and cutoff one. Thus the
entire fixed projection, mass rows, demands and feed qualities are native.

The actual McCormick fibers are A:`[0,1]`, B:`[2/5,1]`, C:`[0,3/5]`.
One base lift is

```
wA=(3/10,3/10,7/10,7/10),
wB=(7/10,7/10),  wC=(3/10,3/10).
```

Terminal equalities eliminate B and C products as `wB_j=1-wA_j` and
`wC_j=1-wA_j`. Their pool equations give

```
wA1+wA2=3/5,    wA3+wA4=7/5.                            (4)
```

The A pool equation is the sum of these and imposes nothing further.
Its true full projections are therefore `[0,3/5]` for the first pair
and `[2/5,1]` for the last pair: each endpoint and every interior point
extends by its complement in (4), with the other pair unchanged. These
are exact projections, not merely propagated bounds.

Every A graph target 1/2 lies in its true projection. To fix an A first-pair
edge to 1/2 use 1/10 on its partner (and B values 1/2,9/10); to fix a
last-pair edge to 1/2 use 9/10 on its partner (and C values 1/2,1/10).
All these values satisfy their fibers. B/C graph targets already equal
the base lift, so their flow singleton flags pass as well. Thus all eight
outlet-flow singleton actions pass.

The A concentration action forces `(1/2,1/2,1/2,1/2)`. Its entries are in
all four **actual** marginal intervals and their sum is M_A=2. Yet its
first pair sum one contradicts 3/5, and its last pair sum one contradicts
7/5. Consequently no joint extension exists. Removing A's pool factor
leaves its first two neighbors connected through B, and its last two
through C. These are correlated branches; the exact product of their
one-dimensional projections loses (4). This proves precisely the failure
of a box-marginal-plus-star-balance extension. It does not refute bounded
circulation on cycles, another richer-message algorithm, or any claimed
complexity lower bound. It establishes no runtime or original-gap claim.

## Practical and contribution objections still open

The strongest candidate increment over NB3/R3/T5 is the complete linear
**all-singleton native decision and output contract**, using native action
supports on arbitrarily deep quality forests. General tree consistency,
native flow, primal filtering, conditional projections and witness
persistence are old. The local audit does not establish publication novelty.
This package was derived afresh; the native-model-bridge-r1 frozen package
being under review conveys no approval to these claims.

No evidence yet establishes that useful supplied projections pass often,
that the direct forest P-form survives a target solver's stronger rows,
or that checking is cheaper than its warm-started LPs and existing filters.
Already exact products make the flags trivial; propagation or original
physical face witnesses may be stronger. Acquisition and exact arithmetic
may dominate. A small ceiling is objective-specific and does not justify
discarding useful dual information. No solver integration or benchmarking
was attempted.

NB4's whole-pool/terminal convex hulls are **outside** the decision theorem.
After reconstruction one may separately check appropriate persistent support
decompositions, with all discovery/verification cost charged. Passing the
termwise screen alone gives no soundness or completeness for such stronger
hulls, and no linear all-query hull screening is asserted. Another xbar,
changed fibers/cutoff/rows, or union of successful labels needs a new check.
