# Feasible graded cells for bounded affine conservation blocks

2026-10-27 UTC. **AUTHOR CANDIDATE; zero of the two required independent
non-author full reviews.** This applies to every new statement, example,
proof and complexity assertion below. Only repository sources were used.
The author owns this file and `checks/affine_feasible_decomposition/`.

The proposed extension permits arbitrary rational affine equalities inside
small physical blocks. It needs neither total unimodularity nor mesh
alignment. A block state is a **vertex of an affine slice of a graded
cell**, together with that cell's identity. Different states may represent
the same physical point and must retain their different corrections.
The algorithm works in the original physical metric, evaluates original
polynomial factors without substitution, and returns a feasible rational
approximation with an original-domain lower certificate.

The substantive restriction is the maximum size of a connected equality
block. A long connected conservation network is outside the useful
parameter regime even when its treewidth is small. The result does not
solve the general sparse-equality problem.

## 1. Actual local predecessors and the proposed increment

The closest sources inspected were:

| Source and passage | Existing result | Difference here |
| --- | --- | --- |
| [Current TU coupling theorem](../../paper-decomposition-aware/sections/constraints.tex), complete section, especially `lem:tu-round`, `thm:tu-states`, `thm:tu-approx` | Feasible mean-preserving rounding on aligned uniform cells; filtering, original-domain replay, finite optimal projections; nodes contain a factor of order `sqrt(n kappa)` | Arbitrary rational equalities in bounded blocks; vertices created by clipping; graded cells give an absolute input exponent |
| [TU obstructions](../../paper-decomposition-aware/sections/appendix-tu.tex), final two examples | Misaligned and common graded corner sets can miss the feasible convex hull, invalidating curvature-only allowances | Do not use only the original scalar corners; enumerate the clipped affine cell's actual vertices |
| [Simplex block extension](../../research-20261002/new-direction/simplex-block-smoothed-extension.md), Sections 1--3 and 6 | Feasible block rounding, block Hessian bounds, cross-block objective factors, sparse DP, smoothed expected guarantees | No novelty is claimed for block rounding itself; this is a deterministic finite-projection guarantee with arbitrary rational affine box slices |
| [Polynomial reset theorem R](refreshed-anchors-polynomials.md), complete Sections 2--9 | Two corrections, proximal approximate recovery, separated scalar insertions, levelwise resets, finite trials, scalar union filtering, absolute input exponent | Transfer that controller to feasible compound cell states; prove all-witness filtering, width preservation, and a new denominator ledger for repeated vertex solves |
| [Order-component engine](order-component-grids.md), model and block-curvature interface | Correlated rounding inside potentially large order components; original factor scopes and componentwise curvature | The special order rounding does not supply vertices for arbitrary affine cells; here component size is an additional parameter |

The source audit and prior-result audit already identify extensive overlap
in corrected grids, proximal contraction and approximate anchors. This note
claims none of those general principles as new. The inspected literature
comparison is bounded to local copies; no worldwide priority, practical
speedup, or empirical prevalence conclusion follows. Full source hashes and
the exact diagnostic commands are in the owned check directory.

## 2. Native model and candidate theorem A

There are continuous coordinates `x` and independent native integer
coordinates `z`; let `n` be their total scalar count. Their original
rational interval bounds are finite and
closed. Round integer bounds inward and detect empty intervals. The only
additional feasibility conditions are rational equalities `A x=b`.
There are no equalities involving `z`, no additional inequalities beyond
the original coordinate bounds, and no mode predicates.

Make a graph on continuous coordinates by joining every pair that occurs
with a nonzero coefficient in one original equality row. Let its connected
components, including isolated coordinates, be `B`. Put

\[
 P_B=\{x_B:\ell_B\le x_B\le u_B,\ A_Bx_B=b_B\},\qquad
 X=\prod_B P_B\ \times\prod_i([\ell_i,u_i]\cap\mathbb Z),
 \qquad d=\max\{1,\max_B|B|\}.                         \tag{A1}
\]

Zero-support rows are checked separately. The graph uses original rows,
including redundant ones; deleting a redundant row is not silently used
to improve `d`. Empty `P_B` makes `X` empty. All blocks can be tested, and
a rational feasible incumbent found, by rational linear programming in
fixed polynomial bit time. Section 8 also supplies an explicit
`f(d) poly(I)` vertex implementation sufficient for this theorem.

