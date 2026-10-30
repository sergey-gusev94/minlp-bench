# A two-row path hull strictly strengthens Shor–all-affine-RLT intersected with the vertex-pair LP

Author follow-up, 2026-10-26. Repository sources only. **Provisional: this new
whole claim requires two OTHER whole-claim reviewers.** The author's exact
checks below are not independent review. The two existing forest reviews
concern the preceding forest theorem, not this witness. External priority
for this consequence remains unresolved.

There is an exact rational gap on the connected six-vertex path. One common
full moment matrix passes original-coordinate Shor, products of **every**
pair of valid affine inequalities on the two-row domain, all affine resource
multipliers, and the classical row-vertex-pair LP. It also passes the entire
one-row forest graph hull. A valid forest inequality separates it. Thus this
comparison uses the **intersection** asked about, and is stronger than the
previous comparison whose witness the vertex-pair LP already removed.

The witness has actual row rank two, a four-dimensional original domain,
strictly positive means and observed products, and a full moment matrix of
rank five with every entry positive. No square or square-hypograph
coordinates, additional caps, integrality constraints, or other nonlinear
variables are retained in the result.

## Exact statement and baselines

Index original coordinates by `0,1,2,3,4,5`. Let
\[
 q=(-4,-9,-2,-10,9,-1)^T,\qquad
 P=\{u\in\mathbb R_+^6:\mathbf1^Tu=1,\ q^Tu=0\},\qquad
 E=\{01,12,23,34,45\}.
\]
The retained variables are **all six means** and all five path products:
\[
 H=\operatorname{conv}\{(u,(u_iu_j)_{ij\in E}):u\in P\}.
 \tag{1}
\]
This is the ordinary convex hull. It is compact: its generating graph is a
continuous image of compact `P`, and a convex hull of a compact set in a
finite-dimensional space is compact. The latter follows directly from
Carathéodory's finite bound and compactness of the corresponding product
of the set and a finite weight simplex. No closure convention changes (1).

Define the first baseline `B_S` by the existence of a **full symmetric
6 by 6 matrix** `X`, including every diagonal and nonedge entry. Its moment
functional is
\[
 \mathcal L(1)=1,\quad \mathcal L(u_i)=x_i,\quad
 \mathcal L(u_i u_j)=X_{ij},\quad z_{ij}=X_{ij}\ (ij\in E).
\]
Require original row feasibility, the full Shor matrix
\[
 \begin{pmatrix}1&x^T\\x&X\end{pmatrix}\succeq0,              \tag{2}
\]
every product constraint `L(ell k)>=0` for affine `ell,k` nonnegative on
`P`, and every degree-at-most-two resource identity
\[
 \mathcal L((\mathbf1^Tu-1)\ell)=0,\qquad
 \mathcal L((q^Tu)\ell)=0
 \quad\text{for every affine }\ell.                         \tag{3}
\]
Thus all tight-bound McCormick and diagonal affine-RLT products are included;
so are all affine factors that are valid only after imposing both rows.
In particular `X>=0`, `X1=x`, and `Xq=0` are present. No higher-degree RLT or
factors involving additional nonlinear variables are asserted.

For an even stronger comparison, also require the full one-row graph hull
on the same path, with the same `x,z` (the row `q` need not hold atomwise in
that separate one-row law). Its equivalent matrix from the accepted report is
\[
 M=\operatorname{Diag}(x)
       -\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.      \tag{4}
\]
Below we give an explicit one-row law, so that this optional strengthening
does not depend on merely checking one necessary condition.

The second baseline `B_V` is the **classical vertex-pair LP**. For the full
actual vertex list `v^1,...,v^N` of `P`, require nonnegative weights
`lambda_ab`, `a<=b`, of total one, with
\[
 x=\sum_{a\le b}\lambda_{ab}\frac{v^a+v^b}{2},\qquad
 z_{ij}=\sum_{a\le b}\lambda_{ab}
          \frac{v_i^av_j^b+v_i^bv_j^a}{2}\quad(ij\in E).       \tag{5}
\]
If the LP retains a full second-moment matrix, use this same formula for
every `i,j`; our certificate satisfies that stronger shared-coordinate
version as well. The intersection generally permits independent moment
and LP lifts tied on all retained variables. Our witness uses the **same**
full matrix for both lifts.

