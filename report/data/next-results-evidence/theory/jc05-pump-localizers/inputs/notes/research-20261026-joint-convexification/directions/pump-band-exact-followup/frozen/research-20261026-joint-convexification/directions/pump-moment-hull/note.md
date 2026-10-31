# Shared-speed pump moments on the physical network-head domain

Date: 2026-10-26. Assigned research report. Repository sources only.

**Main result.** At a fixed positive static head, the joint graph of the
actual operating flow, actual shared speed, and every mixed moment through
degree three has an exact small semidefinite formulation. It uses seven
scalar moment coordinates, a 4 by 4 Hankel PSD constraint, and a 3 by 3
interval-localizing PSD constraint per admissible interval. The pump and
network head equations are enforced at every representing operating point.
The construction also gives an exact support procedure using univariate
polynomials of degree at most six over one quadratic number field.

This applies directly to station D in the initial period of the stored
`waterno2` model, where the static head is exactly 12.9, and to local problems
whose relevant tank-level difference is fixed. For later periods with a
variable head band, this report proves eight inexpensive mixed cubic cuts
per positive operating-count branch. It does **not** claim an exact hull of
the full variable-head band, full period, or full network.

An exact rational witness satisfies the much stronger baseline consisting
of the **entire joint box moment hull through degree three**, the affine
physical head equations, and the bounded source power epigraph. It violates
one of the head-band cuts by approximately 0.168877. Thus the gain is not
another scalar cubic link, another quadratic consistency constraint, or an
equal-operating-flow argument. The witness does not survive multiplication
of the fixed-head equality by speed; that distinction is explicit below.

**Evidence and novelty.** The mathematics below is proved. The arithmetic
witness and several formula checks use exact rational arithmetic. The
interval moment theorem and positive reweighting mechanism are classical
and occur in the local fractional-convexification literature. The proposed
contribution is a source-specific reduction of the *coupled pump/network
head fiber* to that machinery, with explicit source-coordinate cuts,
operating-count perspectives, and a stronger-baseline witness. No historical
novelty, solver improvement, or benchmark performance claim is established.

## 1. Sources read and the scope they rule out

All paths in this report are relative to the repository root unless a
relative Markdown link is provided. Existing files were read only.

1. Root `AGENTS.md`: only targeted local checks, no global verification or CI
   duplication. All authored files are in this assigned directory.
2. `research-20261026-joint-convexification/audits/practical-structures/structures.md`,
   lines 271–378 and 785–818: source physics, the earlier mixed-moment
   diagnostic, the stronger degree-three box-RLT baseline, and the head-band
   target. Its diagnostic W3 is already separated by ordinary box RLT and
   is not reused as the evidence for a new cut.
3. `results/shared-variable-term-links.md`, especially its summary and
   “The exact hull of (x,x²,x³) in Gurobi”: the two rotated-cone scalar cubic
   hull is already available and has substantial, qualified computational
   evidence on this family. This report claims no new scalar moment hull.
4. `paper-open-minlplib/sections/B8-waterno2.tex`, model
   `eq:waterno2-model`, `lem:waterno2-levels`, and its primal construction;
   `paper-open-minlplib/sections/C-points.tex`, lines 273–285;
   `paper-open-minlplib/development/dossiers/waterno2.md`, lines 728–749:
   active identical pumps already have equal flow, and period/pair splitting
   and the terminal-volume identity are prior local results.
5. `results/common-factor-reciprocal-anchor-full-hull.md`, sections 1–3;
   `notes/common-factor-anchor-novelty.md`, especially “Exact projective
   equivalence to a square-anchor star”; and
   `paper-convex-order-hulls/sections/05-anchors.tex` and `08-joint.tex`:
   common distributions, positive measure reweighting, common-factor
   anchors, and scalar generators are established locally. None alone
   imposes the physical pump/network head equality on all mixed cubic
   moments in this source model.
6. `literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md`,
   printed pp.18–20, section 5.1 and Corollary 5: simultaneous powers and
   inverse powers, conic moment hulls, interval PSD representations, and
   positive projective transformations are direct prior foundations.