The objective `F=sum_t F_t`, with `M` factors, is given as explicit sparse rational
polynomials. The charged numerical total degree `D` is at most the input
length `I`, for example through unary exponents. Uncharged binary degrees
and arithmetic circuits are excluded. A supplied checked tree decomposition
has `N` bags and maximum bag cardinality `p`, covers every complete original factor
scope and equality-row support, and includes every variable. All data,
rational coefficients and bounds, rows, decomposition, assignments, and
curvature evidence are included in `I>=2`.

A rational `L>0` has a sound fixed polynomial-time certificate that

\[
 w^T\nabla^2_{BB}F(v)w\le L\|w\|^2
 \quad(w\in\ker A_B),\qquad
 \partial_{ii}F(v)\le L\quad\hbox{for integer coordinates},     \tag{A2}
\]

throughout the full continuous enclosing product box, including fractional
integer coordinates. Bounds only on native integer points are insufficient.
One concrete conservative verifier bounds every monomial derivative on
that box, then the absolute row sums of each full principal block Hessian.
This is stronger than (A2) and has fixed polynomial bit cost with charged
degree. A directional improvement can instead use the rational orthogonal
projector onto `ker A_B`, bound the row sums of its projected Hessian, and
include all evidence and polynomial verification work. A smaller `L` is
not supplied by an optimization oracle.

If `X` is nonempty, let `f*=min_X F` and `S=argmin_X F`. Compactness
gives attainment. The running-time promises are

\[
 a=\max_i|\pi_iS|<\infty,\qquad
 F(v)-f^*\ge g\operatorname{dist}(v,S)^2\quad(v\in X),\quad g>0,
 \qquad\kappa=\max\{1,L/g\}.                            \tag{A3}
\]

All distances and projections use original physical coordinates and their
Euclidean metric. Neither `a,g,S`, their coordinates, a separation between
optimal coordinates, nor a conditional nonlinear solve is supplied.
If there are no coordinates, evaluate the feasible empty assignment and
set `a=1`. Otherwise finite scalar projections imply finite `S`, which is
never enumerated.

**Candidate theorem A.** On well-formed input the algorithm below either
certifies original infeasibility or, under (A3), returns for each integer
`q>=0` a rational original-feasible `vhat`, rational `beta`, and replay
certificate with

\[
 \beta\le f^*\le F(\hat v),\qquad F(\hat v)-\beta\le2^{-q},
 \qquad\text{work, output size and replay work}
 \le f(p,d,a,\lceil\kappa\rceil)(I+q+1)^C.                 \tag{A4}
\]

Here `f` is computable and `C` is absolute for the stated encoding and
fixed curvature verifier. The numerical value of `C` is not asserted.
Returned certificates are sound without (A3); eventual success and (A4)
use (A3). Exact irrational optimizers are not asserted. The algorithm is
specified below for `L>0`; this does not infer easy exact endpoint DP from
`L=0`, because affine-cell vertices replace coordinate endpoints.

## 3. Feasible compound states without a width increase

Replace in every original bag each continuous coordinate by the identity
of its equality component; keep native integer coordinates as singleton
variables. The new bag has at most `p` identities. For a component `B`,
the union of the original bag subtrees of its coordinates is connected:
every original equality row has a containing bag and therefore joins the
subtrees of all its supported coordinates; these rows connect `B`.
Consequently the replacement bags satisfy running intersection. Factors
still have containing bags. This is a verified transformation, not a
claim that arbitrary grouping preserves treewidth.

Maintain finite closed interval unions `T_i` inside original bounds and
optimize on

\[
 X_T=X\cap\prod_i T_i.                                     \tag{A5}
\]

Native integer components have integer endpoints and mean their integer
points. Singleton components are allowed. Given dyadic `h,alpha>0`,
`alpha<=1/4`, and scalar anchors `C_i`, build the same source-union scalar
grids as R: clamp an anchor to a component, walk in both directions with
dyadic-floor steps of `h+alpha t`, clip at endpoints, and union all nodes.
For integer coordinates use the maximum of that dyadic step and one.
No cell crosses a gap. Singletons have width zero; an integer unit cell
has effective width zero and all other cells have effective width equal
to their length. Continuous scalar cells have their ordinary length.

For a continuous block and one product of scalar cells `J_B`, form

\[
 C(B,J_B)=P_B\cap\prod_{i\in B}J_i.                        \tag{A6}
\]

