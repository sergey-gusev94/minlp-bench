**Second complete review: PASS for Theorems 1–2, the simultaneous hull, the
exact rational separator, and the strong-baseline gap.** I found no blocking
mathematical error. The uniform operation bound is
`O((n+1) log(n+2))` rational arithmetic/comparison operations; bit complexity
is polynomial, with a different bound. Publication novelty and useful model
incidence remain uncertain. No solver performance conclusion follows.

The reviewed author file is
`research-20261026-joint-convexification/directions/global-scout/note.md`,
SHA-256
`40521f565cb0c34d54f8c7413e8be6a614d3712346c10a9d21cd333f584e43d4`.
Its current hash also matches reviewer 1's frozen source. I read all 657
author lines and the retained leaf-law proofs before reading
`reviews/two-anchors-r1/review.md`. The independently recorded assessment is
`independent-first-read.md` in this directory. I then checked reviewer 1's
arguments and qualifications. This report is a second full proof review,
not an endorsement based on the first verdict. All author line numbers below
refer to this hash.

**Precise result accepted.** Fix real `0<a<b` and integer `n>=0`. For

\[
 K=\operatorname{conv}\{(x,x^2,x^{-1},y,xy):
                 x\in[a,b],\quad y\in[0,1]^n\},
\]

write a candidate as `(m,v,t,q,w)`. Impose

\[
 a\le m\le b,\quad 0\le q_j\le1,\quad
 aq_j\le w_j\le bq_j,\quad
 a(1-q_j)\le m-w_j\le b(1-q_j).                 \tag{R1}
\]

Let

\[
 L(s)=\max\{0,m-s,w_j-q_js,m-w_j-(1-q_j)s:j=1,\ldots,n\},
\]

and let `mu_*=sum_i p_i delta_(r_i)` be its slope-jump law. Put

\[
 V_*=\sum_i p_i r_i^2,\quad T_*=\sum_i p_i/r_i,\qquad
 V_e=(a+b)m-ab,\quad T_e=(a+b-m)/(ab).
\]

For `z in [a,b]`, define

\[
 A_z(x)=\begin{cases}
 (2z+a)x-z^2-2az,&x\le z,\\
 x^2-az^2/x,&x\ge z,
 \end{cases}\qquad
 B_z(x)=\begin{cases}
 -x^2+bz^2/x,&x\le z,\\
 (-2z-b)x+z^2+2bz,&x\ge z.
 \end{cases}
\]

Set `F(z)=int A_z dmu_*` and `G(z)=int B_z dmu_*`. Then membership in `K`
is equivalent to (R1),

\[
 V_*\le v\le V_e,\qquad T_*\le t\le T_e,                 \tag{R2}
\]

and

\[
 v-az^2t\ge F(z),\qquad -v+bz^2t\ge G(z)
                    \quad\hbox{for all }z\in[a,b].     \tag{R3}
\]

For fixed `z`, `F(z)` and `G(z)` are convex in `(m,q,w)` on (R1).
For rational endpoints and candidate coordinates, exact membership and a
strictly separating rational affine inequality on rejection have the uniform
operation bound above and polynomial bit work/output length. These are
ordinary convex hulls, and no explicit decomposition algorithm or small conic
formulation is asserted. This is exactly the scope of author lines 88–183.

**Least-law premise and common leaf realization.** The actual prior proofs
are `paper-convex-order-hulls/sections/02-preliminaries.tex:86` and `:142`,
and `sections/05-anchors.tex:55` and `:74`. They prove that the scalar laws
compatible with every fixed leaf pair are precisely

\[
 \mathcal M=\{\mu\in\mathcal P([a,b]):\mu_*\preceq_{cx}\mu\}.
                                                               \tag{R4}
\]

Convex order includes the mean constraint. To check both directions directly,
for fixed `q` the maximum selected first moment under a law `mu` is
`inf_s(q*s+C_mu(s))`. Upper-tail selection attains it, including a fractional
selection of an atom. Complementing the selection gives the minimum. Mixing
the two selection functions attains every intermediate first moment. Thus
the two leaf-line inequalities are necessary and sufficient for each leaf.
The functions `Y_j=theta_j(X)` can all be used on the same scalar law because
every vector in the leaf box is allowed. No probabilistic independence of
the leaves is required.

