**Independent second mathematical review, 26 October 2026.** Assignment:
`budget-star-second-r1`. Repository: `/home/sgusev/repo/minlp-notes`.

**Verdict: PASS for mathematical correctness, with no blocking finding.**
Theorem 1, the uniform few-type feature-hull consequence, the structured
rank-two identity, the hardness boundary, and both original separation
examples survive this independent reconstruction. The fixed-type complexity
claim is polynomial **bit** complexity and is XP in the number of types.
The sorting does not omit conditional convex costs. The exceptional-leaf
enumeration covers zero curvature, all-binary optima, ties, and endpoints.
The bounded multiplier and closed-cell construction cover degenerate and
lower-dimensional domains. Rational polygon stationarity supplies the
claimed rational optimum and optimizer without a hidden genericity or
curvature-margin assumption.

I also independently verified the first review's supplementary stronger
witness. It satisfies the specified baseline **and** the classical
budget-square inequality, while violating the sharpened support inequality
by `1/160`. That supplementary construction belongs to the first review,
not to the author's current note or to this reviewer.

This is a correctness verdict, not a publication-priority or practical-speed
verdict. The close row-hull and indefinite-knapsack antecedents remain
material; two relevant local literature packages contain metadata only.
No mathematical conjecture is needed for the accepted statements. Novelty,
direction discovery, and solver benefit remain unresolved.

The reviewed note is
`research-20261026-joint-convexification/directions/quadratic-coupling/note.md`,
SHA-256
`01c1542a6824518de5286affeefe2a12983348d355ffe5477aed390ef792491e`.
`reviewed-note.md` is an unchanged snapshot. References to note lines below
refer to that 606-line version. The manifest `source-hashes.sha256` records
the source files used in this review.

I read root `AGENTS.md`. Before opening the first review I reconstructed
the full argument, wrote and ran a separate exact check, and saved
`pre-review-reconstruction.md`. Only then did I read
`reviews/budget-star-r1/review.md`. I neither imported nor inspected that
review's checking code. All access was to repository sources. All writes
were confined to this assigned directory. There were no subagents,
downloads, installations, commits, solver changes, global verification, or
CI status/log inspection.

**Precise accepted theorem.** Let all data be rational, `n>=1`,
`L<=U` finite, and `w_i>0`. Define

\[
P=\{(y,x):L\le y\le U,\quad 0\le x_i\le1,\quad
                 \sum_iw_ix_i=\beta+\gamma y\},
\]
\[
q(y,x)=a_0+a_1y+a_2y^2+
                  \sum_i[d_ix_i^2+(e_iy+f_i)x_i].
\]

Let `C={i:d_i>0}`, `N={i:d_i<=0}`, `p=|C|`, and `m=|N|`. Partition `N`
into `t` classes of equal resource weight `v_h`, of sizes `m_h`. These are
weights **after** normalizing each leaf box to `[0,1]`.

Feasibility is equivalent to nonemptiness of

\[
J=[L,U]\cap\{y:0\le\beta+\gamma y\le W\},\qquad W=\sum_iw_i.
\]

If feasible, the optimum and some attaining point are rational and exactly
computable. For fixed `t`, computation has polynomial complexity in the
binary encoding length of all input rational data. A construction uses

\[
R=O\bigl(p^2+(p+1)(m^2+1)\bigr)
\]

closed multiplier cells and, when `m>0`, at most

\[
R\,m\prod_{h=1}^t(m_h+1)
\]

quadratic minimizations on compact rational polygons of dimension at most
two. When `m=0`, at most `R` polygon problems suffice. Convex-leaf weights
are arbitrary positive rationals and do not contribute to `t`. Empty
domains, either sign or zero value of `gamma`, singleton `J`, repeated
clipping lines, tied costs, zero curvature, nonunique multipliers, and
singular polygon Hessians are allowed. See note lines 55–120.

Here is the complete proof reconstruction and the specific objections I
tested against it.

