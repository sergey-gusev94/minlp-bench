# Variable-head pump cubic moments: exact support and controlled ray hulls

Date: 2026-10-26. Repository-only research and complete mathematical audit.

**Recommendation:** retain two candidates for independent review: an exact
support procedure for the band, and a ray-based SOCP approximation with a
proved error bound. Do not promote either as reviewed, historically new,
or demonstrated cheap in a solver. There is no exact, fixed-size conic hull
of the full band established here.

The useful reduction is different from the fixed-head Laurent lift. Fixing
the ratio `v=q/w` makes the **variable-head** physical domain an interval in
speed. Every cubic moment on that ray has an exact four-moment lift with
two 2-by-2 PSD constraints, hence two rotated cones. Keeping finitely many
rays and interpolating between them gives a certified outer approximation
with `O(epsilon^(-1/2))` ray blocks. This rate is necessary within this
finite-ray construction. A finite atom approximation instead requires
`Omega(epsilon^(-1))` atoms on a genuine two-dimensional source subdomain.

The exact support procedure uses cubic optimization in two variables. It
reduces the generic case to at most 86 algebraic candidate points, with
isolated-point systems of degrees at most `(3,4)`. Degenerate interior
critical curves are lines, and constant boundary arcs can be handled by
the same one-variable ratio partition. Thus a generic multivariable
quantifier-elimination fallback is avoidable for this source family.
These are support and encoding results, not measured runtimes or an
implemented separation oracle.

The source-specific constants below make the approximation quantitative.
In the nine nonconstant monomials through degree three, the maximum
coordinate error is at most `534*Delta^2/8`. Including cost normalized by
its source upper bound changes 534 to 13,500. The constants are conservative:
they imply about 111 or 555 subdivision intervals, respectively, for
coordinate error `10^-3`, before adding intervals needed at changes of the
active bounds. They do not establish a uniformly tiny formulation.

This file contains the full proofs and the limitations of these candidates.
It is the author's audit, **not an independent review of its own new
claims**. Two other agents must each reconstruct and review the whole
result before promotion. No child agents were created in this assignment.

## 1. Frozen inputs and independence

The assigned write directory is this directory. All prior author notes,
review files, model files, coordination files, and literature were treated
as read-only. Sixteen inputs were copied under [frozen](frozen) and hashed
in [inputs.sha256.json](inputs.sha256.json) before constructing the followup
proof. The checker verifies both the frozen copy and the current original
against each recorded hash. No prior reviewer verdict file was opened.
The following prerequisite **author** notes were read in full before
selecting the claim:

- `research-20261026-joint-convexification/directions/pump-moment-hull/note.md`;
- `research-20261026-joint-convexification/directions/pump-cubic-ideal-followup/note.md`;
- `research-20261026-joint-convexification/directions/pump-head-band-cuts/note.md`.

They already establish the seven-Laurent-moment fixed-head construction,
an affine-head-multiplier counterexample, the product-superlevel deduction,
and the rational nine-by-nine matrix localizer. None is a new result of
this report. In particular, the strong-baseline example used in Section 9
is credited to the frozen head-band author note, reconstructed independently
here, and is **already separated by its classical localizer**.

The original model and original retained literature were read directly,
including PDF text where the Markdown omitted equations. Exact source
comparisons appear in Section 10. The mathematical proof below was
reconstructed without reading prior verdicts. No external priority search
was performed or authorized.

## 2. Domain, retained coordinates, and source applicability

Use the literal rational decimals of
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
For station D, write

```
a = 34.92732674,  b = 2.03724124,  d0 = 63.61644904,
d_k = d0 + 5*k^2,  k in {1,2},
g_k(q,w) = a*w^2+b*q*w-d_k*q^2,
q in [6/25,29/50],  w in [7/10,1],
10 <= g_k(q,w) <= 33/2,
p(q,w) = c0*w^3+c1*q*w^2+c2*q^2*w+c3*q^3,
(c0,c1,c2,c3) = (17.4714791,-39.98407808,134.55943082,-135.88441782),
kappa = 0.309838295393634,  G = 42.066542469172,  C = kappa*G > 13.
```

Let `K_k` be this box and head band, with the optional pointwise bound
`p<=C`. The retained epigraph is `p/kappa<=gamma<=G`, provided `p>0` on
`K_k`. Positivity is proved in Section 3; it is not assumed on the larger
box. If the bounded cost epigraph is retained, the pointwise cap is
mandatory: it follows from its feasibility and is included in `K_k`.
If cost is omitted, omit both its coordinate and the power cap unless
the cap is independently retained as a domain restriction.

Write

```
Phi(q,w,gamma) = ((q^i*w^j)_(1<=i+j<=3), gamma/G),
H_k = conv Phi(F_k),
```

where `F_k` includes the bounded epigraph when cost is retained. The
constant moment is one. The approximation norm is the maximum norm in
these coordinates, with cost scaled as displayed. Head is recovered by
the exact affine identity `h=a*m02+b*m11-d_k*m20`; an error bound on a
separately scaled head coordinate must use this affine map. There is no
claim that an error `epsilon` in every moment is also an unscaled head
error `epsilon`.

The count reduction is valid here. Subtracting the two active identical
pump-head equations gives

```
(q1-q2)*(b*w-d0*(q1+q2)) = 0.
```

The second factor is negative on the source active bounds, since
`b-2*d0*(6/25)<0`. Therefore active flows agree and total station flow is
`Q=k*q`. The term `5*k^2*q^2` in the network loss must be retained.
The sorted gates leave three patterns: neither pump, the first pump only,
or both pumps. This reduction was already present in local work.

For a positive-count branch, the model equations give
`h=13+level_3-level_2`. The level boxes permit every scalar head in
`[10,33/2]`. Initial head is fixed at 12.9 and is better handled by the
existing exact Laurent lift. This report concerns the later, variable-head
local station block. It does not reconstruct individual level coordinates,
their distributional correlations, other stations, network balances, or a
whole-period hull.

