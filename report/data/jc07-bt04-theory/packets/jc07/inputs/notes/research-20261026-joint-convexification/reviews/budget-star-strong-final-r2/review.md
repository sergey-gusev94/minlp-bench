**Independent whole-claim review: budget-star oracle and stronger witness.**
26 October 2026. Assignment: `budget-star-strong-final-r2`.

**Verdict: PASS for mathematical correctness, with no blocking mathematical
finding.** The exact rational support theorem, its fixed-type bit-complexity
claim, the uniform feature-hull consequence, the structured rank-two identity,
the original baseline separation, the sharpened positive support value, and
the unrestricted-weight hardness boundary all survive this reconstruction.
The first review's added witness also passes: it satisfies full Shor PSD,
all degree-two products of valid affine inequalities, every lifted budget
equation, every exact coordinate-projection hull of size at most three,
**and** the extra budget-square row. Its sharpened support slack is
`-1/160`.

This is the requested **second other whole-claim review of the added
witness**, not a component or source-only audit. The added witness belongs to
`research-20261026-joint-convexification/reviews/budget-star-r1/review.md`;
its author cannot count as its reviewer. I checked the coverage of
`research-20261026-joint-convexification/reviews/budget-star-second-r1/review.md`:
it reviews the entire oracle proof, complexity and degeneracies, feature-hull
and rank-two consequences, hardness boundary, original examples, and the
section explicitly titled “First review's stronger witness, separately
reconstructed and accepted.” That supplies one other whole-claim review. This
report independently supplies the second. Neither that coverage statement
nor agreement between reports replaces the proofs below. Promotion remains
the parent's responsibility.

Mathematical validity and meaningful scope extension pass. Historical
priority remains unresolved. Sorting, vertex reduction, multiplier clipping,
parametric arrangements, rational polygon QP, and fractional-cardinality
moment obstructions are existing ingredients. This review establishes no
compact lift, implemented complete membership separator, low runtime, or
MINLP solver benefit.

**Inputs, independence, and scope.** The reviewed note is
`research-20261026-joint-convexification/directions/quadratic-coupling/note.md`,
SHA-256
`01c1542a6824518de5286affeefe2a12983348d355ffe5477aed390ef792491e`.
The frozen first review has SHA-256
`7768507d4dc3b4037b24c208cc0917d5f515e9f3a37730c271ba042b6db2c569`;
the frozen second review has SHA-256
`2a15150917b5cffd36325c9fde89a15e45a67ac0c9e62009214787582e914745`.
`input-hashes.sha256` records these, root `AGENTS.md`, and the author's
checker. `source-hashes.sha256` records 36 additional local source files.
Unchanged copies retain their repository-relative paths under `frozen/`.
The final targeted integrity check matched all 41 live inputs and all 41
frozen copies. These manifests identify this review's inputs, not a
repository-wide freeze.

I reconstructed the note before opening either earlier report for its
verdict or proof. A heading/keyword search of the first report located its
additional witness and exposed its asserted slacks; I then extracted only
that witness section as the additional assigned result. I derived its
covariance and atomic probabilities independently and saved the complete
reconstruction before reading the reports for coverage and objections.
`pre-verdict-reconstruction.md` records this ordering explicitly, including
the initial heading search, and was frozen with SHA-256
`dc6c849dd5dfec04bca8f08646d0242af96c9344f28236b961ad602a214fad51`.
I wrote my checker without importing either author's or earlier reviewers'
code; only after its successful run did I inspect the author's function
inventory and replay the frozen author checker. The mathematical proof,
rather than deference to a prior verdict, supports this report.

I followed root `AGENTS.md` and the supplied review instructions. All access
was within this repository, all writes were within this assigned directory,
and no child agents were created. There was no external browsing, download,
installation, other-project access, commit, solver integration, project-wide
verification, or CI status/log inspection. Source searches used scoped `rg`
and `rg --files`. No new research theorem is proposed for promotion here;
the arguments and diagnostic calculations below verify assigned claims.

**1. Accepted theorem and feasibility: PASS.** Let all data be rational,
`n>=1`, finite `L<=U`, and `w_i>0`. Write

\[
 P=\{(y,x):L\le y\le U,\quad 0\le x_i\le1,\quad
                  w^Tx=\beta+\gamma y\},
\]
\[
 q=a_0+a_1y+a_2y^2+
           \sum_i[d_ix_i^2+(e_iy+f_i)x_i].
\]

Set `C={i:d_i>0}`, `N={i:d_i<=0}`, `p=|C|`, `m=|N|`. Partition `N`
into classes `N_h` of identical normalized resource weight `v_h`, with
sizes `m_h`; let their number be `t`. The claim is exact rational minimum
and rational attainment, with polynomial **bit** complexity for every fixed
`t`. Convex-leaf resource weights may be arbitrary positive rationals.

Put `W=sum_i w_i`. The exact feasible center interval is

