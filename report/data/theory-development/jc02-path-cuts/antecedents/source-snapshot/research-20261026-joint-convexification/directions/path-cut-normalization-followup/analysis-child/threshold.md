# An exact scale threshold for the fan path inequality

Provisional research lemma, 26 October 2026. This author report has not
received two OTHER whole-claim reviews. It is not an independent review.
Only repository sources were consulted.

For `x in [0,1]^4` and `U>0`, define

    q_U(x)=1+U²(x1²+x2²+x3²+x4²)
             −2U²x1x2+2U²x2x3−2U²x3x4
             +2U(x1−x2−x3+x4).

This is the accepted fan family member with fan scales `(U,U,1,U,U)`.
Its validity is already established in `directions/positive-tree-lifts/note.md`,
using the local Shaked-Monderer fan matrix and its two elementary
nonnegativity identities. No new validity claim or external priority is
asserted here.

Let `R3` denote one shared full order-five Shor moment matrix, all pairwise
box RLT inequalities including all diagonal caps, and every one of the
four exact triple full quadratic graph moment hulls, sharing all retained
first and second moments of the same matrix. Different triples may have
different laws. This is precisely the strong baseline of the accepted
U=128 witness. No higher moment consistency is imposed.

**Proposed scale-threshold theorem.** For `0<U<=1`, every point of full
Shor/RLT evaluates `q_U` nonnegatively. For every `U>1`, some point of
`R3` evaluates `q_U` strictly negatively. Thus `U=1` is the exact boundary
for whether this particular fan member can strengthen these baselines.
The second part is an existence result. It supplies no quantitative lower
bound on the negative evaluation or explicit rational witness for each U.
The true minimum of `q_U` is zero when `U>=1`, since `(0,1/U,0,0)` is a
zero in the box.

## The small-scale certificate

The polynomial identity

    q_U=(U*x2−1+U*x3−U*x4)²+U²*x1²
          +2U²*x1*(1−x2)+2U(1−U)*x1+2U²*x2*x4

is valid for every U. For `0<U<=1`, every coefficient multiplying an RLT
product or nonnegative linear term is nonnegative. The linear term is
itself in the ordinary certificate cone because
`x1=x1²+x1*(1−x1)`. Consequently the full Shor/RLT evaluation is
nonnegative. No triple constraints are needed in this range.

## The large-scale obstruction

Work instead with `(a,b,d,e)=U*(x1,x2,x3,x4)` in the cube `[0,U]^4`.
The polynomial becomes

    q=1+a²+b²+d²+e²−2ab+2bd−2de+2(a−b−d+e).

For U>1 its zero set contains three positive-length line segments:

    Z0: a=e=0, b=t, d=1−t, 0<t<1;
    ZL: a=b=0, d=1+t, e=t, 0<t<U−1;
    ZR: d=e=0, a=t, b=1+t, 0<t<U−1.

Every stated coordinate lies in `[0,U]`. The segment descriptions are
used only on their open parameter ranges, where all displayed positive
coordinates are interior to their own intervals. Substitution gives zero
identically on every segment. Let `C_U` be the sum of the cone of affine
sums of squares in four variables and the four cones of quadratics
nonnegative on `[0,U]^3`, each embedded on one coordinate triple.
All ordinary RLT generators belong to one of the triple cones.

Suppose `q=s+sum_T p_T` belongs to `C_U`. Every summand is nonnegative
on the cube, so every summand vanishes on all three zero segments. An
affine form whose square occurs in s therefore vanishes on those three
segments. Vanishing on Z0 forces its form to be

    k*(b+d−1)+r*a+v*e.

Vanishing on ZL and ZR forces `r=v=−k`. Thus

    s=lambda*(b+d−a−e−1)², lambda>=0.

We next classify all possible triple summands. The argument uses only
polynomial identities and the fact that a nonnegative differentiable
function vanishing at a point has derivative zero in every coordinate
that is interior to its interval.

If `p=p(b,d,e)` omits a, its restriction to ZR gives
`p(b,0,0)=0` on `1<b<U`, eliminating the constant, b and b²
coefficients. Restricting to Z0 gives

    p=D*(d²−d+bd)+B*e+E*e²+H*be+J*de.

On Z0 both b and d are interior, so `partial_b p=D*d=0` and D=0.
On ZL both d and e are interior; `partial_d p=J*e=0` gives J=0.
The ZL value identity then gives B=E=0. Hence `p=H*be`, with H>=0
by nonnegativity on the cube.