7. `literature/papers/huang2019-optimal-operation-of-water-supply/paper.md`,
   locators pp.39–47, and **the full text**, chapter 5, sections 5.4–5.5,
   Algorithms 5.2–5.3, Example 5.41, printed pp.120–127 (PDF pp.130–137;
   fulltext lines 3696–3866): there is direct prior work on bivariate cubic
   pump-cost underestimators on box domains for this same n9p3a11 network.
   It reports six to eight supporting hyperplanes per pump epigraph and
   computational gains. Thus even “joint cubic flow–speed pump cuts” is far
   too broad a novelty claim. The local summary alone understates this
   particularly relevant comparison.

The last qualification is an actual novelty limit. The distinction here is
convexification on the **shared pump/network head fiber**, retaining all
mixed moments. The witness below satisfies the exact box cubic graph and
cost-cap hull, so it also satisfies every valid box-domain pump-cost
underestimator of the type studied in Huang. It is not enough to apply those
underestimators and impose head equality only after taking their hull.
The inspected thesis passages do not present the Laurent/interval-moment
formulation proved here; this is a bounded comparison, not a priority audit.
No new literature search,
internet access, download, installation, or access to another project was
performed. Narrow local searches found no Laurent/hyperbola pump hull in
`results/`, `notes/`, the common-factor paper, or this workspace's direction
notes. Search absence is not evidence of priority.

## 2. Exact source mapping and unchanged physics

The authoritative model read here is