\[
 J=[L,U]\cap\{y:0\le\beta+\gamma y\le W\}.
\]

Necessity is immediate. For sufficiency, any total `s in [0,W]` is attained
by `x_i=s/W` for every leaf. Thus `J` is a rational closed interval or
empty. This includes negative, positive, and zero `gamma`, negative center
bounds, endpoint totals zero and `W`, and singleton intervals. When `J` is
nonempty, `P` is compact and `q` has a global minimum. No strict feasibility
is required. Zero/negative weights or unbounded variable intervals are not
covered by the theorem.

**2. One fractional nonpositive leaf and type sorting: PASS.** Fix a global
minimizer's `y,x_C`. On the remaining weighted box slice the objective is
concave because every `d_i<=0` on `N`. A concave function on a compact
polytope attains its minimum at some vertex: express a minimizer as a convex
combination of vertices, apply concavity, and use global minimality. Two
strictly fractional coordinates `i,j` admit a nonzero two-sided feasible
direction `(w_j,-w_i)` on those coordinates. Consequently a vertex has at
most one strictly fractional `N` coordinate. This is an existence statement
about a minimizer, not a binary restriction on convex leaves or every
minimizer. Zero curvature and a constant objective cause no exception.

When `m>0`, designate the fractional coordinate as `j`. An all-binary optimum
is covered by choosing any `j in N` and allowing its value to be zero or
one. For each type enumerate the count `k_h` of other leaves set to one.
Their endpoint cost is

\[
 c_i(y)=d_i+e_i y+f_i.
\]

Delete `j` before taking each sorted prefix. Exchanging a selected expensive
endpoint for an unselected cheaper one in the same type preserves the
budget because both weights are `v_h`; it leaves `y`, `x_j`, and `x_C`
unchanged. Its entire objective change is the endpoint-cost difference.
In particular, the residual budget available to the convex block depends
on the counts and `x_j`, but not on the identities exchanged within a
type. Conditional convex costs are therefore preserved, not ignored.
Ties permit any cheapest representative, using a fixed index rule for
identical affine costs. There are at most
`m*product_h(m_h+1)` exceptional/count choices. This is precisely where
equal resource types matter; sorting across unequal weights is unjustified.

**3. Convex-leaf response and multiplier bound: PASS.** With `y,x_N` fixed,
the convex block is a strictly convex separable quadratic resource problem.
For any real multiplier define

\[
 X_i(y,\lambda)=\operatorname{clip}_{[0,1]}
       \left(-\frac{e_i y+f_i+w_i\lambda}{2d_i}\right),\quad i\in C.
\]

This uniquely minimizes each scalar box Lagrangian. If its weighted total
equals the required residual, summing scalar optimality inequalities and
cancelling the equality multiplier proves global conditional optimality.
Strict convexity gives a unique primal block, even if multipliers are
nonunique.

Let `M_i=max_{y in J}|e_i y+f_i|`, computable at the two rational endpoints,
and use

\[
 B=1+\max_{i\in C}(M_i+2d_i)/w_i.
\]

At `lambda=-B`, every unclipped coordinate exceeds one; at `lambda=B`,
every one is negative. The weighted clipped response is continuous and
nonincreasing, so it attains every residual between zero and `sum_C w_i`
on `[-B,B]`. This proves existence at endpoint residuals and through
plateaus without a constraint qualification. It does not assume an exact
scalar Lagrangian dual for the full indefinite problem. If `C` is empty,
`lambda=0` is a dummy coordinate; retaining a bounded irrelevant multiplier
would produce the same minimum. Arbitrarily small rational positive
curvatures and weights are allowed; divisions affect encoding length rather
than requiring an iteration count proportional to their reciprocals.

**4. Common arrangement and exact polygon cover: PASS.** Partition
`J times [-B,B]` with the `2p` clipping lines

\[
 e_i y+f_i+w_i\lambda=0,-2d_i
\]

and all genuine within-type endpoint-cost crossings. The latter are vertical
rational lines; let their distinct number be `K<=binomial(m,2)`. Equal
constant functions need a tie convention, and nonzero constant differences
need no line. Removing an exceptional leaf creates no new crossing. Thus
one arrangement suffices for all choices of exception and counts.

Within each relative open region every convex response is a fixed rational
affine function and every endpoint order is fixed. There are at most

\[
 1+2p+K+\binom{2p}{2}+2pK
   =O\bigl(p^2+(p+1)(m^2+1)\bigr)=R
\]

regions: the vertical lines have no mutual intersections. Parallel,
coincident, or multiply intersecting lines only reduce the count.
Closed cells cover the rectangle. Clipped affine formulas agree on shared
boundaries. At a ranking boundary, adjacent prefixes still have the same
cheapest total cost and resource. At a multiple tie the chosen prefix need
not coincide coordinatewise with a previously chosen optimizer, but it
represents another optimizer with the same value. That is enough for the
cover argument. For a singleton `J`, use the induced multiplier-line
arrangement; a vertical ordering line containing the entire slice means
a tie, not an omitted region. Points at rectangle boundaries and cell
intersections need no perturbation or generic position assumption.

