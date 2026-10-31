# Selecting and maintaining mixtures of rebuilt OBBT certificates

Date: 2026-10-26. **DF-0--DF-5, DF-X1/DF-X2 and every supporting claim
have two full r2 mathematical reviews and parent version reconciliation.**
See `../../reviews/ACCEPTED.md` for exact coverage and retained value
objections. Earlier author-time review labels are historical.

The parent formula and square example are correct. Pair mixing is an
elementary restriction of classical LP dual optimization, and its breakpoint
algorithm is already covered by the repository's October 8 scalar repair
theory for general affine multiplier directions. The most useful
outputs here are an exact opposite-sign screening rule, an incremental
breakpoint-maintenance contract with pair-selection costs, and a certificate
that an entire bank cannot benefit from mixing. These are narrow candidate
specializations, not an established important new OBBT theory or a claim of
publication priority. No measured solver or search-time advantage is asserted.

## Status and review units

- **DF-0:** validity, pair convexity, fixed-matrix boundary. Existing duality
  specialized to this interface; not claimed new.
- **DF-1:** exact cancellation identity, necessary and sufficient pair skip
  test, rational breakpoint algorithm. Elementary derived statements; the
  screening interface is a candidate practical specialization.
- **DF-2:** exact sparse breakpoint updates and minimum selection over a
  fixed pair graph, with input, update, storage, and bit costs. Candidate
  amortization contract using classical data structures.
- **DF-3:** whole-bank no-gain face witness and its incremental margins.
  Classical minimax/LP optimality specialized as a cheap certificate test.
- **DF-4:** fixed-k geometry and a counterexample to exhaustive-pair
  sufficiency. Classical geometry; supporting scope boundary.
- **DF-5:** monotonicity of a fixed mixture pool through matched rebuilds.
  Corollary of the antecedent M2; not a separate new monotonicity principle.
- **DF-X1:** exact parent square example, with its presolve limitation.
- **DF-X2:** a family with no individually fixed factor, and why its strict
  mixing gain still fails to demonstrate an advantage over interval propagation.

All IDs have review coverage **0/2**. See `REVIEW-BRIEF.md` for the handoff.

## 1. Model and DF-0

Fix ONE signed support `c=+e_i` or `-e_i` and ONE current row inventory

```text
R = {z=(x,w): A z <= b, x in B=[l,u]},   l<=u finite,
h = sup {c^T z: z in R}.
```

Take K finite nonnegative rational multiplier records `lambda^s`. Rows must
have the same meaning, scaling and current node-validity scope in every
record. Extend added rows with zero weights; deleted or invalid local rows
require a newly checked record. Assume exact auxiliary balance
`(c-A^T lambda^s)_w=0`. Define current data, not old RHS values,

```text
b_s = (lambda^s)^T b,     r_s = (c-A^T lambda^s)_x,
L_s(x) = b_s+r_s^T x,    D_s = b_s+H_B(r_s),
H_B(r) = sum_j max(r_j l_j,r_j u_j).
```

For simplex weights `alpha_s>=0`, `sum_s alpha_s=1`, put
`lambda(alpha)=sum_s alpha_s lambda^s`. Then

```text
F(alpha)=sum_s alpha_s b_s + H_B(sum_s alpha_s r_s) >= h.    (1)
```

**Proof.** Nonnegativity and auxiliary balance survive convex combination.
The SAME c in every record and the sum-to-one equation give
`c-A^T lambda(alpha)=sum_s alpha_s(c-A^T lambda^s)`.
For a feasible z, nonnegative row aggregation yields
`c^T z<=lambda(alpha)^T b+r(alpha)^T x<=F(alpha)`. This is exactly
the antecedent corrected-dual formula. It also shows that F is a maximum
of affine functions of alpha, hence convex and piecewise affine. QED.

An empty R gives no finite primal bracket. A nonempty R has finite support
in a signed original-variable direction because B is finite. For `c=-e_i`,
the valid lower endpoint is `-F`, not F. A box endpoint can always cap the
certified signed bound. A finite support box on every nonzero auxiliary
residual would extend (1), but is outside the auxiliary-balanced interface
used for the costs below.

