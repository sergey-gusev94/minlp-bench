**Whole-claim decision: PASS, within the stated local scope.** This is one
OTHER independent review of the entire new mathematical package in
`research-20261026-joint-convexification/directions/pump-order-anchor-strength/`.
The reviewed `note.md` has SHA-256
`a2b9f4acad8f9e4fa90293e230bf55106e07d7c3a6da0baaec08c871256827aa`.
I found no required mathematical correction. The endpoint row is redundant
under the exact anchored single-gate hulls and two specified cubic order
RLT rows. The selectable-contact family can strengthen the stated linear
baseline, but one standard quadratic order localizer dominates the entire
family. Both exact rational examples and the strict distinction from the
ordered-pair/four-state hull are correct, including after projection to
the original retained coordinates.

This is a practical **negative screening result**, not a new major cut
method. No cut in this family survives the specified cheap localizer.
The note establishes neither a full-network feasible witness, strength
against all affine RLT or full Shor, a cheapest overall formulation, nor
runtime benefit or external priority. Those limits are conditions of this
PASS. The parent must combine this review with another OTHER whole-claim
review before promoting the new package. I do not change a status or
coordination file and introduce no new research candidate for promotion.

**Identity, freezing and independence.** The complete eight-file author
package and its nine explicitly named inputs were copied byte for byte
under `frozen/` before the reconstruction. All 16 input/artifact hashes
declared in its manifest matched. The manifest itself is also frozen.
`input-manifest.json` records these 17 files. The original He and Huang
PDFs were then frozen before extraction; `primary-pdf-manifest.json`
records their hashes. Every original source read for the mathematics is
therefore preserved, not just referred to by a mutable path.

The assigned dependency versions are the audit report
`research-20261026-joint-convexification/audits/cardinality-native-applications/report.md`,
SHA-256 `8b6e1fef46586525ff3c410c4cf6e3eb81e265b490efaff9247e4a67a5f06abc`,
and the parent note
`research-20261026-joint-convexification/directions/pump-cardinality-transfer/note.md`,
SHA-256 `b9def7c816121a0cf7fe6c1293afbf1cbacb1d976e0ac43e0d18f7113a041c83`.
They were initially copied opaquely. I independently reconstructed the
complete new proof from the new claims and original sources before
reading either dependency's discussion or any earlier independent verdict.
`independent-reconstruction.md`, `independent_check.py`, and its passing
output are sealed in `pre-verdict-checkpoint.json`, which records that
ordering. I had read the new author's check code before this checkpoint;
my checker imports none of it, and the proofs below do not rely on its
assertions or discovery output.

After that checkpoint I read the frozen dependency notes and copied the
two completed dependency whole-pair reviews into `comparison-frozen/`.
Their hashes and read-order provenance are recorded in
`post-reconstruction-comparison-manifest.json`. Both pass the assigned
versions; neither claims a useful strong-baseline gap for their displayed
pump row. This agrees with the independent reconstruction. I did not
consult the concurrently assigned other review of this new package. The
parents' historical provisional wording does not reverse their two
completed passes or settle the pending parent closeout. There are 21
frozen source/package/comparison records in total. All writes are in the
assigned review directory. No child was created.

For source locators below, `R` means
`research-20261026-joint-convexification/`, `G` means
`research-20260929/publication/minlplib-status/pages/models/gms/`, and `L`
means `literature/papers/`. Every cited source has its repository-relative
path preserved beneath `frozen/`, except the two post-reconstruction
reviews, which are beneath `comparison-frozen/`. PDF page numbers are
one-based. Exact printed decimal rationals, rather than binary64
interpretations or solver tolerances, are the contract reviewed here.

**Claim 1, literal source block and graph interpretation: PASS.** In
`G/waterno2_06.gms`, the continuous declaration begins at line 20,
the positive-variable declaration at line 96, and the binary declaration
at line 122. The latter includes `b2,b8,b14`. The exact source rows are:

```
e450, line 1129: x524-0.4*b2 <= 0.6;
e474, line 1177: b2-b8 >= 0;
e480, line 1189: b8-b14 >= 0;
e954, line 2191: sqr(x524)-x950 = 0;
e959, line 2201: POWER(x524,3)-x951 = 0;
e960, line 2203: b2*x951-x555 = 0;
e961, line 2205: b8*x951-x585 = 0;
e962, line 2207: b14*x951-x615 = 0.
```