If nonempty, enumerate **all** its distinct rational vertices. A block
state is `(J_B,v_B)` for each such vertex. Empty cells supply no states.
Keep cell identities even when physical vertices coincide. For a native
integer coordinate a state is `(J_i,v_i)` with a native endpoint of the
cell; a singleton has one state. Unit cells have two endpoint states.

For a compound assignment `s`, let `v(s)` be its physical vector and set

\[
 D(s)=\frac L8\sum_i w(J_i)^2,\qquad
 Q_1(s)=F(v(s))-D(s),\qquad Q_2(s)=F(v(s))-2D(s).             \tag{A7}
\]

Each original factor is evaluated at the physical coordinates of its
selected block states. Each correction is a unary function of one block
state. No symbolic polynomial substitution, dense nullspace basis or
coupling between block states is introduced.

If every scalar grid has at most `K` nodes and at most `B0` interval
components, it has at most `2K` cells when nonempty (including singleton
components). For `r=rank A_B`, each clipped-cell vertex is obtained by
choosing `r` free columns with nonsingular `A_B` submatrix and fixing all
other coordinates at scalar cell endpoints. There are at most

\[
 \binom{|B|}{r}2^{|B|-r}\le3^d
 \quad\hbox{vertices per cell, and at most }3^d(2K)^d
 \quad\hbox{states per continuous block}.                  \tag{A8}
\]

Lower-dimensional cells and redundant original rows cause no omission:
first reduce the equality rows to an equivalent independent system; at
a vertex its row normals together with active coordinate bounds span the
full coordinate space. One can choose `|B|-r` such bound normals, and
the remaining `r` columns give one of the enumerated nonsingular systems.
Repeated candidate points are deduplicated within that cell by exact
rational comparison. Integer singleton variables have at most `4K` states.
The enumeration checks every computed point against all original rows
and bounds. It uses `f(d) poly(I)` work per cell, without an `I^d` scan
over choices of original rows.

Ordinary two-pass min-sum DP on the replacement bags computes exact
minima, witnesses and every block-state min-marginal for `Q1` and `Q2`.
Its table cost is `O(p(M+N+n) Kstar^p)`, where
`Kstar=max(4K,3^d(2K)^d)`, plus rational evaluation work. A minimum over
an empty state set is `+infinity`. No complete feasible-vector list is
enumerated. Use fixed lexicographic row, column, cell and vertex orders
for elimination and enumeration, and select the first minimizing
assignment in that state order, making the algorithm deterministic.

## 4. Rounding and scalar filtering

**A-Rounding.** For any `x in X_T`, choose one containing scalar cell
in each coordinate. In block `B`, the point `x_B` belongs to the compact
polytope (A6), so it is a convex combination of its vertices. Choose a
vertex with these probabilities, independently between blocks.
For an integer coordinate use its mean-preserving endpoint rounding;
at an integer point in a unit cell use that same point deterministically.
The resulting compound assignment has mean physical vector `x`, stays
feasible, keeps its specified generating cells, and satisfies

\[
 \mathbb E F(v(s))\le F(x)+\frac L8\sum_iw(J_i)^2.          \tag{A9}
\]

Indeed each coordinate of a random vertex lies in its scalar interval,
so its variance is at most `w(J_i)^2/4`. Taylor's upper bound within
one block uses (A2), since all displacements lie in `ker A_B`.
The linear term has expectation zero. Apply this conditional argument
successively to the blocks; cross-block polynomial terms need not vanish.
Thus `E Q1<=F(x)`, and the `Q2` minimum is also a lower bound on `X_T`.
No explicit convex decomposition is required by the algorithm.

For a scalar cell `J_i`, define `m_i(J_i)` as the minimum `Q1` over
complete compound assignments whose generating cell in coordinate `i`
is exactly `J_i`. It is the minimum of the containing block's relevant
state min-marginals. For every original-feasible `x in X_T` with
`x_i in J_i`, fix that cell in (A9). Every outcome has this cell identity,
and therefore

\[
                         F(x)\ge m_i(J_i).                \tag{A10}
\]

Retain exactly the scalar cells with `m_i(J_i)<=U` for an
original-feasible incumbent threshold `U`; replace `T_i` by their union.
Every discarded original-feasible point has `F>U`: choose in its removed
coordinate any incident cell, all of which were removed, and use (A10).
All original global optimizers therefore survive. Conversely, every
retained scalar cell has a **single full feasible compound witness** for
`Q1<=U`; use its full-vector growth bound below. Separate incompatible
local witnesses are never combined into a purported feasible vector.

