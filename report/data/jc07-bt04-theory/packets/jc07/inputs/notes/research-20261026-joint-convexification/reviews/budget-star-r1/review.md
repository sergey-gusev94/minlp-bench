# Independent review of few-type budget-star quadratic support

26 October 2026. Reviewer assignment: `budget-star-r1`.

**Verdict: the stated optimization theorem passes this proof audit.** I found
no counterexample or blocking gap in the fractional-exception argument,
within-type sorting, multiplier-cell cover, polygon minimization, or polynomial
bit-complexity conclusion for fixed `t`. The feature-hull consequence and the
two separation examples also pass. Publication novelty remains unresolved.
The source audit needs closer comparison with the existing row-hull result
and indefinite separable quadratic-knapsack literature described below.

The review also gives a stronger rational witness for inequality (24): it
satisfies the stated baseline **and** the budget-square inequality (19), but
violates (24) by `1/160`. This is a proved supplementary observation, not a
novelty claim or a change to the author's theorem.

The reviewed note is
`research-20261026-joint-convexification/directions/quadratic-coupling/note.md`,
SHA-256
`01c1542a6824518de5286affeefe2a12983348d355ffe5477aed390ef792491e`.
`reviewed-note.md` is an unchanged snapshot in this directory. Line references
to the note refer to that version. I read root `AGENTS.md`; all source access
was within this repository. I used no internet, downloads, installations,
subagents, commits, solver changes, global verification, or CI inspection.
All review writes are confined to this directory.

**Precise theorem accepted by this review.** Let all coefficients below be
rational, `n >= 1`, `L <= U` finite, and `w_i > 0`. Define

\[
P=\{(y,x):L\le y\le U,\ 0\le x_i\le1,\
                    \sum_iw_ix_i=\beta+\gamma y\},
\]
\[
q=a_0+a_1y+a_2y^2+\sum_i[d_ix_i^2+(e_iy+f_i)x_i].
\]

Put `C={i:d_i>0}`, `N={i:d_i<=0}`, `p=|C|`, `m=|N|`, and partition `N`
into `t` classes `N_h` of identical normalized resource weight `v_h`, with
`m_h=|N_h|`. Feasibility is equivalent to nonemptiness of the rational interval

\[
J=[L,U]\cap\{y:0\le\beta+\gamma y\le W\},\qquad W=\sum_iw_i.
\]

If feasible, a rational global optimizer and the rational optimum are exactly
computable in time polynomial in the rational input encoding length for
every fixed `t`. This is an XP statement in `t`. For `m>0` there is a reduction
to at most

\[
R\,m\prod_h(m_h+1)
\]

quadratic minimizations on compact rational polygons of dimension at most two,
where

\[
R=O\bigl(p^2+(p+1)(m^2+1)\bigr).
\]

For `m=0`, at most `R` such problems suffice. Convex-leaf weights may be
arbitrary positive rationals and do not contribute to `t`. No strict
feasibility, distinct-cost, unique-multiplier, or nonsingular-Hessian
assumption is required. The sign classification depends on the supplied
objective. To obtain a polynomial oracle for *every* rational direction of
the full quadratic feature hull, a fixed bound on the number of weight types
among **all** leaves is sufficient. A bound only for the current direction's
nonpositive leaves is not a uniform promise over all directions. The note
makes this distinction correctly at lines 285–294.

**Independent proof reconstruction and adversarial checks.**

1. **Feasibility and the exceptional leaf.** The weighted image of `[0,1]^n`
   is the whole interval `[0,W]`, for example by taking `x_i=s/W` for every
   `i` at any desired total `s`. Thus the displayed formula for `J` is exact,
   including `gamma=0`, either sign of `gamma`, and singleton intervals.
   At a global minimum, fix `y` and `x_C`. The remaining feasible polytope is
   a box cut by one equality. Two strictly interior coordinates `i,j` permit
   the two-sided direction `(w_j,-w_i)` on those coordinates, so no vertex
   has more than one strictly interior coordinate. Since `d_i<=0` on `N`,
   the remaining objective is concave. If a minimizing point is a convex
   combination of vertices, concavity and global minimality force at least
   one vertex to attain the same minimum. Replacing the `N` coordinates by
   this vertex keeps the global minimum. This proves existence of a
   suitable minimizer; it does not assert that every minimizer has this
   form or that convex leaves are binary. Affine terms (`d_i=0`) cause no
   exception to this argument. See note lines 122–137.