The off pump in the one-active branch has head `a*w^2`, so its head
difference from the active station is `d0*q^2-b*q*w`. Its magnitude on the
box is less than 23, within the source off-gate bounds `[-2000,1095]`.
Thus these rows add no restriction to this local source domain. The off
pump's polynomial cost is zero and its cost coordinate can independently
range in its original interval. At the entirely off station, speed is
0.7 and its square and cube remain `0.7^2,0.7^3`; flows are zero, head is
free in its admissible band, and costs retain their original intervals.
The active head equation must not be imposed on that off branch.

Finite disjunctions are handled with a nonnegative branch mass and sums
of **all** retained original coordinates. Normalizing a positive mass
recovers the branch hull. A zero-mass branch contributes zero, as proved
for the ray cone in Section 4. The entirely off block is included exactly.
Errors do not add across count branches: a convex combination of branch
errors each at most `epsilon` still has error at most `epsilon` in common
coordinates. This is a statement about the specified local projection.

For more pumps, the effort is linear in the number of explicitly retained
branches. Identical sorted pumps with the same monotonic head law may
again permit counts; heterogeneous pumps or unsorted patterns need their
actual disjunction. Enumerating `N` counts is not polynomial in `log N`
when `N` is supplied in binary. No blanket count-compression claim is made.

## 3. Exact reduction to a radial interval

Set `v=q/w`, which is legitimate because `w>=0.7`. Then

```
q=v*w,
g_k(q,w)=A_k(v)*w^2,  A_k(v)=a+b*v-d_k*v^2,
p(q,w)=P(v)*w^3,      P(v)=c0+c1*v+c2*v^2+c3*v^3.
```

Every feasible positive-count point has `v>=6/25`. Also
`A_k(v)=g_k/w^2>=10`. The quadratic `A_k` is decreasing after `2/3`,
and `A_k(2/3)<10` for both counts. Consequently every feasible ratio is
less than `2/3`. It is enough to start with the compact interval

```
I_k = { v in [6/25,2/3] : A_k(v)>=10 }.
```

The four degree-three Bernstein coefficients of `P` on `[0,2/3]` are

```
174714791/10000000,
3863757787/450000000,
26507936101/1350000000,
4660905959/450000000.
```

All exceed 8. Bernstein basis functions are nonnegative and sum to one,
so `P(v)>8` throughout this interval. This proves `p>0` on `K_k`, and
keeps every denominator in the radial representation away from zero.
The Bernstein coefficients of `P'` have absolute value below 50; those
of `P''` have absolute value below 275. These bounds are checked exactly.

Define the positive functions

```
L(v) = max( 7/10, (6/25)/v, sqrt(10/A_k(v)) ),
U(v) = min( 1, (29/50)/v, sqrt((33/2)/A_k(v)), (C/P(v))^(1/3) ).   (1)
```

Omit the last upper function if the power cap is absent. Let
`J_k={v in I_k:L(v)<=U(v)}`. Then the following is an **exact bijection**:

```
K_k = { (v*w,w) : v in J_k, L(v)<=w<=U(v) }.                     (2)
```

To prove necessity, divide the flow bounds by positive `v`, the head
bounds by positive `A_k`, and the cap by positive `P`, taking positive
roots. These give exactly (1). For sufficiency, multiply these same
inequalities back and use positivity; every original box, head and power
inequality follows. Head is free to vary over its band in (2).

Each feasible ratio set is a finite union of closed intervals and isolated
points. Here is an explicit way to construct it without losing tangencies.
Each radial function is a positive root of a positive rational function:
its root order is 1, 2, or 3. Equate every pair by raising to the least
common multiple of their root orders and clearing **positive**
denominators. The resulting polynomial degree is at most six. For example,

```
sqrt(h/A)=(C/P)^(1/3)  <=>  h^3*P^2-C^2*A^3=0.
```

Positivity makes this equivalence exact; no sign-related extraneous roots
are introduced. Include the endpoints of `I_k` and all real roots of these
polynomials, test each open interval, and test every root separately.
Remove identically zero comparison polynomials: they mean equal functions,
not infinitely many breakpoints to enumerate. Multiple roots must still be
tested, including an isolated feasible ratio at which `L=U`. A closed
feasible interval of length zero is retained. Empty `I_k` or `J_k` means an
empty branch. Choosing an active lower and upper function on each retained
open interval gives a finite smooth partition; equality at its endpoints
follows by continuity.

All coefficients are rational. Each partition endpoint has bounded
algebraic degree, at most six from the displayed comparison equations
(or two from `I_k`). Store an endpoint with a defining polynomial and a
root-isolating rational interval; retain the appropriate real embedding.
Root multiplicity, root order, and equality of endpoints are exact algebraic
decisions. Merely sampling feasible rational ratios is not this partition
construction and can miss isolated components.

The endpoint formula and proof above are specific to this homogeneous
power with a proved positive `P`. For a different cubic, `P=0` and its sign
changes require separate cells; a positive lower cost creates additional
radial switches. General nonhomogeneous cubic caps need not leave a single
radial interval. Those extensions are not claimed here.

## 4. Exact cubic moment cone on each ray

Fix a feasible ratio `v` and abbreviate its interval by `[L,U]`. Introduce
four real numbers `y0,y1,y2,y3`, with `y0=lambda>=0`, and impose

```
[[y1-L*y0, y2-L*y1], [y2-L*y1, y3-L*y2]] >=PSD 0,
[[U*y0-y1, U*y1-y2], [U*y1-y2, U*y2-y3]] >=PSD 0.              (3)
```

Map the original monomials by

```
m_ij = v^i*y_(i+j),   i+j<=3.                                (4)
```

For normalized cost `z=gamma/G`, add

```
(P(v)/C)*y3 <= z <= y0.                                     (5)
```

**Claim R1.** Equations (3)--(5) describe exactly the mass-`lambda`
moment/epigraph cone on this ray. Each 2-by-2 PSD condition is a rotated
second-order cone, with nonnegative diagonal entries. There is no hidden
larger PSD block.