**Fixed-matrix boundary.** If all records satisfy exact full stationarity
`A_0^T lambda^s=c` and `A=A_0`, then every r_s is zero. F is affine and its
minimum is `min_s b_s`. RHS, cutoff, and box changes alone cannot produce
an extra mixing gain in this setting. Matched McCormick rebuilds change
original-column coefficients while preserving auxiliary balance. Distinct
records can then have opposite residuals, enabling the gain below.
If full stationarity was never imposed, even a fixed A can have such a gain;
the stationarity qualification is essential. Changing coefficients is an
enabler for formerly stationary records, not a necessity for arbitrary
multiplier proposals.

## 2. DF-1: cancellation and exact pair screening

For two records use alpha for record 1 and `1-alpha` for record 2. Put
`w_j=u_j-l_j`, `Delta=D_1-D_2`, and

```text
O = {j: w_j>0 and r_1j*r_2j<0},
a_j=|r_1j|, b_j=|r_2j| for j in O,
A=sum_O w_j a_j,   C=sum_O w_j b_j.
```

Here b_j is a residual magnitude; b_s above is a record's weighted RHS.
Then, exactly for `0<=alpha<=1`,

```text
D(alpha) = D_2 + alpha*Delta
             - sum_O w_j min(alpha*a_j,(1-alpha)*b_j).     (2)
```

**Proof.** On one interval,
`H_[l,u](r)=l*r+(u-l)*max(r,0)`. The linear part cancels when subtracting
the support of the mixture from the mixture of supports. When both residuals
have the same weak sign, that difference is zero. When they have strictly
opposite signs, direct substitution on each side of the zero of their mixture
gives `w*min(alpha*|r_1|,(1-alpha)*|r_2|)`. Zero width contributes zero.
Sum these identities and the affine weighted RHS. QED.

Consequently, sign-compatible records cannot gain from mixing, irrespective
of weighted RHS values. A zero residual is sign-compatible with either sign;
it is not an opposite-sign incidence. Cancellation within each record, as
in antecedent M1, has already been included in D_s. Equation (2) measures
the additional cancellation BETWEEN records.

**Exact pair test.** If `D_1<=D_2`, then

```text
min_[0,1] D(alpha) < D_1   iff   C > D_2-D_1.              (3)
```

If `D_2<=D_1`, the corresponding condition is `A>D_1-D_2`.
Equality means no strict gain; flat segments and ties are allowed.

**Proof.** Each cancellation summand has derivative `w*a` immediately
right of zero and `-w*b` immediately left of one. Thus
`D'_+(0)=Delta-A` and `D'_-(1)=Delta+C`. A convex piecewise affine
function has a value strictly below its value at one precisely when its
left derivative there is positive: if positive a small left step improves;
if nonpositive all preceding slopes are nonpositive. Substitute Delta.
The proof at zero uses a negative right derivative. QED.

The test costs O(|O|) arithmetic once the scalar endpoint bounds and O are
available. Discovering O costs a residual scan or a charged sparse-index
intersection. It is O(1) after A and C have been cached. It certifies no
improvement over the better MEMBER of this pair, not absence of further
OBBT benefit or optimality over the entire bank.

For a global incumbent V, a useful additional sufficient skip test is

```text
P=sum_O w_j*a_j*b_j/(a_j+b_j),
min(D_1,D_2)-P >= V.                                     (4)
```

Indeed each cancellation summand peaks at `a*b/(a+b)`, so (2) is at
least `min(D_1,D_2)-P`. Peaks need not occur at the same alpha; (4) can
be conservative. It is safe to skip if equality holds when only strict
improvement over V is sought.

**Exact minimization.** Every active breakpoint is rational,
`beta_j=b_j/(a_j+b_j) in (0,1)`. Set `J_j=w_j(a_j+b_j)`. Then

```text
D(alpha)=D_2+(Delta-A)*alpha
                    +sum_O J_j*(alpha-beta_j)_+.          (5)
```