For a closed cell, exception `j`, and counts `k`, put each chosen binary
prefix at one, the other nonexceptional `N` coordinates at zero, and set

\[
 T=\frac{\beta+\gamma y-\sum_hv_h k_h
                   -\sum_{i\in C}w_i X_i(y,\lambda)}{w_j}.
\]

It is rational affine. Intersecting with `0<=T<=1` produces a compact
rational polygon, possibly empty, a segment, or a point. Substituting
`x_j=T` into `q` gives a rational quadratic. If `m=0`, impose the residual
equality `sum_C w_i X_i=beta+gamma y` instead; it can also cut a cell down
to a segment or a point.

Every resulting point is feasible for `P`, giving one direction of exactness.
Conversely, take a global minimizer, replace its `N` block by a minimizing
vertex and perform the within-type exchanges. It remains globally optimal.
Its convex block must solve its conditional resource problem, because
otherwise it could be improved while holding `y,x_N` fixed. The bounded
multiplier and a closed cell therefore represent it, with the tie
replacement just described if needed. The appropriate counts and exception
put an equally good point into one of the candidate polygons. Minimizing
all candidate quadratics is consequently exact in both directions.

**5. Singular polygon QP, rational attainment, and bit complexity: PASS.**
On a segment a quadratic minimizes at an endpoint or a feasible rational
derivative root; a constant segment reduces to its endpoints. A point
needs only evaluation. In full dimension, add the feasible interior
stationary point when the Hessian is nonsingular. At an interior minimum,
the gradient is zero and the Hessian is PSD. If it is singular, choose a
nonzero null vector `v`. The quadratic identity gives
`q(u+s*v)=q(u)` for every `s`; boundedness reaches the boundary with the
same minimum. Thus singular interior optima introduce no missing irrational
candidate. Boundary minimization reduces to the edge/point cases.

Equivalently, for halfplanes `Au<=b`, enumerate independent active subsets
of size at most two and nonsingular stationary-face systems

\[
 \begin{pmatrix}H&A_S^T\\ A_S&0\end{pmatrix}
 \binom{u}{\mu}=\binom{-c}{b_S}.
\]

Retain feasible primal solutions without filtering multiplier signs. A
minimum on a face of smallest possible dimension has positive definite
restricted Hessian on its nonzero tangent space; a null direction would
reach a smaller face with the same value. Independent active rows then
make this system nonsingular, including point faces. This handles redundant
rows, implicit equalities and lower-dimensional polygons. It is the
existing stationary-face argument, not a new quadratic-optimization lemma.

For `H` halfplanes, `O(H^2)` constant-order systems plus feasibility checks
give the note's conservative `O(H^3)` rational arithmetic bound. A cell
can keep the signs of the original polynomially many arrangement rows and
rectangle sides, plus two residual inequalities, so `H` is polynomial.
Line insertion also has polynomially many cells and rational sign tests.

The bit claim needs more than counting arithmetic operations. Here `J`,
`B`, cost-crossing locations, clipping rules, prefix totals and candidate
rows are explicit sums and bounded-degree products/ratios of input
rationals. Sums over polynomially many inputs have polynomial encoding
length: the bit length of a product of denominators is the sum of their
bit lengths. Substituted objective coefficients have bounded algebraic
degree, and intersections and stationary points use constant-order
determinants. Intermediate representations can be maintained with
polynomial bit length throughout; neither nested symbolic squaring nor
enumeration up to a numerical budget is needed. Exact sign and value
comparisons therefore have polynomial bit cost.

For `m>0`, at most `R*m*product_h(m_h+1)` polygon problems suffice. For
`m=0`, at most `R` suffice. For each fixed `t` these are polynomial counts;
the exponent depends on `t`. This is **XP in weight types**, not an FPT
claim and not polynomial exact optimization for general weights. The
classification `d_i<=0` includes zero curvature and depends on the supplied
support direction. The tests below are not a proof of this complexity bound.

**6. Feature hull, rank-two interpretation, and hardness: PASS.** The joint
vector contains `(y,x,y^2,(x_i^2)_i,(y*x_i)_i)`. Every rational linear
direction on it is a star quadratic of the displayed form. A fixed bound
`T` on the number of weight values among **all leaves** ensures `t<=T`
for every direction and hence a uniform polynomial exact rational
linear-optimization oracle for its compact convex hull. A bound only for
the current direction's nonpositive group is insufficient as a promise
over all other directions.

The feature image is compact, and its finite-dimensional convex hull is
compact. Its support halfspaces characterize it by ordinary separation.
Rational directions also suffice: perturb a strict real separating
direction slightly to a rational one, preserving the gap because the hull
is bounded. This mathematical characterization does not implement a
complete separator or choose useful support directions, and it gives no
fixed finite conic or semidefinite formulation.

