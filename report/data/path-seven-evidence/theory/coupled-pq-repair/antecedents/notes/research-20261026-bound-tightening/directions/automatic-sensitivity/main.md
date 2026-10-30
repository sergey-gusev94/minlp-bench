# Automatic sensitivity and repair certificates for rebuilt relaxations

Date: 2026-10-26. Local repository sources only. AS1--AS5 and their supporting
claims have completed two independent mathematical reviews, with the AS5
scope correction applied. See `../../reviews/ACCEPTED.md` for version coverage
and limits. Author checks are not formal verification. The contribution
assessment remains provisional: publication priority and end-to-end solver
benefit are unestablished.

The useful distinction is between certifying an OBBT map from its individual
constraint dependencies and merely assuming a comparison matrix for that map.
For a structured class, row inequalities give a uniform support certificate
without a cover of active LP bases. For another class, interval derivative
bounds give explicit repair constants for cyclic nonlinear graph constraints.
Both use classical monotone iteration and contraction tools; those tools are
not claimed as new.

## 1. Status and closest antecedents

| ID | Result | Status and limit |
|---|---|---|
| AS1 | Row-wise finite inequalities certify uniform coordinate-support sensitivity for monotone, piecewise affine upper maps representing a relaxation. | New local candidate construction; full proof below. Requires a common invariant state box and a proof that its greatest fixed point is feasible for the complete relaxation. No active-basis enumeration. |
| AS2 | A two-variable rebuilt McCormick family has a certified matrix with row sum `7/18<1` on an explicit invariant endpoint rectangle. | New worked candidate beyond the earlier fixed-matrix and single-square examples. Exact map changes active McCormick rows at `u=v`. Uses AS1; no performance claim. |
| AS3 | Derivative majorants and box invariance certify repair constants for coupled cyclic bilinear graph systems; rational supersolutions avoid computing an inverse. | New OBBT-specific construction/application of classical contraction error bounds. Covers signed dependencies through absolute derivatives. Not a new inverse-bound principle. |
| AS4 | An explicit cyclic nonconvex graph system has rational repair constants and a uniform OBBT width factor at most `1/2`. | New worked candidate beyond the prior one-graph and forward-path examples. The unweighted derivative row-sum test fails. |
| AS5 | Pointwise inverse bounds, Slater-only routes, arbitrary side constraints, and unscaled conditioning do not yield the desired general result. | Reviewed scope diagnostics/counterexamples. Uniform conditioning is a sufficient proof route, not a necessary condition for every Lipschitz support family. |

Source locators are relative to the repository root:

- `paper-adaptive-obbt/sections/constraints.tex`, labels
  `prop:rebuilt-basis-con`, `thm:cover-con`, `prop:coverage-con`, and
  `cor:residual-input-con`; and
  `paper-adaptive-obbt/appendices/parametric-proofs.tex`, both proofs.
  These already handle changing matrices by differentiating certified bases
  and covering the full parameter region. AS1 replaces the basis cover with
  structural row inequalities on a narrower class; it does not extend that
  paper to arbitrary LP matrices.
- `paper-adaptive-obbt/sections/residual.tex`, labels `thm:residual`,
  `prop:least-majorant`, and subsection `sec:residual-cost`;
  `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R5.
  These already give a residual tail once a uniform matrix is supplied.
  AS1 concerns how to supply that matrix, not a new residual-tail theorem.
- `paper-adaptive-obbt/sections/constraints.tex`, `sec:repair-con`,
  `thm:repair-con`, `cor:repair-rate-con`, and the explicit graph example;
  `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C4, C5 and
  “A nonlinear equality with explicit rational constants.” AS3 supplies
  constants for an entire cyclic graph class; the downstream growth-transfer
  argument remains the prior theorem.
- `research-20261003-adaptive-obbt/CLOSEOUT.md`, “Remaining research
  questions,” item 2, explicitly identifies automatic constants as open.