1. **Feasibility and a fractional exception.** Every `s` in `[0,W]` is
   achievable, for example with `x_i=s/W` for every leaf. Thus the formula
   for `J` is sufficient as well as necessary, including `gamma=0`.
   Compactness then supplies a global minimum.

   At a global minimizer fix `y,x_C`. The remaining feasible set is a
   compact weighted box slice. If two coordinates `x_i,x_j` are strictly
   between their bounds, the direction with entries `(w_j,-w_i)` preserves
   the resource equality and allows a small move of either sign. Hence a
   vertex has at most one strictly fractional coordinate. The objective
   restricted to `N` is concave, including affine leaves. Expressing a
   minimizing point as a convex combination of vertices and applying
   concavity shows that a minimizing vertex exists. Replacing the `N`
   coordinates by this vertex preserves global optimality. This proves
   existence of a useful minimizer, without asserting that all minimizers
   have this form. See note lines 122–137.

   If there is a fractional coordinate, designate it `j`. Otherwise any
   `j in N` is allowed and its value is permitted to be zero or one.
   When `N` is empty the separate equality-only construction applies.
   Thus all-binary optima and affine or constant objectives are covered.

2. **Sorting preserves the full conditional convex cost.** For fixed
   `y,j` and per-type binary counts `k_h`, the eligible endpoint costs are
   `c_i(y)=d_i+e_i*y+f_i`, with `j` removed before taking a prefix. Swap a
   selected index with an unselected cheaper index in the same type.
   Both weights equal `v_h`, so the swap preserves the resource exactly.
   It also leaves `x_j` and every `x_C` coordinate unchanged. Its objective
   change is precisely the endpoint-cost difference.

   More explicitly, for these fixed counts and fixed `x_j`, the convex
   conditional resource is
   `beta+gamma*y-sum_h(v_h*k_h)-w_j*x_j`. It contains no identity of a
   selected equal-weight binary leaf. Therefore both the feasible convex
   slice and its optimized value stay unchanged under the swap. The
   potentially substantial dependence of that optimized value on the
   counts and on `x_j` is retained in the subsequent polygon optimization;
   it is not discarded by the sorting rule. See lines 138–155 and 221–231.

   Ties change neither cost nor resource. An optimal representative can
   use a fixed tie order. This sorting argument would fail across unequal
   weights, which is why types must encode normalized resource weights.
   The exact exceptional/count total is

   \[
   A=\sum_h m_h^2\prod_{g\ne h}(m_g+1)
       \le m\prod_h(m_h+1).
   \]

   For `j` in type `h` there are `m_h` counts in its own type, `m_g+1`
   in every other type, and `m_h` choices of `j`. No fractional leaf is
   inadvertently counted as one of the binary prefix elements.

3. **The multiplier is bounded even at resource endpoints.** For `i in C`,
   put `r_i(y)=e_i*y+f_i` and

   \[
   X_i(y,\lambda)=\operatorname{clip}_{[0,1]}
                  (-(r_i(y)+w_i\lambda)/(2d_i)).
   \]

   Every coordinate minimizes its strictly convex scalar Lagrangian.
   Whenever the weighted response has the required residual resource,
   comparing with any feasible convex vector cancels the multiplier term
   and proves primal optimality. Strict convexity gives a unique primal
   vector, not necessarily a unique multiplier.

   Let `M_i=max_{y in J}|r_i(y)|`, attained at a rational endpoint, and
   `B=1+max_{i in C}(M_i+2*d_i)/w_i`. At `lambda=-B` the unclipped value
   exceeds one for every convex leaf. At `lambda=B` it is negative.
   The weighted clipped sum is continuous between the full convex total
   and zero, so every feasible residual is represented. This proves
   existence directly even when all convex leaves are forced to bounds,
   a response has a plateau, or no strictly feasible conditional vector
   exists. If `C` is empty, set the irrelevant multiplier to zero; retaining
   it as a bounded dummy coordinate gives the same optimum. See note
   lines 157–185.

   Only the convex conditional problem is dualized. No exact scalar
   Lagrangian dual for the indefinite full resource problem is assumed.

