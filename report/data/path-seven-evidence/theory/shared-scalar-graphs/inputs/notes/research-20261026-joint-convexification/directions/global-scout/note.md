# Exact rational separation for a square, a reciprocal and common-factor products

Research report, 26 October 2026. Assigned directory: `directions/global-scout`.

**Status.** The hull theorem and algorithm below have complete written proofs
and small exact-arithmetic checks. They have not received independent review.
No publication-priority claim, solver implementation or performance claim is
made. The potential contribution is the explicit rational separator for the
**combined two-anchor, arbitrary-leaf block**. Its scalar moment ingredients,
convex-order ingredients and general simultaneous-convexification principles
are established. This report is for the parent to review and compare with prior
work before accepting anything as a new result.

The main result resolves a specific gap stated in the retained
`paper-convex-order-hulls/sections/10-discussion.tex`: several prescribed
nonlinear scalar coordinates require information beyond a single-anchor hull.
For the square/reciprocal pair, that information has a particularly cheap
form. After constructing the existing least-law envelope, exact membership
and a rational affine separator require only two piecewise-quadratic scans.
The total arithmetic work is `O(n log n)` for `n` leaves. The result remains
strictly stronger than the intersection of both exact single-anchor star
hulls and the exact two-anchor scalar hull.

## 1. Survey and directions rejected

I read the root `AGENTS.md` and the current research `README.md`, `STATUS.md`,
`RESULTS.md` and `tasks.json`. I used repository files only and wrote only in
this assigned directory. I did not delegate, browse, fetch, install, run CI,
run global verification, modify prior research or implement a solver feature.

I considered five different mechanisms before selecting this one.

1. **Coupled leaves over a common scalar.** A simplex, hypersimplex or laminar
   leaf constraint invalidates independent conditional selections. This is a
   real consistency issue, but a fixed number of affine linking rows is
   already covered by `results/common-factor-fixed-linking-optimization.md`,
   including moving product bounds and exact univariate basis enumeration.
   The special fixed-total case already has an `O(n^2)` breakpoint argument.
   The current parent also has a separate scalar-matroid investigation. I did
   not repackage either as a new global-scout result.

2. **Affine conservation plus concave terms, or aggregation of nonlinear
   resource rows.** `results/row-hull-separable-concave.md`, especially
   Proposition 1 and Theorem 2, already gives the vertex-generated joint
   epigraph and its equal-width description. General direct nonlinear row
   aggregation is already proved in
   `research-20261003-convexification/theory/row-aggregation.md`, Sections 1–3.
   The recent Oct25 package goes further than a generic Jensen argument:
   `theory/aggregate-moment-hull.md` gives the aggregate square-root/reciprocal
   hull and affine separation; `theory/inverse-half-power-moment-family.md`
   extends it to inverse half-powers; `theory/curvature-ratio-global-tangents.md`
   gives sharp one-inflection tangent certificates. Their full paths are in
   Section 8. These are duplicates for the obvious aggregate-resource idea.

3. **A shared dispersion or Jensen-gap budget.** If both `g + beta*f` and
   `alpha*f - g` are convex, Jensen directly gives
   `g(m) - beta*(E f-f(m)) <= E g <= g(m)+alpha*(E f-f(m))`.
   This is valid, but the proof is established convex aggregation; for
   quadratics it is a PSD aggregation. Coordinatewise curvature bounds give
   cheap sufficient constants but can lose substantial strength. I found no
   reason to elevate this generic transfer above the existing exact scalar
   methods. This is a rejected novelty claim, not a counterexample to the
   valid inequality.

4. **Joint univariate reciprocal or power curves without leaves.** This is
   directly covered by the local He–Liu–Tawarmalani source, Section 5.1,
   pp.18–19, through projective moment hulls. The Ballerstein thesis is a close
   simultaneous-univariate predecessor, but only its metadata and earlier
   repository audit are retained. I do not claim to have inspected that
   missing thesis. A plain square/reciprocal curve hull is not the proposed
   contribution.

