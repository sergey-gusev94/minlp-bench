# Exact dyadic production and rational bit ledger

2026-10-27 UTC. **AUTHOR support, CANDIDATE 0/2 fresh independent
nonauthor full reviews.** Root supplied coauthor input. This support is
part of the proposed ellipsoid/resource theorem's later review scope; it
is not a review or acceptance of that theorem. No evolving nonnegative-fee
main proof was read for this revision. No earlier source, diagnostic,
validator or shared ledger was changed.

The fixed input to this derivation is the [frozen heterogeneous-band
scout](../heterogeneous_bands_frontier/scout.md), SHA256
`a7b4dbcf91b3b994243e0e80748c80d199a68d036a626f93a78def2fa7d6d32f`.
Its original nonnegative factors, affine pair scopes and exact weighted
upper row are retained. The authorized fee change uses the ENTIRE frozen
[zero-fee addendum](historical/zero-fee/addendum.md), SHA256
`e355876403f67bb8671d51cc8eaac97c6118fad71e2121179f3632ab2978c49c`.
It allows c_i>=0 and replaces the positive-fee lower-scale initialization
by the ordered rational rule below. The earlier 391-line positive-fee
support is preserved [unchanged](historical/positive-fee/support_bits.md)
at SHA256 `174302f7e7d97ee4c501337075e71314e40acbacdbc51ac2582f302c3701564c`;
that copy was checked before this file was edited. This support spells out
the rational producer and output arithmetic; it does not replace the main
dynamic-programming or original-domain coverage proofs.

## 1. Explicit input and bit convention

The original model is

```
G(x,z)=G0(x)+sum_i c_i z_i,
G0(x)=sum_i a_i(x_i-t_i)^2
      +sum_e w_e(p_e x_(i_e)+q_e x_(j_e)-r_e)^2,
off: (x_i,z_i)=(0,0),
on: z_i=1, ell_i<=x_i<=u_i,
sum_i d_i x_i<=b.
```

All data are explicit binary rationals; `a_i,d_i>0`, `c_i>=0`,
`0<ell_i<=u_i<infinity`, and `w_e>=0`. Pair endpoints are distinct,
with one record for each listed unordered pair. Pair coefficients and
residual offsets may have either sign or be zero. Delete zero-weight
records. Every positive-weight pair's scope is conservatively covered by
the supplied objective-graph decomposition even when a coefficient is zero
or assembled quadratic coefficients cancel. No hypergraph, negative local
factor, negative activation fee, equality resource, second resource or
private recourse is included.

Let I be the complete binary input length, including tolerance
`0<epsilon<=1`, graph and supplied decomposition. Write m for n plus the
number of retained pair records. The nice-decomposition construction and
its correctness belong to the main proof; its explicit size is charged.

For a rational P/Q with Q>0, its height below means the total binary
length of signed numerator and denominator, after reduction if desired.
Arithmetic claims refer to bit operations, not unit-cost operations on
unbounded numbers. A product denominator may have a large numerical value
while its height is the sum of its factors' heights. That product is never
used as a state count or a loop limit.

## 2. Early branches, objective scale and exact center

First handle n=0: no valid pair record then exists, the empty tuple has
cost/resource zero, and the original problem is feasible exactly when
`0<=b`. For n>=1, b<0 is infeasible because each d_i and native x_i is
nonnegative. If b=0, strict positivity of d_i and ell_i forces all-off;
return beta=Uhat equal to its exact original value C0 below. These branches
need neither an inverse nor dyadic brackets. Fees may vanish without
changing this forced-all-off argument.

For b>0, all-off is an original feasible point. Its ORIGINAL value is

```
C0=G0(0)=sum_i a_i t_i^2+sum_e w_e r_e^2.
```

If C0=0, return that exact zero optimum; nonnegativity proves its lower.
Otherwise put UB=C0. A positive LB or another exact zero branch will be
produced after computing the center. Do not use min_i c_i as a positive
scale: it may be zero. No objective constant or benefit translation is made.