The initial slope is `Delta-A`, and every breakpoint increases it by J_j.
If the initial slope is nonnegative, zero is optimal. If the final slope
`Delta+C` is nonpositive, one is optimal. Otherwise choose the first
breakpoint whose cumulative jump is at least `A-Delta`. It is optimal
by the nonpositive-left/nonnegative-right slope criterion. Tied roots are
grouped; a zero slope interval simply has multiple optimizers.
There are at most n distinct interior roots. Sorting and sweeping costs
O(n log(n+2)) arithmetic/comparisons after the records have been evaluated.
Alternatively, deterministic median selection on root keys, partitioning
and summing their positive jumps, finds the weighted threshold in O(n)
arithmetic/comparisons: at each step discard at least half the keys, retain
the mass of discarded smaller keys, and adjust the required mass. The
work obeys `T(n)<=T(ceil(n/2))+O(n)`. This is classical weighted selection,
not a new OBBT optimization algorithm. Neither bound counts the cost of
producing the multiplier records or computing their residuals.

## 3. DF-2: sparse exact updates and pair selection

For one fixed pair, maintain A and an ordered balanced tree on beta_j.
Store at each key its total jump J and moment `J*beta`, and at every subtree
the sums of both. Keep a map from each active coordinate j to its old
contribution. Equal keys may share a node. Zero-width or nonopposite
coordinates have no node. Also retain D_1 and D_2, supplied by the
antecedent record evaluator or by separately charged recomputation.

When coordinate j changes in either residual or its interval width, remove
its old contribution from A and the tree, then insert its new contribution
if it is active. This covers sign switches, a residual becoming zero,
width collapse or reopening, and coinciding/separating roots. It costs
O(log(n+2)) exact operations per changed coordinate. Weighted selection in
the tree finds the optimizing root in O(log(n+2)); endpoint cases take
constant work. With strict-prefix sums `J_<, M_<` at a selected alpha,

```text
D(alpha)=D_2+(Delta-A)*alpha+alpha*J_<-M_<.                (6)
```

Prefix queries take O(log(n+2)). Only a change of a weighted RHS may alter
Delta and the optimizer while leaving every tree entry intact. The tree
needs no update in that case, but a new optimizer query is still required.
Interval translations with unchanged widths affect D_s, not the tree.

**Proof.** Equation (5) is the maintained representation. Deleting and
inserting exactly the changed summands preserves it by addition. The
positive-jump sums determine the first derivative crossing, as in DF-1;
subtree sums allow one root-to-leaf search, discarding a subtree and
subtracting its jump mass when the crossing lies to its right. A second
root-to-leaf prefix accumulation gives (6). A balanced tree has logarithmic
height, and rotations preserve aggregate sums by recomputation from the
two child summaries. Induction proves exactness after any update sequence.
With d changed pair-coordinate tuples and one requested value per update,
the pair maintenance/query cost is O((d+1)log(n+2)), plus input and
individual-record evaluation work. QED.

This result is a data-structure contract, not a new solver implementation.
The checker verifies deletion/insertion identities against fresh evaluation;
it does not implement or benchmark the balanced tree.

**Fixed pair graph.** Let G contain E preselected unordered pairs among K
records of the SAME signed support. For each edge maintain the above tree,
and put its exact optimal value and every D_s in an indexed minimum heap.
This returns exactly the best single record or best pair in G, not the
best unrestricted convex mixture. With all `K(K-1)/2` edges, it returns
the exact best pair over the bank.

In an update epoch let q be the number of distinct changed
`(edge,coordinate)` tuples, s the number of distinct affected edges, t the
number of records with changed D_s, and R the work to discover/read all
these events. An edge is affected by ANY changed endpoint D_s or changed
coordinate tuple, even if its eventual optimum is unchanged. Batched
maintenance and minimum selection cost

```text
O(1 + R + (q+s)*log(n+2) + (s+t)*log(E+K+2))             (7)
```

in addition to the individual-record update cost U. There is no factor E
for a global query after the heap is updated; the added constant charges
one requested heap-root read even in an unchanged epoch. Multiple queries
charge their number separately. Building by dense scans costs
`O(K*(n+1)+E*(n+1)*log(n+2))` from supplied b_s,r_s; bulk sorting improves constants
but is unnecessary for the claim. Space is `O(K*n+E+L)`, where L is the
sum of numbers of opposite-sign positive-width coordinates over the edges,
excluding the separately stored multipliers and row indices.

