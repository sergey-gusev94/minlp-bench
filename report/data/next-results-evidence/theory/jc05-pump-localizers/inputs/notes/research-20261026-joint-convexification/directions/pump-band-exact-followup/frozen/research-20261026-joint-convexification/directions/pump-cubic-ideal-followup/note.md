# A pump moment cut beyond all affine multiples of the fixed-head row

Status: parent-derived candidate with a complete pointwise validity proof
and an exact rational four-atom certificate. Two independent complete
reviews are required and are not yet assigned. No novelty or solver-speed
claim is made. Only repository sources were used.

This strengthens the comparison in `directions/pump-moment-hull/note.md`.
That note's example is already rejected by multiplying the head equality
by speed. The candidate here satisfies the head row multiplied by **every
affine function of flow and speed**, while retaining the entire joint box
moment hull through degree three and the bounded power epigraph.

## 1. Physical branch and precise mathematical baseline

Use the two-operating-pump, fixed-initial-head branch of station D in
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
Write `q` for each operating flow and `w` for shared speed. Set

    a=34.92732674, b=2.03724124, d=83.61644904, h=12.9,
    g(q,w)=a*w^2+b*q*w-d*q^2-h,
    6/25<=q<=29/50, 7/10<=w<=1.

The coefficient `d` includes the network loss `5*(2q)^2`; omitting it
changes the physical fiber. Define

    p(q,w)=17.4714791*w^3-39.98407808*q*w^2
           +134.55943082*q^2*w-135.88441782*q^3,
    kappa=0.309838295393634, Gmax=42.066542469172.

Let `F` be the set with these box bounds, `g=0`, and
`0<=gamma<=Gmax`, `kappa*gamma>=p(q,w)`. Retain all monomials
`q^i*w^j` with `i+j<=3`, and the cost coordinate. The true object is
the ordinary moment/epigraph hull of `F`.

The comparison relaxation is stronger than separate scalar cubic hulls.
First take the **entire joint graph hull of all these monomials** over
the box with the bounded power epigraph, without the head equation.
Then impose

    E[g]=0, E[q*g]=0, E[w*g]=0.                         (1)

These impose every degree-at-most-three equality obtained by multiplying
the quadratic head equation by an affine function. The finite law below
is a direct membership certificate in the pre-row joint hull, so no claim
about completeness of a sampled box-moment formulation is needed.

This baseline does not impose all higher-degree ideal relations, all
physical-fiber moment inequalities, or the remaining network rows.
It does not claim whole-instance feasibility.

## 2. A degree-three polynomial nonnegative on the physical fiber

Put

    e=b/(2a), r=sqrt(d/a+e^2)>0, delta=h/a,
    t=w+(e+r)q, u=w+(e-r)q, c=29/20.

Direct expansion gives `tu=delta+g/a`. Thus on `F`, `tu=delta>0`
and `t>0`. Let `P(T)=(T-c)^3`, and write

    P(T)^2=sum_{k=0}^6 v_k*T^k.

Define the following polynomial of degree at most three in the original
variables, with coefficients in `Q(r)`:

    L(q,w)=sum_{k=0}^2 v_k*(u/delta)^(3-k)
            +sum_{k=3}^6 v_k*t^(k-3).                 (2)

**Validity proof.** On `g=0`, substitute `u/delta=1/t` in (2). It becomes

    L(q,w)=(t-c)^6/t^3>=0.                            (3)

Therefore its moment linearization is valid for the true hull. This is
one of the established interval/Laurent-moment PSD inequalities, not a
new moment-cone theorem. Its useful content here is the source-specific
comparison beyond (1).

For a rational row, expand `L=sum c_ij*q^i*w^j`. Replace each coefficient
by `ceil(10^10*c_ij)/10^10`, calling the resulting polynomial `Lhat`.
Because `q,w>=0`, each monomial is nonnegative, so `Lhat>=L` pointwise.
Consequently `Lhat>=0` is also valid on `F`. No numerical sign decision
is used to certify a ceiling: the checker compares numbers exactly in
the quadratic field.

The rational coefficients are:

| Monomial | Coefficient in `Lhat` | First pump's stored coordinate |
| --- | --- | --- |
| 1 | `-24389/400` | constant |
| w | `211068274593/1000000000` | `x542` |
| w^2 | `-181644254553/625000000` | `x986` |
| w^3 | `927369487401/5000000000` | `x987` |
| q | `-557172731299/2500000000` | `x362` |
| q*w | `8287162492547/10000000000` | `x147` |
| q*w^2 | `-2088922594111/2500000000` | `x766` |
| q^2 | `-268642015483/400000000` | `x926` |
| q^2*w | `12833432893963/10000000000` | `x767` |
| q^3 | `-802294867879/1250000000` | `x927` |

Replacing each monomial by its retained coordinate yields an explicit
linear inequality without new variables.
The displayed source mapping is valid on the stated two-operating-pump
branch; applying this row unconditionally to off-state points is not
justified here.

## 3. An exact four-atom stronger-baseline certificate

