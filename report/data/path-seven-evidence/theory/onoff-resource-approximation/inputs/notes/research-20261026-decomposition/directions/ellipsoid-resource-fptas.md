# Ellipsoid-clipped relative approximation with an exact weighted resource

2026-10-27 UTC. **AUTHOR CANDIDATE THROUGHOUT; 0/2 later independent
non-author FULL reviews.** Root and supporting authors are coauthors,
never review votes. Every proof, algorithm, cost, example and comparison
below has this status. Only repository sources were used. The
[owned package](../checks/ellipsoid_resource_fptas/README.md) binds the
complete source and all support/evidence. Earlier packages remain frozen.

A nonnegative quadratic tracking objective with explicit nonnegative
affine pair-square factors and nonnegative activation fees admits relative
approximation on heterogeneous positive on bands with ONE exact positive
weighted upper resource row. The producer clips each on band using the
quadratic energy ellipsoid, rounds downward on coordinate-specific rational
menus, and uses cost-index DP storing minimum exact resource. No heavy-label
filter, conditional QP, supplied response profile or original MINLP oracle
is needed.

At fixed objective-scope bag cardinality, the algorithm is polynomial in
binary input length, inverse tolerance and the numerical parameter
`chi=max_i K_ii(K^-1)_ii`. Since chi is at most the actual spectral condition
of K, bounded actual condition is sufficient. There is no numerical band-
spread or endpoint-denominator state range. The energy geometry, exact
linear algebra, knapsack scaling and finite bag DP are classical; the
candidate contribution is their explicit native-domain production and
whole-original lower/upper replay contract. No literature priority,
authenticated application or solver-speed claim is made.

## 1. Original input and output (ER1–ER3)

The physical vertices are `[n]`. Supply explicit rational `a_i>0`, targets
`t_i`, fees `c_i>=0`, bounds `0<ell_i<=u_i<infinity`, weights `d_i>0`,
and a rational resource bound b. Each member e of an explicit pair list E
has distinct endpoints i_e,j_e, rational coefficients p_e,q_e,r_e and
nonnegative rational w_e. There is at most one record per unordered pair;
delete zero weights. Coefficients may be zero or have arbitrary signs.
The ORIGINAL objective, native domains and ONLY physical resource row are

```
G(x,z)=G0(x)+sum_i c_i z_i,
G0(x)=sum_i a_i(x_i-t_i)^2
      +sum_(e in E) w_e(p_e x_(i_e)+q_e x_(j_e)-r_e)^2,
z_i=0,x_i=0, or z_i=1,ell_i<=x_i<=u_i,                 (ER1)
sum_i d_i x_i<=b.                                     (ER2)
```

All local factors are nonnegative, including their constants. An off
coordinate still has unary tracking loss; a pair residual can be nonzero
even with both endpoints off. Nothing is subtracted from the objective
for its multiplicative guarantee. The attractive difference specialization
is `p_e=1,q_e=-1,r_e=0`. General signed pair interactions, including
frustrated signs, are allowed within this explicit square-factor grammar.

Supply a finite tree decomposition of the graph with every listed
positive-weight pair scope as an edge, maximum bag cardinality p and N
bags. Conservatively keep this scope even if a coefficient is zero.
The producer/checker verifies vertex/edge coverage and running intersection.
Width is for these objective scopes; the dense resource row need not
occur in a bag. Every pair coefficient and actual bag is charged. There
are no additional predicates, resources, private variables or hyperedges.

Binary input length I includes all rational data, indices, decomposition
and requested rational `0<epsilon<=1`. Invalid signs, endpoints or graph
records are rejected as invalid input, not certified original infeasibility.
Every matrix order and array dimension is explicit and paid.

**Candidate theorem ER.** A deterministic finite-bit algorithm either
certifies original infeasibility or returns a rational original-feasible
point `(xhat,zhat)` and rational beta,Uhat with

```
0<=beta<=OPT<=Uhat=G(xhat,zhat)<=(1+epsilon)beta.          (ER3)
```

For fixed p, production, certificate output and full replay work are
polynomial in I, numerical `1/epsilon` and numerical chi defined below.
They are therefore polynomial in I, `1/epsilon` and actual physical
Hessian condition. Section 10 gives a conservative explicit bound.
There is no FPT claim in p, strong-polynomial claim, or general polynomial
dependence on log chi. The output remains rational; an exact global
optimizer is not assumed or requested.