`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.

Its OSiL companion is

`research-20260929/publication/minlplib-status/pages/models/osil/waterno2_06.osil`,

SHA-256
`3b0b316d7a9fa834c6918382f6dcfb58c34c1737786b16a099cf958b0cded1e4`.
The practical audit's `source-panel.json` records the corresponding NL source
and `.row`/`.col` hashes. The GAMS source is preferable for readable equation
names; [checks.json](checks.json) stores exact selected strings, bounds,
physical line numbers, and both source hashes.

For station D in period zero the mapping is:

| Meaning | Stored coordinates / equations | GAMS line |
| --- | --- | ---: |
| First / second operating indicators | `b44`, `b50`; sorted by `e498` | 1225 |
| First / second flow | `x362`, `x374`; bounds `e168/e174/e222/e228` | 565, 577, 673, 685 |
| Shared speed | `x542`; `[0.7,1]`, `e468` | 1165, 3110 |
| Pump heads | `x146`, `x170`; `e44/e50` | 317, 329 |
| Pump head equals station head when on | `e564/e570/e618/e624`, station head `x464` | 1357, 1369, 1465, 1477 |
| Station flow and its copy | `x224=x225=x362+x374`; `e75/e516` | 379, 1261 |
| Network head | `e240/e246/e264/e282/e720/e721` | 709, 721, 757, 793, 1723, 1725 |
| Fixed initial tank levels | `x254=4.1`, `x266=4` | 2860, 2872 |
| Flow square / cube | `x926/x927`, `x938/x939`; `e900`–`e903`, `e924`–`e927` | 2083–2089, 2131–2137 |
| Speed square / cube | `x986/x987`; `e1174/e1175/e1178` | 2631, 2633, 2639 |
| Mixed flow–speed moments | `x147`, `x171`, `x766`, `x767`, `x796`, `x797`; `e1170`–`e1177` | 2623–2637 |
| Indicator times speed cube | `x765`, `x795`; `e1179/e1180` | 2641, 2643 |
| Power epigraphs | `e684/e690`, costs `x764/x794` | 1639–1640, 1657–1658 |
| Nonnegative cost upper bounds | `x764,x794 <= 42.066542469172` | 3164, 3170 |

Write `q` for the common flow of an operating pump, `w` for shared speed,
and `k` for the number of operating pumps. The equal-flow result is used,
not proved as a contribution. For D, `k` is 1 or 2 and `Q=kq`. The source is

\[
\begin{split}
q&\in[6/25,29/50],\qquad w\in[7/10,1],\\
H&=a w^2+bqw+cq^2,\\
a&=34.92732674,\quad b=2.03724124,\quad c=-63.61644904,\\
H&=s_3-s_2+13+5Q^2.
\end{split} \tag{1}
\]

Consequently the **static** head is

\[
g_k(q,w):=a w^2+bqw-d_kq^2=h,\quad
d_k=5k^2-c>0,\quad h=s_3-s_2+13. \tag{2}
\]

It is essential to retain `5k²q²`; replacing `d_k` by `-c` silently drops
the network head loss. In the initial period `h=12.9` exactly. In any period
the stored level boxes give

\[
10\le h\le33/2,\qquad
s_2\in[2.5,5],\quad s_3\in[2,6]. \tag{3}
\]

The per-operating-pump polynomial is

\[
p(q,w)=17.4714791w^3-39.98407808qw^2
       +134.55943082q^2w-135.88441782q^3. \tag{4}
\]

For the period-zero source rows,
`κ=0.309838295393634`, `0<=γ<=42.066542469172`, and `κγ>=p`.
The cost lower bound must be retained even if `p` can be negative on an
overlarge box. Section 5 handles it without assuming positivity of `p`.
For an off pump, the first coefficient is multiplied by its indicator;
an entirely off station has `q=Q=0`, `w=0.7`, and zero polynomial power.
Its cost can still range from zero to its source upper bound. Its speed
moments are `0.7²` and `0.7³`, not zero.

The theorem below concerns the local station/head block. Network balances,
other stations, and later-period level correlations still require their
original constraints. No change of those equations is proposed.

All arithmetic here treats stored decimal tokens as exact real
coefficients, consistent with the paper's decimal model semantics. The
paper separately documents binary64 lower-bound inconsistencies at off
stations. This report does not repair or make a feasibility claim for that
different rounded-data interpretation.

## 3. Exact fixed-head fiber: seven Laurent moments

The following statement is mathematical; source applicability is specified
after the proof.

**Theorem 1 (joint cubic hull on a positive pump/head fiber).** Let
`a>0`, `d>0`, `b` be real, and `h>0`. Define

\[
e=\frac b{2a},\quad r=\sqrt{d/a+e^2}>|e|,\quad \delta=h/a.
\]

Let `F` be a compact subset of

\[
\{(q,w):q\ge0,\ w>0,\ aw^2+bqw-dq^2=h\}.
\]

Suppose its image under `t=w+(e+r)q` is a finite union `J` of positive
closed intervals and isolated points. For each component `[L,U]`,
`0<L<=U`, introduce seven real numbers `y_0,...,y_6` and impose

\[
\begin{split}
M_3(y)&=(y_{i+j})_{i,j=0}^3\succeq0,\\
K_2^{L,U}(y)&=(-y_{i+j+2}+(L+U)y_{i+j+1}-LUy_{i+j})_{i,j=0}^2\succeq0.
\end{split} \tag{5}
\]

Use independent vectors `y^j` for different components. Define the Laurent
functions

\[
q(t)=\frac{t-\delta/t}{2r},\qquad
w(t)=\frac{(1-e/r)t+(1+e/r)\delta/t}{2}. \tag{6}
\]

For each retained polynomial `f(q,w)` of total degree at most three, expand

\[
f(q(t),w(t))=\sum_{\ell=-3}^3 f_\ell t^\ell,
\quad T_f(y):=\sum_{\ell=-3}^3 f_\ell y_{\ell+3}. \tag{7}
\]

Then the convex hull of

\[
\{(q^iw^j)_{i+j\le3}:(q,w)\in F\}
\]

is exactly the projection of (5) under

\[
\sum_j y_3^j=1,\qquad
m_{ij}=\sum_j T_{q^iw^j}(y^j). \tag{8}
\]

The homogeneous version replaces `1` by a nonnegative branch weight `λ`.
It describes the conic hull scaled by `λ`; at `λ=0`, every `y^j` is zero.
Isolated points may either use (5) with `L=U` or the simpler vector
`y_i=ν L^i`, `ν>=0`.

**Proof.** Completing the square gives

\[
(w+eq)^2-r^2q^2=\delta.
\]

Set `u=w+eq`. On the stated positive branch, `u>0`: if `e>=0` this is
immediate; if `e<0`, the alternative `u<0` and `|u|>rq` would imply
`w=u-eq<-(r-|e|)q<=0`. Thus `u>rq`, and

\[
t=u+rq>0,\qquad u-rq=\delta/t.
\]

Adding and subtracting gives (6). Conversely (6) gives exactly the same
positive-branch conic whenever its bounds defining `F` hold. Thus this is a
bijection of `F` and `J`; it preserves the actual `q,w`, not their powers
alone.

For a nonnegative measure `μ` on a component of `J`, reweight by

\[
dν(t)=t^{-3}dμ(t).
\]

This is legitimate because the component is compact and bounded away from
zero. Its moments `y_i=∫t^i dν` satisfy (5): the two quadratic forms are
integrals of `v(t)²` and `(t-L)(U-t)v(t)²`. Moreover

\[
\int t^\ell dμ=y_{\ell+3},\qquad \mu(J)=y_3.
\]

It follows that every graph mixture satisfies (5)–(8).

Conversely, the interval moment lemma proved in section 4 gives a finite
nonnegative measure `ν` for each feasible `y`. Put `dμ=t³dν`. Equations
(7)–(8) then give exactly the required graph mixture, with total mass one.
For the homogeneous version, the mass is `λ`. Since `t³>=L³>0`, zero mass
forces every representing `ν` and hence every `y` to vanish. Finite support
is available by conic Carathéodory in seven coordinates. ∎

Two consequences explain the coupling gained. Every feasible moment vector
automatically satisfies

\[
\begin{split}
a m_{02}+b m_{11}-d m_{20}&=h,\\
a m_{03}+b m_{12}-d m_{21}&=h m_{01},\\
a m_{12}+b m_{21}-d m_{30}&=h m_{10}.
\end{split} \tag{9}
\]

These are the physical equality and its speed and flow multiples. The PSD
formulation enforces **all** cubic inequalities valid on the fiber, not
only (9). It also implies the existing exact scalar cubic hulls, the exact
joint quadratic box hull, and every degree-three box-RLT inequality, because
its representing distribution lies on the physical fiber inside the box.

The Laurent change of variable uses source coefficients in one quadratic
field when `a,b,d,h` are rational. It introduces no rationality assertion
about physically feasible speeds; prior exact water points already use
quadratic fields.

For the initial D source box, the pre-cap parameter domain is particularly
simple. On the physical fiber,

\[
\frac{dw}{dq}=\frac{2d_kq-bw}{2aw+bq}>0,
\]

because `q>=.24`, `w<=1`, and `2d_k*.24-b>0` exactly. Define the positive
root

\[
R_k(v)=\frac{bv+\sqrt{b^2v^2+4d_k(av^2-12.9)}}{2d_k}.
\]

For `k=1`, the flow endpoints are `R_1(.7)` and `.58`; for `k=2`, they
are `.24` and `R_2(1)`. These statements follow by direct exact sign tests
of (2) at the four box corners and monotonicity. Their approximate ranges
are `[.2584390031,.58]` and `[.24,.5255837933]`, respectively. Each gives one
parameter interval via `t=w+(e+r)q`; power caps and other retained source
bounds are then handled by Theorem 3, rather than assumed inactive.

## 4. The interval moment lemma, with a proof

This is classical truncated interval moment theory, included to make the
exactness and endpoint claims reviewable. The same mechanism appears in
He–Liu–Tawarmalani, section 5.1, printed pp.18–19.

**Lemma 2.** For `L<U`, a vector `y_0,...,y_6` has a nonnegative finite
representing measure on `[L,U]` if and only if the two matrices in (5) are
PSD. The representing measure can be chosen with at most seven atoms.

**Proof.** Necessity was shown above. Every real polynomial `p` of degree
at most six that is nonnegative on `[L,U]` has a representation

\[
p(t)=\sum_i A_i(t)^2+(t-L)(U-t)\sum_i B_i(t)^2,
\quad \deg A_i\le3,\quad\deg B_i\le2. \tag{10}
\]

For completeness, this polynomial fact follows by setting

\[
P(z)=(1+z^2)^6p\left(\frac{L+Uz^2}{1+z^2}\right).
\]

`P` is even, nonnegative on the real line, and has degree at most twelve.
Real factorization pairs nonreal roots with their conjugates, and all real
roots have even multiplicity; assigning one root of each conjugate pair to
a complex polynomial gives `P=A²+B²` with real `A,B` of degree at most six.
Averaging the identities at `z` and `-z` yields

`P=A_even²+B_even²+A_odd²+B_odd²`.

Write the even parts as polynomials of degree at most three in `z²`, and
the odd parts as `z` times polynomials of degree at most two in `z²`.
Substitution `z²=(t-L)/(U-t)` and division by `(1+z²)^6` gives (10), with
constant positive normalization factors absorbed in the squares. The
identity extends to endpoints by polynomial continuity.

The linear functional `L_y(t^i)=y_i` is nonnegative on (10) by (5). The cone
generated by `(1,t,...,t^6)`, `t∈[L,U]`, is closed: its zero coordinate is
the total mass, which bounds all other coordinates on a compact interval,
and the normalized base is compact. If `y` were outside that cone, finite
dimensional strict separation would give a polynomial nonnegative on the
interval with `L_y(p)<0`, a contradiction. Thus `y` is in the cone; conic
Carathéodory gives at most seven atoms. ∎

For `L=U`, the same matrices are sufficient. The localizer has quadratic
form `-L_y((t-L)²v²)`, whereas the Hankel PSD constraint makes the same
expression nonnegative. Hence these squares have zero value. In particular
`(t-L)` has zero norm and is orthogonal to every polynomial of degree at
most three. Repeating with `(t-L)t` and `(t-L)t²` gives
`y_i=L^i y_0` through order six. Together with `y_0>=0`, this is the desired
single-atom cone.

## 5. Source bounds, bounded epigraphs, and count perspectives

The graph theorem should not be applied after silently discarding cost caps,
cost nonnegativity, or an off-pump head row. They are easy to preserve here.

**Theorem 3 (bounded polynomial-cost fibers).** In Theorem 1 let the
physical domain additionally contain finitely many polynomial inequalities
`f_l(q,w)>=0` of degree at most three. Let there be finitely many retained
cost coordinates `γ_v` with

\[
\gamma_v^{\min}\le\gamma_v\le\bar\gamma_v,\qquad
\kappa_v\gamma_v\ge p_v(q,w),\qquad\kappa_v>0, \tag{11}
\]

where each `p_v` has degree at most three. Construct the positive parameter
domain by (6), impose the transformed `f_l`, and impose
`p_v<=κ_v γbar_v` pointwise. Split the resulting intervals at every root of
`p_v-κ_v γmin_v`. On each final interval `j`, define the Laurent polynomial

\[
\ell_{vj}(t)=\begin{cases}
\gamma_v^{\min},&p_v(t)\le\kappa_v\gamma_v^{\min},\\
p_v(t)/\kappa_v,&p_v(t)\ge\kappa_v\gamma_v^{\min}.
\end{cases}
\]

The hull of the retained cubic monomials and the bounded costs is exactly
(5), (7), and (8), with cost pieces `c_vj` satisfying

\[
T_{\ell_{vj}}(y^j)\le c_{vj}\le\bar\gamma_v y_3^j,
\qquad \gamma_v=\sum_j c_{vj}. \tag{12}
\]

The same statement holds in homogeneous form with `∑ y_3^j=λ`.

**Proof.** Necessity follows by integrating (11). For sufficiency recover
each finite measure `μ_j` as in Theorem 1. The lower and upper attainable
expected costs on this measure are exactly the two endpoints in (12).
Every intermediate cost is attained by the pointwise selection

`γ_v(t)=ell_vj(t)+θ_vj(γbar_v-ell_vj(t))`, `θ_vj∈[0,1]`.

Use any `θ` if the integrated interval has zero width. Different costs can
use different selections on the same measure. Thus all retained moments
and all costs have a common finite physical representation. ∎

Every degree-three transformed inequality becomes a polynomial of degree at
most six after multiplication by positive `t³`. Lower-degree bounds can use
the smaller required power. Therefore constructing these intervals is a
one-variable root/sign task of bounded degree; it does not require a generic
multivariate polynomial hierarchy or CAD. Include isolated feasible roots,
not just sign intervals. Identically zero polynomials impose no restriction.

For a station-D branch with `k=1` or `2`, use `d=d_k` in (2). Source
auxiliary bounds, the head big-M rows of any off pump, and other local
polynomial bounds fit into this procedure. In particular the head of an off
pump is `aw²`; its difference from the active station head is a quadratic
polynomial, so its remaining big-M restrictions are retained as domain
restrictions. The sorted indicators make the operating pattern unique for
each count. The `k=0` branch uses its actual fixed speed, zero flows,
source-valid head slack, and the original cost intervals.

Apply the homogeneous formulation separately to the small number of count
branches, sum their weights to one, and sum **every retained original
coordinate**, including flow, speed, square/cube moments, indicator-times-
speed-cube, station-flow square, pump heads, and costs. This is the exact
convex hull of their union by the ordinary finite-disjunction argument:
normalize any positive-weight branch and recover its graph mixture; zero
weights contribute no coordinates. For D there are only three count
branches including off. This is a local hull; adding arbitrary network rows
after projection need not give the full network hull.

## 6. Explicit support procedure and affordability

Suppose the input coefficients are rational, the number of costs and domain
inequalities is `m`, and the retained graph degree is three. The following
is an exact support procedure for the fixed-head block.

1. For each positive operating count, form `r²=d/a+e²` and work over
   `K=Q(r)`. Use (6) to translate the source domain to the positive parameter
   line. Bound it away from zero using the finite source flow and speed box.
2. Isolate the real roots of every transformed domain or epigraph-switching
   polynomial. Each has degree at most six over `K`. Split, test signs, and
   retain feasible closed intervals and isolated points.
3. To minimize any linear functional of the retained graph coordinates and
   costs, choose each cost's lower or upper endpoint according to its
   coefficient. On each interval the result is a Laurent polynomial
   `F(t)=A(t)/t³`, with `deg A<=6`.
4. Evaluate all interval endpoints, isolated points, and interior real roots
   of `t A'(t)-3A(t)=0`. If this polynomial vanishes identically, the
   objective is constant and an endpoint suffices. Compare the values and
   include the separately checked off branch.