The bound at line 3092 is `x524 in [0.6,1]`; lines 3302–3303 give
`x950 in [0.36,1]` and `x951 in [0.216,1]`. The variables
`x555,x585,x615` are ordinary continuous variables, are not in the
positive-variable subtype, and have no `.lo/.up/.fx` assignment. Their
nonnegative product ranges and ordering follow from their defining
equations. The note does not invent separate source bounds for them.

Thus, with `w=x524`, `B=x950`, `C=x951`, `q=(b2,b8,b14)`, and
`P=(x555,x585,x615)`, the constraint-deletion local graph is exactly

```
l=3/5 <= w <= 1, B=w², C=w³,
q in {000,100,110,111}, w<=l+(1-l)q1, Pi=qi C.
```

The second order implication, `b8>=b14`, is retained as well as the
first. Other stations' order rows are outside this block. The chosen
local graph contains the projection of every full-network feasible
point; equality with that projection is neither proved nor needed.
For example, other source rows involving these variables include the
flow limits e126/e180, pump-cost epigraphs e642/e648/e654, and mixed
flow-speed equations e948–e958. They are omitted. Neither rational
example is claimed to satisfy them or extend to a full network point.

At an original local graph point, B and C are true powers of w. In a
convex combination they are their respective expectations, and need
not equal powers of the mean w. Both examples are such relaxation
points, not original graph points. Calling their branch laws attaining
laws means every atom satisfies its scalar/gate graph; it does not mean
all gates share one compatible law. Replacing the retained graph by an
epigraph that permits arbitrary increases of B would change the problem
and invalidate the upper bounds under discussion.

The all-off restriction is exact: `q1=0` forces `w=l`. Therefore
every true mixture satisfies `C-P1=l³(1-q1)`. The stronger lifted
identity is `M-Y1=(1-q1)(1,l,l²,l³)`, used below.

**Claim 2, negative power anchor and normalization: PASS.** The parent
map can be reconstructed without importing a pricing or SOC theorem.
Put `a=l³=27/125`, `d=1-a=98/125`, and

```
s=(C-a)/d, t=-B, h(s)=-(a+d s)^(2/3).
```

Positive speed gives `t=h(s)` at graph points. The anchor is negative
and convex, with
`h'(s)=-(2d/3)(a+d s)^(-1/3)` and
`h''(s)=(2d²/9)(a+d s)^(-4/3)>0`. Both derivatives are finite
throughout the closed interval since a>0. The complemented gate
`1-q1` and gate q2 are mutually exclusive. Their normalized products
are `(C-P1-a(1-q1))/d` and `(P2-a q2)/d`; these are true products at
every source graph point, not invented gate-times-speed coordinates.

A tangent speed r corresponds to normalized contact
`rho=(r³-a)/d in [0,1]`, slope `-2d/(3r)` and intercept
`-r²/3-2a/(3r)`. Negating that tangent yields
`Tr(w)=r²/3+2w³/(3r)`. In particular speed `4/5` gives
`rho=37/98`, slope `-49/75`, intercept `-59/150`; the endpoint
slopes are `-196/225` and `-196/375`, and the tangent-at-one
intercept is `-179/375`. The issued upper-bound direction on B is
correct after negating the lower bound on t. The exact normalization
and family-split supplement passes in `normalization-checks.json`.

**Claim 3, complete homogeneous scalar cubic cone, including all ranks:
PASS.** For `y=(y0,y1,y2,y3)` define

```
H0=[[y0,y1],[y1,y2]], H1=[[y1,y2],[y2,y3]],
L=H1-l H0, U=H0-H1.
```

The cone K in the note is `y0>=0, L>=PSD 0, U>=PSD 0`. Necessity
follows by integrating `(w-l)(1,w)(1,w)'` and
`(1-w)(1,w)(1,w)'` against a nonnegative interval measure. To prove
sufficiency, first `H0=(L+U)/(1-l)` is PSD. If y0=0, PSD gives y1=0;
then L's zero first diagonal forces y2=0; the final diagonals of L,U
force y3=0. The zero measure attains this vector.