5. **Two nonlinear anchors on the existing many-leaf star.** Here a common
   scalar law must realize two prescribed nonlinear moments and every leaf
   selection. Separate star hulls allow a different law for each anchor;
   adding the scalar two-anchor hull still does not force one common law.
   The retained paper explicitly leaves this extra moment information open.
   The square/reciprocal pair has rational tangent-contact formulas that turn
   the missing consistency test into piecewise quadratics. This is the best
   supported direction from this scout.

The Oct22 structural-oracle material was also checked before selecting the
direction: `theory/design.md`, `priced.md`, `residual.md`,
`conditional-supports.md` and `literature.md`. Those notes address binary
elimination, conditional supports, nonnegative row pricing and dependency
reuse. They do not supply this continuous two-anchor membership test.

## 2. Exact statement

Fix real `0 < a < b` and an integer `n >= 0`. Define the compact graph hull

\[
 K=\operatorname{conv}\{(x,x^2,x^{-1},y,xy):
               a\le x\le b,\quad y\in[0,1]^n\}.
\]

Write a candidate as `(m,v,t,q,w)`, where `v` is the square coordinate and
`t` is the reciprocal coordinate. All hulls in this note are ordinary convex
hulls. Compactness makes them closed, so no additional closure is intended.
The common factor is continuous. There are no leaf-linking constraints or
additional product bounds in the generating graph.

First impose the elementary linear conditions

\[
\begin{split}
 &a\le m\le b,\qquad 0\le q_j\le1,\\
 &a q_j\le w_j\le b q_j,\\
 &a(1-q_j)\le m-w_j\le b(1-q_j),\qquad j=1,\ldots,n.
                                                        \tag{1}
\end{split}
\]

For a point satisfying (1), form the existing least call function

\[
 L(s)=\max\{0,m-s,w_j-q_js,m-w_j-(1-q_j)s:j=1,\ldots,n\}.
                                                        \tag{2}
\]

Its upward slope jumps define a probability law
`mu_* = sum_i p_i delta_(r_i)` on `[a,b]`, of mean `m`, with at most
`n+1` atoms. Set

\[
 V_*=\sum_i p_i r_i^2,\quad T_*=\sum_i p_i/r_i,\quad
 V_e=(a+b)m-ab,\quad T_e=(a+b-m)/(ab).                    \tag{3}
\]

For every `z in [a,b]`, define two convex functions on `[a,b]`:

\[
 A_z(x)=
 \begin{cases}
 (2z+a)x-z^2-2az,&x\le z,\\
 x^2-az^2/x,&x\ge z,
 \end{cases}                                             \tag{4}
\]

\[
 B_z(x)=
 \begin{cases}
 -x^2+bz^2/x,&x\le z,\\
 (-2z-b)x+z^2+2bz,&x\ge z.
 \end{cases}                                             \tag{5}
\]

The definitions agree at the join, including their first derivatives. Put

\[
 F(z)=\sum_i p_i A_z(r_i),\qquad
 G(z)=\sum_i p_i B_z(r_i).                                \tag{6}
\]

**Theorem 1 — joint hull.** A point belongs to `K` if and only if it satisfies
(1), the four separate-anchor bounds

\[
 V_*\le v\le V_e,\qquad T_*\le t\le T_e,                  \tag{7}
\]

and both families

\[
 v-az^2t\ge F(z),\qquad -v+bz^2t\ge G(z)
                       \quad\text{for every }z\in[a,b]. \tag{8}
\]

For fixed `z`, the right sides are convex functions of `(m,q,w)` on the
domain (1). Thus (8) defines convex inequalities, even though the law used
to evaluate the right sides varies with the candidate.