Every true law gives (2)–(4). To see (5), write each atom as `V beta` with
`beta>=0`, `1^T beta=1`, and expand its second moments using weights
`beta_a^2` and `2 beta_a beta_b`. Hence `H` is contained in both baselines.
The following rational inequality is valid for `H`:
\[
 \boxed{89x_0+218x_1+164x_2+70x_5
       -382z_{01}-715z_{12}-1000z_{23}
       +1000z_{34}-134z_{45}\ \ge\ \frac{479}{10}.}           \tag{6}
\]
The certificate below belongs to `B_S intersect B_V`, even with (4), and
its left side in (6) equals
\[
 \frac{13876219223}{292563425}
   =\frac{479}{10}-\frac{275137669}{585126850}
   <\frac{479}{10}.                                        \tag{7}
\]
Therefore the containment in that intersection is strict.

## A general sufficient common certificate

This observation explains why the construction passes the complete stated
baselines, without checking a finite surrogate for “all affine.” Let `V`
have some actual vertices of any nonempty polytope
`P={u>=0:1^T u=1,q^T u=theta}` as columns. If
\[
 R=R^T\succeq0,\quad R\ge0\text{ entrywise},\quad
 \mathbf1^TR\mathbf1=1,\qquad
 x=VR\mathbf1,\quad X=VRV^T,                               \tag{8}
\]
then `x` is feasible: `R1>=0` has total one. Also
`X1=x` and `Xq=theta x`, since `V^T1=1` and `V^Tq=theta 1`.
The Shor matrix is
\[
 \begin{pmatrix}\mathbf1^T\\V\end{pmatrix}
 R\begin{pmatrix}\mathbf1&V^T\end{pmatrix}\succeq0.           \tag{9}
\]
For any affine factors `ell(u)=alpha+beta^T u` and
`k(u)=gamma+delta^T u`, put `a=alpha 1+V^T beta` and
`b=gamma 1+V^T delta`. Expansion, including the constant and linear
terms, gives
\[
 \mathcal L(\ell k)=a^TRb.                                 \tag{10}
\]
If both factors are nonnegative on `P`, their evaluation vectors `a,b`
are nonnegative, and (10) is nonnegative entrywise. This proves **every**
affine degree-two RLT product, not just coordinate factors. The two affine
resource equations have zero evaluation vector, so their product with
**any** affine function has zero evaluation. This proves all of (3),
including the original equations as products with the constant one.

For the LP, set
\[
 \lambda_{aa}=R_{aa},\qquad\lambda_{ab}=2R_{ab}\quad(a<b).
 \tag{11}
\]
These weights are nonnegative and sum to one. The coefficient on vertex
`v^a` in the mean map is
`R_aa+sum_{b!=a} R_ab=(R1)_a`. Expanding the symmetric pair products
gives exactly `VRV^T` for **every** original moment entry, and therefore
every retained product and mean agrees. If only some vertices are used in
`V`, all pairs involving unused vertices receive zero weight. No CP claim
about `R` follows from (8); that is precisely the possible source of a gap.

## Explicit rational moment and pair certificates

There is just one positive quality, at coordinate 4. The complete vertex
list, in the order used for the certificate, is
\[
 V=\begin{pmatrix}
 0&0&9/13&0&0\\
 0&0&0&1/2&0\\
 0&0&0&0&9/11\\
 9/19&0&0&0&0\\
 10/19&1/10&4/13&1/2&2/11\\
 0&9/10&0&0&0
 \end{pmatrix}.                                           \tag{12}
\]
Here is a direct completeness proof. Every feasible point must have
positive `u_4` and at least one negative-quality coordinate. For `i!=4`,
let `v(i)` be the two-coordinate vertex with
`v(i)_i=9/(9-q_i)` and `v(i)_4=-q_i/(9-q_i)`. For any `u in P`, define
`beta_i=u_i(9-q_i)/9`. Then
\[
 \sum_{i\ne4}\beta_i
  =\sum_{i\ne4}u_i-\tfrac19\sum_{i\ne4}q_i u_i=1,
 \qquad u=\sum_{i\ne4}\beta_i v(i).
\]
Each displayed vertex is extreme, since its two supported row columns are
independent. These are all the vertices, and their five negative-coordinate
rows form an invertible diagonal matrix after reordering. Thus `P` is a
simplex of affine dimension four. The two original rows have actual rank
two; neither has been replaced by redundant equations or weakened to an
inequality.

