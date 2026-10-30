**Independent complete review: variable-head pump band support and ray approximation.**

Date: 2026-10-26. Reviewer directory:
`research-20261026-joint-convexification/reviews/pump-band-rays-first-r1`.

**Recommendation.** Accept the mathematical package for the explicitly defined
local source domain: the exact radial description, exact ray moment cone,
second-order outer enclosure, exact algebraic support procedure including its
positive-dimensional cases, and the two approximation-class lower bounds.
The generic 86-point statement is valid only for isolated candidate systems.
There is no mathematical blocker in that stated package. This is one
independent complete review; the parent must obtain the other required
independent complete review before promotion. Historical priority, practical
solver advantage, an exact fixed-size hull of the band, and a global separator
remain unestablished. The known localizer already rejects the baseline example.

The representation qualifications below are part of this verdict. In
particular, exact algebraic knots are retained, costs impose a pointwise cap,
all nine nonconstant moments are kept, and disjunctive error variables scale
with branch mass. None of these can be replaced silently by an ordinary
floating-point implementation.

**Inputs and independence.** I froze 22 files before the mathematical review:
the report, checker, certificate, input manifest, command record, handoff hash
file, and the 16 underlying source/prior-author inputs. Their paths, sizes,
and SHA-256 values are in [inputs.sha256.json](inputs.sha256.json); the copies
are under [frozen](frozen). The assigned report is exactly 1,024 lines with
SHA-256
`6197f74ffb942ee4da925094a94b0f74c8a985c968cd5b0046b8e300becaa4b3`.
The checker hash is
`04122bc15aac44b7ccf929fa140d6d3f89e60a81347d2881c22b3be06416308c`;
the certificate hash is
`ebb201881e97421ed60d78d2080f24050cd92cffd976807b53ba86606e4993f4`.
These agree with the frozen handoff. I read the report as an author research
report, not as an independent verdict. I reconstructed the entire package
before consulting the prior author constructions for attribution; no parallel
or earlier independent reviewer verdict was opened at any point. No child
agent was created. All writes were inside this review directory.

The final checks verify all 22 frozen and current originals. The checker
replay used a separate repository-shaped tree inside this directory, since
the original checker writes `certificate.json` beside itself. I did not run
it in its original directory. The replay includes the current 15 cone boundary
cases; it does not rely on the older parent replay for those cases.

**Objects and source map.** Use the literal decimal tokens as rational
numbers. For station D set

```
a = 34.92732674, b = 2.03724124, d0 = 63.61644904,
dk = d0 + 5*k^2, k = 1 or 2,
gk(q,w) = a*w^2 + b*q*w - dk*q^2,
p(q,w) = 17.4714791*w^3 - 39.98407808*q*w^2
         + 134.55943082*q^2*w - 135.88441782*q^3,
kappa = 0.309838295393634, G = 42.066542469172, C = kappa*G.
```

The branch domain is the compact set with
`q in [.24,.58]`, `w in [.7,1]`, `10 <= gk <= 16.5`, and, when the
bounded cost epigraph is retained, `p <= C`. Its epigraph has
`p/kappa <= gamma <= G`; positivity below makes the original nonnegative
cost lower bound redundant on this branch. The features are

```
q, w, q^2, q*w, w^2, q^3, q^2*w, q*w^2, w^3, gamma/G.
```

Dropping cost drops its feature and, unless independently retained, its cap.
The constant moment remains exactly one. The ordinary convex hull of these
features is compact, so it agrees with its closed convex hull. This is a
bounded epigraph hull, not an unbounded epigraph or a homogeneous closure
with extra directions. An empty branch has support `-infinity` in the
extended-real convention and contributes no disjunctive mass.

I inspected the frozen original GAMS file
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`
directly. Exact markers are: `e44/e50` (lines 317/329, identical pump head
laws), `e168/e174/e222/e228` (565/577/673/685, gated flow bounds), `e468`
(1165, speed gate), `e498` (1225, sorted gates), `e75/e516` (379/1261,
total station flow), `e240/e246/e264/e282` (709/721/757/793, pressures and
station head), `e720/e721` (1723/1725, loss `5*Q^2`), and
`e564/e570/e618/e624` (1357/1369/1465/1477, active head equality).
`e684/e690` (1639--1658) give the cubic and kappa; bounds 3164/3170 give G.
The positive-variable declaration includes both costs. Bounds 2860--2885
give fixed initial levels 4.1 and 4 and later level boxes [2.5,5] and [2,6].
The speed bound is at 3110. These sources yield initial static head 12.9
and later static head `13+level_3-level_2` in [10,16.5]. Every scalar value
in this latter interval is achievable by those two level boxes alone.

For clarity, the first pump's nine feature coordinates are
`x362,x542,x926,x147,x986,x927,x767,x766,x987`, respectively.
`e900/e902` (2083/2087) define its flow square/cube;
`e1170--e1180` (2623--2643) define the products and shared speed powers.
In particular, `x987=w^3`, whereas `x765=b44*x987` is gated. They agree
on an active branch and differ on an off branch. The second pump uses
`x374,x938,x939,x171,x797,x796` for its flow-dependent coordinates, with
the same ungated shared-speed powers and gated cube `x795`.

Subtracting two active head equations gives
`(q1-q2)*(b*w-d0*(q1+q2))=0`. The second factor is strictly negative:
`b*w-d0*(q1+q2) <= b-2*d0*.24 < 0`. Thus equal flows follow, and
`Q=k*q` gives precisely `dk=d0+5*k^2`. Using `d0` instead would change
the domain. The sorted binary patterns are 00, 10, 11. In pattern 10,
the off pump has zero flow and head `a*w^2`; its difference from station
head is `d0*q^2-b*q*w`. Its absolute value is bounded conservatively by
`d0*.58^2+b*.58 < 23`, within [-2000,1095]. Its power polynomial is
zero, and its cost retains the independent interval [0,G]. In pattern 00,
`e468` forces w=.7, hence ungated square/cube .49/.343; the station static
head remains free in the selected band. Imposing the active head equation
on that branch would be wrong.

These statements concern the specified local projection. They do not
recover individual level distributions, time-link/collocation rows, other
stations, balances, or an exact whole-period/network hull. The report makes
no such claim. Its finite branch disjunction is valid when every original
retained coordinate is summed with the same branch weights. With N explicit
counts, the effort is linear in N, not polynomial in the binary length of N.
Heterogeneous pumps do not inherit this count reduction.

**Radial domain: independent proof and verdict.** Put `v=q/w`. Since w is
positive, this loses no point and gives

```
Ak(v) = a+b*v-dk*v^2,    P(v) = c0+c1*v+c2*v^2+c3*v^3,
gk = Ak(v)*w^2,         p = P(v)*w^3.
```

The box gives `v>=.24`; the head lower bound and `w<=1` give `Ak>=10`.
For both k, `Ak(2/3)<10` and `Ak'` is negative at and beyond 2/3, so a
feasible v is below 2/3. Thus the containing ratio interval is
`Ik=[.24,2/3] intersect {Ak>=10}`. Concavity of Ak makes Ik an interval,
a point, or empty. No global sign assumption on p over the original box
is needed. On [0,2/3] the exact cubic Bernstein coefficients of P are