**Theorem 2 — explicit arithmetic guarantee.** If `a,b` and the candidate
coordinates are rational, membership in `K` can be decided exactly using
`O(n log n)` rational arithmetic operations. A rejected point has a strictly
separating rational affine inequality computable within that operation bound.
The bit complexity and output encoding are polynomial in the rational input
length. The algorithm does not require numerical optimization, algebraic root
isolation, an SDP, or enumeration of leaf endpoint patterns. For `n=0`, the
number of arithmetic operations is bounded by an absolute constant.

This is an exact separator, not a claim of a polynomial-size LP/SOC lift or
an explicit rational decomposition algorithm.

## 3. Proof of Theorem 1

### 3.1 The retained least-law result, with the premises made explicit

The following is established prior repository mathematics, not a new lemma.
It is Proposition `anchor:least-law` and Corollary `anchor:leaf-law` in
`paper-convex-order-hulls/sections/05-anchors.tex`.

Under (1), (2) is the call function of `mu_*`. A law `mu` on `[a,b]` can
simultaneously realize all leaf pairs as
`q_j = E Y_j`, `w_j = E(XY_j)`, with `0 <= Y_j <= 1`, if and only if
its mean is `m` and its call function dominates `L`. Equivalently,
`mu_* <=_cx mu`, where convex order compares the expectations of every
continuous convex function. The leaves can be selected independently as
functions of the scalar because the generating domain is a full leaf box.

For completeness, the selected mass with mean `q` has maximum first moment
`inf_s {q*s + E(X-s)_+}`. Applying the same formula to its complement gives
the two leaf lines in (2). The maximum of these lines has slopes in `[-1,0]`,
equals `m-s` for `s<=a` and zero for `s>=b`. Its slope jumps therefore give
the stated law. The original proof shows that at most one of each leaf's
two lines is needed, hence at most `n+1` atoms. Every dominating call function
permits every leaf's selected and complementary moment simultaneously.

The endpoint law

\[
 \mu_e=\frac{b-m}{b-a}\delta_a+\frac{m-a}{b-a}\delta_b
\]

dominates every law of this mean on `[a,b]`. Both `mu_*` and `mu_e` realize
all leaves.

### 3.2 Two elementary scalar convex envelopes

For fixed `z`, put `phi_A(x)=x^2-az^2/x`. The exact identity

\[
 \phi_A(x)-[(2z+a)x-z^2-2az]
             =\frac{(x-z)^2(x-a)}x\ge0                  \tag{9}
\]

shows that the line in (4) is an underestimator, touching at `a,z`.
On `[z,b]`, `phi_A''(x)=2-2az^2/x^3>=0`, since `x>=z>=a`.
The slopes match at `z`, so `A_z` is convex and below `phi_A`.
Every convex underestimator is bounded above by the chord joining the
values at `a,z` on `[a,z]`, and is bounded above by `phi_A` on `[z,b]`.
Consequently `A_z` is its exact convex envelope.

Likewise, for `phi_B(x)=-x^2+bz^2/x`,

\[
 \phi_B(x)-[(-2z-b)x+z^2+2bz]
             =\frac{(b-x)(x-z)^2}x\ge0.                 \tag{10}
\]

On `[a,z]`, `phi_B''(x)=-2+2bz^2/x^3>=0` because `x<=z<=b`.
The same chord argument shows that (5) is the exact convex envelope.
The endpoint cases `z=a` or `z=b` follow directly from these formulas;
no division by a zero chord length is needed.

### 3.3 The displayed inequalities are the exact mixed support bounds

Let `mu` realize the leaves. Convex order and (9) give

\[
 \int\phi_A\,d\mu\ge\int A_z\,d\mu
                  \ge\int A_z\,d\mu_*=F(z).             \tag{11}
\]

