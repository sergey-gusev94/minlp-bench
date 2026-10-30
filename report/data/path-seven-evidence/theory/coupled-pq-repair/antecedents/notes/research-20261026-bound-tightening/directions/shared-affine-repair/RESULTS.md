# Dense shared affine repair: a compiler and a failed retained application

2026-10-26. **SR0--SR6 and every supporting claim have two independent
full mathematical/issue reviews and parent version reconciliation.**
The agreed dense-cache initialization clarification is applied; see
`../../reviews/ACCEPTED.md` for exact coverage and limitations. Only
repository sources were used; no solver or external service was invoked.

This investigation is **demoted to supporting work**. A shared exact
minimum-norm equality-repair compiler has a coherent acquisition and batch
contract, without a strict anchor, source-quality dependence or forest.
Its projection algebra is classical and already substantially present in
local work. Its dense preprocessing/memory can be expensive, and it does
not find a repair satisfying arbitrary inequalities when its one proposal
fails. On the exact retained Adhya2 point, every one of its five singleton
source-proportion proposals fails, including all three in the difficult
pool. There is no new useful ceiling on that real input.

This negative result is bounded: it rejects this particular compiler as
the next practical advance, not all affine repairs, different metrics,
other starting points or exact fixed-input LPs. The useful next obstacle
is finding an inequality-feasible repair cheaply; equality projection
alone has not supplied it. Publication priority and solver savings are
unestablished.

## SR0. Exact fixed-input slice and charged inputs

Use the existing T5 direct-product McCormick setting: one fixed original
input xbar in its finite rational box B, distinct direct product lifts,
bounded continuous affine recourse, all actual fixed affine rows, a fixed
affine objective and a cutoff U. A product has at most two distinct original
factor labels; squares contribute one distinct label. No recursive DAG,
unverified alias, extra nonlinear factor, changed hull or omitted row is
included. The original projection and residual recourse variables are
explicitly declared; named original-model path variables can be product
lifts only under a verified representation binding.

After substituting xbar, let z in Q^N collect **all** variable product
lifts and affine recourse. Keep every original-only row as a constant
check, and evaluate all four product planes, unary restrictions and raw
rows. Write the complete uncut slice as

```
E z = e,       A z <= b,       v(z)=v0+c^T z.            (SR0.1)
```

Only actual equality rows enter E. Every finite lower/upper side of a
nonequality row is kept with its proper sign in A, even when active at the
baseline. All finite residual-variable bounds are also included in A;
thus M, the number of inequality sides, is at least N when N>0. A ranged
row with equal finite endpoints is a true equality. Constant false rows
are rejected, not dropped. Raw duplicates, canceled coefficients and
zeros are read before normalization.

Supply and exactly validate one current cutoff-feasible rational zbar
and a lower certificate `Lcert<=L(B)` for the **same** relaxation, with
`Vbar=v(zbar)<=U`. Acquisition and certificate validation have their
actual costs. There is no strict inequality/slack premise and no claim
that obtaining these inputs is cheap.

For action i let S_i be the distinct product coordinates whose original
labels are selected. The fixed-input target differences are
`d_i=(graph(xbar)-zbar) restricted to S_i`. Every product incident to the
action must be present, including zero-error entries. Supports contain
valid distinct indices. For all singleton original labels, total support
size D is at most twice the product count; for arbitrary supplied batches
D is their actual listed total and can be larger. An original-only label
has empty support and retains the baseline witness directly.

The desired correction h satisfies

```
E h=0,       h[S_i]=d_i,       A h<=b-A zbar.            (SR0.2)
```

The compiler minimizes Euclidean norm only over the first two conditions,
then **checks** every inequality and the objective cutoff. It does not
solve a minimum-norm or minimum-cost problem over the full feasible slice.

## SR1. Obtain the exact nullspace projector within the claimed cost

For any full-row-rank rational matrix F spanning the true equality row
space, set

```
P = I - F^T (F F^T)^(-1) F.                             (SR1.1)
```

With zero equality rank take P=I. Standard exact multiplication shows
`P=P^T=P^2`, `E P=0`, and P u=u for every u in ker(E). Hence P is the
orthogonal projector onto ker(E), over real vectors as well as rational
ones. The inverse is valid since independent rows make `F F^T` positive
definite: its quadratic form is `||F^T t||^2`, zero only for t=0.

A direct rank-revealing elimination on an arbitrarily tall equality matrix
should not be assigned O(N^3) for free. The following explicit construction
obtains the stated raw-input cost without that assumption:

1. Form `K=E^T E` by outer products of each actual sparse equality row.
   Work is `O(sum_r deg(r)^2) <= O(N*nnz(E))`.
2. Eliminate the N-by-N K to obtain a row basis F. Over real vectors,
   `u^T K u=||E u||^2`, so ker(K)=ker(E). Their row spaces agree.
3. Form/invert `F F^T` and evaluate (SR1.1) with exact dense algebra.

Steps2--3 cost O(N^3) rational operations and O(N^2) rationals. All rows in
F are combinations of true equalities; active inequalities have not been
converted into equalities. Actual independent rows of E can instead be
used if acquired at their counted cost. The Gram construction is for
exact rational accounting and is not a numerical-conditioning recommendation.

Cache `T=A P`, `g=c^T P`, all baseline inequality slacks and Vbar. Sparse
row multiplication and dense initialization cost `O((M+nnz(A))*N)`,
including every M-by-N output entry. This complete dense cache, rather than an inverse oracle, is the
paid shared information.

## SR2. Singular principal Grams and unique minimum-norm equality repair

For one support S of size k, let R select those coordinates and put
`G=R P R^T=P[S,S]`. Solve the rational linear system

```
G lambda=d.                                            (SR2.1)
```

Ordinary rank-revealing elimination handles singular G. If consistent,
choose any particular rational lambda and set

```
h=P R^T lambda=P[:,S]lambda.                            (SR2.2)
```

**Candidate theorem SR2.** Equation(SR2.1) is consistent if and only if an
h satisfying `E h=0,h[S]=d` exists. When consistent, (SR2.2) is independent
of the chosen lambda and is the unique minimum-Euclidean-norm such h.

*Proof.* Let B0=R P. Since P is symmetric/idempotent,
`B0 B0^T=R P R^T=G`. For any matrix B0,
`ker(B0 B0^T)=ker(B0^T)` by its squared quadratic form; taking orthogonal
complements gives `range(G)=range(B0)`. A correction in ker(E) equals
P times itself, so its restricted vector belongs to range(B0). Conversely
a consistent lambda gives `E h=0` and `R h=G lambda=d`.

If two solutions differ by w in ker(G),
`||P R^T w||^2=w^T G w=0`, so their corrections coincide. If u is any
other equality correction with R u=d, then

```
h^T(u-h)=lambda^T R P(u-h)=lambda^T R(u-h)=0.
```

Consequently `||u||^2=||h||^2+||u-h||^2`, proving uniqueness and minimality.
No inverse of a singular matrix was used. All displayed systems and the
particular correction have rational solutions when they have real ones,
by exact elimination. QED.

If inconsistent, elimination supplies rational v with `G v=0` and
`v^T d!=0`. This proves no equality correction exists: every realizable
d lies in range(G), orthogonal to v. It certifies emptiness of the T5
slice with these targets under the actual equality system. The certificate
references the checked compiled projector; no raw-original-row Farkas
multiplier vector is promised free. Mapping to such an output, if required,
has its own discovery/encoding cost. Empty support uses h=0 directly.

## SR3. Check actual inequalities and obtain the existing T5 ceiling

For a consistent action, the compiled activity changes and objective are

```
Delta(Az) = T[:,S] lambda,
V_i = Vbar + g[S] lambda.                              (SR3.1)
```

Check every component of `Delta(Az)<=b-A zbar`, including all variable
bounds, and check `V_i<=U`. On PASS the point zbar+h is exactly feasible in
the complete smallest T5 box: all touched graph products are forced, all
untouched old fibers and affine recourse bounds hold, and every actual
fixed row/cutoff is checked. On inequality/cutoff failure return
UNCLASSIFIED. There may be a feasible correction of larger norm or better
objective. A failed minimum-norm proposal does not prove slice emptiness.
A malformed/infeasible baseline is INPUT INVALID; an unsupported relaxation
binding is UNSUPPORTED.

On PASS the existing T5 smallest-box/containing-box argument gives, through
any finite sequence of relaxation-sound updates restricted to that action's
original labels,

```
0 <= L(C_t)-L(B) <= V_i-Lcert.                          (SR3.2)
```

All other input/lift/recourse bounds, fixed rows, objective and cutoff stay
fixed; a later cutoff at least V_i is also permitted. New cuts, branching,
other-coordinate actions or a different hull invalidate this scope. Integer
rounding needs integral retained selected coordinates and any other
integrality actually enforced by the support routine. None is inferred
from a continuous correction.

