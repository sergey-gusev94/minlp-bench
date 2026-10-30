**Second independent complete review: variable-head pump band support and ray hulls**

Date: 2026-10-26. Reviewer assignment: `pump-band-rays-second-r1`.

**Recommendation.** Accept the mathematical claims R1–R4 in the frozen author
report within their stated local domain, coordinate scaling, algebraic input
model, and approximation classes. The explicit treatment of critical lines
and constant boundary graphs is sufficient; the generic 86-point bound is
not being used to count critical curves. I found no mathematical blocker.
Keep historical priority, a useful solver implementation, an exact small
band lift, and improvement over the existing full matrix localizer unresolved.
This is one independent complete review, not evidence that the parent's
requirement for two independent reviews has otherwise been fulfilled.

The meaningful candidate contribution is a constructive whole-band support
reduction and a controlled SOCP approximation retaining all cubic moments
and bounded costs. Its ingredients are classical. Conservative formulation
sizes can be large; the known strict witness is already rejected by a much
cheaper prior localizer row. No full-network feasible-point or runtime
conclusion follows.

**Frozen scope and independence.** The reviewed author input is
`research-20261026-joint-convexification/directions/pump-band-exact-followup/review.md`,
50,831 bytes, 1,024 lines, SHA256
`6197f74ffb942ee4da925094a94b0f74c8a985c968cd5b0046b8e300becaa4b3`.
The companion checker is 14,901 bytes, SHA256
`04122bc15aac44b7ccf929fa140d6d3f89e60a81347d2881c22b3be06416308c`;
the companion certificate is 9,249 bytes, SHA256
`ebb201881e97421ed60d78d2080f24050cd92cffd976807b53ba86606e4993f4`.
I froze these, their manifest, handoff and command log, and all sixteen
listed source/prior-work inputs before reconstructing the mathematics.
[inputs.sha256.json](inputs.sha256.json) records all 22 inputs. Their bytes
are under [frozen](frozen), preserving original repository-relative paths.
The final independent checker validates frozen and current originals.

The frozen file named `review.md` is the author's research report and audit.
It is not an independent review. I did not read another review verdict,
including the parallel first review, before or after reconstruction. An
initial repository file-name listing was too broad and truncated; subsequent
discovery and reads were restricted to the assigned direction, its explicit
sources, and this review directory. The listing did not read verdict contents.
Only this assigned review directory was written. No child agents, external
sources, downloads, installs, commits, solver calls, project-wide checks,
or CI inspection were used.

**1. Local model and coordinates: valid with the stated projection limit.**

For completeness, the rational data used throughout this review are

```
a=34.92732674, b=2.03724124, d0=63.61644904, dk=d0+5k^2,
k=1 or 2, q in [6/25,29/50], w in [7/10,1],
gk=a*w^2+b*q*w-dk*q^2, 10<=gk<=33/2,
p=17.4714791*w^3-39.98407808*q*w^2
  +134.55943082*q^2*w-135.88441782*q^3,
kappa=0.309838295393634, G=42.066542469172, C=kappa*G>13.
```

When retaining cost, the physical set also requires `p<=C` and
`p/kappa<=gamma<=G`; positivity of p is proved below. Let Kk denote its
input projection and let Hk be the ordinary convex hull of the nine
nonconstant moments `q^i*w^j`, `1<=i+j<=3`, and `z=gamma/G`.
The constant moment is exactly one. Kk and the bounded epigraph are compact,
their continuous feature images are compact, and their convex hulls are
compact in finite dimension. There is no replacement of ordinary convex
hull by an unmentioned closure or an unbounded epigraph convention.
The empty branch has no finite support value (equivalently support -infinity).

I checked the actual retained GAMS equations, rather than inferring the
physics from the prior notes. The original source path is
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
Its exact equation markers are:

- `e44/e50`, lines 317/329: identical pump heads
  `a*w^2+b*q*w-d0*q^2`.
- `e168/e174/e222/e228`, lines 565/577/673/685: on-flow gates 0.24 and 0.58.
- `e468`, line 1165, and line 3110: shared speed in [0.7,1], and speed
  fixed to 0.7 when the first sorted pump is off.
- `e498`, line 1225: `b44>=b50`; `e75/e516`, lines 379/1261:
  total flow Q is the sum of the two pump flows.
- `e240/e246/e264/e282`, lines 709/721/757/793, together with
  `e720/e721`, lines 1723/1725: station head equals
  `13+level3-level2+5*Q^2`.
- `e564/e570/e618/e624`: active head equality through the two big-M
  inequalities, and off differences allowed in [-2000,1095].
- `e684/e690`, lines 1639–1640/1657–1658: the displayed cost polynomial
  and kappa. Costs are positive variables; lines 3164/3170 give G.
- `e900`–`e903`, `e924`–`e927`, and `e1170`–`e1180`, lines 2083 onward
  and 2623–2643: the flow squares/cubes, mixed moments, speed square,
  ungated speed cube, and indicator times speed cube.
- Later tank boxes, for example lines 2861/2873, give
  `level2 in [2.5,5]`, `level3 in [2,6]`.

Subtracting two active head equations gives
`(q1-q2)*(b*w-d0*(q1+q2))=0`. The second factor is strictly negative:
`b*w-d0*(q1+q2)<=b-2*d0*(6/25)<0`. Thus active flows coincide.
With k active pumps Q=kq, and eliminating the network loss gives precisely
gk with dk=d0+5k². Dropping the 5k² term would change the domain.
The level difference ranges over [-3,3.5], giving the full scalar head
interval [10,16.5]. This is the projection of the local level boxes;
network balances and temporal level correlations can restrict it further.
The initial fixed levels instead give head 12.9.