For `gamma!=0`, direct substitution of `y=(w^T x-beta)/gamma` gives the
leaf quadratic matrix

\[
 D+\frac{a_2}{\gamma^2}ww^T+
                  \frac{we^T+ew^T}{2\gamma},\qquad D=\operatorname{Diag}(d).
\]

The correction's range lies in `span(w,e)` and has rank at most two. The
diagonal part can have growing rank and arbitrary signs. The common factor
`w` and the slab inherited from the center interval are essential; this
does not solve arbitrary diagonal-plus-rank-two QP. For `gamma=0` this
elimination is inapplicable, while the original oracle still works.

For unrestricted positive integer weights and an unused center, consider
`min sum_i x_i(1-x_i)` over `w^T x=B`, `0<=x<=1`, with integer
`0<=B<=W`. The domain is nonempty and compact. Every summand is
nonnegative and vanishes exactly at zero or one. The exact minimum is zero
if and only if a binary subset totals `B`. Thus general-weight exact support
includes SUBSET SUM. This standard reduction supports the claimed
unrestricted-type NP-hardness boundary, not a new hardness result, a strong
NP-hardness claim, or a statement that every tractable subclass needs few
types.

**7. Original strong-baseline witness: PASS jointly against all stated
constraints.** Here `0<=y,x_i<=1`, eight leaves, and

\[
 \sum_{i=1}^8x_i=3+y.
\]

Every projection onto at most three original coordinates is the full cube.
For three leaves of total `s in [0,3]`, set `y=0` and distribute `3-s`
among five remaining leaves. For a center and two leaves, residual
`3+y-x_i-x_j` lies in `[1,4]` and fits in the other six leaves. Smaller
projections follow. This proves which projected domains the triple
constraints actually use; it does not confuse a projected domain with a
fixed-coordinate fiber.

Take the note's moments

\[
 m_y=\tfrac12,\quad Y_{yy}=\tfrac14,\quad
 m_i=Y_{ii}=\tfrac7{16},\quad Y_{yi}=\tfrac7{32},\quad
 Y_{ij}=\tfrac5{32}\ (i\ne j).
\]

The center covariance row vanishes. The leaf covariance is
`(9/256)(8I-11^T)`. For any vector `v`,
`8*sum_i v_i^2-(sum_i v_i)^2>=0`, proving PSD. Its nonzero eigenvalue
is `9/32`. The mass-one Shor matrix is congruent to the block diagonal
matrix with blocks `1` and this covariance, proving full Shor PSD, including
the constant coordinate.

For `a=(-1,1,...,1)`, `a^T m=3` and `Ya=3m`. The center component of
the latter identity is `-1/4+8*(7/32)=3/2`; each leaf component is
`-7/32+7/16+7*(5/32)=21/16`. Therefore the budget times **every affine
function**, including the budget itself, has zero moment value.

For distinct leaves, the four literal-product expectations are
`(5,9,9,9)/32`, in the order `x_i*x_j`, `x_i*(1-x_j)`,
`(1-x_i)*x_j`, `(1-x_i)*(1-x_j)`. For a repeated leaf they are
`7/16,0,0,9/16`. Center repetitions have value `1/4`; center/leaf
products have values `7/32` or `9/32`. All are nonnegative, including
repeated literals.

For three leaves an atomic law puts `5/32` at `000`, `1/8` at each
singleton, `5/32` at each doubleton, and zero at `111`. The masses sum
to one and reproduce all means, squares and pair products. For a center
and two leaves, fix `y=1/2` and use pair probabilities
`(p00,p10,p01,p11)=(9,9,9,5)/32`. Thus all exact projected triple hulls,
and their smaller projections, hold at the same moment vector. It follows
that every quadratic inequality valid on any such projected cube is also
satisfied, regardless of the exact formulation chosen to represent it.

The claim about **all** valid-affine product RLT needs a proof, not an
enumeration. On this nonempty box slice, affine Farkas duality expresses
any valid affine slack as a nonnegative combination of bound literals,
possibly a nonnegative constant, plus an unrestricted multiple of
`a^T z-3`. A constant can be absorbed using `1=z_i+(1-z_i)`.
Expand the product of two such expressions. Bound-product terms have
nonnegative moment values; every term containing the equality is the
equality times an affine function and vanishes. Hence all these products
are satisfied. The baseline already includes affine-nullspace squares;
the separation does not exploit omission of the lifted resource row.

For fixed `y`, the convex sum of squares has a maximizing vertex on the
leaf box slice. Such a vertex has three ones and fractional coordinate
`y`, with the endpoints `y=0,1` giving three or four ones. Therefore

\[
 g:=3+y^2-\sum_i x_i^2\ge0.
\]