Derivative roots and domain roots have degree at most six over a field of
degree at most two, hence absolute degree at most twelve. The support value
lies in the corresponding root field. The number of intervals and
candidates is `O(m)` for a fixed number of pump-count branches. Standard
fixed-degree algebraic root isolation and comparison give bit work
polynomial in the coefficient bit length; certified approximation to error
`ε` has bit work polynomial in that length and `log(1/ε)`. These are bounded
degree arithmetic/bit statements, not measured runtimes or a complete
floating-point separator implementation.

For the simplest uncapped connected fiber, the conic formulation is only
seven numbers and PSD orders 4 and 3. Extra cost switches or domain holes
add a constant-size copy per interval. This is substantially smaller than
using a multivariate degree-six moment system for nine pumps, but it is not
an SOCP claim. There is no proof here that these PSD blocks reduce to the
two scalar cubic cones.

If an LP-based consumer is preferred, any valid univariate polynomial
certificate yields a linear cut in the moments through (7). The particular
eight cuts in the next section require no additional moments within an
already fixed-count branch. An implementation would need coefficient
scaling and algebraic endpoint enclosures; none is added here.

## 7. Variable-head bands: eight cuts in existing moments

Let `m_ij` represent `q^i w^j`, `m_00=1`, and retain

`a m02+b m11-d_k m20 = s3-s2+13`, together with the source level bounds.