**Proof.** A nonnegative measure `mu` on `[L,U]` with moments `y_i`
makes the two quadratic forms in (3) the integrals of
`(w-L)*(a+b*w)^2` and `(U-w)*(a+b*w)^2`, so necessity follows.

For sufficiency when `L<U`, every polynomial `f` of degree at most three
nonnegative on `[L,U]` has the form

```
f(w)=(w-L)*sum_i A_i(w)^2+(U-w)*sum_i B_i(w)^2,
deg A_i,deg B_i <=1.                                       (6)
```

A short proof avoids appealing to an unproved moment theorem. The even
polynomial

```
Q(t)=(1+t^2)^3*f((L+U*t^2)/(1+t^2))
```

is nonnegative on the real line and has degree at most six. Pairing roots
with their conjugates, and using even multiplicity of real roots, expresses
it as two real polynomial squares of degree at most three. Average the
identity at `t` and `-t`. Each even part is affine in `t^2`; each odd part
is `t` times a polynomial affine in `t^2`. Substitute
`t^2=(w-L)/(U-w)` and divide by `(1+t^2)^3`. The even terms give `U-w`
times affine squares and the odd terms give `w-L` times affine squares,
with positive constants absorbed into those squares. Polynomial continuity
includes both endpoints. This proves (6).

The functional `ell(w^i)=y_i` is nonnegative on (6) by (3). The cone
generated by `(1,w,w^2,w^3)` on a compact interval is closed: bounded mass
bounds every coordinate, and the normalized convex hull of the compact
curve is compact. If `y` were outside this cone, finite-dimensional strict
separation would produce a polynomial nonnegative on the interval with
negative value under `ell`, a contradiction. Thus a representing measure
exists; conic Caratheodory permits four atoms. Formula (4) follows from
`q=v*w`.

For a fixed recovered measure, the possible integrated normalized costs
form the entire interval in (5). At each speed choose
`z(w)=P(v)*w^3/C+eta*(1-P(v)*w^3/C)`, with constant `eta in [0,1]`.
The cap used in (1) makes this pointwise feasible. Varying `eta` attains
every expectation in (5); if the interval has zero width, its endpoint is
already attained. Several independently bounded cost coordinates can use
different such choices on the same representing measure.

If `L=U`, both matrices in (3) are negatives of one another. Their common
value must be zero, giving `y1=L*y0`, `y2=L*y1`, `y3=L*y2`. Together with
the explicit `y0>=0`, this is the single-point ray cone. Omitting this
nonnegative mass condition at a degenerate interval would admit negative
mass. If `lambda=0`, the top-left entries of the two PSD matrices force
`y1=0`; their off-diagonal entries then force `y2=0`, and their remaining
diagonal entries force `y3=0`. Equation (5) gives `z=0`. Thus there is no
zero-mass leakage. This also proves the homogeneous disjunction claim.
The interval cone itself is classical; the new candidate is its use in
the full band approximation below. QED.

## 5. A certified outer SOCP approximation of the full band hull

Partition `J_k` at every change of active lower or upper function. On each
nondegenerate partition interval choose nodes including both endpoints,
with consecutive distance at most `Delta`. Include all isolated feasible
ratios. At every node use its exact cone (3)--(5), sum the branch masses
to one, and sum the mapped coordinates. Let the resulting compact convex
set be `H_nodes`. It is the **inner** hull of these physical rays.

Suppose every coordinate of the following parameterization has second
derivative in `v` bounded in absolute value by `M`, on each smooth piece:

```
w(v,xi)=(1-xi)*L(v)+xi*U(v),
q(v,xi)=v*w(v,xi),
z(v,xi,eta)=(1-eta)*p(q(v,xi),w(v,xi))/C+eta,
xi,eta in [0,1].                                           (7)
```

**Claim R2.** With `epsilon=M*Delta^2/8`,

```
H_nodes subset H_k subset H_nodes+[-epsilon,epsilon]^D.      (8)
```

The last set is an explicit convex outer approximation: use the node SOCP
and add one bounded error coordinate per retained feature. It is valid
before any numerical solver tolerances are considered. For every linear
objective vector `c`,

```
0 <= support(H_k,c)-support(H_nodes,c) <= epsilon*||c||_1.   (9)
```

**Proof.** A feasible physical point has some parameters `v,xi,eta` in (7).
If `v` is a node it is already in the corresponding ray hull. Otherwise
let consecutive nodes `s<t` in its smooth piece enclose `v`, and keep
`xi,eta` fixed. Both endpoint parameter values in (7) are feasible at their
respective physical rays, including power cap and cost bounds. Form their
convex combination with weights `(t-v)/(t-s)` and `(v-s)/(t-s)`.

For a scalar `C^2` function `f` on `[s,t]`, the error between `f(v)` and
this chord is at most `M*(v-s)*(t-v)/2 <= M*(t-s)^2/8` if `|f''|<=M`.
One proof subtracts the chord and compares the residual with the two
quadratics `+/- M*(v-s)*(t-v)/2`: their second derivatives bound the
residual's second derivative, and both vanish at the endpoints. Convexity
or concavity then bounds the residual between them. Apply this argument
to each feature of (7). One-sided derivatives at partition endpoints
suffice because the chosen active functions extend smoothly there.

Every physical graph point is therefore within `epsilon` in maximum norm
of an element of `H_nodes`. Apply the same construction to each atom of
a finite convex combination and use the same weights; coordinate errors
remain at most `epsilon`. The convex hull is compact, so limits preserve
the inclusion. Conversely every node ray is physically feasible, proving
the first inclusion. Maximizing a linear functional gives (9) directly.
QED.

This proof does not approximate a two-dimensional domain by its band
endpoints, impose the cap only in expectation, or assume that a rational
grid detects all feasible components. Each radial interval and every
partition endpoint is treated exactly. It also does not divide by
`U-L`: an interval collapsing at an endpoint or identically along a piece
causes no failure of (7). An isolated ratio is retained exactly, with its
whole radial interval.

