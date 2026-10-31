# Cubic head-band cuts in the existing waterno2 variables

Status: parent-derived candidate, with proofs and an exact six-atom
certificate. Two independent complete reviews are required. No external
priority, benchmark-bound improvement, or solver-speed claim is made.
Only repository sources were used.

The main application claim is that a classical matrix-localizing construction
can strengthen the existing cubic variables of station D in waterno2_06
without fixing its head, choosing its operating-pump count, or introducing
new moments. A six-atom certificate separates it from the entire joint
box cubic hull, all affine head multipliers, and the exact two-dimensional
fixed-head input hull taken together. This is a local-block comparison,
not a certificate of feasibility for the full network relaxation.

## 1. A cubic family on a product superlevel set

For delta>0 and c>0, define

    D_c(t,u)=t^3-6c*t^2+15c^2*t-20c^3
             +(15c^4/delta)*u-(6c^5/delta^2)*u^2
             +(c^6/delta^3)*u^3.                         (1)

**Proposition 1.** If t,u>0 and t*u>=delta, then D_c(t,u)>=0.

Put phi(v)=v^3-6v^2+15v-10. Its derivative is
3*((v-2)^2+1)>0 everywhere. With x=t/c and y=c*u/delta,
we have xy>=1 and

    D_c/c^3=phi(x)+phi(y)
           >=phi(x)+phi(1/x)=(x-1)^6/x^3>=0.             (2)

Thus validity holds on a full product superlevel set, rather than only on
the equality curve used in the previous fixed-head pump note. The limit
c=0 is t^3>=0 and can be included separately.

This is also an explicit classical matrix-localizing inequality. Set

    M(t,u)=[[t,1],[1,u/delta]],
    v_c(t,u)=(t-3c, 3c^2-c^3*u/delta).

The assumptions imply M>=0 and t*u/delta-1>=0. Direct expansion gives

    D_c=v_c^T*M*v_c+2c^3*(t*u/delta-1).                 (3)

Consequently (1) is not a new general nonnegative-polynomial theorem or
a family beyond all degree-three matrix localizers. Equation (3) explains
precisely which standard stronger baseline would already contain it.

There is a simple on/off lifting. Suppose z is binary, t*u>=delta when
z=1, and t=u=w>=w_L>=0 when z=0. Set

    beta_c=D_c(w_L,w_L).

On the off state, D_c(w,w) is increasing in w by the same derivative
calculation. On the on state use Proposition 1. Hence

    D_c(t,u)>=beta_c*(1-z).                             (4)

This proof permits beta_c of either sign. It does not assert coefficient
maximality among other liftings, or exactness of any hull. If delta,c,w_L
are rational, beta_c is rational.

## 2. Why these cuts apply to every station-D pump and period

The source is
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
All decimal constants below are the literal rational source constants.
For each of the two pumps at station D and each of its six periods, write
q for that pump's flow, w for shared speed, z for its gate, and Q for total
station flow. The source implies

    a=34.92732674, b=2.03724124, d0=63.61644904,
    0.24*z<=q<=0.58*z, z in {0,1}, 0.7<=w<=1,
    Q=q_1+q_2>=q>=0,
    H_pump=a*w^2+b*q*w-d0*q^2,
    z=1 => H_pump=H_station,
    H_station=h+5*Q^2,
    h=13+level_3-level_2>=10.                            (5)

In the first period h=12.9. In each later period, level_2<=5 and
level_3>=2 give h>=10. None of these deductions requires equal active
flows or a fixed number of active pumps.

Set d=d0+5=68.61644904. If z=1, (5) gives

    a*w^2+b*q*w-d*q^2=h+5*(Q^2-q^2)>=10.

If z=0, q=0 and the left side is at least a*(0.7)^2>10. Thus the
following inequality holds for every feasible network point and every
one of the twelve pump/period blocks:

    C(q,w)=a*w^2+b*q*w-d*q^2>=10.                       (6)