Under (R1), `L` is convex with slopes in `[-1,0]`, equals `m-s` to the left
of `a`, and equals zero to the right of `b`. Its upward slope jumps therefore
give a probability law on `[a,b]` of mean `m`. The `n+1` atom bound also
passes. If `w_j>=m*q_j`, its complementary line is dominated by
`max(0,m-s)` on both sides of `m`; if `w_j<=m*q_j`, its selected line is
dominated instead. Hence at most `n+2` affine pieces and `n+1` jumps remain.
The endpoint law
`mu_e=((b-m)/(b-a))*delta_a+((m-a)/(b-a))*delta_b` dominates every law of
this mean by the convex secant inequality. Both `mu_*` and `mu_e` realize
all leaves. This verifies the complete premise used at author lines 187–216.

**Exact mixed supports.** Write `phi_A=x^2-az^2/x` and
`phi_B=-x^2+bz^2/x`. Multiplying out gives

\[
 \phi_A(x)-[(2z+a)x-z^2-2az]=(x-z)^2(x-a)/x,
\]

\[
 \phi_B(x)-[(-2z-b)x+z^2+2bz]=(b-x)(x-z)^2/x.
\]

Both remainders are nonnegative. The curved branch of `A_z` has second
derivative `2-2az^2/x^3>=0` for `x>=z`; that of `B_z` has second derivative
`-2+2bz^2/x^3>=0` for `x<=z`. Values and first derivatives match at the
join. A convex minorant is bounded by the contact chord on the affine branch
and by the original function elsewhere. Thus these are their exact scalar
convex envelopes, including `z=a,b` (author lines 218–244).

For `mu in M`, convex order gives
`int phi_A dmu >= int A_z dmu >= int A_z dmu_*`. This lower support is
attained, rather than merely bounded: replace each atom `r<z` by masses
`(z-r)/(z-a)` at `a` and `(r-a)/(z-a)` at `z`, preserving its conditional
mean. Leave other atoms fixed. The resulting mean-preserving spread
dominates `mu_*`, so it still realizes every leaf. Its objective expectation
is exactly `F(z)` by the contact identity. The denominator is used only when
`r<z`, which ensures `z>a`.

For `phi_B`, replace each atom `r>z` by masses `(b-r)/(b-z)` at `z` and
`(r-z)/(b-z)` at `b`. This gives exactly `G(z)` and again dominates the least
law. Here `r>z` ensures `z<b`. This proves both attained support equalities
at author lines 246–275. It does not assume a general interchange rule
between a convex-order constraint and taking a scalar convex envelope.

**Full simultaneous sufficiency.** With `(m,q,w)` fixed, define

\[
 S=\{(\int x^2d\mu,\int x^{-1}d\mu):\mu\in\mathcal M\}.
\]

This set is nonempty, compact and convex. For example, (R4) is closed under
weak convergence on a compact interval because every call inequality is
closed; both moments are continuous. It is also the projection of a slice
of the compact original graph hull. Arbitrary probability barycenters and
finite convex combinations give the same set here, since that finite
dimensional hull is compact. There is no hidden closure issue.

Every lower support of `S` follows from (R2)–(R3). The useful endpoint
identities are

\[
 F(a)=V_*-a^3T_*,\quad F(b)=V_e-ab^2T_e,
 \qquad G(a)=-V_e+ba^2T_e,\quad G(b)=-V_*+b^3T_*.
\]

For `rho>0`, the exact minimum of `v-rho*t` is

\[
 \begin{cases}
 V_*-\rho T_*,&0<\rho<a^3,\\
 F(\sqrt{\rho/a}),&a^3\le\rho\le ab^2,\\
 V_e-\rho T_e,&\rho>ab^2.
 \end{cases}                                             \tag{R5}
\]

For the first case, add `(a^3-rho)*(t-T_*)>=0` to the first family at
`z=a`; `mu_*` attains the resulting bound. For the last, add
`(rho-ab^2)*(-t+T_e)>=0` to the first family at `z=b`; `mu_e` attains it.
The middle case is the explicit spread already proved.

The exact minimum of `-v+rho*t` is