If y0>0 and H0 has rank one, put `r=y1/y0`. Its kernel contains
`(-r,1)`. Both PSD matrices L,U annihilate this vector because their
sum is `(1-l)H0`. It follows that `y2=r y1` and `y3=r y2`; their
first diagonals put r in `[l,1]`. The measure `y0 delta_r` attains y.
This includes atoms at either endpoint. If H0 is positive definite,
use its inner product and the operator `T=H0^{-1}H1`. It is
self-adjoint, its eigenvalues lie in `[l,1]` by the two PSD bounds,
and `T e0=e1`. The spectral measure of e0 has moments

```
<e0,e0>=y0, <e0,T e0>=y1,
<T e0,T e0>=y2, <T e0,T² e0>=<e1,T e1>=y3.
```

It is a nonnegative measure on at most two interval points. These
cases exhaust H0 and prove the full cone theorem. Determinants alone
would not prove PSD: both diagonal signs are part of the conditions.
No completeness conclusion is inferred from the finite tests.

This is an existing ingredient. The exact normalized two-cone form is
already in `results/shared-variable-term-links.md`, lines 167–177,
section “The exact hull of (x, x², x³) in Gurobi.” The original retained
primary source `L/he2024-convexification-techniques-for-fractional-programs/original.pdf`,
Section 5.1, printed/PDF page 18, gives the odd-degree interval moment
conditions `H1-a H0>=0`, `b H0-H1>=0`, `mu0=1`. Taking degree
three, a=l and b=1 gives the exact matrices here. Page 19 explains
homogenization; Corollary 5 there concerns fractional/moment
correspondence. The review uses the actual PDF formulas because the
Markdown extraction omits those displays. It does not claim to have
read the book cited by He.

**Claim 4, exact single-gate hulls and shared-coordinate contract:
PASS.** The common total is `M=(1,w,B,C)`. Each on-branch vector is
`Yi=(qi,Ai,Hi,Pi)`; its off-branch vector is M-Yi. Ai and Hi are
gate-specific auxiliary first and second moments. For each gate,
membership of both vectors in K gives actual attaining branch measures;
label those measures on/off and combine them. Conversely, conditioning
any genuine single-gate law gives exactly these cones. First-gate off
has the additional fixed measure `(1-q1)delta_l`. This proves every
single-gate graph hull used by the note, with the first gate anchored at
the correct lower endpoint. M in K is retained explicitly, though it
also follows from a split.

Only the same four-coordinate M must be shared across separately
convexified gates. Equal truncated total moments do not require equal
total distributions. Within the lift, every use of Yi refers to the
same Yi; in particular `Y1-Y2` cannot be formed using unrelated choices
of A1,H1,A2,H2 in different constraints. The off identity determines
A1,H1 as well as P1. A zero-mass on or off cone forces all its moments
zero, so no hidden mass-zero recession vectors are allowed.

**Claim 5, the complete declared linear baseline B_R: PASS.** Define
`D0=M-Y1`, `D1=Y1-Y2`, `D2=Y2-Y3`, `D3=Y3`. At a true joint law
these are the four ordered-state moment vectors. In B_R they remain
formal differences of shared coordinates. They are not assumed to be
in K. The baseline imposes nonnegative masses and all four pairings
`beta_jk=<Dj,(w-l)^k(1-w)^(3-k)> >=0` for each j and k=0,1,2,3.
The four coefficient rows printed in note Section 3 agree with direct
expansion. For every a,b with a+b<=3, multiplying
`(w-l)^a(1-w)^b` by
`((w-l)+(1-w))^(3-a-b)/(1-l)^(3-a-b)` expresses it as a nonnegative
combination of those cubic polynomials. Thus all the claimed
lower-speed-degree interval-product rows follow, including degree zero.

The baseline also retains the explicit bounds
`l^k dj0<=djk<=dj0`, `l djk<=dj,k+1<=djk`, gate order, and
`w<=l+(1-l)q1`. All gate-times-w/B/C McCormick inequalities follow
from their actual on and off interval laws using the sharp ranges
`[l,l^2,l^3]` for the respective lower bounds, not a zero substitute.
The checker verifies all four McCormick rows for all three powers and
all gates. Power-product ordering and all listed state bounds are also
checked; gate 3 has not been silently dropped.