```
174714791/10000000, 3863757787/450000000,
26507936101/1350000000, 4660905959/450000000.
```

Every coefficient exceeds 8. The nonnegative Bernstein basis sums to one,
so P>8 on that interval. This proves p>0 on the physical band, with a
uniformly positive denominator in the formulas actually used.

For a fixed feasible ratio, dividing the positive inequalities gives

```
L(v)=max(.7, .24/v, sqrt(10/Ak(v))),
U(v)=min(1, .58/v, sqrt(16.5/Ak(v)), (C/P(v))^(1/3)).
```

Conversely, multiplying them back proves every original constraint. Thus
`Jk={v in Ik:L<=U}` and `L<=w<=U`, `q=v*w`, give an exact bijection.
The cap term is removed exactly when the cap is removed. For a different
power polynomial, positivity and single-interval radial feasibility would
need new proofs; they are not supplied by homogeneity alone.

For completeness, write each candidate bound as `(n(v)/d(v))^(1/e)` with
positive n,d and e in {1,2,3}. Equality of two bounds is equivalent to

```
n1^(lcm(e1,e2)/e1)*d2^(lcm(e1,e2)/e2)
- n2^(lcm(e1,e2)/e2)*d1^(lcm(e1,e2)/e1) = 0.
```

The map from a positive value to its positive integer power is injective;
this operation introduces no sign-related false root on Ik. The possible
pairs are constants, flow terms, head terms and a cap term. Their comparison
polynomials have degree at most six; the head/cap pair is
`h^3*P^2-C^2*Ak^3`. Head/head comparisons have degree at most two;
flow/cap comparisons have degree at most three; constant/cap comparisons
have degree at most three. These checks cover every bound type.

Isolate all real roots in Ik of the nonzero comparison polynomials and
include Ik's endpoints. On each open cell every comparison sign is
constant, hence the active lower/upper functions and feasibility are
constant. Test the roots separately: an even-multiplicity root may be an
isolated feasible ratio, and an isolated point must not be inferred from
neighboring signs. An identically zero comparison means identical positive
functions throughout Ik; remove it and permit either active label. Taking
closed retained cells and individually feasible roots yields exactly Jk.
Endpoints have degree at most six over Q before evaluating the radial
roots. Repeated roots and equality of algebraic endpoints require exact
sign/root tests. A rational sample grid alone does not implement this.

Empty Ik/Jk is handled first. A singleton Jk retains its entire speed
interval. `L=U` at a root, at an interval endpoint, or throughout a piece
is allowed. No construction divides by `U-L`. If a box coordinate is
fixed, substitution gives a direct univariate problem; a coincident head
band is an equality curve. These limiting conventions are consistent with
the exact domain proof. **Verdict: valid.**

**R1: independent proof of the whole ray cone.** For `L<U` and nonnegative
mass y0, define

```
T = [[y1-L*y0, y2-L*y1], [y2-L*y1, y3-L*y2]],
V = [[U*y0-y1, U*y1-y2], [U*y1-y2, U*y2-y3]].
```

A measure on [L,U] makes these PSD by integrating
`(w-L)*(r+s*w)^2` and `(U-w)*(r+s*w)^2`. To prove the converse rather
than assume it, let f be any degree-at-most-three polynomial nonnegative
on [L,U]. The even polynomial

```
Q(t)=(1+t^2)^3*f((L+U*t^2)/(1+t^2))
```

is nonnegative on the entire real line and has degree at most six.
Factoring over C, real roots occur with even multiplicity, and each
nonreal root is paired with its conjugate. It follows that Q is the sum
of two squares of real polynomials of degree at most three (including
zero/constant degree drops). Averaging that identity at t and -t splits
each square into the square of its even part plus the square of its odd
part. An even part is affine in t^2; an odd part is t times an affine
polynomial in t^2. Substitution `t^2=(w-L)/(U-w)` now gives