- `literature/papers/rump2010-verification-methods-rigorous-results-using/fulltext.md`,
  Section 13, Theorems 13.1--13.3, especially (13.8)--(13.9), supplies
  verified derivative enclosures and preconditioned nonlinear root maps.
  Its strictly interior Krawczyk enclosure proves existence and uniqueness;
  AS3 uses non-strict invariance plus a separate contraction certificate.
  These verification and preconditioning ingredients are classical, not
  new contributions of AS3. The retained local statement was read directly.
- `research-20260922/iterated-obbt/theory.md`, Sections 2–4;
  `research-20260922/iterated-obbt/proofs-12-11.md`, Theorem 12 and its
  factor-composition lemmas. These already contain contraction and
  second-order McCormick error propagation. AS3 does not claim either
  generic contraction or the quadratic envelope-error order as new.
- `literature/papers/belotti2012-on-feasibility-based-bounds-tightening/fulltext.md`,
  Section 3 and Theorem 4.1, already describes greatest fixed points and
  computes the fixed-matrix linear FBBT limit through one LP. Accordingly,
  neither monotone closure nor its LP representation is an AS1 novelty
  claim. The narrower candidate is a polynomial-size row certificate of
  sensitivity across an entire family with changing coefficients, plus
  the explicit obligation connecting that closure to exact OBBT supports.
- `notes/research-20260922-error-bound-transfer.md`, Theorem 1 and
  Corollary 1, gives the general feasible-growth/error-bound transfer and
  credits exact-penalty theory. It does not automatically find a repair.
- `research-20261002/new-direction/affine-repair-exploration.md`, Section
  2, checks a supplied box-preserving affine right inverse;
  `research-20261002/new-direction/nonlinear-dynamics.md`, Sections 1 and
  4, obtains `1/(1-a)` by forward repair on a stable scalar path.
  AS3 permits feedback cycles and multivariate dependency matrices, while
  requiring a verified common invariant box. The inverse-series mechanism
  is shared prior knowledge.
- `research-20261002/prior-art/tree-sensitivity-audit.md`, “Branching-tree
  sensitivity example,” discusses scaled diagonal dominance,
  walk-summability, and potentially large weight ratios. The scaling and
  inverse bounds here are therefore explicitly classical ingredients.
- `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution
  boundary,” attributes residual, LP-sensitivity, and feasible-repair
  arguments to established parametric-LP and error-bound tools. Its Hoffman,
  Robinson, Borrelli, and vector-contraction entries do not clear priority
  for the present constructions. No external source was retrieved here.

## 2. AS1: a finite certificate on constraint rows

Let `D` be a parameter set, `Y=[zlo,zhi]` a fixed nonempty compact box in
`R^d`, and `K(p) subset Y` the full nonempty relaxation whose coordinate
supports matter. Suppose there is a continuous map

```text
U_i(p,z) = min_{r in R_i} (a_ir(p)^T z + b_ir(p)),   a_ir(p)>=0,       (1)
```

where every `R_i` is finite and nonempty. Require, for every `p in D`:

1. `U(p,Y) subset Y`.
2. Every `z in K(p)` satisfies `z<=U(p,z)`.
3. Every fixed point of `U(p,.)` in `Y` belongs to `K(p)`.

The third obligation includes all lower envelope rows, side constraints,
and objective cutoffs; omitting them is unsound. It can instead be proved
just for the greatest fixed point constructed below. A simple sufficient
model is `K(p)={z in Y:L(p,z)<=z<=U(p,z)}` with `L<=U` everywhere on `Y`.
In some McCormick systems it is easier to check the fixed point directly.

For each row/branch supply rational nonnegative vectors `A_ir,S_ir` such
that, uniformly on `D x Y`,

```text
0 <= a_ir(p) <= A_ir,
|(a_ir(p)-a_ir(q))^T z + b_ir(p)-b_ir(q)|
    <= S_ir |p-q|.                                                 (2)