If Boolean pair coordinates are introduced, they are fixed as
`Gij=qmax(i,j)`, not independently chosen. Their McCormick rows hold.
The augmented gate-only matrix on `(1,q1,q2,q3)` has the Gram
decomposition with state vectors `(1,000),(1,100),(1,110),(1,111)` and
weights `1-q1,q1-q2,q2-q3,q3`. This establishes one common gate-only
PSD matrix. It gives no full Shor completion on nonlinear carriers
B,C,Pi or unspecified products B*C,C²,Pi*Pj. Similarly, “cubic RLT”
here specifies the speed polynomial degree through three multiplied
by state indicators; it does not assert all affine RLT for the complete
model or all products of all retained variables. The note states those
restrictions explicitly and the review preserves them.

**Claim 6, displayed cut redundancy in B_R: PASS.** For every selected
positive r, direct expansion gives the whole-interval identity

```
Tr(w)-w² = (w-r)²(2w+r)/(3r).
```

Its residual is nonnegative for every interval law. Write
`Fr(y)=r²y0/3+2y3/(3r)-y2`. The displayed row is exactly

```
B <= 3/25+(10/9)C+(16/75)q1-(4/9)P1
        -(3/25)q2+(1/6)P2.
```

Its residual in the shared lift is
`Fl(D0)+F1(D1)+F_(4/5)(Y2)`. The first term is zero by fixed
off-speed. The third is nonnegative by the gate-2 on cone. The middle
term has the exact identity

```
F1(D1)=(11/6) beta_10+(5/2) beta_11.
```

Indeed `1/3+(2/3)w³-w²` factors as
`(1-w)²(2w+1)/3`, and
`(11/6)(1-w)^3+(5/2)(w-l)(1-w)^2` expands to that same cubic.
Both coefficients are positive. These two ordinary ordered-gap RLT
rows and the stated single-gate information therefore certify full
redundancy. The proof does not require D1 to have a measure or use
gate 3. Gate 3 nevertheless remains present in the checked baseline.
This is a global certificate, not a failed numerical separation test.

**Claim 7, the entire three-contact family and quadratic screen: PASS.**
For every `(r0,r1,r2) in [l,1]^3`, independently chosen, the family is

```
B <= (r0²/3)(1-q1)+(2/(3r0))(C-P1)
     +(r1²/3)(q1-q2)+(2/(3r1))(P1-P2)
     +(r2²/3)q2+(2/(3r2))P2.
```

On pair states 00,10,11 it respectively selects Tr0,Tr1,Tr2. This
proves pointwise validity for the original local graph and hence its
convex hull and closure. Its residual, coefficientwise in all shared
carriers, is `Fr0(D0)+Fr1(D1)+Fr2(Y2)`. On D0 the residual is
`(1-q1)(l-r0)²(2l+r0)/(3r0)`, so choosing r0=l weakly dominates
all other first contacts in the baseline. Equal middle/last contacts
merge into a single tangent on Y1. These observations do not assume
an exact pair disjunction.

The off law provides `L(D0)=0`, so

```
L(D1)=L(M-Y2)-L(D0)=L(M-Y2) >=PSD 0.
```

Add the standard matrix `Q(D1)=[[d10,d11],[d11,d12]]>=PSD 0` to
obtain B_Q. It is valid at a true source point because its quadratic
form is `(q1-q2)(a+bw)²`. Let `ar=(-r,1)`. For every d and r>0,

```
3r Fr(d)=ar' [2L(d)+(2l+r)Q(d)] ar.
```

This is a coefficient identity, also equal to pairing with
`(w-r)²(2w+r)`. For d=D1 the two matrices are PSD and the scalar
coefficient 2l+r is positive. Thus every middle residual is
nonnegative simultaneously. The other two residuals are already
nonnegative. This proves domination of the **whole** three-contact
family by B_Q, not just row (7), row (13), a finite contact grid or
one role. No U(D1) PSD condition or gap measure was used.

The endpoint off law is essential to this inheritance argument:
without it the difference of two PSD lower localizers need not be
PSD. The note does not prove that this is a logically necessary
assumption for every conceivable alternative dominance theorem. The
source-specific conclusion is exactly the stated one-cone screen.