Set
\[
 B=\begin{pmatrix}
 52&220&4&4&88\\
 220&1632&880&16&16\\
 4&880&1632&880&16\\
 4&16&880&1632&880\\
 88&16&16&880&832
 \end{pmatrix},\qquad R=B/11788.                            \tag{13}
\]
All entries are positive and their sum is `11788`. The leading principal
minors of `B` are exactly
\[
 52,\quad36464,\quad20763136,\quad5588111360,
       \quad164259692544.
\]
Sylvester's criterion gives positive definiteness. Define the **entire**
full moment matrix by `X=V B V^T/11788`, not by selecting its edge entries
and completing it later. Equations (8)–(11) now certify all the Shor, affine
RLT, resource, and pair-LP requirements simultaneously. All fifteen LP
weights are given exactly by `B_aa/11788` on the diagonal and
`2B_ab/11788` off the diagonal.

For direct inspection its retained means are
\[
 x=\left(\frac{7677}{38311},\frac{853}{5894},
 \frac{4122}{32417},\frac{828}{55993},
 \frac{12087326}{40034995},\frac{6219}{29470}\right),
\]
and its five products, in path order, are
\[
 z=\left(\frac{990}{38311},\frac{90}{2947},
          \frac{162}{55993},\frac{38124}{13830271},
          \frac{1224108}{28596425}\right).                  \tag{14}
\]
The factored definition supplies all 21 independent full-matrix coordinates;
[check-output.json](check-output.json) also lists them explicitly. Every
entry of `X` is positive because each row of `V` is nonzero and nonnegative
and `B` is entrywise positive. Since `V` has column rank five and `R` is
positive definite, `X` has rank five. Its kernel is exactly `span{q}`.
These facts preserve the full original-coordinate PSD certificate rather
than replacing it by an edgewise PSD relaxation.

To certify the complete one-row hull as well, define
`delta_i=x_i-2 sum_{j:ij in E} z_ij`. In original coordinate order these
strictly positive margins are
\[
 \left(\frac{5697}{38311},\frac{2449}{76622},
       \frac{37134}{615923},\frac{48240}{13830271},
       \frac{801715042}{3803324525},
       \frac{50210091}{400349950}\right).                   \tag{15}
\]
An explicit one-row law places mass `4z_ij` at `(e_i+e_j)/2` for each path
edge and mass `delta_i` at `e_i`. The masses sum to
`sum_i x_i-4 sum_E z+4 sum_E z=1`. Its mean is `x`, its product on each
edge is exactly `z_ij`, and other atoms contribute zero to that edge.
Consequently it lies in the entire one-row graph hull. Equivalently,
\[
 M=\operatorname{Diag}(\delta)
        +\sum_{ij\in E}z_{ij}(e_i-e_j)(e_i-e_j)^T\succ0.
\]
The separate one-row law is not claimed to satisfy the quality row atomwise
or to reproduce all unobserved entries of `X`; those are not requirements
of the baseline's one-row graph hull.

## Complete validity proof for the separating inequality

For `u in P`, let
\[
 L(u)=89u_0+218u_1+164u_2+70u_5
       -382u_0u_1-715u_1u_2-1000u_2u_3
       +1000u_3u_4-134u_4u_5.                              \tag{16}
\]
We prove the sharper exact statement
\[
 \min_{u\in P}L(u)=\mu:=\frac{27138359}{566280}
      =\frac{479}{10}+\frac{13547}{566280}.                 \tag{17}
\]

First reduce the support without changing any mean or observed product
in expectation. If a positive support contains an independent triple `I`
of the path, the two-row matrix restricted to `I` has a nonzero kernel
vector `d`. Extend it by zero. Since `1^T d=0`, it has both signs. Let
\[
 a=\min_{d_i<0}\frac{u_i}{-d_i},\quad
 b=\min_{d_i>0}\frac{u_i}{d_i},\quad
 u^+=u+ad,\quad u^-=u-bd.
\]
Both endpoints are feasible, lose at least one positive coordinate, and
weights `b/(a+b),a/(a+b)` give mean `u`. Expansion of an edge product gives
\[
 \mathbb E[U_iU_j]=u_iu_j+ab\,d_i d_j=u_i u_j,
\]
because the support of `d` is independent. It follows that the expectation
of (16) is also preserved. Repeat on each resulting branch. The support
strictly decreases, so the recursion is finite, and at least one terminal
atom has objective no larger than the starting point. Thus a global
minimum occurs on a support with no independent triple.