**Theorem 4 (head-band mixed cubic cuts).** For a physical branch on a box
`q∈[lq,uq]`, `w∈[lw,uw]`, with `hL<=g_k(q,w)<=hU`, all eight inequalities

\[
L_m[(g_k-h_L)\ell]\ge0,\qquad
L_m[(h_U-g_k)\ell]\ge0,
\quad\ell\in\{q-l_q,u_q-q,w-l_w,u_w-w\} \tag{13}
\]

are valid for its convex hull. The notation `L_m` means expand and replace
each monomial by its retained moment. For a scaled count branch replace
`m00=1` by its weight `λ`.

**Proof.** Each factor is nonnegative at every feasible operating point.
The products have total degree at most three. Integration preserves their
nonnegativity, and the homogeneous version follows from nonnegative
measure mass. ∎

These are ordinary domain RLT cuts, specialized to the *physical head
band*, not a new general RLT principle. The practical difference from
box-only RLT is the quadratic factor `g_k-hL` or `hU-g_k`. They jointly use
the mixed cubic source coordinates. For example the upper-head, lower-speed
cut is

\[
h_U(m_{01}-l_w m_{00})
-a(m_{03}-l_wm_{02})
-b(m_{12}-l_wm_{11})
+d_k(m_{21}-l_wm_{20})\ge0. \tag{14}
\]