**Claim 8, first rational example and every branch law: PASS.** In the
actual source box, the unnormalized attaining laws are

```
gate 1 off: (7/20) delta_(3/5),
gate 1 on:  (14/25) delta_(3/4)+(9/100) delta_1,
gate 2 on:  (7/25) delta_(9/10),
gate 2 off: (18/25) delta_(13/20),
gate 3 on:  zero,
gate 3 off: the total gate-1 law.
```

All weights are nonnegative and all atom speeds lie in `[3/5,1]`.
The two total laws agree in all four moments exactly; they are not
claimed to be the same measure. Independent rational summation gives

```
M =(1,18/25,531/1000,8037/20000),
Y1=(13/20,51/100,81/200,261/800),
Y2=(7/25,63/250,567/2500,5103/25000), Y3=0,
D1=(37/100,129/500,891/5000,12213/100000).
```

Consequently every scalar and single-gate cone is attained. D0, D2,
D3 have actual nonnegative laws. For D1 the four Bernstein pairings
are `(847,441,63,9)/100000`, all strictly positive. All declared
moment bounds, adjacent-degree bounds, source power ranges, gate
order, gate-pair McCormick and Gram rows, and off-speed rows hold.
In particular `18/25<=43/50=l+(1-l)(13/20)`.

Contacts `(l,7/10,9/10)` give exactly

```
B <= 9/25-(59/300)q1+(8/75)q2+(20/21)P1-(40/189)P2.
```

The strict violation is `61/42000`; the original displayed row instead
has slack `2219/75000`. The cheap missing quadratic gap matrix has
determinant `-63/100000` and quadratic value `-17/10000` in
direction `(-7/10,1)`. The inherited lower localizer is still PSD.
This proves the claimed distinction between B_R and B_Q.

The row uses only retained source coordinates. Its strict violation
therefore establishes projected strength over B_R; it is not merely a
bad auxiliary completion. Moreover the universal B_Q certificate means
no alternative auxiliary completion of this same source point can
belong to B_Q. Checking only the displayed negative Q determinant
would have been insufficient for that projected conclusion. No
full-network feasibility, all-affine-RLT survival or full-Shor
completion is inferred from this example.

**Claim 9, second example and exclusion of every exact-pair completion:
PASS.** The exact branch laws are

```
gate 1 off: (1/50) delta_(3/5),
gate 1 on:  (19/50) delta_(3/5)+(3/10) delta_(4/5)+(3/10) delta_1,
gate 2 on:  (2/5) delta_(3/5),
gate 2 off: (3/10) delta_(4/5)+(3/10) delta_1,
gate 3 on:  zero,
gate 3 off: the total gate-1 law.
```

They give

```
M =(1,39/50,159/250,27/50),
Y1=(49/50,96/125,393/625,1674/3125),
Y2=(2/5,6/25,18/125,54/625), Y3=0,
D1=(29/50,66/125,303/625,1404/3125).
```

All baseline constraints are again checked with the same shared M,Yi.
The D1 Bernstein values are
`(7/6250,3/1250,3/1250,27/1250)`. Q(D1) has positive diagonal
entries and determinant `3/1250>0`. Hence this point is in B_Q and
satisfies every contact row by the universal identity, independently
of the author's finite 125-contact confirmation.

Its formal gap has the signed law
`(3/10)delta_(4/5)+(3/10)delta_1-(1/50)delta_l`. The nonnegative
interval polynomial `(1-w)(w-4/5)²` vanishes at the first two atoms.
Its negative last mass gives exactly `-1/3125`. Thus U(D1) has a
negative quadratic form in direction `(-4/5,1)` and D1 cannot be
a nonnegative interval moment law.

The important projection issue is resolved by the retained cube, not
by assuming the chosen auxiliary moments are unique without proof.
Here `P2=l³ q2`. For any alternative nonnegative gate-2 on law the
expectation of `w³-l³` must vanish. On the exact interval,
`w³-l³=(w-l)(w²+lw+l²)` is nonnegative and strictly positive above
l. Therefore every such law is supported at l and has the displayed
A2,H2. The first off law is already forced at l, fixing all of Y1
from M. Thus every proposed exact ordered-pair law has precisely the
same D1 moments and contradicts the negative U quadratic form. The
retained source point is outside the exact ordered-pair hull and hence
the four-state hull. A different hidden lifting cannot repair it.