The induction and persistence principle are existing T5/protected-witness
results. The compiler's increment is a concrete counted proposal producer,
not a new all-future theorem, a best-witness guarantee or solver-time bound.

**Active inequality boundary.** If the current point satisfies an inequality
at equality, its change must still be checked **one-sided**. With baseline
(w,y)=(0,0), no true equalities, w's forced change1/4 and the row
`-w-y<=0`, the correction(1/4,0) moves strictly inward and is valid. If one
instead makes that active row an equality, the correction becomes
(1/4,-1/4), violating y>=0. Such hardening can lose valid repairs, and its
inconsistency would not prove emptiness of the original slice. The baseline
need not possess a strict interior anchor.

Conversely, with the row `w-y<=0`, the same minimum-norm proposal fails,
while(1/4,1/4) satisfies the row and unit bounds. This realizes a direct
product target w=x1*x2 at x1=x2=1/2 and wbar=0. Thus even the simplest
coupled active inequality separates equality consistency from feasible
repair. Uniqueness and small norm do not solve that obstacle.

## SR4. Complete costs, output and exact encoding

Let H count all raw explicitly read original/residual variables, bounds,
rows, coefficients, products, factor-label occurrences, baseline fields,
objective/cutoff/certificate and provenance entries. Count zeros and
repetitions before normalization, plus every actual generated evaluation
incidence from a compressed native source. H is not the smaller post-
substitution matrix size. For strings rather than dense integer IDs, add
the actual indexing/string work. Let M be the complete inequality-side
count including residual bounds, n the number of reported actions,
`k_i=|S_i|`, and `D=sum_i k_i`. Cost to acquire the baseline and validate
the supplied lower proof is additional.

The complete arithmetic/index bound, for the explicit construction above,
is

```
acquisition + lower-proof validation +
O(H*(N+1)+N^3+n+sum_i k_i^3+M*D).                      (SR4.1)
```

Proof of cost. Normalization, substitution, full baseline checks and target
errors cost O(H+D). SR1 outer products cost O(HN), with the explicit N^3
algebra, and sparse A/c cache products cost O(HN). Every support Gram
requires k_i^2 indexed reads and at most O(k_i^3) elimination, including
consistency and a particular solution or left-null witness. The compiled
row audit and objective take O(M*k_i+k_i); M>=N>=k_i for nonempty supports.
An empty action has constant flag/handle work. These bounds cover all
n outputs and avoid a per-candidate full dense equality solve. They do not
bound the work of any omitted optimization call, since none is used.

Dense storage is

```
O(H+N^2+M*N+D+n)
```

rationals/words, including P, T, stored support solutions/handles and the
raw data. Elimination workspace for one k-by-k Gram fits N^2. Materialize
one requested primal by `P[:,S]lambda` in O(N*k+N), then replay the actual
raw rows in O(H), plus its actual original/residual output length. Printing
all n full vectors separately has its actual multiplied output/copy cost;
compact handles do not promise that dense output for free. Original-row
dual/Farkas translation and proofs larger than the supplied encoding remain
separate output contracts.

This can be worse than sparse native repairs or well-warm-started LPs. No
matching lower bound or guarantee against LP/factorization engines follows.
The compile cost is amortized only over an immutable fixed-input slice;
new original points, rows, bound-dependent coefficients or relaxation
versions need their actual cache rebuild/revalidation. Dense M*N storage
is a substantial practical objection, not an implementation detail hidden
by the word shared.

**Bits.** Let L be the actual total binary encoding of raw data, evaluated
coefficients, baseline, certificates and actual action/index lists. Each K
entry is an explicit sum
of products of raw equality entries, with polynomial encoding in L+H.
Exact fraction-free or reduced rational elimination has polynomial-size
minor/determinant representations for F, its Gram inverse and P. All
T/g entries are finite dot products with those rational coefficients;
each action's lambda is a ratio of minors of a submatrix of P after free
variables are fixed to zero. Its inconsistency witness comes from the
same finite elimination. Every intermediate/patch/activity/output has
polynomial encoding in L+H. The explicit operation counts therefore give
polynomial bit time/storage, with ordinary exact arithmetic, not the same
cubic or linear bit counts. Ill-conditioning or rescaling can make exact
coefficients large and numerical realization difficult; no floating-point
robustness or scale-invariant proposal quality is claimed.

## SR5. Bounded evaluation on the exact retained Adhya2 point