There are four moment coordinates and two cones per node, plus a linear
cost interval when retained. The number of nodes is
`O(B+length(J_k)*sqrt(M/epsilon))`, where `B` counts partition endpoints
and isolated ratios. The degree-six construction bounds `B` independently
of precision for this fixed source family. This is output-polynomial in
`epsilon^(-1/2)`, **not** polynomial in `log(1/epsilon)`. The two cones per
node can be evaluated or optimized independently for support; they need
not be assembled into a large common algebraic number field.

An exact endpoint node can be algebraic. Formulation (3)--(5) is then an
algebraic-coefficient SOCP with bounded-degree coefficient encodings, not
an exact rational SOCP silently obtained by rounding. Rational nodes can
fill interval interiors; include their algebraic endpoints and any isolated
ratio separately. Bounded-degree real-algebraic isolation gives coefficient
approximations with polynomial bit work in input length and requested
digits. A rational implementation must propagate outward rounding errors
into the final cuts or formulate an additional certified enclosure. That
implementation has not been supplied or assumed here.

## 6. Explicit source derivative bounds

All bounds in this section apply on feasible smooth pieces, where the
selected functions `L,U` lie in `[0.7,1]`. On `I_k`,

```
v>=6/25,  v<=2/3,  A_k>=10,  |A_k'|<114,  |A_k''|<168,
P>8,  |P'|<50,  |P''|<275,  C>13.
```

For a selected head bound `r=sqrt(h/A_k)`,

```
r' = -r*A_k'/(2*A_k),
r'' = r*(3*(A_k')^2/(4*A_k^2)-A_k''/(2*A_k)).
```

Using `r<=1` gives `|r'|<=5.7` and `|r''|<=105.87`.
For a selected flow bound `r=q_bound/v`, its derivatives have absolute
values at most `25/6` and `625/18`. For a selected cap bound
`r=(C/P)^(1/3)`,

```
r' = -r*P'/(3*P),
r'' = r*(4*(P')^2/(9*P^2)-P''/(3*P)),
```

giving `|r'|<=25/12` and `|r''|<=2075/72`. Constant speed bounds have
zero derivatives. Consequently the convex interpolation in (7) satisfies

```
0<=q,w<=1,
|w'|<6,   |w''|<106,
|q'|<5,   |q''|<83.
```

A monomial with `d<=3` factors, each `q` or `w`, has at most `d` terms
where one factor is differentiated twice and `d*(d-1)` terms where two
distinct factors are differentiated once. Every undifferentiated factor
is at most one. Hence

```
|(q^i*w^j)''| <= d*106+d*(d-1)*6^2 <= 534.                  (10)
```

For normalized cost in (7), its second derivative is at most

```
534*(|c0|+|c1|+|c2|+|c3|)/C < 534*328/13 < 13500.           (11)
```

These inequalities prove the constants advertised above uniformly over
`xi,eta` and both active counts. Multiple cost coordinates normalized by
the same source bounds satisfy the same coordinate bound. If different
tariffs or caps are used, recalculate (11); the proof must not copy the
constant 13,500 without checking their product.

The broad ratio interval has length at most `32/75`. Thus before adding
partition overhead, a maximum step `sqrt(8*10^-3/534)` requires at most
111 intervals; with normalized cost, the analogous count is 555.
These are conservative subdivision counts, not observed solve times.
At the much smaller error needed for the prior strong-baseline certificate,
the uniform approximation can require tens of thousands of rays. Strong
baseline separation does not itself make this a cheap replacement for
the existing single localizer cut.

## 7. Exact support for the full band and the cost epigraph

**Claim R3.** For rational source data and a rational linear objective in
the retained cubic moments and bounded costs, support of `H_k` is exactly
computable with polynomial bit work in the coefficient length. Its
generic algebraic candidate count is at most 86 with the power cap, and
50 without it. This does not assert a practical uniform runtime, exact
strong separation at arbitrary moment points, or a small exact conic lift.

**Cost elimination.** For maximization, a cost coefficient `alpha>=0`
chooses `gamma=G`. A negative coefficient chooses `gamma=p/kappa`, since
`p>0` here. Zero coefficients can use either endpoint. Summing these
choices leaves one polynomial `f(q,w)` of degree at most three and a
constant. Thus support is a cubic maximization on `K_k`. The cap remains
pointwise in its domain. Finitely many costs with independent intervals
cause no combinatorial expansion.

**Candidate systems.** There are at most seven boundary polynomials:
the four box lines, `g_k-10`, `g_k-33/2`, and `p-C`. Signs select the
feasible side. Let `B_i` denote their zero polynomials and
`J_i=f_q*(B_i)_w-f_w*(B_i)_q`. Include:

1. the feasible part of `f_q=f_w=0`;
2. the feasible part of `B_i=J_i=0` for each boundary;
3. every feasible intersection `B_i=B_j=0`, `i<j`.

Both head curves are smooth: Euler's identity gives
`q*g_q+w*g_w=2*g`, so their gradient cannot vanish at positive head.
The capped power curve is smooth for the same reason:
`q*p_q+w*p_w=3*p=3*C>0`. Each box line is smooth.

At an interior maximizer, the gradient of `f` is zero. At a maximizer
with exactly one distinct active boundary, a sufficiently small
neighborhood of that boundary is otherwise feasible; differentiation along
its smooth tangent gives `J_i=0`. With two or more distinct active
boundaries, the point occurs in item 3. This includes tangencies, corners,
and isolated feasible points formed by boundary contacts; constraint
qualification for a collection of several active inequalities is not
needed. If the feasible set has no interior because two head bounds
coincide, remove the duplicate zero polynomial and apply the tangent
argument to the equality curve. For a degenerate box, first substitute
its fixed coordinate and solve the resulting univariate problem.