\[
 \begin{cases}
 -V_e+\rho T_e,&0<\rho<ba^2,\\
 G(\sqrt{\rho/b}),&ba^2\le\rho\le b^3,\\
 -V_*+\rho T_*,&\rho>b^3.
 \end{cases}                                             \tag{R6}
\]

For the first case, combine the second family at `z=a` with `-v>=-V_e`
using weights `rho/(ba^2)` and `1-rho/(ba^2)`. For the last, add
`(rho-b^3)*(t-T_*)>=0` to the family at `z=b`. The endpoint and least laws
attain the respective constants. All combination coefficients are
nonnegative. Nonnegative coefficient pairs are minimized at `mu_*`;
nonpositive pairs at `mu_e`; zero coefficients use (R2). Positive scaling
of (R5)–(R6) covers the remaining pairs.

Consequently a candidate satisfying (R2)–(R3) satisfies every lower support
inequality of `S`. If it were outside `S`, finite dimensional strict convex
separation would contradict one of them. It therefore has one scalar law
attaining both moments, and (R4) supplies all leaves on that same law. This
proves the full sufficiency at author lines 277–318. Distinct laws attaining
distinct supports do not create a gap in this argument: they establish the
support function of the entire compact convex attainable set.

**Convexity and global rational affine cuts.** For any of the four convex
functions `A_z,B_z,x^2,1/x`,

\[
 \int\psi\,d\mu_*=\psi(a)+\psi'(a)(m-a)
                         +\int_a^b\psi''(s)L(s)\,ds.     \tag{R7}
\]

This follows by integrating the pointwise hinge representation of `psi`.
Their first derivatives are absolutely continuous, so the piecewise second
derivatives suffice. In particular,

\[
 A_z''=(2-2az^2/s^3)\mathbf1_{s\ge z},\qquad
 B_z''=(-2+2bz^2/s^3)\mathbf1_{s\le z}.
\]

There is no missing derivative-jump mass at `z`. These weights are
nonnegative; thus (R7) is affine plus a nonnegative integral of maxima of
affine functions of `(m,q,w)`. This proves convexity, even where the least
law changes its support. It verifies author lines 320–322 and 368–384.

At a rejected rational point, freeze its active source-line indices and
interval endpoints, clipping at the selected rational `z`. Keep the selected
line's coefficients as their original affine expressions in the coordinates.
Replacing `L` in (R7) by those lines yields an affine `ell_psi`. At the
candidate it equals the nonlinear right side. At every other feasible base
point it is at most that right side, because each frozen line is below the
new maximum and the weight is nonnegative. Thus the cut is globally valid
and strictly violated at the candidate. Active ties have no effect on this
argument. Both indices and interval endpoints must remain frozen.

Only the two integrals

\[
 \int_u^h(U-Vs)\,ds=U(h-u)-V(h^2-u^2)/2,
\]

\[
 \int_u^h(U-Vs)s^{-3}\,ds
       =U(u^{-2}-h^{-2})/2-V(u^{-1}-h^{-1})
\]

are required. Their rational coefficients involve no logarithms. `a>0`
ensures nonzero denominators. Violated lower bounds in (R2) use the same
construction with `psi=x^2` or `1/x`; violations of (R1) or either upper
bound already give rational linear cuts. Hence every rejection case is
covered, not just mixed-family violations. This verifies author lines
386–417 and extends the already retained frozen-call certificate mechanism
in `paper-convex-order-hulls/sections/06-separation.tex:74`–125.

**Exact rational algorithm and bit work.** Sort `2n+2` lines by slope, retain
the largest intercept among parallel lines, and build the upper envelope
by a stack. Every stack breakpoint is an intersection of two original
lines. Each line enters and leaves once. Clip to `[a,b]`, keeping exterior
slopes `-1,0` when forming endpoint atoms. This costs
`O((n+1) log(n+2))` rational operations/comparisons; it is the established
algorithm at `paper-convex-order-hulls/sections/06-separation.tex:19`.

Between consecutive locations in `{a,b,r_i}`, maintain prefix mass and
moments `P_l,M_l,V_l,T_l`, with suffixes `h`. Expanding the definitions gives
the two exact slack polynomials

\[
 v-aM_l-V_h+2(aP_l-M_l)z+(P_l+aT_h-at)z^2,
\]