```
f(w)=(U-w)*sum affine(w)^2 + (w-L)*sum affine(w)^2,
```

with positive constants absorbed in the affine factors. The equality
extends to the endpoints by polynomial continuity. Thus PSD T,V make the
functional with values y0,...,y3 nonnegative on every polynomial
nonnegative on [L,U]. The cone of vectors `(1,w,w^2,w^3)` is closed:
its first coordinate is mass, bounded mass bounds the other coordinates,
and the normalized hull is compact. Separation from this closed cone
would give a nonnegative polynomial with negative functional value,
a contradiction. Hence a representing finite measure exists. Conic
Caratheodory gives at most four atoms in these four coordinates.

At ratio v, all moments map exactly as `mij=v^i*y(i+j)`. Retaining these
maps for every i+j<=3 keeps every mixed cubic on the same representing
measure. If `z=gamma/G`, its exact possible integral interval is
`(P(v)/C)*y3 <= z <= y0`. Indeed each atom has lower cost
`P(v)*w^3/C <= 1` because the cap was imposed pointwise in U. A common
interpolation fraction eta in [0,1] between lower and upper costs attains
every integral in the displayed interval. When that interval has zero
width, it is already attained. Multiple independently bounded active
costs can choose their own eta on the same speed law. This does not assert
anything about nonlinear products of cost with the other features.

If L=U, V=-T, so simultaneous PSD forces both to zero, giving
`yj=L^j*y0`. The explicit condition y0>=0 is essential: otherwise a
negative multiple of this vector would pass. With y0=0 and L<U,
top-left nonnegativity in both matrices gives y1=0; PSD then kills the
off-diagonal y2; bottom-right nonnegativity forces y3=0. The cost
interval forces z=0. The same conclusion holds at L=U. Thus there is no
zero-mass moment or cost leakage. Each order-two PSD constraint is exactly
a rotated SOC with both diagonal signs enforced. **Verdict: valid,
classical ingredient, correctly specialized.**

**R2: independent reconstruction of the whole-band enclosure.** Split Jk
at all active-bound changes and retain isolated ratios. On a smooth piece
parameterize the complete physical epigraph by

```
w(v,xi)=(1-xi)*L(v)+xi*U(v), q(v,xi)=v*w(v,xi),
z(v,xi,eta)=(1-eta)*P(v)*w(v,xi)^3/C+eta,
0<=xi,eta<=1.
```

Choose feasible ratio nodes including every piece endpoint. Their ray
cones form exactly an inner convex hull Hnodes, not an outer relaxation.
For a physical point with ratio v between consecutive nodes s<t, keep its
xi and eta fixed at both nodes. Those endpoint points remain physically
feasible, including the pointwise cap and both cost bounds. Their convex
combination with weights `(t-v)/(t-s)` and `(v-s)/(t-s)` belongs to Hnodes.
If each scalar feature has absolute second derivative at most M, elementary
chord interpolation gives absolute error at most
`M*(v-s)*(t-v)/2 <= M*(t-s)^2/8`.

For example, subtract the affine chord from a scalar feature. Comparing
its second derivative with those of the two quadratics
`+/- M*(v-s)*(t-v)/2`, both zero at s,t, bounds the residual between the
quadratics by convexity/concavity. This proves the estimate without a
curvature sign assumption. Apply it coordinatewise, then apply the same
construction to each atom of any convex combination. Errors remain
bounded by epsilon in maximum norm. Compactness gives

```
Hnodes subset Hk subset Hnodes+[-epsilon,epsilon]^D,
epsilon=M*Delta^2/8.
```

Taking support yields `0<=hHk(c)-hHnodes(c)<=epsilon*||c||1`.
An additive cube can be represented by bounded linear error variables,
so the last set is an explicit SOCP outer approximation. It need not
satisfy each physical equality in its enlarged coordinates. In particular,
head is the affine feature map `a*m02+b*m11-dk*m20`; its unscaled error
is bounded using these coefficients, not automatically by epsilon.

Endpoints can have only one-sided derivatives across a partition change:
each active root formula extends smoothly over its own closed piece
because v,Ak,P are bounded away from zero. The chord argument is applied
within a piece, never across an unpartitioned kink. Collapsed speed
intervals, equal bound functions and isolated ratio components cause no
singularity. The algebraic endpoints and isolated ratios must be included
exactly. Choosing only rational interior nodes would lose the stated
inner/outer guarantee for a singleton ratio.

The node count is at most a constant partition overhead plus
`length(Jk)*sqrt(M/(8*epsilon))`, up to integer rounding. There are four
moment variables and two order-two cones per node, plus each cost
interval. Since degrees and bound types are fixed, partition overhead is
independent of epsilon here. This is an `O(epsilon^(-1/2))` construction
for this fixed source, not a polynomial bound in `log(1/epsilon)` and not
a fixed-size exact lift. **Verdict: valid.**

For a finite count disjunction, an implementation must scale each branch's
error box as `-epsilon*lambda <= error <= epsilon*lambda` together with
its ray moments. Then total error is at most `epsilon*sum lambda=epsilon`,
and a zero-mass branch contributes no error. This is the homogeneous
convex-combination convention needed by the report's statement; giving
an unscaled error cube to each branch would not implement it. The exact
off block can be included with zero approximation error. Summing several
cost coordinates into one coordinate may require a new error bound; the
report's constant applies per displayed normalized cost coordinate.