**Intersections really are finite in this source.** Distinct head levels
are disjoint. A head conic at positive head is irreducible even over the
complex numbers: its homogenized 3-by-3 quadratic-form matrix has
nonzero determinant, whereas a product of two linear forms has rank at
most two. The cubic `p-C` cannot have that conic as a factor. If
`p-C=(g-h)*(ell_1+c)` with `ell_1` homogeneous linear, comparison of
degree two first gives `c=0`; comparison of degree one then gives
`ell_1=0` because `h>0`, contradicting `C>0`. Box-line intersections
with head curves are finite. A vertical box line is not a component of
`p-C` because the coefficient of `w^3` is nonzero; a horizontal one is
not a component because the coefficient of `q^3` is nonzero. Distinct
box lines either do not meet or meet at one point. Duplicate box lines
are removed when a width is zero. Thus item 3 has finitely many solutions
for the stated source data.

**Critical degeneracies cannot be discarded.** A derivative can vanish
identically, an objective can be constant on an entire head or cap arc,
or the interior critical equations can share a component. Merely computing
a resultant and assuming it is nonzero would miss these cases. Here the
degree and radial structure give a more specific treatment.

First consider the interior. If both derivatives vanish identically, `f`
is constant; any feasible point is enough. Otherwise let `H` be their
polynomial gcd, allowing the gcd with an identically zero derivative to
be the other derivative. Its degree is at most two. Divide both derivatives
by `H` and solve their remaining, relatively prime, zero-dimensional
system; no point outside `H=0` is lost. If `deg H=1`, its zero set is a
line and both derivatives vanish on that line, so restriction of `f` to
the line is constant. Intersect the line with `K_k`, substitute an affine
one-variable parametrization, and test the resulting inequalities of
degree at most three. A single feasible sample of the line suffices.

If `deg H=2`, write `f_q=c*H`, `f_w=d*H` with constants `c,d` not both
zero. Equality of mixed derivatives gives `c*H_w=d*H_q`. In the invertible
linear coordinates `ell=c*q+d*w`, `t=d*q-c*w`, this says that `H` is
independent of `t`. Thus `H` is a univariate quadratic in `ell`. Its real
zero set is at most two parallel lines, possibly a repeated line, or is
empty. Isolate its real roots exactly and handle the corresponding lines
as above. This also covers the case where exactly one derivative is
identically zero. A nonconstant cubic therefore has no curved
positive-dimensional interior critical component. This proof includes
quadratics and lower-degree objectives by degree drops; a constant nonzero
gcd contributes no critical line.

Next consider a boundary. Each physical positive-speed boundary is one
smooth graph `(q,w)=(v*r_i(v),r_i(v))` on the connected interval `I_k`,
where `r_i` is one of the seven positive functions in (1). For a box
line, its radial function is constant or `q_bound/v`. The gradients
proved above do not vanish on any of these graphs, even before the
other domain restrictions are imposed. Compute `G_i=gcd(B_i,J_i)`.
The factor `G_i` either vanishes on this whole positive-speed graph or
nowhere on it. To see this, `B_i=G_i*(B_i/G_i)`, and the two factors
cannot both vanish at a point of the graph: that would make `grad B_i`
zero. Along the connected graph, the zero set of either factor is
therefore both closed and open. Test `G_i` at one algebraic point of the
graph to decide which case applies.

If the graph belongs to `G_i=0`, then `J_i=0` everywhere on it. Its tangent
derivative of `f` vanishes, so `f` is constant along the graph. Test
feasibility of this graph by the one-variable pair-comparison partition
of Section 3: require `r_i` to lie above every lower function and below
every upper function, and include isolated feasible ratios. Any feasible
sample gives its sole objective value. If the graph does not belong to
`G_i=0`, divide `B_i,J_i` by their full gcd and solve the remaining
relatively prime zero-dimensional system, retaining only feasible points
of the original positive-speed branch. The discarded common components
have no physical point. If `J_i` is identically zero, its gcd with `B_i`
is `B_i`, giving exactly the constant-boundary case.

The source `I_k` is an interval because it is a superlevel set of a
concave quadratic intersected with an interval. Empty or single-point
ratio intervals are handled first: an empty one has no support; a single
one is the univariate ray problem. No connected-graph argument is needed
in those cases. Line feasibility is also a univariate problem: clip the
affine line to the box and isolate all quadratic head and cubic cap roots,
including isolated feasible points. Algebraic line coefficients have
bounded degree because they came from a quadratic gcd.

This completes the degeneracy handling with polynomial gcds,
zero-dimensional algebraic systems and one-variable sign partitions.
There is no need here to compute an arbitrary multivariable critical
set's connected components. These operations are classical; the useful
extra reduction is that their dimension and degrees remain so small on
this source domain. As a separate correctness route, fixed-dimensional
quantifier elimination on
`exists(q,w): (q,w) in K_k and f(q,w)>=t` and isolation of the right
endpoint of its feasible `t` set also computes support. The original
Basu source justifies that general alternative and its bit model, while
explicitly warning about its practical constants. No version of either
complete algorithm is implemented in the arithmetic checker.

**Degree and encoding.** In the generic zero-dimensional case, the
interior system has degrees `(2,2)`, each box tangent system `(1,2)`,
each head tangent system `(2,3)`, and the cap tangent system `(3,4)`.
Bezout bounds their isolated complex solution counts by 4, 2, 6, and
12, respectively. Boundary degrees are `(1,1,1,1,2,2,3)`; their pairwise
product sum is 50. Hence a valid coarse count is

```
4 + 4*2 + 2*6 + 12 + 50 = 86.
```

Removing the cap gives pair-product sum 26 and total `4+8+12+26=50`.
These are upper bounds with duplicates and infeasible complex solutions
still counted; they are not counts promised in a degenerate critical
system before the line and constant-arc reductions. Isolated solutions
have bounded algebraic degree, at most twelve in the listed generic
systems. Use defining polynomials, isolating
intervals and exact signs; compare candidate values pairwise rather than
forming a common field for all candidates. Repeated roots, leading-degree
drops and an identically zero eliminant require the gcd and feasibility
procedures just proved, not numerical root guessing.