For each retained pair let v_e have its two specified coefficients in
their original coordinates. Form

```
K=diag(a)+sum_e w_e v_e v_e^T,
h=(a_i t_i)_i+sum_e w_e r_e v_e,
C0=sum_i a_i t_i^2+sum_e w_e r_e^2.
```

Thus `G0(x)=x^T Kx-2h^T x+C0`. In particular nonzero residual offsets
contribute to BOTH h and C0. A pair with both coefficients zero can still
contribute its nonnegative constant. Positive unary a_i make K SPD.

Let Delta0 be the product of all original rational coefficient
denominators. Its height is O(I). Products of at most three input
coefficients occur in K, h and C0; therefore Delta0^3 clears their
denominators. The resulting integer entries have polynomial height in I:
summing explicit terms adds only the logarithm of their number to a
common-unit numerator bound. Forming the matrix and vectors is polynomial
bit work. This bound does not require numerical coefficients near one.

Compute `B=K^(-1)` by deterministic exact rational linear algebra and set
`y=B h`. This is a paid linear-system operation, not an optimization or
inverse oracle. One explicit polynomial construction clears denominators,
computes the integer determinant and cofactors by exact elimination, and
uses the adjugate formula. Elimination uses nonzero pivots and exact
integer/rational arithmetic. Determinant and minor bounds give polynomial
height: if the integer entries have magnitude at most 2^H, each k-by-k
minor has magnitude at most `k! 2^(kH)`. Thus all needed determinants,
reduced ratios and y coordinates have polynomial height in I. Using
polynomially many determinant computations is sufficient; no active-face
or native-support enumeration is involved.

The checker recomputes K,h,C0 from ORIGINAL factors and verifies
`KB=I` and `Ky=h` exactly. It evaluates G0(y) as the original sum of
nonnegative squares, including every pair constant. With

```
gamma_i=B_ii>0,
chi_i=K_ii gamma_i, chi=max_i chi_i,
```

all these rationals and G0(y) have polynomial height. Expansion and Ky=h
give the identity, for every real x,

```
G0(x)=gmin+(x-y)^T K(x-y),
gmin=G0(y)=C0-h^T y>=0.
```

Nonnegative fees give G0(x)<=G(x,z), so a cost guess U bounds the energy
by U. Strict positivity of fees is unnecessary for this step. It is not
a claim that y is native feasible. A dense inverse or globally computed
center does not add a conditional factor to the original objective graph:
the center produces coordinate menus, and costs are still evaluated on
their original unary/pair scopes.

### Ordered zero decision and positive lower-scale producer

After the direct n=0, b<0, b=0 and C0=0 branches, assume
`n>=1,b>0,C0>0`. Apply the FIRST applicable case below, choosing the
first offending input index where required. Exact rational comparisons
decide native membership, equality, fee positivity and the weighted row.
Let `E(x)=(x-y)^T K(x-y)` and `D_d=d^T B d>0`. The latter is positive
because d is nonzero and B is SPD; it is computed only if needed.

1. If gmin>0, return LB=gmin. The decomposition
   `G=gmin+E+sum c_i z_i` proves this lower for every original point.
2. If gmin=0 and some y_i is outside `{0} union[ell_i,u_i]`, choose the
   first such i. Set

   ```
   Delta_i=min(|y_i|,max(ell_i-y_i,0,y_i-u_i))>0,
   LB=Delta_i^2/B_ii>0.
   ```

   Delta_i is the exact distance to that closed native coordinate set.
   Every native x has `|x_i-y_i|>=Delta_i`; coordinate energy
   Cauchy--Schwarz gives `E(x)>=Delta_i^2/B_ii`. Endpoints and singleton
   bands are included in the native membership test. Delta_i>0 and
   B_ii>0 are checked before division.
