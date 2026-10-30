# Ordered pump anchor rows: a local redundancy certificate

Research author, 26 October 2026. Repository sources only. **Provisional:
two OTHER whole-claim reviews must pass before promotion.** This is not
an independent review, a new disjunction mechanism, or a solver benchmark.

The displayed source cut is redundant after two ordinary cubic interval
RLT rows for the ordered gate gap and the exact single-gate anchored
hulls. The natural family with three selectable tangent contacts can
strengthen those linear RLT rows, but one additional standard 2-by-2
quadratic order localizer dominates the entire family. The fixed all-off
speed at the lower endpoint makes this latter certificate possible.

An exact rational example below separates the family from the linear
baseline, with attaining laws for every single-gate branch. It fails the
quadratic order localizer. A second example proves that adding that
localizer still does not give the exact ordered-pair or four-state hull.
Thus the dominance certificate does not simply assume the full disjunction.
No candidate in this note survives the cheap localizer screen. These
results support stopping this particular cut-strength direction at that
screen, rather than claiming a further strong relaxation or measured benefit.

## 1. Frozen inputs and the exact local source domain

The two assigned inputs have the requested SHA-256 values:

```text
audits/cardinality-native-applications/report.md
8b6e1fef46586525ff3c410c4cf6e3eb81e265b490efaff9247e4a67a5f06abc
directions/pump-cardinality-transfer/note.md
b9def7c816121a0cf7fe6c1293afbf1cbacb1d976e0ac43e0d18f7113a041c83
```

Both paths are relative to `research-20261026-joint-convexification/`.
Their new claims remain provisional; the proofs here reconstruct the
facts used rather than treating those claims as established dependencies.

The original source is
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`,
SHA-256
`114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`.
Every printed decimal means its exact rational value. There is no
binary64 or cut-tolerance claim.

Use the following original source coordinates:

```text
w=x524, B=x950, C=x951,
(q1,q2,q3)=(b2,b8,b14), (P1,P2,P3)=(x555,x585,x615),
l=3/5, u=1.
```

Here `q` denotes a gate coordinate; after convexification it is its mean.
The local original graph S is exactly

```text
l <= w <= 1,                 B=w^2, C=w^3,
(q1,q2,q3) in {000,100,110,111},
w <= l+(1-l)*q1,             Pi=qi*C (i=1,2,3).
```

This is a relaxation of the projection of the full physical source model:
all other flow, head, network, cost and period constraints are omitted.
Neither example below is claimed to extend to that full model.

The source checks are literal: binary declaration at line 122; e450 at
1129; **both** local order rows e474/e480 at 1177/1189; e954/e959 at
2191/2201; e960/e961/e962 at 2203/2205/2207. The explicit bounds at
3092 and 3302–3303 are `w in [0.6,1]`, `B in [0.36,1]`, and
`C in [0.216,1]`. The `P` variables have no separate `.lo/.up/.fx`
assignment. Their product equations imply their nonnegative bounds and
order. No extra source bound on them is invented. Other stations' order
rows are outside this local block; all ordering among the three retained
gates is included. The implication `b8<=b2` is already known and is not
presented as a new result.

When q1=0, e450 and the speed lower bound force w=l. Consequently every
convex combination of points of S satisfies the exact identity

```text
C-P1=l^3*(1-q1).                                      (1)
```

This is stronger than keeping only speed and cube McCormick rows.
The graph S is compact, so its ordinary convex hull is compact and closed.
All cuts here concern the retained **graph** of B and C, not an epigraph
in which B could be enlarged independently.

## 2. Exact cubic cone and precisely shared moments

For y=(y0,y1,y2,y3), define

```text
L(y) = [[y1-l*y0, y2-l*y1],
        [y2-l*y1, y3-l*y2]],
U(y) = [[y0-y1, y1-y2],
        [y1-y2, y2-y3]],
K = {y: y0>=0, L(y)>=PSD 0, U(y)>=PSD 0}.
```

K is exactly the cone of moments through degree three of finite
nonnegative measures on [l,1]. This is the homogeneous version of the
two rotated cones in `results/shared-variable-term-links.md`, section
“The exact hull of (x,x^2,x^3) in Gurobi.” Nonnegative diagonal factors
are part of PSD; determinant inequalities alone are insufficient.

Here is a standalone proof, including degenerate cases. A measure gives
L and U by integrating respectively `(w-l)*(1,w)*(1,w)'` and
`(1-w)*(1,w)*(1,w)'`, so necessity holds. Conversely put

