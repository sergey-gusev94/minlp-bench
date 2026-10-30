# Strict section slack bounds a floor price and its deletion loss

2026-10-27. **PT0–PT5 and every supporting proof, example, helper,
scope and cost claim remain 0/2 fresh full independent mathematical/issue
reviews.** This is a small analytic clarification. No actual floor-priced
record or native workload is supplied, and no operational benefit is
claimed. There is no numerical LP, new endpoint/price/basis/matrix search,
repair, component selection or additional actual-data fixture.

A strictly higher-value same-support section provides a checked floor
slack sigma. For a valid finite-box-completed endpoint certificate, its
normalized floor price eta satisfies `eta<=delta/sigma`, where delta is
the **endpoint** primal-minus-bound gap. Removing only that price and
recomputing the ordinary box correction gives a valid no-floor bound
whose possible precision loss is at most

```
delta*(T-v_boxmin)_+/sigma.
```

The actual corrected bound must still be computed. This is classical
one-row gap/complementarity, a multiplier-margin argument and existing
residual correction, not a new dual method, compiler or support producer.

## PT0. Matched LP, supplied section and price normalization

Let R be a compact polyhedron inside a finite closed box X=[l,u] in
R^N. All its actual affine rows, equalities and bounds are retained.
Write the affine economic objective and fixed endpoint direction as

```
v(x)=c*x+c0,                  d(x)=h*x+d0.
K={x in R:v(x)<=U},           B={x in R:T<=v(x)<=U}.
```

Assume K is nonempty. Supply a feasible section s on K such that, for
every p in K,

```
s(p) in R,     d(s(p))=d(p),     v(s(p))>=b>T,
U>T.                                                    (1)
```

For example, accepted CCFP or CFB revision 2 supplies a component-retaining
section preserving any objective supported on its retained coordinates,
together with a section-cost lower bound. Their non-strict gate alone
does not supply (1): both strict comparisons must be checked. The section
can be LP-only and need not satisfy the upper cutoff. Its construction,
complete feasibility and uniform value bound are paid premises, not an
oracle acquired by this packet. The proof needs equality of d values,
not preservation of an LP basis or every coordinate.

For scalar t write `t_+=max(t,0)`. Use the **normalized** floor row

```
-c*x <= c0-T,                price = -eta, eta>=0.       (2)
```

All <= row prices use the minimization convention y<=0; equality prices
are unrestricted. The upper row is `c*x<=U-c0` and remains in every
certificate below. Constants in v, d and row encodings are retained.
A row stored as `kappa*(T-v)<=0`, kappa>0, with price `-eta_hat` has
normalized eta=kappa*eta_hat. Every price/slack/product and bound below
uses eta, not eta_hat. This is not invariant under changing the row
normalization while keeping its numerical price unchanged.

## PT1. A same-d primal with uniform floor slack

Set

```
sigma=min(b-T,U-T)>0,                 H=T+sigma.
```

For any supplied p in K, keep it if v(p)>=H. Otherwise put s=s(p) and

```
theta=(H-v(p))/(v(s)-v(p)),
p+=(1-theta)*p+theta*s.                              (3)
```

Then p+ belongs to B, d(p+)=d(p), and `v(p+)-T>=sigma`.

*Proof.* If p is kept it already satisfies these claims, because
H<=U. In the other case, v(p)<H<=b<=v(s), so the denominator is strictly
positive and `0<theta<=1`. Convexity of the uncut R places p+ in R;
affineness gives v(p+)=H<=U and d(p+)=d(p). Also H-T=sigma. Equality
v(s)=H allows theta=1. A point already at H is kept, so no zero division
occurs. No strict slack for any other row is required. QED.

Thus min_K d=min_B d. Indeed B is a subset of K, and every p in K
has a same-d point in B. Both sets are nonempty and compact, so extrema
are attained. Retarget an exact K minimizer: it is an exact B minimizer
with floor slack at least sigma. This is a direct strict-slack version
of the accepted section interpolation, not a new projection principle.

## PT2. Complete a certificate before measuring its floor price

List all true base rows, equalities and the upper-cutoff row as
`a_i*x<=beta_i` or equality, excluding only the designated floor. Let
their exact sign-valid prices be y_i. Explicit box rows/prices may be
part of this list and remain fixed; duplication with X is harmless.
Put

```
r=h-sum_i y_i*a_i-eta*c,
m_X(r)=sum_j min(r_j*l_j,r_j*u_j),
L=d0+sum_i y_i*beta_i+eta*(T-c0)+m_X(r).             (4)
```

The last term is the standard finite-box residual completion. It supplies
a valid band lower bound even without exact stationarity. At any x in B,

```
d(x)-L
 = sum_(<= rows i) (-y_i)*(beta_i-a_i*x)
   + eta*(v(x)-T)
   + sum_j [r_j*x_j-min(r_j*l_j,r_j*u_j)].           (5)
```