4. **Closed cells cover intersections, bounds, and ties.** The clipping
   formulas change only across `2p` rational lines in `(y,lambda)`. Binary
   orders change only at genuine within-type endpoint-cost crossings,
   which are vertical rational lines. Let their number be `K`; then
   `K<=sum_h binomial(m_h,2)<=binomial(m,2)`. Identically tied costs need
   only an index convention. Deleting the chosen exceptional index creates
   no new crossing, so a common arrangement works for all choices.

   The `K` vertical lines do not intersect each other. Inserting the other
   `2p` lines gives at most

   \[
   1+2p+K+\binom{2p}{2}+2pK
   \]

   regions. Restricting to `J times [-B,B]`, coincidences, parallel lines,
   and multiple intersections do not increase this count.

   For nondegenerate `J`, every point of the closed rectangle belongs to
   the closure of a full-dimensional relative region. Clipped affine
   formulas agree on their boundaries. At an ordering boundary a region's
   selected prefix is still cheapest, since any exchanged costs there
   are equal. At a multiple tie, that prefix need not match an arbitrary
   tie-broken optimizer coordinate by coordinate; it has identical cost
   and resource, giving another optimizer represented in the cell. This
   value-preserving representative is sufficient for exact optimization.
   No separate arrangement vertex or open-boundary optimum is missed.

   If `J={y0}`, use the induced arrangement in `lambda`, with at most
   `2p+1` intervals and their endpoints. A vertical sorting line containing
   that entire slice imposes a tie, not a missing two-dimensional region.
   The dummy-multiplier case is harmless as well. See lines 187–213.

5. **Polygon reduction is exact in both directions.** On a closed cell
   choose the exceptional coordinate and counts, and use its cheapest
   eligible endpoint selections. Set

   \[
   T(y,\lambda)=\frac{\beta+\gamma y-\sum_hv_hk_h
                         -\sum_{i\in C}w_iX_i(y,\lambda)}{w_j}.
   \]

   This is rational affine. Intersecting the compact cell with `0<=T<=1`
   gives a compact rational polygon, allowing empty sets, segments, and
   points. Substituting `x_j=T` and the other affine coordinate formulas
   into `q` gives a rational quadratic. If `m=0`, impose instead
   `sum_C w_i*X_i=beta+gamma*y`; an equality may be represented by its
   two inequality sides. Every candidate maps to a feasible original
   point, so no candidate can improve upon the true minimum.

   Conversely, take a global minimizer, use step 1 on its `N` coordinates,
   and apply the exchanges from step 2. The resulting convex vector must
   minimize its conditional problem: a strict improvement there would
   improve the original feasible point. Step 3 supplies a bounded
   multiplier; step 4 supplies a closed cell and, when needed, an equal-cost
   tied-prefix representative. This point belongs to the corresponding
   polygon and has the global minimum. Thus the least polygon value is
   exactly the original optimum. See lines 215–252.

6. **Singular stationarity and bit lengths.** On a polygon with `H`
   halfplanes, enumerate independent active subsets of size at most two
   and their stationary-face systems. With quadratic Hessian `G`, linear
   term `c`, and active equalities `A_S*u=b_S`, these systems are

   \[
   \begin{pmatrix}G&A_S^T\\A_S&0\end{pmatrix}
   \binom{u}{\mu}=\binom{-c}{b_S}.
   \]

   Retain nonsingular systems whose primal point satisfies every halfplane.
   Multipliers need no sign filter for this face-stationarity enumeration.
   A point, segment, or polygon with implicit equalities is covered by an
   independent subset spanning the relevant active row space.

   To prove completeness, choose a global minimum whose containing face
   has the least possible dimension. On that face's tangent space the
   quadratic has zero first derivative and PSD Hessian. A nonzero null
   direction would make its objective constant along a line through the
   minimizer; compactness reaches a smaller face with the same minimum,
   a contradiction. Thus the restricted Hessian is positive definite
   unless the face is a point, and independent active rows give a
   nonsingular stationary system. This also proves the simpler
   vertex/edge/interior prescription in the note. Flat edges reduce to
   endpoints. See lines 254–265 and the already-proved
   `research-20261003-convexification/document/polytope.tex`,
   `thm:polytope` and `eq:face-system`.

   The systems have order at most four. There are `O(H^2)` systems and
   `O(H^3)` rational arithmetic work including full feasibility checks.
   Each cell can retain the signs of the original `2p+K` arrangement lines
   and rectangle sides, plus at most two resource inequalities, so `H`
   is polynomial in input size.

   A rational-arithmetic operation count alone would not suffice to
   establish bit complexity. Here the explicit formulas supply the missing
   control: endpoints of `J`, `B`, line coefficients and intersections,
   clipped formulas, and prefix totals are ratios and sums of polynomially
   many input rationals of bounded algebraic degree. Quadratic substitution
   uses only products of at most two affine coordinates times an original
   coefficient. Denominators of these sums can be bounded by products of
   polynomially many polynomial-length denominators, whose **bit lengths**
   add. Stationary candidates use constant-order determinants. Therefore
   all candidate coordinates, values, and comparison operands have
   polynomial encoding lengths. Arbitrarily small positive `d_i` or `w_i`
   enlarges a rational encoding, without introducing a dependence on its
   reciprocal as an iteration count. For fixed `t`, multiplying the
   polynomial region and count totals proves polynomial bit complexity.
   It does not give an FPT bound or a strong practical runtime claim.