**Derivative constants and precision: independent calculation.** On Ik,
`v>=6/25`, `v<=2/3`, `Ak>=10`, `|Ak'|<114`, and `|Ak''|<168`.
Bernstein coefficients independently verify `|P'|<50`, `|P''|<275`.
Whenever a head bound `r=sqrt(h/Ak)` is selected, its feasible value is at
most one, and

```
r'=-r*Ak'/(2*Ak),
r''=r*(3*Ak'^2/(4*Ak^2)-Ak''/(2*Ak)).
```

Therefore `|r'|<=5.7`, `|r''|<=105.87`. For a selected flow bound qbar/v,
write its derivative as `-r/v` and its second derivative as `2*r/v^2`.
Its value r<=1 gives bounds 25/6 and 625/18. For a selected cap bound,

```
r'=-r*P'/(3*P),
r''=r*(4*P'^2/(9*P^2)-P''/(3*P)),
```

so bounds are 25/12 and 2075/72. Constant speed functions have zero
derivatives. Thus at fixed xi, `|w'|<6`, `|w''|<106`, and
`|q'|=|w+v*w'|<5`, `|q''|=|2*w'+v*w''|<83`.
Every undifferentiated q,w factor is in [0,1]. For degree d<=3 the product
rule gives `d*106+d*(d-1)*36 <= 534` for any retained monomial's second
derivative. At fixed eta, normalized cost is an affine combination of
p/C and 1. Since `sum |ci|<328` and C>13, its derivative bound is
`534*328/13 < 13500`. These arguments apply only to selected feasible
bounds, which is exactly where their value r<=1 was used.

For containing interval length 32/75, the smallest integer N certified
by `M*(32/75)^2/(8*N^2)<=1/1000` is 111 with M=534 and 555 with
M=13500. I verified both the inequality at N and its failure at N-1 by
rational arithmetic. Actual partition overhead must still be added, and
two operating counts have separate ray blocks. Neither figure is a
uniformly tiny formulation or a runtime observation. At the baseline's
much smaller threshold below, the same estimates are about 27,500 and
138,000 intervals before partition overhead. **Verdict: valid bounds
with correctly limited normalization and practical interpretation.**

Exact partition ratios can have algebraic coefficients in T,V and in
`v^i` and P(v)/C. They have bounded degree encodings using defining
polynomials and real root isolation; this is an algebraic-coefficient
SOCP. Evaluating a root formula at an algebraic ratio can increase degree,
so the degree-six bound for ratios should not be read as a degree-six
bound for every cone coefficient. The report only claims bounded degree
for those coefficients, which is appropriate. Rational approximation of
them without an outward error allowance is not the exact construction.
Certified coefficient enclosures and rounding-error propagation remain
implementation work. Independent ray support calculations can work in
separate bounded-degree fields; no giant common field is necessary.

**R3: full independent support proof, including critical sets.** A linear
objective on the feature hull has the same maximum as on physical atoms.
For each independent cost coefficient alpha, alpha>=0 chooses the upper
endpoint G, and alpha<0 chooses p/kappa; alpha=0 permits either. This
leaves a rational cubic f(q,w) and a constant. The cap stays in the
pointwise domain. Thus no general cost case requires enumerating 2^k
cost choices or assuming a sign for the total objective's curvature.

For nondegenerate source boxes and head band, possible boundaries are
four lines, `gk-10`, `gk-16.5`, and optionally `p-C`. The head and cap
boundaries are smooth at every real physical point: Euler identities
`q*gq+w*gw=2*g` and `q*pq+w*pw=3*p` make a zero gradient impossible
at positive head or positive C. Lines are smooth as well. Define
`Ji=fq*(Bi)w-fw*(Bi)q`. At a maximizer, one of the following holds:

- No boundary is active, so fq=fw=0.
- Exactly one distinct boundary is active. Locally, all other inequalities
  remain strict, and a small arc of this smooth boundary is feasible.
  The tangent derivative is zero, hence Bi=Ji=0.
- At least two distinct boundaries are active. The point is a pairwise
  boundary intersection; no multiplier constraint qualification is needed.

If head bounds coincide, treat their zero polynomial once and use the
same tangent argument on the equality curve. If a box width is zero,
substitute the fixed coordinate and partition the resulting univariate
polynomial inequalities first. This covers empty, finite and interval
feasible sets and does not rely on an interior in two dimensions.

The source's pairwise boundary intersections are finite. Different head
levels do not intersect. The quadratic form gk is nondegenerate, since
its 2-by-2 determinant is `-a*dk-b^2/4`, nonzero. Homogenizing `gk-h`
at h>0 gives a nonsingular 3-by-3 matrix; a product of two linear forms
would have matrix rank at most two. Thus the conic is irreducible over C.
It cannot divide p-C: a putative factorization
`p-C=(gk-h)*(ell+c)` with homogeneous linear ell first forces c=0 by
the quadratic terms, then ell=0 by the linear terms, contradicting C>0.
A vertical box line cannot divide p-C because its w^3 coefficient is
nonzero; a horizontal one cannot divide it because its q^3 coefficient
is nonzero. The analogous head-line intersections are also finite.
Repeated box lines are removed. These arguments justify applying the
isolated intersection bounds to item 3 for the source data.

Here is a complete treatment of interior critical degeneracy. If fq=fw=0
as polynomials, f is constant. Detect branch feasibility with the radial
partition, take any one feasible ratio/speed, and return that constant;
return empty-branch support if none exists. This supplies the sample even
for the all-constant objective without invoking multivariable QE.

