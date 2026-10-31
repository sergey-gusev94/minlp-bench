# Transporting and repairing spatial LP certificates

Date: 8 October 2026. Status: exact-arithmetic results passed independent
adversarial review, including review of the complete manuscript. Novelty is
provisional. This note does not report a measured solver speedup.

The useful result is a distinction. Reusing a parent's dual multipliers can
exploit new McCormick rows without another LP, but on a large class of ordinary
bilinear models it provably cannot improve the parent certificate. A cheap
change to the multipliers removes this obstruction in a simple resource-linked
product family. Shared affine factors provide another case where transport alone
strictly improves the certificate.

## 1. Setting and current implementation

Write a lifted minimization problem using structural variables `z`, objective
`c'z`, valid inequalities

\[
g_r(z;B)=a_r(B)^Tz-b_r(B)\le0,
\]

equalities `Ez=h`, and a finite box `B=[l,u]`. Every feasible nonlinear point in
the box must satisfy these rows. For inequality multipliers `lambda >= 0` and
free equality multipliers `nu`, define

\[
\begin{aligned}
L_B(z;\lambda,\nu)&=c^Tz+\lambda^Tg(z;B)+\nu^T(Ez-h),\\
\beta_B&=-b(B)^T\lambda-h^T\nu,\\
r_B&=c+A(B)^T\lambda+E^T\nu,\\
q_B(\lambda,\nu)&=\beta_B+\sum_j\phi(r_{B,j};l_j,u_j),\\
\phi(r;l,u)&=\min\{rl,ru\}.
\end{aligned}
\]

For every feasible `z`, `q_B <= L_B(z) <= c'z`. No dual feasibility or optimal
LP solution is needed. This is ordinary Lagrangian weak duality, not a novelty
claim.

At discopt revision `57adccda`, `spatial_kernel.rs` regenerates envelope rows and
solves each node LP. `SpatialNodeResult` contains its row duals, but `QNode` in
`spatial_tree.rs` retains only a box and a scalar inherited bound. Thus the tree
does not yet evaluate or repair a parent's multipliers on descendants.

The native LP is `[A I](z,s)=b`, with bounded slacks. Its equality dual `y` is
free-sign. The sign conversion `lambda=-y` is valid for the inequality formula
only if `y<=0`. Clipping to `lambda=max(-y,0)` gives a valid inequality
certificate, but its residuals and scalar term must be recomputed. It need not
preserve the existing standard-form certificate. Alternatively, work directly
with the entire standard-form certificate, including slack bounds, and reevaluate
all changed quantities.

## 2. Exact incremental evaluation

Suppose the child uses `beta'=beta+Delta_beta`, `r'=r+Delta_r`, and box `[l',u']`.
Let `J` contain every column whose residual or bound changed. Then

\[
q'=q+\Delta\beta+
\sum_{j\in J}\left[
\phi(r_j+\Delta r_j;l'_j,u'_j)-\phi(r_j;l_j,u_j)\right].
\]

This is an identity: all terms outside `J` cancel. With a row-incidence index,
the cost is proportional to the changed row nonzeros and affected bound entries.
Repeated occurrences of a column must be combined before minimizing over that
column. Separately minimizing incident terms loses correlations and gives only a
possibly weaker bound.

The identity holds for arbitrary changes, including moving univariate tangents.
Such changes do not generally improve the certificate. Retain the maximum with
an independently valid inherited bound.

## 3. A single bilinear endpoint

For one product `w=xy`, with distinct operand columns, use these residuals:

\[
\begin{array}{ll}
g_{LL}=l_yx+l_xy-w-l_xl_y,&
g_{UU}=u_yx+u_xy-w-u_xu_y,\\
g_{LU}=w-u_yx-l_xy+l_xu_y,&
g_{UL}=w-l_yx-u_xy+u_xl_y.
\end{array}
\]

Each residual is nonpositive on the product graph. Increase the lower endpoint
of `x` to `l_x+delta`, keeping the other endpoints fixed. Exactly two rows change:

\[
\Delta g_{LL}=\delta(y-l_y),\qquad
\Delta g_{LU}=\delta(u_y-y).
\]

Consequently,

\[
\Delta L=\delta[\lambda_{LL}(y-l_y)
 +\lambda_{LU}(u_y-y)]\ge0,
\]

and

\[
\Delta L\ge
\delta(u_y-l_y)\min(\lambda_{LL},\lambda_{LU}).
\]

Decreasing the upper endpoint to `u_x-delta` similarly gives
`Delta_g_UU=delta(u_y-y)` and `Delta_g_UL=delta(y-l_y)`.

