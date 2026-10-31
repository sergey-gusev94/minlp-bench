# Three-role anchor cuts with exact linear-time separation

Research author delivery, 26 October 2026. **Provisional: two OTHER whole-claim
reviewers must pass this delivery before any new claim is promoted.** This
is new author research, not another review of the five-role theorem. All
investigation used repository sources. Only this directory was written.

The useful proposed consequence is precise: a reviewed five-role C1 cut
reduces to a valid three-role family for any at-most-two block, and the
largest right side over all ordered triples and all tangent parameters can
be found with `O(n)` exact arithmetic/comparison/evaluation-oracle calls.
The square and shifted reciprocal have rational separators of polynomial
bit complexity. The fixed-triple continuum has one order-two PSD/SOC
representation for each of these anchors. These are sparse consequences of
classical disjunctive perspectives. External priority and solver benefit
remain unresolved.

**1. Exact model, coordinates, and closure.** Fix an integer `n>=3` and

\[
 P_n=\{z\in[0,1]^n:\textstyle\sum_{a=1}^n z_a\le2\}.
\]

Let `h:[0,1]->R` be convex and C1, with finite one-sided endpoint derivatives
consistent with the interior derivative. At coincident tangent points use
the same derivative. Strict convexity and a second derivative are not
assumed. Independently chosen supporting subgradients are outside this
statement; see the existing [scope correction](../scalar-matroid/REVIEW-CORRECTIONS.md).

The graph hull and lower-anchor epigraph hull in retained coordinates are

\[
\begin{split}
 G_h&=\operatorname{conv}\{(s,h(s),z,sz):s\in[0,1],\ z\in P_n\},\\
 E_h&=\operatorname{conv}\{(s,a,z,sz):s\in[0,1],\ z\in P_n,
                                                \ a\ge h(s)\}.
\end{split}                                                    \tag{1}
\]

Write a hull point `(m,t,q,v)` as `m=E S`, `q=E Z`, `v=E(SZ)`;
in `G_h`, `t=E h(S)`, and in `E_h`, `t>=E h(S)`. No scalar law is
prescribed and no extra original vector generating `s` is retained. All
cuts remain valid under additional restrictions on the original set.

The vertices of `P_n` are precisely the binary vectors with at most two
ones. To prove this, a point with two fractional coordinates admits
opposite small perturbations if the sum is tight, and also if it is slack.
With exactly one fractional coordinate and a slack sum, perturb that
coordinate. With a tight sum, exactly one fractional coordinate contradicts
the integral total two. Thus a nonbinary point is not a vertex. Conversely,
a binary point is a box vertex and remains a vertex in this intersection.
The elementary finite-polytope decomposition theorem now decomposes each
`z` into these vertices at a fixed `s`, preserving every coordinate in
(1). Binary and fractional leaves therefore give the same hulls.

The generating graph for `G_h` is compact, so its ordinary finite-dimensional
convex hull is compact. Also `E_h=G_h+R_+ e_t`: distribute any anchor slack
over the atoms of a finite graph mixture, and conversely subtract each
atom's slack. This sum is closed because the first summand is compact.
Both are ordinary hulls; taking an extra closure changes neither. Arbitrary
probability laws with finite anchor expectation give the same retained
sets, since their barycenters belong to the compact graph hull, followed
by the nonnegative anchor slack. Finite mixtures suffice.

**2. The family and two complete validity proofs.** Put

\[
\begin{split}
 p_0&=h'(0),\qquad p_1=h'(1),\qquad \alpha=h(1)-p_1,\\
 p_r&=h'(r),\qquad c(r)=h(r)-r p_r,\\
 R_a&=(h(0)-\alpha)q_a+(p_0-p_1)v_a,\qquad H_a=q_a-v_a.
\end{split}                                                     \tag{2}
\]

For distinct ordered indices `(i,j,k)` define affine expressions

\[
\begin{split}
 A_{jk}&=-1+m+q_j+H_k,\\
 D_{ijk}&=R_i+\alpha(2-m-q_j-H_k)+p_1(m-v_j).
\end{split}                                                     \tag{3}
\]

**Theorem 1 (three-role family).** Every point of `E_h`, hence of `G_h`,
satisfies

\[
 \boxed{\quad t\ge D_{ijk}+A_{jk}c(r)+v_jp_r
              \quad\text{for every }r\in[0,1],\ i,j,k\text{ distinct}.\quad}
                                                               \tag{4}
\]

The actual premise needed for a chosen triple is only
`0<=z_i,z_j,z_k<=1` and `z_i+z_j+z_k<=2` pointwise. The global `P_n`
is a sufficient source of all these premises. Expected cardinality bounds
alone do not imply them. No total-two equality is used in (3) or (4).

*Proof by legal dummy completion and the old row.* For the three selected
coordinates let `d=2-z_i-z_j-z_k`. Then `0<=d<=2`, so take

\[
 z_2^*=\min(1,d),\qquad z_3^*=\max(0,d-1).
\]