Use the four box atoms

    (q,w)=(6/25,7/10), (7/20,137/170),
           (23/50,7/10), (1/2,82/85).

Let their probabilities be `N_i/N`, where

    N =8008702187041874897208986848192622171,
    N1=1451895950178175604980334631727661325,
    N2=5722347473471134647867389710729162590,
    N3=1400031429148958618171092791086075,
    N4=833058731963415685743091412944712181.

All four probabilities are positive and sum to one. Equivalently, they
are the unique solution of the four rational equations consisting of
normalization and (1). Exact substitution verifies all four equations.
Each atom lies in the original box and satisfies

    0<=p(q,w)<=kappa*Gmax.

Choose `gamma=p(q,w)/kappa` on each atom. The resulting finite law
therefore proves membership in the entire pre-row joint box moment and
power-epigraph hull. Equations (1) hold exactly, not within an LP tolerance.

Nevertheless, the retained rational cut value is

    E[Lhat]=
    -66740966441767517198470392784993803584326484707 /
     160174043740837497944179736963852443420000000000000
    <-1/2400.                                          (4)

The candidate is excluded by the true physical-fiber hull. It remains
feasible after every affine multiple of the head equality, including
the speed multiplication that excludes the earlier example.

All powers through degree three have one common representing box law.
Thus the separation is stronger than an inconsistency between separate
univariate moment relaxations. The actual atom coordinates do not obey
the head equation pointwise; that is precisely the restriction the
comparison relaxation lost.

## 4. Source mapping and prior-work boundary

The existing pump note contains the full local-block source map. The
parent also inspected these literal GAMS source locations directly:

- `e44/e50`, lines 317/329: the identical pump-head coefficients.
- `e1170`–`e1180`, lines 2623–2643: flow/speed products, squares and
  cubes entering the cost and head rows.
- `e900/e902`, lines 2083/2087: the first flow square and cube.
- `e684/e690`, lines 1639–1658: the cubic power epigraph and `kappa`.
- `e240/e246`, lines 709/721, and fixed levels at lines 2860/2872:
  the difference `103+4-(90+4.1)=12.9`.
- `e264/e282`, lines 757/793, and `e720/e721`, lines 1723/1725:
  the station/network head relation and coefficient `5` on total-flow square.
- `e168/e222`, lines 565/673: active-flow bounds `0.24,0.58`.
- `e468`, line 1165, and the stored speed bounds: the active-speed range.
- `e564/e618`, lines 1357/1465: equality of the first operating pump's
  head to the station head when its gate is one.
- Lines 3164/3170: the two cost upper bounds.

The equal-flow implication for two operating identical pumps is established
in the earlier local waterno2 analysis. It also follows on these bounds
by subtracting their head equations: the factor multiplying the flow
difference is `b*w-63.61644904*(q1+q2)<0`. Hence the flow difference is zero.
This note is conditional on that two-active branch. It does not create
a global cut valid when either pump is off without a separate disjunction.

The Laurent/projective moment method is classical and already used in
`directions/pump-moment-hull/note.md`, Section 3, and the retained
He–Liu–Tawarmalani fractional-programming source, Section 5.1.
The current result does not reprove a new interval moment cone or a new
general equality-before-convexification principle. It adds a specific
counterexample and a rational mixed cubic row beyond the prior stated
degree-three head-multiplier baseline. External priority is unresolved.

The polynomial has sizeable coefficients and cancellation. The raw gap
in (4) is not a scale-independent efficacy measure. No benchmark bound
or runtime improvement is claimed, and sharper input bounds or other
valid physics cuts could already reject the candidate.

## 5. Discovery and targeted verification

A bounded floating-point LP search used 35-by-35 rational flow/speed
grids on each of the two positive operating-count branches, filtered by
the source power cap and `u>0`. For each branch it tried 16 cubic-square
normals `(t-c)^6/t^3` with centers between `1.05` and `1.8`, imposing
normalization and (1). The best reported objective was approximately
`-0.0004166779683`, with equality residual below `8e-14`. This was a
discovery observation, not a proof. The four atoms were reconstructed
rationally and the probabilities solved exactly afterward.

The actual reproducible exact command is

```sh
python3 -B research-20261026-joint-convexification/directions/pump-cubic-ideal-followup/check_exact.py
```

It passed. `certificate.json` records every atom, probability, quadratic
field value, rational coefficient and final cut value. The checker uses
standard-library `Fraction` arithmetic, rational Gaussian elimination and
exact quadratic-field sign comparisons. Floating estimates only start
the coefficient-ceiling searches; exact comparisons certify the result.
Fifteen literal source markers also check the head/power coefficients,
initial levels and retained-coordinate map. The source hash is recorded.

A separate small LP experiment tried reducing coefficient magnitudes by
subtracting affine multiples of `g`. It offered only a modest reduction
and is not used in (2)–(4) or claimed as an optimal normalization result.
No solver integration, installation, network access, project-wide
verification, CI inspection or other-project access occurred.

Two independent full mathematical reviews must check validity, baseline
membership, every source-applicability qualification, rational rounding
and the explicit certificate before this candidate is promoted.
