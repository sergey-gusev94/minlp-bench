# Automatic margin-preserving PQ witnesses

2026-10-26. **PR0--PR6 and all supporting claims have two fresh full r2
mathematical passes and parent version reconciliation.** PR4's original-
integrality correction is included. See `REVIEW-RESPONSES.md` and
`../../reviews/ACCEPTED.md` for exact coverage. Only existing repository
sources were used.

The useful proposed contract is automatic construction and simultaneous
screening of every individual **whole-pool proportion block**, in
`O(H+P)` rational/index work and stored records. It works with arbitrary
explicit fixed affine coupling rows and cyclic pooling graphs. No residual
LP, flow solve, forest, supplied repaired proposal, or concentration-P
reformulation is required. A pool's path matrix is replaced by the unique
rank-one matrix with its old row and column sums. Most of this construction
is elementary and old: ratios, rank-one margins, sparse matrix products,
primal filtering and common-witness persistence. Publication novelty and
net practical savings remain unresolved.

The check is exact for these **prescribed margin-preserving patches with
the other pools' values unchanged**. Rejection does not exclude a better
movable-block witness, redistribution through other pools, or useful OBBT.
The selected coordinate set is an entire vector of source proportions at
one or more pools, not an individual proportion coordinate or all flows.

## PR0. Declared relaxation and inputs

For each pool `l=1,...,P`, explicitly supply nonempty source list `I_l`
and an outlet list `J_l`, possibly empty. Each pair `(i,j)` in the full
rectangle `I_l x J_l` has its own path variable

```
w_ijl = q_il y_lj.
```

The originals include the proportions q, nonnegative outlet flows y,
bypasses and any other affine-only coordinates. Path variables w are
continuous product lifts, not retained original coordinates. All boxes
are finite rational intervals. The q boxes lie in [0,1]. The y boxes
are nonnegative. Shared path occurrences use the same lift. Every q has
exactly these declared products, no additional nonlinear occurrence.
There are no selected squares, products between q coordinates, recursive
products, pool-to-pool composition, or second STP product description.
Other declared direct products are allowed only if neither factor is q;
their originals and lifts stay fixed throughout this construction.

The model includes the fixed affine identities

```
sum_i q_il = 1,           sum_i w_ijl = y_lj.            (PR0.1)
```

Every product has all four McCormick planes on its current factor boxes.
It may also have natural product bounds and immutable unary lift bounds.
All other restrictions are explicitly listed fixed affine rows, with
arbitrary signs, repeated entries, cross-pool coupling, equality/ranged
rows, and explicit fixed RLT rows allowed. The affine objective may have
arbitrary q/path coefficients; standard flow economics is a specialization.
Fixed affine-only activation coordinates are allowed as part of the
supplied point, with their relevant integrality interpretation declared.

The full raw model, its product/owner map, current boxes, an exactly
validated current cutoff point `zbar`, a fixed cutoff U, and a lower
certificate `Lcert<=L(B)` for this same current relaxation are inputs.
`zbar` need not be optimal or original feasible. Point/certificate discovery
and validation have their actual costs; no exact pair is claimed to be
available from a retained numerical campaign. Denote its objective by V0.
Baseline validation includes all original rows, bounds, product planes,
unary restrictions, fixed RLT rows and `V0<=U`.

Write R(C) for this declared relaxation rebuilt on input box C, and
`L(C)=min{v(z):z in R(C)}` before imposing the cutoff. A feasible point
with value at most U ensures that adding this cutoff leaves its minimum
unchanged. All uses of Lcert and L below follow this convention.

Only selected q bounds may change later. Other original boxes, immutable
lift/recourse bounds, fixed rows, objective, cutoff and product identities
remain fixed. Ordinary four-plane and natural-bound rebuilding is allowed.
New or changed nonlocal cuts, different hulls and bound-dependent RLT
coefficient changes are outside this contract. A fixed RLT row is checked;
its name is not grounds to drop it. An incompatible product/owner map is
UNSUPPORTED, rather than an infeasibility result.