The following source-grid estimate holds at every physical point `v_i`
inside its generating scalar cell, not just at a scalar endpoint:

\[
 w(J_i)\le h+\alpha\operatorname{dist}(v_i,C_i),\qquad
 D(s)\le\frac L4\{nh^2+
       \alpha^2\operatorname{dist}(v(s),\prod_iC_i)^2\}.       \tag{A11}
\]

For each clamped source, a union cell lies in one source interval whose
endpoint nearer the source center is no farther from that center than
any point of the union cell. Its proposed dyadic length is at most
`h` plus `alpha` times that nearer distance. Clamping decreases distance to any
point of the component. A nonunit integer interval cannot lie in a unit
source interval; unit cells have effective width zero. Minimize over
sources and sum the squared bounds using `(u+v)^2<=2u^2+2v^2`.

This estimate is why arbitrary clipped vertices, including vertices
strictly inside scalar intervals, still support R's progress argument.

## 5. Feasible proximal recovery in original blocks

Here is the recovery calculation, including the part changed by affine
feasibility. Let an original-feasible center `c` satisfy
`F(c)-f*<=2d0` and `d0>L n h^2`. For an integer guess `k>=1`, take

\[
 r=\lceil\sqrt{kn}\rceil,\quad
 \phi=\max\{2^j:2^j\le1/(16\sqrt{k})\},\quad
 \mu=L\phi^2/2,\quad
 H_0=\min\{2^j:2^{2j}\ge d_0/(Ln)\},\quad H_t=H_02^{-t}.     \tag{A12}
\]

Comparisons are rational after squaring. Start `c_0=c`. At stage `t`,
intersect **original** `X` with the coordinate trust box
`|v_i-c_ti|<=2rH_t`, rounding integer endpoints inward. Generate the
compound states of Sections 3--4 using one source per coordinate at
`c_ti`, grading `phi` and mesh `H_t`, on that trust box. Minimize

\[
                   F(v(s))-D_t(s)+\mu\|v(s)-c_t\|^2          \tag{A13}
\]

and put `c_(t+1)=v(s)`. Run through the least `t` for which
`H_t<=h/(16r)`, inclusive. Every trust block is nonempty because it
contains the original-feasible center; state enumeration always covers it.

Suppose `k>=kappa` and `delta_t=dist(c_t,S)` obeys
`delta_t^2<=4knH_t^2`. A nearest original optimizer lies in the trust
box. Its containing affine cells admit the feasible vertex rounding of
(A9). Their squared widths sum to at most
`2nH_t^2+2phi^2 delta_t^2`. The block curvature of the proximal objective
is at most `L+2mu`. Subtracting the original `L` correction in (A13)
leaves at most `mu/4` times that sum. At its minimizing state `s`,
writing `v=v(s)`, (A11) consequently gives

\[
 F(v)-f^*+\frac\mu2\|v-c_t\|^2
 \le\frac{LnH_t^2}{4}
  +\mu\{(1+\phi^2/2)\delta_t^2+nH_t^2/2\}.                \tag{A14}
\]

Both terms on the left are nonnegative because `v` is original feasible.
The same scalar inequalities `k phi^2<=1/256` and
`phi^-2<1024k` give

\[
 F(v)-f^*<LnH_t^2/3,\qquad
 \|v-c_t\|^2<1089knH_t^2.                                 \tag{A15}
\]

Growth closes the induction at `H_(t+1)=H_t/2`. It starts because
`dist(c,S)^2<=2kd0/L<=4knH_0^2`. Summing the motions and using
`H_0<2sqrt(d0/(Ln))` proves that the returned `z` satisfies

\[
 \operatorname{dist}(z,S)<h/8,\qquad
 \|z-c\|<132\sqrt{kd_0/L}<256\sqrt{kd_0/L}.                \tag{A16}
\]

No projection, stationary solve, rounding after recovery or move outside
the original affine domain is performed. Scalar trust grids have at most
`Kin=128 phi^-1 ceil(log2(n+2))` nodes: their side lengths are at most
`2rH_t`, so the source-walk count from R, equation R7, applies. Compound
states then obey (A8), including for invalid guesses.