In the one-active branch, the off pump has head a*w². Its difference from
the active pump/station head is d0*q²-b*q*w, whose absolute value is below
23 on the box. It therefore adds no local restriction through its very
wide off bounds. Its gated power polynomial is zero, so its cost interval
is independent. In the all-off branch, both flows are zero, speed is 0.7,
and its ungated square and cube stay 0.49 and 0.343. The active equality
must not be imposed on this branch. These facts agree with the original
gated monomials and cost rows.

All following hull statements concern the specified local moment/cost
projection. They do not make the network or collocation/linking rows exact.
Recovering head via `a*m02+b*m11-dk*m20` is exact as an affine map, but its
coordinate error is bounded by that map's coefficient norm times the moment
error. The same observation applies to total flow Q=kq and other mapped
source coordinates. The common epsilon statement across disjunctions
applies after branch errors are measured in the same retained coordinates.

If cost is omitted, omit its coordinate and the cap unless that cap is
independently retained. Keeping the epigraph upper bound while omitting
its induced pointwise cap would be incorrect. Independent active cost
coordinates may share p and have independent interval slack; no artificial
equality of their slack variables is needed.

**2. Radial domain and exact partition: valid.**

Because w>=0.7, v=q/w is defined and positive. Homogeneity gives
`gk=Ak(v)*w²`, `p=P(v)*w³`, where
`Ak=a+b*v-dk*v²` and
`P=c0+c1*v+c2*v²+c3*v³`. Necessarily v>=6/25 and Ak>=10 because w<=1.
For each count, Ak(2/3)<10 and Ak is decreasing from 2/3 onward.
Thus every feasible ratio is below 2/3. The initial domain
`Ik=[6/25,2/3] intersect {Ak>=10}` is a compact interval, possibly empty
or a point, since Ak is concave.

The degree-three Bernstein coefficients of P on [0,2/3] are exactly

```
174714791/10000000,
3863757787/450000000,
26507936101/1350000000,
4660905959/450000000.
```

They all exceed 8. Nonnegative Bernstein weights sum to one, so P>8
throughout this interval. The independently computed Bernstein bounds
also give |P'|<50 and |P''|<275 there. Consequently p>0 on Kk; no
positivity assumption on the entire original box is being used.

On Ik every denominator below is positive. Define

```
L=max(7/10,(6/25)/v,sqrt(10/Ak)),
U=min(1,(29/50)/v,sqrt((33/2)/Ak),(C/P)^(1/3)).
```

Then `(q,w)=(v*w,w)` is a bijection between Kk and
`{v in Ik: L<=U, L<=w<=U}`. Necessity follows by dividing the original
flow, head and cap bounds by positive v, Ak, P. Multiplying back proves
sufficiency. All operations preserve the inequality direction. Omitting
the cap means deleting only its upper function.

Here is a complete partition justification, independent of finite samples.
Each radial function is the positive e-th root of a positive rational
function, with e in {1,2,3}. For two such functions, raising to
lcm(e1,e2) preserves order and equality, and positive denominator clearing
gives a polynomial comparison of degree at most six. In particular the
head/cap comparison is `h³*P²-C²*Ak³=0`. Flow/cap and constant/cap
comparisons have degree at most three; the worst head/cap degree is six.
All pair comparisons, not just a guessed current active pair, are needed.

Isolate their real roots in Ik, include Ik endpoints, discard identically
zero comparison polynomials, and combine equal algebraic roots exactly.
Every comparison sign is constant on each remaining open interval. Its
active L and U and feasibility are therefore determined at any one exact
sample. Test the roots separately using their real embeddings. This
retains even-multiplicity contacts, isolated feasible ratios, zero-width
feasible intervals and endpoints. Identical comparisons express equal
functions and require no infinite enumeration. Rational grid sampling
alone has no such guarantee.

Each knot v has algebraic degree at most six (the Ik endpoints have degree
at most two). Evaluating a square or cube root at a knot can increase the
coefficient degree; the entire SOCP's coefficients have bounded degree,
but they are not all asserted rational or all of degree at most six.
Use defining polynomials, rational isolating intervals and exact real
embeddings. Tangencies and repeated roots require exact equality/sign
decisions. No generic denominator-clearing rule is justified outside the
positive domain just proved. A different cubic with zeros/sign changes,
or a nonhomogeneous cap, requires a different analysis.

My independent checker constructs all 42 pair-comparison polynomials
across the two counts, confirms degree<=6, and isolates every distinct
root in [6/25,2/3] with rational Sturm sequences. These are polynomial
root checks, including roots outside Ik; they do not themselves implement
the complete physical sign partition or replace the proof above.
Repeated-root, endpoint-root and identically-zero-polynomial regressions
also pass.

**3. R1, exact ray cone and epigraph: valid, classical core.**

Fix a feasible v and its closed speed interval [L,U]. For nonnegative
mass lambda=y0 use

```
ML=[[y1-L*y0,y2-L*y1],[y2-L*y1,y3-L*y2]] PSD,
MU=[[U*y0-y1,U*y1-y2],[U*y1-y2,U*y2-y3]] PSD,
mij=v^i*y(i+j),
(P(v)/C)*y3 <= z <= y0.
```