2. **Endpoint sorting.** Choose the possible fractional coordinate `j in N`.
   If all nonpositive leaves are binary, choose any `j` and allow its value
   to be zero or one. For each class choose the number `k_h` of selected
   binary leaves outside `j`. Their costs are `c_i(y)=d_i+e_i y+f_i`, because
   the cost at zero is zero. Exchanging a selected and an unselected index
   in the same class preserves the resource amount exactly: their weights
   are both `v_h`. It leaves `y`, `x_C`, and `x_j` unchanged. Therefore an
   optimal selection consists of the `k_h` cheapest eligible costs.
   The exceptional index must be removed **before** taking this prefix.
   This is done correctly in the note. Equal endpoint costs are harmless:
   an exchange changes neither resource nor objective. A fixed tie-break
   selects one valid representative without excluding an optimal value.
   Costs need not have the same slopes or square coefficients within a
   class. Arbitrary unequal weights would invalidate this exchange, which
   explains the substantive role of the type assumption. See lines 138–155.

3. **Conditional convex minimization and the bounded multiplier.** Fix all
   nonpositive leaves and `y`. On the convex leaves the equality-constrained
   objective is strictly convex. For any real `lambda`, its box Lagrangian
   has the unique coordinatewise minimizers

   \[
   X_i(y,\lambda)=\operatorname{clip}_{[0,1]}
         \left(-\frac{e_i y+f_i+w_i\lambda}{2d_i}\right).
   \]

   If these coordinates have the required residual resource, scalar
   Lagrangian optimality and cancellation of the resource term show that
   they minimize the conditional primal problem. Conversely, write
   `M_i=max_{y in J}|e_i y+f_i|` and choose

   \[
   B=1+\max_{i\in C}(M_i+2d_i)/w_i,
   \]

   using `B=1` when `C` is empty. At `lambda=-B` all convex leaves are one,
   and at `lambda=B` they are zero. Their weighted sum is continuous, so
   the intermediate value theorem supplies a multiplier in this bounded
   interval for every feasible residual. This also handles extreme residuals
   and flat portions of the resource response. The multiplier need not be
   unique. No Slater argument is needed, and small rational `d_i>0` or `w_i>0`
   affects bit length rather than the number of cells. When `C` is empty,
   the multiplier may be fixed to zero or retained as an irrelevant bounded
   coordinate. See lines 157–185.

   The multiplier is being used only for this convex conditional problem.
   Dualizing the *entire* indefinite knapsack would not be justified. For
   example, `min sum_(i=1)^2 x_i(1-x_i)` with `sum x_i=1/2` and unit bounds
   has optimum `1/4`, while its scalar Lagrangian dual is zero: its dual
   objective is `2 min(0,lambda)-lambda/2`, maximized at zero. The note's
   exceptional-leaf enumeration avoids this classical duality-gap issue.

4. **One arrangement covers every exceptional/count choice.** Insert the
   `2p` clipping lines `e_i y+f_i+w_i lambda=0,-2d_i`, and each genuine
   endpoint-cost crossing within a class as a vertical line. Identically
   equal costs need no line. Let `K` be the number of distinct crossing
   lines; `K<=sum_h binomial(m_h,2)<=binomial(m,2)`. Every region has fixed
   affine formulas for the clipped coordinates and fixed eligible cost
   orders, including after any one index is deleted. Removing an index
   cannot create a new crossing. Thus the same arrangement works for all
   `j,k`, rather than multiplying the arrangement count by a new geometric
   enumeration for each case.

   Because the `K` lines are parallel, they have no pairwise intersections.
   Each has at most `2p` intersections with clipping lines. General line
   insertion therefore bounds the number of regions by

   \[
   1+2p+K+\binom{2p}{2}+2pK.
   \]

   Restricting to a rectangle, parallel lines, coincident lines, and multiple
   intersection points cannot increase this bound. It proves the stated
   order for `R`. If `J` is a singleton, restrict the arrangement to that
   line: there are at most `2p+1` closed intervals in `lambda`. A vertical
   ordering line coincident with the singleton center introduces ties,
   not an additional multiplier partition.

   Closures suffice. Across a clipping boundary the affine response formulas
   give identical coordinates. Across an ordering boundary the exchanged
   endpoint costs agree and their resource weights are equal. A prefix valid
   in an adjacent region remains optimal in cost on that boundary. Every
   point of the original rectangle belongs to a region closure; no separate
   enumeration of isolated intersections is needed in positive rectangle
   dimension. The induced lower-dimensional construction handles singleton
   `J`. See note lines 187–213.