## 6. Outer controller and all-witness localization

Fix guesses `k>=1,b0>=2`, put
`theta=max{2^j:2^j<=1/(512sqrt(k))}` and
`K=512 b0^2 theta^-1 ceil(log2(n+b0+2))`.
Use `h_j=h_0 2^-j` with dyadic `s<=h_0<2s`, where `s` is the
largest original scalar interval width. If `s=0`, evaluate the single
point after feasibility checks. Let `J` be the least level with
`2Ln h_J^2<=2^-q`. Initialize the domain to original `X` and its
incumbent to a blockwise feasible rational point.

At each level reset each scalar anchor set to its current incumbent
coordinate. Generate scalar grids and compound states, aborting the
trial before exceeding `K` scalar nodes per coordinate. Minimize `Q2`,
write its minimizing physical vector as `y`, and let `d0=D(s_y)`.
Update `U` with `F(y)` and return if `U-beta2<=2^-q`.

If `d0>Ln h_j^2`, run (A12)--(A13) on the original domain with center
`y`. Check its original feasibility, the rational squared motion bound
in (A16), and insert **only** coordinates of `z` at distance greater
than `h_j` from their current anchor set. Abort on no insertion, more
than `b0` anchors in any coordinate, or an exceeded scalar grid cap.
Repeat the same level on its unchanged domain. Otherwise compute all
`Q1` block-state marginals and apply (A10). Merge retained scalar
components across gaps of length at most `2R_i(h_j)`, within the original
coordinate interval, where

\[
 R_i(h)=8rh\ \hbox{continuously},\qquad
 R_i(h)=1+8rh\ \hbox{for a native integer coordinate}.       \tag{A17}
\]

If more than `b0` components remain in a coordinate, abort. These merges
are intentional coordinate-domain expansions; their intersection with
`X` remains feasible by definition. Continue to the next level.

For valid guesses `k>=kappa,b0>=a+1`, every outer `beta2<=f*`, and
`F(y)-f*<=2d0`. In a failure, (A11) gives

\[
 \operatorname{dist}(y,\prod_iC_i)^2>3d_0/(L\theta^2).      \tag{A18}
\]

If no recovered coordinate were separated, (A16) and `d0>Ln h^2`
would give an upper bound `257sqrt(kd0/L)` on that distance,
contradicting (A18). Every inserted scalar is within `h/8` of an
original optimal scalar value. At a fixed level, two insertions assigned
to the same value would be within `h/4`, contradicting their required
separation. Thus at most `a` insertions per coordinate, and `na` failures
per level, occur. This proof counts scalar projections, not full optimal
vectors or the number of feasible compound states.

For **any** qualifying compound witness `s` with `Q1(s)<=U`, exact `Q2`
minimization and the incumbent update give

\[
                  D(s)\le2d_0,\qquad F(v(s))-f^*\le4d_0.   \tag{A19}
\]

At an accepted level `d0<=Ln h^2`, every retained cell's full witness
is within `2sqrt(kn)h` of `S`. Its generating continuous interval has
length at most `4sqrt(n)h` because its squared width is included in
`D(s)<=2Ln h^2`. A native integer unit interval adds length one.
Therefore every retained scalar interval lies in one of the
radius-`R_i(h)` windows about `pi_iS`. After the specified merging,
there are at most `a` components of length at most `4aR_i(h)`.
Pieces meeting the same optimal window merge; a final merged piece
contains at most `2aR` covered length and `a-1` gaps of length `2R`.

The predecessor's clamped-source count applies to these scalar intervals,
independently of their clipped affine vertices. At the next mesh `h`,
their length divided by `max(h,1)` integrally or `h` continuously is at
most `4a+64ar`. Each has at most `a+1` sources. R7 therefore bounds
the number of scalar nodes by
`a(a+1)[5+16 theta^-1 log(1+a(1+sqrt(n)))]`, below `K`.
At level zero each source needs at most three nodes. This also bounds
every same-level insertion. No valid cap abort occurs. At level `J`,
`U-beta2<=2d0<=2^-q`, so a valid trial returns.

All invalid trials are finite: each failure inserts a scalar or aborts,
so there are at most `n(b0-1)` completed failures per level. In a failure,
`d0<=Ln s^2/8`, hence `h<=H_0<s` and every inner routine has
`O(1+log(s/h)+log(kn+1))` stages. Capped scalar walks, cell enumeration
and compound tables are finite. Run successive guesses
`(k,b0)=(2^m,2^m+1)`, restarting from original `X` after an abort.
The first simultaneously valid guesses depend only on `a,ceil(kappa)`.