This bound is attained. For each atom `r_i<z` of `mu_*`, replace its unit
conditional mass by a mixture at `{a,z}` of mean `r_i`; leave atoms at or
above `z` unchanged. The replacement preserves the mean and increases
convex order, by conditional Jensen. Its resulting law therefore still
realizes all leaves. On the replaced atoms `phi_A` has exactly the chord
expectation `A_z(r_i)`; elsewhere it equals `A_z(r_i)`. This proves

\[
 \min_{\mu_*\le_{cx}\mu}\int(x^2-az^2/x)\,d\mu=F(z).     \tag{12}
\]

The measures here are supported on `[a,b]`. The corresponding construction
for (5) replaces every atom `r_i>z` by a mean-preserving mixture at `{z,b}`
and leaves smaller atoms unchanged. It proves

\[
 \min_{\mu_*\le_{cx}\mu}\int(-x^2+bz^2/x)\,d\mu=G(z).    \tag{13}
\]

These are explicit finite-support constructions; no abstract martingale
existence theorem is needed for their attainment.

### 3.4 These supports suffice for every direction in the two-anchor plane

Fix `(m,q,w)` satisfying (1). The attainable `(v,t)` pairs form a nonempty
compact convex set: it is the projection of the fixed-coordinate slice of
the compact graph hull. We show that (7)–(8) imply its lower support bound
for every functional `alpha*v+beta*t`.

If `alpha,beta>=0`, its minimum is `alpha*V_*+beta*T_*`, attained at
`mu_*`. If `alpha,beta<=0`, its minimum is
`alpha*V_e+beta*T_e`, attained at `mu_e`. These are implied by (7).

For `alpha>0,beta<0`, let `rho=-beta/alpha`.

- If `a^3 <= rho <= a*b^2`, choose `z=sqrt(rho/a)`. Equation (12),
  multiplied by `alpha`, is the exact lower support bound.
- If `0<rho<a^3`, write the functional as
  `alpha*(v-a^3*t) + (beta+alpha*a^3)*t`. The first family at `z=a`
  and `t>=T_*` yield `alpha*V_*+beta*T_*`. The function
  `alpha*x^2+beta/x` is convex on all of `[a,b]`, so this is its exact
  minimum at `mu_*`.
- If `rho>a*b^2`, write it as
  `alpha*(v-a*b^2*t) + (-beta-alpha*a*b^2)*(-t)`. The first family at
  `z=b` and `t<=T_e` yield `alpha*V_e+beta*T_e`. This is exact at
  `mu_e`: the displayed nonnegative combination is a valid lower support,
  and that law attains its constant.

For `alpha<0,beta>0`, put `c=-alpha>0` and `rho=beta/c`.

- If `b*a^2 <= rho <= b^3`, choose `z=sqrt(rho/b)` and use (13).
- If `rho>b^3`, combine `c*(-v+b^3*t)` with
  `(beta-c*b^3)*t`; the second family at `z=b` and `t>=T_*` give the
  exact minimum `alpha*V_*+beta*T_*` at `mu_*`.
- If `0<rho<b*a^2`, combine `lambda*(-v+b*a^2*t)` with
  `(c-lambda)*(-v)`, where `lambda=beta/(b*a^2)<c`. The second family
  at `z=a` and `v<=V_e` give the exact endpoint-law minimum.

Cases with a zero coefficient are included in (7). Every combination used
has nonnegative coefficients. Its claimed minimum is attained by the law
specified, so no unproved equality between envelope operations is used.
Thus every support direction of the compact attainable-pair set is enforced.
Finite-dimensional convex separation proves sufficiency. Necessity follows
from (11), its counterpart for (5), and the separate-anchor bounds.

Finally, for fixed `z`, (11) has the call-integral form in Section 5, whose
nonnegative integral weight multiplies a maximum of affine functions.
This proves the stated convexity of `F` and `G` in `(m,q,w)`.

## 4. Exact membership uses only piecewise quadratics

The law in (2) is obtained by a standard upper envelope of `2n+2` rational
lines. Sorting slopes, deleting dominated parallel lines and using a stack
takes `O(n log n)` rational operations, including degeneracies and endpoint
atoms. Every intersection and slope jump is rational.