All input degrees, variable counts, and boundary counts here are fixed.
Clear rational denominators with positive factors; with only constantly
many coefficients this has polynomial bit growth. Fixed-dimensional
elimination and sampling then have polynomial bit work and coefficient
heights by the cited original theorem. Certified support approximation to
absolute error `epsilon` has polynomial bit work in input length and
`log(1/epsilon)`. This last precision claim concerns the algebraic support
oracle, not the number of cones in the ray approximation.

An exact support oracle by itself is not an implemented rational strong
separation oracle for arbitrary moment vectors. Generic optimization-to-
separation reductions need their precision, dimension and geometric
conditioning hypotheses. No such reduction is silently used here. The
result answers the support-oracle alternative in the assignment.

## 8. Structural limits: why finite heads or atoms do not give an exact band hull

**Claim R4.** Every physical `(q,w)` is exposed in the cubic moment hull
by the degree-two objective

```
f_(q0,w0)(q,w) = -(q-q0)^2-(w-w0)^2.                        (12)
```

Its maximum is zero and is attained only at the specified physical input.
Indeed the sum of two nonnegative squares is zero exactly at that point.
Any representing probability measure achieving zero is supported there.
Cost can remain an interval at that input; this does not affect the
moment-coordinate assertion.

It follows that a convex hull of finitely many complete head fibers is
strictly smaller than the true band hull whenever a feasible input has a
head different from every chosen level. This is true even if each chosen
fiber has its **exact** seven-Laurent-moment lift and its **exact** bounded
cost hull. A representing mixture of points on those fibers could achieve
the moment vector of the missing input only if every input were that
same missing point, a contradiction. Replacing each fiber by its exact
convex hull before mixing does not help; expand those representations and
apply the same argument.

The source contains a genuine two-dimensional subdomain for both counts.
The entire rational rectangle

```
q in [39/100,41/100],  w in [21/25,43/50]                    (13)
```

lies strictly inside both head bands and below the power cap. Independent
interval arithmetic in the checker certifies this for the full rectangle,
not merely its corners. The center has heads

```
k=1: 298980474897/20000000000 = 14.94902374485,
k=2: 250980474897/20000000000 = 12.54902374485.
```

For both counts, the Euclidean Lipschitz constant 171 for `g_k` on the
source box follows by bounding `|g_q|+|g_w|`. Thus the objective (12) at
this center has maximum at most

```
-( min(g_k(center)-10, 33/2-g_k(center))/171 )^2             (14)
```

on the two endpoint head fibers, whereas its true band support is zero.
The certified positive support gaps are at least approximately
`8.2265e-5` and `2.2220e-4`. The cap can only make the endpoint-fiber
support smaller. This is an exact structural counterexample to
convexifying only the band boundaries, with every mixed cubic retained.

It also rules out any exact finite atom polytope. More quantitatively,
suppose a hull of `N` feasible atoms approximates support of the moment
hull within `epsilon` for all coefficient vectors with `l1` norm at most
one. On (13), the nonconstant coefficients of (12) have `l1` norm at
most six. Therefore every input in the rectangle must be within Euclidean
distance `sqrt(6*epsilon)` of one atom. The union of `N` disks of that
radius must cover its positive area, so

```
N >= area(rectangle)/(6*pi*epsilon).                        (15)
```

This proves `Omega(epsilon^(-1))` for finite atom hulls. It does not bound
the size of an arbitrary extended LP with other vertices or of an SDP.

The ray rate in Section 5 also has a matching limitation within its class.
If `N` complete feasible rays give the same support tolerance, consider
the fixed speed `w0=17/20` across the rectangle. Each point `(q,w0)` must
be within `sqrt(6*epsilon)` of some point on a chosen ray. A ray has slope
`q=v_j*w`, with `0<=v_j<=2/3`; distance to its containing line is
`|q-v_j*w0|/sqrt(1+v_j^2)`. Consequently the intervals

```
|q-v_j*w0| <= sqrt(12*epsilon)
```

must cover `[39/100,41/100]`. Their total length is at most
`2*N*sqrt(12*epsilon)`, proving

```
N >= (1/50)/(2*sqrt(12*epsilon)).                            (16)
```

This is `Omega(epsilon^(-1/2))`, matching the ray construction's exponent.
It is a statement about feasible-ray inner hulls and their uniform support
error. It is not a lower bound against arbitrary conic lifts, adaptive
objective-specific cutting planes, or all outer SOCP representations.

There is a simpler dimension warning as well. On a domain containing an
open rectangle, the ten monomials of total degree at most three are
linearly independent as functions: a polynomial vanishing on an open
rectangle vanishes identically, first in one coordinate and then in the
other. With `m00=1`, their hull has affine dimension nine. The fixed-head
identities `ell[g-h]=ell[q*(g-h)]=ell[w*(g-h)]=0` reduce that fiber's
affine dimension. One cannot reuse those identities at a mean head in
place of a common pointwise head. Dimension alone does **not** exclude
a different small lift of the band.

## 9. Strong-baseline comparison, with its actual limit

The frozen head-band note supplies six rational atoms. They are repeated
here to make the comparison independently checkable:

```
(1/3,7/10), (1679/5000,7/10), (3203/7500,317/400),
(7627/15000,7/10), (4313/7500,19/20), (8663/15000,19/20).
```

For `k=1`, let `g=g_1-10`. Solve the six rational linear equations

```
sum prob=1,
E[g]=E[q*g]=E[w*g]=0,
E[q]=11/25,  E[w]=2019/2500.                                (17)
```

The independently written rational Gaussian elimination in
[check_exact.py](check_exact.py) gives six strictly positive probabilities,
stored in [certificate.json](certificate.json). All atoms satisfy the
sharp coordinate box of the bare head-10 curve and the pointwise power
cap, with positive power. Choosing `gamma=p/kappa` therefore proves
membership in the **entire joint box cubic moment and bounded cost hull**,
without pretending that a finite RLT or SDP relaxation is complete.