\[
 -v+V_l+bM_h+2(M_h-bP_h)z+(bt-bT_l-P_h)z^2.
\]

Their values agree at atom joins. The minimum on a closed interval is at
an endpoint, or at `-c_1/(2*c_2)` if `c_2>0` and this point is inside.
When `c_2<=0`, endpoints suffice. These candidates and their slacks are
rational. Testing (R1), (R2), then all these candidates decides membership
exactly, including zero slack. Prefix updates, both scans and sparse cut
assembly add `O(n+1)` operations. Each source line uses only a constant
number of coordinates, so updating its cut contribution does not require a
dense vector operation per interval. The square roots in (R5)–(R6) prove
real support coverage; the actual oracle computes none.

For clarity, here is a sufficient bit-size proof beyond merely counting
operations. Let `N=n+1` and let `B` bound each input rational's numerator and
denominator lengths. Line coefficients, intersections, slope jumps and
individual atom moments use a fixed number of operations on input entries,
so have `O(B)` bits. An `O(N)`-term prefix or total sum has
`O(NB+log N)` bits by a product-denominator bound. Each stationary parameter
is a ratio of such sums, so it has polynomial length of the same order.
Frozen integration uses fixed-degree powers of these parameters and line
intersections, so each contribution still has `O(N(B+log(N+1)))` bits.
Summing `O(N)` contributions gives, conservatively,
`O(N^2(B+log(N+1)))` bits per cut coefficient. The `O(N)` output
coefficients therefore also have polynomial total length. Reduced rational
arithmetic or controlled common denominators preserve these bounds at every
stage. Exact comparisons, arithmetic and gcd operations on polynomial-size
integers give polynomial bit time. This validates author lines 419–424;
an arithmetic-operation bound alone would not have established that claim.

No numerical optimization, conditional higher-degree moment formulation,
algebraic root isolation or unproved rational decomposition is used in this
proof. The author checker is finite corroboration. It is not the justification
for exactness or complexity.

**Degenerate cases checked.** The following all fall within the statement:

- `n=0`: `L=max(0,m-s)` and `mu_*=delta_m`; the envelope and scans have
  constant size. This explains the uniform bound used in this review.
- `q_j=0` forces `w_j=0`, and `q_j=1` forces `w_j=m`. Lines become
  duplicates of the exterior lines; no division by `q_j` or `1-q_j` is used.
  Duplicate/complementary leaf pairs, coincident lines and multiple
  intersections are handled by tie removal and zero-length-piece removal.
- `w_j=m*q_j` makes that leaf's lines redundant. If all leaves have this
  property, the least law is deterministic, but a nonendpoint mean still
  permits other, more dispersed laws. The proof does not confuse a
  deterministic least law with a singleton hull slice.
- If `m=a` or `m=b`, the sole scalar law is the endpoint mass; (R1) forces
  `w_j=m*q_j` and (R2) fixes both anchors. No zero moment gap is divided by.
- If the least law is already `mu_e`, both anchor intervals collapse.
  Otherwise inconsistent extreme anchor pairs are still excluded: `A_a`
  and `B_b` force `(v,t)=(V_*,T_*)` if either coordinate is at its lower
  bound; `B_a` and `A_b` force `(v,t)=(V_e,T_e)` if either is at its upper
  bound.
- Atoms at `a,b` are upward jumps relative to the exterior slopes and must
  be retained. An atom exactly at `z` has the same value on both formulas.
  The contact spreads avoid division by zero at `z=a,b` by their branch
  conditions. Linear or constant slack polynomials and stationary points
  exactly at interval ends are decided by exact comparisons.

The theorem explicitly excludes `a=0` and `a=b`; neither is a missing
within-domain case. If a parent statement also permits a collapsed positive
interval `a=b=c`, its separate trivial case is
`m=c,v=c^2,t=1/c,w=c*q,0<=q<=1`, with linear rational membership and
separation. The reciprocal graph at zero is outside this model.

**Strong-baseline separation, checked independently.** The baseline is the
intersection, retaining common coordinates, of both exact single-anchor
star hulls and the full scalar `(x,x^2,1/x)` hull. At

\[
 (a,b,m,q,w,v,t)=(1,3,2,1/2,5/4,43/10,13/23),
\]