Each fixed native support has a compact rational physical polytope, possibly
empty. The finite union is compact, and G is continuous on each fixed
label set. Whenever feasible it has an attained minimum. Attainment in
this proof does not enumerate those supports.

## 2. Initialization, full constant and rational center (ER4–ER6)

Handle n=0 first. There can be no valid pair records. The empty tuple has
cost zero and resource zero; accept iff `b>=0`. For n>=1 the original
problem is feasible exactly when `b>=0`: all-off is feasible then, while
all native coordinates/resource terms are nonnegative, excluding b<0.
The latter comparison and the checked signs give an infeasibility
certificate for the whole original problem. If b=0, positivity of every
d_i and on lower bound forces all-off; return its exact original value.

For each pair let v_e be the rational vector with p_e at i_e, q_e at
j_e and zero elsewhere. Form, by explicit rational arithmetic,

```
K=diag(a)+sum_e w_e v_e v_e^T,
h=(a_i t_i)_i+sum_e w_e r_e v_e,
C0=G0(0)=sum_i a_i t_i^2+sum_e w_e r_e^2,
G0(x)=x^T Kx-2h^T x+C0.                               (ER4)
```

The full physical Hessian is 2K. Positive a_i and nonnegative pair squares
give K SPD. Its signs need not be attractive. Every pair residual constant
is in C0, not just the unary constants. For b>0, all-off gives UB=C0.
If C0=0 return that original exact zero optimum immediately. Otherwise
the exact center and ordered cases below either return a different zero
optimum or produce a positive rational lower scale. Zero fees do not
justify using min_i c_i as that scale.

Compute B=K^-1 and y=B h by exact rational elimination. Verify `KB=I`
and `Ky=h`, and evaluate `gmin=G0(y)` in the ORIGINAL square factors.
For every real x,

```
gmin=G0(y)=C0-h^T y>=0,
G0(x)=gmin+(x-y)^T K(x-y).                              (ER5)
```

Expansion and Ky=h prove the identity. Global nonnegativity of the actual
sum of squares proves gmin>=0, including negative y outside all native
bands. Thus y is an unconstrained quadratic center, not an original
feasible solution or an exact native optimization oracle. Dense inverse
and center entries only produce coordinate menus; they create no new
physical scope or objective pair.

These steps have polynomial bit cost. To expose the input dependence,
clear the finitely many derived K,h,C0 denominators by their positive
product Q0. Its bit length is polynomial in I, because each entry is a
sum of constant-degree products of explicit input rationals. Determinant/
minor bounds for the resulting integer matrix give polynomial-height
inverse and solution entries. Fraction-free elimination, or SPD elimination
whose Schur entries are ratios of these minors, has polynomial intermediate
heights and operation count. Back substitution for the n inverse columns
and h has the same bound. None of this pays a numerical inverse-entry
magnitude as a loop range.

For the remaining n>=1,b>0,C0>0 case use the FIRST applicable rule below,
and the first offending input index when a coordinate must be selected.
Native membership means `y_i in {0} union [ell_i,u_i]`, with closed ends.
All tests and scales are rational.

1. If gmin>0, set LB=gmin. ER5 bounds every original point below by LB.
2. If gmin=0 and y is not native, choose an offending i and put
   `dist_i=min(|y_i|,max(ell_i-y_i,0,y_i-u_i))>0`.
   Set `LB=dist_i^2/B_ii`. Every native point has
   `|x_i-y_i|>=dist_i`; the coordinate energy inequality proved in
   Section 3 gives the stated all-original lower.
3. If gmin=0, y is native and `d^T y>b`, put g=d^T y-b>0 and
   `LB=g^2/(d^T B d)>0`. Every resource-feasible point has
   `d^T(x-y)<=-g`. K-inner-product Cauchy–Schwarz applied to B d and
   x-y gives `[d^T(x-y)]^2<=(d^T B d)(x-y)^T K(x-y)`.
   B is SPD and d nonzero, so the denominator is strictly positive.
4. If gmin=0 and y is native/resource-feasible but some i has
   `y_i!=0,c_i>0`, set `LB=min(c_i,y_i^2/B_ii)>0`. Every original
   point either has z_i=1 and pays at least c_i, or has z_i=0,x_i=0
   and energy at least y_i^2/B_ii. All other factors/fees are nonnegative.
5. Otherwise y is original native/resource-feasible, gmin=0 and every
   fee at its nonzero coordinates vanishes. Return xhat=y,
   `zhat_i=1[y_i!=0]`, beta=Uhat=0. Positive fees at OFF coordinates
   do not obstruct this exact zero branch.