The bare input curve is
`w=f(q)=-e*q+sqrt(R*q^2+delta)`, with
`e=b/(2*a)`, `R=d_1/a+e^2`, `delta=10/a`. It is strictly convex because
`f''=R*delta/(R*q^2+delta)^(3/2)>0`, and increasing on the relevant box:
`2*d_1*q-b*w>0` there. Its left flow endpoint `qL`, where `f(qL)=0.7`,
satisfies `0.33255<qL<0.33256`; its upper speed at `q=0.58` lies between
0.95646 and 0.95647. The checker verifies all four endpoint signs.

The mean in (17) lies above this convex graph: `g(mean)>0`. It lies below
its endpoint secant because the smaller rational lower bound

```
0.7+(0.95646-0.7)*(11/25-0.33256)/(0.58-0.33256)
```

exceeds `2019/2500`. Increasing the left endpoint and reducing the right
endpoint height decreases this secant at the fixed interior mean, so the
display is indeed a lower bound. Jensen proves the graph lower bound;
mixing the Dirac distribution at the prescribed mean flow with the
endpoint distribution of that same mean proves that every intermediate
height is attainable. Thus the mean belongs to the **exact bare
two-dimensional fixed-head input hull**. Its realizing input law need
not agree with the six-atom cubic law.

Equation (17) includes every affine head multiplier. It also passes all
eight degree-three head-band RLT inequalities for `[10,33/2]`: the lower
ones vanish, while the upper ones reduce to `6.5` times nonnegative
expectations of the box slacks. These are strong, explicitly verified
baselines. The example is not claimed to satisfy the full network.

For completeness, the checker reconstructs a rational cubic separating
row from the already known matrix localizer without running its author
checker. Put `s=w+e*q` and

```
N = [[s,R*q,delta], [R*q,R*s,0], [delta,0,delta*s]],
f0=496+701*q-1000*w,
f1=-391-738*q+890*w,
f2=-241+195*q+192*w,
ell_N(q,w) = f^T*N*f.
```

On the true band, `s>0` and
`s^2-R*q^2=g_1/a>=delta`. The lower diagonal block is positive
definite and its Schur complement is
`(s^2-R*q^2-delta)/s>=0`, so `N` is PSD and `ell_N>=0` pointwise.
The exact six-atom expectation is below `-9/10` (about -0.97319).
The expanded cubic and its exact rational value are saved in the new
certificate. This is a **classical matrix-localizing cut already present
in the frozen head-band work**, not a new cut of this report.

Let `S` be the sum of absolute nonconstant coefficients of `ell_N`.
The node hull satisfies `ell_N>=0`, so its `epsilon` outer enlargement
satisfies `ell_N>=-epsilon*S`. The checker computes

```
epsilon0 = -E[ell_N]/(2*S) > 0, approximately 1.61409e-8.     (18)
```

The outer ray approximation at coordinate tolerance `epsilon0` still
rejects the six-atom baseline point. This proves a strict comparison of
the controlled band approximation with the stated strong baseline.
It does **not** prove an improvement over the nine-by-nine localizer:
that localizer already rejects this point. No example passing that whole
matrix-localizer baseline and failing the ray hull has been established
here. Finite experiments would not prove containment or completeness.

Equation (18) also exposes a practical limit. The normalized separating
gap is small. The conservative bounds give about 27,500 intervals using
moment error alone, or 138,000 with a common tolerance also imposed on
normalized cost, before partition overhead. The existing single
localizer row is much cheaper for it. The possible practical use of the
ray method is controlled support or approximation of arbitrary joint
objectives, rather than replacing that row to reproduce its known witness.

## 10. Original-source comparison and priority boundary

All paths below are local repository paths, present in the frozen input
manifest. The page numbers refer to the retained original documents.