**Proof.** Update each of q tuples once, query each of s affected edges
once, and change its indexed heap key. Update the t individual keys.
Unaffected edges have unchanged (5), so their heap keys remain exact.
The heap root then gives the exact minimum. Summing the proven costs gives
(7). The initialization and space counts follow from scanning the supplied
residuals and storing one entry per active edge-coordinate. QED.

Events are not free. A changed residual coordinate in record s can require
examining every incident graph edge; a changed scalar D_s affects all of
them. A box-width change can affect edges even when neither residual changes.
One conservative discovery method scans graph neighbors for changed record
coordinates and scans all E edges for every changed width coordinate.
Count this in R. Inverse coordinate-to-edge indices can reduce discovery
when maintained correctly, including newly nonzero residuals. Merely
indexing currently active cancellation terms misses new pairs. In a full
bank, a coordinate with K/2 positive and K/2 negative residuals participates
in order K^2 active pairs. Thus (7) is an incidence-dependent saving,
not a subquadratic worst-case pair-selection theorem. A restricted G
trades completeness for cost. Inside this exact-key heap contract, only
DF-1 test (3) may skip minimization: it supplies the exact pair value
`min(D_1,D_2)`, and future dependencies still need tracking. Incumbent-based
test (4) is a static screening rule, not a substitute for an exact stored
key under arbitrary epochs. A worsening global incumbent can reactivate an
unchanged edge. A lazy method using (4) needs a separate reactivation proof
and must charge all extra edges examined; none is asserted here.

**Bit premises for DF-0--DF-4.** The operation counts are exact arithmetic
and comparison counts, not bit-time bounds. If current b_s,r_s,l,u have
numerator/denominator lengths at most B, then each root, jump and moment
has O(B) bits. A normalized sum of at most n such rationals has
O(nB+log(n+2)) bits by the product-denominator bound. D_s and tree aggregates
therefore have polynomial length; use the same bound for A and Delta.
Rational comparisons use cross-products and have polynomial bit cost.
For b_s,r_s computed from raw A,b,lambda, first replace B by a polynomial
bound for those sparse dot products, explicitly charging their evaluation.
Normalization is required: unreduced historical increment chains can grow
with the number of updates even when current data are small. There is no
uniform bound if exact recursively generated endpoints have unbounded input
length. Fixed-k intersections below have polynomial bit length by rational
Gaussian elimination/determinant bounds. None of this proves a bit-complexity
advantage over LP reoptimization.

## 4. DF-3: certifying no gain for the whole bank

The pair skip test does not suffice for the convex hull of a bank. A stronger
certificate uses the maximizing face

```text
X_t = {x in B: r_t^T x=H_B(r_t)}.
```

It fixes x_j to u_j if r_tj>0 and to l_j if r_tj<0, while a zero residual
leaves that coordinate free. A singleton interval is fixed regardless of sign.

**Whole-bank criterion.** The following are equivalent:

```text
min_{alpha in simplex} F(alpha)=D_t;                       (8)
there is x in X_t with L_s(x)>=D_t for every s.             (9)
```

This formulation does not need the separate premise that t is the best
individual record: either condition implies it. It does not say `h=D_t`.

**Proof.** Given (9), for every alpha,
`F(alpha)=max_B sum_s alpha_s L_s(x)>=sum_s alpha_s L_s(x)>=D_t`.
Taking the unit weight on t proves (8).
For necessity, use the finite LP

```text
max eta  subject to l<=x<=u, eta<=L_s(x) for every s.       (10)
```

Its objective maximum is finite and attained: equivalently maximize the
continuous function `min_s L_s(x)` on compact B. Its LP dual assigns
nonnegative weights alpha to the eta inequalities, with sum one; eliminating
the box-row multipliers gives exactly `min_alpha F(alpha)`, by the same
box-support calculation as the antecedent dual-residual proposition.
Feasibility and finite optimum give strong duality. Under (8), an optimal
x in (10) has `L_s(x)>=D_t` for all s. But `L_t(x)<=D_t` on B, so x is
in X_t. QED.