Put

    e=b/(2a), r=sqrt(d/a+e^2), delta=10/a,
    s=w+e*q, t=s+r*q, u=s-r*q.

Then t*u=C/a>=delta. Since w>0 and q>=0, t>0; the product inequality
then gives u>0. Propositions 1 and (4) apply with w_L=0.7.
In particular, the unlifted D_c>=0 and the lifted (4) are globally valid
for these source blocks across all operating counts and heads.

Expanding (1) in q,w produces a polynomial of total degree at most three.
The model already stores every monomial needed for it. With the first
pump in the first period as an example, these are

| Monomial | Stored source coordinate |
| --- | --- |
| q, w | x362, x542 |
| q*w, q^2, w^2 | x147, x926, x986 |
| q*w^2, q^2*w, q^3, w^3 | x766, x767, x927, x987 |

Use the ungated speed cube x987, including when z=0. The source's
gated power-cost coordinate x765=b44*x987 is not interchangeable with
it off state. `certificate.json` gives the checked coordinate map for
all twelve blocks, not just this example.

For rational linear cuts, round each coefficient in the q,w expansion
up to the next multiple of 10^-10. Call the result Dhat_c. Because
q,w>=0, Dhat_c>=D_c pointwise. Therefore

    Dhat_c>=0,   Dhat_c>=beta_c*(1-z)                  (7)

are valid as well. The checker certifies each ceiling exactly in Q(r).
The coefficients for c=3/2 are in `certificate.json`; the constant is
-135/2. In this example beta_c is positive and approximately 31.835.
No statement of numerical conditioning follows from exact validity.

Literal source anchors for (5) are e44--e55 (pump heads), e168--e179
and e222--e233 (gated flows), e75--e80 and e516--e521 (total flow),
e240--e251 (levels and pressures), e264--e269 and e282--e287 (network
and station heads), e720--e731 (the network-loss squares), e564--e575
and e618--e629 (active-head equality), and the stored level/speed bounds.
The exact checker checks every period and both pumps, including the
head-square aliases and mixed-cubic monomial definitions.

## 3. A fully rational matrix cut using the same moments

The radicals and rounding in (7) can be avoided by another familiar
Lorentz-cone matrix representation. Write R=d/a+e^2>0 and define

    N(q,w)=[[s, R*q, delta],
            [R*q, R*s, 0],
            [delta, 0, delta*s]],  s=w+e*q.             (8)

For s>0 its lower diagonal block is positive definite. Its Schur
complement is

    s-R*q^2/s-delta/s=(C/a-delta)/s>=0.

Thus N is positive semidefinite on the entire source domain established
above. All of its coefficients are rational.

Let b(q,w)=(1,q,w). For a formal moment functional ell retaining every
monomial through degree three, form the symmetric nine-by-nine matrix

    L_(i,a),(j,b)=ell[N_ij(q,w)*b_a(q,w)*b_b(q,w)].      (9)

**Proposition 2.** Every true source moment point satisfies L>=0.
Every entry is an affine expression in already retained moments. For
rational candidate coordinates, checking (9) and extracting a rational
strictly separating row on failure takes polynomial bit work in their
encoding length, with matrix order fixed at nine.

For validity, integrate the positive semidefinite matrix
N(q,w) tensor (b*b^T) at each source point. A vector V of nine constants
is three affine functions f_i(q,w). Its quadratic evaluation is precisely

    V^T L V=ell[f(q,w)^T*N(q,w)*f(q,w)]>=0,            (10)

a rational linear inequality in the existing cubic moments. The matrix
order and the number of monomials are constants. Rational symmetric
elimination checks positivity: a negative diagonal gives a certificate;
a zero diagonal with a nonzero off-diagonal entry gives a rational
two-coordinate negative direction; otherwise use a positive diagonal
pivot and its Schur complement. Lift each resulting direction through
the rational congruences. This handles singular matrices exactly and
uses polynomial bit work in fixed dimension. It does not solve an exact
SDP or claim exact membership in the physical moment hull.