On an interval between consecutive `r_i`, let `P_l,M_l,V_l,T_l` denote the
mass and first, square and reciprocal moments of atoms with `r_i<=z`.
Use suffixes `h` for the remaining atoms. These prefix quantities are
constant in the open interval. Expansion of (4) gives

\[
\begin{split}
 v-az^2t-F(z)
   ={}&v-aM_l-V_h+2(aP_l-M_l)z\\
      &+(P_l+aT_h-at)z^2.                               \tag{14}
\end{split}
\]

Similarly,

\[
\begin{split}
 -v+bz^2t-G(z)
   ={}&-v+V_l+bM_h+2(M_h-bP_h)z\\
      &+(bt-bT_l-P_h)z^2.                               \tag{15}
\end{split}
\]

For each closed interval, a quadratic's minimum is at an endpoint or at
`-c_1/(2*c_2)` when `c_2>0` and that stationary point is inside the interval.
All these candidates are rational. The formulas agree at the law's atoms,
so interval endpoints are evaluated once and no exceptional atom case is
lost. Prefix/suffix sums and the scan take `O(n)` rational operations after
the envelope construction. Check (1), then (7), then the two scans.

This proves exact membership at rational points, including boundary points.
It also identifies a rational `z` whenever (8) is violated. A square root
occurs in the proof that the family covers arbitrary support directions;
the actual membership or separation algorithm computes no square root.

## 5. An explicitly rational affine cut

For any continuously differentiable convex function `psi` with piecewise
continuous second derivative on `[a,b]`,

\[
 \int\psi\,d\mu_*
 =\psi(a)+\psi'(a)(m-a)+\int_a^b\psi''(s)L(s)\,ds.        \tag{16}
\]

The functions in (4)–(5) satisfy this identity. Their second derivatives
are, except at the harmless joining point,

\[
 A_z''(s)=(2-2az^2/s^3)\mathbf1_{s\ge z},\qquad
 B_z''(s)=(-2+2bz^2/s^3)\mathbf1_{s\le z}.                \tag{17}
\]

Both weights are nonnegative. There is no derivative-jump atom at `z`.

At a rejected rational candidate, freeze the partition of `[a,b]` on which
each affine line from (2) is active, clipping intervals at the rational
parameter `z`. Replace `L(s)` in (16) by that selected line on each frozen
interval. The resulting function `ell_psi(m,q,w)` is affine and rational.
At the candidate it equals the right side of (8). At every other point it
is no larger: each selected line is bounded above by that point's maximum
in (2), and the integral weight is nonnegative. Therefore

\[
 v-az^2t\ge\ell_{A_z}(m,q,w),\qquad
 -v+bz^2t\ge\ell_{B_z}(m,q,w)                             \tag{18}
\]

are globally valid cuts and the appropriate one strictly separates.
For a violated lower bound in (7), use (16) with `psi(x)=x^2` or `1/x`.
Violations of (1) or either upper bound in (7) already have linear cuts.

To make the coefficient construction explicit, on a frozen interval
`[u,v]` with selected line `U-V*s` use

\[
 \int_u^v(U-Vs)\,ds=U(v-u)-V(v^2-u^2)/2,
\]

\[
 \int_u^v(U-Vs)s^{-3}\,ds
 =U(u^{-2}-v^{-2})/2-V(u^{-1}-v^{-1}).                   \tag{19}
\]

Here `U,V` retain their original affine expressions in `(m,q,w)`; interval
endpoints and `z` are fixed rational constants. Combining (17)–(19)
constructs all coefficients explicitly.