```

Products on the right denote row-vector products. These are data bounds,
not claims about an LP basis. For coefficients affine in `p`, one may take
`S_ir,j=max_{z in Y}|(partial_j a_ir)^T z+partial_j b_ir|`.
An affine function's extrema on a box follow by choosing each coordinate
endpoint according to its coefficient sign, without enumerating vertices.
For differentiable nonaffine data on a convex `D`, a certified derivative
bound gives (2) by integration along segments.

**AS1, candidate theorem.** If a rational matrix `H>=0`, with `d` rows and
`dim(p)` columns, satisfies

```text
H_ij >= sum_l A_ir,l H_lj + S_ir,j       for every i,r,j,              (3)
```

then the coordinate upper-support vector `h(p)` of `K(p)` satisfies

```text
|h(p)-h(q)| <= H |p-q|                      for all p,q in D.         (4)
```

No strict contraction, differentiability of the support, active-basis
cover, or nondegenerate LP basis is assumed.

*Proof.* Start `z^0(p)=zhi` for all `p`, and iterate
`z^(n+1)(p)=U(p,z^n(p))`. Self-mapping gives `z^1<=z^0`; nonnegative
branch coefficients make `U` order preserving, so the sequence decreases.
It is bounded below by `zlo` and converges componentwise to `z^+(p)`.
Continuity in `z` gives `U(p,z^+(p))=z^+(p)`.

For every `w in K(p)`, induction gives `w<=z^n(p)`: it holds at zero, and
`w<=U(p,w)<=U(p,z^n(p))`. Hence `w<=z^+(p)`. By assumption 3,
`z^+(p) in K(p)`, so it simultaneously attains all coordinate maxima and
`h(p)=z^+(p)`. This also proves attainment rather than assuming it.

The elementary inequality `|min_r alpha_r-min_r beta_r|
<=max_r |alpha_r-beta_r|`, followed by (2), gives

```text
|U_i(p,z)-U_i(q,w)|
 <= max_r [A_ir |z-w| + S_ir |p-q|].                               (5)