Equation (9) is a standard matrix-localizing relaxation, specialized to
source variables that are already present. It can be imposed as a PSD
block or used only to generate violated linear cuts; no solver code is
implemented here. Neither (9) nor (7) is asserted to describe the whole
head-band hull. Also, no containment between the two different matrix
localizer representations, or between (9) and the gate-lifted family,
is claimed solely from their pointwise equivalence.

## 4. Exact strict comparison after sharp coordinate bounds and input hull

For the comparison only, restrict to one active pump, zero flow in the
other pump, and the local head slice h=10, admissible in later periods.
Then g(q,w)=C(q,w)-10=0 is the physical input curve. Use the literal
active-flow and speed box. Let

    p(q,w)=17.4714791*w^3-39.98407808*q*w^2
           +134.55943082*q^2*w-135.88441782*q^3,
    kappa=0.309838295393634, Gmax=42.066542469172.

The comparison relaxation B consists of the following intersection in
the retained coordinates:

1. The entire joint graph hull of all monomials through degree three
   over the sharp coordinate box of the bare head curve, together with
   0<=gamma<=Gmax and kappa*gamma>=p(q,w), before imposing g=0.
2. ell[g]=ell[q*g]=ell[w*g]=0, hence every affine multiplier of g.
3. The exact convex hull of the bare two-dimensional input graph g=0
   in its original q,w box, imposed on the same first moments.

The input hull in item 3 concerns the bare head curve, not its intersection
with the power cap. Item 1 does retain the power cap pointwise. No claim
is made about taking the entire physical curve/power moment hull, or
about any full-network relaxation. Matrix localizers such as (9) are
outside B; otherwise the strict comparison would be false by construction.

The exact input curve is

    w=f(q)=-e*q+sqrt(R*q^2+delta).

It is increasing and strictly convex on [0.24,0.58]. In particular,
f''=R*delta/(R*q^2+delta)^(3/2)>0; f'>0 follows by squaring the
positive quantities at q=0.24 and then monotonicity of f'. The true
coordinate interval is [q_L,0.58], where f(q_L)=0.7. The sharp speed
range is [0.7,f(0.58)]. Exact rational sign tests give

    0.33255<q_L<0.33256,
    0.95646<f(0.58)<0.95647.

Take the six atoms

    (1/3,7/10), (1679/5000,7/10), (3203/7500,317/400),
    (7627/15000,7/10), (4313/7500,19/20),
    (8663/15000,19/20).                              (11)

Their probabilities are the unique rational solution to normalization,
the three multiplier equations in item 2, and

    ell[q]=11/25,  ell[w]=2019/2500.                   (12)

The exact probabilities, linear system, all coefficients and final values
are stored in `certificate.json` and reproduced by `check_exact.py`.
Every probability is positive. Each atom lies in the sharp coordinate
box and satisfies 0<=p(q,w)<=kappa*Gmax. Choosing gamma=p/kappa
at every atom therefore proves membership in item 1 directly, without
assuming a finite box-moment relaxation is complete. The three head
residuals vanish exactly, proving item 2.

For item 3, the mean in (12) lies strictly above f, because g evaluated
at that mean is positive, and strictly below the endpoint secant. The
latter is certified by the smaller rational value

    0.7+(0.95646-0.7)*(11/25-0.33256)/(0.58-0.33256)
       >2019/2500.                                   (13)

Increasing the left endpoint and decreasing the right endpoint height
decreases this secant at the fixed interior mean. Thus (13) is a lower
bound on the actual secant. The convex hull of a continuous convex graph
on an interval is the region between its graph and endpoint secant: use
Jensen for necessity, and interpolate the Dirac law at the prescribed
mean with the endpoint law of that same mean for sufficiency.
This proves item 3, including existence of its separate realizing law.
That law need not agree with the six-atom law; their incompatibility is
the joint convexification issue at stake.