These cases are exhaustive. A zero original value requires both energy
zero and zero active fees, so SPD forces x=y. Thus the rule detects every
zero optimum, including a nonzero rational optimizer with C0>0. Native
singleton bands and every boundary are included in the exact tests.
Each positive rule proves a lower on EVERY original point. Since all-off
is feasible, it also proves

```
0<LB<=OPT<=UB=C0.                                      (ER6)
```

All selected distances, gaps, quadratic forms, divisions and minima have
polynomial rational height from the paid inverse and input data.
Denominators B_ii and d^T B d are strictly positive; no reciprocal-scale
loop is used. No translated-benefit ratio or free positivity promise is
needed. The checker verifies the exact ordered rule and its formula, or
the original zero witness. These initialization identities replace only
the positive-fee lower scale; they do not alter the menus or DP below.

## 3. Coordinate energy geometry and chi (ER7–ER8)

Put `gamma_i=B_ii>0`, `chi_i=K_ii gamma_i`, and `chi=max_i chi_i`.
The K-inner product satisfies Cauchy–Schwarz. Applying it to B e_i and
v gives `|v_i|^2<=gamma_i v^T K v`; applying it to e_i and v gives
`|(Kv)_i|^2<=K_ii v^T K v`. Applying it to e_i and B e_i gives
`1<=K_ii B_ii`. Also `K_ii<=lambda_max(K)` and
`B_ii<=1/lambda_min(K)`. Consequently

```
1<=chi_i<=kappa_2(K),       chi<=kappa_2(K).             (ER7)
```

All gamma/chi numbers are computed rationals of polynomial height. No
eigenvalue is computed or supplied; the comparison in ER7 is analysis.
The actual condition of physical Hessian 2K is the same as that of K.
For diagonal K, chi is one even when spectral condition is arbitrarily
large. The products are invariant under positive diagonal congruence,
since diagonal entries of K and its inverse scale reciprocally. The
algorithm does not use such a transformation or modify original bands.
This observation is elementary geometry, not a new preconditioner.

For EVERY original point of cost `G(x,z)<=U`, nonnegativity of fees and ER5
give energy `(x-y)^T K(x-y)<=U`. Since `grad G0(x)=2K(x-y)`,

```
|x_i-y_i|<=sqrt(U gamma_i),
|partial_i G0(x)|<=2sqrt(K_ii U).                       (ER8)
```

These cheap-point bounds cover huge targets/offsets, forced or optional
labels and boundary/singleton bands. They make no assertion about the
gradient everywhere in the original bounding box, or at every later
generated grid tuple. Dropping the original constants could make gmin
negative and would invalidate the stated energy scale.

## 4. Exact dyadic production and native menus (ER9–ER10)

Set `tau=epsilon/8`. At each positive objective guess U produce rational
dyadic radii and lower scales with

```
sqrt(U gamma_i)<=r_i<2sqrt(U gamma_i),
s_i<=sqrt(U/K_ii)<2s_i,
delta_i=tau s_i/(4n)>0.                                (ER9)
```

There is a fully rational producer. For a positive rational q=P/Q in
lowest terms, let e0=bit(P)-bit(Q). One exact shifted-integer comparison
with `2^e0` determines `e=floor(log2 q)`, which is e0 or e0-1.
Put `k=floor(e/2)`, using mathematical floor also for negative e.
Then `2^(2k)<=q<2^(2k+2)`. The lower scale is `2^k`. The upper radius
is that same number when its square equals q and otherwise `2^(k+1)`.
Apply this to q=U gamma_i and q=U/K_ii as appropriate. This proves
ER9 with exact endpoint conventions, not an approximate membership oracle.

The integer shifts and equality tests have bit cost polynomial in the
actual rational q encoding. Their exponents have absolute value at most
O(bit(P)+bit(Q)); a rational dyadic has O(|k|+1) bits. No numerical square
root is stored, no integer loop runs to the numerical radius, and no
algebraic comparison primitive is hidden here.

Clip only the on interval, retaining off separately:

```
L_i=max(ell_i,y_i-r_i), H_i=min(u_i,y_i+r_i),
off_i={(0,0)},
on_i={(L_i+k delta_i,1):
       integer 0<=k<=floor((H_i-L_i)/delta_i)} if L_i<=H_i,
on_i=empty if L_i>H_i.                                 (ER10)
```