3. If gmin=0 and y is native but `d^T y>b`, set

   ```
   gap=d^T y-b>0,
   LB=gap^2/D_d>0.
   ```

   Every original-feasible x has `d^T(x-y)<=-gap`. The K-inner-product
   inequality `[d^T(x-y)]^2<=D_d E(x)` proves the lower: apply
   Cauchy--Schwarz to `B d` and `x-y` in the K inner product. No
   original-row tolerance or approximate resource comparison enters
   this branch.
4. If gmin=0 and y is native/resource-feasible but a coordinate i has
   `y_i!=0` and `c_i>0`, choose the first such i and put

   ```
   LB=min(c_i,y_i^2/B_ii)>0.
   ```

   Every original point either activates that coordinate and pays at
   least c_i, or leaves it off with x_i=0 and energy at least
   y_i^2/B_ii. All other terms remain nonnegative. This is a lower on
   EVERY original point, not a conditional-support lower.
5. Otherwise y is native/resource-feasible, gmin=0 and every fee at
   its nonzero coordinates vanishes. Set `z_i=1[y_i!=0]` and return
   the rational original point `(y,z)` with beta=Uhat=0. Positive fees
   at coordinates where y_i=0 do not prevent this zero branch.

The cases are exhaustive because gmin>=0. Conversely, zero original
objective requires E=0, hence x=y by SPD, and all its active fees zero.
Thus the last case is an exact zero decision, not a small-value heuristic.
The direct C0=0 shortcut is consistent with it because all-off already
has zero original cost. The finite union of native compact support
polytopes ensures attainment when feasible.

Every positive branch gives `0<LB<=OPT<=UB=C0`. The first two inequalities
were proved for all original points; the last uses all-off. One can also
verify LB<=C0 directly: gmin<=C0; with gmin=0 the coordinate inequality
at x=0 gives `y_i^2/B_ii<=C0`, and Delta_i<=|y_i| because zero is native.
For the resource branch, `0<gap<=d^T y` since b>0, and the resource
inequality at x=0 gives `(d^T y)^2/D_d<=C0`. The active-fee minimum is
also bounded by its coordinate-energy term.

The ordered tests, Delta_i, gap, D_d, all candidate lower scales and the
zero witness use sums, products, squares, comparisons and division by
checked positive rationals. They have polynomial rational height and
polynomial bit production cost in I by the inverse/center bounds above.
A numerically tiny positive scale is allowed; its actual binary height
is charged. No reciprocal-scale enumeration is used. Strict fee positivity
is needed nowhere after this replacement.

## 3. Coordinate parameter and what diagonal congruence means

K-inner-product Cauchy--Schwarz gives

```
|(x-y)_i|^2 <= gamma_i (x-y)^T K(x-y),
|(K(x-y))_i|^2 <= K_ii (x-y)^T K(x-y).
```

Also `1<=K_ii B_ii`, by applying the same inequality to `e_i` and
`B e_i`. Since `K_ii<=lambda_max(K)` and
`B_ii<=1/lambda_min(K)`,

```
1<=chi_i<=kappa_2(K),
|x_i-y_i|<=sqrt(U gamma_i),
|partial_i G0(x)|<=2sqrt(K_ii U) whenever G(x,z)<=U.
```

Here G0<=G uses c_i>=0, including zero fees. Square roots occur only in
these analysis bounds. They are not required
as input or output. Computing chi uses the exact rational inverse above.
For a positive diagonal matrix D,
`(DKD)^(-1)=D^(-1)BD^(-1)`, so each diagonal product is unchanged.
This is an elementary invariance statement. The producer does not
independently rescale original coordinates, bands or resources. For
diagonal K every chi_i is one even if its actual spectral condition is
large. Conversely no polynomial dependence on log chi is claimed.

## 4. Signed dyadic exponents with constant many comparisons

Here is a complete primitive for a positive rational z=P/Q with positive
integers P,Q. Reduction is optional for correctness; its actual input
heights are paid. Let `bitlen` denote the number of binary digits of a
positive integer and set `e0=bitlen(P)-bitlen(Q)`. The bit bounds imply