5. **Candidate polygons cover a global optimum.** On a closed cell, fix
   `j,k` and its cheapest binary selections. Budget feasibility forces

   \[
   T=\frac{\beta+\gamma y-\sum_hv_hk_h-\sum_{i\in C}w_iX_i(y,\lambda)}{w_j}.
   \]

   This is affine on the cell. The conditions `0<=T<=1` cut out a compact
   rational polygon, possibly empty, a segment, or a point. Substitution
   gives a rational quadratic. For `m=0` impose the affine resource
   equality instead. Every point produced in either way is primal feasible.

   For the reverse inclusion, take a global minimizer, make the nonpositive
   leaves vertex-like as in step 1, and perform the within-type exchanges.
   The resulting feasible point still has the global minimum. Its convex
   coordinates must minimize their conditional resource problem; any
   strict improvement there would contradict global minimality. Step 3
   supplies a multiplier, and step 4 supplies a closed cell. The chosen
   exceptional index, counts, and sorted selections therefore give a
   candidate attaining the original minimum. Reoptimizing the convex leaves
   cannot invalidate the exceptional structure because their resource
   total is held fixed. This justifies the ordering of the operations in
   note lines 244–252.

6. **Rational polygon minimization, including singular cases.** On a segment,
   a quadratic minimizes at an endpoint or, when the quadratic coefficient
   is positive, its rational stationary point. On a two-dimensional polygon,
   add its vertices and the feasible interior stationary point when the
   Hessian is nonsingular. At an interior minimum the Hessian is PSD. If it
   is singular, a nonzero null direction has zero linear derivative as
   well, so the quadratic is constant along that entire line. Compactness
   lets a minimizer move to the boundary. Flat edges likewise reduce to
   endpoints. A point needs only evaluation. Hence a rational minimizing
   candidate always exists.

   Equivalently, for a polygon `Au<=b`, enumerate stationary-face systems
   \[
   \begin{pmatrix}H&A_S^T\\A_S&0\end{pmatrix}
   \binom{u}{\mu}=\binom{-c}{b_S},\qquad |S|\le2,
   \]
   retain nonsingular systems and feasible solutions, and compare values.
   A global minimizer on a minimum-dimensional containing face has positive
   definite Hessian on that face's tangent space; otherwise the preceding
   null-direction argument reaches a smaller face. Independent active rows
   then give a nonsingular system. This includes implicit equalities and
   degenerate polygons. It is precisely the already-established stationary
   face principle in
   `research-20261003-convexification/document/polytope.tex`,
   `thm:polytope`, not a new subroutine.

7. **Counts and bit complexity.** For `m>0`, the exact number of
   exceptional/count combinations before feasibility filtering is

   \[
   A=\sum_{h=1}^t m_h^2\prod_{g\ne h}(m_g+1)
     \le m\prod_h(m_h+1).
   \]

   For a given `j in N_h`, its own type has `m_h` allowed counts and the
   other types have `m_g+1`; there are `m_h` choices of that exceptional
   index. This proves the upper bound used in the note rather than assuming
   independent choices accidentally including `j` twice. If `m=0`, use one
   case. For fixed `t`, `A`, the arrangement size, and the number of input
   halfplanes per polygon are polynomial. For `H` halfplanes, there are
   `O(H^2)` systems of the preceding constant order and `O(H^3)` arithmetic
   work including feasibility checks.

   The endpoints of `J`, multiplier bound, response coefficients, crossing
   lines, prefix sums, polygon rows, and substituted quadratics are formed
   by polynomially many rational operations of bounded algebraic degree on
   the input coefficients. Sums of polynomially many input rationals have
   polynomial encoding length. Constant-order determinants and linear
   solves preserve polynomial encoding length. Exact sign tests and rational
   comparisons therefore have polynomial bit cost. The algorithm does not
   enumerate resource units up to a possibly enormous integer budget.
   No hidden numerical curvature margin or pseudopolynomial dependence is
   required. This completes the proof of the accepted theorem.