A nonnegative measure mu on [L,U] gives these matrices by integrating
`(w-L)*(s+t*w)²` and `(U-w)*(s+t*w)²`. The coordinate map is exactly the
integral of q^i*w^j because q=v*w. For a symmetric 2-by-2 matrix, PSD is
equivalent to nonnegative diagonal entries and product of diagonals at
least the square of the off-diagonal entry; it is one rotated cone.
Hence there are two order-two PSD constraints per node.

For sufficiency, a short independent reconstruction of the interval
positivity step is useful. For any degree<=3 polynomial F nonnegative on
[L,U], L<U, the polynomial
`T(t)=(1+t²)³*F((L+U*t²)/(1+t²))` is even, globally nonnegative and of
degree<=6. A globally nonnegative univariate polynomial is the sum of
two real squares of degree<=3: real roots have even multiplicity and
nonreal roots can be split into conjugate factors, giving a complex
polynomial times its conjugate. Averaging that square representation at
t and -t splits it into even squares and odd squares. Each even polynomial
has degree<=2 in t, and each odd polynomial is t times a degree<=1
polynomial in t². Substitution `t²=(w-L)/(U-w)` gives

```
F(w)=(w-L)*sum A_i(w)^2+(U-w)*sum B_i(w)^2,
degree A_i, degree B_i <=1.
```

For example the denominator cancellation in an even term uses
`alpha+beta*t²=[alpha*(U-w)+beta*(w-L)]/(U-w)` and
`1+t²=(U-L)/(U-w)`; the odd term has the additional factor
(w-L)/(U-w). Positive constants can be absorbed in the squares.
Polynomial continuity includes U. This verifies the relevant degree
bound rather than presupposing a higher moment theorem.

The moment functional defined by y is nonnegative on every such F.
The cone generated by `(1,w,w²,w³)` is closed: a convergent sequence has
bounded mass, while its normalized moment vectors belong to the compact
convex hull of the compact curve. Separation from this cone would give
a polynomial nonnegative on [L,U] with negative moment evaluation,
contradicting the representation. Thus y has a nonnegative representing
measure. Conic Caratheodory permits at most four atoms; a finite
representing law is therefore available for ordinary convex combinations.

The cap guarantees `P(v)*w³/C<=1` pointwise. For a recovered measure,
choose the normalized cost at each w as
`P(v)*w³/C+eta*(1-P(v)*w³/C)`. As constant eta varies through [0,1], its
integral fills exactly `[(P/C)*y3,y0]`. This proves sufficiency for the
bounded epigraph rather than merely an expected power inequality on an
uncapped ray. Independent costs use independent eta values on the same
measure. At a zero-width cost interval there is just its endpoint.

If L=U, MU=-ML. Both PSD imply both zero, giving
`yj=L^j*y0` for j=1,2,3. Explicit y0>=0 remains necessary; the two zero
matrices alone would admit negative mass. If y0=0 with L<=U, their first
diagonal entries give y1>=0 and -y1>=0, hence y1=0. PSD then makes
their off-diagonals zero, hence y2=0; the remaining diagonals give
y3>=0 and -y3>=0. Thus y3=0 and z=0. This argument covers coincident
endpoints as well. There is no homogeneous zero-mass leakage.

Finite count disjunctions follow by summing these nonnegative masses and
all retained coordinates. Normalize each positive mass; zero masses
contribute nothing. The all-off polytope must be included separately.
There are two positive-count branches here. Work linear in an explicitly
enumerated count set is not polynomial in a binary encoded maximum count,
and heterogeneous pumps need their actual patterns. The report makes
these limits explicit.

**4. R2 and the second derivative constants: valid outer approximation.**

Take exact nodes at every feasible partition endpoint and isolated ratio,
and subdivide each smooth feasible interval with maximum spacing Delta.
Each node uses R1. The resulting normalized sum Hnodes is compact and
is contained in Hk. It is an inner hull before adding the error box.

On one smooth partition piece write
`w(v,xi)=(1-xi)*L(v)+xi*U(v)`, `q=v*w`, and
`z(v,xi,eta)=(1-eta)*P(v)*w³/C+eta`. Every physical epigraph point
has such parameters with xi,eta in [0,1]. When U=L either xi works.
When p=C either eta works. No division by U-L or 1-p/C is required
in these collapsed cases.

For neighboring nodes s<t and v between them, hold xi and eta fixed.
The parameter values at s,t are physically feasible. Their convex
combination with weights `(t-v)/(t-s)` and `(v-s)/(t-s)` belongs to
Hnodes. For any scalar C² coordinate F with |F''|<=M, its difference
from that chord is bounded by
`M*(v-s)*(t-v)/2<=M*Delta²/8`. To prove this, subtract the chord and
compare with plus/minus `M*(v-s)*(t-v)/2`; their second derivatives
and zero endpoint values give the two bounds by convexity/concavity.
No uniform sign of F' or F'' is required.

Apply this bound coordinatewise and extend it to finite convex
combinations using the same weights. This proves

```
Hnodes subset Hk subset Hnodes+[-epsilon,epsilon]^D,
epsilon=M*Delta²/8,
0<=support(Hk,c)-support(Hnodes,c)<=epsilon*||c||_1.
```

