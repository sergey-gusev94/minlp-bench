# Automatic sparse economic repairs for PQ pooling

2026-10-26. **ER0--ER7 and every supporting claim have two independent
full mathematical passes for frozen r1, with parent version reconciliation.**
See `../../reviews/ACCEPTED.md` for coverage and the agreed stronger-baseline
qualifications below. Only repository sources were used.

The surviving useful contract is an automatic **sufficient** repair producer
for singleton source-proportion actions in a checked PQ representation.
One source-moment factorization supplies sparse donor corrections. The
producer replays their actual fiber, row and objective changes; it can use
only mass neutrality when exact quality neutrality is unavailable. It does
not solve the best fixed-input witness LP or classify every failed proposal.
There is no forest assumption, and path-flow economic coefficients can be
nonzero and nonseparable.

An important negative applicability finding comes first: all source-moment
columns have full column rank in every pool of the five selected retained
PQ files. Thus none admits a normalized null circuit for the **complete stacked
coefficient signature** used by the strong producer below. This makes exact quality neutrality a
restricted supporting result, not the proposed practical default. The
slack-aware variant omits selected moments from the preserved signature,
then checks all affected raw quality rows. Its pass frequency, baseline
acquisition cost and solver value remain unmeasured.

The construction is an automatic sparse instance of existing T3 equality
recourse and T5 common witnesses. Nullspace corrections and basis exchange
are classical; a directly relevant retained antecedent is Liberti--Pantelides
(2006), Section 3.1. The proposed increment is the complete PQ producer and
its charged batch interface. No publication-priority claim is established.

## ER0. Native model, representation and input

There are sources i, pools l, terminals j, and K conserved linear attributes
with rational source values C_ik. No pool-to-pool arcs occur. A pool has
s_l listed sources and t_l listed outlet arcs, and one distinct direct
product path variable for every source/outlet pair:

```
W_ilj = q_il * y_lj.
```

Within a pool the path table is rectangular; a missing physical path cannot
be filled with an unrestricted fictitious variable. A declared zero path
can be represented by its zero bound and is then checked. Parallel outlet
arcs can retain separate coordinates and table columns. All boxes are
finite rational intervals. Source proportions and flows are nonnegative,
with `sum_i q_il=1`. There is one shared continuous W for each declared
product; no recursive products, second product descriptions, aliasing to a
different product, or further q-products are silently omitted. Products
have the ordinary four McCormick planes on the current input box B,
intersected with all immutable unary path bounds/restrictions.

The original projection x consists of q, outlet flows y, bypass flows b,
and declared affine-only coordinates. W are the product lifts, not also
fixed original coordinates. This differs from fixing every OSiL variable.
The native fixed rows include:

- column mass `sum_i W_ilj=y_lj`;
- source, source--pool and pool capacity rows in path row sums
  `T_il=sum_j W_ilj`, possibly shared across pools;
- terminal demands and quality ranges, with quality masses
  `sum_li C_ik W_ilj` plus the fixed bypass contributions;
- optional ordinary PQ capacity RLT `T_il <= P_l q_il`;
- all declared original-only affine rows and fixed unary path restrictions.

Other explicitly listed affine rows in `(x,W)` can be retained by the full
raw delta audit in ER2/ER4. They need not have the native shape. Their work
is charged by their actual touched-column incidences. Extra nonlinear
relations or a box-dependent stronger hull require a separate checked
contract; this package does not certify ignoring them. The source labels,
product occurrences and all row roles are supplied and verified against the
raw rows. Recognition from arbitrary expressions or from model names is
not free.

The objective is arbitrary fixed affine

```
v(x,W)=v0(x)+sum_ilj c_ilj W_ilj,
```

including nonzero and nonseparable c. Supply an exactly feasible current
rational point `(xbar,Wbar)` of value Vbar, a fixed cutoff `Vbar<=U`, and
`Lcert<=L(B)` for the same current cutoff relaxation. These must be acquired
and validated, with their actual costs. Lcert need not match Vbar.

Every q singleton means **all** its declared products, one complete table
row. Original variables stay at xbar during repair. Bounds are allowed to
change later only on that selected q coordinate. An empty-support q label
needs no path patch. All integrality conditions require separate witness
checks; the main contract concerns continuous source proportions.