This is classical minimax or multiple-row LP propagation expressed as a
verification contract; solving (10) is not proposed as a new cheap algorithm.
The useful special case is a singleton X_t, when (9) is a necessary and
sufficient scan of K margins with NO auxiliary optimization. More generally,
testing any supplied rational x in X_t is sufficient. Failure of one chosen
x on a nonsingleton face does not disprove (8). With z zero residual
coordinates of positive width, finding a witness amounts to feasibility of
K linear inequalities in z variables and can itself cost an LP. A witness
in (9) need not satisfy A z<=b; it is an adversarial BOX maximizer, not a
primal OBBT witness or a bound on the true remaining OBBT improvement.

Coordinates on which every r_s is zero can be ignored in this test. Thus the
same scan is necessary and sufficient if X_t is a singleton on all remaining
coordinates, even when irrelevant columns (often including the target or
lift columns) leave the full face nonsingleton. A coordinate with r_tj=0
but another r_sj nonzero cannot be discarded this way.

**Incremental margins.** Store
`m_s=b_s-b_t+(r_s-r_t)^T x`. After any change choose a new proposed x'
and verify it lies in the current X'_t. Set `d_s=r_s-r_t`. Then

```text
m'_s=m_s+(b'_s-b_s)-(b'_t-b_t)
                  +(d'_s-d_s)^T x+(d'_s)^T(x'-x).         (11)
```

All `m'_s>=0` certify no mixing gain. Equation (11) follows by expanding
`b'_s-b'_t+(d'_s)^T x'`; no first-order remainder is omitted.
Its update work is the number of nonzero changed d entries and incidences
of changed x coordinates in CURRENT d'_s, plus changed weighted RHSs,
the maximizing-face checks, index discovery, and reading the requested
output. A changed t residual can affect all K differences. Omit the reference
record t from the margin heap: its margin is identically zero, and an empty
set of other margins passes. A change of b_t shifts all other margins
uniformly and can be represented by a common scalar
offset; an indexed minimum heap can then test their minimum without scanning
all K, charging every individually changed margin O(log(K+2)). If such
offsets/indices are not supplied, charge a full pass. In addition to DF-2's
bank/box precision B, bound the encoded old/new supplied witness coordinates
by B_x and charge their reading, validation or generation. Normalized margins
then have `O((n+1)(B+B_x)+log(n+2))` bits by the same product-denominator
argument. A singleton-face witness uses box endpoints, so B_x=O(B). An
LP-produced witness requires separately charged construction and its own
solution-length bound; arbitrary supplied witness precision is not bounded
by the bank data alone.

## 5. DF-4: small fixed-k mixtures and the pair boundary

For a selected k, eliminate alpha_k using the sum-to-one equation. On the
(k-1)-dimensional simplex the equations `sum_s alpha_s r_sj=0` are n
hyperplanes. Include the k simplex facets `alpha_s=0`. Their arrangement
has cells on which F is affine. At least one minimum lies at a vertex of
one of the closed cells.

**Proof and algorithm.** Each nonempty cell is a compact polytope. The
affine restriction of F attains its minimum at a vertex; choose a cell
containing a global minimizer. Any such vertex has k-1 linearly independent
active hyperplanes in the affine simplex space. Enumerate all subsets of
k-1 of the n+k equations, solve the rational square system, reject singular
systems and solutions outside the simplex, and evaluate (1) at the rest.
Identically zero equations can be discarded. Degeneracies merely duplicate
candidates. For k=1 evaluate the sole record. This gives
`O((n+k)^(k-1)*(k^3+n*k))` arithmetic, or O(n^k) for fixed k>=2 with
the usual n+1 convention for small n. It is a conservative enumeration
bound, not a claim that this is faster than a small LP. QED.

**Exhaustive pairs can miss all benefit.** On B=[-1,1]^2 take

```text
(b_0,r_0)=(1/2,(0,0)),
(b_1,r_1)=(0,(1,0)), (b_2,r_2)=(0,(0,1)),
(b_3,r_3)=(0,(-1,-1)).
```