```
2^(e0-1) < P/Q < 2^(e0+1).
```

Compare P/Q with 2^e0 ONCE. If e0>=0, compare P with `Q<<e0`;
if e0<0, compare `P<<(-e0)` with Q. Define

```
e=e0     if P/Q>=2^e0,
e=e0-1   otherwise.
```

Then `2^e<=z<2^(e+1)` exactly. Put `k=floor(e/2)`, using mathematical
floor also for negative e, and `s=2^k`. In particular, signed division
truncated toward zero is not the specified operation when e is negative.
The exponent inequalities give

```
s<=sqrt(z)<2s.
```

For an upper bracket, compare z with s^2 once more. If equal set r=s;
otherwise set r=2s. Because `s^2<=z<4s^2`, this gives

```
sqrt(z)<=r<2sqrt(z).
```

Thus the lower bracket needs one shifted-integer comparison after bitlen;
the upper bracket needs at most one additional equality comparison. The
comparisons use integers with O(bitlen(P)+bitlen(Q)) bits. Exponents have
absolute magnitude bounded by a constant times that same length. When a
dyadic 2^k is materialized as a rational, it has numerator 2^k if k>=0,
and denominator 2^(-k) otherwise; its height is O(|k|+1). The algorithm
is polynomial in binary input length and never loops through a numerical
radius or calls a numerical square-root routine.

At probe U>0 apply the upper primitive to `z=U gamma_i` to obtain r_i,
and the lower primitive to `z=U/K_ii` to obtain s_i. All divisions are
valid because U, K_ii and gamma_i are positive. Exact squared comparisons
can replay the CLOSED lower/upper conventions, including power-of-four
equality. With `tau=epsilon/8`, put

```
delta_i=tau s_i/(4n),
L_i=max(ell_i,y_i-r_i), H_i=min(u_i,y_i+r_i).
```

All input expressions have polynomial height in I and the actual U
encoding. Max/min choose rational endpoints; they do not approximate them.
Every delta_i is strictly positive. The signed exponents and the factors
tau,4n are retained exactly in its rational representation.

## 5. Empty clips, offset menus and coordinate output

Keep the off value zero unconditionally, even when it lies outside the
center window. If L_i>H_i, the on menu is empty at this probe. This is
not original infeasibility. If L_i<=H_i compute by exact rational division

```
kmax_i=floor((H_i-L_i)/delta_i),
on_i={L_i+k delta_i : 0<=k<=kmax_i, k integer}.
```

An exact zero width gives kmax_i=0, hence one on value. Bands narrower
than delta_i also give one on value. H_i need not belong to the grid.
All on values are positive because L_i>=ell_i>0; off and on identities
remain distinct. Every original on x_i at cost<=U lies in the clip and
maps to `L_i+floor((x_i-L_i)/delta_i)delta_i<=x_i`, with error less
than delta_i. This map needs no rational optimizer as an input: it is the
analysis of what the explicit menu covers.

The exact integer kmax_i is produced by one integer division of
polynomial-height operands. Its binary length is charged, even if it is
large. Materializing the menu costs its actual number of entries. Since
the clip length is at most 2r_i and `r_i/s_i<4sqrt(chi_i)`,

```
A_i=1+|on_i|<=2+32n sqrt(chi_i)/tau,
```

including off; an empty on clip has A_i=1. This is a numerical work bound,
not a square root supplied to the producer. Each generated coordinate
`L_i+k delta_i` has height bounded by
`O(height(L_i)+height(delta_i)+log(k+1)+1)` under exact arithmetic.
Large offsets and tiny native endpoints contribute their original bit
lengths, not a numerical band-spread enumeration. Multiplication by k
does not introduce any new denominator.