Otherwise let H=gcd(fq,fw), defining gcd(0,r)=r up to a nonzero constant.
H is nonzero and degree at most two. After dividing by H, the residual
derivatives are relatively prime, so their common zeros form a finite set
or the empty set. The original critical set is the union of those zeros
and H=0. If H is constant, there is no component to add. If H is linear,
both derivatives vanish on its real line. Parametrize that line as
`(q,w)=(q0,w0)+t*(u,v)`; differentiating f along it gives zero everywhere,
so f is constant along the entire line. Clip the line to the box and
partition all head and cap inequalities in t at their real roots. They
have degree at most three. Check roots as well as open cells, so a lone
feasible contact is retained. One feasible sample gives the line's value.

If degree H=2, degree bounds force `fq=c*H`, `fw=d*H` with real rational
constants c,d not both zero. Equality of mixed derivatives is
`c*Hw=d*Hq`. Make the invertible real linear change
`ell=c*q+d*w`, `t=d*q-c*w`, whose determinant is `-(c^2+d^2)`.
Then `H_t=(d*Hq-c*Hw)/(c^2+d^2)=0`, so H is a polynomial only in ell.
As H has degree two, its real zero set is empty, one repeated line, or
two parallel lines. Isolate its quadratic roots and process each real
line separately as above; f can have different constants on different
lines. This also covers one derivative identically zero. The line
coefficients can be algebraic, so retaining their real embeddings is
essential, but their degree is bounded by two before the further
univariate feasibility roots. There is no curved positive-dimensional
interior critical component. The same analysis includes quadratic,
linear and constant degree drops. This proof does not count a curve as
one of 86 isolated points.

For boundary degeneracy, every positive physical branch Bi=0 is a single
smooth radial graph `(v*ri(v),ri(v))` over the connected Ik, where ri is
one of the seven positive bound functions. Compute `Gi=gcd(Bi,Ji)`.
On that graph write `Bi=Gi*Di`. The factors cannot both vanish at a
point: the product rule would give grad Bi=0. Consequently the subsets
where Gi vanishes and where Di vanishes are disjoint, closed, complementary
subsets of the graph. They are also relatively open. Connectedness makes
one subset the entire graph and the other empty. This reasoning works
whether or not Bi factors over Q or over a larger algebraic field.

One algebraic graph sample decides which case applies, using exact signs.
If Gi vanishes on the physical graph, Ji does too. The graph derivative
of f is zero because its tangent spans the one-dimensional tangent space
of the smooth boundary; f is constant on the connected graph. Its feasible
part may be disconnected, but that same constant applies to all pieces.
Test its feasibility with the already proved pair-comparison partition,
requiring ri>=all lower bounds and ri<=all upper bounds, and include
isolated feasible ratios. One feasible sample supplies its value. If Gi
never vanishes on the physical graph, divide Bi and Ji by their full gcd.
The relatively prime residual system is finite, and its feasible physical
solutions are exactly the original relevant tangent solutions: dividing
by a nonzero factor cannot lose or create a physical root. If Ji is the
zero polynomial, gcd(Bi,0)=Bi gives the constant-boundary case directly.
Empty/singleton Ik is handled first with no connected-graph inference.

This proves that the stated gcd, line feasibility, scalar root partition,
and isolated systems cover every maximum, including constant boundary
arcs, algebraic critical lines, singular critical points, tangencies and
isolated feasible inputs. No generic multivariable critical-component
sampling fallback is needed. The report retains a paragraph about QE as
an alternative correctness route; I did not rely on that paragraph for
completeness. It is distinct from a fallback required for the new proof.

In the generic isolated case, degrees of the interior, box tangent, head
tangent and cap tangent systems are at most (2,2), (1,2), (2,3), (3,4).
Their Bezout counts give 4+4*2+2*6+12. Pair degrees are
`(1,1,1,1,2,2,3)`, with product sum
`6+16+12+4+12=50`. Total count is therefore at most 86. Without the
cap the product sum is 26 and total count 50. These are coarse isolated
complex solution bounds including repeats across systems and infeasible
solutions, not literal finite counts for a positive-dimensional system.
The listed generic systems have isolated algebraic points of bounded
degree, at most 12; line/arc sampling is handled separately.

For rational coefficients, clear denominators and store algebraic samples
by defining polynomials, isolating intervals/univariate representations,
and selected real embeddings. With fixed degree, variable count and
boundary count, polynomial gcd/factor, isolated solving, univariate root
isolation and sign decisions have polynomial bit work in coefficient
length. Bounded-degree algebraic line coefficients do not change this
conclusion. Candidate values can be compared pairwise rather than placing
all roots in one field. Refining the winning bounded-degree algebraic
value to absolute epsilon requires polynomial work in input length and
`log(1/epsilon)`. This is an exact support/encoding result; it supplies
neither measured affordability nor an implemented rational strong
separator. Optimization-to-separation reductions would require their own
precision and conditioning conditions. **Verdict: valid.**

**R4 and both lower bounds: independent proof.** For any feasible input
x0=(q0,w0), the degree-two feature objective
`f0(q,w)=-(q-q0)^2-(w-w0)^2` is at most zero and equals zero only at x0.
A probability law with expectation zero must concentrate on x0. Thus its
moment projection is exposed even though cost can retain a nontrivial
interval above that input. This exposes every physical input in the
moment projection, not necessarily each full cost-feature point.