```text
H0=[[y0,y1],[y1,y2]]=(L(y)+U(y))/(1-l),
H1=[[y1,y2],[y2,y3]],  L=H1-l*H0, U=H0-H1.
```

If y0=0, PSD of H0 gives y1=0. PSD of L then gives y2=0, and the
last diagonals of L and U give y3=0. The zero measure attains y.
If y0>0 and H0 has rank one, write r=y1/y0. Its kernel contains
(-r,1). Since L,U are PSD and their sum is a positive multiple of H0,
both matrices annihilate that vector. Thus y2=r*y1 and y3=r*y2.
Their first diagonals give l<=r<=1; the measure y0*delta_r attains y.

If H0 is positive definite, use the inner product a'H0*b and the
self-adjoint operator T=H0^(-1)*H1. The PSD bounds on L,U put its
eigenvalues in [l,1]. With e0=(1,0), e1=(0,1), one has T*e0=e1.
The spectral measure of e0 therefore has moments

```text
<e0,e0>=y0, <e0,T*e0>=y1,
<T*e0,T*e0>=y2, <e1,T*e1>=y3.
```

It is a nonnegative measure on at most two eigenvalues and attains all
four coordinates. This proves sufficiency. In particular zero branch
mass forces every branch moment to zero.

The baseline retains the common total vector

```text
M=(1,w,B,C)
```

and, for **each** gate i, an on-branch vector

```text
Yi=(qi,Ai,Hi,Pi).
```

Ai and Hi mean `E[qi*w]` and `E[qi*w^2]` at a genuine joint law. They
are auxiliary moments, distinct for each gate. Only M is shared across
the separately convexified single-gate laws. No common distribution is
assumed. Impose

```text
M in K,
Yi in K, M-Yi in K                         (i=1,2,3),
M-Y1=(1-q1)*(1,l,l^2,l^3).                            (2)
```

These are EVERY exact single-gate anchored graph hull for this local
block, with the first gate's off branch correctly fixed at l. Indeed,
each of the two cones provides an attaining branch law; joining the
branches gives that single gate's graph hull. The argument reverses by
conditioning on the gate. Conversely, the different gates' laws need
not be compatible. Equality (2) determines A1,H1 and implies (1).
The scalar cone is included explicitly even though it also follows from
one single-gate split.

## 3. Explicit strong baselines, order rows and scope of RLT

Define four formal state-moment vectors

```text
D0=M-Y1,  D1=Y1-Y2,  D2=Y2-Y3,  D3=Y3.               (3)
```

At a source point they are `(1,w,w^2,w^3)` times the four nonnegative
ordered-state indicators `1-q1,q1-q2,q2-q3,q3`. In a relaxation they
are just differences of the **same** shared auxiliary moments. Write
`djk` for component k of Dj; the second subscript is the speed degree.

The linear baseline B_R consists of (2), nonnegative state masses, and
these four rows for **each** Dj:

```text
beta_jk = <Dj,(w-l)^k*(1-w)^(3-k)> >= 0,  k=0,1,2,3.  (4)
```

Brackets mean coefficient pairing with the four degree-0-to-3 moments,
not a claim that Dj already has a measure. Explicitly, for any d,

```text
beta0 = d0-3*d1+3*d2-d3,
beta1 = -l*d0+(1+2*l)*d1-(2+l)*d2+d3,
beta2 = l^2*d0-(2*l+l^2)*d1+(1+2*l)*d2-d3,
beta3 = -l^3*d0+3*l^2*d1-3*l*d2+d3.
```

These are ordinary interval RLT rows multiplied by an ordered-state
indicator. They need no moments beyond those already used by the exact
single-gate hulls. Every product `(w-l)^a*(1-w)^b` of degree a+b<=3
is a nonnegative combination of the four cubic products: multiply it
by `((w-l)+(1-w))^(3-a-b)/(1-l)^(3-a-b)`. Thus (4) includes all
such lower-degree interval-product rows.

For clarity B_R also explicitly keeps the following implied or
redundant rows; the checker verifies them for both examples:

```text
1>=q1>=q2>=q3>=0,  w<=l+(1-l)*q1,
l^k*dj0<=djk<=dj0                 (j=0..3, k=1..3),
l*djk<=dj,k+1<=djk                (j=0..3, k=0..2).
```

They imply speed/square/cube product order, including
`P1>=P2>=P3`, `C-P1=l^3*(1-q1)`, and
`l^3*(qi-qi+1)<=Pi-Pi+1<=qi-qi+1` for adjacent gates. In particular
all ordinary McCormick rows for each gate times w, B or C are present:
they hold on its two exact branch cones. The tighter source bounds
`B>=l^2` and `C>=l^3` are also retained, not replaced by zero.