Dense integer IDs and explicit owner/occurrence lists are assumed and
validated. Recognition from arbitrary OSiL/nonlinear expression trees and
equivalence to another frontend's relaxation are not supplied for free.
In particular this note does not claim that all seven files of the prior
static audit meet PR0. An eliminated proportion or an STP double expression
needs a separate adapter and proof. The retained `instance.py:build_pq`
provides a literal template; it was inspected, not imported or executed.

## PR1. Unique margin-preserving proposal and automatic box membership

At pool l write

```
F_l = sum_j ybar_lj,
m_il = sum_j wbar_ijl.
```

Nonnegative q/y boxes and McCormick imply `wbar_ijl>=0`. Summing column
identities gives `sum_i m_il=F_l`. If F_l>0, define

```
r_il = m_il/F_l,         what_ijl = r_il ybar_lj.       (PR1.1)
```

Replace the whole q vector by r and the whole w matrix by what. If F_l=0,
all outlets and paths are zero. Keep `r_il=qbar_il`, and leave the zero
matrix unchanged. This also covers an empty outlet list. The q simplex
remains valid in both cases.

**Candidate PR1.** The patch preserves every source-to-pool path total
and every pool-to-terminal path total. For positive throughput it is the
unique graph-exact patch with the same outlets and source-to-pool totals.
Every proposed proportion lies in its existing q box; every exact graph
target satisfies the new-input McCormick planes on B and on every smaller
q box containing r. Immutable path bounds still need checking.

Proof. Let q's interval be [a,b], y's interval [c,d], with c>=0, and let
their supplied values be q0,y0. One lower McCormick plane is
`w>=a*y0+c*(q0-a)>=a*y0`; one upper plane is
`w<=b*y0+c*(q0-b)<=b*y0`. Thus `a*y0<=w<=b*y0`.
Summing over outlets gives `a F_l<=m_il<=b F_l`; division proves box
membership for F_l>0. At zero throughput all y and w are zero, and the
old q vector is already in its box. For positive F,
`sum_j what_ijl=r_il F_l=m_il` and
`sum_i what_ijl=ybar_lj sum_i r_il=ybar_lj`.
Any graph-exact patch preserving m must satisfy `q'_il F_l=m_il`, proving
uniqueness. Graph membership on every containing factor box is immediate
from the defining product. Natural product range bounds follow too. QED.

Old fixed-input fibers are not immutable path bounds: changing q changes
the input at which the planes are evaluated. Requiring what to belong to
the old fiber can falsely reject a valid patch (PR-X1). Conversely an
explicit extra bound on w stays in force and can reject it (PR-X2).

This uniqueness has a narrow meaning. General MB witnesses may change
source-to-pool totals or use other pools as recourse. PR1 does not optimize
that larger class. If only one q coordinate may move, the simplex can
prevent the change that is possible when its whole pool vector moves.

## PR2. Conservation and economic invariance

All affine restrictions depending only on the preserved row/column totals
and unchanged coordinates have unchanged left-hand sides. This includes
standard source availability bounds (summing m_il over pools), pool
throughput bounds, outlet and terminal mass bounds, and fixed bypass terms.
The usual explicit pool-capacity RLT row

```
sum_j w_ijl <= C_l q_il
```

is satisfied after the patch when the checked mass bound is F_l<=C_l:
its new sides are `F_l r_il` and `C_l r_il`, with r_il>=0. This statement
concerns that declared fixed row; generic RLT is handled by PR3.

If the path objective coefficients have the form
`c_ijl=alpha_il+beta_lj`, and there is no direct q cost, then the patch
preserves objective exactly:

```
sum_ij c_ijl what_ijl
 = sum_i alpha_il m_il + sum_j beta_lj ybar_lj
 = sum_ij c_ijl wbar_ijl.                              (PR2.1)
```