At xbar, denote each checked old product fiber by `[L_ilj,H_ilj]`. It is
computed directly from the four planes and immutable bounds. Fixed-row
activities and their lower/upper slacks are cached once. Never replace a
raw row by an unverified sparse subset merely to obtain this model.

## ER1. Compile sparse normalized source circuits

Fix a pool; suppress l. Choose rational signature columns `a_i` in `Q^d`,
with **first component one**. A useful strong choice is `(1,C_i1,...,C_iK)`.
A cheap default is just `a_i=(1)`. Selected attributes can be kept between
these extremes. More general checked signatures may include arbitrary
terminal-row coefficients. Their construction and encoding are charged.
No assertion that the full quality matrix has low rank is required.

Let A have columns a_i, rank r, and independent column basis B. Compute
coordinates `a_i=sum_b beta_bi a_b`. A source is a coloop if deleting its
column lowers rank. For every noncoloop i, the following procedure supplies
`h^i` satisfying

```
A h^i=0,   h^i_i=1,   |support(h^i)|<=r+1.              (ER1.1)
```

For i outside B, set `h_i=1`, `h_b=-beta_bi`. For a basis column b, choose
any nonbasis i with `beta_bi != 0` and set

```
h_b=1, h_i=-1/beta_bi,
h_a=beta_ai/beta_bi  for a in B, a!=b.                  (ER1.2)
```

Drop zero entries. The basis expansion proves both identities. If no such
nonbasis i exists, all other columns lie in the span of `B minus {b}`, so
b is a coloop. Conversely a nonzero coefficient expresses b through i and
the other basis columns. This proves completeness of detecting normalized
null directions, **without** completeness for fiber-constrained repair.
Signs are unrestricted: convex donor weights are not assumed to exist.
A very large coefficient is allowed and charged at its actual bit length.

One exact elimination with stored column coordinates costs `O(d*s*r)`
rational operations and `O(d*s+s*r+r^2)` stored rationals under an explicitly
dense signature convention. A scan of the nonbasis coordinates finds all
basis witnesses and circuits in `O(s*r)` additional work/storage. Rank-zero
signatures cannot occur for nonempty pools because their first row is one.
The empty-source/empty-outlet cases are checked before this procedure.
Choosing an alternative circuit to improve bounds can require further
optimization; the procedure does not hide that task.

Mass-only signatures have r=1: if s>=2, every source has a two-row circuit
`e_i-e_donor`. Every source then has a proposal even if the full source
quality matrix has full column rank. A coloop with a nonzero required patch
is UNCLASSIFIED by this producer, not declared infeasible in the full slice.

## ER2. Checked singleton repair, with exact economic drift

For candidate i define the target error on its entire outlet row,

```
d^i_j = qbar_i*ybar_j-Wbar_ij,    tau_i=sum_j d^i_j.
```

If all errors are zero, the old point already supplies this singleton
witness and no circuit is needed. Otherwise obtain h^i from ER1 and propose

```
W^i_rj = Wbar_rj + h^i_r*d^i_j  for r in support(h^i),
W^i_rj = Wbar_rj                 elsewhere.             (ER2.1)
```

All other pools and xbar are unchanged. The selected row is exactly
`qbar_i*ybar_j`. Every correction preserves each outlet column sum because
`sum_r h^i_r=0`. A signature attribute k is preserved separately at each
outlet because `sum_r C_rk h^i_r=0`. Omitted qualities are checked, not
presumed neutral. Changed source--pool totals equal `h^i_r*tau_i`.

The acceptance test is complete for this **specified proposal**:

1. Check every changed W against its old fiber and immutable unary bounds.
2. Compute every affected raw affine-row delta from its actual coefficients,
   add it to the cached baseline activity, and check both row sides.
3. Compute and check

```
rho_i = sum_rj c_rj*h^i_r*d^i_j,
V_i = Vbar+rho_i <= U.                                  (ER2.2)
```

Untouched rows/entries retain their already checked baseline values.
In native rows one may evaluate the source-total change `h_r*tau_i` and
quality changes `(sum_r C_rk h_r)*d_j` instead of scanning all path entries,
provided the claimed row identity was checked in the raw input. Arbitrary
additional affine rows still receive their actual delta audit.