The artificial five roles `(z_i,z_2^*,z_3^*,z_j,z_k)` lie in `[0,1]^5`
and have total two. Their products are the true products with `s`. For
binary triples these fillers can be chosen binary too. They are artificial
variables completing this triple, not other leaves of the original block.

Here is the reviewed C1 five-role row, stated explicitly. Set
`eta=alpha-c(r)` and `d_r=p1-eta`. In five-role coordinates `(Q,V)` it is

\[
 t\ge c(r)+d_r m+(h(0)-c(r))Q_1+\eta(Q_2+Q_3)
       +(p_0-p_1)V_1+(p_r-p_1)V_4+\eta V_5.                 \tag{5}
\]

Its filler roles occur only as `Q2+Q3`. Substituting
`Q2+Q3=2-q_i-q_j-q_k`, `Q1=q_i`, `Q4=q_j`, `Q5=q_k`,
`V1=v_i`, `V4=v_j`, `V5=v_k` and collecting coefficients yields
exactly (3)–(4). For example, the coefficient of `c(r)` becomes
`-1+m+q_j+q_k-v_k=A_jk`; the remaining expression is `D_ijk+v_j p_r`.
No filler product needs to be computed or retained. This is a valid
completion argument even when the selected triple has sum strictly below
two. It does not assert that five actual leaves inherit a total-two domain.

*Independent pointwise proof on all seven binary states.* Let

\[
 L_0(s)=h(0)+p_0s,\quad L_1(s)=\alpha+p_1s,\quad
 L_r(s)=c(r)+p_rs,\quad
 \delta=c(r)+p_r-h(1).
\]

All three lines support `h`. Thus `delta<=0`. Also monotonicity of the
derivative and the support at one give

\[
 c(r)\ge\alpha+r(p_1-p_r)\ge\alpha,\qquad \eta\le0.        \tag{6}
\]

Substitute `m=s`, `q=z`, `v=sz` into the right side of (4). The complete
table is as follows; bits are in the order `(z_i,z_j,z_k)`.

| State | Right side of (4) |
|---|---|
| `000` | `L1(s)+eta*(1-s)` |
| `100` | `L0(s)+eta*(1-s)` |
| `010` | `L1(s)+delta*s` |
| `001` | `L1(s)` |
| `110` | `L0(s)+delta*s` |
| `101` | `L0(s)` |
| `011` | `Lr(s)` |

Every extra term is nonpositive and every line is at most `h(s)`, on the
entire scalar interval. These are all vertices of the three-coordinate
packing polytope by the vertex proof in paragraph 1. Affinity in the three
leaf coordinates extends the bound to that polytope. Taking expectations,
and then allowing nonnegative anchor slack, proves (4). This proof also
reconstructs (5): states with zero or one selected real role use the
required one or two filler roles; states with two use none. All ten old
pair states occur in the table, with the two fillers interchangeable.

The arguments include `r=0,1`, graph scalar endpoints, affine `h`, and flat
derivative intervals. At `r=1`, `eta=delta=0`. If `h(s)=beta+gamma*s`,
then `R_i=0`, `c=alpha=beta`, and (4) is exactly
`t>=beta+gamma*m` at arbitrary queried coordinates. There is no artificial
strength on an affine anchor. This completes both proofs.

**3. Maximizing the tangent parameter without a second derivative.** The
next lemma concerns arbitrary real `A,b`, not only feasible moments.

**Lemma 2.** For `f(r)=A c(r)+b h'(r)` on `[0,1]`, a maximizer is

\[
 r_* = \operatorname{clip}(b/A,0,1)\quad\text{if }A>0.      \tag{7}
\]

If `A<=0`, at least one endpoint is a maximizer; compare their two values.
The maximum exists since `h,h'` are continuous. A specified maximizer need
not be unique.

*Proof.* For `x<y` put `Delta=p_y-p_x>=0`. The two supporting-line
inequalities imply

\[
 -y\,\Delta\le c(y)-c(x)\le-x\,\Delta.                    \tag{8}
\]

Indeed `p_x(y-x)<=h(y)-h(x)<=p_y(y-x)`, and subtracting
`y p_y-x p_x` gives (8). This elementary argument is valid when `Delta=0`.

If `A>0` and `u=b/A` lies in `[0,1]`, then
`f(r)=A L_r(u)<=A h(u)=f(u)` by the tangent inequality. If `b<0`, the
upper bound in (8) gives
`f(y)-f(x)<=(b-Ax)Delta<=0`; choose zero. If `b>A`, its lower bound
gives `f(y)-f(x)>=(b-Ay)Delta>=0`; choose one. The equalities `b=0,A`
are also covered, so (7) includes ratios at either endpoint.

For `A=0`, `f=b h'` is monotone (or constant), and endpoints suffice.
For `A<0`, multiplication reverses the inequalities in (8), giving

\[
 (b-Ax)\Delta\le f(y)-f(x)\le(b-Ay)\Delta.                 \tag{9}
\]