The best stored bound is 1/2. Mixing record 0 with one other gives
`(1-t)/2+t*||r_s||_1>=1/2`. Pair (1,2) has constant norm one.
For pair (1,3), the norm is `|2t-1|+|t-1|`, whose minimum is 1/2
at t=1/2; pair (2,3) is symmetric. Thus NO pair improves the incumbent.
The equal three-way mixture of records 1,2,3 has r=0 and b=0, and its
bound is zero. Nonnegativity of all b and norms proves zero is the bank
minimum. These are genuine auxiliary-balanced certificates: introduce target
v in [-3,3] with rows `v<=1/2`, `v-x<=0`, `v-y<=0`, `v+x+y<=0`,
and choose each unit row multiplier for c=e_v. Their residual on v is zero.
The sum of the last three rows proves v<=0, and (x,y,v)=(0,0,0) attains it.
This current-bank counterexample does not assert a particular matched
McCormick history for these four records. QED.

In DF-3, record 0 has X_0=B. Its putative witness would require
`x>=1/2`, `y>=1/2`, `-x-y>=1/2`, which is impossible. This agrees with
the whole-bank criterion and explains why pair tests are insufficient.

## 6. DF-5: inheritance from matched-rebuild M2

Keep a fixed nonempty compact set W of permitted simplex weights, for example the
whole simplex or the union of the finitely many edges in a fixed pair graph
and all vertices. Under the EXACT premises of antecedent M2 (matched
original-factor McCormick/fixed/box/cutoff rows, nested boxes, nonincreasing
cutoff, auxiliary balance), every fixed lambda(alpha) has nonincreasing
corrected bound. Hence `min_{alpha in W} F_B(alpha)` is nonincreasing.

For a step, let gamma be the nonnegative vector of M2 row gains (endpoint
products, box displacements and cutoff decrease). If alpha* minimizes the
old pool, then

```text
min_W F_new <= min_W F_old - lambda(alpha*)^T gamma.       (12)
```

**Proof.** Nonnegativity and balance hold for each mixture. Apply M2 to
that fixed mixture, then use the same alpha* as an admissible new candidate.
Compactness and continuity ensure existence of alpha*. QED.

This is conditional on the antecedent M2, itself subject to its review
status. It is not a new proof for arbitrary coefficient changes. Dropping
records or edges changes W and invalidates this argument unless the
previous winning mixture is retained as an admissible record. Pair selection
does not have to find the same optimum after each rebuild.

## 7. DF-X1: parent square example checked exactly

Let x in [-1,1], v in [-2,2], and use `x<=0`, `-x<=0`,
`v+w<=0` and the square McCormick rows

```text
 2x-w<=1,  -2x-w<=1,  w<=1.
```

Maximize v. The first two fixed rows force x=0, and the square rows permit
w=-1. Therefore v=1 is feasible and optimal. Record A weights `v+w<=0`
and `2x-w<=1` by one and `-x<=0` by two; record B uses `-2x-w<=1`
and `x<=0` instead. Each has A_0^T lambda=e_v and old value one.

After a matched rebuild to [-a,a], 0<a<1, the tangent rows are
`+/-2a*x-w<=a^2`, with secant `w<=a^2`. Record A has
`b_A=a^2`, `r_Ax=2(1-a)`; B has its negative. Their separate bounds
are `a^2+2a(1-a)=2a-a^2`. Their mixture is

```text
D(alpha)=a^2+2a(1-a)*|2alpha-1|.
```

The half mixture has value a^2. The feasible point `(x,w,v)=(0,-a^2,a^2)`
attains it, proving exact support. Separate-to-mixed gain is
`2a(1-a)>0`. At a=0 or a=1 it vanishes. The two signed tangent names
refer to endpoint tangents of a finite square relaxation; this is not the
exact convex square epigraph. A presolver would fix x and rebuild at zero,
or exploit w=x^2>=0, removing the example's point. It demonstrates the
coefficient-change/cancellation mechanism only. QED.

## 8. DF-X2: a nonfixed-factor family that is still not compelling

Take any simple graph with at least one edge, positive rational edge weights
rho_e, and no isolated vertices. Let d_i be its weighted degree. Use
products w_e=x_i*x_j, factors initially in [-1,1], the fixed equality
`sum_i d_i*x_i=0` represented by two inequalities, and
`v+sum_e rho_e*w_e<=0`. Give v finite bounds wider than
`[-sum_e rho_e, sum_e rho_e]`. Maximize v. Add the four McCormick rows
per edge. Two old records use respectively all UU lower planes
`x_i+x_j-w_e<=1` or all LL planes `-x_i-x_j-w_e<=1`, with weights
rho_e, plus the target row and the opposite balance row with weight one.
Both are fully stationary and have value `sum_e rho_e`. The point
`x=0,w_e=-1,v=sum_e rho_e` proves old optimality.