**Candidate theorem ER2.** On PASS this produces a full T5 common witness
for the selected q singleton, with objective V_i. A failed proposal is
UNCLASSIFIED: another circuit, nonneutral repair, other input, or general
T5 LP may succeed. Invalid baseline/model binding is INPUT INVALID or
UNSUPPORTED, rather than an action FAIL about an untested model.

*Proof.* The patched row has the required graph values. Unselected product
fibers and every fixed/unary affine row hold by the explicit checks; xbar
still satisfies its original bounds and original-only rows. Thus the full
point belongs to the smallest box obtained by fixing just q_i to qbar_i.
On this box each incident product envelope collapses to the graph and the
other fibers remain those of B. Lifted McCormick nesting gives feasibility
on every intermediate containing box. The cutoff check is explicit. QED.

Consequently any finite sequence of relaxation-sound directional or batch
updates restricted to this q_i retains the input and the same lift, and

```
0 <= L(C_t)-L(B) <= V_i-Lcert.                           (ER2.3)
```

Induct on updates: a feasible cutoff witness cannot be removed by a sound
support bound; after rebuilding, its containing-box feasibility applies
again. This is the existing T5 retention proof, not a new persistence
principle. A later cutoff at least V_i is also allowed. New cuts, branching,
other-coordinate/lift-bound updates, original-valid deductions that remove
nonphysical relaxation witnesses, and different hulls are outside scope.
A small ceiling bounds strengthening of this relaxation, not future dual
information, usefulness of pruning elsewhere, or solving time.

## ER3. When the repair preserves all native rows and economics

The useful additional **point check** is

```
Tbar_il = qbar_il * Ybar_l,   Ybar_l=sum_j ybar_lj.       (ER3.1)
```

For candidate i this is precisely `tau_i=0`. It is not implied by the usual
PQ inequalities `T_il<=P_l*q_il`. No extra RLT equality is silently added
to the current relaxation. If an actual formulation enforces this identity,
that different row must itself be represented and validated; if the point
fails the check, ER2 can still use the exact source-row deltas.

Under (ER3.1), every changed source--pool total is preserved, including
donor totals. Thus all source capacities, pool capacities and margin-based
PQ RLT rows hold automatically. Under the full quality signature all
terminal mass/quality rows are also preserved. Only fibers, any extra
nonpreserved rows and the objective need further work.

If path economics are separable within the pool,

```
c_ilj = alpha_il + beta_lj,
```

then `rho_i=0` under (ER3.1), even if the raw path costs are all nonzero.
Indeed the source term is `sum_r alpha_r*h_r*tau_i=0`, and the outlet term
is `sum_j beta_j*d_j*sum_r h_r=0`. Source feed prices, source--pool charges,
pool--terminal charges and terminal revenue have this usual form. Bypass
and affine-only economics stay fixed. For nonseparable costs ER2 uses the
actual rho; no zero-cost assertion is made. For any supplied decomposition
`c=alpha+beta+epsilon`, the exact drift reduces to
`sum_rj epsilon_rj*h_r*d_j`, which can be tighter than a norm allowance.

These identities are ordinary row/column potential cancellation and affine
elimination. Their role here is avoiding optimization of a nonconstant
raw path objective while retaining every quality constraint and checking
all bounds. If all source columns are coloops, nonzero full-moment-neutral
corrections cannot exist: a normalized null vector would contradict
independence. This is a limitation of this repair class, not a statement
that partial OBBT or arbitrary fixed-input repair is impossible.

## ER4. Complete acquisition, batch, output and bit costs

Let Hraw count every explicitly read indexed original coordinate, product,
row/bound, coefficient, objective entry, baseline field and provenance item,
including repetitions and zeros before combination. Expanded native row
coefficients or incidence evaluation that must actually be generated are
charged separately as Heval. H=Hraw+Heval. Finite certificate encoding is
part of the input; lower-certificate validation costs Ccert separately.
Reading a small substituted slice does not pay for a larger raw source.
External names require their actual indexing/string work. Arrays indexed
by dense integer IDs are the graph/index convention below.