Every forest on at least five vertices has an independent triple: its two
color classes include one of size at least three. The supports now have
size at most four. On three vertices a support has no independent triple
exactly when it has an edge. On four vertices the allowed induced forests
are exactly a pair of disjoint edges and the four-vertex path: all other
four-vertex forest types have an independent triple. Hence the following
finite family contains every terminal support: singletons; all pairs;
edge-plus-vertex triples; and endpoint unions of disjoint edge pairs.
For this path it contains exactly 43 distinct supports before emptiness
filtering. Distinct qualities ensure no further dependent independent-pair
case is needed. Every nonempty row slice must contain coordinate 4 and
another coordinate. Exactly the following 19 slices remain.

Each such slice is the simplex spanned by `v(i)` for its coordinates
`i!=4`. It has at most three vertices. For clarity, the table gives the
**exact minimum on the whole slice**, not just values at its vertices.

| Support | Minimum of `L` |
|---|---:|
| `0,1,3,4` | `4291067/89388` |
| `0,1,4` | `4291067/89388` |
| `0,1,4,5` | `4531855/94509` |
| `0,3,4` | `801/13` |
| `0,4` | `801/13` |
| `0,4,5` | `42573/871` |
| `1,2,3,4` | `27138359/566280` |
| `1,2,4` | `27138359/566280` |
| `1,2,4,5` | `27138359/566280` |
| `1,3,4` | `109` |
| `1,4` | `109` |
| `1,4,5` | `2547/50` |
| `2,3,4` | `132117/2750` |
| `2,3,4,5` | `5414975/112914` |
| `2,4` | `1476/11` |
| `2,4,5` | `2547/50` |
| `3,4` | `90000/361` |
| `3,4,5` | `5414975/112914` |
| `4,5` | `2547/50` |

Here are the complete finite rules certifying the table, so no numerical
minimization or unverified convexity assertion is needed. On a simplex,
evaluate every vertex. On an edge `u(t)=v+t(w-v)`, put `d=w-v` and define
\[
 C(r,s)=\sum_{ij\in E}c_{ij}(r_i s_j+r_j s_i),
 \quad(c_{01},c_{12},c_{23},c_{34},c_{45})
              =(-382,-715,-1000,1000,-134),
\]
with `a=(89,218,164,0,0,70)`. Its derivative is
`a^T d+C(v,d)+t C(d,d)`. If `C(d,d)!=0`, evaluate
\[
 t=-\frac{a^Td+C(v,d)}{C(d,d)}
\]
when `0<t<1`. If the coefficient vanishes, endpoints suffice (including
the constant case).

For a triangle write `u=v+s d+t e`, where `d=w-v`, `e=r-v`,
`s,t>=0`, `s+t<=1`. Its Hessian and initial gradient are
\[
 K=\begin{pmatrix}C(d,d)&C(d,e)\\C(d,e)&C(e,e)\end{pmatrix},
 \quad g=\binom{a^Td+C(v,d)}{a^Te+C(v,e)}.
\]
If `det K!=0`, evaluate `-(K^{-1})g` when it is feasible. These points,
the vertices, and the edge stationary points exhaust the minimum. Indeed,
a boundary minimum is covered by the edge rules. An interior minimum is
stationary. If its Hessian is nonsingular it is the listed stationary
point. If the Hessian is singular, a nonzero vector in its kernel gives a
line through that stationary point along which the quadratic is constant.
The line reaches the boundary of the compact triangle, where the same
minimum is captured already. This argument covers singular Hessians,
affine functions, and constant functions. Feasible stationary maxima or
saddles can safely be included because they are actual points of the slice.

These explicit rational rules give 55 candidates across the 19 slices;
[check.py](check.py) implements them directly with standard-library exact
fractions and records every slice minimum and attaining point. It also
checks the support list against **all 63 nonempty subsets** on this one
instance. This is a targeted finite certificate of the displayed table,
not reliance on numerical solver output. It reconstructs the accepted
forest support oracle for this specific one-positive-quality case.

All table entries are at least `mu`. Equality is attained at
\[
 u_*=(0,6989/25740,5881/15730,0,100403/283140,0).
 \tag{18}
\]
The entries are nonnegative, sum to one, have `q^T u_*=0`, and substitution
in (16) gives exactly `mu`. This proves (17), hence (6) on each atom and,
by taking expectations, on the entire joint hull. Together with (7), the
strict intersection comparison is proved.