## 7. Growth-independent original-domain replay

A certificate records original equalities and curvature evidence, the
initial domain, each filtering solve's scalar interval unions, anchors,
cells and incumbent, and the final solve and feasible output. A checker:

1. verifies original feasibility and the checked input/width transformation;
2. rebuilds every scalar grid and all clipped-cell vertices, preserving
   cell identities and their actual corrections;
3. recomputes `Q1` state marginals and identifies all scalar cells with
   `m_i(J_i)<=U` by (A10); checks that the next interval unions contain
   all of those cells and stay inside original coordinate bounds;
4. recomputes the final `Q2` minimum and the original feasible output
   value, and checks the requested rational gap.

At each filter, discarded original-feasible points have value greater
than a verified feasible upper bound. Therefore all original optimizers
survive even with invalid guesses, arbitrary anchor locations and domain
expansion at merges. This proves the original-domain lower claim without
growth, optimal-anchor tests, the proximal trajectory or parameter validity.
Failed same-domain solves need not be recorded. A final restricted grid
without the filtering history is insufficient, as in R.

## 8. Repeated rational vertex solves: a different bit ledger

The no-new-denominator assertion in R23 **does not transfer**. A clipped
cell vertex solves equations and can divide by a nonunit subdeterminant.
Here is an explicit bound that pays for that operation.

For each block reduce its original system to an equivalent independent
row system by rational elimination; test consistency as usual. Clear its
row denominators, including the right-hand side, obtaining an integer
matrix `M_B` and integer right-hand side. The bit sizes are polynomial
in `I`. Precompute inverses by adjugate/determinant for every nonsingular
`r x r` column submatrix of `M_B`. There are at most `2^d` such matrices
per block. This supplies both the enumeration in (A8) and a positive
integer

\[
 \Delta=\prod_B\prod_{J:\det M_{B,J}\ne0}|\det M_{B,J}|,
 \qquad\log\Delta\le f(d)\operatorname{poly}(I).            \tag{A20}
\]

Empty determinants have value one. This product need not be numerically
small; its **bit length** is paid. Enumerating column subsets is parameter
work, while selecting independent original rows is polynomial work. No
`I^d` selection of row subsets is used.

Let `Q0` contain original endpoint denominators and those of the initial
feasible block vertices. Let `t` count sequential **batches** of vertex
generation so far, and `E` be the largest negative dyadic mesh exponent.
Every scalar endpoint, anchor, physical vertex and incumbent generated
through that batch lies on the common lattice with denominator

\[
                         Q_t=Q_0\Delta^t2^E.              \tag{A21}
\]

Inductively scalar walks add dyadic offsets to old anchors or endpoints;
trust boxes add dyadic offsets to old feasible centers; integer rounding
produces integers; filtering and merging reuse scalar endpoints. In one
vertex batch, bound-fixed coordinates have the previous common
denominator. Solving `M_J v_J=b-M_fixed v_fixed` introduces at most one
additional factor dividing `Delta`. All vertices of that batch share the
same bound even when the number of cells is large. No output vertex from
the batch is fed into another solve **inside the same batch**. Sequential
inner stages and later outer solves increment `t` separately.

For fixed guesses, the number of batches is at most

\[
 t\le f(k,b_0)(I+q+1)^{C_1},\qquad
 E\le\operatorname{poly}(I)+O(q+\log(k+1)),                 \tag{A22}
\]

with an absolute `C1`: levels are polynomial in `I+q`, failures per
level are at most `n(b0-1)`, and inner stages have the prescribed
logarithmic bound above. The initial vertex feasibility batches add only
a constant. Magnitudes stay within original coordinate bounds. Thus
`log Q_t<=f(d,k,b0) poly(I+q)` with an absolute exponent. This is a
paid polynomial number of denominator increments, rather than a claim
that repeated vertex solves preserve R's original dyadic lattice.

If `Delta_F` is the product of coefficient denominators and `L=P_L/Q_L`,
all objective, correction and proximal values share a denominator
dividing
`8 Delta_F Q_L 2^(2m_phi) Q_t^max(D,2)`.
Explicit charged-degree monomial evaluation and all table entries
therefore have `f(d,k,b0) poly(I+q)` bits with an absolute exponent.
Messages are sums of selected original factors and corrections, not
products of the denominators of previous messages.