The last set is the node SOCP plus D bounded error variables. Smooth
active formulas extend to their partition endpoints because v, Ak and P
are bounded away from zero. A switch is an included node; one-sided
derivatives on adjacent pieces suffice. Isolated ratios are represented
by their whole exact ray cone. Collapsed speed intervals, a whole
collapsed piece, empty branches and singleton domains cause no gap.
For multiple retained cost coordinates use their respective fixed eta
parameters in the same interpolation construction.

Here is the full constant calculation. On Ik,
`v>=6/25`, `v<=2/3`, `Ak>=10`, `|Ak'|<114`, `|Ak''|<168`,
`P>8`, `|P'|<50`, `|P''|<275`. A selected radial bound lies in [0.7,1]
on every feasible piece. For a head bound r=sqrt(h/Ak),

```
r'=-r*Ak'/(2*Ak),
r''=r*(3*Ak'^2/(4*Ak²)-Ak''/(2*Ak)),
|r'|<=5.7,
|r''|<=3*114²/400+168/20=105.87.
```

For r=qbound/v, `|r'|=r/v<=25/6` and
`|r''|=2*r/v²<=625/18`. For r=(C/P)^(1/3),

```
r'=-r*P'/(3*P),
r''=r*(4*P'^2/(9*P²)-P''/(3*P)),
|r'|<=25/12,
|r''|<=4*50²/(9*8²)+275/24=2075/72.
```

Constant radial bounds have zero derivatives. Convex interpolation in xi
therefore gives `|w'|<6`, `|w''|<106`. Since q=v*w,
`|q'|<1+(2/3)*6=5`, and
`|q''|<=2*6+(2/3)*106<83`. Both q,w are between zero and one.
A degree-d monomial, d<=3, has d terms with one twice-differentiated
factor and d(d-1) ordered terms with two once-differentiated factors.
Undifferentiated factors have magnitude<=1. Hence its second derivative
has magnitude at most `106*d+36*d*(d-1)<=534`.

For z, the constant eta has zero derivative and |1-eta|<=1. Since
`sum |ci|<328` and C>13, the normalized cost second derivative is
bounded by `534*328/13<13500`. These are proven common bounds for
both counts, all active-bound choices and all xi/eta parameters.
Changing a tariff, cost normalization or cap requires rechecking them.

The broad ratio length is 32/75. My independent exact arithmetic verifies
`M*((32/75)/n)²/8<=1/1000` and failure for n-1, with
(M,n)=(534,111) and (13500,555). Thus these are conservative interval
counts before active-switch/component overhead; node counts add endpoints
and isolated ratios. They apply per enumerated branch. They are not a
claim of a uniformly tiny formulation.

The size is O(B+length(Jk)*sqrt(M/epsilon)), with B the fixed-degree
partition overhead. It is output-polynomial in epsilon^(-1/2), not in
log(1/epsilon). Algebraic endpoints and their radial bounds give an
algebraic-coefficient SOCP. Interior rational nodes do not eliminate the
need to include algebraic endpoints and isolated ratios. Certified
rational rounding needs an additional outward error analysis, absent
from this report. Per-node support can be processed in bounded-degree
fields without constructing a compositum of every node field.

**5. R3, exact band support: valid, including all critical degeneracies.**

For a rational linear objective in moments and bounded costs, maximize
each positive cost coefficient at G and each negative one at p/kappa.
Zero coefficients are immaterial. The pointwise cap remains in Kk.
After this elimination the problem is the maximum of a rational cubic
f(q,w) plus a rational constant over Kk. Multiple independent costs only
alter the cubic coefficients. Compactness guarantees attainment if Kk
is nonempty.

Use the four box lines, the two head boundaries, and optionally p-C as
boundary polynomials Bi, and let
`Ji=f_q*(Bi)_w-f_w*(Bi)_q`. Every maximum is in one of:
the interior gradient-zero set; a single-boundary tangent-critical set
`Bi=Ji=0`; a pairwise boundary intersection. Euler's identity gives
`q*gq+w*gw=2*g` and `q*pq+w*pw=3*p`; gradients cannot vanish on
positive head or positive cap levels. A box line is also smooth.
With exactly one active boundary a sufficiently small boundary arc
satisfies all the other strict inequalities, so its tangent derivative
of f vanishes. With multiple active boundaries pair intersections cover
corners, tangencies and isolated contacts without a joint constraint
qualification. Coincident head levels are a single equality curve;
duplicate zero polynomials are removed. A zero box width is handled
first by substitution to an at-most-cubic univariate problem.

For the stated source, intersections of distinct boundaries are finite.
The positive-head conic's homogenized matrix has determinant
`h*(a*dk+b²/4) != 0`; thus its projective conic is nonsingular and
irreducible even over the complex numbers. Different head levels are
disjoint. If p-C were divisible by g-h, the quotient would be a linear
form ell plus a constant c. Degree-two comparison forces c=0;
degree-one comparison then forces ell=0 because h>0, contrary to the
nonzero cubic/cap. A vertical box line cannot divide p-C because its
w³ coefficient is c0!=0, and a horizontal one cannot because its
q³ coefficient is c3!=0. Neither line is a component of the head conic.
After duplicate box lines are removed, all remaining pair intersections
are zero-dimensional or empty.

The positive-dimensional interior case needs its own proof. If both
derivatives of f vanish identically, f is constant. Test domain feasibility
with the radial partition; any feasible algebraic sample gives support,
and an empty domain is reported empty. Otherwise take the polynomial gcd
H=gcd(f_q,f_w), with gcd(0,g)=g up to normalization. It has degree<=2.
Divide out the full gcd; the remaining coprime pair has only finitely many
common complex zeros, or is empty if a nonzero constant occurs. The full
critical set is its union with H=0. This union statement also covers
zeros at intersections with the gcd component.