```

The two sequences start at the same `zhi`. If their difference is at
most `H|p-q|` at step `n`, equations (3) and (5) give the same bound at
step `n+1`. It holds at zero and thus at every step. Taking limits proves
(4). This argument also covers parameter values with multiple fixed
points: it always selects the greatest one. QED.

For lower supports, apply AS1 after changing variables `t=-z`, using an
upper map for the transformed complete relaxation. A signed change of
coordinates can likewise handle a consistently signed dependency graph.
Arbitrary negative cycles do not become monotone by assertion. For
nonnegative support objectives `c`, simultaneous attainment gives
`max c^Tz=c^Th(p)` and comparison row `c^TH`. Arbitrary mixed-sign
objectives need a separate argument.

The size of (3) is `k sum_i |R_i|` scalar inequalities in `dk` unknowns,
where `k=dim(p)`. There is no product over branch choices. A certificate
can be found by a rational LP on these inequalities, then checked by
rational products and comparisons. Feasibility of (3) is sufficient, not
necessary for a Lipschitz support map. Checking (3) does not establish
self-mapping or fixed-point feasibility; both must be certified too.

### Why retaining separate branches matters

A sufficient weighted contraction certificate for (1) is

```text
A_ir v <= q v_i       for all i,r,      v>0, 0<=q<1.                (6)
```

Equation (5) with fixed parameters proves contraction in
`||z||_v=max_i |z_i|/v_i`. Replacing all branches by their entrywise
maximum can lose this certificate. For example, consider the upper map
on `[0,3/4]^2 x [0,9/16]`

```text
U=(min(3/4,a+w), min(3/4,a+w), min((3/4)x,(3/4)y)),  0<=a<=3/4.
```

It maps that box into itself. Weights `(1,1,9/10)` and `q=9/10` satisfy
(6): the first two nonconstant branches have ratio `9/10`, and the two
third-row branches have ratio `5/6`. By contrast the single entrywise
majorant has third row `(3/4,3/4,0)` and first two rows `(0,0,1)`;
its spectral radius is `sqrt(3/2)>1`. This is a strict certificate
separation, not a new general contraction principle. The branch proof
avoids pretending both mutually exclusive derivatives occur together.

## 3. AS2: changing McCormick coefficients and an invariant domain

Let `a=7/64`, `r=1/8`, and consider original variables `x,y>=0` with

```text
x <= a+xy,       y <= a+xy.
```

The objective may be the constant zero with cutoff zero. On the box
`B(u,v)=[0,u] x [0,v]`, use the lifted LP

```text
0<=x<=u, 0<=y<=v,
w>=0,  w>=v*x+u*y-u*v,  w<=v*x,  w<=u*y,
x<=a+w, y<=a+w.                                                    (7)
```

These are all four ordinary McCormick rows for `w=xy`. Their coefficient
ratios change with `(u,v)`; this is not a frozen relaxation or a fixed
matrix obtained by positive row scaling. Set

```text
D=[1/8,1/4]^2,       Xbar=7/48,       Wbar=7/192,
Y=[0,Xbar]^2 x [0,Wbar],
U(u,v;x,y,w)=(a+w, a+w, min(v*x,u*y)).                              (8)
```

Every feasible point of (7) belongs to `Y`: since
`x<=a+w<=a+v*x`, `x<=a/(1-v)<=7/48`; similarly `y<=7/48`, and
`w<=v*x<=7/192`. Also `z<=U(p,z)`. The map in (8) maps `Y` into
itself because `a+Wbar=Xbar` and `u,v<=1/4`.

Its fixed point has `x=y=d`, `w=t*d`, where `t=min(u,v)`, so

```text
d=a/(1-t),       w=a*t/(1-t).                                     (9)
```

Because `t in [1/8,1/4]` and `t(1-t)` is increasing there,
`a=(1/8)(7/8)<=t(1-t)`, giving `d<=t<=u,v`. The McCormick lower rows
hold at this fixed point. More generally, whenever `0<=x<=u,0<=y<=v`,
`v*x+u*y-u*v<=min(v*x,u*y)`, since subtracting either upper plane
leaves respectively `u(y-v)<=0` or `v(x-u)<=0`.
Thus the fixed point is feasible for (7). AS1 now proves that it attains
all three coordinate maxima. The origin attains all minima.

For the two third-row branches, take

```text
A_31=(1/4,0,0),  S_31=(0,Xbar),
A_32=(0,1/4,0),  S_32=(Xbar,0).
```

The other two rows have `A=(0,0,1)` and `S=0`. The matrix with every
entry `7/36` satisfies (3): the largest third-row expression is
`(1/4)(7/36)+7/48=7/36`. Selecting the first two support rows yields

```text
M = [[7/36,7/36],[7/36,7/36]],      M*(1,1)^T=(7/18)*(1,1)^T.      (10)
```

The exact projected Jacobi map is `F(u,v)=(d,d)` from (9). The active
upper McCormick row switches at `u=v`, so this is a uniform certificate
across a real switching surface, including the tie. No LP basis was
identified or enumerated to obtain (10). Formula (9) independently gives
a sharper maximum-norm constant `7/36`; (10) deliberately records the
general row-certificate output.

The domain is invariant: `r<=d<=t<=u,v<=1/4`. The corner `(r,r)` is
original feasible because `r=a+r^2`; together with the origin it protects
the box `[0,r]^2`. Lower endpoints stay zero and have zero comparison
rows. Thus (10) really supplies the missing uniform-matrix premise of the
existing residual-tail theorem on a domain containing every later round.
It is not just a derivative at today's basis.

This establishes a concrete broadening of the verified construction, not
a new generic theorem that all McCormick LPs admit cheap sensitivity
constants. The model's cooperative upper-map structure is essential.

## 4. AS3: automatic repair on cyclic graph systems

Let `X` and `Y=[c-r,c+r]` be fixed compact boxes, with every `r_i>0`,
and let `Phi:X x Y -> R^m` be continuously differentiable on a neighborhood.
The original feasible set in the variables under discussion is exactly

```text
S={(x,y): x in X, y in Y, y=Phi(x,y)}.                              (11)
```

Additional original constraints need their own preservation proof. Supply
rational `G>=0`, `v>0`, `q<1`, and `a0>=0` with

```text
|partial Phi_i/partial y_j| <= G_ij          on X x Y,
|Phi(x,c)-c| <= a0                         on X,
a0+G*r <= r,       G*v <= q*v.                                   (12)
```

These are finite checks when the derivative and center-value bounds come
from interval evaluation of explicit fixed-degree polynomials. The first
two bounds remain obligations, not sampled tests. Sharper direct bounds
`Phi(X,Y) subset Y` can replace the middle self-mapping test.

**AS3, candidate theorem.** For every `x in X` there is a unique
`y*(x) in Y` with `y*=Phi(x,y*)`. Every `(x,y) in X x Y` has repair
`R(x,y)=(x,y*(x))` and

```text
|y-y*(x)| <= (I-G)^(-1) |y-Phi(x,y)|.                              (13)
```

In particular, if all points of a rebuilt relaxation on `B subset X x Y`
satisfy `|y-Phi(x,y)|<=b*w(B)^2`, any rational `k>=0` satisfying

```text
b+G*k<=k                                                         (14)
```

certifies `|y-y*(x)|<=k*w(B)^2` for every such point. Computing the
exact inverse in (13) is unnecessary to check (14).

*Proof.* Integrating derivatives on line segments in `Y` gives
`|Phi(x,y)-Phi(x,z)|<=G|y-z|`. The center estimate in (12) implies
`|Phi(x,y)-c|<=a0+Gr<=r`, so the map preserves `Y`. In the complete
weighted maximum norm with weights `v`, it contracts by at most `q<1`.
To see existence explicitly, consecutive iterates differ in that norm
by at most `q^n` times the first difference; the geometric tail makes
them Cauchy. Their limit lies in `Y` and solves the equation by continuity.
Two fixed points would have distance at most `q` times their distance,
so they coincide.

Write `e=|y-y*|`, `s=|y-Phi(x,y)|`. The triangle inequality gives
`e<=s+Ge`. Iterating yields `e<=sum_(j<N) G^j s+G^N e`.
Equation (12) makes `G^N e` tend to zero and the nonnegative series
`sum G^j=(I-G)^(-1)` converge. This proves (13). For (14), iterate
`b+Gk<=k` to get `sum_(j<N)G^j b<=k-G^Nk<=k`; take limits and
multiply by `w(B)^2`. QED.

The repair is within the original fixed outer domain, although it can
leave the current box `B`. This is allowed by the prior feasible-repair
OBBT theorem, provided all objective and growth bounds cover that outer
domain. The theorem does not assert a box-preserving repair on every `B`.

### Extracting the residual constants from rebuilt McCormick rows

Suppose each `Phi_i` is an affine function plus a sum of degree-two
monomials in components of `(x,y)`, with coefficients `alpha_it`.
Replace each monomial by a lifted variable with its full McCormick
envelope on `B`, and impose the equations for `y` using those lifts.
Then

```text
|y_i-Phi_i(x,y)|
 <= (1/4) sum_t |alpha_it| width(B_jt) width(B_kt)
 <= b_i w(B)^2,       b_i=(1/4) sum_t |alpha_it|.                   (15)
