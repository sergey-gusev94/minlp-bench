# Budget-aware joint quadratic support with few concave resource types

Research note, 26 October 2026. This direction is self-contained and awaits
independent review. All sources inspected were already in this repository.
There was no web access, installation, solver implementation, or commit.

**Strongest supported result.** A star quadratic over a box with one dense
affine resource equality admits exact rational support in polynomial bit time
when the leaves with nonpositive square coefficients have a fixed number of
resource-weight types. The center and every leaf coefficient may have either
sign. The construction sorts endpoint costs within each type and solves only
quadratic problems on rational polygons in two variables. Convex leaves may
have arbitrary positive resource weights. When all resource weights coincide,
this gives exact support for the full joint vector of star quadratic features,
with arbitrarily many leaves and arbitrary coefficient signs.

This is a proved candidate extension of the constrained-star work in the
repository. Sorting, clipping, multiplier arrangements, fixed-dimensional
quadratic optimization, and type counts are established ingredients. Neither
publication priority nor a first tractability result is established. The
explicit separating examples below use a classical budget-square inequality;
that inequality is not proposed as new.

## 1. Source audit and claim boundaries

The following are the main sources actually read. Manuscript labels are used
where there is no stable source-page marker. Paths are relative to the
repository root, not to this note.

| Local source and locator | Established result or overlap; boundary for this note |
| --- | --- |
| `paper-box-quadratic-hulls/sections/01-introduction.tex`, `02-setting.tex`, `05-three-variables.tex`, `07-graphs.tex`; labels `set:disjoint`, `graph:small-components`, `graph:k4`, `graph:forest-submodular` | The paper already distinguishes full moment hulls from signed diagonal hulls, records the classical exact tetrahedral lift in dimension three, gives stronger triple inequalities, and proves finite-lift obstructions in larger boxes. It explicitly leaves positive-loop paths/stars with four vertices unresolved. This note does not settle those finite-lift questions. Its support domains include a dense affine row and its construction depends on the supplied objective. |
| `paper-quadratic-aggregation/sections/01-setting.tex`, `02-certificate.tex`, `08-four-aggregation.tex`; `thm:certificate`, `thm:strict-four` | Convex aggregations under asymptotic hyperplane convexity and four good aggregations for three strict inequalities under PDLC concern hulls of strict quadratic systems. We prove no hidden-hyperplane-convexity assumption here. Taking support of a quadratic feature vector over a closed budget polytope is a different construction. The aggregation results cannot simply be applied by counting our monomials or resource rows. |
| `paper-quadratic-intersection-cuts/sections/00-abstract.tex`, `01-introduction.tex` | Its exactness benchmark, determinant orbits, rational closure gaps, and successive-cut qualifications concern corner relaxations and free-set cuts. Our cuts are global support inequalities on a compact domain. No dominance over its unrestricted corner benchmark or all its cuts is asserted. |
| `paper-sparse-sos/sections/00-abstract.tex`, `02-setting.tex`, `06-recourse.tex` | Finite separator moments, kernel rounding, and private degree-two convex recourse are established here. Affine private fibers have a general inverse-order convergence rate under the paper's assumptions. Our convex-leaf clipping is related to classical private convex recourse, while the mixed-curvature type-count step lies outside that convex-private model. We claim no domination of arbitrary SOS orders. |
| `research-20261002-convexification/document/star.tex`, `literature/star-overlap.md`; inherited `research-20261003-convexification/document/star.tex`, theorem `thm:star` | Exact rational all-sign star support with affine center–leaf rows is already proved and implemented. Its admitted affine rows contain at most one leaf; it expressly excludes a row coupling different leaves. Our dense resource row is outside that scope. The box-only star algorithm is not new. |
| `research-20261003-convexification/document/polytope.tex`, `thm:polytope` | Exact quadratic support on any bounded rational polytope, including rational attainment and degeneracy, is already obtained by stationary-face enumeration. Its cost is exponential when dimension grows. Our candidate gain is a polynomial reduction with growing leaf count under the stated type condition. The polygon subroutine and rational attainment are inherited facts. |
| `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and fixed-total specialization | Common-factor bilinear support with a fixed number of linking constraints already uses bounded-LP basis enumeration and cost ordering. That theorem has no arbitrary leaf-square terms. Its basis and sorting ideas are antecedents, not new ingredients here. |
| `notes/bilevel-fixed-rank-quadratic-corollary.md`; `results/bilevel-surrogate-screening-exact-optimization.md`; `results/bilevel-fixed-resource-accuracy-bit-algorithm.md` | Supplied low-rank strongly convex followers and separable convex resource allocation already use multiplier cells and fixed-dimensional global processing. The all-convex branch of our construction substantially overlaps these methods. The mixed concave leaves and their resource-weight type parameter are the more defensible candidate extension. |
| `research-20261022-structural-oracles/theory/design.md`, Sections 1–2; `solver_improvements/consolidated/report/chapters/03-binary.tex`, subsection “Forest and interaction-type count optimization”; `13-binary-extensions.tex`, section “Resource rows, exact counts and weighted permutations” | Conditional elimination and sorted type counts already occur in binary kernels. Their types encode interaction coefficients, and their domains are binary. We do not claim type aggregation or conditional elimination as new. Here resource types control which concave continuous leaves may be exchanged while preserving a dense budget, and a fractional exceptional leaf remains continuous. These files were read only. |
| `results/spatial-bb-sdp-rlt-exponential-lower-bound.md`, the displayed fractional-cardinality covariance construction and “What this does and does not cover”; `results/spatial-bb-higher-sos-exponential-lower-bound.md`, Lemmas A–B | The first/second moments used below, PSD verification, lifted cardinality row, and closure under products of all valid affine inequalities already appear here for a fixed fractional total. The second result already supplies stronger truncated-preordering versions from classical fractional-cardinality moments. Our moving-budget example adds an explicit center, projected exact triple laws, and a sharpened support objective, but its obstruction mechanism is inherited. It is not a new hierarchy lower bound. |
| `literature/papers/pia2026-treewidth-and-the-complexity-of/fulltext.md`, `[[pia2026-treewidth-and-the-complexity-of]] p.1-4`, especially Theorem 1 on p.4 | Del Pia–Khajavirad solve arbitrary forest box QP in `O(n²)` arithmetic operations and comparisons. Additional dense resource equalities are outside the stated box domain. We claim no new box-star or forest tractability. |
| `literature/papers/kiwiel2008-breakpoint-searching-algorithms-for-the/fulltext.md`, `[[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.3-5`, Section 2 and Fact 2.1 on p.4 | Positive diagonal resource QP has a clipped affine multiplier response; its sum is continuous piecewise linear. The cached artifact is the December 2002 research-report version, despite the package year. Its displayed page markers, not final-journal pagination, are used here. |
| `literature/papers/megiddo1993-linear-time-algorithms-for-some/fulltext.md`, `[[megiddo1993-linear-time-algorithms-for-some]] p.2-3`, Section 2 | Fixed-resource-dimensional convex separable QP and its multiplier hyperplanes are classical. Text extraction is poor, so no delicate numerical or formula claim relies on that extraction. |
| `literature/papers/bemporad2002-the-explicit-linear-quadratic-regulator/fulltext.md`, `[[bemporad2002-the-explicit-linear-quadratic-regulator]] p.6-8`, Theorems 2 and 4 | Piecewise-affine strongly convex parametric responses and piecewise-quadratic values are established. General active-set response representations need not have polynomially many regions. The explicit two-dimensional arrangement below supplies a count in this narrower structure. |
| `literature/papers/monabbati2022-a-two-phase-method-for/fulltext.md`, `[[monabbati2022-a-two-phase-method-for]] p.1-3` | Continuous convex rank-one quadratic knapsack and earlier single-index knapsack methods are prior work. This is not an arbitrary mixed-sign diagonal star theorem. Nevertheless “rank one” and “knapsack” alone are much too broad for a novelty claim. |
| `literature/papers/sherali2012-reduced-rlt-representations-for-nonconvex/fulltext.md`, `[[sherali2012-reduced-rlt-representations-for-nonconvex]] p.2-4`, p.5-7 | Bound-factor RLT and multiplying affine equalities by variables are established. Our witness satisfies all those degree-two equalities and inequalities; the gap is not caused by omitting the lifted resource row. |
| `literature/papers/kunisky2024-the-spectrum-of-the-grigorievlaurent/fulltext.md`, `[[kunisky2024-the-spectrum-of-the-grigorievlaurent]] p.3-5`, Theorems 1.2–1.4; `literature/papers/grigoriev2001-complexity-of-positivstellensatz-proofs-for/fulltext.md`, `[[grigoriev2001-complexity-of-positivstellensatz-proofs-for]] p.4-5` | Fractional cardinality and the Grigoriev–Laurent obstruction are classical. The Kunisky–Moore cached artifact is dated March 2022; package year and source-version date differ. No new SOS degree lower bound is inferred from our second-moment example. |

A bounded local search did not locate the precise mixed-curvature,
few-resource-types theorem below. This is not an external novelty proof.
The unit-weight special case, in particular, could already be known in the
continuous knapsack literature. The audit is not a complete literature survey.

## 2. Model and theorem

Let all input data be rational, with finite `L <= U`, `w_i > 0`, and

\[
 P=\{(y,x):L\le y\le U,\quad 0\le x_i\le1,\quad
                  \sum_{i=1}^n w_i x_i=\beta+\gamma y\}.
 \tag{1}
\]

Assume `n >= 1`. Empty domains are detected first: the feasible center
interval is exactly

\[
 J=[L,U]\cap\{y:0\le\beta+\gamma y\le W\},\qquad W=\sum_iw_i.
 \tag{2}
\]

Every value between zero and `W` is attainable by the weighted box, so (2)
is sufficient as well as necessary. `J` is a closed rational interval.
The support objective is an arbitrary rational star quadratic

\[
 q(y,x)=a_0+a_1y+a_2y^2+
      \sum_i\bigl[d_i x_i^2+(e_i y+f_i)x_i\bigr].
 \tag{3}
\]

There are no leaf–leaf products. Define

\[
 C=\{i:d_i>0\},\quad N=\{i:d_i\le0\},\quad p=|C|,\quad m=|N|.
\]

Partition `N` into classes `N_h` with equal resource weight `w_i = v_h`.
Let `t` be the number of these classes, and `m_h=|N_h|`. This definition
concerns weights in the normalized box, not merely equal physical units
before normalization.

**Theorem 1 — exact support with few nonpositive-curvature weight types.**
If `P` is nonempty, `min_P q` and a minimizing point are rational and can
be computed by a finite exact construction. For fixed `t`, its bit
complexity is polynomial in the input length. More precisely, it uses

\[
 R=O\bigl(p^2+(p+1)(m^2+1)\bigr)
 \tag{4}
\]

closed multiplier-arrangement cells and, if `m>0`, at most

\[
 R\,m\prod_{h=1}^t(m_h+1)
 \tag{5}
\]

quadratic minimizations on compact rational polygons in two variables.
For `m=0`, at most `R` candidates suffice. Lower-dimensional polygons,
zero square coefficients, tied endpoint costs, and a singleton `J` are
allowed. No genericity, positive curvature margin, or strict feasibility
assumption is required.

The polynomial degree depends on `t`: this is an XP conclusion in that
parameter, not an FPT claim. The stated count is a conservative bound,
not an optimal implementation bound. Arbitrary positive weights of the
convex leaves do not enter `t`.

### 2.1 Only one concave leaf needs to be fractional

Fix `y` and the coordinates `x_C`. The remaining feasible set is a box
intersected with one equality. Its vertices have at most one coordinate
strictly between zero and one. Indeed, if two such coordinates `i,j`
exist, the nonzero direction `(w_j,-w_i)` on those two coordinates
preserves the equality and permits a small move of either sign.

The objective on `N` is concave, including affine terms when `d_i=0`.
A concave function on a compact polytope has a minimizing vertex: write
any minimizer as a convex combination of vertices and use concavity.
Thus some global minimizer of (3) has at most one fractional coordinate
in `N`. This statement does **not** force convex leaves to bounds.

If `m>0`, choose an exceptional index `j in N`. An all-binary optimum is
also covered by choosing any `j` and permitting its value to be 0 or 1.
For every type `h`, enumerate the number `k_h` of other indices in
`N_h \ {j}` set to one. Their endpoint costs are

\[
 c_i(y)=d_i+e_i y+f_i.
 \tag{6}
\]

For fixed `y,j,k`, the selected binary indices in a type can be chosen
as the `k_h` cheapest values of (6). Replacing a more expensive selected
index by a cheaper one in the same type preserves the resource sum,
the exceptional value, and every convex-leaf coordinate. It cannot
increase the objective. This exchange is why resource types matter.
Endpoint costs themselves need not be equal within a type.

There are at most `m * product_h(m_h+1)` exceptional/count choices.
The actual number is smaller because the exceptional index is excluded
from its own type count.

### 2.2 One multiplier controls all convex leaves

For the convex indices define

\[
 X_i(y,\lambda)=\operatorname{clip}_{[0,1]}
       \left(-\frac{e_i y+f_i+w_i\lambda}{2d_i}\right),\quad i\in C.
 \tag{7}
\]

For a prescribed feasible residual resource, (7) gives the unique
minimum of the strictly convex conditional resource problem for some
`lambda`. This follows either from box KKT or directly: each `X_i`
minimizes its scalar Lagrangian term, and equality of resource sums
cancels the multiplier when comparing any other feasible vector.

Existence and boundedness of the multiplier need no constraint
qualification here. Choose the explicit positive rational number

\[
 B=1+\max_{i\in C}\frac{
       \max_{y\in J}|e_i y+f_i|+2d_i}{w_i},
 \tag{8}
\]

where the maximum over the empty set is zero. At `lambda=-B`, every
convex leaf is one; at `lambda=B`, every convex leaf is zero.
The weighted sum of (7) is continuous, so every feasible residual sum
is reached in `[-B,B]`. If `C` is empty, use the dummy value `lambda=0`.

### 2.3 A common planar arrangement

Use coordinates `(y,lambda)` in `J times [-B,B]`. Insert the `2p`
clipping lines

\[
 e_i y+f_i+w_i\lambda=0,\qquad
 e_i y+f_i+w_i\lambda=-2d_i,\quad i\in C,
 \tag{9}
\]

and the vertical lines `c_i(y)=c_l(y)` for distinct indices in the same
nonpositive type whose endpoint-cost functions cross. Identically equal
cost functions use a fixed index tie-break; noncrossing constant
differences add no line. There are at most `binomial(m,2)` vertical lines.

On the closure of each full-dimensional arrangement region, every
`X_i` is one specified rational affine function and the endpoint-cost
order in each type is fixed. At a clipping boundary the adjacent formulas
agree. At an ordering boundary tied costs agree. Thus closing the cells
loses no point and preserves every candidate's validity.

With `K <= binomial(m,2)` vertical lines, the number of regions is at most
`1 + 2p + K + binomial(2p,2) + 2pK`, proving (4). Coincident or parallel
lines only reduce this number. Rational incremental line insertion gives
an explicit polynomial enumeration. A singleton `J` uses the induced
one-dimensional arrangement on that line, including its endpoints.

### 2.4 Candidate polygons and their quadratic objectives

For a cell and a choice `j,k`, let `S_h` be its `k_h` cheapest indices in
`N_h \ {j}`. Put these coordinates to one and other nonexceptional
indices in `N` to zero. The exceptional value is forced by the budget:

\[
 T_{j,k}(y,\lambda)=
 \frac{\beta+\gamma y-\sum_h v_h k_h
                       -\sum_{i\in C}w_iX_i(y,\lambda)}{w_j}.
 \tag{10}
\]

It is affine on the cell. Intersect the closed cell with
`0 <= T_{j,k} <= 1`. This is a compact rational polygon, possibly empty,
a segment, or a point. Substitute `x_j=T`, the affine convex-leaf
formulas, and the selected binary values into (3). The result is a
rational quadratic in `(y,lambda)`.

If `m=0`, use the same construction with no exceptional coordinate and
intersect the cell with

\[
 \sum_{i\in C}w_iX_i(y,\lambda)=\beta+\gamma y.
 \tag{11}
\]

This too is a compact rational polygon with a quadratic objective.

Every candidate point maps to a feasible point of (1). Conversely, start
with a global minimizer, move the `N` coordinates to a minimizing vertex
with `y,x_C` fixed, and exchange binary leaves within types as in §2.1.
Choose its exceptional coordinate and counts. The convex coordinates
must minimize their conditional problem; otherwise replacing them would
improve the global objective. Equations (7)–(8) therefore supply a
multiplier, and a closed arrangement cell contains that pair. The
original minimum occurs in the corresponding candidate polygon.
Minimizing all candidate quadratics is consequently exact.

### 2.5 Rational minima, degeneracy, and bit complexity

A quadratic on a compact rational polygon is minimized among its
vertices, stationary points on its edges, and an interior stationary
point when its Hessian is nonsingular. Include the induced segments and
points when the polygon is lower-dimensional. A singular Hessian at an
interior minimum has a null direction along which the objective is
constant; moving in that direction reaches the boundary. The same
argument handles a constant edge objective. Thus singular cases need
no irrational candidates or an unstated nonsingularity assumption.
This is the classical stationary-face argument already proved in
`research-20261003-convexification/document/polytope.tex`.

Every candidate is computed with rational linear algebra of constant
order, polynomially many rational additions, and sign tests. Sorting,
line intersections, and the two-variable stationary systems have
polynomial coefficient encoding lengths. Prefix resource totals and
prefix endpoint costs also have polynomial encoding length. A polygon
described by `H` halfplanes can be processed by `O(H²)` stationary-face
systems and `O(H³)` rational arithmetic operations including feasibility
checks, a sufficient conservative bound. Combining this with (4)–(5)
proves polynomial bit complexity for fixed `t`. Rational attainment is
also a general fact for bounded rational QP; only the polynomial
structural reduction is the candidate contribution here. This completes
the proof of Theorem 1.

## 3. Consequences for joint relaxations and low-rank coupling

Retain the joint feature vector

\[
 \Phi(y,x)=(y,x_1,\ldots,x_n,y^2,x_1^2,\ldots,x_n^2,
                                      yx_1,\ldots,yx_n).
 \tag{12}
\]

Any rational support direction of this vector is exactly (3). If the
resource weights take at most `T` values in the entire block, then
`t <= T` for every direction. For fixed `T`, Theorem 1 is therefore a
polynomial-time exact linear-optimization oracle for the compact joint
hull `conv Phi(P)`, including arbitrary signed square coefficients.
For equal weights, `T=1` independently of the number of leaves.

Each supplied direction produces the explicit linear inequality

\[
 a_0+a_1m_y+a_2Y_{yy}+
       \sum_i(d_iY_{ii}+e_iY_{yi}+f_i m_i)\ \ge\ \min_P q.
 \tag{13}
\]

All such inequalities describe the hull by finite-dimensional
separation; compactness makes ordinary and closed convex hulls coincide.
This characterizes an exact convex relaxation through support queries,
not through a fixed finite SDP lift. This note does not give a practical
direction-discovery algorithm, a finite conic formulation, or a solver
speed claim. Exact support in one requested direction and complete
membership separation are distinct algorithmic contracts.

Affine-budget elimination also makes the connection to low-rank
interactions explicit. If `gamma != 0`, substitute
`y=(w^T x-beta)/gamma`. The quadratic part in the leaves becomes

\[
 D+\frac{a_2}{\gamma^2}ww^T+
                 \frac{we^T+ew^T}{2\gamma},\qquad D=\operatorname{Diag}(d).
 \tag{14}
\]

The correction has rank at most two and range contained in `span(w,e)`.
The remaining domain is the box intersected with the slab obtained from
`y in J`. Thus the result includes this specified diagonal-plus-rank-two
class with mixed diagonal signs and few resource types among its
nonpositive diagonals. It does not cover arbitrary diagonal-plus-rank-two
matrices: the factors and the slab must have the displayed common
structure. Positive-diagonal low-rank/multiplier methods are established
prior work; (14) is an interpretation, not an independent novelty claim.

## 4. Strict rational separation after PSD, affine RLT, and exact triples

This is an exact comparison against a specified strong baseline. It is
not a new budget-square inequality. Its fractional-cardinality moment
construction, including the Farkas closure argument below, adapts the
existing `results/spatial-bb-sdp-rlt-exponential-lower-bound.md`; the
stronger higher-order mechanism is also already present in the repository.

Take one center and eight leaves:

\[
 0\le y,x_i\le1,\qquad \sum_{i=1}^8x_i=3+y.
 \tag{15}
\]

The baseline retains all first and second moments and imposes:

1. the full Shor moment matrix `[1 m^T; m Y] >= 0`;
2. every degree-two product of box bound literals, including repetitions;
3. the budget at first moments and its product with every affine function;
4. the exact moment hull on every projection of (15) onto at most three
   original coordinates.

In fact every such three-coordinate projection is the full cube. For
three leaves, their sum lies in `[0,3]`; choose `y=0` and allocate the
remaining amount `3-sum` among five remaining leaves. For the center
and two leaves, the residual `3+y-x_i-x_j` is in `[1,4]` and fits in the
six remaining leaves. The same follows for smaller projections.

Define the rational moments

\[
 m_y=\tfrac12,\quad Y_{yy}=\tfrac14,\quad
 m_i=Y_{ii}=\tfrac7{16},\quad Y_{yi}=\tfrac7{32},\quad
 Y_{ij}=\tfrac5{32}\quad(i\ne j).
 \tag{16}
\]

**PSD.** The center has zero covariance and no covariance with a leaf.
The leaf covariance is

\[
 Y_{xx}-m_xm_x^T=\tfrac9{256}(8I-\mathbf1\mathbf1^T)\succeq0.
 \tag{17}
\]

The final matrix has eigenvalue zero on the all-ones vector and
`9/32` on its orthogonal complement. Together with the unit mass
coordinate this proves the full moment matrix is PSD.

**RLT and lifted budget.** Every bound-product expectation is nonnegative,
as is checked directly from (16). If `a=(-1,1,...,1)` in center-first
order, then `a^T m=3` and `Ya=3m`. Hence the expectation of
`(a^T z-3)h(z)` vanishes for every affine `h`. In particular the squared
budget equality holds. This is not a mean-only treatment of the row.

There is a useful stronger interpretation. Every affine inequality
`l(z)>=0` valid on (15) is a nonnegative combination of box bound
literals plus an unrestricted multiple of the budget equality, by
linear Farkas duality. Constant nonnegative terms can be absorbed using
`1=z_i+(1-z_i)`. Products of two such valid affine inequalities therefore
have nonnegative expectation: the bound-product terms are nonnegative,
and all terms containing the equality have zero expectation. Thus (16)
satisfies degree-two product RLT even after adding **every** redundant
valid affine inequality. This last assertion is a proof, not a sampled
numerical observation.

**Exact triple hulls.** For any three leaves, put probability `5/32` on
`000`, probability `1/8` on each of the three singleton patterns, and
probability `5/32` on each of the three two-one patterns. Put no mass on
`111`. These probabilities sum to one, give mean `7/16` at every leaf,
and give pair product `5/32`. Squares equal first moments. For a center
and two leaves, fix `y=1/2` and use leaf-pair probabilities

\[
 (p_{00},p_{10},p_{01},p_{11})=(9,9,9,5)/32.
 \tag{18}
\]

This realizes the required cross moments with the center. Thus every
exact projected triple hull is satisfied, including all valid
three-variable quadratic inequalities and their finite SDP formulations.

**Separating inequality.** For `sum_i x_i = 3+y` on the unit box,

\[
 \sum_i x_i^2\le3+y^2.
 \tag{19}
\]

For fixed total `3+y`, convexity of the sum of squares implies its
maximum is attained at a vertex of the box slice, with at most one
fractional coordinate. A maximizer has three ones and one coordinate
`y`; endpoints `y=0,1` obey the same formula. This proves (19).
It is the familiar concave-resource/budget envelope, not a claimed
new inequality. At (16), its linearization has slack

\[
 3+Y_{yy}-\sum_iY_{ii}=3+\tfrac14-\tfrac72=-\tfrac14.
 \tag{20}
\]

Consequently (19) cannot be a consequence of PSD, the stated exact
triple hulls, and all degree-two affine-product RLT on this domain.
It also cannot be just a previously omitted affine-nullspace square.
Those elementary PSD/RLT consequences are already included in the
baseline. The same comparison includes the named triple SOC and box
inequalities whenever they are valid for the exact triple hull.

There is no claimed comparison with higher-order dense or sparse SOS,
domain-aware global support cuts already present elsewhere, or all
quadratic intersection cuts. The example exposes a global budget effect
which proper small projected blocks do not see.

## 5. A sharpened support inequality with a nonzero interaction

Theorem 1 can sharpen a nonnegative quadratic beyond the zero lower
bound supplied by a familiar budget inequality and PSD squares.
On (15), let

\[
 q=3+y^2-\sum_{i=1}^8x_i^2+
   \tfrac12(x_1-\tfrac12y-\tfrac18)^2+
   \tfrac12(y-\tfrac12)^2.
 \tag{21}
\]

It is nonnegative by (19) and the two squares. Its exact minimum is
strictly positive:

\[
 \boxed{\min_{(15)}q=\tfrac1{160}.}
 \tag{22}
\]

Here is a short proof independent of the general arrangement algorithm.
For fixed `y`, every leaf-square coefficient in (21) is strictly negative:
`-1/2` at leaf 1 and `-1` elsewhere. A minimizing leaf vector is therefore
a vertex of the budget slice. Its fractional coordinate, if present,
is `y`, and the first term of (21) vanishes. The possible values of `x_1`
are `0,y,1`, all attainable for every `y in [0,1]` using the other seven
leaves. The three remaining unscaled functions

\[
 (x_1-\tfrac12y-\tfrac18)^2+(y-\tfrac12)^2
 \tag{23}
\]

have minima respectively `9/80`, `1/80`, and `25/80`, at
`y=7/20`, `9/20`, and `3/4`. Multiplication by `1/2` gives (22).
For example `y=x_1=9/20`, three other leaves one, and the rest zero
attains it. At `y=0,1`, the three cases merge where appropriate and
the same minima comparison remains valid.

In expanded support form, the exact valid inequality is

\[
 \frac{401}{128}-\frac7{16}m_y+\frac{13}{8}Y_{yy}
 -\frac12Y_{11}-\sum_{i=2}^8Y_{ii}
 -\frac12Y_{y1}-\frac18m_1\ \ge\ \frac1{160}.
 \tag{24}
\]

At (16), its left side is `-1/8`; the violation relative to its exact
right side is `-21/160`. This has a nonzero center–leaf product and an
exact positive support constant. It is a concrete, reviewable example
of the support construction. It does not establish novelty of (19),
or prove that (24) dominates every possible formulation augmented with
(19). The original witness already violates (19).

## 6. Limits, negative result, and practical scope

The type condition cannot be dropped for arbitrary nonpositive leaf
curvature. With an unused center, arbitrary positive integer weights,
and an integer budget `B`, consider

\[
 \min\{\sum_i x_i(1-x_i):0\le x\le1,\ \sum_iw_i x_i=B\}.
 \tag{25}
\]

Its value is nonnegative and is zero exactly when a subset of the
weights sums to `B`. For `0<=B<=sum w_i`, the continuous domain is
nonempty. Thus exact support with unrestricted resource types includes
SUBSET SUM. This standard reduction supplies an explicit reason for
retaining the resource-type assumption; it is not a new hardness theorem.
The obstruction uses only diagonal quadratics and one resource row.

Further boundaries are material:

- Arbitrary leaf–leaf interactions and two or more resource equalities
  are outside the theorem. The one-fractional-concave-leaf argument
  changes with additional rows, and the sorting proof no longer applies
  merely by counting their number.
- Normalizing unequal capacities generally changes resource weights.
  The number of types must be counted after normalizing each leaf to
  `[0,1]`. Equal resource coefficients with many different physical
  capacities need not yield one type.
- Exact polynomial arithmetic does not imply low wall-clock cost.
  The single-type count is favorable for small or moderate blocks;
  many nonpositive types make enumeration exponential. The convex-only
  branch has only a planar clipping arrangement, but that branch uses
  established resource-QP methods.
- Finite fixed-order SDP representability does not follow from an exact
  coefficient-dependent support oracle. No conclusion about the box
  paper's open four-vertex star/path cases follows.
- Additional valid model rows may be ignored to obtain a valid lower
  support bound, but then the result is support over the larger domain
  (1), not an exact optimum over those additional rows.
- Binary leaves are not imposed here. A continuous-domain support cut
  is valid for any MINLP feasible subset of (1), but the support value
  need not equal the mixed-integer optimum.

**Status distinctions.** Theorem 1, its feature-hull consequence, the
rank-two identity, and the rational comparisons have complete proofs
above and remain candidates pending independent review. The small
computations below corroborate the reduction, not its complexity proof.
No additional mathematical conjecture is needed for these statements.
External novelty and practical solver benefit remain unresolved research
questions, not claims supported by the checks.

## 7. Targeted computational checks and changed files

`check.py` uses Python standard-library `Fraction` arithmetic throughout.
It implements a small version of the planar reduction and compares its
exact optimum against independent exhaustive stationary-face enumeration
in the original variables. This check is intentionally exponential and
small on the independent side; it is not a solver implementation.

The 44 cases comprise four explicit degeneracy/structure cases, 24
seeded unit-weight cases, and 16 seeded cases with weights in `{1,2}`.
They have two to five leaves, positive/zero/negative leaf curvature,
mixed-sign bilinear terms, tied costs, endpoint-only feasible sets, and
possibly empty domains. The deterministic random seed is `20261026`.
The explicit nine-variable witness and the sharpened support calculation
are checked separately. The script verifies the covariance identity,
all bound products, all lifted-budget rows, and the displayed triple
atomic laws using rational arithmetic. The stronger all-valid-affine-RLT
and full projected-cube assertions are proved in §4, not tested by sampling.

Actual targeted verification command (run after each relevant script change):

```text
python research-20261026-joint-convexification/directions/quadratic-coupling/check.py
```

The final output was saved with this actual targeted command:

```text
python research-20261026-joint-convexification/directions/quadratic-coupling/check.py | tee research-20261026-joint-convexification/directions/quadratic-coupling/checks.log
```

Final observed output:

```text
44 exact comparisons against exhaustive original face stationarity passed; max arrangement cells=18, max candidate polygons=44.
Exact nine-variable witness: Shor PSD, bound RLT, lifted budget, all projected triple hulls; violation = -1/4
Sharpened nonzero-cross support: exact minimum = 1/160 ; witness evaluation = -1/8 ; violation = -21/160
```

An early version passed 28 unit-weight comparisons before the weighted
extension was added. Only the final 44-case output is evidence for the
weighted check. No project-wide verification or CI status/log inspection
was performed. Source reads used `cat`, `sed`, and targeted `rg` searches;
environment inspection found existing optional numerical libraries but
none is required or imported by the final check.

All new files are confined to this assigned directory:

- `research-20261026-joint-convexification/directions/quadratic-coupling/note.md`
- `research-20261026-joint-convexification/directions/quadratic-coupling/check.py`
- `research-20261026-joint-convexification/directions/quadratic-coupling/checks.log`

No existing research, solver source, root status file, or literature package
was modified. No commits were made.