If `p=p(a,d,e)` omits b, its restriction to Z0 first eliminates
constant, d and d² coefficients. Write the rest as

    p=A*a+B*e+C*a²+E*e²+F*ad+G*ae+J*de.

On ZL, the interior derivative in d gives J=0 and its value identity
then gives B=E=0. On ZR the a-axis value identity gives A=C=0.
Thus `p=F*ad+G*ae`, with F,G>=0 by testing e=0 and d=0 respectively.
Reversing `(a,b,d,e)` to `(e,d,b,a)` gives the other two cases:

    omit a: p is a nonnegative multiple of be;
    omit b: p is a nonnegative combination of ad and ae;
    omit d: p is a nonnegative combination of be and ae;
    omit e: p is a nonnegative multiple of ad.

Consequently the putative representation must have the form

    q=lambda*(b+d−a−e−1)²+alpha*ad+beta*be+gamma*ae,
    lambda,alpha,beta,gamma>=0.

The coefficient of a² forces lambda=1. The coefficient of ae would
then give `0=2+gamma`, which is impossible. This proves `q notin C_U`
for every U>1. It also excludes an ordinary SOS/RLT certificate.

## Closedness and the actual strong baseline

The preceding nonmembership gives a strict baseline gap only after
closedness and mass normalization are checked. Here these steps are
elementary, and do not assume that arbitrary SDP images are closed.

For every finite-dimensional space of polynomials restricted to the
full-dimensional compact cube, `p -> integral |p|` is a norm. It vanishes
only for the zero polynomial. On nonnegative polynomials this norm is
`integral p`. In a convergent sequence of elements of `C_U`, choose one
sum decomposition per element. The integral of every nonnegative summand
is bounded above by the integral of the sum. Every summand is therefore
bounded in coefficient norm. Passing to a common subsequence gives
limits in each closed triple nonnegativity cone. The affine-SOS cone is
closed: its Gram matrix is unique in degree two, or alternatively its
Gram matrices are bounded by integrating against the positive definite
affine moment matrix of the cube. The limits provide a decomposition of
the coefficient limit. Hence `C_U` is closed.

Finite-dimensional closed-cone separation gives a linear functional L
with `L(C_U)>=0` and `L(q)<0`. Nonnegativity on affine squares means its
full affine moment matrix is PSD. Since 1 belongs to `C_U`, `L(1)>=0`.
If `L(1)=0`, PSD makes all means zero. The triple cones contain
`a(U−a)` and its coordinate analogues, so every diagonal second moment
is at most zero; PSD gives it at least zero. All diagonals and then all
remaining second moments vanish. Thus L would be zero, contradicting
`L(q)<0`. We may therefore normalize to `L(1)=1`.

For each coordinate triple, L is nonnegative on every quadratic
nonnegative on `[0,U]^3`. Its triple moments belong to the exact compact
quadratic graph hull. Otherwise ordinary separation from that compact
convex hull would give a nonnegative triple quadratic with negative
L-value. This contradiction proves exact triple membership. Conversely,
any full PSD functional with all four exact triple laws is nonnegative
on `C_U`; this includes every pairwise RLT generator. Therefore the
normalized separator is exactly a feasible point of the strong
baseline on `[0,U]^4`. Scaling all coordinates by `1/U` gives a feasible
point of `R3` on `[0,1]^4` with negative `q_U` evaluation.

The one shared full moment matrix is essential in this description.
No common four-variable law or shared higher moments are asserted.

## Checks and limits

The targeted symbolic checker `check_threshold.py` passed. It constructs
all ten coefficients of each generic triple quadratic, imposes exact
segment-value and interior-derivative polynomial identities, and computes
exact rational nullspaces. Their dimensions are respectively 1,2,2,1,
with precisely the bases listed above. It also verifies the one-dimensional
affine kernel and the small-U certificate identity. The zero-segment
ranges, nonnegativity sign restrictions, closure and separation are
proved in the text; they are not inferred from sampled computations.

Command actually run:

    python -B research-20261026-joint-convexification/directions/path-cut-normalization-followup/analysis-child/check_threshold.py

It exited zero. Its output is `checks.json`. No project-wide checks or CI
inspection occurred. Installed SymPy was used for exact algebra; no
packages were installed and no network was used. New writes are confined
to this author directory. Local predecessor source paths and hashes are
recorded in `source-manifest.json`. No equivalent all-U threshold was
found in the inspected predecessor passages, but repository-only evidence
does not establish external priority. This theorem remains provisional
until two OTHER reviewers cover this whole argument.