For D use `hL=10`, `hU=16.5`, `lq=.24`, `uq=.58`, `lw=.7`, `uw=1`.
All monomials in (14) already occur in the source. The only count
dependence is the known constant `d_k=5k²-c`; do not write `k²*m21` with
unfixed `k` as though it were affine. Use count-disaggregated moments or
fixed-count nodes.

When `hL=hU=h`, the two inequalities for a given side imply
`L_m[(g_k-h)ell]=0`. Using `L_m[g_k-h]=0`, they give the flow and speed
identities (9). For a variable `h`, exact physical products instead read
`L[q g_k]=L[q(s3-s2+13)]` and similarly for speed. Those require shared
level–flow and level–speed moments. They must not be replaced by products
of mean levels and mean flows. The cuts (13) avoid introducing those extra
coordinates and remain valid with the original level variables retained.

No exactness claim is made for the eight-cut head-band outer relaxation.

## 8. Rational separation against an explicitly stronger baseline

Fix the source D count `k=1`; thus `d=68.61644904`. Set

\[
q=2/5,\quad w_-=7/10,\quad w_+=9/10,\quad h=129/10.
\]

The quadratic head values at these two box points are exactly

\[
g_-=33530929017/5000000000=6.7061858034,
\quad g_+=90229548297/5000000000=18.0459096594.
\]