All on menu values are positive and original-band feasible. Off remains
zero even when it lies outside the center window. A closed equality
L_i=H_i gives one on value; no inverse band width is used. H_i need not
be on the grid. Zero-width native bands and arbitrarily narrow rational
bands are retained exactly at their clipped lower endpoint when eligible.
An empty on clip excludes that label only in this probe, not in the
original problem or as a global infeasibility conclusion.

Every cheap original on value is in its clip by ER8. Therefore it rounds
DOWN to the menu from L_i, keeping its original label, with error
`0<=x_i-q_i<delta_i`. An off value stays zero. Since d_i>0,
`sum_i d_i q_i<=sum_i d_i x_i<=b` in the ORIGINAL weighted row.
No resource rescaling, reserve, tolerance or equality repair is used.

## 5. Same-support cost loss and menu count (ER11–ER12)

Let e=q-x for the rounding of any cheap original point and put
`T=sum_i sqrt(K_ii)|e_i|`. ER9 gives `T<=tau sqrt(U)/4`.
PSD two-by-two minors, equivalently K-inner-product Cauchy–Schwarz,
give `|K_ij|<=sqrt(K_ii K_jj)`. Thus `e^T K e<=T^2`.
Using ER8 at the ORIGINAL cheap point, the exact quadratic expansion is

```
G(q,z)-G(x,z)=grad G0(x)^T e+e^T K e
 <=2sqrt(U) T+T^2
 <=tau U/2+tau^2 U/16<tau U.                           (ER11)
```

Fees cancel because the support is unchanged. Here tau<=1/8; tau<=1
already suffices for the strict last inequality. The rounded point need
not itself be cheap, so the proof does not reapply a gradient estimate
outside its hypothesis. Every original cost<=U point has this exact-row
feasible image, without label filtering or a conditional optimizer call.

The on clip length is at most 2r_i and
`r_i/s_i<4sqrt(K_ii gamma_i)`. Including its off value, every menu has

```
A_i<=2+32n sqrt(chi_i)/tau,
A=max(2,max_i A_i)=O(1+n sqrt(chi)/epsilon).             (ER12)
```

For an empty on menu A_i=1. The producer computes the actual rational
floor/menu count; the square-root expression is a bound, not an input
oracle. No band spread, numerical endpoint, minimum lower bound, ratio
of endpoints or denominator is enumerated. Menu values may still have
large bit height, paid in Section 10.

## 6. Nonnegative cost indices and the finite target (ER13)

Let m=n+|E|>=1. Treat each complete ORIGINAL unary tracking-plus-fee
as one factor, and each complete original affine pair square as one
factor. Do not separately round signed expanded monomials. For this probe put

```
sigma=tau U/m,
k_f=ceil(f/sigma)>=0,
c(q)=sum_f k_f,
Cmax=ceil((1+2tau)U/sigma)=ceil((1+2tau)m/tau).           (ER13)
```

All ceilings are exact rational operations. For every menu tuple,
`G(q,z)<=sigma c(q)<G(q,z)+m sigma=G(q,z)+tau U`.
Combined with ER11, EVERY original point of cost<=U has a feasible menu
image with `sigma c(q)<=G(x,z)+2tau U` and `c(q)<=Cmax`.
All cost indices are nonnegative, so discarding a partial index above
Cmax cannot remove this completion. A single local index above Cmax may
be tagged excessive without enumerating it. Generated tuples outside
the cheap region are still evaluated with their actual original factors.

## 7. Complete exact-resource bag DP (ER14)

Convert the supplied decomposition to a nice rooted binary decomposition
with empty root/leaves. Duplicate bags to make binary joins, insert
one-vertex-change chains along edges through their intersections, and
add empty chains at root/leaves. Bag size stays at most p and
`N'=O((p+1)(N+1))` nodes suffice. Check the new decomposition and node
types explicitly. A vertex may be introduced in multiple lower branches;
connected occurrence bags give a unique highest disappearance.

At node t let B_t be its bag, V_t the union of subtree bags and
`F_t=V_t\B_t` its forgotten vertices. For each menu assignment alpha
on B_t and integer `0<=c<=Cmax`, define R_t(alpha,c) to be the MINIMUM
exact resource `sum_(i in F_t)d_i q_i` over assignments on V_t extending
alpha, whose rounded cost equals c. Charged factors are all unaries on
F_t and all pair factors with at least one endpoint in F_t. Both endpoints
of such a pair lie in V_t: after a vertex disappears there is no possible
edge-covering bag outside its subtree. Bag unaries/resources and bag–bag
factors remain uncharged. Missing assignments are infinity, as a separate
tag. Store an attaining predecessor for each finite minimum and use fixed
index order for ties.