If `b>=0`, this is nonnegative, so one is a maximizer. If `b<=A`, it is
nonpositive, so zero is a maximizer. In the remaining case `A<b<0`, let
`u=b/A` lie in `(0,1)`. For `x<y<=u`, the upper bound in (9) is
nonpositive. For `u<=x<y`, its lower bound is nonnegative. Hence `f`
decreases up to `u` and increases after it; a maximum is at an endpoint.
Non-strict monotonicity is sufficient throughout. Flat portions, ties,
`A=b=0`, and affine functions cause no exception. No `h''` is used. QED.

In the interior-ratio regime the value is `A h(b/A)`, a familiar perspective
expression. Outside it, (7) and endpoint comparison are necessary: inserting
an out-of-domain ratio or dividing by zero would be incorrect.

**4. Exact separation of all role triples in linear time.** Let `T_R` be
the three indices with largest `R_a` and `T_H` the three with largest `H_a`.
Use increasing indices to break ties, or any fixed total tie rule. Both
sets have exactly three distinct indices, including when `n=3`.

**Theorem 3 (pricing all triples and the continuum).** At any real queried
`(m,t,q,v)`, a largest right side in (4) is attained by a triple with
`i in T_R`, `k in T_H`. It can be returned, with a maximizing parameter,
using `O(n)` arithmetic operations, exact comparisons, and evaluations of
`h,h'`, in the real arithmetic/evaluation-oracle model. Its value exceeding
`t` supplies a separating affine cut; otherwise the query satisfies every
member of (4). This is separation of this family, not of `E_h`.

*Proof.* Fix `r` and put `gamma=c(r)-alpha>=0` by (6). Expansion of (4)
gives its right side as

\[
 R_i+\gamma H_k+\gamma q_j+(p_r-p_1)v_j
       +\alpha(2-m)+(-1+m)c(r)+p_1m.                       \tag{10}
\]

Starting from any distinct `(i,j,k)`, choose a largest `R` among `T_R`
excluding `j,k`. At least one exists because only two indices are
excluded. Its score is at least `R_i`: if `i` is in the top three it is an
available candidate, and otherwise every top-three score is at least its
score. Replace `i` by this index without decreasing (10). Next choose a
largest `H` among `T_H` excluding this new `i` and `j`. It has score at
least the current `H_k` by the identical argument. Its coefficient
`gamma` is nonnegative, so this second replacement cannot decrease the
row either. The final triple satisfies both top-three restrictions and
still has three distinct indices. This also works for `gamma=0`, with
arbitrary tied scores and signed queried coordinates. The second
replacement does not change the already selected `i`.

Thus, for each fixed `r`, restricting to these two sets preserves the
maximum. The sets depend only on the query and `h(0),p0,p1,alpha`, not
on `r`. Maximizing also over `r` preserves equality of the restricted and
unrestricted maxima. They are maxima rather than suprema, since there
are finitely many triples and a compact parameter interval with a
continuous objective. For each restricted triple apply Lemma 2. QED.

An explicit algorithm is:

```text
Compute R_a,H_a and retain their three largest indexed scores in one pass.
For j=1,...,n:
    For i in T_R and k in T_H:
        Skip unless i,j,k are all distinct.
        Form D_ijk,A_jk,b=v_j.
        If A_jk>0 evaluate r=clip(b/A_jk,0,1).
        Otherwise evaluate both r=0 and r=1 and retain the larger value.
        Retain the best D_ijk+A_jk*c(r)+b*h'(r) and its indices and r.
Return that value and its row, or certify that it does not exceed t.
```

Keep the top-three lists by three-place insertion, with constant work per
input entry; a full sort is unnecessary. At most `9n` triples are evaluated,
and at least one legal pair remains for each `j`. The lists may overlap;
the distinctness test is mandatory. For `n=3` they are both the full set,
and all six ordered triples are included. Reading the listed `n` coordinates
already takes linear work. Two passes suffice and only constant auxiliary
storage beyond the input arrays is needed. Writing an optional dense cut
vector takes `O(n)` work; a sparse cut has only three leaf roles plus `m,t`.

**Freeze the parameter on output.** The maximizing indices and `r` depend
on the queried point. An issued linear row uses these as constants in (4).
Recomputing `r=v_j/A_jk` symbolically at future points does not describe
that linear row. The nonlinear perspective formula is useful for pricing;
the frozen tangent inequality is the affine separator.

Explicitly, with the selected `r` fixed and `gamma=c(r)-alpha`, the row is

\[
\begin{split}
 t\ge\;&2\alpha-c(r)+(c(r)-\alpha+p_1)m
       +(h(0)-\alpha)q_i+(p_0-p_1)v_i\\
       &+\gamma(q_j+q_k)+(p_r-p_1)v_j-\gamma v_k.
\end{split}                                                    \tag{10a}
\]

All coefficients in this expression are constants of the issued cut.

The oracle claim assumes exact real arithmetic, exact comparisons, and
exact access to the finite values `h(r),h'(r)` at the queried real
arguments and endpoints. It is not a polynomial-bit claim for arbitrary
representations of C1 functions. If an oracle returns only approximations,
additional certified error control would be needed for an exact separation
decision; none is supplied or assumed here.