Standard source purchase/arc cost plus terminal revenue/outlet arc cost
has this form, as in retained `instance.py:build_pq`. Arbitrary `cpath`
data in that same file need not have this property. It can be recognized
on each nonempty rectangle in linear work: choose i0,j0 and check
`c_ij=c_i,j0+c_i0,j-c_i0,j0` for every entry. The equality is sufficient
by defining alpha and beta accordingly. Conversely additive coefficients
pass it by cancellation. This is an elementary representation test, not
a new cost-decomposition principle. Empty matrices contribute zero.

Quality constraints generally do change. For a terminal/attribute row
with fixed coefficients gamma_ijk, the pool's delta is exactly

```
d_ljk = sum_i gamma_ijk (r_il ybar_lj-wbar_ijl).        (PR2.2)
```

The total terminal flow and bypass term stay unchanged. Every such delta
must fit the actual baseline row slack, including lower specifications
and equalities. No source-quality averaging argument alone proves this.

## PR3. One shared scan for all single-pool decisions

Let d^l be the full-coordinate difference produced by PR1 at pool l,
zero outside its q and w coordinates. These supports are pairwise
disjoint. Treat each immutable variable bound as a one-entry fixed row,
and the objective cutoff as an affine row. For a raw fixed ranged row r,
write its bounds as `[a_r,b_r]` (a side may be absent), baseline activity
`t_r`, and per-pool contribution

```
D_rl = sum_{v owned by l} A_rv d^l_v.                 (PR3.1)
```

Constants enter t_r, not D_rl. All fixed affine rows are included, even
ones already known to be invariant. Untouched nonlinear products remain
at their checked old point; touched products are graph-exact by PR1.

**Candidate PR3.** The prescribed single-pool patch is a valid current
cutoff witness exactly when

```
a_r <= t_r+D_rl <= b_r  for every fixed row r.         (PR3.2)
```

This criterion includes unary restrictions, original-only q rows, explicit
RLT, path costs and cutoff. Absent sides are omitted. The base is checked,
so a row with no terms from l needs no query-time examination. Thus
all P flags can be computed in one scan of all raw row coefficients and
at most one test per distinct row/pool incidence. Zero-throughput pools
have d^l=0 and pass, under the checked-baseline premise.

Proof. Every potential changed restriction other than the declared product
planes/natural bounds is an included fixed row. Its activity is exactly
t_r+D_rl by linearity. PR1 proves every changed product condition; other
products and coordinates are unchanged. Therefore the checks are necessary
and sufficient for this prescribed point, not merely sufficient row bounds.
For complexity, process each row using a P-slot timestamped accumulator and
a touched-pool list. A listed coefficient contributes to one owner's delta
or only the baseline. First touch initializes one accumulator; repeated or
canceling entries accumulate before its test. Reset by timestamps, not
by scanning P pools per row. Each touched pair charges to a raw occurrence.
All flags start PASS, and any failed row sets its touched flags FAIL.
Full source/raw input and bit qualifications are in PR6. QED.

An implementation may skip invariant rows after proving their invariance,
but this is not needed for the stated bound. No upper bound on row degree,
residual cycle rank, number of qualities or number of pools per row is
required. The saving is over separately replaying every complete model,
not over a native sparse patch replay using the same information.

## PR4. Exact joint patches, persistence and output

For any chosen pool set T, combine its disjoint coordinate patches:
`z^T=zbar+sum_{l in T} d^l`. Every touched product is exact at its new
original input, and every other product remains at its old input and lift.
The point is feasible exactly when

```
a_r <= t_r+sum_{l in T} D_rl <= b_r  for every r.      (PR4.1)
```

Thus the precomputed sparse D table is an exact affine description of
which **prescribed** joint patches pass; it is not an exact description
of all useful batches or the general MB feasible region. A binary pool
indicator s gives the compact test `a-t <= D s <= b-t`. Optimizing a
pool-selection objective over this binary system is a different task;
no cheap optimal selection algorithm or approximation guarantee is claimed.
Singleton PASS flags do not establish (PR4.1) for their union (PR-X3).