Let p_l=s_l*t_l, p=sum_l p_l, and let Psi be the sum, over all tested
candidates, of the **actual affected raw affine-column incidence visits**
in ER2, including repeated visits to reused donor columns. Generic raw
rows give the sufficient arithmetic bound

```
acquisition + Ccert +
O(H + sum_l d_l*s_l*r_l + sum_l (r_l+1)*p_l + Psi).      (ER4.1)
```

The `(r+1)*p` term charges constructing every changed path value, its fiber
check and objective contribution. It is not automatically a bound for
multiply-incidental raw rows; Psi is essential. Generic additional rows
can make Psi as large as a repeated full-slice audit. This is a counted
producer, not an unconditional faster general LP method.

For the literal native PQ rows of ER0 with K explicitly checked conserved
attributes, cache all baseline source margins, global source usages, row
activities and quality masses. For each circuit compute its K signed
moment changes in `O(K*(r+1))`; compute tau once per candidate and all
source-margin changes in `O(r+1)`. At each outlet check its K quality
changes in `O(K)`, plus the changed fibers/costs in `O(r+1)`. This replaces
Psi by `O(sum_l (K*s_l*(r_l+1)+K*p_l+(r_l+1)*p_l))`.
If a quality range is absent it need not be evaluated. The displayed K*p
is a safe explicit expansion bound, not an input-size claim about compact
source-quality tables. Additional original-only rows cost once, since xbar
never changes. When every quality is in the preserved signature, their
changes are zero by the checked identities and this repeated K*p replay
is unnecessary; full point output can still replay the raw rows.

All singleton flags/values can be produced with shared baseline/signatures,
`O(sum_l s_l*r_l)` circuit entries, and p row errors. Changed entries may
be streamed and discarded. Storage is
`O(H+sum_l(d_l*s_l+s_l*r_l+r_l^2)+p)` rationals/words,
plus supplied certificate storage; no dense candidate-by-full-point table
is needed. A lazy handle is a baseline reference, one circuit and one error
row, with its checked scalar value. One fully expanded witness costs
`O(H+(r_l+1)*t_l)` arithmetic plus its actual output encoding and raw replay;
all expanded witnesses require their actual multiplied copy/output work.
No constant-time arbitrary access to an unmaterialized dense witness is
assumed.

For fixed K and mass-only circuits the native arithmetic term is linear
in the explicit path/evaluation size after the checked baseline is acquired.
This is not a claim that acquiring a good LP point or Lcert is linear, that
all proposals pass, or that the producer beats strong presolve or warm LPs.
With a full signature r can grow with source count and circuits may fail
at fibers; the formula keeps those factors.

**Bits.** Let L be the actual complete raw, expanded-signature, baseline,
cutoff and supplied-certificate binary encoding. Fraction-free elimination,
or reduced rational elimination with its determinant/minor bounds, gives
basis coordinates and circuits with polynomial bit lengths in L+H. Each
coordinate is a ratio of minors of a rank-sized rational submatrix after
clearing denominators; determinant lengths are polynomial by the product
bound and r! expansion. Ratios in (ER1.2) remain polynomial-size. Errors,
patches and row/objective deltas are finite sums/products of these rationals
and input data; there is no unbounded-depth recursive substitution. Their
encodings and exact reduced-arithmetic work are polynomial in L+H and the
explicit operation/visit counts. Near-linear **bit** work, numerical
conditioning, constant-size coefficients and free supplied proofs are not
claimed. Input reading alone costs at least its actual number of bits.

## ER5. One selected joint set with disjoint donors

Singleton patches cannot be combined without checking that other patches
do not alter selected target rows. A sufficient joint construction fixes
a source set S in one pool and chooses a donor set D disjoint from S whose
signature columns span every a_i for i in S. Choose for each i a circuit
supported on `{i} union D`. Apply their sum to the baseline. Each selected
row gets only its own error, so every target remains exact. Column/signature
moments remain preserved by linearity. If every selected tau is zero,
source margins and separable economics are preserved too. Audit the
**combined** fibers, every nonpreserved raw row and combined cutoff once.
On PASS this is a T5 witness for that chosen union, by ER2's proof.