the least law is `(delta_(3/2)+delta_(5/2))/2`. Thus
`V_*=17/4<V_e=5` and `T_*=8/15<T_e=2/3`, with each proposed anchor strictly
between its bounds. All leaf inequalities are strict.

For explicit baseline representations, use `Y=0,1` respectively at the two
least-law atoms. On `mu_e=(delta_1+delta_3)/2`, use `Y=1/4,3/4`. Both
representations have `(m,q,w)=(2,1/2,5/4)`. The law
`(14/15)*mu_*+(1/15)*mu_e` attains `v=43/10`, and
`(35/46)*mu_*+(11/46)*mu_e` attains `t=13/23`. Finally,

\[
 \mu_0=(3/13)\delta_1+(10/13)\delta_{23/10}
\]

has scalar moments `(m,v,t)=(2,43/10,13/23)`. Hence all three exact
baseline factors include the point, without relying on separate scalar
envelopes as a proxy for the full scalar hull.

At `z=23/10`, `v-z^2*t=131/100` while `F(z)=661/500`, a violation of
`3/250`. The explicit cut is

\[
 v-\frac{529}{100}t\ge
 \frac{28}{5}m+\frac{154}{625}w-\frac{74}{125}q
                                      -\frac{989}{100}.  \tag{R8}
\]

Its validity has a direct graph proof: the supporting lines of `A_z` at
`3/2,5/2` are
`ell_0(x)=(28/5)x-989/100` and
`ell_1(x)=(3654/625)x-5241/500`. Thus
`(1-y)*ell_0(x)+y*ell_1(x)<=A_z(x)<=x^2-z^2/x` for every graph point.
Expansion yields (R8). This verifies all numerical identities and the global
cut at author lines 428–489, with no finite grid needed for its proof.

There is also a direct exclusion proof. The prescribed scalar moments make
the expected nonnegative remainder `(x-z)^2(x-1)/x` equal zero. Every law
with those moments is therefore supported on `{1,z}` and its mean fixes it
as `mu_0`. But such a law satisfies `w=E[XY]<=z*E[Y]=23/20<5/4`.
This independently proves the strong-baseline gap without using the hull
theorem being reviewed.

**Stronger interior witness: reviewer 1 is correct, with a direct rational
certificate.** Retain all coordinates except set `v=4301/1000`. The same cut
has violation `11/1000`. Reviewer 1 used the classical cubic moment criterion
to show that the scalar triple is now interior. It is correct, but it is
unnecessary to rely on that criterion. Define

\[
 \mu_1=(16/25)\delta_{23/16}+(9/25)\delta_3,
 \qquad \widehat\mu=(523/525)\mu_0+(2/525)\mu_1.
\]

The moments of `mu_1` are `(m,v,t)=(2,73/16,13/23)`, and those of
`muhat` are exactly `(2,4301/1000,13/23)`. All four masses in `muhat`
are positive and its locations `1,23/16,23/10,3` are distinct. The four
vectors `(1,x,x^2,1/x)` at these locations are linearly independent:
multiplying each row by its positive `x` and permuting columns gives a
Vandermonde matrix with columns `1,x,x^2,x^3`. Consequently the scalar
triple is interior to a full dimensional tetrahedron in the scalar hull.
This is a finite rational convex-combination certificate, not an appeal to
higher-degree conditional moments or a numerical matrix test.

The single-anchor star bounds remain strict; their least-law expectations
are continuous at the strictly feasible base point, directly from (R7).
Thus the perturbed point is interior to all three baseline factors, and an
open neighborhood in their intersection is excluded by (R8). For an explicit
square-star representation, the endpoint-law weight becomes `17/250`.
This refinement is proved reviewer mathematics, not an author claim or a
novelty claim.

**Prior-source overlap and the first review's unresolved caveats.** The
following distinctions survived my own source reads:

- The least law, fractional leaf selection, single-convex-anchor hull,
  projective reciprocal/square correspondence and frozen-call affine cuts
  are already in `paper-convex-order-hulls/sections/02-preliminaries.tex:86`,
  `:142`; `sections/05-anchors.tex:74`, `:151`, `:274`; and
  `sections/06-separation.tex:74`. They are ingredients, not new claims.
  The present addition is the two-moment support calculation and the
  rational parameter scan that enforces both moments with all leaf pairs.