**Other claims in the note.** The identity obtained by eliminating the center
when `gamma!=0` is correct:

\[
D+\frac{a_2}{\gamma^2}ww^T+
                  \frac{we^T+ew^T}{2\gamma}.
\]

Its correction has range in `span(w,e)` and rank at most two. This is a
structured diagonal-plus-low-rank representation, not a fixed-rank guarantee
for the whole Hessian. The slab inherited from `L<=y<=U` and the shared
factor `w` are material. The note correctly avoids importing arbitrary
low-rank-QP tractability.

The SUBSET SUM boundary in (25) is also correct: each `x_i(1-x_i)` is
nonnegative on the unit interval and is zero exactly at its endpoints.
The compact feasible domain is nonempty for every `0<=B<=sum w_i`.
Thus the optimum is zero exactly for a binary subset with total `B`.
This establishes NP-hardness of the unrestricted-type exact problem. It
does not prove that few types are a necessary condition for every possible
tractable subclass. “The type condition cannot be dropped” is valid as a
statement about unrestricted positive weights in this entire model.

**Baseline separation audit.** The note's nine-variable witness at (16)
passes every specified condition. For the domain
`0<=y,x_i<=1`, `sum_(i=1)^8 x_i=3+y`, every projection onto at most three
coordinates is the full cube. For three leaves, set `y=0` and fill the other
five leaves with the residual in `[0,3]`. For the center and two leaves,
the other six leaves can fill a residual in `[1,4]`. Smaller projections
follow immediately.

For the original witness, the center covariance vanishes and the leaf
covariance is `(9/256)(8I-11^T)`. This is PSD, with nonzero eigenvalue
`9/32`. The first-moment row and all its degree-two products hold because,
for `a=(-1,1,...,1)`, `a^T m=3` and `Ma=3m`. The displayed triple law has
probabilities `5/32` at `000`, `1/8` at each singleton, and `5/32` at each
doubleton, and reproduces all the required means, squares, and pair products.
The center-plus-pair law is also correct.

The stronger affine-product-RLT interpretation is justified by polyhedral
Farkas duality. Every valid affine slack on this box slice is a nonnegative
constant plus a nonnegative combination of box slacks and an unrestricted
multiple of the equality. Products of two such slacks expand into
nonnegative bound-product expectations and terms containing the equality,
whose expectations vanish. Constants may instead be absorbed with
`1=z_i+(1-z_i)`. This argument includes the equality squared, because the
lifted equality is imposed against every affine function.

For fixed `y`, maximizing `sum x_i^2` on the row slice attains a vertex,
with three ones and one entry `y`. This proves the classical inequality
`sum x_i^2<=3+y^2`; the original witness violates it by `1/4`. The proof
does not establish any new hierarchy lower bound. Its moment construction
and Farkas closure already occur in
`results/spatial-bb-sdp-rlt-exponential-lower-bound.md`, lines 70–99 and
119–128. The note attributes this correctly.

For (21), all leaf square coefficients are negative, so a minimizing
leaf vector at fixed `y` can again be chosen at a row-slice vertex. Its `x_1` belongs to
`{0,y,1}`. The budget-square term vanishes on those vertices. The remaining
three branches, including the factor `1/2` in (21), attain

\[
(9/160,7/20),\quad(1/160,9/20),\quad(25/160,3/4)
\]

as `(minimum,center)` pairs. Every branch is attainable using the other
seven leaves. Therefore `min q=1/160`, attained with `y=x_1=9/20` and
three other leaves equal to one. The expanded coefficients of (24) are
correct. The original witness evaluates its left side to `-1/8`, hence
violates the support inequality by `21/160`. The note correctly says that
this particular witness already violates (19); it alone would not prove
a gain after adding (19).

**A stronger witness after adding the classical budget-square inequality.**
This supplementary construction proves that the positive support constant
in (24) gives a strict improvement even after adding (19) to the specified
baseline. It is not needed to repair any proof in the note.

Keep the same domain. Let the center and first leaf have deterministic
moments at

\[
y=1/2,\qquad x_1=3/8.
\]

For the other seven leaves, write `z=(x_2,...,x_8)` and set