**Claim 10, exact state formulation, compactness and boundary cases:
PASS.** The exact four-state formulation imposes `Dj in K`,
`D0=d00(1,l,l²,l³)`, and `sum Dj=M`, with each Yi the sum of the
states in which gate i is on. Necessity follows by conditioning an
original mixture on its four possible states. Conversely, choose a
nonnegative attaining interval law for each Dj using Claim 3, label
it with that ordered state, and combine the laws. Its total mass is
one, all original retained moments match, and state 000 is fixed at l.
This is the exact local graph hull. The analogous three-state
construction gives the exact ordered-pair hull. These are benchmarks,
not novel proposed formulations or claims of network exactness.

Zero state masses give zero measures in the exact cones. In B_R the
explicit bounds `l^k dj0<=djk<=dj0` likewise force all state moments
zero when dj0=0. This handles q1=q2, q2=q3, q3=0 and all their
coincidences without dividing by a mass. At q1=0 the full retained
local point is the all-off endpoint; at q1=1 D0=0. At q2=0 Y2=0;
at q2=q1 the middle residual is zero. The spectral cone proof covers
zero mass, rank-one atom laws, singular endpoint localizers and
positive-definite H0. Contact endpoints r=l and r=1 are legal and
the factorization has exact double contact there; there is no contact
zero or collapsed source interval in this package. For a positive
off mass, a nonendpoint r0 gives strictly positive off residual;
when off mass vanishes every r0 gives the same zero contribution.

The source graph is compact. The single-gate lift is closed and
bounded because every moment is bounded by its interval branch mass,
which lies in `[0,1]`. The additional B_R and B_Q constraints are
closed. Their projections onto the retained source coordinates are
compact. Hence the ordinary graph hull and relevant projected sets
are closed; no unbounded-projection or closure interchange is being
used. A graph-hull assertion here does not assert an epigraph hull for
arbitrarily enlarged B.

**Claim 11, representation, bit complexity and cost: PASS as stated.**
For a fixed rational contact r>0, the coefficients r²/3 and 2/(3r)
use a constant number of rational operations. For a b-bit rational
contact in the actual interval, the resulting numerator and denominator
lengths are O(b) up to fixed source constants and fixed arithmetic
counts, hence polynomial. Rational normalized contacts follow from
the same fixed cubing and division by d. Issued rows contain only
source coordinates. No general claim that optimal contact pricing
returns rational values follows; arbitrary-moment optimization for
this power anchor can require algebraic values.

Each real symmetric 2-by-2 PSD matrix `[[a,b],[b,c]]` is exactly the
SOC `||(2b,a-c)||<=a+c`. The nonnegative right side and squared
inequality imply a,c>=0 and ac>=b², including singular cases.
All coefficients in the encoding are rational here. B_Q adds one
such cone and no variables relative to the specified lift already
containing Ai,Hi. A1,H1 can be eliminated using the fixed off law.
This is an incremental representation count, not a proof that the
single-gate lift plus this cone is cheaper than the exact four-state
formulation. No timing, conditioning, tolerance, safe floating-point
cut compiler, solver integration or benchmark claim is established.

**Claim 12, prior ingredients, meaningful consequence and priority:
PASS with the stated limits.** Interval cubic moment cones, bounded
state disjunctions, convex power tangents, interval RLT and the
quadratic order matrix are existing constructions. Their validity is
proved above and is not being advertised as a new general theorem.
The specific useful consequence is the two-row redundancy certificate
for the displayed source row and the transfer of a lower localizer
through the endpoint off law, which makes one additional order cone
screen the entire selectable-contact family. The first example
prevents an overstatement that B_R already dominates every contact.
The second prevents an overstatement that B_Q secretly assumes the
exact pair/four-state hull.

Concrete retained prior locators are:

- `results/shared-variable-term-links.md`, lines 167–177: the existing
  scalar cubic graph hull and its required diagonal signs. Its solver
  tables are historical context, not validation of the present family.