The complete recurrences are:

- **Empty leaf:** R(empty,0)=0; other entries infinity.
- **Introduce v:** the child bag is B_t\{v}. For each allowed extension
  alpha copy `R_child(alpha restricted,c)`. Add no cost or resource.
  Running intersection implies v was absent from the child subtree;
  an edge to an already forgotten child vertex could not have a
  covering bag, so no factor is missed.
- **Forget v:** the child bag is B_t union{v}. Enumerate each allowed
  menu value q_v with its unique label. Add the unary index at v and
  every pair index vu whose other endpoint u remains in B_t; let this
  nonnegative local sum be h_v. Minimize
  `R_child(alpha extended by q_v,c-h_v)+d_v q_v`, using only valid
  child indices. Edges to already forgotten vertices were charged by
  the child; no neighbor lies outside V_t. Original pair residual
  constants remain charged even when one or both endpoints are off.
- **Join:** both child bags equal B_t. For the SAME alpha and total c,
  minimize `R_left(alpha,c1)+R_right(alpha,c2)` over `c1+c2=c`.
  The two forgotten sets are disjoint: a vertex in both subtrees must
  occur at their separating join by running intersection. No pair joins
  those two forgotten sets, by the same property and edge coverage.
  Their costs/resources therefore add without overlap; bag quantities
  have not been charged.

Induction proves the invariant and recurrences. Smaller forgotten
resource dominates larger resource at fixed alpha and cost c: every
remaining extension has identical future scopes/costs and adds the same
remaining resource. This is a SCALAR upper resource comparison, not an
exact-balance or multi-resource dominance principle. Every vertex's
resource/unary is charged at its unique highest forget. Every pair is
charged at its first forgotten endpoint. Nothing is contracted physically.

At the empty root R(c) is the least ORIGINAL weighted resource among
all menu tuples of exactly rounded cost c within cap. Choose the least
c* with `R(c*)<=b`, or report that this probe's capped root is empty.
If c* exists, reconstruct its original labels/physical values and evaluate
its ACTUAL original objective u. Then

```
original resource<=b,       u<=sigma c*.                (ER14)
```

The actual u need not equal its rounded surrogate. Keep complete tables,
including every infinity, every root comparison and the least index;
one feasible winning witness alone would not certify the lower below.

## 8. Every-probe original lower (ER15–ER16)

For any U>0 define

```
beta_U=min(U,sigma c*-2tau U) if a root point exists,
beta_U=U otherwise.                                    (ER15)
```

This bounds EVERY original feasible point, even for a wrong objective
guess. Points of cost>U are covered by beta_U<=U. Every point of cost<=U
has an exact-row feasible menu image within cap by ER11–ER13. Minimality
of c* gives `sigma c*<=G(x,z)+2tau U`, proving the other branch.
Consequently a capped-empty root excludes cheap original points; it does
NOT prove original infeasibility, which was already settled by b's sign.
Off values outside the center window and empty on clips cause no loss
of any cheap original point. Expensive generated tuples cause no problem
because ER15 always caps its lower by U.

Save every root witness alongside initial all-off. After all probes take

```
Uhat=least ACTUAL original value among saved feasible points,
beta=max(0, beta_U over all probes).
Then 0<=beta<=OPT<=Uhat.                                (ER16)
```

All-off is always present when b>=0, so an expensive or empty probe
cannot prevent a feasible output. Max/min aggregation selects rational
values rather than combining independent denominators by repeated sums.

## 9. Doubling schedule and original-relative ratio (ER17)

Starting from the positive LB in ER6, generate `U_j=2^j LB`, through
the first guess at least UB. Rational doubling/comparison is the algorithm;
it does not evaluate a floating logarithm. The number J satisfies
`J<=2+ceil(log2(UB/LB))` and is polynomial in the actual evaluated
endpoint bit heights. Guesses and all derived rationals have polynomial
height. One probe satisfies `OPT<=U<=2OPT`.

At that probe an original optimizer has the menu completion above, so
its root is finite and

```
OPT<=u<=sigma c*<=OPT+2tau U,
beta_U>=(1-4tau)OPT>0,
u-beta_U<=2tau U<=4tau OPT,
(u-beta_U)/beta_U<=4tau/(1-4tau)<=epsilon.               (ER17)
```