\[
m_{z_i}=25/56,\qquad M_{z_i z_i}=199/448,\qquad
M_{z_i z_j}=71/448\quad(i\ne j).
\]

All moments involving `y` or `x_1` are their deterministic products with
the other means. In particular `M_yy=1/4`, `M_11=9/64`, `M_y1=3/16`,
`M_yz_i=25/112`, and `M_1z_i=75/448`.

The seven-leaf covariance is

\[
M_{zz}-m_zm_z^T=(2/49)(7I-11^T)\succeq0.
\]

The other covariance rows vanish. Thus the full Shor matrix is PSD.
The leaf total has mean `3/8+7(25/56)=7/2`, and the equality's coefficient
vector lies in the covariance kernel. Hence the resource equality and its
product with every affine function hold.

Here is an exact atomic law for every triple among the seven `z` variables.
Put `r=199/200` and `D=277207=7*199^2`. Assign probability

- `37207/D` to `(0,0,0)`;
- `35625/D` to each of `(r,0,0)`, `(0,r,0)`, `(0,0,r)`;
- `44375/D` to each of `(r,r,0)`, `(r,0,r)`, `(0,r,r)`;
- zero to `(r,r,r)`.

All probabilities are nonnegative and their numerators sum to `D`.
The mean of any coordinate is
`r*(35625+2*44375)/D=25/56`; its square moment is `r*(25/56)=199/448`;
and its pair moment is `r^2*(44375/D)=71/448`. Marginalizing this law
and fixing `y,x_1` to their displayed deterministic values gives valid
atomic laws for every other coordinate triple. Because all such coordinate
projections of the domain are cubes, every exact projected triple hull
is satisfied. These laws also verify every box bound-product moment,
including repeated literals. The preceding Farkas argument then gives
all degree-two products of every valid affine inequality on the domain.

The budget-square inequality is tight at these moments:

\[
3+M_{yy}-\sum_{i=1}^8M_{ii}
=3+1/4-9/64-7(199/448)=0.
\]

Both square terms added in (21) have zero expectation, because
`x_1-y/2-1/8=0` and `y-1/2=0` at the deterministic center/first-leaf
values. Consequently the left side of (24) is **zero**, below its exact
right side `1/160`. Thus (24) is not implied by the baseline plus (19).
This is a proved finite witness. It asserts no dominance over other
global inequalities or all classical row-hull inequalities.

**Source and duplication assessment.** The most defensible candidate
contribution is the polynomial reduction for a growing number of
mixed-curvature leaves with a fixed number of normalized nonpositive-leaf
resource types, with arbitrary convex-leaf weights. The elementary
ingredients and several substantial special cases are already known.