Summing these inequalities over incident products proves pointwise improvement.
Minimizing over the smaller child box preserves improvement. Bounds on auxiliary
variables can be kept at their parent values; the certificate remains valid,
although possibly weaker than one using their new ranges.

The strict-gain term for two rows of the *same* product is a hidden bound
multiplier:

\[
g_{LL}+g_{LU}=-(u_y-l_y)(x-l_x).
\]

It can therefore be moved into a reduced cost by dual normalization. This term
alone does not establish a contribution beyond reduced-cost tightening.

### Fixed-multiplier endpoint profile

Freeze all other structural bounds and all rows except the simple bilinear rows
incident to `x`. In particular, freeze any parent univariate tangents. Assume
there is no product `x*x`. Each changed coefficient of `x` is unchanged, so `r_x`
is constant. Every other changed residual and `beta` is affine in `delta`.
Hence

\[
q(\delta)=\beta_0+\beta_1\delta
 +\phi(r_x;l_x+\delta,u_x)
 +\sum_{j\ne x}\phi(r_j+\delta d_j;l_j,u_j)
\]

is continuous, concave, piecewise linear, and nondecreasing for
`0<=delta<=u_x-l_x`.

**Proof.** The `x` contribution is affine, because the sign of `r_x` is fixed.
Each other contribution is the minimum of two affine functions, hence concave
and piecewise linear. The only possible interior knots are `-r_j/d_j` for
`d_j!=0`. Monotonicity follows separately from the pointwise row improvement and
the nested boxes. No claim about floating-point guards is used in this proof.

Sorting the affected knots gives exact linear segments. A cutoff value `T` can
therefore be inverted exactly, segment by segment, to find the first endpoint
with `q(delta)>=T`. The whole farther interval has the same cutoff certificate.
In production, directed arithmetic must verify the endpoint actually selected.

For a branch at `s`, the lower child's certificate is nonincreasing in `s`, and
the upper child's certificate is nondecreasing. The best value of the weaker of
the two certificates is attained at their crossing, a common plateau, or an
extreme permitted split if there is no crossing. This is a max-min branching
criterion, not a claim that it minimizes the eventual search tree.

An inherited tangent row is still valid for nonlinear descendants, but may not
be implied by a child's newly generated finite set of tangents. In that case the
result bounds the nonlinear descendant, not necessarily the particular child LP
that discopt regenerates.

## 4. A stagnation theorem

The preceding profile can be identically flat. This is a structural limitation,
not a numerical accident.

**Theorem.** Suppose each incident product has distinct operands, and there is
at most one lifted product for each unordered operand pair. Regenerate only the
McCormick rows incident to `x` and keep other rows and all other structural bounds
fixed.
Suppose `(z*,lambda,nu)` is an exactly optimal primal/dual pair for the parent
LP, so its Lagrangian bound equals its objective. If `x*>l_x`, increasing `l_x`
to any point in `[l_x,u_x]` leaves the transported fixed-multiplier certificate
unchanged. Symmetrically, if `x*<u_x`, decreasing `u_x` leaves it unchanged.

**Proof for the lower endpoint.** Let `W_y=u_y-l_y`. A zero-width neighbor
contributes no change. If `W_y>0`, then at the parent optimum

\[
g_{LL}+g_{LU}=-W_y(x^*-l_x)<0.
\]

Complementarity therefore forbids both affected multipliers being positive.
If `lambda_LL>0`, then `g_LL(z*)=0`. The residual `r_y` cannot be negative:
that would force `y*=u_y`, where

\[
g_{UU}(z^*)-g_{LL}(z^*)=W_y(x^*-l_x)>0,
\]

contradicting feasibility. Thus `r_y>=0`, and both the parent box term and its
nonnegative increment `delta lambda_LL(y-l_y)` are minimized at `y=l_y`.
If instead `lambda_LU>0`, the symmetric upper-row argument gives `r_y<=0`, and
both terms are minimized at `y=u_y`.

No other product shares this neighbor for this chosen `x`, so the minimizing
endpoint choices do not conflict. Every other box term is unchanged. Since
`x*>l_x`, box stationarity gives `r_x<=0`, and its minimizing endpoint remains
`u_x` after the lower endpoint moves. Therefore a box minimizer of the parent
Lagrangian also has zero total row increment in the child, and `q'=q`. This
argument does not require `x*` to remain inside the child box. The upper-endpoint
case follows by reversing the bound sides.

**Interpretation.** At an interior parent LP value of `x`, both one-sided
transport profiles are flat under these assumptions. Parent dual optimality is
essential; approximate or nonoptimal multipliers, additional propagation,
refreshed auxiliary bounds, different atom rows, and shared affine factors fall
outside this theorem. They may permit improvement, but do not invalidate the
obstruction on the stated class.