To check both min branches, `sigma c*>=u>=OPT` bounds
`sigma c*-2tau U` below, and U>=OPT bounds the other candidate below.
If ER15 selects the surrogate expression, its surrogate gap is exactly
2tau U. If it selects U, `sigma c*-U<=2tau U` follows from OPT<=U.
Actual u is never larger than sigma c*. Finally tau=epsilon/8 and
epsilon<=1 give `4tau/(1-4tau)=epsilon/(2-epsilon)<=epsilon`.
Global aggregation only improves the ratio. Together with the zero,
all-off and infeasible branches this proves ER3 on the ORIGINAL G.

## 10. Rational bits, paid work and complete replay (ER18–ER19)

The original input-derived coefficients K,h,C0 and inverse/center heights
were charged in Section 2. Gamma, chi and their comparisons are rational
and polynomial-height. Every objective guess has polynomial height, and
the dyadic producer in Section 4 pays all numerator/denominator bits and
signed exponents. Thus r_i,s_i,delta_i,L_i,H_i and exact menu index bounds
have height polynomial in I. A menu value `L_i+k delta_i` additionally
pays log(k+1), which is at most log(A+1).

For one probe let D be the product of the denominators of its nonempty
L_i and all delta_i. Its BIT length is the sum of polynomially many
actual rational heights. Every menu coordinate denominator divides D.
Let Q clear all expanded ORIGINAL local coefficients/constants/fees;
a product of their denominators has polynomial bit length. Then

```
all local objective denominators divide Q D^2,
all partial resource denominators divide
               D product_i denom(d_i).                (ER18)
```

No numerical value of these products is a counter or state range. Local
factor ceilings relative to sigma use exact rational arithmetic and
polynomial-height integers. Sums of at most n+|E| terms in the common
units add only O(log(n+|E|+1)) numerator bits. Table minima select resource
values; joins add disjoint partial resources in common units. There is
no product of unrelated value denominators at each transition. Backpointer,
menu and cost indices have their explicit p, log A and log Cmax costs.
All final actual values and beta_U retain polynomial rational height.

There are at most `N' A^p(Cmax+1)` resource entries per probe. Introduce/
forget scans, local pair evaluation and join cost convolutions fit within
a deliberately conservative arithmetic/index bound
`O((p+1)(n+|E|+N'+1)A^(p+1)(Cmax+1)^2)`.
Enumerating all local menus/factors and retaining full tables is included.
For an absolute fixed polynomial P a safe combined bound for production,
certificate output, original point recovery and complete replay is

```
[1+J(p+1)(n+|E|+N'+1) A^(p+1)(Cmax+1)^2]
                       P(I+log(A+1)).                  (ER19)
```

This includes exact matrix/inverse/preprocessing work. No native QP,
LP, SDP, supplied real value or original global optimizer is called.
Since ER12 bounds A by O(n sqrt(chi)/epsilon), Cmax is
O((n+|E|)/epsilon), and J,N' are paid polynomial quantities, ER19 proves
the stated fixed-p parameter dependence. Output size is bounded by its
explicit charged construction. Band spreads, huge offsets, tiny widths
and denominator values contribute their binary encodings only. Chi may
still be numerically large; no general logarithmic-chi claim is made.

An independent rational checker does the following, in this same bound:

- Check all original signs/domains/pair records, resource and supplied/nice
  decompositions; original compactness/feasibility branches and the exact
  all-off C0; the ordered gmin/native-distance/resource-gap/active-fee
  cases and their lower formula or exact original zero witness; positive
  LB/UB and the complete doubling schedule.
- Recompute K,h,C0 from the ORIGINAL factors; check KB=I, Ky=h,
  gmin=G0(y)=C0-h^T y>=0 and all gamma/chi values. Verify every squared dyadic
  bracket, exact clip, offset/spacing, last menu index and positive on label.
- Check each whole-factor ceiling and cap against the ORIGINAL costs.
  Regenerate EVERY capped Bellman minimum, infinity tag and root test,
  including joins and least feasible c*. Check attaining predecessors and
  reconstructed original point; do not accept only a winning case/table row.
- Check every beta_U rule, actual witness objective/resource, global
  max/min aggregation and explicit final `Uhat<=(1+epsilon)beta`.

All operations are rational identities, signs, integer comparisons and
finite scans. The universal coverage proof ER5–ER13 makes these table
lowers original-domain lowers; the certificate does not rely on trusting
an empirical grid or a conditional optimizer oracle. A proof review of
these lemmas remains necessary; a rational transcript is not a substitute.