Equality terms vanish because their true rows hold exactly. Every displayed
term is nonnegative. This follows by expanding (4), including d0/c0;
the floor contribution is exactly eta*(v(x)-T). Each box term is
`r_j*(x_j-l_j)` when r_j>=0, or `(-r_j)*(u_j-x_j)` when r_j<0.

Let p be a validated feasible primal from either B or K. In the latter
case PT1 first supplies its same-d band representative. Define

```
delta=d(p)-L=d(p+)-L>=0.
```

Apply (5) to PT1's strictly slack p+, obtaining

```
delta >= eta*sigma,              eta <= delta/sigma. (6)
```

This is an endpoint-task gap for the fixed signed direction d, not an
economic root gap, primal infeasibility residual or solver tolerance.
Approximate **optimality** is allowed only after exact feasible-primal
validation and rigorous certificate completion. Numerical prices alone,
uncertified residuals or approximate feasibility do not meet the premises.
Finite-box correction handles a stationarity residual, not a wrong
inequality-price sign. Such a sign must be rejected or otherwise supplied
as a separately sign-valid record; no price repair is performed here.

For **every exact optimal completed certificate** on B, eta=0. Choose
an attained K minimizer and retarget it by PT1. Its d value is the common
exact optimum and its floor slack is at least sigma. Pairing it with any
optimal completed certificate makes delta=0 in (6), so eta=0. This is an
all-optimal-certificate statement, without a unique basis, strict
complementarity or full Slater premise. Standard finite-box LP duality
also admits exact optimal row/bound certificates for this nonempty
bounded LP; the conclusion applies to each such certificate. It does
not bound arbitrary equality or other row prices.

## PT3. Delete only the floor price; quantify possible precision loss

Keep all other row prices, including the upper cutoff and any explicit
bound/equality prices, unchanged. Delete (2)'s contribution and recompute
the standard completion on the **same current box**:

```
r0=r+eta*c,
L0=d0+sum_i y_i*beta_i+m_X(r0),
v_boxmin=c0+m_X(c).                                  (7)
```

L0 is a valid no-floor lower bound on K. The old implicit box completion
may change; retaining arbitrary old floor-dependent bound prices without
this recomputation is not the operation. Direct subtraction yields

```
L0-L=-eta*(T-c0)+m_X(r+eta*c)-m_X(r)
    >=-eta*(T-v_boxmin).                             (8)
```

*Proof.* For every x in X, `(r+eta*c)*x>=m_X(r)+eta*m_X(c)` since
eta>=0. Minimize over X to get `m_X(r+eta*c)>=m_X(r)+eta*m_X(c)`;
substitute into the equality in (8). This proves the claim with the
constant c0 included. QED.

Define the actual loss `loss=(L-L0)_+`. The checked bound is

```
loss <= eta*(T-v_boxmin)_+
     <= delta*(T-v_boxmin)_+/sigma.                  (9)
```

The old and transported primal upper values are the same d(p), so the
new bracket gap is delta0=d(p)-L0>=0, and
`delta0<=delta+delta*(T-v_boxmin)_+/sigma`. If L0>L, actual precision
improves and loss=0; no negative “loss” is required. Compute L0 from (7)
and report its actual loss; (9) is an allowance, not an observed loss.
A small delta alone need not make the allowance useful when the current
box economic minimum is very low or sigma is small.

The flat bound L0 embeds with price 0 after **any replacement floor T'**
whose semantic same-d support transfer is separately admitted at this
same R,U by CCFP/CFB or another valid section gate. Retarget p with that
gate to get a feasible new-band point with the same d(p); its bracket
uses the computed L0 and the old allowance (9). T' needs only its
non-strict semantic gate, not this old strict margin. This is reuse of
the newly completed flat bound, not unchanged validity of the old
floor-priced vector. No basis, LVB representation, runtime or cross-state
matrix transport is claimed.

## PT4. Authorized exact sharpness family and strictness boundaries

All examples here are generic analytic checks, not retained records or
native performance evidence. No optimizer or vertex enumeration is used.

**Whole sharpness family.** Let x,z in[0,1], v=-x-z, T=-3/2, U=-1/2,
and minimize d=-x. Include the redundant true base row -z<=0. Retain x
and delete z: s(x,z)=(x,0), so v(s)=-x>=b=-1>T, and sigma=1/2. For
every eta in[0,1], choose floor price -eta on x+z<=3/2, base price
-eta on -z<=0, and upper price 0. Formula (4) gives

```
r=(-1+eta,0),             L=-1-eta/2.
```