```

For completeness, normalize a bilinear box to `[0,1]^2`. Its lower and
upper planes become `max(0,s+t-1)` and `min(s,t)`. The gap from the true
product `st` to either envelope is at most `1/4`: below, use `st<=1/4`
when `s+t<=1`, and `(1-s)(1-t)<=1/4` otherwise; above, assuming `s<=t`,
use `s(1-t)<=t(1-t)<=1/4`. Scaling gives the product of widths divided
by four. For a square, the secant error is
`(x-l)(u-x)<=width^2/4`; the larger endpoint tangent misses by
`min((x-l)^2,(u-x)^2)<=width^2/4`. The convex-square epigraph is
stronger and satisfies the same bound. The triangle inequality proves
(15). For a zero-width factor, its McCormick envelope is exact and the
same zero error bound holds directly. Repeated factors or separate
aliases do not change this reasoning.

Thus derivative bounds, box invariance, a scaling vector, and a rational
linear supersolution certify repair for **all** rebuilt boxes in the
outer domain. Neither the relaxation optimizer nor its active rows
appear. Higher-degree factorable graphs can be handled by treating their
factor states explicitly and accounting for each local error; (15) does
not justify a width-squared claim for an arbitrary unbounded expression.

If the objective model obeys `phi_B>=f-tau*w^2` and the objective's
state derivatives obey `|partial_yi f|<=L_i` on the outer box, then
`f(Rz)<=f(z)+(L^T k)w^2`. With feasible growth
`f(Rz)>=f*+mu||Rz-z*||_inf^2` and cutoff `f*+epsilon`, the prior
transfer proof gives the explicit vector-aware specialization

```text
w(T(B)) <= 2||k||_inf w^2
           +2 sqrt((epsilon+(tau+L^T k)w^2)/mu).                   (16)