**Consequences and boundaries.** With
`Phi=(y,x,y^2,(x_i^2)_i,(y*x_i)_i)`, every rational linear objective on the
feature vector is exactly one of the above star quadratics. If at most
`T` resource weights occur among **all** leaves, then every direction
satisfies `t<=T`; fixed `T` supplies a uniform polynomial exact
linear-optimization oracle for `conv Phi(P)`. A bound just on the current
direction's nonpositive leaves is not a uniform promise over other
directions. The note makes the distinction correctly at lines 280–311.
The image is compact and its finite-dimensional convex hull is compact.
Support inequalities characterize that hull; rational directions suffice
by approximating a strictly separating direction while preserving its
positive gap. This does not itself implement direction discovery, exact
membership separation, or a fixed finite conic lift.

For `gamma!=0`, substituting `y=(w^T*x-beta)/gamma` gives leaf quadratic
matrix

\[
D+\frac{a_2}{\gamma^2}ww^T+
                    \frac{we^T+ew^T}{2\gamma},\qquad D=\operatorname{Diag}(d).
\]

The correction has rank at most two and range within `span(w,e)`. The
remaining slab from `y in J`, the shared factor `w`, and the mixed diagonal
conditions matter; this proves no theorem for arbitrary rank-two updates.
The identity in note lines 313–330 is correct.

For arbitrary positive integer resource weights, unused center, and
`0<=B<=sum_i w_i`, the domain `sum_i w_i*x_i=B` is nonempty and compact.
The nonnegative objective `sum_i x_i*(1-x_i)` has minimum zero exactly when
a binary subset totals `B`. Thus unrestricted-type exact support includes
SUBSET SUM. This supports the stated NP-hardness boundary, not a claim
that every tractable subclass must have few weight types. See lines
502–518. Additional resource rows, arbitrary leaf–leaf interactions,
integer optimum claims, and solver speed claims remain outside the result.

**Original strong-baseline witness: exact audit.** For
`0<=y,x_i<=1`, `sum_(i=1)^8 x_i=3+y`, every projection onto at most three
original coordinates is a full cube. Three fixed leaves leave a residual
in `[0,3]` with `y=0`, fillable by the other five leaves. A fixed center
and two leaves leave a residual `3+y-x_i-x_j` in `[1,4]`, fillable by six
leaves. Smaller projections follow by projection of these cubes. This
validates the exact projected domain used at note lines 340–359.

The moments are `m_y=1/2`, `Y_yy=1/4`, `m_i=Y_ii=7/16`,
`Y_yi=7/32`, `Y_ij=5/32` for distinct leaves. Their covariance has zero
center row and column and leaf block

\[
\frac9{256}(8I-\mathbf1\mathbf1^T)
 =\frac9{256}\sum_{i<j}(e_i-e_j)(e_i-e_j)^T\succeq0.
\]