If degree H=1, its zero set is a line. The gradient vanishes everywhere
on it, so restriction of f to that line has zero derivative and is
constant. Intersect it with the box and substitute an affine line
parameter into the head quadratics and cap cubic. Isolate roots of those
univariate inequalities, including isolated feasible points, and choose
one feasible sample if any. A disconnected intersection with Kk needs
only one sample because f is constant on the entire line.

If degree H=2, the gradient must be `(c*H,d*H)` with constants c,d,
not both zero. Equality of mixed derivatives gives `c*H_w=d*H_q`.
In the invertible real linear coordinates
`ell=c*q+d*w`, `t=d*q-c*w`, the t derivative of H is
`(d*H_q-c*H_w)/(c²+d²)=0`. Therefore H is a univariate quadratic in ell.
Its real zero set is empty, one repeated line, or two parallel lines.
Its coefficients and c,d can be taken rational for rational input; its
real roots may be quadratic algebraic numbers. Each real root is kept
with its embedding and handled by the line-feasibility procedure above.
The two different lines may have different constant f values and must
each be considered. Exactly one identically zero derivative fits this
argument (the other derivative is univariate in the other coordinate).
Lower objective degrees simply cause degree drops. Thus no curved
positive-dimensional interior critical component of a nonconstant cubic
has been omitted. The all-constant case is explicitly separate.

For a boundary, the corresponding physical positive-speed graph is
`T_i(v)=(v*r_i(v),r_i(v))` on the connected Ik. It is a regular smooth
graph, since r_i>0 and its derivative vector cannot vanish: if r_i'=0
its q derivative is r_i>0. It lies in Bi=0 even before the other bounds
are imposed. Let Gi=gcd(Bi,Ji) and Di=Bi/Gi. At a point on this graph,
Gi and Di cannot both vanish; otherwise the product rule would give
grad Bi=0 there. The portion where Gi=0 is closed and, since Di is
nonzero there, open relative to the graph. Connectedness proves it is
either the entire graph or empty. This remains true if Bi is reducible
elsewhere or the ultimately feasible portion of the graph is disconnected.

One exact algebraic graph sample therefore decides which case holds.
If Gi vanishes on the graph, Ji vanishes there too; the tangent derivative
of f is zero, so f is constant on that whole graph. Feasibility is decided
by requiring r_i above every lower and below every upper radial function,
using the same exact one-variable partition and separate root tests.
A single feasible sample gives its objective value. If Gi is absent on
the graph, remove the full gcd and solve the coprime, zero-dimensional
system `(Bi/Gi,Ji/Gi)=0`; the removed components contain no physical graph
point, so no relevant solution is lost. Ji identically zero has
Gi=Bi and is precisely the constant-boundary case. Empty or singleton
Ik is handled before this connected-graph reasoning; a singleton is
just the univariate ray problem. This proves all the new constant-arc
assertions without using generic multivariable quantifier elimination.

The maximal generic system degrees are (2,2) for the interior, (1,2)
for a box tangent, (2,3) for a head tangent, and (3,4) for a cap tangent.
Their isolated complex counts are bounded by 4,2,6,12. Boundary degrees
are (1,1,1,1,2,2,3), whose pairwise product sum is 50. Thus the generic
isolated-case bound is `4+4*2+2*6+12+50=86`, with duplicates and
nonreal/infeasible points counted. Without the cap the pair sum is 26
and the total 50. A curve is not one of 86 points; the separate line
and constant-boundary procedures are essential. A zero resultant must
trigger the gcd analysis, not an assumption of no critical point.

For rational dense input of fixed dimension, fixed degree and this fixed
boundary count, denominator clearing, polynomial gcds, the listed
zero-dimensional systems, univariate sign decisions and bounded-degree
algebraic comparisons have polynomial bit cost in coefficient length.
Store each candidate with isolating data and compare values pairwise;
there is no need to adjoin all candidates to one common number field.
Generic isolated systems have at most twelve points and bounded algebraic
degree; special line/root/sample constructions also have bounded degree,
without a claim that every such representation has the same bound twelve.
Rational/algebraic root isolation accounts for repeated roots and degree
drops. Certified absolute support approximation has polynomial bit cost
in input length and log(1/epsilon). The input model does not include
arbitrary-precision real black-box coefficients or an unbounded number
of constraints for free. Enumeration of many counts costs their number.

The original Basu source confirms the fixed-dimension bit reasoning,
with dense input and explicit coefficient-height bounds (details below).
Polynomial bit complexity does not certify a fast implementation. Neither
the full exact-support algorithm nor a strong separator is implemented
by check_exact.py. Exact support alone must not be presented as an
implemented rational separation routine without the precision and
conditioning requirements of the relevant reduction.

There is a small wording discrepancy with the handoff: frozen author
lines 605–612 still state a separately labelled general QE alternative.
The new critical-set proof does not rely on that alternative, and this
review did not use it to repair a gap. If “removed” means removal of all
mention, that paragraph needs an editorial deletion. It is not a
mathematical blocker to the constructive proof just reconstructed.

**6. R4, finite fibers and the two different lower bounds: valid in scope.**