For reference, the energy-based rounding argument uses
`T=sum_i sqrt(K_ii)|q_i-x_i|<=tau sqrt(U)/4` and
`e^T K e<=T^2`, from the PSD two-coordinate bounds on K. Thus its
cost loss is at most `tau U/2+tau^2 U/16<tau U`. This applies at the
cheap original x, not to every generated grid tuple. Positive d preserves
the original upper resource exactly under downward rounding. These
statements supply the mesh interface; the main theorem must still prove
its whole-domain lower and dynamic-programming interfaces in full.

## 6. Shared denominators for factor ceilings and exact resources

Fix a probe. Let D be the product of the denominators of every nonempty
L_i and every delta_i; empty-on coordinates contribute no L_i. Then every
menu coordinate, including off zero, has denominator dividing D. The
height of D is the sum of polynomially many actual endpoint/step heights,
so it is polynomial in I and the actual probe encoding. It is not a mesh
multiplier or a range of resource states.

Let Qcost clear all coefficients of the expanded ORIGINAL factors.
For a pair, these include `w p^2,w q^2,2w p q,-2w p r,-2w q r,w r^2`;
for a unary, they include `a,-2at,at^2,c`. A product of their rational
denominators has polynomial height. Every exact local factor value at
a grid tuple has denominator dividing `Qcost D^2`. There is a shared
integer-unit representation for all those values. Constants are counted
inside their original factors exactly once; C0 is not added a second time.

The expansion is only an arithmetic device. Round the WHOLE original
nonnegative factor, not its possibly signed expanded monomials. Define

```
sigma=tau U/m>0,
k_f=ceil(f/sigma),
Cmax=ceil((1+2tau)m/tau).
```

For `f=Fnum/Fden>=0` and `sigma=Snum/Sden>0`, compute k_f by integer
ceiling of `Fnum Sden/(Fden Snum)`. Zero gives zero exactly. The numerator
and denominator have polynomial height. A k_f>Cmax can be tagged excessive
without allocating that many states; equivalently test f>Cmax sigma before
computing the ceiling. All retained indices are nonnegative, so a partial
index above Cmax cannot return below cap after future additions.
Cmax is independent of U, is O(m/tau), and has
`O(log(m+1)+log(1/tau)+1)` bits. The standard ceiling inequalities give
`G(q,z)<=sigma sum_f k_f<G(q,z)+tau U`.

Let `Dres=product_i denom(d_i)`. Every forgotten partial resource sum
has denominator dividing `D Dres`, with polynomial bit length. Its
numerator height pays actual weight and coordinate numerators and an
additional O(log(n+1)) for summing at most n terms. Exact comparisons
with b additionally pay its original denominator. The numerical value of
Dres or D Dres never indexes a table. Resource sums can be held as
integers in these fixed common units, so repeated joins do not multiply
unrelated denominators. Cost-index joins add integers; resource-minimum
selection compares exact common-unit integers. Infinity is a separate
tag, never a fabricated large rational sentinel.

Original local values in common units have polynomial numerator height;
summing at most m costs adds O(log(m+1)). Boundaries, witnesses and pair
evaluations with huge residual offsets still pay their actual binary
heights. Even if an uncapped grid tuple has a large objective, its exact
evaluation has polynomial height; it does not produce a numerical loop.

## 7. Probe schedule, certificate heights and replay work

For a positive branch of the ordered scale rule, start at U_0=LB and
repeatedly double until the first U_j>=UB=C0. Exact-zero and direct
branches return before this schedule. The number J of probes is at most
`2+ceil(log2(UB/LB))`, and is bounded by
a polynomial in the actual rational LB/UB heights. This is a repeated
exact rational comparison procedure, not a loop polynomial in UB/LB.
Every guess has polynomial height and is less than 2UB except possibly
the initial equality case, which is already UB. One guess is in
`[OPT,2OPT]`; finding it does not require knowing OPT.

Consequently inverse, center, brackets, offsets, steps, menu indices,
all ordered-scale and original value/resource arithmetic, sigma, cap
and every probe lower have height bounded by an absolute polynomial
in `I+log(A+1)`, where
A is the actual maximum menu size over the probes. In fact the explicit
input already bounds the derived numerical parameters' logarithms; the
displayed allowance makes the enumeration/index charge visible.