Congruence of the mass-one moment matrix with `diag(1,covariance)` proves
full Shor PSD. The nonzero leaf eigenvalue is `9/32`; the mass coordinate
is retained, not omitted. For `a=(-1,1,...,1)`, direct calculation gives
`a^T*m=3` and `Y*a=3*m`. Hence the budget times every affine function,
including its own square, has zero expectation.

All ordered products of bound literals, including repetitions, are
nonnegative. For two distinct leaves the four slacks are
`(5,9,9,9)/32`; same-leaf slacks are `7/16,0,0,9/16`. Center repetitions
are all `1/4`. Products involving the center and one leaf have slacks
`7/32` or `9/32` in the corresponding literal order. These exhaust the
324 ordered products of the 18 literals.

For any affine slack valid on this nonempty bounded box slice, linear
Farkas duality writes it as a nonnegative combination of bound slacks,
a nonnegative constant, and an unrestricted multiple of the equality.
The constant can be absorbed using `1=z_i+(1-z_i)`. Expanding a product
of two valid affine slacks then leaves nonnegative bound-product terms
and terms containing the equality. The latter have zero expectation
because their other factor is affine. This proves the stronger closure
under **every** degree-two product of valid affine inequalities; the
finite computational check does not purport to enumerate that closure.

For three leaves the atomic probabilities are `5/32` at `000`, `1/8`
at each singleton, `5/32` at each doubleton, and zero at `111`. Each
coordinate has mean and square `7/16`, and each pair has product `5/32`.
For the center and two leaves, fixing `y=1/2` and assigning leaf-pair
probabilities `(9,9,9,5)/32` realizes every required moment, including
the center cross moments. These are actual distributions on the relevant
full-cube projections, so they satisfy every valid projected quadratic
inequality and any exact formulation of those projected hulls. A common
global distribution is not required by this baseline. Indeed, the
incompatible global distribution is what the separating inequality detects.

For fixed `y`, the maximum of `sum_i x_i^2` is attained at a box-slice
vertex. Such a vertex has three ones and one fractional entry `y`,
with endpoint cases understood, proving `sum_i x_i^2<=3+y^2`. The
displayed witness gives slack `-1/4`. Thus the support inequality is
strictly stronger than the baseline consisting of full Shor PSD, all
affine-product RLT, lifted budget equations, and every exact projected
hull on at most three original coordinates. This proof includes those
specific conditions jointly, rather than checking each against a different
witness. See note lines 361–439. Higher-order SOS or unrestricted global
cut dominance is not established.

**Sharpened objective.** For the objective at note (21), all leaf-square
coefficients are strictly negative (`-1/2` at leaf 1 and `-1` elsewhere).
For fixed center, a minimizing leaf vector can therefore be a box-slice
vertex. Its first leaf is `0`, `y`, or `1`, all attainable for every
`y in [0,1]`; the budget-square term is zero at these vertices. The three
scaled residual square objectives have minimum/center pairs

\[
(9/160,7/20),\qquad(1/160,9/20),\qquad(25/160,3/4).
\]

Consequently the exact minimum is `1/160`, attained with `y=x_1=9/20`,
three other leaves one, and the remainder zero. The expanded inequality
at (24) is correct. The original witness evaluates its left side to
`-1/8`, giving slack `-21/160` relative to the exact support constant.
That witness already violates the simpler budget-square inequality;
the original note correctly limits the comparison at lines 495–500.

**First review's stronger witness, separately reconstructed and accepted.**
Fix deterministic moments at `y=1/2`, `x_1=3/8`. For the other seven
leaves `z=(x_2,...,x_8)`, set

\[
m_{z_i}=25/56,\quad Y_{z_i z_i}=199/448,\quad
Y_{z_i z_j}=71/448\quad(i\ne j).
\]

All mixed moments involving `y` or `x_1` are their deterministic values
times the other means. The covariance is zero on those two coordinates
and `(2/49)*(7I-11^T)` on the other seven. The pair-difference Gram
decomposition again proves PSD. The total leaf mean is `7/2`, and direct
evaluation gives `a^T*m=3`, `Y*a=3*m`, proving all affine budget products.