For a physical input x0=(q0,w0), the cubic-moment objective
`F0(q,w)=-(q-q0)²-(w-w0)²` has maximum zero, uniquely at x0 in input
space. A probability measure with zero expectation of the negative sum
of squares must be supported at x0. Thus its retained moment vector
cannot be generated from other inputs. Cost may vary at this input;
the statement exposes its moment vector, not a unique full cost point.

Consequently any finite collection of exact head fibers misses any
feasible input with a head not in that collection. Replacing each fiber
by its exact Laurent/cost hull does not help: expand the fiber
representations and apply the same nonnegative-square argument. The
same argument rules out an exact finite atom hull and an exact hull of
finitely many distinct complete rays whenever inputs with other ratios
are feasible. It does not rule out another finite conic extended lift.

The full rectangle `q in [39/100,41/100]`,
`w in [21/25,43/50]` lies strictly inside Kk for both counts.
My independent sign-aware interval polynomial calculation gives the
head enclosures

```
k=1: [1722212111793/125000000000,2014252527393/125000000000],
k=2: [1407024611793/125000000000,1729065027393/125000000000],
p:   [302868240326689/50000000000000,
      575102573166121/50000000000000].
```

These intervals are respectively strictly inside (10,16.5) and (0,C).
They bound the whole rectangle by interval arithmetic, not by an
unsupported corner-extremum assumption. Both source branches therefore
have a genuine two-dimensional subdomain.

At its center `(2/5,17/20)` the two heads are 14.94902374485 and
12.54902374485. On the whole source box,
`|gq|+|gw| <= 2*dk*(29/50)+b+2*a+b*(29/50)<171`.
This bounds the Euclidean gradient norm as well. The box is convex, so
the mean-value theorem gives a 171-Lipschitz bound between any two
box inputs. Any endpoint-head input must be at least
`delta_h/171` away from the center, where
`delta_h=min(gk(center)-10,16.5-gk(center))>0`. Hence F0 has support
at most `-(delta_h/171)²` on the union of the two endpoint fibers,
but zero on Kk. This confirms the displayed positive gaps, approximately
8.2265e-5 and 2.2220e-4. Adding the cap only reduces fiber support.

For the quantitative atom bound, suppose an inner hull of N feasible
atoms has uniform support error<=epsilon for all nonconstant feature
coefficient vectors with l1 norm<=1. On the rectangle, the nonconstant
coefficient norm of F0 is `2+2*q0+2*w0<=6`. Constants cancel from
support differences; cost coefficients are zero. The support error for
F0 is exactly the squared distance from x0 to its closest input atom.
It is therefore <=6*epsilon. Disks of radius sqrt(6*epsilon) around
the N atoms cover the full rectangle. Comparing areas yields
`N>=area(rectangle)/(6*pi*epsilon)`, proving Omega(epsilon^(-1)).
Atoms may lie outside the rectangle but must be feasible; that does not
invalidate the area bound. It is not an LP extension-complexity bound.

For the ray bound, replace the atoms by N entire feasible ray intervals
and retain the same uniform support error class. For each
`(q,w0)`, `w0=17/20`, `q in [39/100,41/100]`, the closest feasible
point on one chosen ray has distance<=sqrt(6*epsilon). Distance to
its containing line q=vj*w is
`|q-vj*w0|/sqrt(1+vj²)`. Feasible ratios satisfy 0<=vj<=2/3,
so `|q-vj*w0|<=sqrt(12*epsilon)` is necessary. N intervals of total
length at most `2*N*sqrt(12*epsilon)` must cover a segment of length
1/50. Thus `N>=(1/50)/(2*sqrt(12*epsilon))` and the exponent is
Omega(epsilon^(-1/2)). This matches R2 only within the feasible-ray
inner-hull uniform-support-error class. It does not lower-bound arbitrary
outer SOCPs, SDPs, extended LPs, objective-specific cuts or all conic lifts.
The atom and ray lower bounds concern different approximation classes
and must not be interchanged.

Finally the ten monomials through degree three are linearly independent
on the open rectangle. For a polynomial vanishing there, fix w and use
univariate polynomial identity in q, then apply the same identity in w
to every coefficient. Thus the normalized moment hull has affine
dimension nine. Fixed-head affine moment identities reduce fiber
dimension; imposing them at a mean head on the whole band is invalid.
Dimension nine by itself gives no prohibition on a small extended lift.

**7. Strong-baseline reconstruction: valid and already localizer-separated.**

I reconstructed the six-atom baseline independently using Cramer's rule
and exact determinant sums, rather than the author's Gaussian
elimination. The atoms are

```
(1/3,7/10), (1679/5000,7/10), (3203/7500,317/400),
(7627/15000,7/10), (4313/7500,19/20), (8663/15000,19/20).
```

With g=g1-10, solving
`E[1]=1`, `E[g]=E[q*g]=E[w*g]=0`,
`E[q]=11/25`, `E[w]=2019/2500` gives six strictly positive rational
probabilities. Their exact values in [certificate.json](certificate.json)
agree with the frozen author certificate. Every atom has positive power
below C and lies in the sharp coordinate box of the bare head-10 curve.
The choice gamma=p/kappa is physically feasible for the joint *box*
cubic/cost hull. These atoms are not asserted to satisfy the head band;
their purpose is a valid stronger-baseline point outside its true hull.