## 11. Explicit separations, examples and limits

Heterogeneous on intervals need not be normalized to common bands. For
example the archived coupled fixture has targets near 2^120, a native
upper bound 2^240, minimum lower bound 2^-200, a width 2^-320 and a
lower-endpoint perturbation 2^-160. Its band spread is 2^440. At the
tested probe the actual menus have sizes 385,2,2,130. These are arithmetic
examples of the bounds, not an industrial model or proof by sampling.

Chi can improve on the actual spectral promise. With
`K=diag(2^-240,1,2^240)`, actual condition is 2^480 but every chi_i=1.
The archived diagonal fixture retains arbitrarily encoded positive bands
and resource weights; its tested menus have sizes 194,50,2. The theorem
does not claim all diagonal problems are solved exactly; it gives the
stated feasible relative approximation/replay.

Signed pair factors are a substantive permitted case. Take a three-vertex
triangle with a_i=1, pair weight 1/8 and residuals
`x1+x2-3`, `x2-x3-1/7`, `x1-x3+1/9`.
Then K has diagonal 5/4, off-diagonals `+1/8,-1/8,-1/8` and
chi_i=55/54. The negative path joins the positive pair, so the usual sign
switching does not make it attractive. Positive heterogeneous bands and
fees give a literal ER1 instance with bag cardinality three. C0 includes
the three residual constants; h also includes their linear contributions.
This is an approximate bounded-width example, not a solution of general
one-positive-pair exact complexity.

Zero fees can give a nonzero exact zero optimum despite C0>0. For example
take `G0=x1^2+(x2-1)^2+(x1-x2+1)^2`, fees `(1/2,0)`, on bands
`[1,2]` and the singleton `{1}`, and upper row `x1+2x2<=10`.
The exact center `(0,1)` has native labels `(0,1)`, zero active fee and
G=0, while all-off costs C0=2. The positive fee at its OFF coordinate
does not prevent the exact zero branch in Section 2. Dropping that branch
or using min_i c_i as a positive scale would be incorrect.

One positive weighted UPPER row is essential to this proof: downward
rounding preserves it and scalar minimum-resource dominance handles it.
Weighted equality can require a discarded resource sum, as the earlier
two-item example in TR-U shows. The separately reviewed TR-B two-weighted-
upper boundary already applies to the common-band diagonal subclass,
so a general two-row extension cannot be inferred even at chi=1.
No new hardness claim is proved here.

Nonnegative local factors and the full constant are indispensable.
Rounding signed expanded monomials would destroy nonnegative indices/cap
pruning. Subtracting a constant could destroy both the energy scale and
the original-relative ratio. The theorem does not include negative activation
fees, nonpositive on lower bounds, extra label predicates, signed resources,
hypergraph factors, indefinite objectives, quartic losses, demand equality,
ramps, dwell/history or general UC. No application constraints are silently
removed. The result is not a generic condition-free or accuracy-bit
polynomial algorithm, even though some ill-conditioned diagonal cases
have favorable chi.

## 12. Actual predecessors, evidence and full-review scope

The [accepted tracking/resource theorem](tracking-resource-fptas.md),
TR-U, already supplies cost indices, minimum exact resource, full forgotten-
set bag joins and original-relative replay on common on[1,2]. The present
proof restates those recurrences with explicit heterogeneous clipped menus
and affine pair-square factors; no automatic theorem transplant is assumed.
It replaces the heavy-filter/unique-QP scale mechanism by a rational
energy-center producer. Both the actual condition comparison and the
stronger chi parameter need their own complete review.

The [weighted prior audit](../checks/weighted_resource_prior/scout.md)
records [Mittal–Schulz](../../literature/papers/mittal2013-a-general-framework-for-designing/original.pdf),
Theorems 2.4/3.3, physical pp.4–5 and exact-capacity knapsack on p.7;
[Bökler–Chimani–Jasper](../../literature/papers/bokler2026-one-exact-approximate-pareto-sets/original.pdf),
Definition 3/Theorem 6, pp.4–6; and
[Bai–Cardonha](../../literature/papers/bai2023-cardinality-constrained-continuous-knapsack-problem/original.pdf),
Algorithm 1/Theorem 1, pp.8–10. Exact capacity with cost/Pareto scaling
and one-exact resource dominance are established methods. Those source
contracts pay their finite exact/inverse oracles, zero-value restrictions
and utility/minimization conventions; the original continuous producer
and ratio here are separately proved.