Computing the donor representations and actual summed patch has its actual
factorization/incidence/output costs, bounded by summing the constituent
proposal construction before combining duplicates. This is not a maximum
batch-selection algorithm, and no feasible arbitrary union follows from
singleton flags. Different-pool patches do not overlap path entries, but
any nonneutral shared source/quality row and combined objective cutoff
still require their combined check. A common preserved-row claim must be
verified for the actual combined source data.

## ER6. Nonzero economics and a genuine residual original/LP gap

One pool receives sources of qualities `0,1/2,1`. Its proportions q are
unit-box nonnegative variables with sum one. It has three unit-box outlet
flows y_A,y_B,y_E and all nine direct paths W_ij=q_i*y_j, with unit-box
path bounds and ordinary McCormick rows. A and B each have demand one,
with bypasses b_A,b_B in [0,1], of qualities zero and one respectively:

```
y_A+b_A=1, y_B+b_B=1, y_E=3/5;
(1/2)W_1A+W_2A <= 1/4;
(1/2)W_1B+W_2B+b_B >= 3/4.
```

E has no quality specification. Source usages and pool throughput have
upper bound three. Include all column mass rows and ordinary PQ capacity
RLT `sum_j W_ij<=3*q_i`. Bypass usages are included in the corresponding
source limits. Every path has cost one, each bypass cost two:

```
v=sum_ij W_ij+2*b_A+2*b_B = 13/5+b_A+b_B.
```

Set U=7/2. This is ordinary separable path economics, not a constant-zero
objective. No row fixes any q or either constrained outlet to an interior
value. The E demand is a legitimate fixed affine row, stated explicitly.

**Same-current-LP lower certificate.** Define
`p=(1/2)q_1+q_2`, `t_j=(1/2)W_1j+W_2j`. Unit-box McCormick gives
`q_i-W_ij>=0`. By simplex and column mass,

```
t_A-(p+y_A-1) = sum_i (1-C_i)(q_i-W_iA) >=0,
p-t_B = sum_i C_i(q_i-W_iB) >=0.
```

Add these two identities to the two nonnegative terminal quality slacks,
`1/4-t_A` and `t_B+b_B-3/4`. Their sum is `b_A+b_B-1/2`.
Thus Lcert=31/10. It is attained at

```
q=(1/2,0,1/2), y=(3/4,3/4,3/5), b_A=b_B=1/4,
W_0=(1/2,1/4,3/10), W_1=(0,0,0), W_2=(1/4,1/2,3/10).
```

All boxes, four planes, capacities and RLT rows hold; hence the current LP
optimum is exactly 31/10, not an inference from the nonlinear optimum.

Now supply the slightly suboptimal but feasible current point

```
q=(1/3,1/3,1/3), y=(7/10,7/10,3/5), b_A=b_B=3/10,
W_0=(13/40,1/8,13/60),
W_1=(1/4,1/4,1/6),
W_2=(1/8,13/40,13/60).
```

Its row sums are all 2/3, equal to q_i*sum_j y_j. Its value is Vbar=16/5,
and both terminal specifications hold at equality. The full signature
columns `(1,0),(1,1/2),(1,1)` have rank two. For the middle-q action,

```
h=(-1/2,1,-1/2),
d=(-1/60,-1/60,1/30).
```

Patch by ER2. The middle row becomes `(7/30,7/30,1/5)`; the endpoint rows
become `(1/3,2/15,1/5)` and `(2/15,1/3,1/5)`. All old fibers hold. Every
quality, source margin and cost is unchanged, and the patch is nonzero.
The endpoint rows remain nonphysical at qbar. The resulting witness gives

```
L(C_t)-L(B) <= 16/5-31/10 = 1/10
```

for future middle-q-only updates within the stated contract.

**Original optimum.** Any original point has the single pool quality
`p in [0,1]`. For 0<p<1, the A/B quality and demand constraints imply

```
b_A+b_B >= max(0,1-1/(4p))
          +max(0,(3/4-p)/(1-p)).                        (ER6.1)
```

For p in [1/4,3/4], subtracting 2/3 from the right side gives
`(4p-1)(3-4p)/(12p(1-p))>=0`. Below 1/4 the second summand is at least
2/3; above 3/4 the first is at least 2/3. At p=0 or1 the opposite-quality
terminal needs bypass at least3/4. Thus original cost is at least49/15.
It is attained with `q=(3/4,0,1/4)`,
`y=(1,1/3,3/5)`, `b_A=0,b_B=2/3`, and all W graph-exact. Source and
pool limits and capacity RLT hold. Therefore