- `L/he2024-convexification-techniques-for-fractional-programs/original.pdf`,
  Section 5.1, printed/PDF pp.18–19: the explicit odd/even interval
  moment PSD descriptions and homogenization; Corollary 5 on p.19.
- `L/huang2019-optimal-operation-of-water-supply/original.pdf`,
  Chapter 5, Algorithms 5.2–5.3 on printed pp.120–121/PDF pp.130–131;
  equation (5.23), Figure 5.20 and Example 5.41 on printed p.123/PDF
  p.133; Table 5.1 on printed p.125/PDF p.135. The example concerns
  cubic flow-speed pump-cost cuts on `[0.85,1] x [0.4,0.7]` and
  describes six hyperplanes, within a discussion of six to eight per
  pump cost epigraph. These are substantial pump-cut antecedents,
  with a different speed box from the present station-A block. Their
  rounded illustrative coefficients are not imported into this proof.
- `R/directions/pump-moment-hull/note.md`, Sections 1–2, and
  `R/directions/pump-head-band-cuts/note.md`, Sections 1–3 and 5:
  prior physical-head, mixed-cubic and matrix-localizer work, notably
  on station D. These are different local maps; no dominance over
  those head-domain cuts is asserted by this new package.
- The frozen audit Section 2 and parent transfer note Sections 2–3:
  the already established mixed-polarity cube/negative-square map,
  the displayed row, ordered-state benchmark and limits. The new
  note answers its baseline-strength question; it does not discover
  the implication b8<=b2 or the original mapping afresh.

These are bounded repository comparisons. They do not establish that
the exact screen has never appeared elsewhere, and the review makes
no external priority determination. Finite tests and local search
absence establish neither novelty nor hull completeness. There is
no inference of broader application frequency, more audited blocks
or runtime gains from the zero-variable issued rows.

**Targeted commands and results.** `commands.md` records the actual
paths, commands, outcomes and corrected discovery-path issue. The
independent check ran as

```
python -B research-20261026-joint-convexification/reviews/pump-order-strength-second-r1/independent_check.py
```

and exited zero. Its saved output is `independent-checks.json`: 16
exact symbolic identities, all eight literal source equations and
printed bounds, both examples with all six attaining single-gate
branches, every declared baseline linear/PSD check, the gate-only
Gram decomposition, seven actual local graph boundary states, both
strict margins and all 19 initial frozen hashes. The separate exact
normalization supplement also exited zero. The general cone theorem,
universal domination, support uniqueness and exact disjunction claims
rest on the proofs above; the finite checks give distinct arithmetic
and source-mapping confidence.

The frozen author `check.py` replay exited zero and reproduced the
frozen `checks.json` byte for byte in `author-replay.json`. Its frozen
`freeze.py --verify` also passed. The discovery SOCP and grid LP were
read as provenance but were not run; no solver was needed. Their
near-zero numerical objectives and sampled contact checks are not
proofs. The recorded `.item()` discovery fix is not part of the
mathematical certificate. Both local original PDFs were extracted
with the installed `pdftotext`; no file was downloaded or installed.
The final targeted integrity check verifies frozen inputs, live
source identity and the pre-verdict proof checkpoint.

No project-wide verification, CI status/log inspection, external
browsing, download, install, other-project source access, commit,
solver run or integration was performed. The preliminary `rg` call
mistakenly included nonexistent root-level `directions` and `audits`
paths and was corrected to the explicit R paths; this was a read-only
discovery issue and changed no source or mathematical result. Some
long read output was truncated, and the relevant source/formula
passages were then read with focused ranges.

**Corrections, blockers and recommendation.** No blocking correction
is required for the frozen new note or its exact examples. Preserve
its explicit baseline, the common-moment contract, fixed endpoint off
law, graph interpretation, and support-uniqueness proof when reporting
the result. Calling its rows stronger than B_Q, full Shor or all affine
RLT, counting the examples as original network-feasible points, or
claiming an externally new important relaxation would be unsupported.

I recommend counting this as one complete OTHER whole-claim PASS for
the full new package, including all its source, proof, family, boundary,
projection, encoding and limitation claims. After the required second
independent whole-claim pass, retain it as a negative screening result
for this particular pump anchor family. Parent closeout and any future
topic remain the parent's responsibility; this review authorizes none.