**Actual source model.**
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`:
`e44/e50`, lines 317/329, give identical D head polynomials;
`e168/e174/e222/e228`, lines 565/577/673/685, give gated flow bounds;
`e468`, line 1165, and the speed bounds at line 3110 give `[0.7,1]`;
`e498`, line 1225, sorts the gates;
`e75/e516`, lines 379/1261, identify total flow;
`e240/e246/e264/e282`, lines 709/721/757/793, and `e720/e721`,
lines 1723/1725, give static head plus `5*Q^2`;
`e564/e618`, lines 1357/1465, impose the active head equality;
`e684/e690`, lines 1639--1658, give the displayed cubic and tariff;
cost upper bounds occur at lines 3164--3170. Later level bounds, for
example lines 2861/2873, give the head band. Nonnegativity of the cost
comes from the source positive-variable declaration, not an invented
lower power bound on the larger box. Existing cubic coordinates are
defined by `e900` onward and `e1170`--`e1180`, including the ungated speed
cube. On/off cost and speed cubes must be mapped separately.

**Existing source deductions and scalar cubic hulls.**
`paper-open-minlplib/sections/B8-waterno2.tex`,
`eq:waterno2-model` and the proof at lines 169--179, supplies prior source
physics and equal active flows. `results/shared-variable-term-links.md`,
the part headed “The exact hull of (x,x²,x³) in Gurobi,” already has the
two-cone scalar cubic hull and qualified computational evidence. The
two-cone moment ingredient R1 is therefore not new even within the
repository. The proposed difference is the exact speed interval (1) and
the certified common-ratio interpolation of **all** retained moments and
the capped epigraph over the band.

**Original interval-moment literature.**
`literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`,
printed pp.18--20, Section 5.1, gives the odd/even interval moment
matrices, their homogeneous cones, and Corollary 5 for powers and inverse
powers. Its Section 2 gives positive projective transformations and the
support/separation equivalence under that specific map. The PDF equations
were read directly with `pdftotext`, since several are missing from the
stored Markdown. This is direct prior art for the moment cone and for
the earlier fixed-head Laurent method. A ratio substitution, a scalar
moment cone, or finite disjunction alone is not a novel result.

**Original pump polynomial convexification.**
`literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`
and its retained `fulltext.md`: Chapter 5, Sections 5.4--5.5,
Algorithms 5.2--5.3, printed pp.120--127 (PDF pp.130--137), especially
Example 5.41, discusses bivariate cubic pump costs on this n9p3a11
network. Printed pp.122--123 state the box-domain setting and the six to
eight tight supporting planes per cost constraint; p.125 describes their
computation and observed improvements. Thus “bivariate cubic pump cuts,”
“cheap pump convexification,” and “a few supporting planes” are already
established locally. Its inspected passages do not give (1), the common
ray moment approximation with the explicit error (8), or the bounds
(15)--(16). That limited comparison does not establish external priority.

**Original real-algebraic algorithm source.**
`literature/papers/basu2011-algorithms-in-real-algebraic-geometry/original.pdf`,
printed p.11, Theorem 2.15 and the Block Elimination discussion, supplies
sampling and sign-cell invariance. Section 2.3.1 on pp.11--12 gives
univariate sign determination. Theorem **2.16** on printed p.12 gives
quantifier elimination and integer coefficient-height bounds. Section 2.4
on p.13 specifies dense polynomial input. The same printed pp.12--13,
Remark 2.17, explicitly notes the practical expense of infinitesimal
perturbations and algebraic limits. These exact original pages were read
with `pdftotext`. In this retained version, 2.18 is a **definition**, not
the quantifier-elimination theorem; a nearby local result's 2.18 citation
must not be copied into this report.

This source supports polynomial bit complexity after fixing dimension and
degree. It does not prove that a generic algebraic support call is cheaper
than the localizer or the existing scalar cones. That practical inference
would require an implementation and targeted comparisons.

**What may constitute a contribution.** The candidate contribution is a
source-specific constructive approximation and support reduction for the
whole head band, with a matched ray-count exponent and explicit cost-cap
handling. Interpolation estimates, interval moments, homogeneity, exposed
moment points, algebraic critical points and fixed-dimensional elimination
are existing ingredients. No external-priority clearance or general new
moment theorem is claimed. A broader local literature search might reveal
the same combination; absence from the few inspected sources is not
evidence of priority.

## 11. Claim-by-claim verdict and required review

- **R1, exact four-moment ray cone:** proved here, including zero mass,
  coincident endpoints and cost caps. The core moment theorem is classical
  and already used locally. Correctness is distinct from contribution.
- **R2, full-band enclosure and `Delta^2` error:** the standalone proof
  uses common `xi,eta` parameters at neighboring feasible rays and retains
  all partition breakpoints. This is a new candidate in this assignment;
  two other complete reviews are required.
- **Explicit constants 534 and 13,500:** proved with rational derivative
  and Bernstein bounds and checked exactly. They apply to the displayed
  scaled coordinates and source tariff/cap. They are conservative and
  provide no observed runtime evidence. Two other reviews are required.
- **R3, exact band support:** proved via complete critical-set coverage,
  critical lines, constant radial boundary arcs and original algorithm
  bounds. The
  generic 86-point bound does not cover positive-dimensional systems as
  a literal point count. The separate line and boundary procedures handle
  those systems. This is an exact support result, with practical
  affordability unproved. Two other reviews are required.
- **R4, finite-head failure and atom/ray lower bounds:** proved from the
  exposing quadratic, a full feasible rectangle, and explicit covering
  estimates. The scope is exactly the specified finite-head, atom and ray
  constructions. It establishes no obstruction to a different small SDP
  or SOCP lift. Two other reviews are required.
- **Strict strong-baseline comparison:** exact reconstruction passes. It
  uses an already known localizer cut to certify that sufficiently accurate
  ray outer hulls exclude the prior point. It is not a new example beyond
  that localizer and not evidence that the approximation is cheaper.
- **Full variable-head exact conic hull:** unresolved. No proof here makes
  the finite ray hull exact, and Section 8 disproves that possibility on a
  genuine band for finitely many rays. A different small conic lift has
  not been excluded.
- **Historical novelty and practical solver value:** unresolved. No
  benchmark, solver integration or external search was authorized or run.

The main corrections to tempting but unsupported claims are substantive:
band-boundary fibers do not suffice; sampling a ratio grid can lose
isolated feasible components; finite ray unions are inner hulls until
explicitly enlarged; a zero-width interval needs nonnegative mass;
algebraic nodes cannot be rounded into exact rational cones without an
error calculation; generic critical points do not cover constant critical
arcs; and a small algebraic degree does not establish small runtime.

The strongest next review target is the complete R1--R4 package, including
the source map, scale of (18), and every boundary/encoding case. A
component-only audit would not discharge the requested independent
reviews. New counterexamples, better constants or broader generalizations
invented by a reviewer would themselves need two other reviewers before
promotion.

## 12. Targeted commands, results, and final recommendation

The actual command log is [commands.md](commands.md). The main reproducible
check is

```sh
python3 -B research-20261026-joint-convexification/directions/pump-band-exact-followup/check_exact.py
```

It passed, verifying 16 frozen/current input hashes, the exact positive
Bernstein and derivative bounds, the full source rectangle for both counts,
degree-six comparison polynomials, 15 ray-cone boundary cases, 5,148 exact
interval-certified coordinate interpolation checks across nine combinations
of count and active bounds, and an
independent six-atom strong-baseline reconstruction with the rational
localizer cut. Its result and exact data are in
[certificate.json](certificate.json). The checker is standard-library
arithmetic; it does not implement the complete root partition, the exact
band support algorithm, an SOCP solver or a separation routine.

The finite interpolation checks exercise constant, flow, head and power
cap bounds with lower/upper speed collapse parameters and both cost
endpoints. The universal guarantees come from Sections 3--8, not the
number of tests. Hash verification was repeated after the report was
written. No project-wide verification or CI inspection occurred.

The result worth keeping is a controlled approximation of the whole
variable-head joint moment hull, accompanied by a complete exact-support
construction and precise limitations of finite fibers. It is beyond
adding another known matrix-localizing cut, but it is not an established
small exact band hull or an empirically cheap method. Keep it as an
unpromoted candidate until the parent obtains two independent full
reviews. Do not start another research topic under this assignment.