```

This follows directly by bounding `||z-Rz||_inf` and then using the
triangle inequality. The square-root term and iteration conclusion are
antecedent results, not claimed as a separate new theorem.

### Optional constant preconditioner

For equations `F(x,y)=0`, a rational constant matrix `P` may be used in
`Psi(x,y)=y-P F(x,y)`. Certify
`|I-P partial_yF|<=G` and box invariance for `Psi`, then apply AS3 with
residual `|PF|<=|P||F|`. Because `I-P partial_yF` has norm below one,
`P partial_yF` is invertible, hence both square matrices `P` and
`partial_yF` are invertible. A fixed point therefore satisfies `F=0`.
The same Neumann argument proves the robust inverse bound

```text
|(partial_yF)^(-1)| <= (I-G)^(-1)|P|.
```

This is a classical preconditioned contraction construction, not a new
interval-Newton theorem. Its value here is a finite way to verify the
repair premise when the raw graph representation is poorly scaled.

## 5. AS4: a nonconvex cyclic example with fully discharged constants

Take `X=[-1/4,1/4]`, `Y=[0,1] x [0,1/8]`, and

```text
y1 = x^2+(2+x)*y2,
y2 = y1^2/16,
f(x,y)=x^2-(y1+y2)/64.                                           (17)
```

There is actual nonlinear feedback: `y1 -> y2 -> y1`. This is not the
single equality `y=x^2` or a forward scalar dynamics chain. The equations
define a nonconvex graph. For example, the graph values at opposite
nonzero `x` have positive states, while the state at `x=0` is zero, so
the graph cannot be convex.

**Invariance and repair.** On the outer box,
`0<=Phi_1<=1/16+(9/4)(1/8)=11/32<1` and
`0<=Phi_2<=1/16<1/8`. The derivative majorant is

```text
G=[[0,9/4],[1/8,0]].
```

Weights `v=(4,1)` give `Gv=(9/4,1/2)<=(9/16)v`, even though the first
unweighted row sum is `9/4>1`. AS3 gives one and only one graph state
for every `x` in the outer interval.

For any subbox, relax `s=x^2`, `t=x*y2`, `r2=y1^2` by their full
McCormick rows, or use the stronger convex-square epigraphs and secants,
and keep `y1=s+2y2+t`, `y2=r2/16`. These are convex relaxations with
changing coefficients. Formula (15) gives

```text
b=(1/2,1/64),
k=(137/184,5/46),       b+Gk=k,
K=||k||_inf=137/184,    k1+k2=157/184.                            (18)
```

The objective is already convex, so use `phi_B=f` and `tau=0`.
The repair changes only states, with `L=(1/64,1/64)`; hence its objective
increase is at most `(157/11776)w^2`.

**Feasible growth.** At a graph point, write
`y2=y1^2/16`. Since `y1<=1` and `2+x<=9/4`,
`y1<=x^2+(9/64)y1`, so `y1<=(64/55)x^2`.
Thus `y1<=(16/55)|x|<=|x|` and `y2<=y1/16<=|x|`.
Consequently `||(x,y)||_inf=|x|`, and

```text
f(x,y)>= [1-(1/64)(68/55)] x^2
        =(863/880)x^2 >= (31/32)||(x,y)||_inf^2.                  (19)