The line intersections, prefix sums, stationary parameters and integrations
use polynomially many rational arithmetic operations with polynomially
bounded bit lengths. Unreduced common denominators can grow linearly with
the number of summed input-sized terms in their bit length; this remains
polynomial. Standard exact rational arithmetic therefore establishes the
bit and output-encoding guarantees in Theorem 2. The practical floating-point
conversion of these cuts needs separate coefficient-error compensation and
is not implemented here.

## 6. Strict separation from a strong baseline

The baseline here is stronger than separate scalar envelopes. It contains:

1. The exact hull of `(x,x^2,y,xy)`.
2. The exact hull of `(x,1/x,y,xy)`.
3. The exact scalar hull of `(x,x^2,1/x)`.

All three retain their common coordinates when intersected. They still admit
the following rational point, for one leaf:

\[
 a=1,\quad b=3,\quad m=2,\quad q=\tfrac12,\quad w=\tfrac54,
 \quad v=\tfrac{43}{10},\quad t=\tfrac{13}{23}.           \tag{20}
\]

Its least leaf-compatible law is

\[
 \mu_*=\tfrac12\delta_{3/2}+\tfrac12\delta_{5/2}.
\]

The exact single-anchor star bounds are

\[
 V_*=\tfrac{17}{4}<\tfrac{43}{10}<5=V_e,\qquad
 T_*=\tfrac8{15}<\tfrac{13}{23}<\tfrac23=T_e.
\]

Thus the point lies strictly inside both anchor intervals, and it satisfies
all four leaf McCormick bounds. The scalar two-anchor coordinates are also
feasible, witnessed by the explicit law

\[
 \mu_0=\tfrac3{13}\delta_1+\tfrac{10}{13}\delta_{23/10}:
 \quad \int x\,d\mu_0=2,\quad
 \int x^2\,d\mu_0=\tfrac{43}{10},\quad
 \int x^{-1}\,d\mu_0=\tfrac{13}{23}.
\]

But the first family at `z=23/10` gives

\[
 v-\tfrac{529}{100}t=\tfrac{131}{100}
       <\tfrac{661}{500}=F(23/10),
\]

a strict violation of `3/250`. One concrete globally valid affine cut is

\[
 v-\frac{529}{100}t\ \ge\
 \frac{28}{5}m+\frac{154}{625}w-\frac{74}{125}q
                                    -\frac{989}{100}.   \tag{21}
\]

At (20) its right side is `661/500`. For a direct check of validity,
`A_z` has a supporting line of slope `28/5` at `3/2` and a supporting
line of slope `3654/625` at `5/2`. For an original graph point, multiply
these respective affine lower bounds by `1-y` and `y`, then add. The
result is the right side of (21), while
`x^2-(529/100)/x >= A_z(x)` proves the inequality. Taking convex
combinations preserves it.

This example separates simultaneous anchor/leaf consistency from both
known single-anchor hulls and known scalar-curve convexification. Its role
is a mathematical strength comparison; no claim about a solver's default
relaxation or numerical runtime follows.

## 7. Practical scope and limits

The pattern applies when a positive continuous quantity appears through a
square, a reciprocal, and several products. A reciprocal equality can also
come from an anchor product `x*y_0=p>0`, using `t=y_0/p`. Examples worth a
later repository incidence study include a positive throughput or state
with a quadratic cost/energy term, reciprocal efficiency or residence-time
relation, and product flows. This is a structural applicability suggestion,
not evidence of benchmark prevalence.

The construction keeps the original anchor and product coordinates and adds
linear cuts. Its mathematical separation cost grows almost linearly with
the number of leaves; it requires no growing PSD block. It could therefore
offer a useful exact local alternative to a larger joint moment formulation.
No comparison with such a formulation has been timed.

The two anchors must be actual graph coordinates, or the signs of a cut must
be justified by the original inequalities. In particular, if `v` and `t`
are merely upper epigraph budgets for `x^2` and `1/x`, the negative anchor
coefficient in either family is not automatically valid. Increasing that
budget can invalidate the cut. For two upper epigraph budgets, the positive
support directions reduce to the separate lower bounds; this theorem does
not create an unearned improvement for that different set. Standard lifted
equalities from a factorable model do have the graph semantics required.