Rebuild to symmetric factor intervals [-a_i,a_i], `0<a_i<1`. Both weighted
RHSs are `Q=sum_e rho_e*a_i*a_j`. The residuals are opposites, with
magnitudes `g_i=sum_{e={i,j}} rho_e*(1-a_j)>0`. Thus the separate bounds
are `Q+sum_i a_i*g_i`, the half mixture gives Q, and
`x=0,w_e=-a_i*a_j,v=Q` is relaxation feasible. The full current relaxation
support is Q. The balance equality leaves an (n-1)-dimensional local factor
set at zero; no factor is individually fixed. These statements follow by
the displayed row aggregation, the sign of each g_i, and direct evaluation
of the McCormick planes at zero. QED.

Nevertheless, interval product bounds `w_e>=-a_i*a_j` and the target row
already give v<=Q with linear work. This family includes bilinear network
couplings, but is NOT evidence that fusion beats standard propagation.
It is retained as a failed practical route, not advertised as the desired
important positive family. More generally any comparison with propagation
must charge the work of obtaining, storing and updating both old records.

## 9. Local novelty comparison and decision boundary

Actual source locators and the reading limitations are in `LOCAL-AUDIT.md`.
The important overlap is substantial:

1. The final adaptive-OBBT paper already identifies (1) as the ordinary
   box-eliminated LP dual and already has rebuilt-row correction. Its
   fixed-matrix envelope makes the no-extra-gain boundary immediate.
2. Gleixner (2013, 2017) already learns aggregated one-row inequalities,
   propagates them with box bounds, and schedules via dependencies. DF-2
   counts the extra pair-coordinate/breakpoint work; sparse scheduling is
   not itself new. Tawarmalani (2004) has a general Lagrangian range-reduction
   framework and dual outer approximation.
3. Local Kiwiel and Frangioni sources explicitly cover classical sorted
   breakpoints, median algorithms and reoptimization after data changes.
   The tree in DF-2 is a straightforward data-structure specialization,
   not evidence of novelty of incremental scalar optimization in general.
   More directly, `research-20261008-discopt/certificate-theory.md`, §6,
   already treats ANY affine multiplier direction, residual-zero knots,
   rational quantile search, multiplier-sign intervals and endpoint cases.
   Setting the direction to `lambda^1-lambda^2` and restricting its scalar
   parameter to [0,1] subsumes the parent pair minimization algorithm.
   Its §§2 and 7 also cover incremental residual evaluation and coupled
   cancellation. `certificate-block-repair.md`, §§1--4, already gives a
   coordinate-stall example and exact two-dimensional kink geometry. DF-4
   is generic bank geometry and a bank-edge scope check, not a new block
   repair method. DF-2 adds a specific persistent pair-root index and counts
   cross-record edge updates; its novelty remains uncertain.
4. Chen--Luedtke's local restricted Lagrangian cut separation uses selected
   low-dimensional coefficient spaces and bundle/cutting-plane optimization.
   Therefore restricting dual optimization to a stored coefficient family
   must not be presented as a new general principle. Pareto Benders selection
   and multiple-row propagation are neighboring classical ideas; this study
   establishes no priority over them.
5. Concurrent amortized-dual M1--M2/S1 already supply fixed-record gain,
   monotonicity and event evaluation. Concurrent facet-migration studies the
   same monotonicity mechanism. Scalar-cache-closure solves a different
   scalar endpoint closure with fixed multipliers, not this mixing parameter.

**Recommendation to the parent.** Do not promote pair fusion alone as an
important new contribution. DF-1--DF-3 provide a concrete conservative
screening/maintenance interface worth independent review. A substantial
claim still needs a family where cancellation remains useful after native
propagation, sparse pair incidence is verifiable, and total certificate
work is favorable. No such broad family has been established here. DF-4
warns that exact pair selection does not close the bank; DF-X2 warns that
large strict gains can duplicate cheap interval arithmetic. The no-gain
witness can justify skipping bank mixing, never skipping exact OBBT itself.