```

The origin is feasible, has value zero, and is the unique global
minimizer on the graph. Set `mu=31/32`. From (16), the coefficient
of `w` in its square-root term at zero cutoff slack is `Q`, where

```text
Q^2=4 (157/11776)/(31/32)=157/2852 < 1/16.
```

For every box `B` containing the origin inside the outer box with
`w(B)<=1/8`, equations (16)–(19) therefore give

```text
w(T_(epsilon)(B))
 <= (1/4+137/736)w(B)+2 sqrt(32 epsilon/31)
 <= (1/2)w(B)+2 sqrt(32 epsilon/31).                              (20)
```

At zero cutoff slack, nested exact Jacobi OBBT widths contract by at
most `1/2`; at positive slack, the prior scalar recurrence gives
`limsup w(B_n)<=4 sqrt(32 epsilon/31)`. These are upper bounds, not
exact rates or exact limiting widths. All repairs remain in the outer
graph domain where (19) was proved; no current-box preservation is used.

The zero-cutoff relaxation is not already reduced to the origin.
For example, on `B=[-h,h] x [0,h] x [0,h]`, `h=1/32`, set
`x=h/64`, `y1=h^2/2`, `y2=y1^2/16`, `t=x*y2`, `r2=y1^2`, and
`s=y1-2y2-t`. The exact checker verifies all envelope rows and
`x^2-(y1+y2)/64<0` using rational arithmetic. Its positive `x` gives
a retained nonzero primary coordinate, rather than only an auxiliary
artifact. This finite witness is a separate strictness check; (20)
was proved for all admitted boxes above.

The example is intended to test automatic repair certification on
coupled feedback systems. Recognizing and exploiting the graph directly
may be preferable to repeated OBBT on this small instance.

## 6. AS5: failed routes and scope boundaries

**Only checking currently active inverse matrices.** Even the varying
LP `K(p)={0<=x<=1:p*x<=p^2}`, `p in [0,1]`, has support `p` for
`p>0` and support `1` at `p=0`. The active row is nonsingular at every
positive parameter, but its inverse is `1/p` and the support is
discontinuous at zero. In a convex nonlinear example,
`{y:0<=y<=1,y^2<=p}` has support `sqrt(p)`. Each positive parameter has
a nonsingular active derivative `2sqrt(p)`, yet the support is not
Lipschitz at zero: `sqrt(p)/p` is unbounded. Pointwise nonsingularity
alone therefore does not establish uniform sensitivity. An additional
uniform sensitivity argument is needed; conditioning bounds or a suitable
domain restriction can provide one. These are sufficient proof routes,
not necessary conditions for Lipschitz supports in all formulations.
These elementary diagnostics are not claimed as new sensitivity results.

**Uniform Slater anchors as a general answer.** A uniform strictly
feasible anchor can bound dual multipliers and support sensitivity, but
McCormick graph equalities, zero-width factors, or exact constraints can
have no strict ambient interior. AS3 admits equality-only systems. AS1
requires no strict interior, and its proof includes ties at the boundary
of `D`. A Slater construction remains useful on suitable models, but
does not solve the requested broad automatic-constant problem by itself.

**Graph repair plus arbitrary side constraints.** Adding `y<=0` to
`y=x^2` makes the true feasible set the singleton origin. At `(x,0)`,
the graph residual is `x^2` while distance to that singleton is `|x|`.
No uniform linear repair bound can hold near zero. More concretely,
endpoint-tangent square McCormick rows on `[-h,h]` admit
`(x,y)=(h/2,0)` together with the side constraint, since the two tangent
values are `0` and `-2h^2` and the secant is `h^2`.
Graph repair changes `y` to `h^2/4`, violating the side constraint.
Thus the entire original feasible set must match (11), or additional
constraints must be preserved by a separate proof. This does not
contradict the stronger convex-square epigraph, which would exclude
that particular relaxed point.

**Cancelling signs without controlling them.** A small signed Jacobian
at one point does not bound absolute propagation on a whole box.
Interval derivative bounds can also be conservative when correlations
are lost. A failed check is `unresolved`, not evidence of instability
or of absence of a repair. Signed diagonal changes help only when their
consistency on the whole dependency graph is proved.

**Dimension-free claims from scaling alone.** Positive weights can have
large ratios, and `(I-G)^(-1)b` can be large even when a weighted norm
contracts. AS3 retains the coordinate constants `k`, including their
actual sizes. It does not infer a dimension-free infinity-norm repair
bound merely from existence of a scaling vector. The branching-tree
audit cited in Section 1 is a direct warning against that inference.

## 7. Cost premises, checks, and strongest next direction

For a supplied rational certificate, checking (3) costs
`O(k sum_ir (1+nnz(A_ir)))` rational operations and comparisons.
Checking `Gv<=qv` and `b+Gk<=k` costs `O(m+nnz(G))` rational operations;
computing a candidate `k` by a dense solve costs `O(m^3)` field
operations. Computing coefficient, derivative, and invariant-box bounds
is additional work. For explicitly expanded fixed-degree rational
polynomials, direct interval evaluation has polynomial arithmetic size;
it can overestimate and fail. For arbitrary expression circuits, neither
polynomial bit growth nor successful discovery is asserted.

All bit-cost statements concern the lengths of input numbers and the
supplied certificates. Exact additions, products, and comparisons have
their usual cost in the actual operand bit lengths. Tiny contraction
margins and large scaling ratios can make certificates poorly useful
despite easy verification. General nonnegative polynomial verification
on a box is not assumed cheap. No runtime or end-to-end OBBT saving
follows from these field-operation counts.

AS3 establishes a real feasible repair without needing to output it.
For nonlinear equations its exact coordinates may be irrational. Naively
iterating polynomials can also cause rational bit lengths to grow.
Certified finite-precision repair generation needs a separate rounding
and error analysis; no polynomial-time exact repair-output algorithm is
claimed here. Likewise, AS1 is a certificate theorem, not a claim that
unaccelerated fixed-point iteration is the fastest way to solve the LP.

Targeted command, run from the repository root:

```text
python3 research-20261026-bound-tightening/directions/automatic-sensitivity/check_exact.py
```

The companion `CHECKS.md` records its output. It checks the rational
row certificates, switching McCormick example against tiny exact vertex
enumerations, cyclic constants, envelope-error boundaries, a nonzero
zero-cutoff witness, and the side-constraint diagnostic. These are
finite arithmetic checks, not proofs of the general statements. No
project-wide checks, CI inspection, solver integration, network access,
or external literature retrieval was performed.

The strongest next direction is a recognizer that decomposes a factor
graph into strongly connected blocks, verifies invariance and derivative
majorants block by block, and emits the coordinate repair constants or
row sensitivity certificate. Acyclic parts already have classical forward
repair; only feedback blocks need robust contraction checks. The important
unresolved step is preserving additional side constraints and incumbent
cutoffs without throwing away the certificate's sharpness. A verified
recognizer and two independent proof reviews should precede solver tests;
full solver experiments would still need to charge recognition and
certificate maintenance costs and compare complete solve trajectories.