One selected set can be tested in O(H+P) work by a sparse multiply, and
its full point can be written in O(N) coordinate output work. Alternatively
return the immutable baseline, disjoint patches, row activities/deltas and
a selected-pool membership mask. A scalar coordinate lookup tests its owner
and returns its baseline or patched value in constant index/rational work.
Do not output P full N-coordinate vectors and call their cost O(H+P).

Let S be all q coordinates of the chosen pools, and let V_T be the checked
objective at z^T<=U. Its input is p^T. For every nested input box C contained
in B, unchanged outside S, and containing p^T, z^T is feasible: touched
products are exact, untouched envelopes do not change, and every fixed row
keeps its checked value. Any permitted cutoff endpoint update retains
p^T because it is the projection of this feasible cutoff witness. Induction
therefore proves, for arbitrarily many such restricted updates,

```
Lcert <= L(B) <= L(C) <= V_T,
0 <= L(C)-L(B) <= V_T-Lcert.                         (PR4.2)
```

This is the existing T5/MB common-witness proof specialized to the explicit
producer, rederived here to fix its scope. Under PR2 economics V_T=V0;
then its allowance is exactly the supplied baseline gap V0-Lcert. An
optimal certified baseline yields zero allowance when its patch passes.
This does not establish that skipping work improves search time or preserves
dual information. Strict nonpruning at a threshold needs the corresponding
strict margin; V_T=U is only feasibility at the cutoff.

Selected q values must be integral if integer rounding of those q coordinates
is also allowed. Other integrality routines, flow/path-bound updates,
branching, new cuts, changed cutoff and changed complement require fresh
verification. A full successful patch of every pool makes all declared PQ
products exact. If there are no other relaxed products and all separately
required original integrality constraints are satisfied, the patched point
is original feasible. A current LP-relaxed activation value does not supply
that integrality condition. Partial success can leave other pools relaxed.

## PR5. Boundary fixtures and strongest comparators

**PR-X1: new q can leave old fibers.** One pool, two sources/outlets,
all q/y nominal boxes [0,1], qbar=(1/5,4/5), ybar=(9/10,1/10), and

```
Wbar = [[1/5,1/10], [7/10,0]].
```

The point satisfies the q simplex, column sums and all four McCormick
planes. Its row totals are (3/10,7/10), so r=(3/10,7/10), and the patch is
`[[27/100,3/100],[63/100,7/100]]`. It preserves both margins. The first
old fiber is [1/10,1/5], so its new 27/100 target leaves that old fiber,
while satisfying every plane at the new input. Under the valid affine row
`sum_j W_1j=3/10`, a graph-exact patch at the old qbar cannot exist:
it would require 1/5=3/10. This row represents a fixed source total in
this one-pool fixture. The ratio patch satisfies it. Standard separable
costs remain unchanged. No new superiority over ordinary ratio repair
is claimed: PR1 is that direct cheap baseline.

**PR-X2: unchanged margins are not enough.** In PR-X1 add the immutable
path upper bound `W_11<=1/5`, or the terminal quality upper row with
source qualities (1,0), `W_11<= (2/9)y_1`. The old point satisfies either,
but its proposed 27/100 violates both. PR3 rejects it. Even a valid current
relaxation point and automatic q-box membership do not guarantee a valid
rank-one repair. An arbitrary objective can also change: minimizing W_11
increases its supplied-point value by 7/100, and cutoff 1/5 rejects it.
This is not a claim that this objective is standard pooling economics.

**PR-X3: individual patches need not compose.** Take two copies of PR-X1,
with one common fixed affine row
`W^1_11+W^2_11<=1/2`. Baseline activity is 2/5. Each pool patch adds
7/100, giving 47/100 and passing; both give 54/100 and fail. This is also
a terminal upper-quality row with the two first outlets feeding a common
terminal: total fixed flow is 9/5, quality cap 5/18, and both first
sources have quality 1 while second sources have quality 0. Use objective
zero and cutoff 1 solely for this noncomposition diagnostic. It supplies
no interesting objective-improvement hardness or speedup example.