Use the frozen, independently reviewed RC package
`reviews/inputs/retained-certificate-acquisition-r1/`. Its declared LP has
33 continuous coordinates, all37 raw affine rows, all80 McCormick planes,
eight explicit column equalities and five pool-capacity RLT inequalities:
130 rows with bounds separate. RC supplies an exactly checked primal and
raw-row lower certificate at `L=Vbar=-13220/23`, a rational original
incumbent/cutoff, and a proved original optimum strictly greater than L+6.
The original-gap theorem is an explicit **dependency on reviewed RC**,
not newly proved here from a numerical record.

The source is the exact raw
`research-20261002-convexification/experiments/campaign-v1/snapshot/original-osil/pooling_adhya2pq.osil`,
SHA256 `f56e0798ae4f647edb84702cf6abfc1dd84cda514bcf81a693ae21d6c0acb9ed`.
The coefficient/point JSON identities are recorded in `retained-evaluation.json`.
`check_retained.py` independently rebuilds every declared row from the
source-hashed exact decoder and verifies equality with the full130-row
JSON, all bounds/objective, baseline/cutoff and the raw dual identity.

Fix raw originals0..12 (five q, eight outlets); residuals are all20 W at
raw13..32. Every raw nonlinear definition is independently checked to be
the single path product `W_(i,j)=q_i*y_(pool(i),j)`. Pool P has sources0,1;
pool Q has sources2,3,4, each with four outlets. No omitted residual
variable or row is inferred from a tiny post-substitution graph.

There are ten true equality rows including two constant simplex checks;
nonconstant equality rank is8 (the actual column mass rows). There are160
inequality sides including W bounds. Every one-sided active quality,
source/pool RLT and McCormick row stays an inequality. All five singleton
supports contain all four declared products, even the zero-error A/C fields.
The checker verifies cached A*P column evaluation against direct A*h and
then checks the proposed full raw vector independently.

| Selected raw q | Pool | Proposed objective increase over L | Result |
|---:|---|---:|---|
|0|P|415/23|UNCLASSIFIED: raw18/raw34 violated|
|1|P|415/23|UNCLASSIFIED: raw18/raw34 violated|
|2|Q|1925/1587|UNCLASSIFIED: negative W28, raw20/raw29/raw34 and fiber violations|
|3|Q|-7215/529|UNCLASSIFIED: raw18/raw20/raw29 violated|
|4|Q|-160/69|UNCLASSIFIED: raw20/raw29 violated|

Raw indices are zero-based source indices, not displayed suffixes. Negative
proposed objective increases are possible because those proposals are
infeasible; they are not valid improvements or contradictions to the exact
lower certificate. In particular q2's value lies below L+6, but its negative
W28=-25/138 and other violations prevent a common witness. None of the
five outputs licenses an objective-loss ceiling.

The block column structure makes the computed minimum-norm correction
especially transparent: each selected path error is split equally with
opposite sign among the other sources of that same pool/outlet. The exact
full source-moment columns in Q have full rank, but no such dependence was
needed to form P. The failure comes from actual one-sided quality/fiber
restrictions. P's canonical whole-pool repair already gives a zero-ceiling
certificate under the different PB action/projection contract; this compiler
does not improve it. General T5 optimization or a different proposal can
still succeed. No such optimizer was run here.

An earlier possible synthetic extension of ER6 was deliberately not used
as impact evidence. Its stronger supplied root point already has q_middle=0
and W_middle=0, hence a zero T5 ceiling for the same selected label. Changing
the original point/proposal without comparing that stronger reservoir would
be a misleading practical comparison. The retained same-point failure is
the decision-relevant evidence in this investigation.

## SR6. Contribution and next research decision

Existing local theory already supplies orthogonal rational projectors,
affine retractions, arbitrary checked equality recourse, and T5 persistence.
This package adds one exact batch compiler and a complete charged interface;
it does not add a new projection, repair principle or common-witness class.
Its proposed practical role was to remove a supplied right inverse/strict
anchor on general coupled rows. It removes that algebraic acquisition
premise but does not remove the harder inequality-feasibility obstacle.

The tested real point has a certified unresolved nonlinear gap and all three
relevant Q proposals fail. This is sufficient to demote this particular
compiler as the next practical target. It is not a complexity lower bound
for other repair producers or evidence about model prevalence. A useful
successor must exploit actual one-sided row slack/structure to find a
feasible repair and pay for that discovery; another generic norm selector
alone would not settle the practical objective.

All SR0--SR6 proofs, examples, costs, source binding and negative evaluation
need their own independent full pair. Neither author exact checks nor a
source/value audit count as either mathematical review.