- `paper-convex-order-hulls/sections/08-joint.tex:12`–83 retains an upstream
  box vector and one convex anchor, with a lower leaf law and upper box law.
  It is a different joint problem. `sections/10-discussion.tex:50`–53 notes
  that additional scalar coordinates require extra moment information; it
  does not literally formulate an open theorem. The author addresses that
  stated scope boundary, rather than resolving an explicitly posed general
  multi-anchor problem.
- `literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md:520`–556,
  Section 5.1, printed pp.18–19, treats simultaneous powers/fractions by
  projective moment hulls. The scalar pair is established. Several formulas
  are absent from the retained extraction; I do not treat blank formulas as
  inspected primary formulas. Section 6.3 at `:821`–825, printed pp.28–29,
  explicitly applies McCormick relaxation to products after scalar joint
  convexification. That readable construction does not assert this exact
  arbitrary-leaf common-law test. It does not exclude an equivalent stronger
  construction elsewhere in the paper.
- `literature/papers/tawarmalani2010-inclusion-certificates-and-simultaneous-convexification/fulltext.md:331`–353,
  printed pp.14–15, already explains the common-certificate requirement and
  a fractional/bilinear example where separate convexification is weaker.
  General simultaneous convexification and the existence of such gaps are
  prior theory. Its extracted formulas are also partly damaged.
- `notes/common-factor-anchor-novelty.md:24`–66 already limits conic
  representability and polynomial weak-optimization claims.
  With two anchors, leaf threshold elimination leaves objectives
  `alpha*x^2+beta/x+A*x+B`, whose stationary points solve a fixed-degree
  cubic. That observation does not give the present rational boundary test
  without root isolation. The exact rational separator is the narrower claim.
- `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/curvature-ratio-global-tangents.md:9`–33
  contains prior endpoint/tangent contact and one-inflection reasoning.
  `theory/aggregate-moment-hull.md:5`–10, `:36`–45 and `:55`–71 describe an
  aggregate-budget hull and rational affine certificates, while explicitly
  warning about individual coordinates and slicing. These inspected notes
  do not supply the present fixed-leaf-pair two-anchor hull. The scalar
  geometry and rational integration should not themselves be advertised as
  new mechanisms.
- `notes/shared-variable-terms-literature.md:46`–107 reports close
  Ballerstein pair/triple univariate work. Its primary thesis is absent:
  `literature/papers/ballerstein2013-convex-relaxations-for-mixed-integer/paper.md`
  says `fulltext: none`, `status: unread`. Its missing primary comparison
  remains unresolved. The common-variable abstract in
  `literature/papers/oh2026-convexification-of-a-class-of/fulltext.md:4249`–4257,
  printed p.70, announces hull and separation results but contains no model
  detail or proofs sufficient to prove or exclude overlap.

The original witness satisfies the entire scalar-pair hull, so every cut
depending only on those scalar coordinates must accept it. This establishes
the claimed distinction from any scalar-only separator, without needing to
infer the behavior of a particular numerical implementation. Conversely,
no comparison here proves superiority over an exact joint conditional-law
or moment formulation. Such a formulation cannot replace the written
rational-oracle proof. Reviewer 1 preserves these qualifications correctly.
Historical priority, the missing thesis and announced common-variable work
remain unresolved after this second review. An unsuccessful local search is
not evidence of novelty.

**Practical relevance and limits.** A positive continuous quantity retained
through its square, reciprocal and several factor products fits this exact
block. Products normalized from nondegenerate independent leaf intervals
fit by an affine coordinate change. The proof gives linear cuts and almost
linear arithmetic cost in the leaf count without a growing moment matrix
inside this oracle. The strict baseline gap establishes mathematical value
beyond the two known star hulls plus the scalar-pair hull.

This does not establish benchmark prevalence or speed. Actual graph anchor
semantics matter: a negative anchor coefficient is invalid for an arbitrary
upward epigraph budget. Extra leaf linking, restrictions on products, an
upstream box law, an integer common factor and further anchors need their
own exactness arguments. The current hull remains a relaxation of a more
restricted generating set, which does not make intersection exact. Floating
point publication needs coefficient-error control; rational arithmetic can
also have large constants for narrow intervals or very small positive
endpoints. The author appropriately separates these issues at lines
496–535. I did not implement any solver feature.