For `h(s)=s^2` and `h(s)=1/(1+s)`, rational input gives rational scores,
ratios, values, and frozen cut coefficients, and exact rational comparisons
decide every branch. A ratio is formed only when its denominator is
strictly positive. For the reciprocal, each evaluated `1+r` is in `[1,2]`.
With maximum input numerator/denominator bit length `L`, each candidate
uses a bounded number of rational operations on a bounded number of input
coordinates, so its intermediate and output bit lengths are `O(L)`
(including indices adds `O(log n)`). Selecting maxima never adds all
candidate values together. Thus the `O(n)` operation bound yields
polynomial bit work in the listed input length. This permits exact rational
output even at ties; no algebraic root extraction is needed.

**5. The square, shifted reciprocal, and their SOC certificates.** For the
square, `p0=0`, `p1=2`, `alpha=-1`, `R_i=q_i-2v_i`, and

\[
 C=D_{ijk}=-2+3m+q_i+q_j+H_k-2v_i-2v_j.
\]

Consequently the fixed-triple family is

\[
 t\ge C+2r v_j-A r^2,\quad 0\le r\le1,\quad A=A_{jk}.     \tag{11}
\]

This is the old `C` after substituting the two dummy means, not the raw
old five-actual-coordinate `C`. At arbitrary real `A,b=v_j`, maximize this
quadratic by the clipped ratio if `A>0`, and by endpoint comparison
otherwise. No nonnegative-product assumption is needed.

For the shifted reciprocal, `p0=-1`, `p1=-1/4`, `alpha=3/4`,
`R_i=(q_i-3v_i)/4`. Set `u=1/(1+r)` in `[1/2,1]`. Direct calculation
gives `p_r=-u^2`, `c(r)=2u-u^2`, so the family is

\[
 t\ge D+2Au-(A+b)u^2,\qquad b=v_j.                        \tag{12}
\]

With `u=(1+w)/2`, `0<=w<=1`, it becomes

\[
\begin{split}
 t&\ge\widetilde C+2\widetilde b\,w-\widetilde A\,w^2,\\
 \widetilde C&=D+(3A-b)/4,\qquad
 \widetilde b=(A-b)/4,\qquad \widetilde A=(A+b)/4.
\end{split}                                                   \tag{13}
\]

Both substitutions are bijections of their closed intervals; `w=0,1`
correspond to `r=1,0`. In particular, all signs of `A+b` are allowed.
Equations (12)–(13) follow by expansion; they are not an assumption that
the reciprocal's own argument `r` is quadratic.

Here is a standalone certificate valid for either quadratic. For arbitrary
real `C,b,A,t`, put `a=t-C`. Then

\[
 t\ge C+2br-Ar^2\ (0\le r\le1)
 \quad\Longleftrightarrow\quad
 \exists\lambda\ge0:\quad
 \begin{pmatrix}a&-b-\lambda/2\\-b-\lambda/2&A+\lambda\end{pmatrix}
 \succeq0.                                                   \tag{14}
\]

*Proof of the certificate.* The identity

\[
 a-2br+Ar^2=[1,r]M_\lambda[1,r]^T+\lambda r(1-r)
\]

proves sufficiency. Conversely, interval nonnegativity implies `a>=0` and
`e=a-2b+A>=0`. If `a>=b`, choose `lambda=2(a-b)>=0`; then

\[
 M_\lambda=a\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
             +e\begin{pmatrix}0&0\\0&1\end{pmatrix}\succeq0.
\]

If `a<b`, then `b>0` and `A=e-a+2b>b>0`. The vertex `b/A` is inside
the interval. Nonnegativity there gives `aA>=b^2`, so `lambda=0` gives
a PSD matrix. These cases prove necessity, including singular matrices,
zero or negative `A,b`, affine polynomials and the zero polynomial. One
valid choice whenever the family holds is `lambda=2 max(a-b,0)`.
This is the classical degree-two interval certificate with an elementary
proof; no strict feasibility or projection closure is invoked.

For either (11) or (13), this is one order-two PSD block and one
nonnegative scalar **per fixed triple**, equivalently the SOC

\[
 \|(2b+\lambda,\ a-A-\lambda)\|_2\le a+A+\lambda,
 \qquad\lambda\ge0.                                        \tag{15}
\]

For the reciprocal insert `(C,b,A)=(Ctilde,btilde,Atilde)`. All matrix
entries are affine in the retained coordinates and `lambda`. There is no
claim that one cone enforces all triples. Statically adding every triple
would give cubic many such blocks; the linear-time separator can instead
select frozen affine rows or selected fixed-triple blocks. No solver
integration or performance experiment was performed.

**6. Strong exact baselines, explicit witness, and padding.** Use five
original leaves with

\[
 m=\tfrac12,\quad q=(\tfrac14,\tfrac14,\tfrac14,\tfrac12,\tfrac34),
 \quad v=(0,\tfrac14,\tfrac14,\tfrac1{12},\tfrac5{12}).       \tag{16}
\]

For `(i,j,k)=(1,4,5)`, (3) gives `A=1/3`, `b=v4=1/12`. Thus `r=1/4`
is a maximizing parameter, and direct substitution gives, for every
admissible `h`,