## 5. Strict improvement through a shared affine factor

This example has no duplicate lifted product and no objective identity that
eliminates the nonlinear constraints. Let `x,y,w1,w2` lie in `[0,1]`, with

\[
w_1=xy,\qquad w_2=x(1-y),\qquad \min x,
\]

and fixed constraints

\[
0.1+0.2y-w_1\le0,\qquad 0.3-0.2y-w_2\le0.
\]

The parent McCormick LP has the unique optimum
`(x,y,w1,w2)=(0.2,0.5,0.2,0.2)`. Put multiplier `1/2` on each fixed row and each
of the two upper-envelope rows `w1-x<=0`, `w2-x<=0`; put zero on every other row.
The resulting Lagrangian is the constant `0.2`. All reduced coefficients vanish.
The four active rows are linearly independent; their matrix in variable order
`(x,y,w1,w2)` is

\[
\begin{pmatrix}
-1&0&1&0\\-1&0&0&1\\0&0.2&-1&0\\0&-0.2&0&-1
\end{pmatrix},
\]

whose determinant is `0.4`. Thus this is not an example caused by a degenerate
parent optimum.

Raise `l_x` to `delta`. The two weighted upper-row increments are
`delta(1-y)/2` and `delta y/2`. Their sum is the constant `delta/2`, giving

\[
q(\delta)=0.2+0.5\delta.
\]

A certificate using only the old rows and new variable bounds stays at `0.2`.
For `0<=delta<=0.4`, the child LP optimum equals the transported bound: take
`x=0.2+0.5delta`, `y=0.5`, `w1=w2=0.2`. For `0.4<=delta<=1`, its optimum is
`delta`, witnessed by `x=delta`, `y=0.5`, `w1=w2=delta/2`. The transport bound
remains valid but is then weaker than the objective's box bound.

The true nonlinear optimum is `0.4`: summing the fixed rows and using
`w1+w2=x` gives `x>=0.4`, attained at `x=0.4,y=0.5`.

This example requires preserving the shared affine variable in `1-y`.
Introducing an independent variable for that factor and ignoring its linking
equality during transport can lose the gain. Discopt's `BlfTerm` representation
can retain this shared structure.

## 6. Scalar repair of a certificate

Reevaluating a certificate need not be the last step. A selected affine direction
in multiplier space can be optimized without simplex.

For an equality `a'z=h`, changing its free multiplier by `t` gives

\[
q(t)=\beta-ht+\sum_j\phi(r_j+t a_j;l_j,u_j).
\]

For finite bounds, define `m_j=(l_j+u_j)/2`, `v_j=(u_j-l_j)/2`, and for `a_j!=0`

\[
t_j=-r_j/a_j,\quad \rho_j=v_j|a_j|,\quad
s=\sum_j a_jm_j-h,\quad W=\sum_j\rho_j.
\]

Then, up to a constant independent of `t`,

\[
q(t)=s t-\sum_j\rho_j|t-t_j|.
\]

Its slope starts at `s+W` and decreases by `2rho_j` at knot `t_j`. If the
equality intersects the box, then `|s|<=W`, and a maximum occurs at a weighted
quantile where cumulative weight first reaches `(W+s)/2`. Endpoints of a flat
optimal interval are also optimal. This costs `O(k log k)` by sorting the `k`
nonzero entries, or linear time with weighted selection. Zero-width variables
contribute to `s` but have zero knot weight.

If `W=0`, there are no positive-weight knots and no quantile to select. The
function is affine: every `t` is optimal if `s=0`; otherwise choose the permitted
interval endpoint in the direction of increase, or report an unbounded scalar
objective when that direction is unrestricted.

If `|s|>W`, the equality does not intersect the box and the exact dual objective
is unbounded in one direction. An implementation should handle row infeasibility
explicitly; an approximate quantile calculation is not an infeasibility proof.
For an inequality multiplier, impose `t>=-lambda_r`; for a general affine dual
direction, impose all required multiplier-sign restrictions. When an
unconstrained maximizer exists, clamp it to the permitted interval. When the
unrestricted function has no maximizer, inspect its direction of increase and
the permitted endpoints instead. In particular, an inequality's equality
hyperplane missing the box does not by itself prove the inequality infeasible:
the entire box may lie strictly on its feasible side, in which case its best
multiplier can be zero. Test `t=0` as well.

This gives an inexpensive ascent step, not a complete dual optimization
algorithm. Coordinate ascent can stall on a nonsmooth concave objective when
improvement requires changing multiple coordinates together.