At the original moment vector,
`E[g]=3+1/4-8*(7/16)=-1/4`. This proves separation from the specified
PSD + lifted-budget + all affine-product-RLT + all exact projected-triple
baseline. The inequality is classical, and this finite example establishes
no new hierarchy degree or spatial branching lower bound.

**8. Sharpened nonzero-interaction support: PASS, including all branches
and endpoints.** The note's quadratic is

\[
 q=g+\tfrac12(x_1-\tfrac12y-\tfrac18)^2
           +\tfrac12(y-\tfrac12)^2.
\]

The leaf square coefficients are `-1/2` at leaf one and `-1` elsewhere.
For each fixed center a minimizing leaf vector can therefore be a
box-slice vertex, and the first leaf is `0,y,1`. Each possibility is
attainable for every `y in [0,1]` using the other seven leaves. At those
vertices `g=0`. Direct univariate quadratic minimization gives scaled
branch minimum/center pairs

\[
 (9/160,7/20),\qquad(1/160,9/20),\qquad(25/160,3/4).
\]

All centers lie inside the interval; endpoints are included in the same
branch minimization, where some vertex descriptions coincide. Thus
`min_P q=1/160`, attained with `y=x_1=9/20`, three other leaves one,
and the rest zero. Expansion gives exactly

\[
 E[q]=\frac{401}{128}-\frac7{16}m_y+\frac{13}{8}Y_{yy}
 -\frac12Y_{11}-\sum_{i=2}^8Y_{ii}
 -\frac12Y_{y1}-\frac18m_1.
\]

At the original witness, `E[q]=-1/8`; subtracting the exact right-hand
side gives support slack `-21/160`. This example does have a nonzero
center–leaf interaction and an exact positive support constant. Because
the original witness already violates `g>=0`, it alone does not prove
an improvement after adding that row.

**9. Added witness surviving the budget-square row: PASS.** Now take
deterministic moments at `y=1/2` and `x_1=3/8`. For the other seven
leaves `z=(x_2,...,x_8)` put

\[
 \mu=25/56,\quad Y_{z_i z_i}=199/448,\quad
 Y_{z_i z_j}=71/448\quad(i\ne j).
\]

Every mixed moment involving a deterministic coordinate is its value
times the other mean. In particular

\[
 Y_{yy}=1/4,\quad Y_{11}=9/64,\quad Y_{y1}=3/16,
 \quad Y_{yz_i}=25/112,\quad Y_{1z_i}=75/448.
\]

Subtracting `mu^2` from the diagonal and off-diagonal entries yields
`12/49` and `-2/49`, respectively. Hence the seven-leaf covariance is
`(2/49)(7I-11^T)` and all other covariance entries vanish. Cauchy–Schwarz,
or the Gram sum `(2/49)*sum_(i<j)(e_i-e_j)(e_i-e_j)^T`, proves full
Shor PSD. The leaf mean total is `3/8+7*(25/56)=7/2`; the equality
coefficient lies in the covariance kernel. Thus `a^T m=3` and `Ya=3m`
again, proving all budget-affine products jointly with PSD.

The exact three-`z` atomic law can be derived from its target moments.
Set `r=199/200` and allow only patterns with zero, one, or two entries
equal to `r`. If their masses are `p0`, `p1` per singleton and `p2` per
doubleton, pair matching forces `p2=(71/448)/r^2`; mean matching forces
`p1=(25/56)/r-2*p2`; unit mass forces `p0=1-3*p1-3*p2`. These are

\[
 p_0=37207/277207,\quad p_1=35625/277207,\quad
 p_2=44375/277207,
\]

with zero mass on `rrr`. They are nonnegative and sum correctly.
The square moment is `r*mu=199/448` and the pair moment is `71/448`.
Marginalizing this law and inserting deterministic `y,x_1` gives all other
coordinate projections of sizes one through three. Their atoms belong
to the relevant full cubes proved in paragraph 7, so each is an actual
projected-domain law with an extension to the original domain. The laws
need not be marginals of one common global measure; that stronger condition
is absent from the baseline.

Every bound-literal product involves at most two coordinates, so its
expectation is nonnegative under one of these actual laws. The same Farkas
expansion proves all products of every valid affine inequality. The checker
also enumerates all 324 ordered literal products and all 10 displayed
first/lifted-budget equations directly.

Finally,

\[
 E[g]=3+1/4-9/64-7(199/448)=0.
\]

Both additional square expectations vanish because their arguments are
zero at the deterministic center/first-leaf values. Therefore `E[q]=0`
and the support slack is `0-1/160=-1/160`. This establishes strict gain
over the specified baseline **after adding the particular budget-square
row**. It does not assert gain over every row-hull inequality, every global
quadratic cut, arbitrary quadratic intersection cuts, or a higher-order
SOS closure.

**10. Original-source comparison and contribution boundary.** Paths below
are relative to the repository root; fulltext page numbers refer to cached
`<!-- page N -->` markers, not assumed final publication pagination.
The relevant original contents were consulted directly, rather than
accepting an earlier review's citation as proof of nonoverlap.