- `research-20261003-convexification/document/star.tex`, lines 11–17,
  32–83 (`thm:star`), gives exact all-sign support with rows involving the
  center and at most one leaf. It explicitly excludes the dense row here.
  `research-20261002-convexification/literature/star-overlap.md` already
  identifies box-star support as inherited. The additional dense resource
  row is a real scope extension, not a new box-star result.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/fulltext.md`,
  PDF pages 1–4, Theorem 1 at line 67, gives the forest box-QP result in
  `O(n^2)` arithmetic operations. Its box domain does not admit the dense
  row. Eliminating the center generally creates dense leaf interactions,
  so that transformation does not bring the present model back under its
  forest theorem.
- `research-20261003-convexification/document/polytope.tex`,
  `thm:polytope` and its proof, already gives rational attainment and exact
  stationary-face enumeration on any bounded rational polytope. The gain
  here is the polynomial reduction while leaf dimension grows, not exact
  rational QP solvability in a fixed dimension.
- `results/row-hull-separable-concave.md`, lines 26–75, 129–146 and
  Theorem 2 at lines 164–204, is a missing close internal comparator.
  Its equal-width row hull gives a compact exact formulation for arbitrary
  concave term epigraphs and credits the classical constant-capacity
  single-node flow polyhedron. For fixed center and all `d_i<=0`, minimizing
  the leaf objective with equal normalized weights is linear optimization
  over that already-known row hull. Thus the fixed-center equal-weight
  all-nonpositive case is covered by an existing, stronger formulation
  result. The present mixed-curvature, moving-center type reduction does
  not follow just by asserting the old formulation remains jointly valid
  when its coefficients depend on `y`; such an extension needs the proof
  above. Add this source before treating even the narrow contribution as
  a new algorithmic principle.
- `literature/papers/vavasis1992-approximation-algorithms-for-indefinite-quadratic/fulltext.md`,
  PDF pages 8–11 (lines 272–361), explicitly studies nonconvex separable
  quadratic knapsack, gives exact exponential-time piecewise-quadratic
  dynamic programming, and explains the arbitrary-capacity NP-hardness.
  PDF pages 30–31 (lines 1115–1171), Section 5 and Theorem 10, split convex
  and concave variables, compute the convex resource profile exactly,
  and combine it with an approximate concave profile. This is a direct
  methodological antecedent, absent from the note's source table.
  It does not state the present exact few-type theorem in the inspected
  passages. Its normalization to a unit-coefficient resource row retains
  arbitrary interval widths, so it does not make the few normalized types
  assumption vacuous. Do not confuse its negative-eigenvalue parameter
  with the resource-type parameter used here.
- `literature/papers/li2023-an-efficient-global-algorithm-for/paper.md`
  is metadata only (`access: none`, `fulltext: none`, `status: unread`).
  The local audit `literature/runs/2026-10-08-discopt-improve/run.md`,
  lines 91–95, records an abstract-level fixed-number-of-negative-diagonal
  terms result for indefinite separable quadratic knapsack. This is a
  different promise from an unbounded number of negative terms with few
  weights. However, without the article text I cannot exclude relevant
  special cases or overlapping enumeration arguments. It is a priority
  gap, not evidence either of duplication or of novelty.
- `literature/papers/edirisinghe2017-tight-bounds-on-indefinite-separable/paper.md`
  is also metadata only. Its title and local abstract-based record concern
  indefinite singly constrained separable QP and possible Lagrangian gaps;
  no theorem-level nonoverlap conclusion is warranted. The exact access
  boundary is recorded in
  `literature/runs/2026-10-08-loadband-prior-art/run.md`, lines 150–153.
- `literature/papers/kiwiel2008-breakpoint-searching-algorithms-for-the/fulltext.md`,
  cached PDF pages 3–5, Section 2, Fact 2.1, and lines 77–108, establishes
  the strictly convex clipped multiplier response and its possibly
  nonunique multiplier interval. Its cached source is the older report
  version, as the note already says. The convex conditional step is
  classical. `notes/bilevel-fixed-rank-quadratic-corollary.md`, lines 33–73,
  also already uses fixed-dimensional clipping arrangements with rational
  processing and degeneracy; it assumes a positive-definite follower.
- `literature/papers/monabbati2022-a-two-phase-method-for/fulltext.md`,
  PDF pages 1–3 (lines 9–67), treats a PSD rank-one quadratic knapsack
  with `Q=qq^T`. Its `O(n log n)` claim is for the box-only subproblem;
  the equality-constrained method brackets a multiplier and then optimizes
  to requested precision. It does not state exact rational mixed-diagonal
  support of the present form. Its page 3 also cites a broader single-index
  nonseparable-knapsack method, so the note is right to avoid novelty based
  merely on the words “rank one” or “knapsack.” The local purported 2007
  Sharkey report package is explicitly flagged as the wrong PDF in
  `literature/papers/sharkey2007-a-class-of-nonlinear-nonseparable/paper.md`,
  lines 18–28; do not use its `fulltext.md` as evidence for that theorem.
- `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and
  proof, already has bounded-basis/sorting optimization for common-factor
  bilinear sets with fixed linking-row count. Arbitrary leaf squares are
  absent there. `results/rank-one-low-rank-costs.md`, Theorems 1–2,
  supplies related projected-box and continuous-knapsack constructions,
  but for a different row/column margin and fractional-flow model.
- `research-20261008-discopt/rank-one/low-rank-objective-literature-audit.md`,
  lines 3–31 and 55–74, already distinguishes fixed whole-matrix rank,
  diagonal-minus-fixed-rank updates, and fixed negative inertia. Its model
  subtracts a PSD low-rank update on a box. The correction in (14) may be
  indefinite and the slab matters. It is a useful internal comparison,
  not a direct duplicate established by the audit.