**PR-X4: zero throughput and nontrivial proportion bounds.** At F=0 the
zero matrix and old q remain valid even though the ratio is undefined.
The checker also exercises boxes [1/5,4/5], positive outlet lower bounds,
signed quality coefficients, row equalities and repeated/canceling entries.
The general proof uses those bounds explicitly; unit-box fixtures do not
prove the nontrivial-box claim by themselves.

Strong comparators are the same margin projection plus sparse feasibility
replay, ordinary primal filtering, and the existing MB LP or an alternating
LP producer that may change margins. They can find witnesses this proposal
misses. For a single pool, all-proportion fixing converts the full slice
to an LP already covered by MB and by classical pooling alternating methods.
Calling that LP a new native oracle would repeat prior work. Native P
circulation does not prove feasibility in this PQ relaxation, and the
forest results need not apply to its coupled path rows.

## PR6. Complete arithmetic, encoding and output contract

H counts one plus every explicitly read coordinate, box endpoint, objective
entry, row/range, product definition, owner/occurrence entry and raw matrix
coefficient, including zeros, repetitions and cancellations. It includes
the full supplied point and every explicit validation operation. If a
compressed native format expands source/quality data, charge its actual
evaluation incidences in H too. N and P are at most H after counting every
coordinate and pool, including isolated ones. All identities and original
checks are charged before exploiting invariance. Foreign-name indexing,
expression expansion or certificate verification costs beyond these records
are extra, not free hash lookups.

With validated dense IDs, setup computes m,F,r and all disjoint patches in
O(H+P) rational/index work and stored scalars/words. Each old path entry is
read once for its margin and once for its target/difference. Product-plane
validation uses constant work per explicitly declared plane. To check
that each rectangle is complete without a dense universe over all pools,
use the supplied local dense source/outlet indexes and an array with one
slot per required rectangle entry; its total size is the number of declared
paths. Initialize and check each slot once. Invalid/missing/duplicate product
declarations are rejected before asserting the bound for valid inputs;
for malformed huge declared dimensions, compare their product with the
actual path-list length first and reject an impossible size without allocation.

PR3 uses one O(P) accumulator/stamp array, O(H) raw/source storage and at most
one stored D entry per actual row/pool incidence. Its work and storage are
O(H+P), including all P flags. Dense ID validation and timestamp counters
need O(log(2+H)) bits; counters can be represented exactly or reset after
a complete batch. Constant rows and absent sides are checked at baseline.
The union scan and one explicit witness each have the separately stated
cost. P full witnesses cost O(PN) output scalars. A lower certificate and
its verification have their actual input/engine costs even when all patch
objectives agree. No optimization engine is called by this patch algorithm.

Let Lraw be the full binary encoding length. Every computed margin is a sum
of input rationals; every positive F division creates one ratio of such
sums. Target/difference values multiply one ratio by one fixed y, and each
row/pool activity is a linear sum of these differences and q differences
times raw coefficients. Subsequent chosen unions only add subsets of these
stored deltas; no query is compounded into the next. A common denominator
for the raw inputs has O(Lraw) bits, and each sum's numerator adds at most
O(log(2+H)) magnitude bits. Multiplying through the at-most-P throughput
numerators gives a deliberately loose polynomial bit bound
O(H(Lraw+log(2+H))) for all reduced intermediates and full row activities.
The constant-depth products/divisions and linear sums therefore admit a
polynomial-bit implementation, with input/output bit reading charged.
This is linear rational/index work, not linear bit time, numerical stability,
or measured speed. Very small nonzero F is legitimate in exact arithmetic
but provides no floating-point conditioning promise.

The surviving practical hypothesis is that a native relaxation point may
already have enough terminal-quality slack for several of these coherent
whole-pool patches. This note proves neither that this happens often nor
that their V0-Lcert is useful. It identifies a test that can answer those
questions without first solving a repair LP or assuming a forest. A small
exact checker supports the algebraic boundaries; it is not a solver study.