Give the upper-speed point weight

\[
\theta=\frac{h-g_-}{g_+-g_-}
=\frac{10323023661}{18899539760},
\quad1-\theta=\frac{8576516099}{18899539760}. \tag{15}
\]

For every `i+j<=3`, define

\[
m_{ij}=(2/5)^i[(1-\theta)(7/10)^j+\theta(9/10)^j]. \tag{16}
\]

The baseline B consists of the entire joint cubic moment hull of the
**source box** `[.24,.58]×[.7,1]`, the source head equations imposed
affinely in these moments, the source fixed initial levels, the corresponding
count/flow definitions, and the bounded source power epigraph. This is
stronger than exact separate scalar cubic hulls plus exact joint quadratic
box moments plus every degree-three box-RLT inequality and every valid
box cubic inequality.

**Membership in B.** Formula (16) is an explicit probability distribution
on the source box; therefore it satisfies every one of those box moment
conditions, without any appeal to numerical relaxation feasibility.
Moreover `L_m[g]=h` by construction. Set `s2=4.1`, `s3=4`, `Q=q`,
`Q²=q²`, and `H=h+5q²=13.7`. Set active pump head to `H`, define its
quadratic auxiliaries by the moment coordinates, and retain the source
indicator pattern `(1,0)`. The off pump has zero flow and quadratic head
`a*m02`; its big-M rows have ample slack.

Both box support points individually satisfy the bounded power epigraph:

\[
p(q,w_-)=226494576949/50000000000=4.52989153898,
\quad
p(q,w_+)=523091113179/50000000000=10.46182226358.
\]

Both are positive and below
`κ γbar = 0.309838295393634*42.066542469172 ≈13.033825811752164`.
Assign each atom active cost `p/κ` and off-pump cost zero. Taking their
mixture gives the required baseline cost. Thus the example also survives
convexifying the whole box cubic graph **together with the cost cap**, if
the physical head equality is still imposed only after taking that hull.