A finite union of exact head fibers omits a physical input at any other
head. Its convex hull cannot represent that input's moments, because
attaining zero in f0 would require every representing atom to equal the
omitted input. Convexifying each fiber first does not help: expand its
finite measure representation and use the same nonnegative-square
argument. The same argument rules out exactness of finitely many rays
or atoms on a band with a two-dimensional physical subdomain. It does
not rule out another exact extended conic formulation.

The complete rectangle `[.39,.41] x [.84,.86]` is strictly feasible for
both counts, including the power cap. My independent rational interval
bounds on the entire rectangle are

```
k=1 head: [1722212111793,2014252527393]/125000000000,
k=2 head: [1407024611793,1729065027393]/125000000000,
power:   [302868240326689,575102573166121]/50000000000000.
```

The head intervals lie strictly in (10,16.5) and the power interval in
(0,C). These are interval bounds for every point, not corner tests.
At (.4,.85) the head values are exactly
`298980474897/20000000000` and `250980474897/20000000000`, as reported.
The source-box derivative estimates give Euclidean Lipschitz constant
171 for each gk, since
`|gq|+|gw| <= 2*dk*.58+b+2*a+b*.58 < 171`.
Every point at an endpoint head is at distance at least
`min(gk(x0)-10,16.5-gk(x0))/171` from the center. Hence the endpoint
fiber hull has support at most the negative square of that number for
f0, while true support is zero. The two exact positive lower gaps are
in [independent-results.json](independent-results.json); their decimal
values agree with about 8.2265e-5 and 2.2220e-4. Restricting the fibers
by the cap can only lower their support further.

Now suppose an inner hull of N feasible atoms has support error at most
epsilon for every feature coefficient vector with l1 norm at most one.
For x0 in that rectangle, the nonconstant coefficient norm of f0 is
`2*q0+2*w0+2 <= 6`. Its constant term does not affect support error.
Scaling f0 into the objective unit ball shows that one of the atoms is
within `sqrt(6*epsilon)` of every rectangle point. Cost coordinates do
not enter this objective. N disks of this radius cover area 1/2500, so
`N >= area/(6*pi*epsilon)`. This proves `Omega(epsilon^-1)` for the
specified feasible-atom inner hull class, with N counting all atoms,
even those outside the rectangle. It says nothing about arbitrary lifted
LPs, other outer polyhedra, or SDPs.

For N complete feasible-ray inner hulls under the same uniform support
criterion, every point `(q,.85)` with q in [.39,.41] is within
`sqrt(6*epsilon)` of the union of those rays. The distance to the full
line `q=vj*w` is `|q-.85*vj|/sqrt(1+vj^2)`. Feasible ratios lie in
[.24,2/3], so `sqrt(1+vj^2)<=sqrt(2)`. Each ray can therefore cover
only q in an interval `|q-.85*vj|<=sqrt(12*epsilon)`. Total covered
length is at most `2*N*sqrt(12*epsilon)`, which must exceed 1/50.
This gives the stated bound
`N >= (1/50)/(2*sqrt(12*epsilon))`, or `Omega(epsilon^-1/2)`.
Allowing a complete ray cone instead of atoms is precisely why this
exponent differs. Restricting to the feasible segment of its containing
line cannot improve its coverage. This matches the upper construction's
exponent within this ray-inner-hull uniform-support class. It does not
bound every outer SOCP, adaptive objective-specific cuts, or arbitrary
conic extensions. **Verdict: both lower bounds valid in their stated
classes, with no broader implication.**

An open rectangle also proves affine dimension nine for the nine
nonconstant moment coordinates. Any affine relation among them would
be a degree-at-most-three polynomial zero on an open rectangle. Holding
one coordinate fixed and then the other proves every coefficient zero.
Fixed-head cubic identities instead constrain each fiber, and replacing
the pointwise head by a mean head does not recover their correlations.
This dimension argument alone supplies no conic extension lower bound.

**Strong baseline: independent reconstruction and precise strength.** I
solved, using a separately written rational Gaussian elimination, the six
linear equations for the author's six rational atoms:

```
(1/3,.7), (1679/5000,.7), (3203/7500,317/400),
(7627/15000,.7), (4313/7500,.95), (8663/15000,.95).
```

With `g=g1-10`, normalization and `E[g]=E[q*g]=E[w*g]=0`, together
with `E[q]=11/25`, `E[w]=2019/2500`, give strictly positive weights
matching every frozen certificate fraction exactly. Every atom lies in
the sharp coordinate box of the bare head-10 curve and has `0<p<C`.
Taking gamma=p/kappa at each atom is a direct common-law membership
certificate in the entire joint box cubic moment and bounded epigraph
hull. It is stronger evidence than passing finitely many sampled RLT
constraints. It is not a representation on the physical head curve.

Independently, that bare curve is
`w=f(q)=-e*q+sqrt(R*q^2+delta)`, with
`e=b/(2*a)`, `R=(d0+5)/a+e^2`, `delta=10/a`.
`f''=R*delta/(R*q^2+delta)^(3/2)>0`; implicit differentiation and
`2*(d0+5)*.24-b>0` make f increasing on the relevant part of the box.
Exact root signs give `.33255<qL<.33256` and
`.95646<f(.58)<.95647`. The mean has g(mean)>0, hence lies above the
curve because g is strictly increasing in positive w. The rational
secant lower bound

```
.7+(.95646-.7)*(.44-.33256)/(.58-.33256) > .8076
```