Yet the rounded c=3/2 cut has

    ell[Dhat_c]=
     -547732227834749620562731678776138112873883247192381273013 /
      2736955112019032591870267545466845315941075000000000000000000
     <-1/5000.                                        (14)

The fully rational localizer cut is separated as well. In the ordering
(f_0 coefficients, f_1 coefficients, f_2 coefficients), each on (1,q,w),
choose

    V=(496,701,-1000, -391,-738,890, -241,195,192).

Its exact value in (10) is less than -9/10. This integer scaling is
arbitrary; the value is not a normalized efficacy measure. Both cuts
therefore strictly improve B. Since every affine head multiplier is
zero, the example also passes all eight prior degree-three lower/upper
head-band RLT rows for the band [10,16.5]: lower rows vanish, and upper
rows are nonnegative constants times expectations of box slacks.

This six-atom example is distinct from the earlier four-atom, two-active,
fixed-initial-head example. The new coordinate-hull check rules out the
simple explanation that only input bound tightening or the exact bare
head-curve convex hull was missing. Further network rows, stronger
cost-aware input hulls, or other moment localizers could reject it.

## 5. Prior work, verification and practical limits

The cubic positivity and matrix-localizing constructions are classical.
Equation (3) explicitly prevents claiming a family beyond those methods.
The proposed contribution is the source-specific global deduction (6),
the rational cut compiler in existing cubic variables, and the strict
stronger-baseline certificate (11)--(14). Practical usefulness remains
a question for future solver work, which the user did not require.

The relevant retained primary literature includes
`literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md`,
Section 5.1, printed pp.18--20, for projective and interval moments;
`literature/papers/huang2019-optimal-operation-of-water-supply/fulltext.md`,
Chapter 5, Sections 5.4--5.5, Algorithms 5.2--5.3 and Example 5.41,
printed pp.120--127 (fulltext lines 3696--3866), for bivariate cubic
pump-cost cuts on this network. Those box-domain cuts are contained in
item 1 of B. They must not be described as new work here.

Earlier repository work includes `results/shared-variable-term-links.md`
(scalar cubic graph hulls and qualified computational observations),
`paper-open-minlplib/sections/B8-waterno2.tex` (network and operating-count
deductions), and this workspace's `directions/pump-moment-hull/note.md`
and `directions/pump-cubic-ideal-followup/note.md`. They supply the prior
local source mapping, exact fixed-head fiber lift and weaker comparisons.
This note does not change those frozen files while their reviews run.
No external-priority clearance is possible from this bounded audit.

Floating-point LP discovery on a 101-by-101 rational box grid, filtered
by positive u and the literal power cap, found (11) for prescribed mean
(12) and c=3/2. Its reported cut value was approximately -0.0002001248.
A coarser grid failed to provide a certificate at the tested means; no
negative mathematical conclusion follows from those failed searches.
A numerical eigenvector of (9), rounded to the integer V above, suggested
the rational matrix cut. All retained claims use exact reconstruction,
not those floating values.

The targeted command

```sh
python3 -B research-20261026-joint-convexification/directions/pump-head-band-cuts/check_exact.py
```

passed, using standard-library rational arithmetic and exact quadratic-field
sign comparisons. It checks 146 literal source identities/bounds, all
twelve coordinate maps, the six positive probabilities, sharp coordinate
brackets, the exact input-hull comparison, power caps, head multipliers,
the localizer identity, coefficient ceilings and both violations.
`commands.md` distinguishes these checks from independent proof review.
No installations, external access, commits, solver integration, project-wide
checks or CI inspection occurred.

Every mathematical and source-applicability claim in this note must pass
two independent complete reviews before promotion. A failed comparison
or prior equivalent result will narrow its contribution accordingly.