The point p=(1,0) is band feasible, d=-1 and floor slack 1/2. The box
implies d>=-1, so p is an exact endpoint minimizer. Its gap is
delta=eta/2, making eta=delta/sigma exact. Dropping only the floor keeps
the base price -eta and gives

```
r0=(-1,-eta),             L0=-1-eta.
```

Here v_boxmin=-2, so T-v_boxmin=1/2 and
`loss=eta/2=delta*(T-v_boxmin)/sigma`. Both constants are sharp for
every eta in[0,1], including eta=0 and eta=1. At eta=0 the old certificate
is exact and has floor price 0, consistent with PT2. The proof for the
whole interval is just `-1+eta<=0`, these affine residual/box formulas
and the feasible p; checking sampled parameters is supplemental.

**Upper-cutoff strictness.** On the same unit box take v=-x-z and
T=U=-1, but the permitted **constant affine** query d=0. The section
s=(0,0) preserves d and has b=0>T. The band is nonempty at (1,0).
For any M>=0, assign prices -M to both floor x+z<=1 and upper
-x-z<=-1, and zero to other rows. Their normals and RHS contributions
cancel, leaving residual0 and exact bound L=0 at arbitrary eta=M.
Thus U>T cannot be dropped from this strict-margin statement, even
with b>T. This is a degenerate affine-direction boundary, not a
nonconstant ordinary-endpoint fixture. Sigma is zero and (6) has no
positive denominator.

**Section-margin strictness.** Take x in[0,1], v=d=-x, T=b=-1 and
U=0>T. The identity section preserves d and has v(s)>=b, but no strict
section margin. The floor is x<=1. Floor price -1, upper price 0 gives
residual0 and exact support bound -1, attained at x=1. Its normalized
eta=1 is positive at exact optimality. Hence b>T is also substantive.

No additional fixture is used. Neither boundary refutes non-strict
semantic projection transfer; each removes a strict premise needed for
the price conclusion. When K is empty there is no validated primal,
delta or finite attained endpoint claim; PT0 explicitly assumes nonempty
K. Equalities and zero-width boxes require no Slater exception in PT2/3.

## PT5. Paid validation, section, sparse update and encoding costs

Let N be variables, H the complete explicit row/bound/objective incidence
and record size, and Hr the coefficients of nonzero-priced rows. Validating
an untrusted record requires full row IDs, senses, price signs, constants,
current box/objective/floor identity and validity scope, and an old residual
replay: O(H+N) index/rational work from expanded input, or O(Hr+N) for
the residual arithmetic **after** trusted row indexing/sign validation.
Full feasible-primal replay separately costs O(H+N). Section acquisition,
uniform feasibility/value-bound certification and oracle data are paid
prerequisites. This packet supplies none for an arbitrary LP.

Given a trusted dense point and a validated section evaluation, computing
v,d, sigma, theta and (3) costs O(N) rational arithmetic plus the actual
section-evaluation cost. Materializing a full retargeted point costs N
fields. No such new retained point is constructed here. From a trusted
cached residual/RHS record, (7)'s update, economic box minimum and exact
loss/allowance cost O(N) rational work and O(N) residual entries, plus
the encoded floor-row/objective support. With indexed sparse c one can
update only its touched residual/box terms; no sublinear full-validation
or full-output promise follows. This is existing B0/S1 maintenance.
The O(N) update kernel assumes a trusted handle to retained row prices.
If a complete flat price-vector copy is requested, also charge its number
of stored row-price entries, every row-ID/normalization encoding and their
actual output bytes; unchanged prices are not free printed output.

For k requested dense witnesses or residual vectors, charge their actual
Omega(kN) fields and encoded bytes. A scalar bound record can remain
scalar only if the checked matrix/prices/residual provenance is referenced
and already paid. No flat basis, optimized dual, LVB normalization or
precision refinement is acquired by deleting one price.

If encoded rational inputs have at most B numerator/denominator bits,
an objective or row dot product of t terms may have O(tB)-bit intermediates
under direct summation. Sigma and theta use those evaluated value lengths;
the divisions in (6)/(9) pay the strict-margin encoding, including a very
small rational sigma. Price-drop products use the current eta/c lengths,
and direct finite-box sums may grow with N. Charge every multiply,
addition, comparison and gcd at its actual integer lengths. Arithmetic
counts do not give a near-linear bit-runtime or useful precision constant.

The checker is read-only by default and uses exact Fraction arithmetic
only on the authorized family at eta=0, eta=2/5, eta=1 and the two specified
boundaries. The general interval proofs remain analytic. It reads and
hashes all source pins; hashing uses whole-file buffers, so its transient
source memory includes Bmax, the largest file's byte size. Stored decoded
model/check data and output bytes are additional; abstract entries are not
silently counted as bytes. Source parsing, repeated replays and encoding
remain paid. No relevant actual record, workload, favorable native margin
or operational saving is established by this analytic contract.