Let `r=199/200` and `D=277207=7*199^2`. A three-`z` law assigns
`37207/D` to `000`, `35625/D` to each pattern with one entry `r`,
`44375/D` to each pattern with two entries `r`, and zero to `rrr`.
Its probabilities sum to one, its mean is `25/56`, its square moment
is `r*(25/56)=199/448`, and its pair moment is `71/448`.
Marginalize this law and insert the deterministic `y,x_1` values for
all other projections. This realizes all 129 coordinate projections of
sizes one through three on their cubes. It proves bound-product
nonnegativity as well; I also checked all 324 products directly.
Farkas closure then gives all valid affine-product RLT just as above.

At these moments

\[
3+Y_{yy}-\sum_iY_{ii}=3+1/4-9/64-7(199/448)=0.
\]

Both added square expectations in (21) are also zero because
`x_1-y/2-1/8=0` and `y-1/2=0` at their deterministic values. The left
side of (24) is therefore zero, violating its exact positive lower bound
by `1/160`. This proves a strict improvement over the specified baseline
**after also adding (19)**. It does not establish dominance over every
classical row-hull inequality or another unrestricted global closure.

**Local prior-work boundary.** The first-review comparison identified two
close sources omitted from the note's table. I opened their actual local
contents before accepting those comparisons:

- `results/row-hull-separable-concave.md`, lines 26–75, 129–146,
  and Theorem 2 at lines 164–204, already contains the vertex argument
  and a compact exact equal-width row hull for arbitrary concave epigraph
  terms. It explicitly attributes the equal-width formulation to the
  classical constant-capacity single-node flow polyhedron. For fixed
  center and all-nonpositive equal-weight leaves, this is a stronger
  formulation antecedent. The moving-center mixed-curvature oracle does
  not follow by simply treating its center-dependent parameters as
  constants; the reduction proved above is still required.
- `literature/papers/vavasis1992-approximation-algorithms-for-indefinite-quadratic/fulltext.md`,
  Section 3, extracted lines 272–361 (cached PDF pages 8–11), treats
  exact nonconvex separable quadratic-knapsack dynamic programming and
  its potentially exponential number of pieces. Section 5, lines
  1115–1171 (pages 30–31), explicitly separates convex and concave
  variables, computes the convex resource profile exactly, and combines
  it with a concave approximation. This is a direct methodological
  antecedent. The inspected text does not state this exact few-type,
  moving-center theorem. Its unit resource-coefficient normalization
  retains variable interval widths, so it does not eliminate the present
  normalized-type condition.

The other local antecedents inspected before the first review were
`research-20261002-convexification/document/star.tex`, `thm:star` and
its domain paragraph, which explicitly excludes rows coupling two
leaves; `research-20261003-convexification/document/polytope.tex`,
`thm:polytope`; and `results/common-factor-fixed-linking-optimization.md`,
Theorem 1, its proof, and fixed-total specialization. They establish,
respectively, affine-pair-row all-sign stars, rational stationary-face
optimization, and bounded-basis/sorting methods without arbitrary leaf
squares. Their ingredients and special cases should not be claimed as new.

The witness covariance, lifted-resource, and all-valid-affine-product
mechanism already appears in
`results/spatial-bb-sdp-rlt-exponential-lower-bound.md`, the five numbered
verification steps and “What this does and does not cover.” Stronger
fractional-cardinality positivity appears in
`results/spatial-bb-higher-sos-exponential-lower-bound.md`, Lemmas A–B.
The note appropriately disclaims a new budget inequality or hierarchy
lower bound.

Finally,
`literature/papers/li2023-an-efficient-global-algorithm-for/paper.md` and
`literature/papers/edirisinghe2017-tight-bounds-on-indefinite-separable/paper.md`
both explicitly have `access: none`, `fulltext: none`, `status: unread`.
Their titles and relevance metadata make them pertinent comparators, but
they support no theorem-level clearance of the claimed contribution.
No retrieval was attempted. I agree with review one that the narrow
mixed-curvature/few-normalized-types tractability result is a plausible
candidate contribution, with priority unresolved. Adding the row-hull and
Vavasis comparisons is an editorial/source-audit recommendation, not a
condition for the correctness verdict.