If gate-pair variables Gij are introduced, the precise ordered-pair
equations are `Gii=qi` and `Gij=qmax(i,j)`. Their Boolean McCormick
rows hold. The single gate moment matrix with entries
`E[qi*qj]=qmax(i,j)` is PSD: it is the mixture of the four ordered
binary states with masses `1-q1,q1-q2,q2-q3,q3`. No additional gate
pair freedom is used in the examples or dominance arguments.

The stronger baseline B_Q adds just

```text
Q(D1) = [[d10,d11],[d11,d12]] >=PSD 0.                 (5)
```

This is the standard quadratic localizer for the nonnegative ordered
gap q1-q2: at a true source point its quadratic form is
`(q1-q2)*(a+b*w)^2`. It is **one additional** 2-by-2 cone relative to
the shared single-gate lift, with no extra variables. No corresponding
matrix is needed for D2 to dominate the family studied here.

All matrices in these baseline definitions use the same M and Yi.
This is not a claim of all affine RLT or full Shor on the nonlinear
carriers `(w,B,C,Pi)`. No same full matrix for their unspecified products
(such as B*C, C^2, Pi*Pj) has been constructed. The certified RLT rows
are exactly the interval/gate rows above and their nonnegative linear
consequences. In particular independently chosen extensions are not
presented as a single full-matrix certificate.

All of these formulations are closed and bounded in the declared lift:
the single-gate cones have branch masses in [0,1], hence bounded interval
moments. Their projections onto the original retained coordinates are
therefore compact. The proofs below apply to ordinary convex hulls and
their closures without interchanging closure with an unbounded projection.

## 4. The displayed cut is redundant already in B_R

For positive contact speed r define

```text
Tr(w)=r^2/3+2*w^3/(3*r),
Fr(y)=r^2*y0/3+2*y3/(3*r)-y2.
```

The exact identity

```text
Tr(w)-w^2=(w-r)^2*(2*w+r)/(3*r) >= 0                 (6)
```

holds throughout [l,1]. Thus Fr(y)>=0 for every y in K. It includes
the retained speed square; it is not merely an independent power secant.

The target cut is

```text
B <= 3/25+(10/9)*C+(16/75)*q1-(4/9)*P1
     -(3/25)*q2+(1/6)*P2.                             (7)
```

Expanding the right side minus B in the common lift gives exactly

```text
Fl(D0)+F1(D1)+F_(4/5)(Y2).                           (8)
```

The off-branch identity (2) makes Fl(D0)=0. The exact gate-2 on hull
gives F_(4/5)(Y2)>=0. Finally the polynomial identity

```text
T1(w)-w^2
 = (11/6)*(1-w)^3+(5/2)*(w-l)*(1-w)^2
```

gives `F1(D1)=(11/6)*beta_10+(5/2)*beta_11>=0` under (4).
This is a complete conic/linear redundancy certificate for (7).
Only those **two** ordered-gap RLT rows, the fixed off branch, and the
gate-2 on cone are used. No numerical failure to separate is substituted
for a proof. The third gate and its products are unnecessary for this
certificate; their required baseline constraints are nevertheless kept.

The old three-gate row's domination by the known implication is not a
finding of this note. The question addressed here is the extra strength
of (7) after the stronger scalar and anchored baselines.

## 5. Selectable contacts: one quadratic gap cone dominates them all

The natural three-state tangent family, with contacts r0,r1,r2 in [l,1],
is the following source-coordinate affine row:

```text
B <= (r0^2/3)*(1-q1)+(2/(3*r0))*(C-P1)
     +(r1^2/3)*(q1-q2)+(2/(3*r1))*(P1-P2)
     +(r2^2/3)*q2+(2/(3*r2))*P2.                     (9)
```

At the three ordered pair states 00,10,11 it is respectively Tr0,Tr1,Tr2,
so (6) proves validity directly for S, its hull and its closure. Equally,
its residual is `Fr0(D0)+Fr1(D1)+Fr2(Y2)`. This is classical disjunctive
tangent summation. It is not a new general disjunction mechanism.

Because D0 is fixed at l, r0=l dominates every other choice of r0 on
the baseline. Equation (9) then becomes

```text
B <= l^2*(1-q1)+(r1^2/3)*(q1-q2)+(2/(3*r1))*(P1-P2)
     +(r2^2/3)*q2+(2/(3*r2))*P2.                     (10)
```

Taking `(r0,r1,r2)=(3/5,1,4/5)` gives (7) before any elimination.
For r1=r2, (10) is already a tangent bound for the first gate's on
branch. Different contacts are the only remaining possible source of
extra strength against single-gate hulls.