\[
 D+A c(1/4)+v_4h'(1/4)
   =\tfrac14h(0)+\tfrac13h(1/4)+\tfrac5{12}h(1).             \tag{17}
\]

This lower bound is attained by the following six graph atoms. Entries
are `(s, selected pair, probability)`:

\[
 (0,14,1/6),\ (0,15,1/12),\ (1/4,45,1/3),\
 (1,23,1/12),\ (1,25,1/6),\ (1,35,1/6).                   \tag{18}
\]

Their masses and every retained coordinate sum to (16). Thus (17) is the
exact attained minimum on this fiber, even for the at-most-two model.
In particular the square minimum is `7/16` and the reciprocal minimum is
`29/40`. This proof of sharpness uses the valid row and an explicit
attainer; it does not assume a least-law theorem on other fibers.

The candidate lower anchor values

\[
 t_{\mu,\mathrm{sq}}=7/18,\qquad
 t_{\mu,\mathrm{rec}}=57/80,\qquad
 \mu=(\delta_0+\delta_{1/3}+\delta_{2/3}+\delta_1)/4         \tag{19}
\]

pass every separately exact real weighted aggregate anchor hull, on this
same scalar law. Here is a complete justification of this strong baseline.

For a subset `B` of the five leaves, its exact pair-count bounds are
`l=max(0,|B|-3)`, `u=min(2,|B|)`. Write `Q=sum_B q`, `V=sum_B v`.
On a scalar law with call function `C(a)=E(S-a)_+`, put
`Dcall(a)=C(a)-(m-a)=E(a-S)_+`. A conditional count with range `[l,u]`
and moments `(Q,V)` exists if and only if

\[
 l\le Q\le u,\qquad
 l C(a)-u Dcall(a)\le V-aQ\le u C(a)-l Dcall(a)
                 \quad(a\in\mathbb R).                    \tag{20}
\]

Necessity follows by maximizing/minimizing `(S-a)N` pointwise. For
sufficiency when `l<u`, normalize `Y=(N-l)/(u-l)` into `[0,1]`.
For prescribed `E Y`, choosing the highest available scalar mass maximizes
`E(SY)` and choosing the lowest minimizes it, with fractional threshold
atoms allowed. The bounds are obtained by minimizing the supporting
threshold expressions; convex mixtures of these two selections realize
every intermediate product moment. These are exactly (20). Equivalently
for finite `mu`, the feasible `(E N,E SN)` form a two-dimensional
zonotope, whose vertical supports give the mean bounds and whose remaining
supports are the two threshold directions in (20). When `l=u`, (20)
forces the unique constant count. A conditional fractional count can be
randomized between the integer counts `l,u`; each count can be completed
to a binary pair. Thus this is the exact aggregate graph hull, including
its discrete count, while preserving the whole scalar law and anchor.

For (19), the call values at knots `0,1/3,2/3,1` are `1/2,1/4,1/12,0`.
The following finite table certifies all subsets of size at most two;
the other subsets are their complements. For each row let `u=|B|`, `l=0`.
The eight slacks, two at each knot, are

\[
 u/2-V,\ V;\quad u/4-V+Q/3,\ u/12+V-Q/3;\quad
 u/12-V+2Q/3,\ u/4+V-2Q/3;\quad Q-V,\ u/2+V-Q.            \tag{21}
\]

| `B` | `Q` | `V` |
|---|---:|---:|
| empty | `0` | `0` |
| `1` | `1/4` | `0` |
| `2`, `3` | `1/4` | `1/4` |
| `4` | `1/2` | `1/12` |
| `5` | `3/4` | `5/12` |
| `12`, `13` | `1/2` | `1/4` |
| `14` | `3/4` | `1/12` |
| `15` | `1` | `5/12` |
| `23` | `1/2` | `1/2` |
| `24`, `34` | `3/4` | `1/3` |
| `25`, `35` | `1` | `2/3` |
| `45` | `5/4` | `1/2` |

Substituting each row in (21) gives eight nonnegative rationals.
Complementing replaces a feasible conditional count `N` by `2-N`, with
moments `2-Q,1-V` and the correct complement range. This covers all 32
subsets. Both slacks in (20) are affine between adjacent scalar knots,
so the knot checks suffice there. On the ray `a<=0` their slopes are
`Q-u,l-Q<=0`, so their minima occur at zero. On `a>=1` their slopes
are `Q-l,u-Q>=0`, so minima occur at one. Thus no scalar threshold is
omitted. The checker also constructs an actual rational conditional count
for every subset, rather than relying only on the inequalities.

For arbitrary real weights `a_1,...,a_5`, sort them decreasingly by a
permutation `pi`. Let `B_r={pi(1),...,pi(r)}` and
`Delta_r=a_pi(r)-a_pi(r+1)>=0`. Then

\[
 a=a_{\pi(5)}\mathbf1+\sum_{r=1}^4\Delta_r\mathbf1_{B_r}.
\]

The exact largest and smallest weights of a pair are

\[
 U=2a_{\pi(5)}+\sum_r\Delta_r u_{B_r},\qquad
 L=2a_{\pi(5)}+\sum_r\Delta_r l_{B_r}.                     \tag{22}
\]