Extra leaf coupling or bounds on the original products shrink the generating
graph. The current hull remains a valid relaxation of the constrained graph,
but its intersection with the extra rows need not be the constrained hull.
If `x` itself is constrained to be an affine function of upstream box
variables, this note preserves only its mean `m`; the upstream law bound in
the retained paper is additional information and cannot be silently omitted
from an exactness claim about that enlarged block. Integer common factors
also require a different scalar-envelope analysis. Binary leaves alone do
not change `K`, because at fixed `x` all retained leaf coordinates are affine
in `y`; this observation is already established in the retained work.

There are no conjectures needed for Theorems 1–2. The unresolved claims are
publication novelty, incidence on useful models, whole-solver value,
floating-point publication, and extensions to more anchors or upstream
distribution bounds.

## 8. Exact local sources and novelty boundary

The references below are paths relative to the repository root. They were
read as immutable inputs. Existing web URLs inside them were not followed.

- `paper-convex-order-hulls/sections/02-preliminaries.tex`, call-order and
  fractional-selection lemmas: classical probability foundations.
- `paper-convex-order-hulls/sections/05-anchors.tex`,
  `anchor:leaf-law`, `anchor:least-law`, `anchor:general-hull` and
  `anchor:projective-square`: the exact single-anchor star, small least law,
  and existing square/reciprocal projective correspondence.
- `paper-convex-order-hulls/sections/08-joint.tex`, `joint:hull`: a different
  joint problem, with one anchor and a box-generated scalar law bound.
- `paper-convex-order-hulls/sections/10-discussion.tex`, final paragraph:
  several prescribed nonlinear scalar coordinates need extra information.
- `notes/common-factor-anchor-novelty.md`, sections “A known theorem already
  gives SOCP representability,” “Exact projective equivalence to a
  square-anchor star,” and “Why polynomial linear optimization is already
  simple”: strong limits on broad tractability or representation novelty.
- `notes/common-factor-literature-audit.md`: convex-order lattices and lift
  zonoids are classical; generic simultaneous convexification is prior art.
- `literature/papers/tawarmalani2010-inclusion-certificates-and-simultaneous-convexification/fulltext.md`,
  pp.1, 14–16, especially Examples 3.7–3.8 and the shared-inclusion-certificate
  discussion: separate envelopes can miss fractional/bilinear joint cuts.
  The source extraction loses some formulas; I relied only on the readable
  text for this comparison.
- `literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md`,
  Section 5.1, pp.18–19: powers and inverse functions are related to moment
  hulls; **the scalar two-anchor hull is established**. Section 6.3,
  pp.27–29: joint reciprocal hulls are combined with leaf products using
  McCormick relaxations. That is adjacent to, and does not on its face give,
  the exact two-anchor arbitrary-leaf separator proved here. Equivalence to
  a stronger construction elsewhere in that paper is not ruled out.
- `literature/papers/ballerstein2013-convex-relaxations-for-mixed-integer/paper.md`
  is metadata only and says `fulltext: none`. The earlier
  `notes/shared-variable-terms-literature.md` describes thesis Chapter 5 as
  very close simultaneous-univariate prior work. This missing primary
  comparison remains a novelty limitation; no page-level thesis claim is
  asserted from metadata.
- `literature/papers/oh2026-convexification-of-a-class-of/fulltext.md`,
  p.70, MS42, Oh–Wiecek–Yang abstract: common-variable bilinear inequality
  hulls and separation are announced, without detailed model or proofs.
  This is an unresolved overlap risk, not a full matching theorem.