## Relation to earlier work and scope

The accepted input is
`directions/two-row-path-followup/review.md`, SHA256
`c4ac9dd217ec710f77906927f23455fd43502ad037559a7dd2d70b40a5a65e79`.
It already proves the exact forest hull with `O(n^2)` nonnegative PSD
blocks of order at most three, and its rational quadratic support oracle.
Its last comparison explicitly leaves this intersection open. Its
six-variable witness has a nonnegative polarized slack on every row vertex
pair, so the classical pair LP supplies its separating inequality. That
witness is not used here.

The matrix source is `directions/positive-tree-lifts/note.md`, equation
(20). If `R_0` is that integer positive-definite matrix and
`S=diag(1,4,4,4,4)`, then `B=S R_0 S`. Thus the DNN/non-CP ingredient and
the underlying fan obstruction are **classical/reused ingredients**, not
new discoveries in this report. The sufficient barycentric construction
(8) was supplied as a hypothesis in the assignment; (9)–(11) provide its
full proof rather than claiming it as an independently originated idea.

As an optional diagnostic, the source fan matrix is
\[
 A=\begin{pmatrix}
 1&-1&1&0&0\\-1&1&-1&1&0\\1&-1&1&-1&1\\
 0&1&-1&1&-1\\0&0&1&-1&1
 \end{pmatrix}.
\]
Its copositivity follows from the two identities for
`h(a,b,c,d,e)=y^T A y`:
\[
 \begin{split}
 h&=(b-c+d-e)^2+a^2+2ac+2(e-a)b &&(e\ge a),\\
 h&=(a-b+c-d)^2+e^2+2ec+2(a-e)d &&(a\ge e).
 \end{split}
\]
For `T=diag(4,1,1,1,1)`, `TAT` is copositive and
`<TAT,R>=-96/2947`. Hence `R` is not CP: a nonnegative factorization
`R=sum r r^T` would make that pairing nonnegative. **Non-CP alone would
not prove a projected forest gap.** Equations (6)–(18) are the additional
projection-specific proof that the assignment required.

The useful new consequence is the concrete **common-certificate strict
witness** and its exact rational forest inequality. The result applies to
this path and, trivially, relabelings of it; it does not establish strictness
for every forest. It is not an irreducibility theorem, a new CP/DNN identity,
a new vertex-pair LP, or a solver-performance result. There is no solver
integration and no claim that a forest support query alone performs point
separation. The numerical discovery stage optimized directions; the exact
proof validates the final chosen direction.

All final data are rational with explicitly finite encoding. The general
forest oracle has the rational-operation and bit bounds of the accepted
report. This fixed-size certificate additionally requires only a bounded
number of rational additions, products, divisions, determinant calculations,
and comparisons. No exact rational SDP or CP factorization oracle is
assumed. No assertion about extra constraints, arbitrary exact squares,
or square hypographs follows from this graph-only statement without a
separate retained-coordinate argument.

## Frozen inputs and targeted validation

[input-manifest.json](input-manifest.json) records six SHA256-frozen source
files copied under `inputs/`. Existing sources and reviewers were read only.
The independent forest reviews report PASS on the earlier theorem, but no
existing verdict is counted as review of this authored follow-up. The
checker verifies every frozen copy's hash before checking this certificate.

Only the assigned directory was written. Targeted commands actually run
are recorded in [work-log.md](work-log.md). The decisive command is:

```text
python -B research-20261026-joint-convexification/directions/forest-combined-baseline/check.py
```

Result: **PASS**, six frozen inputs verified; exact atom minimum
`27138359/566280`; strict common-baseline gap `275137669/585126850`.
The check covers the 19 nonempty slices and all 55 candidates, singular and
constant boundary behavior of the candidate routine, exact leading minors,
all full moment and resource equations, all fifteen pair weights with full
coordinate agreement, strict positivity, the complete one-row law budgets,
and all 144 coordinate tight-bound RLT slacks. The proof (10), rather than
these 144 examples, certifies the infinite all-affine-RLT family.

A separate call to the frozen accepted support oracle returns the same
minimum through `max(1000-L)`; see
[accepted-oracle-output.json](accepted-oracle-output.json). Both computations are author checks. Neither
is an independent whole-claim review. No project-wide checks, CI inspection,
browsing, downloads, installations, commits, or child tasks were performed.