Choosing the largest or smallest two weights attains the corresponding
nested count extrema simultaneously. Sum the upper inequalities (20)
with multipliers `Delta_r`, and use the equalities
`sum q=2`, `sum v=2m` for the constant part, whose coefficient may be
negative. It follows that

\[
 a^T(v-xq)\le U C(x)-L Dcall(x).
\]

Apply the same argument to `-a` for the lower inequality. Mean bounds
follow from `q in [0,1]^5`, `sum q=2` by the same sorted decomposition.
The selection argument for (20) now gives a conditional weighted value
in `[L,U]` with the required two moments. If `L<U`, randomize between a
fixed minimizing and maximizing pair; if `L=U`, use any pair. Therefore
each weighted aggregate has an exact pair representation on `mu`.
Ties, zero weights and negative weights are covered. Each aggregate may
use its own conditional pair law; a single joint leaf law is not asserted.
The weights on `q` and `v` must be the same real vector. Multiple aggregate
directions retained jointly are a stronger, different baseline.

This proves that (4) excludes (19) after *all* individually exact weighted
aggregate anchor hulls have been intersected. The strict gaps are `7/144`
for the square and `1/80` for the reciprocal. This is a mathematical
strength comparison, not a claim that imposing every aggregate is cheap.

For the square there is an additional exact rank-one epigraph comparison.
On the saturated face use the precise r5 comparator

\[
 D_{=2}=\{(z,y,T):z\in\{0,1\}^5,\ \sum z=2,\ y\ge0,
       \ y_a(1-z_a)=0,\ (\sum y_a)^2\le4T\}.                \tag{23}
\]

Every square common-scalar graph point with two selected leaves maps into
this set by `y=sz,T=s^2`. At (16), give each following atom probability
`1/4`, with `T=7/18` in every atom:

| Pair | Nonzero flows |
|---|---|
| `24` | `y2=1` |
| `35` | `y3=1` |
| `45` | `y4=1/3,y5=2/3` |
| `15` | `y5=1` |

Every flow is supported on its selected pair and even satisfies `y<=z`.
Every flow total is one, and `4T-1=5/9>0`. The average is exactly
`(q,v,t)` from (16), (19). Thus it is in the ordinary exact `conv(D_=2)`,
including if `y<=z` is added. Attaching `m=1/2` at each atom also respects
`sum y=2m`. At the retained point,

\[
 \sum q=2,\quad\sum v=2m,\quad m^2\le t\le m,\quad
 \max(0,m+q_a-1)\le v_a\le\min(m,q_a).
\]

Consequently intersecting this exact epigraph hull with these retained
conditions and all exact aggregate anchor hulls still accepts the square
candidate. The cut rejects it. The optional `t<=m` concerns a square graph
anchor; it is not a valid global upper bound for the unbounded lower-anchor
epigraph (1). The candidate satisfies this stronger graph condition too.

For the full at-most-two domain, replace `sum z=2` in (23) by `sum z<=2`
and let an attached scalar `M in [0,1]` be free in this epigraph comparator.
All genuine graph points map into it because `(s sum z)^2<=4s^2`.
The same four atoms with `M=1/2` prove membership in its exact hull.
The total relation `sum v=2m` belongs to the saturated face, not to an
arbitrary at-most-two fiber. No global equality has been inserted silently.

The unequal selected flows in these atoms are essential: this comparator
forgets that every selected flow equals one common scalar. In the first
atom the two selected flows are one and zero. Retained McCormick rows
holding at the average do not imply they hold at every epigraph atom.
Intersecting equal-flow relations before convexification gives a different
baseline. No superiority is claimed over formulations that already retain
these relations, or over every application of general indicator theory.

For every `n>=5`, append zero `q,v` coordinates and use zero added leaves
in every displayed construction. All cuts and their strict gaps persist.
For any real weighted aggregate on `n` leaves, its two candidate moments
use only its first five weights; the corresponding five-leaf pair law
extended by zeros is legal in `P_n`. Hence all exact aggregate anchor
hulls for the larger block still accept the candidate, regardless of their
possibly larger attainable aggregate ranges. The same argument pads the
rank-one atoms. Any true representation of these retained moments has
added leaves zero almost surely by nonnegativity and has total two almost
surely because its expected total is two and its pointwise total is at
most two. Thus sharpness on this padded fiber is exactly preserved. No
strength witness for every three- or four-leaf fiber is claimed.

**7. Strong disjunctive benchmarks and local predecessors.** There are
`N=1+n+binomial(n,2)` binary states `B` with `|B|<=2`. A classical exact
epigraph hull for (1) uses a mass `pi_B` and first moment `u_B` per state:

\[
\begin{gathered}
 \pi_B\ge0,\quad0\le u_B\le\pi_B,\quad\sum_B\pi_B=1,\\
 m=\sum_Bu_B,\quad q=\sum_B\pi_B\mathbf1_B,\quad
 v=\sum_Bu_B\mathbf1_B,\qquad
 t\ge\sum_B\phi_h(\pi_B,u_B),                              \tag{24}\\
 \phi_h(\pi,u)=\pi h(u/\pi)\ (\pi>0),\qquad
 \phi_h(0,0)=0,\quad0\le u\le\pi.
\end{gathered}
\]