For a finite root witness of least feasible cost index c*, its actual
original objective u is recomputed with the original factors. A probe
lower is `min(U,sigma c*-2tau U)`; a capped-empty probe uses U. These
are polynomial-height rationals. Taking the maximum of zero and the
probe lowers selects one value; it does not sum their denominators.
The final upper selects all-off or one original feasible witness. Its
coordinate heights have the preceding menu bound, and its objective
denominator divides that selected probe's Qcost D^2. Resource and band
feasibility and the final ratio are exact rational comparisons. A lower
may be negative at an unsuccessful probe; the separate zero bound remains
valid for the original nonnegative objective.

For N' explicitly produced nice bags, a table entry consists of a bag
assignment, a cost index in `[0,Cmax]`, one exact resource or an infinity
tag, and a predecessor/witness pointer. A bag assignment index has at most
p log(A+1) bits. Cost indices, table addresses and backpointers have
polynomial height in the charged input, log(A+1), log(Cmax+1) and
log(N'+1). The value of p affects enumeration exponents; it is not
hidden in a claimed fixed-parameter bound.

The main recurrence proof must establish that forgetting charges each
original factor/resource once and joins add disjoint forgotten parts.
Under that invariant, every state scans finitely many bag/menu/cost-index
alternatives. Each transition uses polynomial bit work by this ledger.
Thus a conservative transition count of

```
[1+J(p+1)(n+|E|+N'+1) A^(p+1)(Cmax+1)^2]
```

multiplied by an absolute polynomial in `I+log(A+1)` pays production,
full table output and replay. Polynomial inverse and menu preprocessing
are included separately or absorbed by the leading fixed polynomial.
No original MINLP, nonlinear profile, conditional QP or square-root
oracle is hidden in this charge. At fixed p, numerical chi and inverse
epsilon control the menu work; arbitrary band/resource denominators enter
through their binary heights only.

A complete replay checks original nonnegative fees and the other signs,
domains, pair scopes and decompositions; K,h,C0, KB=I and Ky=h; the
original-square evaluation at y and `gmin=C0-h^T y`; every earlier false
case test before the selected ordered branch, its first offending index,
native distance/resource gap/active-fee-vs-off-energy minimum and LB,
or the native/resource-feasible exact zero witness with all active fees
zero; every dyadic bracket and its closed equality convention; clips,
offsets and exact menu counts; LB/UB, direct zero/infeasible/forced-all-off
branches and every doubling guess; original factor ceilings and cap;
all Bellman alternatives,
infinities, exact resource minima and root comparisons; reconstructed
native points and original objective/resource; lower aggregation and
the final original-objective ratio. This is a finite certificate-height
contract. Its mathematical soundness also relies on the coverage and
recurrence proofs that both later full reviewers must inspect.

## 8. Scoped validation and freeze

The fixed scout's SHA256 was checked before this derivation. The entire
frozen zero-fee addendum was read for this authorized revision. Before
editing, the 391-line positive-fee support copy was verified at its exact
SHA256 above; that historical file remains immutable. The positive-fee
605-line main had earlier received a bounded author interface alignment
at its stated hash, not an independent review. No evolving nonnegative-
fee main proof or other moving proof was read for this revision.

No earlier program, clipping or zero-fee diagnostic, validator,
project-wide check or CI status/log was run. This support adds no
numerical diagnostic: its signed-exponent boundary is already within
the frozen scout's 28 dyadic cases, and the ordered-scale diagnostic
belongs to the separately frozen addendum evidence. Repeating those
checks would not add distinct confidence. Local link/hash and
text-integrity checks are reported in the handoff. They are not
mathematical review votes.

This author support freezes at handoff with its reported SHA256 and no
further edits queued. All claims and their exact producer/output costs
remain CANDIDATE until included in the two later independent full reviews.