puts the mean below the true endpoint secant. At a fixed interior q,
increasing the left endpoint and lowering the right endpoint height
both lower that secant. Jensen gives necessity of the graph lower bound;
the law concentrated at the prescribed mean q and the endpoint law of
that same mean span every height up to the secant. This proves membership
in the exact bare two-dimensional input hull. Its representing law can
be different from the six-atom cubic law; no joint physical representation
follows from their separate existence.

Every affine head multiplier vanishes. For each nonnegative box slack s,
`E[g*s]=0` because s is affine, and
`E[(6.5-g)*s]=6.5*E[s]>=0`. My checker verifies the eight stated
lower/upper degree-three band RLT inequalities exactly. These pass also
with the actual sharp box constants since the atoms satisfy that box.
The stronger cost-aware input hull or full network relaxation is not a
baseline that this construction certifies.

I reconstructed the rational matrix cut without importing author code.
Let s=w+e*q and

```
N=[[s,R*q,delta],[R*q,R*s,0],[delta,0,delta*s]],
f=(496+701*q-1000*w, -391-738*q+890*w, -241+195*q+192*w).
```

For either positive-count band, s>0 and `s^2-R*q^2=g1/a>=delta`
(the second count has `g1=g2+15*q^2`). The lower diagonal
block of N is positive definite. Its Schur complement is
`(s^2-R*q^2-delta)/s>=0`; hence N is PSD, so `ellN=f^T*N*f>=0`.
Its degree is at most three, and my expanded rational coefficients agree
with the frozen certificate. The reconstructed expectation is about
-0.9731918542, exactly the saved fraction and strictly below -9/10.
This is a vector evaluation of the existing nine-by-nine classical
matrix-localizer inequality, not a new inequality family.

Let S be the l1 norm of its nonconstant coefficients, about
30,146,791.4036. The exact `epsilon0=-E[ellN]/(2*S)` matches the
certificate and is about 1.6140886e-8. The node hull has ellN>=0; adding
an epsilon0 moment cube permits ellN no smaller than `-epsilon0*S`,
which is still larger than the baseline's negative value. Thus the
certified outer approximation excludes this baseline point. This proves
that there is a feasible baseline point rejected by the approximation;
it does not establish containment of the entire approximation in that
baseline. Intersecting the valid outer approximation with the baseline
would of course give a strict strengthening. No general dominance over
the existing matrix localizer is established; that localizer already
rejects this very point at much lower representation cost. No new witness
passing the localizer is supplied. **Verdict: the claimed separating
comparison is valid, and its stated limits are necessary.**

**Original-source and prior-work check.** All following paths are to local
original sources frozen in this review, not external searches. I extracted
the three PDFs with `pdftotext -layout` and read the cited passages. Their
full text extractions are in this review directory for reproducibility.

- `literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`,
  printed/PDF pp.18--19, Section 5.1, explicitly displays the odd moment
  inequalities `H(mu1,...,mud)-a*H(mu0,...,mu(d-1))>=0` and
  `b*H(mu0,...,mu(d-1))-H(mu1,...,mud)>=0` and normalization mu0=1.
  Setting d=3 gives exactly R1. The same section discusses homogeneous
  cones; Corollary 5 on p.19 covers powers/inverse powers, and the ensuing
  construction continues on p.20. Section 2's positive projective map is
  prior machinery for the fixed-head Laurent formulation. The present
  proof supplies its own zero-mass and singleton checks rather than
  relying on a potentially degenerate homogenization convention.
- `literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`,
  Chapter 5, Sections 5.4--5.5; Algorithms 5.2--5.3 occur on printed
  pp.120--121 (PDF pp.130--131). Printed p.122/PDF 132 gives the
  homogeneous bivariate cubic pump polynomial, equation (5.23), and
  explicitly assumes a box domain. Printed p.123/PDF 133 describes six
  to eight planes and Example 5.41. Printed p.125/PDF 135 gives the
  example's planes; pp.126--127/PDF 136--137 report computations.
  Example 5.41 uses another pump's displayed coefficients, not station D's
  coefficients; the network n9p3a11 is the relevant common application.
  Thus pump cubic convexification and a small number of supporting planes
  are already present locally. The inspected pages do not state the
  exact capped radial interval, the common-ratio approximation of all
  cubic moments, its coordinate error constants, or these class-specific
  lower bounds. This is a limited comparison, not a priority clearance.
- `literature/papers/basu2011-algorithms-in-real-algebraic-geometry/original.pdf`,
  printed/PDF p.11, Theorem 2.15, provides sign-condition sampling and the
  Block Elimination discussion. Section 2.3.1 spans pp.11--12 and gives
  univariate sign determination. Theorem 2.16 is on p.12 and gives
  quantifier-elimination operation and integer coefficient-height bounds;
  fixed dimensions and degrees leave polynomial bit growth. Remark 2.17
  spans pp.12--13 and explicitly identifies expensive infinitesimal and
  algebraic-limit computations as a practical disadvantage. Section 2.4
  on p.13 states the dense representation model. Definition 2.18 is a
  definition, not the QE theorem. These passages support the bit model;
  they do not demonstrate a cheap pump support implementation. The
  explicit low-degree proof above avoids invoking QE to dispose of a
  positive-dimensional critical set.
- `results/shared-variable-term-links.md`, heading “The exact hull of
  (x, x^2, x^3) in Gurobi,” lines 167--176, already states the two scalar
  rotated cones with diagonal signs. Its recorded experiments belong to
  that prior scalar construction and are not performance evidence for
  this report's many-ray construction.