**The inherited localizer.** The second gate's off cone and the fixed
first off branch imply

```text
L(D1)=L(M-Y2)-L(M-Y1)=L(M-Y2)>=PSD 0,                 (11)
```

since `L((1,l,l^2,l^3))=0`. This uses the common total moments and
the actual endpoint off law; it would fail for arbitrary unrelated
single-gate marginal moments or a nonfixed off branch.

Let ar=(-r,1)'. Direct coefficient expansion gives, for any d,

```text
3*r*Fr(d) = ar' [2*L(d)+(2*l+r)*Q(d)] ar.             (12)
```

For d=D1 the two matrices on the right are PSD under (5) and (11),
and 2*l+r>0. Thus Fr(D1)>=0 for **every** positive r, in particular
every selectable r1 in [l,1]. The off branch and gate-2 on branch give
the other two nonnegative residuals. This proves that B_Q dominates
every row (9), including endpoints and zero branch masses. The proof
does not assume a measure for D1 or a full ordered-pair disjunction.

This screening result does not imply that all choices of r1 add nothing
to B_R: the next exact example disproves that stronger assertion.

## 6. Exact rational strength diagnostic before the quadratic localizer

Here is a rational point in B_R. Use q3=P3=A3=H3=0 and the following
**unnormalized** branch laws, whose weights are their branch masses:

```text
first gate off: (7/20)*delta_(3/5),
first gate on:  (14/25)*delta_(3/4)+(9/100)*delta_1,
second gate on: (7/25)*delta_(9/10),
second gate off:(18/25)*delta_(13/20).
```

The third gate's off law is the total first-gate law; its on law is zero.
The two total laws agree in every moment through degree three, exactly:

```text
M=(1, 18/25, 531/1000, 8037/20000),
Y1=(13/20, 51/100, 81/200, 261/800),
Y2=(7/25, 63/250, 567/2500, 5103/25000),
D1=(37/100, 129/500, 891/5000, 12213/100000).
```

Every displayed atom lies in the actual source box [3/5,1]; the first
off law is exactly at 3/5. These are attaining certificates for all
scalar and single-gate cones, not just PSD determinant computations.
For D1 the four cubic interval RLT values in (4) are

```text
(847,441,63,9)/100000.
```

D0, D2=Y2, D3=0 have actual nonnegative interval laws, so their interval
RLT rows hold as well. The gate-pair equations and all bound, McCormick,
offspeed and product-order rows declared in Section 3 hold. In particular
`w=18/25<=3/5+(2/5)*(13/20)=43/50`, and B,C are inside the printed
source bounds. The checker evaluates all declared rows rather than just
the final cut's coefficients.

Contacts `(r1,r2)=(7/10,9/10)` give the rational row

```text
B <= 9/25-(59/300)*q1+(8/75)*q2
     +(20/21)*P1-(40/189)*P2.                        (13)
```

The point violates (13) by exactly **61/42000**. Thus a general-contact
row genuinely strengthens B_R in the retained source coordinates.
It is a local relaxation witness, not a full-network witness.

The cheap known localizer (5) rejects it:

```text
det Q(D1)=-63/100000,
(-7/10,1)*Q(D1)*(-7/10,1)'=-17/10000.
```

Equation (11) still holds; the missing quadratic gap consistency is
exactly what the family exploits here. This example therefore does not
establish strength beyond B_Q, full Shor, all affine RLT, or the exact
pair/four-state disjunction. It is included to make the baseline
distinction and the family screen concrete.

## 7. The quadratic screen is weaker than the exact disjunction

For a second rational point use q3=0 and these branch laws:

```text
first gate off: (1/50)*delta_(3/5),
first gate on:  (19/50)*delta_(3/5)+(3/10)*delta_(4/5)+(3/10)*delta_1,
second gate on: (2/5)*delta_(3/5),
second gate off:(3/10)*delta_(4/5)+(3/10)*delta_1.
```

Again all total moments through degree three agree and every scalar
and single-gate branch is attained in the actual box. Here

```text
M=(1,39/50,159/250,27/50),
q1=49/50, q2=2/5,
D1=(29/50,66/125,303/625,1404/3125).
```

Its D1 Bernstein values are `(7/6250,3/1250,3/1250,27/1250)`,
and `det Q(D1)=3/1250>0`, with d10>0. All other state differences
have genuine interval laws. Thus this point lies in B_Q and satisfies
every row (9).

But the upper interval localizer is negative in a known direction:

```text
(-4/5,1)*U(D1)*(-4/5,1)' = -1/3125 < 0.              (14)
```

The reason is transparent from the signed difference law
`D1=(3/10)*delta_(4/5)+(3/10)*delta_1-(1/50)*delta_(3/5)`:
the first two atoms kill `(1-w)*(w-4/5)^2`, and the last contributes
the negative value (14). This is not a nonnegative gap law.

The distinction survives projection to the original source coordinates.
Here P2=l^3*q2; any nonnegative second-gate on law with those retained
coordinates must be supported at l, because w^3-l^3 is nonnegative
on [l,1] and vanishes only at l. Hence its first two moments are forced
to the displayed ones. The first off law is already forced to l by the
source. Any true ordered joint law would therefore have exactly the
displayed D1 moments and would contradict (14). The retained source
point is outside the exact local ordered-pair hull, as well as the
four-state hull. This proves that the dominance certificate for (9)
has not assumed either exact disjunction in disguise.

For comparison, the exact four-state baseline imposes Dj in K for all
j in (3), D0 fixed as in (2), and sum Dj=M. Set each Yi to the sum
of states whose gate i is one. Every state cone has an attaining law;
label it with its ordered binary state and combine the laws. Conversely
every source mixture has exactly these state moments. This proves the
formulation is the exact local hull, including zero masses and closure.
It dominates B_Q and every cut here. It is a benchmark, not a proposed
improvement. Its total implementation cost may compare favorably with
separate single-gate cones; “one extra cone” above means incremental
cost relative to an already chosen single-gate baseline, not a claim
that B_Q is the cheapest overall formulation.

## 8. Encoding, prior check, uncertainty and verification

A fixed positive rational contact gives rational coefficients in (9).
Each row needs a fixed number of additions, multiplications and divisions
by a nonzero rational contact, with polynomial bit size in the input
encoding. The issued row uses only source coordinates. The lift used
for the comparison has Ai,Hi for each gate (A1,H1 can be eliminated
using (2)); (4) adds linear rows and (5) adds one rotated SOC. A real
2-by-2 PSD matrix `[[a,b],[b,c]]` is encoded by
`norm((2*b,a-c))<=a+c`, including nonnegative diagonal factors.
There is no arbitrary-moment rational optimal-pricing claim or required
new binary variable. No solver integration is provided.

The scoped repository prior check read the two frozen assigned notes,
the original GAMS model, the named cubic-hull section of
`results/shared-variable-term-links.md`, and the source/prior discussions
in `directions/pump-moment-hull/note.md` and
`directions/pump-head-band-cuts/note.md`. It also inspected the retained
primary texts:

- `literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md`,
  Section 5.1, interval moment hulls and conic representations;
- `literature/papers/huang2019-optimal-operation-of-water-supply/fulltext.md`,
  Chapter 5, Sections 5.4–5.5, especially Example 5.41 on this network
  and pump-cost hyperplanes.

These sources already establish the relevant interval moments, scalar
power convexification, and substantial pump-cut precedent. Ordered-state
decomposition, interval RLT, and the quadratic gap localizer are classical
ingredients. The useful author consequence here is the **specific
redundancy screen**: the endpoint cut has a two-row RLT certificate,
and the fixed endpoint off law transfers the lower cubic localizer so
that one quadratic order matrix dominates all selectable contacts.
Whether this exact source-specific consequence has appeared elsewhere
is unresolved. No external priority clearance is inferred from a local
search. No measured solver benefit is claimed.

Numerical discovery used only installed packages. `discover.py` solves
small, explicitly declared local SOCPs; numerical near-zero optima are
not the redundancy proof. `grid_witness.py` uses an LP on nine rational
speeds and then reconstructs its active system over exact rationals.
The first LP replay hit a NumPy scalar-conversion error; using `.item()`
corrected it before the successful reconstruction. The final standalone
`check.py` uses exact rational/symbolic arithmetic to check the source
markers and bounds, input hashes, both attaining branch-law systems,
all declared linear rows, PSD certificates, identities (6), (8), (12),
the two strict margins, and the non-disjunction example. Its finite
contact checks support the identities; the proofs above establish the
whole parameter ranges.

Targeted commands and their actual results are recorded in `commands.md`
and `checks.json`. No project-wide verification or CI checks were run.
All writes are confined to this assigned new directory. No browsing,
downloads, installations, other-project contents, commits, solver
integration, CI inspection, or child tasks were used. Two OTHER complete
reviews of the mapping, domain, cone proof, baselines, dominance proofs,
examples, encoding and limitations remain required. This author work
does not count as either review and does not authorize further topics.