**Concrete corrections and improvements.** There is no required mathematical
revision for this fixed hash. Before a parent-facing final statement, I
recommend the following precise editorial changes, all nonblocking:

- At author lines 173–180, write the uniform complexity as
  `O((n+1) log(n+2))` rational arithmetic/comparison operations and retain
  the distinct polynomial bit-work claim. At lines 419–424, explicitly
  mention fixed-depth intersections, product-denominator sum bounds and
  sparse coefficient accumulation; the fuller proof above supplies them.
- If a fully interior baseline witness is useful, use `v=4301/1000`, the
  four-atom certificate above, and gap `11/1000`. The original `3/250`
  example already proves its stated strong-baseline separation.
- Describe the paper's discussion as a stated multi-anchor limitation or
  scope boundary. Its final paragraph is not a formal open-problem statement.
  Keep novelty confined to a candidate explicit arbitrary-leaf rational
  hull oracle, subject to the unresolved primary-source comparisons.
- Reviewer 1's line 166 points to author lines 647–651 for the disclaimer
  that the author checker does not implement the asymptotic envelope
  routine. The precise location is author lines 643–645. This citation
  correction has no effect on either review's verdict.

**Targeted executable verification actually run.** The sole mathematical
verification command was

```text
python3 research-20261026-joint-convexification/reviews/two-anchors-second-r1/verify_second_review.py
```

It passed with exit code 0 in approximately 0.43 seconds. Results are in
`check-results.json`. The checker was independently written after the proof
review, without importing reviewer 1's checker. It uses the standard library
and exact `fractions.Fraction` arithmetic. It checked 96 small cases with
0–5 leaves over four positive intervals, including small positive endpoints,
a narrow interval, endpoint and deterministic mixtures, zero/one means,
repeated/complementary lines, and all three signs of slack curvature.
Specific retained counts are:

- 96 stack-derived least laws with mass, mean and atom-count checks;
  385 exact comparisons with the complete line maximum at crossing/atom
  knots, and 385 source-law dominance checks.
- 1,535 comparisons of prefix-polynomial and direct atom slacks; 192
  feasible-family acceptances; 36 strict family rejections among separately
  feasible anchor pairs; both exact interior-stationary regressions.
- 650 explicit spread constructions attaining their claimed support value,
  and 2,038 call-dominance checks at all combined support knots.
- 385 rational affine certificates with exact incumbent contact and 5,005
  rational-factor checks maximizing the affine right side over the whole
  leaf box analytically at that factor value.
- Exact scalar mixture certificates and gaps for both baseline examples.

These finite checks corroborate the analytic proofs, including the global
cut proof. They do not prove an asymptotic bound or replace support
completeness. The independent checker intentionally recovers coefficients
by basis probing and checks all pairwise crossings on small instances; it
is not claimed to implement the full operation bound. The proof above
establishes sparse linear assembly.

The same command also replays the read-only author checker by compiling its
source under a non-main module name. This bypasses its author-directory
JSON writer and creates no bytecode there. The replay passed and is retained
as `author-replay.json`. The reviewed source hash was checked before and
after execution. Separate read-only `sha256sum` also confirmed that the
author file and reviewer 1's snapshot have the same required hash.

Root `AGENTS.md` was read. Source inspection used `pwd`, `cat`, `wc -l`,
`rg --files`, `rg -n`, `nl -ba ... | sed -n ...`, and `sha256sum` on the
paths identified above. One early discovery command,
`find .. -name AGENTS.md -print`, mistakenly listed filenames outside this
repository. No other-project file contents were read. I record this scope
error rather than claiming perfect compliance with the no-other-project
access instruction. Subsequent discovery and substantive reads were scoped
to this repository. All writes are in this assigned directory. No internet,
downloads, installations, subagents, commits, solver changes, global
verification or CI inspection were used.

The parent has a second independent complete mathematical pass on the same
author hash. The result can be accepted in its stated mathematical scope;
the source-overlap and practical-evidence limitations remain open.