- `paper-open-minlplib/sections/B8-waterno2.tex`,
  `lem:waterno2-levels`, proof around lines 169--179, already derives
  station-D equal active flows and the network-loss-adjusted coefficient.
  It is a prior application deduction, not an innovation of R1--R4.
- `directions/pump-moment-hull/note.md`, Section 3, Theorem 1, already
  gives the seven-Laurent-moment exact fixed-head lift and the homogeneous
  branch construction; its scope is a positive fixed head, not the band.
  `directions/pump-cubic-ideal-followup/note.md`, Sections 1--3, already
  gives a stronger affine-head-multiplier baseline example.
  `directions/pump-head-band-cuts/note.md`, Proposition 2/Section 3 and
  Section 4 equations (11)--(13), already supplies the rational
  nine-by-nine localizer and the six-atom input-hull baseline used here.
  Those are author inputs frozen separately, never counted as independent
  review of the new whole-band package.

The possible useful contribution is the complete source-specific assembly:
exact capped ratio intervals, exact support with small candidate degrees
and explicit critical-set handling, and a whole-band outer approximation
of all retained moments and costs with an explicit error and a matched
ray exponent. The ingredients themselves are classical. No external
priority conclusion follows from a repository-only inspection of these
sources, from finite tests, or from failure to locate the combination
in a few passages.

**Claim-by-claim disposition and practical limits.**

- Source domain/count reduction and cost-cap interpretation: pass for the
  stated local projection; no inherited time-link, collocation or network
  row exactness.
- Exact radial bijection and finite active partition: pass, including
  identically equal functions, multiple roots, isolated feasible ratios,
  empty components and speed interval collapse.
- R1 exact four-moment/two-cone ray hull: pass, with explicit nonnegative
  mass and exact cost intervals; existing interval moment theory.
- R2 whole-band outer enclosure and support error: pass with all breakpoints
  retained, common xi/eta interpolation and exact algebraic nodes. Error
  is for the stated features/scaling, not arbitrary reconstructed features.
- Constants 534/13500 and 111/555 counts: pass as conservative source-specific
  arithmetic bounds before partition overhead. They imply no tiny uniform
  formulation or measured runtime improvement.
- R3 exact support: pass, including the all-constant objective, real
  algebraic critical lines, constant boundary arcs, coincident head bounds
  and degenerate boxes. The 86/50 counts apply to isolated generic systems;
  no finite count is applied to a critical curve.
- Bit/encoding assertions: pass with rational input and bounded-degree real
  algebraic encodings, fixed degrees/dimension/boundary count. Exact rational
  SOCP generation, numerical stability and a global separator remain undone.
- R4 finite-head failure, finite-atom `Omega(epsilon^-1)` and feasible-ray
  `Omega(epsilon^-1/2)`: pass only in their explicitly stated approximation
  classes under uniform l1-normalized support error. They give no general
  conic-extension lower bound.
- Strong baseline comparison: pass as the supplied explicit rejected point;
  already implied by the known localizer cut. No advantage over that
  localizer or full-network feasible-point claim is established.
- New exact fixed-size band hull, historical priority and practically cheap
  solver method: not established. The report appropriately withholds them.

There is no required mathematical correction to R1--R4 after the stated
conventions. Two presentation points should remain explicit in any
promotion: scale disjunctive error variables by branch mass, and call the
baseline comparison a rejected-point comparison rather than unconditional
set dominance. The residual QE paragraph can be removed if the handoff's
“removed” statement is intended literally; the independent support proof
does not require it. These are representation/scope clarifications, not
replacement theorems introduced by this review. The algebraic-line examples
in the checker are diagnostic cases, not promoted new research results.
Any genuinely new result later proposed from this review still requires
two other independent reviewers.

**Targeted verification actually performed.** See
[commands.md](commands.md), [author-replay.log](author-replay.log),
[independent_checks.py](independent_checks.py), and
[independent-results.json](independent-results.json).

The current author checker ran in the review-owned replay tree and exited
0. It verified 16 original/frozen input hashes, 16 literal source markers,
15 ray-cone boundary cases and 5,148 interval-certified coordinate
interpolation checks. Its generated certificate is byte-identical to the
frozen assigned certificate. This fresh replay, rather than the earlier
parent replay, covers the added cone cases.

The independently written standard-library checker exited 0. It imports
no author helper code and verifies 22 frozen and 22 current hashes,
source markers, the rational constants/rectangle, 6,420 interpolation
coordinate checks in nine count/active-bound combinations, 48 atomic
cone boundary cases, two negative-mass rejections, three zero-mass leakage
rejections, constant objectives/boundary Jacobians, and quadratic-gcd
algebraic critical-line identities with certified feasible samples for
both counts. It independently solves the baseline probabilities,
reconstructs all cut coefficients, verifies eight RLT inequalities and
reproduces the exact sufficient outer tolerance. The original checker
includes the constant coordinate in its interpolation count; mine checks
only the nine nonconstant moments and cost. The counts are not directly
comparable measures of coverage.

Neither checker implements the complete global ratio root partition or
support algorithm, solves an SOCP, or proves a universal theorem by finite
sampling. The standalone proofs above supply those mathematical claims;
the tests check arithmetic and selected failure boundaries. No external
browsing, downloads, installations, solver integration, commits,
project-wide verification, CI status/log inspection or other-project
access occurred. No additional research topic was started.