Both scalar caps are parameter multiples of `ceil(log(n+b0+2))`.
Equations (A8) and the DP bound leave only this input logarithm raised
to at most `dp`. The inequality `(log u)^s<=(s/e)^s u` for `u>=1`
absorbs it into one absolute input power. Scalar interval enumeration,
cell products, all `3^d` vertex candidates, exact comparisons, evaluation,
the number of batches and the bit ledger above then give (A4).
This also charges repeated cell identities, not merely distinct physical
vertices. There is no numerical subdeterminant parameter in `f`; their
bit lengths are already included in the polynomial input cost.

## 9. Non-box example and limits

**Candidate example.** For `m` blocks, let

\[
 P_j=\{(u_j,t_j,w_j)\in[0,1]^3:
                  u_j+2t_j+3w_j=1\},
\]

and on their product take

\[
 F=\sum_j\{(t_j^2-1/32)^2+(w_j^2-1/128)^2\}
       +\frac1{16}\sum_{j=1}^{m-1}(t_j^2-t_{j+1}^2)^2.     \tag{A23}
\]

Each feasible block is a triangle, so no invertible affine map takes its
two-dimensional feasible set to a two-dimensional box. Its unique
zero-cost point is
`t_j=1/(4sqrt(2)), w_j=1/(8sqrt(2)), u_j=1-7/(8sqrt(2))`,
which is feasible and irrational. All terms are nonnegative. For any
feasible point, writing `delta_t,delta_w` relative to these values,
each quartic is at least its target square times the corresponding
squared displacement. Also
`delta_u=-2delta_t-3delta_w`, and
`delta_u^2+delta_t^2+delta_w^2<=14(delta_t^2+delta_w^2)`.
Consequently (A3) holds with `a=1,g=1/1792`.

On the full original box, unary second derivatives are at most 12;
each pair's second derivative in one incident `t` coordinate is at most
12 before multiplication by `1/16`. At most two pairs are incident.
There is no within-block `t,w` cross term. Thus `L=14` satisfies the
full principal-block bound, hence (A2), and `kappa<=25088` independently
of `m`. Equality bags `{u_j,t_j,w_j}` and path bags
`{t_j,t_(j+1)}` give original `p<=3`; replacing components gives a
path of block identities. Numerical degree is four, `d=3`, and input
length is `O(m log(m+2))`. This is a scope/conditioning example, not a
benchmark or an advantage over its transparent sum-of-squares solution.

**Why clipped vertices are necessary.** In `[0,1]^2` with
`x+2y=1`, the only feasible original square corner is `(1,0)`, whereas
the affine cell is the segment with endpoints `(1,0),(0,1/2)`.
The feasible midpoint `(1/2,1/4)` is not a convex combination of the
feasible square corners. Our compound-state construction includes
`(0,1/2)`. This elementary non-TU fixture illustrates the known
corner-hull obstruction; it does not originate that obstruction.

**Structural boundary.** Small row support and small treewidth do not
bound `d`: the equalities `x_i+x_(i+1)=x_(i+2)` have a width-two
primal graph, but one equality-connected block of size `n`.
The state enumeration here is exponential in `d`, and gives no useful
fixed-parameter result based on `p,a,kappa` alone for that family.
Likewise this note does not include cross-block affine constraints,
arbitrary coupled native integers, or general affine inequality domains.
The original TU result covers some large connected systems excluded here.
Neither theorem dominates the other.

## 10. Evidence and review obligation

The owned exact-arithmetic diagnostic tests arbitrary affine clipped-cell
vertices, lower and upper cell faces, lower-dimensional and empty cells,
mean-preserving convex combinations, quadratic curvature allowances,
scalar cell-identity filtering, and rational denominator growth bounds.
It also checks the arithmetic in (A23). These finite checks are
diagnostics, not proofs or solver performance measurements. The check
directory records the exact commands and actual results. No project-wide
verification or CI inspection was run.

Two independent non-author full reviews must each cover A1--A23, all
algorithmic steps, every example and limitation, local-source comparisons,
state multiplicities, the transformed tree decomposition, actual scalar
filter quantifiers, invalid-trial termination, and the denominator ledger
before any result here is marked accepted.