- `research-20261003-convexification/document/star.tex`, domain paragraph,
  `thm:star`, and its proof, already gives all-sign rational star support
  with affine rows containing at most the center and one leaf. It explicitly
  excludes rows coupling distinct leaves. The inherited comparison in
  `research-20261002-convexification/literature/star-overlap.md` also
  treats box-star support as existing. The dense row is a genuine model
  extension beyond those statements, but scope difference does not establish
  priority.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/fulltext.md`,
  pages 1–4, especially Theorem 1 on page 4, gives forest box QP with
  `O(n^2)` arithmetic operations and comparisons. Its stated domain is a
  box. A dense resource row lies outside it; eliminating the center
  generally creates leaf interactions. Box-star tractability is not a
  contribution here.
- `research-20261003-convexification/document/polytope.tex`,
  `eq:face-system`, `thm:polytope` and proof, already establishes rational
  attainment, singular/implicit-equality coverage, and exact stationary-face
  enumeration. Its growing-dimensional cost can be exponential. The
  contribution candidate is the polynomial structural reduction with
  growing leaf count, not the polygon subroutine.
- `results/row-hull-separable-concave.md`, normalization, Proposition 1,
  Theorem 2 and its proof (lines 129–204), is a close omitted antecedent.
  It gives the one-fractional-item argument and a compact exact equal-width
  epigraph hull for arbitrary concave terms, identifying the classical
  constant-capacity single-node flow formulation. At fixed center with
  all leaves nonpositive and equal normalized weights, minimizing the
  leaf objective is already covered by that stronger formulation. A
  moving center and mixed curvature require additional reasoning; treating
  center-dependent formulation coefficients as constants would be invalid.
- `literature/papers/vavasis1992-approximation-algorithms-for-indefinite-quadratic/fulltext.md`,
  Section 3 on cached pages 8–11, gives exact potentially exponential
  piecewise-quadratic dynamic programming for nonconvex separable quadratic
  knapsack. Section 5 on pages 30–31, including Theorem 10, separates
  convex and concave variables, computes the convex resource profile
  exactly and combines it with a concave approximation. This is a direct
  methodological antecedent. Normalizing the resource coefficients to
  one leaves variable interval widths, so it does not remove the present
  normalized-weight condition. The inspected statements do not settle
  whether the precise moving-center, few-type theorem already appeared
  elsewhere.
- `literature/papers/kiwiel2008-breakpoint-searching-algorithms-for-the/fulltext.md`,
  pages 3–5, Section 2, Fact 2.1 and equations (2.1)–(2.7), establishes
  the convex clipped multiplier response, continuous piecewise-linear
  resource response, and possibly nonunique optimal multiplier interval.
  This cached artifact is dated December 30, 2002. The conditional convex
  mechanism is classical. `literature/papers/megiddo1993-linear-time-algorithms-for-some/fulltext.md`,
  pages 2–3, Section 2, also discusses fixed-resource-dimensional convex
  quadratic optimization and multiplier structure; its poor extraction
  is not used for any delicate formula or complexity comparison.
- `literature/papers/bemporad2002-the-explicit-linear-quadratic-regulator/fulltext.md`,
  Theorem 2 on page 6 and Theorem 4 on page 8, provides affine active-set
  responses and continuous piecewise-affine/piecewise-quadratic strongly
  convex parametric QP structure. It does not by itself give a polynomial
  bound on arbitrary active-set regions. The note supplies its own planar
  line count. `notes/bilevel-fixed-rank-quadratic-corollary.md` already
  uses closed fixed-dimensional clipping cells under positive-definite
  follower assumptions. The supplied surrogate-cell and fixed-resource
  methods in `results/bilevel-surrogate-screening-exact-optimization.md`
  and `results/bilevel-fixed-resource-accuracy-bit-algorithm.md`, statement
  and Sections 2–3, further limit claims of a new convex multiplier principle.
- `results/common-factor-fixed-linking-optimization.md`, Theorem 1,
  proof and “Special case: total-flow linking constraints,” already uses
  bounded-basis enumeration and cost ordering for bilinear common-factor
  sets without arbitrary leaf-square terms. Likewise
  `solver_improvements/consolidated/report/chapters/03-binary.tex`,
  “Forest and interaction-type count optimization,” uses cheapest unary
  prefixes conditional on binary type counts. The binary domain and its
  coefficient types differ. `13-binary-extensions.tex`,
  `sec:binary-extension-resource`, and
  `research-20261022-structural-oracles/theory/design.md`, scope and
  Sections 1–2, distinguish conditional binary surrogates from continuous
  original feasibility. Neither sorting nor conditional elimination is new.
- `results/spatial-bb-sdp-rlt-exponential-lower-bound.md`, its five
  verification steps and “What this does and does not cover,” already
  contains the fractional-total covariance, lifted equality and all-valid-
  affine-product closure used by the original witness. The stronger
  truncated-preordering mechanism appears in
  `results/spatial-bb-higher-sos-exponential-lower-bound.md`, Lemmas A–B.
  The current finite witnesses do not establish an additional hierarchy
  lower bound. `literature/papers/sherali2012-reduced-rlt-representations-for-nonconvex/fulltext.md`,
  pages 2–4, equation (2) and the discussion of `Aw^k-b*x_k=0`, explicitly
  includes repeated bound-factor products and lifted affine equalities.
  Omitting those standard rows would have been a weak baseline; they are
  included here.
- `literature/papers/kunisky2024-the-spectrum-of-the-grigorievlaurent/fulltext.md`,
  page 4, Theorems 1.2 and 1.4 and **Definition 1.3**, records the classical
  fractional-cardinality pseudomoment obstruction; this cached version is
  dated March 10, 2022. The note's label “Theorems 1.2–1.4” should say
  “Theorems 1.2 and 1.4 and Definition 1.3.”
  `literature/papers/grigoriev2001-complexity-of-positivstellensatz-proofs-for/fulltext.md`
  is an original antecedent with poor OCR; no precise new degree assertion
  in this report relies on that extraction.
- `literature/papers/monabbati2022-a-two-phase-method-for/fulltext.md`,
  pages 1–3, studies a PSD rank-one form `Q=qq^T`. Its `O(n log n)`
  subproblem claim omits the equality; the equality algorithm brackets
  a multiplier and solves to requested precision. It cannot be treated
  as exact rational arbitrary mixed-diagonal star support. Equally,
  low rank alone is much too broad a novelty description.
- `paper-box-quadratic-hulls/sections/02-setting.tex`, `set:disjoint`,
  distinguishes full moment hulls and signed/positive-loop hulls.
  `sections/01-introduction.tex` explicitly attributes the existing
  tetrahedral three-variable lift. `sections/07-graphs.tex`,
  `graph:small-components`, `graph:k4`, `graph:forest-submodular` and
  “The remaining path and star question,” separates finite-lift existence
  from box optimization. A coefficient-dependent support oracle with an
  extra resource row answers none of those open four-vertex lift questions.
- `paper-quadratic-aggregation/sections/01-setting.tex` studies strict
  quadratic systems; `sections/02-certificate.tex`, `thm:certificate`,
  assumes AHC, and `sections/08-four-aggregation.tex`, `thm:strict-four`,
  assumes three strict inequalities and PDLC. No such assumptions are
  established here, so counting resource rows or monomials cannot invoke
  those aggregation theorems. `paper-quadratic-intersection-cuts/sections/00-abstract.tex`
  studies free-set/corner benchmarks and distinguishes attainment from
  supremum equality. There is no demonstrated dominance over that family.
  `paper-sparse-sos/sections/02-setting.tex`, sparse structure, and
  `sections/06-recourse.tex`, `thm:affine-recourse`, concern sparse moments
  with private convex recourse and a qualified inverse-order bound;
  arbitrary mixed-curvature private leaves are a different model.
- `literature/papers/li2023-an-efficient-global-algorithm-for/paper.md`
  and `literature/papers/edirisinghe2017-tight-bounds-on-indefinite-separable/paper.md`
  both explicitly say `access: none`, `fulltext: none`, `status: unread`.
  These are relevant metadata-only knapsack comparators, not primary
  theorem text supporting clearance or duplication. No retrieval was
  attempted. Their missing full text remains a material priority gap.

The defensible contribution candidate is thus narrow: an exact polynomial
reduction for the moving-center, mixed-curvature star with one dense
resource equality, fixed normalized weight types among nonpositive leaves,
and arbitrary convex-leaf weights. The stronger witness demonstrates an
additional exact support cut beyond a jointly strong specified baseline
and the simple budget-square row. Neither statement establishes first
priority. The note should add the row-hull and Vavasis comparisons and
correct the Definition 1.3 citation before external presentation; these
are source-positioning corrections, not mathematical blockers.

**11. Independent exact checks and actual targeted commands.**
`independent_check.py` uses only standard-library `Fraction`, `dataclasses`,
`itertools`, and a seeded `Random`. Its reduced side actually splits
rational polygon cells by clipping and ordering lines, chooses affine
rules from relative interior samples, and minimizes the resulting planar
quadratics using vertices, edge derivative roots and nonsingular interior
stationarity. The reference independently enumerates box faces and
equality-constrained stationarity in the original variables. They share
the model's objective evaluator, rational linear-system primitive and
Python arithmetic; this is independent evidence about coverage and
substitution, not formal verification of those primitives. The reference
is intentionally exponential and small. It is a mathematical checker,
not solver integration.

There are 15 explicit cases and 40 seeded cases, seed `2026102609`, with
one through five leaves in the comparisons. They include both signs and
zero `gamma`, arbitrary rational weights, several nonpositive types,
arbitrary convex weights, singleton and empty center intervals, resource
endpoints, zero curvature, tied/crossing costs, duplicate clipping lines,
all-convex and all-nonpositive blocks, nonunique multipliers, constant
objectives and positive curvature denominators up to `2^53`. Eight direct
polygon checks cover empty, point, segment, nonsingular interior, singular
interior, constant, and concave boundary minima. Separate witness checks
verify exact covariance Gram identities, all ordered literal products,
all lifted-budget equations, all 129 projections of sizes one through
three and an explicit domain extension of every projected atom. The
eight-leaf sharp support is also independently minimized by the reduction
and checked against its three exact branches.

The actual final targeted checker command was:

```text
set -o pipefail
python -B research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/independent_check.py | tee research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/checks.log
```

It exited zero. Output:

```text
55 exact arrangement/original-face comparisons passed; empty=9, singleton-J=8, max cells=14, max feasible polygons=46, max result bits=19.
8 direct polygon checks passed: empty, point, segment, interior, singular, flat and concave cases.
Witness stronger=False: exact PSD Gram identity, 324 ordered literal products, 10 budget equations, 129 projected laws with atom extensions passed; minimum literal slack=0, budget slack=-1/4, sharp value=-1/8, sharp support slack=-21/160.
Witness stronger=True: exact PSD Gram identity, 324 ordered literal products, 10 budget equations, 129 projected laws with atom extensions passed; minimum literal slack=1/448, budget slack=0, sharp value=0, sharp support slack=-1/160.
Sharpened support: three exact branch minima=[(Fraction(9, 160), Fraction(7, 20)), (Fraction(1, 160), Fraction(9, 20)), (Fraction(5, 32), Fraction(3, 4))]; independent arrangement minimum=1/160, cells=2, feasible polygons=32.
```

The third branch `5/32` is the reduced form of `25/160`. The observed
19-bit result bound concerns these finite cases only. No numerical sample
establishes polynomial complexity, completeness, Farkas closure, or novelty.

After the independent check, I replayed the frozen author code, leaving
the live author directory untouched:

```text
set -o pipefail
python -B research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/frozen/research-20261026-joint-convexification/directions/quadratic-coupling/check.py | tee research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/author-replay.log
```

It exited zero and reproduced the note's 44 exact comparisons, maximum
18 cells and 44 candidate polygons, original slack `-1/4`, sharp minimum
`1/160`, original sharp evaluation `-1/8` and sharp slack `-21/160`.
This confirms its recorded output, not the general theorem. No previous
reviewer's checker was executed or imported.

The actual source-integrity command was:

```text
set -o pipefail
python -B research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/verify_inputs.py | tee research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/hash-checks.log
```

It exited zero and reported:

```text
input-hashes.sha256: 5 live inputs and 5 frozen copies OK
source-hashes.sha256: 36 live inputs and 36 frozen copies OK
pre-verdict-reconstruction.sha256: OK
```

Source discovery/read commands included scoped `rg --files -g AGENTS.md
research-20261026-joint-convexification`, targeted `rg -n` for the source
markers listed above, `cat AGENTS.md`, and `sed -n` excerpts from the note,
the two frozen reports, and the original sources. Initial discovery named
a nonexistent root `directions` directory and the not-yet-created assigned
directory; those `rg` calls reported exit 2. I corrected the paths and
created only the assigned directory. These were discovery errors, not
failed mathematical checks. All verification reported here is targeted
local work; no CI or project-wide result is claimed. `artifact-hashes.sha256`
records the final report and review-owned checking artifacts. From this
assigned directory, the final artifact check was
`sha256sum -c artifact-hashes.sha256`; all ten listed files passed.

**12. Recommendation and practical limits.** Retain the theorem and its
exact rational comparisons as mathematically accepted within their stated
scope. Count this report as the second other independent whole-claim
review for the added witness, with the witness author excluded. No
mathematical correction or author edit is required for that acceptance.
Add the close row-hull/Vavasis positioning and correct the citation label
before presenting a contribution externally; priority remains unresolved
under the repository-only evidence restriction.

The result is useful as an exact support-cut mechanism for a continuous
block with one shared state and one conservation/resource equality,
including mixed square signs and center–leaf interactions. Its claim to
being cheap is structural and conditional: region counts can be cubic
before count enumeration and polygon work, and the count factor grows
with the number of nonpositive weight types. Equal physical coefficients
do not ensure equal normalized weights when capacities differ. Additional
rows may be ignored for a valid lower bound, but exactness then concerns
the larger domain. Continuous support cuts remain valid for MINLP subsets
without yielding their integer optimum. Arbitrary leaf interactions,
multiple resource equalities, compact lifts, complete implemented
direction discovery and solver speed remain outside the accepted result.
This finishes the assigned review and does not start another research topic.