This bounded repository-only review found no source that states the exact
full theorem above. It does not clear the theorem for a first-result claim.
The two missing full-text knapsack comparators remain missing under the
user's no-download restriction; no retrieval was attempted. No conjecture
is needed for the mathematical proof. Novelty and practical speed remain
uncertain rather than mathematically conjectured consequences.

**Practical relevance and limits.** The result supplies exact support cuts
for a model block with a shared continuous state and one conservation or
allocation equality. It can combine arbitrary signs of square terms and
center–leaf products without forcing convex leaves to bounds. Equal
normalized resource weights give a uniform oracle over the full feature
vector independently of leaf count. A continuous-domain support cut remains
valid for mixed-integer feasible subsets; it does not solve their integer
optimization problem. Additional rows may be omitted for a valid bound but
not for an exact optimum on the smaller model domain.

The theorem's polynomial enumeration can still be expensive. With both
curvature groups growing, the stated arrangement bound is cubic in total
leaf count, before multiplying by exceptional/count choices and polygon
work. Small exact checks establish no wall-clock advantage. In applications,
normalizing unequal capacities changes `w_i` to the physical resource
coefficient times capacity; equal physical units do not guarantee one type.
Neither a finite SDP lift, a complete implemented direction search, dominance
over higher-order SOS, nor a solver-speed claim follows. The note states
these limitations appropriately.

**Targeted checks actually run.** I wrote `independent_check.py` without
importing the author's `check.py`. Its reference enumerates original-variable
box faces, eliminates the resource equality, and solves the restricted
stationarity equations. The proposed reduction instead uses explicit
halfplane arrangements and planar stationary-face systems. They share basic
Fraction linear algebra and affine quadratic substitution; the independent
evidence concerns candidate coverage and mappings, not those primitives or
the complexity theorem.

The 34 comparisons comprise ten explicit boundary/degeneracy cases and 24
seeded rational cases with two through four leaves, seed `20261027`. They
include negative and singleton center intervals, negative `gamma`, genuine
rational unequal convex weights, resource weights in `{2/3,7/5}` among the
leaves with nonpositive square coefficients, tied
cost functions, a crossing exactly at a singleton center, all-affine and
constant objectives, a convex resource plateau, residual-zero feasibility,
and infeasible domains. Five cases are infeasible. Every exact optimum
agreed; the maximum observed counts were nine arrangement cells and 42
feasible candidate polygons. The script verifies the claimed conservative
cell and candidate bounds on those cases, but sampled counts do not prove
their general bounds.

It independently evaluates all three sharpened-support branches and checks
both the author's moment witness and the stronger witness above. For each
witness it verifies the exact covariance identity, every lifted-budget row,
all bound-product moments, and explicit atomic laws on all 129 coordinate
projections of sizes one through three. The projected-cube and all-valid-
affine-RLT assertions are proved above, not established by sampling.

Actual targeted command, run once for the comparison script and again after
adding the two moment-witness checks:

```text
python -B research-20261026-joint-convexification/reviews/budget-star-r1/independent_check.py > research-20261026-joint-convexification/reviews/budget-star-r1/checks.log
```

Both invocations exited zero. Final output includes:

```text
34 exact reduction/reference comparisons passed (5 infeasible); max cells=9, max candidates=42.
Sharpened support independently checked by 3 branches: min=1/160 at y=x1=9/20.
Exact moment witness strengthened=False: PSD covariance identity, lifted row, bound products, all 129 coordinate projections of sizes 1--3 passed; budget slack=-1/4, sharp support violation=-21/160.
Exact moment witness strengthened=True: PSD covariance identity, lifted row, bound products, all 129 coordinate projections of sizes 1--3 passed; budget slack=0, sharp support violation=-1/160.
```

The author's existing 44-case script was inspected but not rerun or modified.
It restricts the center to `[0,1]`; the new checks add arbitrary center
intervals and a different rational-weight distribution. Neither check set
is a project-wide verification or CI result. Source investigation used
targeted `rg`, `nl`, `sed`, and `cat` reads. `sha256sum` recorded the reviewed
version. No author edits are requested as a condition of mathematical
correctness. Before promoting the result, I recommend adding the close
row-hull/Vavasis comparisons and preserving explicit novelty uncertainty
for the unavailable Li/Edirisinghe sources. The stronger witness may be
used to sharpen the example's demonstrated baseline comparison.