**Separation by a source-valid head-band cut.** In (14), use `hU=33/2`
and `lw=7/10`. Its value is

\[
L_m[(33/2-g)(w-7/10)]
=-\frac{79792309958773255317}{472488494000000000000}
\approx-0.16887672604102238. \tag{17}
\]

Hence (16) is outside even the head-band physical graph hull, and a
fortiori outside the exact fixed-head hull of Theorem 1. The upper-speed
atom lies above the true head band and the lower-speed atom lies below it;
their averaged head is legal. This is exactly the correlation lost by
intersecting separate hulls after averaging.

**Further baseline qualification.** The same witness violates the fixed-head
speed-multiple equality:

\[
a m_{03}+b m_{12}-d m_{21}-h m_{01}
=\frac{265606735856773255317}{472488494000000000000}>0. \tag{18}
\]

Therefore (17) does not show separation from a baseline already containing
all degree-three physical-equality multiplications, nor from a localizing
system that already includes (13). The exact fiber theorem is stronger
conceptually because it describes the whole hull; a strict comparison
against those further strengthened baselines is not proved here.

This is a local relaxation witness, not a feasible point of the complete
`waterno2_06` model. In particular its two support points deliberately do not
satisfy the shared head equation individually. It establishes a relaxation
gap, not a new primal point, a benchmark lower bound, or a measured speedup.

## 9. What this settles and what remains open

Proved and source-applicable:

- A positive fixed static-head pump/network conic, retaining actual flow,
  speed, all source quadratic and cubic monomials, source cost bounds, and
  count disjunctions, has an exact finite SDP lift with constant matrix
  orders 4 and 3 per parameter interval.
- Its support problem reduces explicitly to bounded-degree one-variable
  root/sign operations. The actual network-loss coefficient is present.
- Eight physical-head-band RLT cuts use existing moments on each fixed
  count. An exact source-coefficient witness separates them from the full
  box cubic hull plus averaged head and bounded power constraints.

Not established:

- Exactness for the whole variable-head band with individual tank levels
  retained, an exact whole-period hull, or an exact whole-network hull.
- Strict separation from a baseline that already contains every physical
  equality multiplied through degree three. Three small exploratory LP
  searches found no such extra witness; absence in those searches proves
  nothing about equality of hulls.
- A uniformly small SOCP representation of the fixed-head mixed cubic
  hull, an implemented separator, numerical robustness, or model-level
  computational gains.
- Historical novelty beyond this explicit application specialization. The
  positive reweighting and interval moment cone are direct prior theory.

The next research question that remains within this direction is whether a
similarly small fixed-order system is exact on the *two-dimensional* head
band while keeping the tank-level difference as a coordinate. The fixed
head result does not answer it by treating head as its mean, discretizing
head without error control, or making a silent physical approximation.

## 10. Targeted verification

The executed standalone command is

```text
python3 -B research-20261026-joint-convexification/directions/pump-moment-hull/check_pump_moment_hull.py
```

It writes [checks.json](checks.json) only in this assigned directory and
checks, using the standard library and exact fractions:

- the rational witness, source box membership, head equality, power bounds,
  off-pump big-M slack, and the exact residuals (17)–(18);
- all 34 products, with repetition, of the four source box sides through
  total degree three, nonnegative at both witness atoms;
- all ten monomial coordinate maps for an illustrative rational hyperbola,
  and all 22 principal minors of its 4 by 4 and 3 by 3 moment matrices;
- the source-coefficient Laurent parametrization identities for `k=1,2`,
  symbolically in `Q[r]/(r²-(d/a+e²))`, including the actual network loss;
- selected literal GAMS rows and OSiL variable bounds with source hashes.

The symbolic proofs establish the theorems. These finite checks supply
distinct arithmetic and source-mapping confidence; they do not prove
historical novelty or validate a numerical SDP implementation. Read/search
commands and small exploratory checks are recorded in
[commands.md](commands.md). No project-wide tests, CI inspection, solver
benchmark, solver-feature implementation, or commit was performed.