For the bare head-10 graph, put e=b/(2a), R=d1/a+e², delta=10/a.
Solving for positive speed gives
`w=f(q)=-e*q+sqrt(R*q²+delta)`, with
`f''=R*delta/(R*q²+delta)^(3/2)>0`.
Implicit differentiation gives positive f' on the relevant box because
`2*d1*q-b*w>0`. The exact sign brackets are
`0.33255<qL<0.33256` for f(qL)=0.7 and
`0.95646<f(0.58)<0.95647`. I checked those four signs independently.
The prescribed mean lies above f by its positive head slack and below
the endpoint secant by the rational strict inequality

```
0.7+(0.95646-0.7)*(11/25-0.33256)/(0.58-0.33256)
  >2019/2500.
```

Increasing the left endpoint qL decreases this secant at the fixed mean;
lowering its right height also decreases it. Thus this is a valid lower
bound for the true secant. The hull of a continuous convex graph is the
region between graph and endpoint secant: Jensen gives the lower
bound; a mixture of the Dirac law at the prescribed mean flow with the
endpoint law of the same mean fills the intermediate heights. Therefore
the mean is in the exact bare two-input head-10 hull. Its realizing law
need not be the six-atom moment law. This distinction is essential.

All affine head multipliers through degree three vanish by the three
equalities E[g]=E[qg]=E[wg]=0. For each of the four nonnegative box
slacks s, the lower head-band RLT is E[g*s]=0; the upper one is
`E[(6.5-g)*s]=6.5*E[s]>=0`. My checker evaluates all eight exact
values explicitly. Membership in the whole joint box moment/cost hull
comes from its actual law, not from assuming finite RLT completeness.
This validates the claimed strong baseline, which includes the bare
input hull but not a cap-aware head-input hull or arbitrary network rows.

The prior rational matrix localizer uses

```
s=w+e*q,
N=[[s,R*q,delta],[R*q,R*s,0],[delta,0,delta*s]],
f0=496+701*q-1000*w,
f1=-391-738*q+890*w,
f2=-241+195*q+192*w,
ellN=f^T*N*f.
```

On the true band, `s²-R*q²=g1/a>=delta` and s>0.
The lower diagonal block is positive definite, and its Schur complement
is `(s²-R*q²-delta)/s>=0`. Thus N PSD and ellN>=0 pointwise.
My direct rational evaluation of this quadratic form at the six atoms,
without importing the author's polynomial expansion, gives exactly the
same expectation, approximately -0.9731918542, below -0.9.

Let S be the l1 norm of its nonconstant cubic coefficients. On the
enlarged node hull ellN>=-epsilon*S, since the constant moment is fixed.
At `epsilon0=-E[ellN]/(2*S)`, approximately 1.61409e-8, the baseline
value is below that lower bound. So the outer ray construction at that
tolerance strictly rejects this baseline point. I also independently
expanded the scalar quadratic-form terms to verify the coefficient norm
and epsilon formula, agreeing exactly with the frozen checker replay.

This is a strict witness relative to the stated baseline, not a proof
that the whole outer ray formulation dominates the full localizer
relaxation or any arbitrary baseline. The already existing nine-by-nine
localizer rejects the same point. No witness passing that entire matrix
localizer and failing the new approximation is provided. R2's worst-case
constants imply about 27,500 moment-only or 138,000 cost-inclusive
subdivision intervals at epsilon0, before partition overhead. For this
witness the known single localizer cut is much cheaper. The proposed
practical role remains controlled joint support/approximation, with
actual solver value unmeasured.

**8. Local original sources and contribution boundary.**

I read the original GAMS rows above and extracted the relevant retained
PDF pages directly with pdftotext. The frozen originals are the authority;
the extracted text files in this review directory are reproducible reading
aids. No external search was made, so external priority is unresolved.

`literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`,
printed/PDF pp.18–20, Section 5.1, explicitly gives the odd-degree pair
of interval moment PSD matrices. Specializing to degree three is exactly
R1's core representation. Printed p.19 discusses homogeneous cones and
Corollary 5 for simultaneous powers/inverse powers and the projective
moment correspondence. Section 2, Theorem 1 on pp.6–7 and Theorem 2 on
pp.8–9, underlies that projective
correspondence; the new band proof above does not need a new version of
it. Degenerate intervals still need the nonnegative mass care proved in
R1. This source and the repository's preexisting scalar cone treatment
preclude treating the two-cone interval ingredient as new.

`results/shared-variable-term-links.md`, lines 167–176, under
“The exact hull of (x,x²,x³) in Gurobi,” already records the same scalar
cubic hull and its nonnegative diagonal factors. Its reported solver
results belong to that prior work, with its own caveats; they are not
tests of the present band construction.

`literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`,
Chapter 5, Sections 5.4–5.5, printed pp.120–127 / PDF pp.130–137:
Algorithms 5.2 and 5.3 construct supporting hyperplanes for bivariate
cubics. Printed p.122 gives the homogeneous cubic pump-cost equation
(5.23) for the n9p3a11 network and box-domain use of those algorithms.
Printed p.123 describes six to eight planes and Example 5.41; p.125
reports computation and observed improvements. Example 5.41 uses a
different pump coefficient tuple from station D, not the station-D
polynomial in this review. These pages establish prior bivariate pump
cost convexification and prior practical supporting-plane methods. They
do not, in the inspected passages, establish this exact capped radial
interval, the all-moment interpolation enclosure or its two covering
lower bounds. That limited local comparison does not prove novelty.