To prove exactness, group a true mixture by `B` and apply conditional
Jensen. Conversely, for each positive mass choose scalar `u_B/pi_B` on
that state and allocate the nonnegative remaining anchor slack. The
zero-mass terms force `u_B=0`, and boundedness of `h` makes their
perspective tend to zero, so (24) uses the correct closed perspective.
The masses and first moments live in a compact set and the perspective is
continuous on its stated domain; the epigraph projection is closed.

For the graph hull, introduce `r_B` between the lower perspective and
the upper secant `h(0)pi_B+(h(1)-h(0))u_B`, and impose `t=sum r_B`.
An arbitrary intermediate conditional anchor is attained by mixing the
point mass at its conditional mean with the endpoint law of the same
mean. At endpoint means this is the forced point mass. At zero mass the
two bounds force `r_B=0`. Thus the graph version is exact too. For the
square its lower perspective has `u_B^2<=pi_B r_B`, one small rotated
SOC per state. For the shifted reciprocal it is
`pi_B^2<=(pi_B+u_B)r_B`, also one small rotated SOC, with the domain
and zero-mass conventions just stated. The upper secant can be omitted
for the epigraph. In an epigraph cone representation zero-mass nonnegative
`r_B` is harmless anchor slack; the graph secant removes it.

The chosen three-coordinate projection has precisely seven binary states;
apply the same construction with those seven states for its exact local
hull. A three-role row is valid on this exact hull and hence is a selected
consequence of its classical perspective formulation. Enforcing exact
seven-state hulls for all triples is stronger than merely adding these
rows. No completeness theorem for the sparse family is supplied. A single
triple family is smaller than its seven-state lift, but its strength and
cost relative to that lift have not been measured. Likewise, there is no
strength advantage over the exact `O(n^2)`-state global hull (24).

The repository sources actually inspected, and the comparisons they
support, are listed here. Paths in the first five entries are relative to
this research workspace; other paths are repository-relative.

- [Five-role C1 theorem](../../reviews/subset-obstruction-r1/review.md),
  Sections 4–7, supplies the original family, sharp fiber, and all-weighted
  obstruction. [The square cone note](../scalar-matroid/quadratic-cut-cone.md)
  supplies its fixed-five-role specialization. The construction in this
  note reduces those roles using new artificial fillers and proves full
  triple/parameter pricing; it does not claim a new general convexity
  principle.
- [Round-four confirmed scope](../../reviews/cardinality-scope-confirmation-r4/approved-scope.md)
  and [complete report](../../reviews/cardinality-scope-confirmation-r4/review.md)
  explicitly exclude arbitrary endpoint subgradients and warn against raw
  five-subset use. [Round five](../../reviews/cardinality-rankone-final-r5/review.md),
  paragraphs 8–13, gives the precise stronger epigraph baseline and its
  limitations. The present proofs reproduce these baseline constructions;
  earlier reviews do not count as reviews of Theorems 1–3 here.
- [The current matroid-anchor note](../matroid-anchor-theory/note.md),
  equations (30)–(36), and its
  [duplicate-contribution record](../matroid-anchor-theory/REVISION-parent-r2.md)
  already contain the same sharp values, attaining law and two example
  rows modulo the compulsory total equations. Explicitly, for the old
  normalized rows `Rrev` and that note's rows `Rnote`,
  `Rrev_sq-Rnote_sq=[(sum q-2)+47*(2m-sum v)]/32` and
  `Rrev_rec-Rnote_rec=2*(sum v-2m)/100`. These are one existing
  contribution on the total-two domain. They cannot justify using either
  representative off that domain. Formula (4) is derived with actual
  dummy completion instead. The broader note's categorical/grid results
  are separate from the present claim.
- `paper-convex-order-hulls/sections/02-preliminaries.tex`, Lemma
  `prelim:selection`, already proves the threshold selection criterion.
  Its explicit uncoupled-leaf proviso explains why independently feasible
  aggregates need not have one feasible total-two leaf coupling.
- `literature/papers/ceria1999-convex-programming-for-disjunctive-convex/fulltext.md`,
  Section 2, Proposition 1 and Theorem 1, printed pp. 598–600, treats
  disjunctive perspective hulls and recession/closure. Some formulas in
  the retained text are missing; the exact bounded-domain construction
  (24) is proved above rather than inferred from an unreadable formula.
  `literature/papers/gunluk2010-perspective-reformulations-of-mixed-integer/fulltext.md`,
  Section 2.1, Lemma 1, pp. 5–6, gives the scalar quadratic perspective
  and its cone geometry. These classical mechanisms account for the
  full and local lifts and the interior-ratio regime.