### An exact comparison family

Consider

\[
\min -w,\quad w=xy,\quad x+y=1,\quad 0\le x,y\le1.
\]

The parent LP optimum is `-1/2`, with `x=y=w=1/2`. Its two upper rows have
multiplier `1/2`, and the equality residual `x+y-1` has multiplier `1/2`.
After changing `x`'s box to `[delta,1]`, the upper residuals are

\[
g_1=w-x-\delta y+\delta,\qquad g_2=w-y.
\]

Transporting the old multipliers gives
`L=-1/2+delta/2-delta y/2`, whose box minimum remains `-1/2`. Scaling all old
multipliers by a common nonnegative scalar also fails to improve this bound.

Keeping the two envelope multipliers at `1/2` and optimizing only the equality
multiplier `nu` gives

\[
q(\nu)=\delta/2-\nu
 +\phi(\nu-1/2;\delta,1)
 +\phi(\nu-(1+\delta)/2;0,1).
\]

For `0<delta<1`, a maximizing multiplier is `nu=(1+delta)/2`, yielding

\[
q_{\rm equality\ repair}(\delta)=-\tfrac12+\tfrac12\delta^2.
\]

The same formula holds at the endpoints with appropriate nonunique maximizers.
This proves a strict gain over replay. It also disproves an extension of the
earlier concavity claim to optimized-multiplier endpoint profiles: this repaired
profile is convex quadratic in `delta`. A supremum of the monotone fixed-dual
profiles is still monotone, but need not be concave or piecewise linear.

## 7. A coupled direction that exactly repairs the example

For one product and one resource equality `a x+b y=h`, `a!=0`, take the upper
rows

\[
g_1=w-u_yx-l_xy+l_xu_y,\qquad
g_2=w-l_yx-u_xy+u_xl_y.
\]

Change their multipliers and the equality multiplier in the direction

\[
(\Delta\lambda_1,\Delta\lambda_2,\Delta\nu)
=t\left(1,-1,\frac{u_y-l_y}{a}\right),
\qquad -\lambda_1\le t\le\lambda_2.
\]

The two sign constraints keep both inequality multipliers nonnegative. The
changes in the `w` and `x` residuals cancel exactly. Only the `y` residual and
the constant change:

\[
D=\Delta r_y/t=(u_x-l_x)+(b/a)(u_y-l_y),
\]

\[
H=\Delta\beta/t=l_xu_y-u_xl_y-h(u_y-l_y)/a.
\]

Thus the exact line search is

\[
q(t)=\text{unchanged terms}+\beta+Ht+
\phi(r_y+Dt;l_y,u_y).
\]

Evaluate the interval endpoints, `t=0`, and the knot `-r_y/D` when `D!=0` and
the knot is feasible. One of these candidates maximizes the line. If `D=0`,
the function is affine and endpoints suffice. The operation costs constant time
apart from bookkeeping and certified evaluation. It remains valid if these rows
are embedded in a larger model; no claim of global dual optimality is then made.

For the comparison family in Section 6, `D=2-delta`, `H=delta-1`, and the
initial residual is `r_y=-delta/2`. The maximizing knot is

\[
t^*=\frac{\delta}{2(2-\delta)}.
\]

This gives

\[
\lambda_1=\nu=\frac1{2-\delta},\qquad
\lambda_2=\frac{1-\delta}{2-\delta},\qquad
q=-\frac{1-\delta}{2-\delta}.
\]

The point

\[
x=\frac1{2-\delta},\qquad
y=w=\frac{1-\delta}{2-\delta}
\]

is feasible for the child LP for every `0<=delta<=1`, satisfies both active
upper rows, and has that objective. The repaired certificate therefore equals
the child LP optimum throughout the family. The true nonlinear optimum is
`-1/4` while the child includes `x=1/2`; it is `-delta(1-delta)` for
`delta>=1/2`. The certificate is a relaxation bound, not a claim that the child
LP solves the nonlinear problem.

The contribution under investigation is this explicit obstruction-and-repair
analysis and its useful implementation, not a claim that scalar Lagrangian
optimization itself is new. Larger sparse direction sets and multiplier repair
on product networks remain research questions.

## 8. Counterexamples and implementation boundaries

- **Wrong multiplier sign.** The pointwise improvement argument needs
  `lambda>=0`. Free-sign standard-form row multipliers require all slack terms.
- **Repeated operand.** For `x*x`, raising `l` changes the lower residual by
  `2delta(x-l)-delta^2`. Treating it as two independent old-box incidences
  overstates the increment by `delta^2`.