- `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and its
  total-flow specialization: a duplicate for generic few-row leaf coupling.
- `results/row-hull-separable-concave.md`, Proposition 1 and Theorem 2:
  a duplicate for the basic concave-row approach.
- `research-20261003-convexification/theory/row-aggregation.md`, Sections 1–3:
  generic joint support and direct-row cuts are established.
- `research-20261022-structural-oracles/theory/{design,priced,residual,conditional-supports,literature}.md`:
  binary conditional-oracle scope and established elimination/pricing tools.
- `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/aggregate-moment-hull.md`:
  R41's aggregate hull, exact affine certificates and the explicit warning
  that aggregate hulls do not preserve individual coordinates or slice
  exactness.
- `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/inverse-half-power-moment-family.md`:
  R42, including the half-power moment family and existing rational affine
  certificates. The scalar marginal is not new in this report.
- `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/curvature-ratio-global-tangents.md`:
  R44, an established one-inflection-envelope/aggregation mechanism. The
  contact identities here specialize that sort of scalar geometry; the
  candidate additional statement is exact arbitrary-leaf membership by the
  rational quadratic scan.
- `solver_improvements/oct25/minlp-value-addendum47-20261023/research/correlation-graph-theory/LITERATURE_POSITIONING_20261023.md`:
  precomputation, count DP and parametric point location are established.

An unsuccessful local text search does not establish novelty. The appropriate
claim at present is: **a proved candidate explicit exact rational separator
for a two-anchor common-factor star, extending the retained one-anchor
formula, with strict separation from a specified strong intersection
baseline; historical novelty and independent proof review remain open.**

## 9. Targeted verification and handoff

The only executable verification command was:

```text
python3 research-20261026-joint-convexification/directions/global-scout/check.py
```

It was run twice, first for the initial checks and then after adding the two
strict interior-stationary regressions; both runs passed. The second run wrote
the retained `check-results.json`. It uses Python's
standard library and exact `fractions.Fraction` arithmetic throughout. The
checks cover:

- 441 rational `(x,z)` pairs for both factorizations and scalar envelope
  underestimation.
- 80 feasible rational mixtures, with 0–4 leaves, accepted by both complete
  piecewise-quadratic scans. Endpoint and deterministic mixtures occur.
- 640 independent comparisons of the atom-sum and frozen-call-integral
  formulas.
- 640 explicit mean-preserving spread constructions attaining the claimed
  mixed support minimum, with call dominance checked at every combined knot.
- The exact strong-baseline witness (20), its `3/250` violation and explicit
  cut (21). The cut was also checked on 451 rational graph points.
- Two rejected scalar candidates that pass the relevant family's inequalities
  at every atom and endpoint but fail strictly at an interior stationary
  parameter. For `a=1,b=3,m=2`, the first has `v=22/5,t=3/5` and first-family
  minimum `-1/10` at `z=5/2`; the second has `v=239/50,t=3/5` and second-family
  minimum `-3/100` at `z=5/4`. These guard against the incorrect shortcut of
  testing only the least law's atoms.
- Every scanned quadratic minimum was compared with a 41-point exact
  rational parameter grid. These finite checks corroborate the derivation;
  the proof that only endpoints and stationary points are needed is analytic.

The checker deliberately constructs the small line envelope by all pairwise
intersections for independence and simplicity. It **does not measure or
implement the theorem's `O(n log n)` envelope routine**. No solver, conic
package, benchmark, global test or CI check was run. Source reconnaissance
used read-only `rg`, `find`, `sed` and `cat` calls on the paths recorded above;
all new artifacts are this note, the standalone checker and its JSON result.

Recommended parent action: assign an adversarial proof review of the support
completeness and exact rational separation claims, and an independent local
prior-work comparison focused on He–Liu–Tawarmalani, the retained multi-anchor
boundary and any two-anchor moment-star formulations. The particularly
valuable distinction to preserve is the strict witness against **both**
single-anchor star hulls **plus** the full scalar pair hull. Do not describe
the plain scalar curve, one-inflection convexification, or convex-order join
as new.