[Bienstock–Chen](../../literature/papers/bienstock2024-solving-convex-qps-with-structured/original.pdf),
Theorem 14, pp.2–3, is a strong convex-block/indicator approximation
baseline. Its p.6 Thresholding already enforces heterogeneous positive
on minima exactly, while its general mixed rows have normalized tolerance.
Band flexibility alone is not a new principle. Dense-row representation
is not claimed impossible; the exact original-row/relative interface differs.
Classical completion of the square, ellipsoid coordinate bounds,
Cauchy–Schwarz and exact rational elimination are likewise credited
rather than presented as new geometry.

The [heterogeneous-band source audit](../checks/heterogeneous_bands_prior/scout.md),
247 frozen lines, checked actual production, portfolio, MRF and allocation
sources. [Gómez–Han](../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/original.pdf),
pp.8–10 Eq.(2)–(3), authentically has heterogeneous on bands and attractive
tracking/pair costs but no physical resource row; without that row exact
SFM is the stronger native baseline. [Bacci et al.](../../literature/papers/bacci2024-new-mixed-integer-nonlinear-programming/original.pdf),
pp.7–11, has real heterogeneous generator bands plus demand, ramp and
history rows; its restricted single-unit DP is a stronger exact baseline.
[Frangioni–Gorgone](../../literature/papers/frangioni2013-a-library-for-continuous-convex/original.pdf),
pp.1–2, already gives exact fixed-support separable allocation. The audit
found no complete native model with all target premises. It initially
considered the attractive/R-dependent question and later the chi contract;
it did not map this enlarged signed affine-pair class or review this proof.
No such mapping or worldwide novelty conclusion is inferred here.

The [bounded author scout](../checks/heterogeneous_bands_frontier/scout.md)
and its clipping diagnostic are preserved as immutable historical copies,
not rerun or relabeled current validators. The new package includes one
distinct clipped-menu/cost-DP integration diagnostic and exact author bit
support. Finite tests support arithmetic and implementation contracts;
they do not prove asymptotic bounds or supply either independent vote.
The separately frozen [nonnegative-fee addendum](../checks/ellipsoid_zero_fee_frontier/addendum.md)
is restated in full in Section 2, including every ordered scale/zero case;
it is author input, not an accepted premise. Its eleven finite fixtures
check all branches, 800 global energy identities, 1600 coordinate and
800 resource Cauchy checks, and 614 native feasible sample lowers. Its
2^-120 target example yields LB=2^-240 and 243 actual doubling probes.
That program/result is preserved without rerun. The original positive-fee
draft and bit support remain immutable checkpoints, not current coverage.
The integration diagnostic uses eleven actual doubling probes on a
five-vertex coupled star. It compares 154 ENTIRE finite DP tables with
separately enumerated menu assignments, replays 657 finite witnesses,
and reaches genuine joins, strict resource dominance, clipped offsets,
empty-on and capped-empty probes. Its exact ORIGINAL global reference
is a full-support KKT identity plus a coordinate-energy lower for every
other support, not a native optimizer call. The checked reference value
is 197/640; its feasible output value is 9883033/32000000 and aggregate
lower is 11/45, satisfying the requested epsilon=1 ratio. This is bounded
composition evidence, not a general implementation or universal proof.
Its finite fixtures use positive fees; they test that literal subclass of
the final nonnegative-fee input. Its eleven probes use the earlier valid
lower scale min(C0,cmin), so they check probe/DP/lower aggregation, not
the final producer's canonical ordered initialization on that fixture.
The separate eleven-case evidence covers the changed initialization,
without pretending the integration run tested all zero-fee instances.
Closed tracking/quartic sources and every old package remain unchanged;
no quartic extension is borrowed. No network, project-wide verification
or CI inspection was used.

BOTH fresh non-author ENTIRE full reviews must inspect ER1–ER19 and every
unnumbered input/output, geometry, wrong-probe, initialization, ratio,
bit, work, output, replay, example and source/scope claim. They must cover
all used support and historical/new evidence, especially full pair
constants/h, center/inverse heights, dyadic endpoint conventions, singleton/
empty/off-window menus, cheap-only gradient and PSD error, every nice-DP
transition and join, all capped minima, every-original-point lower and
actual-resource/relative output. This includes the entire nonnegative-fee
case split, exact zero witness, positive LB height and every changed
input/output/checker/scope claim. Root and every helper are authors. Until
both entire reviews and any required repair reconcile, all new claims
remain CANDIDATE 0/2.