- **Several endpoints.** Sequential formulas must use the intermediate box.
  With all four multipliers equal to one on `[0,1]^2`, `c=0`, the parent
  certificate is `-1`. Setting both lower endpoints to one raises it only to
  zero. Adding two one-coordinate lower bounds computed using both parent
  widths would incorrectly predict a gain of two.
- **Moving tangents.** A child tangent can weaken an individual parent tangent
  at some points. Keep the old row for a nonlinear certificate, or reevaluate
  the actual changed rows without a monotonicity assumption.
- **Refreshed auxiliary bounds.** Intersecting a changing auxiliary range with
  a fixed inherited bound introduces extra breakpoints and can invalidate the
  concave piecewise-linear endpoint claim. Direct evaluation remains valid.
- **Affine forms.** Shared affine factors can create useful cancellations, but
  a branching variable present in both factors produces quadratic endpoint
  terms. Its profile is not covered by the simple-product theorem.
- **Row identity.** The native generators can omit invalid or degenerate atom
  rows. Equal row-vector lengths are insufficient to identify corresponding
  constraints. Store stable semantic row identities or verify exact layout.
- **Scope of bounds.** An inherited scalar lower bound remains valid for every
  nonlinear descendant. A bound from retained parent rows can be stronger than
  a newly generated nonnested child LP; label its target correctly.

## 9. Floating-point contract

The preceding identities concern exact arithmetic. A production pruning bound
must enclose the exact value of the certificate on the actual emitted rows or
on separately certified ideal rows. A small relative safety margin is not by
itself a proof for arbitrary scaling and cancellation.

In particular, `refine.rs` documents its current `NS_MARGIN_REL` as a measured
guard, despite stronger wording elsewhere in its API comments. It computes some
residual quantities after rounding. Do not use that implementation alone as
evidence that the new theorems have a rigorous floating-point implementation.

A simple auditable evaluator can use directed interval arithmetic for each dot
product, `beta`, and each residual. If `r_j` is enclosed by `[rlo,rhi]`, its box
contribution is bounded below by the minimum of the four directed products of
`{rlo,rhi}` with `{l_j,u_j}`. This handles a residual interval crossing zero.
Sum all lower contributions with downward rounding. Reject nonfinite
coefficients, invalid bounds, and any needed unbounded support direction; use
discopt's `1e20` sentinel conventions consistently. Signed zero and underflow
need explicit treatment in the arithmetic primitives.

Using outward-rounded row coefficients is a separate issue from evaluating
their certificate. Native McCormick right-hand sides include box-dependent
guards. These guards can change after branching, so ideal row monotonicity does
not automatically hold for the emitted floating rows. Either include the exact
guard difference in `Delta_beta`, or evaluate the new rows directly. Do not add
an ideal gain to an already guarded parent bound without that adjustment.

For repaired multipliers, generate candidate values in ordinary floating point,
then rigorously evaluate each resulting finite multiplier vector. The dual
optimization need not be exact for validity. Keep the largest independently
verified bound, including the original candidate. Trial generation may be
approximate; certification and the cutoff comparison may not.

## 10. Verification and next experiments

Independent child review checked the single-endpoint identities, the profile
proof, the stagnation proof, the shared-factor witness, and the equality-only
repair. A separate reviewer approved the coupled direction and complete note,
with three wording corrections incorporated here: exempt the branched endpoint
from frozen bounds, handle zero quantile weights, and distinguish equality
infeasibility from an inequality's permitted multiplier direction.
The child also used `scipy.optimize.linprog` on the shared-factor example at
`delta=0,0.1,0.2,0.4,0.6,1`; all observed LP optima matched the formulas. This is
a small diagnostic check, not a performance benchmark or a CI result.

The separate review recorded exact rational checks in `proof_checks.py` and
`proof-check-results.json`: 300 signed-box and equality-coefficient cases verify
the coupled direction's cancellation and line-search result against 21 interior
samples, and 21 rational `delta` values verify matching primal and dual values in
the comparison family. These checks support the proof audit; they do not replace
the proof or establish numerical safety of future solver code.

Targeted implementation experiments should compare scalar inheritance, fixed
transport, one-row repair, the coupled direction where available, and a solved
child LP on identical boxes. Record bound improvement, cutoff closures, certificate
evaluation time, and actual saved simplex time. The stagnation theorem predicts
that counting only successful transport cases would give a misleading picture.
No project-wide verification or CI inspection was run for this theory note.

Literature comparison is owned by the separate GPT Luna literature agent. The
parent reported close antecedents in violation transfer and reusable Lagrangian
bounds; precise source-based attribution belongs in that agent's audit before
any novelty claim or publication.