`literature/papers/basu2011-algorithms-in-real-algebraic-geometry/original.pdf`,
printed/PDF p.11, Theorem 2.15, concerns sign-condition sampling;
the following Block Elimination discussion gives parametric sign-cell
invariance. Section 2.3.1, pp.11–12, gives univariate sign determination.
Theorem 2.16 on p.12 gives the quantified-formula bounds and integer
coefficient-height bounds. Section 2.4, p.13, specifies dense input.
Remark 2.17, pp.12–13, explicitly warns about the practical expense
of infinitesimal arithmetic and limits. These verify the report's bit
model and the precise theorem number; Theorem 2.18 is not the quoted
QE theorem (2.18 is a definition). The present degeneracy proof reduces to lines, univariate
partitions and zero-dimensional systems; it does not need arbitrary
positive-dimensional component enumeration.

`paper-open-minlplib/sections/B8-waterno2.tex`,
`eq:waterno2-model` and `lem:waterno2-levels`, particularly lines
169–179, already derive equal active flows, the total-flow loss and
source level bounds. The current report correctly credits this source
reduction rather than promoting it as a new theorem.

The prior author note
`research-20261026-joint-convexification/directions/pump-moment-hull/note.md`,
Section 3, Theorem 1, gives the fixed-head seven-Laurent-moment lift;
Section 5 gives its bounded epigraphs/count perspectives; Section 7
gives the head-band mixed cubic RLT cuts. I checked its parameterization:
with e=b/(2a), r²=dk/a+e², delta=h/a and
`t=w+(e+r)*q`, the inverse is
`q=(t-delta/t)/(2r)` and
`w=((1-e/r)*t+(1+e/r)*delta/t)/2`. Cubics span Laurent powers -3 to 3;
the positive reweighting `dnu=t^-3*dmu` gives seven ordinary moments.
This existing exact fiber lift is not an exact variable-head band lift.

`directions/pump-cubic-ideal-followup/note.md` (under the same research
root), Sections 2–3, already supplies a fixed-head affine-multiplier
counterexample and a known interval/Laurent inequality.
`directions/pump-head-band-cuts/note.md`, Sections 1 and 3, already
supplies product-superlevel reasoning and the rational nine-by-nine
matrix localizer; Section 4 gives the six-atom strong baseline used
above. These are prior ingredients, not additional new results of the
current author report. I reconstructed their relevant identities and
the complete new result before making this comparison, and consulted
no prior reviewer verdicts.

The candidate contribution is the specific complete combination of the
source radial/cap domain, whole-band cubic support with low-degree
critical-set handling, and certified common-ratio interpolation of all
retained features. Interval moments, finite disjunctions, interpolation
error, exposed polynomial features, algebraic critical-point methods
and disk/interval covering estimates are established mathematical
ingredients. I endorse correctness of their use here, not an external
priority claim or a general new moment theorem.

**9. Targeted checks, limits, and final disposition.**

The exact commands and outcomes are recorded in [commands.md](commands.md).
The checks actually executed are:

- An unmodified frozen author-checker replay, staged entirely under this
  assigned directory so its certificate write could not alter author
  inputs. It passed 16 input hashes, 16 literal source markers,
  **15 ray-cone boundary cases** and **5,148 exact interval coordinate
  interpolation checks**, and reconstructed its baseline/localizer data.
  Its regenerated certificate is byte-for-byte equal to the frozen
  supplied certificate. This is a new replay of the frozen current
  checker; I do not attribute the added fifteen cases to the older parent
  replay.
- `python3 -B research-20261026-joint-convexification/reviews/pump-band-rays-second-r1/check_review.py`:
  PASS. It independently checks all 22 current/frozen input hashes;
  Bernstein and derivative constants; exact 111/555 subdivision
  inequalities; both full feasible rectangles; degree<=6 for all 42
  comparison polynomials with Sturm root isolation; repeated/endpoint
  roots and zero comparisons; 12 separate ray-cone boundary regressions;
  a quadratic-algebraic critical-line regression; six baseline weights
  by Cramer's rule; all eight RLT rows; sharp-curve signs and secant;
  and the localizer expectation by direct matrix evaluation, with an
  independent coefficient expansion and certified epsilon calculation.
- Local original PDF page extraction and source-row reads succeeded.
  No solver or global separation implementation was run.

The arithmetic checks do not establish universal correctness, full root
partition implementation, support completeness, priority or runtime.
Those mathematical conclusions rest on the independent proofs above.
The reviewer script itself is targeted verification code, not a promoted
new theorem or a replacement solver. Its algebraic-line example is a
regression of the reviewed claim, not a separately proposed result.

Claim-by-claim disposition is: source/local projection valid; radial
partition valid; R1 exact including zero mass/collapses; R2 outer hull
and second-order error valid; constants 534/13500 and 111/555 valid;
R3 exact support and isolated generic counts valid, with explicit
critical-line/constant-graph handling; R4 finite-fiber obstruction and
both class-specific lower bounds valid; strong-baseline strict witness
valid and already separated by the prior localizer. No proof imports
extra linking/collocation exactness, an affine-head identity at mean
head, a hidden sign/curvature assumption, or a full-network feasible law.

No mathematical correction blocks retaining these results as reviewed
local candidates. Preserve the representation/size limits above and
resolve the residual QE wording if literal removal was intended. Exact
fixed-size whole-band conic representation, implemented support or
separation performance, strength beyond the full prior localizer,
and external historical novelty remain open. The parent must combine
this review with the other independent complete review before promotion.
No new research direction was started.