**Practical relevance and limits.** The oracle can generate an exact
support cut for a shared continuous state with one conservation/resource
equality and many leaves, while retaining mixed square signs and actual
center–leaf interactions. Equal normalized weights give a uniform oracle
for all feature directions, independently of leaf count. The strengthened
witness shows a real global gain beyond PSD, local exact triples,
affine-product RLT, and the simple budget envelope together.

Enumeration can still be costly: the region bound can be cubic in leaf
count before exceptional/count choices and polygon work. Different
physical capacities change normalized resource weights. An exact
continuous support bound stays valid on a mixed-integer feasible subset,
but does not equal its integer optimum in general. Extra model rows may
be ignored for a valid lower bound, with exactness then referring to the
larger domain. Neither the theorem nor these small checks establishes
faster MINLP solution, a complete direction-search method, or a finite
SDP formulation.

**Targeted commands and observed results.** I wrote
`independent_check.py` using Python's standard-library `Fraction` only,
with no imports from author or first-review code. On the reduced side it
enumerates convex active patterns and rational cost-order strips, then
uses constant-dimensional stationary-face systems. The reference side
enumerates original-variable box faces and their equality-constrained
stationarity. Their elementary exact linear algebra is shared within this
review script. The independent evidence therefore concerns coverage,
mapping, and objective agreement, not a formal verification of arithmetic.
Active-pattern enumeration is deliberately exponential on this small
checking side and does **not** test the polynomial arrangement bound.

The 38 comparisons comprise 14 explicit cases and 24 seeded cases with
one through four leaves, seed `2026102602`. They include arbitrary signed
center intervals, negative and zero `gamma`, three singleton feasible
center intervals, seven infeasible domains, zero curvature, tied and
crossing endpoint costs, duplicate convex clipping lines, arbitrary
rational convex weights with a single nonpositive weight type, multiple
nonpositive types, no convex leaves, no nonpositive leaves, resource
endpoints and multiplier plateaus, constant objectives, and positive
curvatures with denominators up to `2^41`. Every exact value and feasibility
classification agrees. The small bit-length observation below does not
replace the bit-complexity proof.

Before reading the first review, I ran:

```text
python research-20261026-joint-convexification/reviews/budget-star-second-r1/independent_check.py | tee research-20261026-joint-convexification/reviews/budget-star-second-r1/checks.log
```

After adding the separate audit of its supplementary witness, I ran:

```text
set -o pipefail
python -B research-20261026-joint-convexification/reviews/budget-star-second-r1/independent_check.py | tee research-20261026-joint-convexification/reviews/budget-star-second-r1/checks.log
```

Both completed successfully; the latter exited zero with pipeline failure
propagation enabled. Final output:

```text
38 exact reduced-pattern/original-face comparisons passed; empty=7, singleton-J=3, planar systems families=518, max result bits=49.
Witness: exact Gram identity, 324 literal products, 10 budget rows, 84 triple laws passed.
Support: budget-square violation=-1/4; sharp minimum=1/160; sharp value=-1/8; gap=-21/160.
First-review strengthening independently checked: Gram PSD, 324 literal products, 10 budget rows, 129 projected laws; budget slack=0, sharp support gap=-1/160.
```

The 84 original triple laws also imply every smaller projection by
marginalization. The supplementary witness was explicitly checked on all
129 projections of sizes one through three. Projected-cube completeness
and Farkas closure are mathematical proofs above, not sampled claims.
The author's 44-case check was inspected but not rerun or modified.

Source reads used targeted `rg`, `sed`, `nl`, and `cat`. Source identities
were recorded with `sha256sum` and the note was copied into this directory
for stable line references. The source-integrity check is:

```text
sha256sum -c research-20261026-joint-convexification/reviews/budget-star-second-r1/source-hashes.sha256
```

That check is limited to this review's source inventory; it is not a
project-wide verification or a CI result. It exited zero and reported all
14 source/snapshot hashes `OK`, including the note and first review.
`artifact-hashes.sha256` records the final report and checking artifacts.
No author edit is requested as
a condition of acceptance. This completes the assigned second review;
the parent retains responsibility for the ongoing research task.