- `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and
  its fixed-total specialization, already optimize common-scalar product
  sets through conditional LPs and changing affine leaf orders. Its
  general support optimization is not the present sparse-family pricing
  theorem. `research-20261008-discopt/rank-one/cardinality-extension.md`,
  “Extension to matroid independence,” already uses scalar-dependent
  greedy weights; independence and bases are carefully distinguished.
  `research-20261008-discopt/loadband-literature-followup.md`, its local
  parametric-matroid comparison, documents close established greedy and
  affine-weight precedents. Constant-size exclusion lists are an elementary
  selection device, not a new matroid algorithm.
- `literature/papers/han2025-compact-extended-formulations-for-low/fulltext.md`,
  Theorem 1 and the following discussion, retained pp. 6–8, already
  compress disjunctions using nonlinear function rank. That rank is not
  selector cardinality, and no implication in either direction follows
  from the shared word. Its indicator formulation does not automatically
  encode common selected flows. No claim of nonderivability from a suitable
  reformulation of that framework is made.

Scoped repository searches in the named scalar-matroid, matroid-anchor,
cardinality-review, and program/status files found the already assigned
three-role hypothesis in `PROGRAM.md`, the old fixed-role ratio rule, and
the existing duplicate example rows. They did not identify an earlier
proved full top-three pricing theorem in those inspected files. This is
a bounded source search, not an exhaustive repository or external priority
audit. No browsing, downloads, installations, external contents, or extra
author directions were used. Whether the same three-role pricing is
already published remains unresolved. An independently assigned prior
audit may establish closer precedents; this author delivery does not
prejudge it.

**8. Practical limits and targeted verification.** The new mathematical
deliverable removes a role-search bottleneck for this particular cheap
family and safely applies it to at-most-two blocks. The given strict gaps
survive large zero padding and stronger precise baselines. This does not
establish frequency of useful violated cuts in applications, conditioning,
speedup, facetness, full-hull completeness, or an exact hull in linear size.
No claim is made for an arbitrary weighted knapsack, higher cardinality,
or unretained common-flow relations. Any application must supply the
pointwise three-leaf packing premises, scalar interval, common products
and convex lower anchor. C1 oracle complexity and rational bit complexity
are separate as stated above.

The local checker [check.py](check.py) uses Python's exact `Fraction`
arithmetic and no solver or imported existing checker. It verifies the
seven formal states and old-row substitution as identities in six
independent symbols, whole-scalar-interval residual minima for specified
rational tangent parameters, fractional dummy completions, signed
parameter cases, fast pricing against exhaustive triple enumeration
with independent whole-interval parameter optimization, both SOC formulas,
the baseline's full real-threshold reduction and explicit conditional
subset laws, attaining atoms, rank-one atoms, and zero padding. The C1
test anchor has constant derivative intervals and derivative-slope jumps,
so it is C1 convex without a second derivative at its internal breakpoints.
Finite checks corroborate, rather than replace, the universal proofs.

The mathematical verification command is

```sh
python3 -B research-20261026-joint-convexification/directions/three-role-cuts/check.py > research-20261026-joint-convexification/directions/three-role-cuts/checks.txt
```

[checks.txt](checks.txt) records its final successful output. An initial
run exposed a sign error in the checker's generic quadratic-minimum helper;
that helper was corrected before the successful run. This was a checker
bug, not a theorem correction. The discovery/read commands used scoped
`rg`, `cat`, and `sed` on the listed repository paths. Some early combined
reads were truncated, and nonexistent shorthand roots/coordination paths
were replaced by explicit paths. No project-wide check or CI inspection
was performed, and no CI result is asserted. No children, commits or
solver integration were used.

The successful run includes 7 formal pattern/substitution identities,
140 whole-scalar-interval residual checks, 54 fractional completions,
196 signed `(A,b)` parameter comparisons, 340 full role/continuum pricing
comparisons (including `n=3` and tied scores), 729 signed polynomial/SOC
cases, 81 reciprocal transformation identities, 256 aggregate knot slacks
with the tail proof, 32 constructed subset laws, 243 signed weighted-law
constructions, the six-atom attainer and four rank-one atoms. Exhaustive
pricing uses cellwise quadratic optimization for a C1 piecewise-quadratic
anchor and the reciprocal variable `u` for that anchor, independently of
Lemma 2's ratio branches. The script checks both anchor gaps after zero
padding to `n=6,9`. These counts describe targeted corroboration only.

[input-manifest.json](input-manifest.json) records the named live repository
inputs and their delivery hashes; it is not a claim that source snapshots
were made. [artifact-manifest.json](artifact-manifest.json) freezes the
new author artifacts by hash. The targeted provenance and document-link
verification command is

```sh
python3 -B research-20261026-joint-convexification/directions/three-role-cuts/verify_delivery.py --freeze > research-20261026-joint-convexification/directions/three-role-cuts/delivery-verification.txt
```

It hashes only the named inputs and author artifacts, checks this note's
local links and the mathematical success output, and reports live input
drift separately. [delivery-verification.txt](delivery-verification.txt)
records the result. Replaying the command without `--freeze` verifies the
existing delivery hashes without overwriting them.

After this frozen delivery, the parent must
obtain two OTHER complete reviews of the new whole claim, including domain,
validity, pricing, encodings, cone certificates, baselines and limits. The
author's own proof/checking and the old five-role reviews do not satisfy
that requirement.