```
original optimum49/15 > witness16/5 > LP optimum31/10,
original/LP gap =1/6 > restricted-action ceiling1/10.
```

This is a nonphysical persistent witness strictly cheaper than every
original feasible point, while a real nonlinear economic gap remains.
The middle-q action can still move bounds or supply useful dual information;
no search-time saving follows. The fixture's one-dimensional algebra also
solves the original problem cheaply, so it is an application/strictness
boundary, not a difficult benchmark or performance comparison. The general
T5 LP could find the same or a stronger witness.

Both independent reviews identify a stronger certificate already displayed
here: the root optimum has q_1=0 and its complete middle-source W row is
zero. At that different original projection, T5 gives a zero ceiling for
the same middle-q-only future actions. This dominates the repaired point's
1/10 ceiling without further repair or optimization. Thus the nonzero
economic-gap fixture does not demonstrate an advantage over its own supplied
root primal. Also, the affine E demand fixes y_E=3/5; ordinary propagation
can collapse that factor box and remove the supplied unpatched suboptimal
baseline. The returned repaired point and the root optimum already have
graph-exact E products and survive this propagation. The frozen-box
derivation remains valid, but the unpatched baseline is not evidence of a
repair need remaining after that elementary preprocessing.

## ER7. Retained-model moment-rank check

`check_retained_rank.py` reads exactly the five PQ files already selected
in the native structure-fit audit: four spp files and Adhya2 PQ. It reuses
the audit's exact rational OSiL decoder and explicit product/simplex/outlet
maps, then verifies that each local source/outlet table is complete.
For each source column it forms the signature consisting of one plus
its **actual** coefficients on every terminal quality row relevant to that
pool's outlets. It performs exact elimination, replays every emitted
circuit if any, and checks the rank after deleting every source column.
Raw model hashes, pool/source/outlet/path indices, row/flow signature
locators, basis indices, ranks and coloop lists are in `retained-rank.json`.

| Selected raw file | Pools | Source-proportion labels | Noncoloops under complete terminal signature |
|---|---:|---:|---:|
| pooling_sppa0pq.osil | 10 | 62 | 0 |
| pooling_sppa5pq.osil | 10 | 110 | 0 |
| pooling_sppb0pq.osil | 17 | 174 | 0 |
| pooling_sppc0pq.osil | 30 | 362 | 0 |
| pooling_adhya2pq.osil | 2 | 5 | 0 |

Every selected pool has full source-column rank. Hence no nonzero uniform circuit h can annihilate that complete stacked
coefficient signature while having h_i=1. This rules out this compiled
all-coefficient circuit class, not every particular baseline-dependent
quality-neutral patch: an actual error d_j may be zero on some outlets,
and cancellations can depend on the specific d. Those possibilities are
not classified by stacked column rank. This does not exclude slack-aware
ER2 repairs, cross-pool cancellation, nonneutral source-margin/economic
changes, other bases of original coordinates, or low-rank quality models
outside the sample. It supplies no point or fiber, no claim about useful
PASS frequency, no source-quality equivalence across pools, and no complete
PQ-to-P adapter. The mass-only/default producer is not ruled out by rank.
The sample is deliberately bounded and selected from known retained
studies; it is not a prevalence estimate.

## Review coverage required

| Units | Required full independent coverage | Current |
|---|---|---|
| ER0--ER2 | Complete model/projection, circuits/coloops, proposal validity, row/cutoff audits, persistence and negative semantics | 0/2 |
| ER3--ER5 | Margin/quality/economic cancellation, generic/native costs, bits/output, chosen joint set and all boundaries | 0/2 |
| ER6 | Every fixture row/plane, current LP dual identity and attainment, genuine original optimum and action ceiling | 0/2 |
| ER7 | Exact parser dependency, maps/signatures, five-file numbers/ranks, raw identities and limited interpretation | 0/2 |

Author finite arithmetic checks supplement proofs and do not count as
independent review. Neither a local literature nonmatch nor this package's
positive mathematics establishes practical impact or publication priority.
