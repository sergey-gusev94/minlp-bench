# Independent complete review: positive path cuts and the U128 triple-hull witness

Date: 2026-10-26. Review round: positive-path-triples-second-r2.

**Verdict: the constructive family, exact pricing theorem, and stronger U128
comparison are mathematically correct within the stated scope.** The U128
point satisfies the full dense moment PSD condition, every pairwise box RLT
inequality, and exact cube moment hull membership on every three-variable
subset. Nevertheless, a valid four-variable path inequality evaluates to
−4/17. This proves a strict strengthening beyond all valid triple-supported
quadratic inequalities, including independent exact triple lifts that share
first and second moments. It does not establish a comparison with systems
that identify higher moments across triples.

This is one author-independent whole-result review. I reconstructed the
nonnegativity proof, pricing proof, dense congruence, witness evaluation,
and all four probability certificates, and wrote a separate exact checker.
I did not read the parallel first-r2 or full-r2 reviews, run the author's
checker, or use the parent's replay as evidence. The original author's
`positive-path-cuts-r1/review.md`, Section 5, is the claim under review and
is not counted as an independent review. No children were used.

No priority conclusion follows from this review. The fan, copositive
scaling principle, fixed-dimensional separation, and support enumeration
have local predecessors. No additional mathematical result is proposed
here. The non-SOS, ordered-field, and arbitrary-lift assertions in the
direction note are outside this review.

## 1. Frozen inputs and evidence

The mathematical source files were copied under [inputs](inputs/) before
the exact verification and source comparison. [input-manifest.json](input-manifest.json)
records their repository paths, byte counts, SHA-256 hashes, and freeze
time. There are 24 mathematical/procedural inputs: `AGENTS.md`, the direction note, the
author's review, five relevant manuscript files, the articulation note,
the local Burer–Natarajan–Willemsen text, and seven primary-source
PDF/fulltext pairs. Three additional files seen in discovery searches
(the bibliography, literature audit, and earlier disjunctive exploration)
were also archived, with their later freeze times and discovery-only role
recorded. They supply no mathematical evidence for the verdict. There are
27 frozen inputs in total. Source references below refer to those copies.
The checker verifies every frozen file against the manifest.

[check_independent.py](check_independent.py) uses Python's standard-library
`Fraction`, independent rational elimination, and exact polynomial
coefficient dictionaries. It imports no reviewed implementation and uses
no numerical optimizer. [checks.json](checks.json) contains exact results.
The final run passed **3,193 assertions**, including the 31-support oracle,
degenerate matrices, all 16 box complementations, all four triple measures,
and the 96 predecessor-family orientations. The finite checks accompany
the general proofs below; they do not replace them.

[commands.md](commands.md) records the targeted commands and their scope.
No network, download, installation, solver change, commit, CI inspection,
or project-wide verification was used. All writes for this review are
inside this review directory.

## 2. Nonnegativity, path support, and positive diagonal surplus

Let

\[
A=\begin{pmatrix}
1&-1&1&0&0\\
-1&1&-1&1&0\\
1&-1&1&-1&1\\
0&1&-1&1&-1\\
0&0&1&-1&1
\end{pmatrix},\qquad
h(a,b,c,d,e)=(a,b,c,d,e)A(a,b,c,d,e)^T.
\]

Expanding independently gives

\[
\begin{aligned}
h&=(b-c+d-e)^2+a^2+2ac+2(e-a)b,\\
h&=(a-b+c-d)^2+e^2+2ec+2(a-e)d.
\end{aligned}
\]

For nonnegative arguments, the first expression is nonnegative when
\(e\ge a\), and the second when \(a\ge e\). These cases exhaust the
orthant, including their common boundary. Thus \(A\) is copositive.
Both identities were also verified as polynomial identities in the
independent checker.

For any \(s=(\alpha,\beta,\gamma,\delta,\epsilon)\ge0\), substitute
\((a,b,c,d,e)=(\alpha x_1,\beta x_2,\gamma,\delta x_3,\epsilon x_4)\).
The result is

\[
\begin{aligned}
q_s(x)={}&\gamma^2+\alpha^2x_1^2+\beta^2x_2^2
                    +\delta^2x_3^2+\epsilon^2x_4^2\\
&-2\alpha\beta x_1x_2+2\beta\delta x_2x_3
                    -2\delta\epsilon x_3x_4\\
&+2\alpha\gamma x_1-2\beta\gamma x_2
                    -2\gamma\delta x_3+2\gamma\epsilon x_4\ge0.
\end{aligned}                                                    \tag{1}
\]

This holds on the whole nonnegative orthant, hence on the unit cube.
Zero scales cause no exception. The only mixed terms are the three
edges of the ordered path \(1-2-3-4\). Deleting vertex 3 of the fan
leaves the path in original fan order \((1,2,4,5)\); these become the
four coordinates of (1).

Use the manuscript's moment pairing
\(\mathcal L(q)=q_0+\sum_i a_im_i+\sum_i b_iY_{ii}
+\sum_{i<j}c_{ij}Y_{ij}\), with each mixed monomial counted once.
For an exact box atom plus diagonal surplus \(\sigma_i\ge0\), (1)
evaluates to

\[
q_s(x)+\alpha^2\sigma_1+\beta^2\sigma_2
              +\delta^2\sigma_3+\epsilon^2\sigma_4\ge0.
\]

Mixtures preserve this inequality. Therefore it is valid on both the
compact path moment hull \(K(P_4)\) and the positive-diagonal-surplus
hull \(H(P_4)\). This uses the actual definitions in manuscript
Section 2, equations `eq:set:hulls` and `eq:set:pairing`, and Section 7,
`graph:signed-hull`. It requires four means, four diagonals, and the
three path products; no nonedge product enters the cut.

The matrix and its copositivity are prior inputs: Shaked-Monderer,
Lemma 7.1, printed/PDF p.16, gives this literal matrix. Section 2.2,
p.4, already states invariance under positive diagonal congruence.
The direct identities above also justify zero scales without appealing
to invertible congruence. The 2017 corrigendum identifies errors around
Lemma 6.2 and the resulting general graph classifications; it does not
withdraw Lemma 7.1. Our direct validity proof does not depend on those
classifications. See the precise source paths in Section 8.

## 3. Exact separation, including singular supports and bit complexity

At normalized candidate moments \((m,Y)\), expansion of (1) gives
\(\mathcal L(q_s)=s^TBs\), where

\[
B=\begin{pmatrix}
Y_{11}&-Y_{12}&m_1&0&0\\
-Y_{12}&Y_{22}&-m_2&Y_{23}&0\\
m_1&-m_2&1&-m_3&m_4\\
0&Y_{23}&-m_3&Y_{33}&-Y_{34}\\
0&0&m_4&-Y_{34}&Y_{44}
\end{pmatrix}.                                                   \tag{2}
\]

Homogeneity proves that every scale inequality holds exactly when

\[
\mu(B):=\min\{s^TBs:s\ge0,\ \mathbf1^Ts=1\}\ge0.               \tag{3}
\]

The zero scale is trivial; every other nonnegative scale has positive
coordinate sum and can be normalized. No PSD assumption on \(B\) is used.

For each nonempty \(S\subseteq\{1,\ldots,5\}\), form

\[
K_S\binom{s_S}{\lambda}
=\begin{pmatrix}B_{SS}&-\mathbf1\\\mathbf1^T&0\end{pmatrix}
  \binom{s_S}{\lambda}
=\binom{0}{1}.                                                    \tag{4}
\]

If \(K_S\) is nonsingular, solve it exactly and retain the solution
when \(s_S\ge0\). Extend by zeros. Its value is \(\lambda\), since
\(s_S^TB_{SS}s_S=\lambda\mathbf1^Ts_S=\lambda\).
The least retained value equals (3).

Here is the completeness proof, including degeneracy. Compactness gives
a global minimizer; choose one with the smallest positive support \(S\).
It is in the relative interior of that face, so stationarity gives (4).
If \(K_S\) were singular, a nonzero pair \((v,\eta)\) would satisfy
\(B_{SS}v=\eta\mathbf1\) and \(\mathbf1^Tv=0\).
Symmetry and stationarity give

\[
\eta=s_S^TB_{SS}v=(B_{SS}s_S)^Tv
      =\lambda\mathbf1^Tv=0.
\]

Necessarily \(v\ne0\), and its zero sum means it has both signs.
Along \(s_S+tv\), the coordinate sum stays one and the objective
stays constant, because both the first-order change and \(B_{SS}v\)
vanish. Move to the first boundary point in one direction. It is a
global minimizer with smaller positive support, a contradiction.
Thus at least one minimizing support has nonsingular \(K_S\).
Every retained point is feasible, so saddles or nonoptimal stationary
points cannot create a value below the true minimum. No off-support
KKT inequalities or Hessian sign filter is needed.

Singular systems can therefore be omitted in exact arithmetic. If one
instead retains feasible stationary solutions of a singular system,
they all have the same objective: for normalized solutions \(u,v\),
\(B_{SS}u=\lambda\mathbf1\) and \(B_{SS}v=\rho\mathbf1\) imply
\(\lambda=v^TB_{SS}u=u^TB_{SS}v=\rho\).
Singleton supports are always nonsingular bordered systems and ensure
that the list is nonempty.

There are \(2^5-1=31\) systems, each of order at most six.
For rational input of encoding length \(L\), clearing denominators in
each fixed-size system gives integers of bit length \(O(L)\).
The determinants and Cramer numerators have polynomial bit length;
exact elimination, comparisons, normalization, and the resulting
quadratic cut coefficients therefore take polynomial bit work in
\(L\). The output scales and optimum are rational. This is an exact
fixed-size oracle, not a new general fixed-dimensional algorithm.

The independent checker recovers the U128 minimum

\[
\mu(B_{128})=-\frac{10824}{11613255883}
\]

at

\[
s^*=\frac{(163493120,177339008,1468443,177339008,163493120)}
                  {683132699}.                                  \tag{5}
\]

In this instance all 31 bordered systems are nonsingular; 28 yield
nonnegative candidates and three are rejected. Thus this witness alone
does not exercise the singular branch. Separate checks on the zero,
all-ones, and negative-all-ones matrices each encounter 26 singular
systems and five singleton candidates, with minima 0, 1, and −1.
The identity matrix gives 1/5, and a matrix with one negative diagonal
entry exercises both singular and rejected supports with minimum −1.
The general proof, rather than these fixtures, establishes completeness.

The exact argument is already in manuscript Appendix D,
Proposition `comp:family-separation`, with 15 supports for four
nonnegative parameters. It is also in the earlier articulation note,
“Strict copositivity by simplex faces.” Moving from four parameters
to five changes the count from 15 to 31, not the method.

## 4. U128: dense positive definiteness, RLT, triangles, and separation

The frozen direction note supplies

\[
R=\begin{pmatrix}
52&55&1&1&22\\55&102&55&1&1\\1&55&102&55&1\\
1&1&55&102&55\\22&1&1&55&52
\end{pmatrix}.
\]

Independent elimination gives leading principal minors

\[
52,\quad2279,\quad81106,\quad1364285,\quad2506404.
\]

All are positive, so \(R\succ0\) by Sylvester's criterion.
Direct full-matrix pairing, including both symmetric off-diagonal
entries, gives \(\langle A,R\rangle=-24\).

For \(I=(1,2,4,5)\) in original fan indices, define
\(m_i=R_{3,I_i}/(102U)\) and
\(X_{ij}=R_{I_i,I_j}/(102U^2)\). In constant-first order,

\[
M_U=\begin{pmatrix}1&m^T\\m&X\end{pmatrix}
=\frac1{102}D_U R_{(3,1,2,4,5),(3,1,2,4,5)}D_U,
\quad D_U=\operatorname{diag}(1,U^{-1},U^{-1},U^{-1},U^{-1}).       \tag{6}
\]

The leading entry is exactly one, because \(R_{33}=102\).
For \(U>0\), (6) is an invertible congruence of a positive definite
matrix, proving full dense \(M_U\succ0\). This concerns every pair,
including nonedges, rather than just a path completion.

At \(U=128\), write \(D=102\cdot128^2=1671168\). Then

\[
m=\frac{(1,55,55,1)}{13056},\qquad
X=\frac1D\begin{pmatrix}
52&55&1&22\\55&102&1&1\\1&1&102&55\\22&1&55&52
\end{pmatrix}.                                                   \tag{7}
\]

All means lie strictly between zero and one. For each of the 16 ordered
pairs, including diagonal pairs, the checker evaluates all four slacks

\[
X_{ij},\quad m_i-X_{ij},\quad m_j-X_{ij},\quad
1-m_i-m_j+X_{ij}.
\]

Their minimum is exactly \(1/D\). Thus all 64 listed slacks are
strictly positive. The list includes symmetry duplicates and repeated
diagonal caps; it still checks all full pairwise box RLT constraints.

For a triple \(i<j<k\), order its triangle slacks by pivots
\(i,j,k\), followed by the sum inequality. The numerators over the
common denominator \(D\) are:

| Triple | Pivot i | Pivot j | Pivot k | Sum inequality |
| --- | ---: | ---: | ---: | ---: |
| 123 | 73 | 6985 | 7093 | 1657017 |
| 124 | 52 | 7006 | 160 | 1663950 |
| 134 | 160 | 7006 | 52 | 1663950 |
| 234 | 7093 | 6985 | 73 | 1657017 |

Here a pivot-i slack is \(m_i-X_{ij}-X_{ik}+X_{jk}\), and the
sum slack is \(1-m_i-m_j-m_k+X_{ij}+X_{ik}+X_{jk}\).
Consequently the exact triangle minimum is
\(52/D=13/417792>0\).

At scales \((U,U,1,U,U)\), (1) becomes

\[
q_U=1+U^2\sum_i x_i^2-2U^2x_1x_2+2U^2x_2x_3-2U^2x_3x_4
                  +2U(x_1-x_2-x_3+x_4).                         \tag{8}
\]

It is nonnegative by Section 2 and vanishes at
\((0,1/U,0,0)\) when \(U\ge1\), so its true box minimum is zero.
Using (6), each scale-weighted moment in fan order is its entry of
\(R/102\). Hence

\[
\mathcal L(q_U)=\langle A,R\rangle/102=-4/17.                    \tag{9}
\]

For \(U=128\), the square coefficients are 16384, the mixed
coefficients are \((-32768,32768,-32768)\), and the linear
coefficients are \((256,-256,-256,256)\), exactly as claimed.
The checker obtains (9) independently by polynomial evaluation as well
as matrix evaluation. Equation (9) is the value at the exhibited
relaxation point; it is not asserted to be the optimal relaxation value.

For comparison, the same independent calculations at \(U=64\) give
RLT minimum \(1/417792\), but triangle minimum \(-1/34816\).
The valid predecessor row

\[
x_1^2+26x_1(1-x_2-x_4)+169x_2x_4
\]

evaluates to \(-39/139264\). It belongs to manuscript Section 4's
family with \((x,y,z)=(x_2,x_4,x_1)\), \(h=d_1=d_2=0\),
\(d_3=1\), \(k=13\). Thus U64 proves only the PSD–pairwise-RLT
gap. It cannot establish the triple-hull comparison. U128 repairs
this precise limitation while keeping (9).

## 5. All four exact triple hull certificates

An explicit probability measure on \([0,1]^3\) certifies membership
in the exact first/second moment hull. The constant, three means,
three squares, and three distinct products must all match. No claim
about a sampled inequality family suffices for this step.

For type A, use coordinates in the order \((x_3,x_1,x_2)\):

| Atom | Coordinates in that order | Weight |
| --- | --- | --- |
| A1 | \((51/3520,1/7040,1/7040)\) | \(3025/10404\) |
| A2 | \((0,5303/6016,5609/6016)\) | \(2209/55172412\) |
| A3 | \((0,0,8939/1409088)\) | \(2100575919/3223439156\) |
| A4 | \((0,0,0)\) | \(104945/1823556\) |

Every weight is strictly positive, their sum is exactly one, and every
atom coordinate lies in \([0,1]\). The largest coordinate is
\(5609/6016<1\), and the smallest weight is
\(2209/55172412>0\). Exact rational multiplication gives

\[
\sum_r w_r a_r=\frac{(55,1,55)}{13056},\qquad
\sum_r w_r a_ra_r^T
 =\frac1D\begin{pmatrix}102&1&1\\1&52&55\\1&55&102\end{pmatrix}.
                                                                    \tag{10}
\]

These are precisely the restrictions of (7) in the stated order.
For example, the first coordinate is nonzero only at A1, and its mean
is \((3025/10404)(51/3520)=55/13056\). The checker verifies every
entry of (10), including diagonal squares and both matrix orders.

For type B, use coordinates in the order \((x_4,x_1,x_2)\):

| Atom | Coordinates in that order | Weight |
| --- | --- | --- |
| B1 | \((13/32,11/64,1/128)\) | \(1/5304\) |
| B2 | \((0,37/64,473/640)\) | \(5/65416\) |
| B3 | \((0,0,5959/1284480)\) | \(6713415/7496422\) |
| B4 | \((0,0,0)\) | \(31663/303909\) |

Again every weight is strictly positive and their sum is exactly one.
The largest atom coordinate is \(473/640<1\), and the smallest weight
is \(5/65416>0\). Independent multiplication gives

\[
\sum_r w_r a_r=\frac{(1,1,55)}{13056},\qquad
\sum_r w_r a_ra_r^T
 =\frac1D\begin{pmatrix}52&22&1\\22&52&55\\1&55&102\end{pmatrix}.
                                                                    \tag{11}
\]

The vector and matrix in (7) are invariant under path reversal
\(\rho:(x_1,x_2,x_3,x_4)\mapsto(x_4,x_3,x_2,x_1)\).
Thus the four certificates, with no implicit reordering, are:

| Triple as a set | Ordered coordinates | Certificate |
| --- | --- | --- |
| {1,2,3} | (3,1,2) | A |
| {2,3,4} | (2,4,3) | A after reversal |
| {1,2,4} | (4,1,2) | B |
| {1,3,4} | (1,4,3) | B after reversal |

Reversal here permutes labels. It is distinct from the box
complementations \(x_i\mapsto1-x_i\) in Section 7. The checker checks
all four ordered certificates directly against (7), rather than only
assuming the symmetry. Their coordinate sets are exactly the four
three-element subsets of \(\{1,2,3,4\}\).

The origin weights A4 and B4 are necessary parts of normalization.
Omitting them would not give probability measures with the claimed
moments. The large denominators cause no exact-arithmetic problem;
no decimal rounding is used.

## 6. What the certificates prove, and the boundary at higher moments

Define

\[
R_3=\{(m,X):M(m,X)\succeq0,\quad
 (m_T,X_{TT})\in\mathcal Q_3\text{ for each }|T|=3\},
\]

where all triples share the same retained means and degree-two
coordinates. One may explicitly add pairwise box RLT to this definition;
it is already satisfied here and is also implied on each pair by the
triple membership. Equations (6), (10), and (11) prove that (7) belongs
to \(R_3\). Equation (9) proves that it violates a valid path cut.
Therefore

\[
R_3\cap\{\mathcal L(q_{128})\ge0\}\subsetneq R_3.
\]

For every nonnegative quadratic \(r\) supported on a triple \(T\),
its evaluation at (7) is \(\sum_a w_a r(a)\ge0\) using that
triple's measure. Thus the argument covers **all** valid triple-supported
quadratic inequalities simultaneously, including every parameter and
orientation of the existing family. It also covers valid inequalities
on smaller supports, by selecting a triple containing that support.
Dense PSD consequences cannot reject (7), since its full moment matrix
is positive definite. This is a strict comparison against a precisely
specified stronger baseline, not evidence from finitely many sampled cuts.

More generally, if each triple has its own auxiliary variables and its
projected feasible set contains the exact triple moment hull, choose
feasible auxiliaries for each representing measure independently.
Their common means and degree-two entries already match (7). This
covers independent exact tetrahedral lifts and independent valid local
systems using additional moments. It is the same independence condition
made explicit in Appendix D, Proposition `comp:gain-bound` and its
following discussion. The manuscript's model X fits this condition.

Agreement through degree two does not make these measures restrictions
of one joint law, or even force agreement on the full bivariate laws
on overlaps. As a concrete check, the two displayed base measures give
different values to the shared cubic \(x_1^2x_2\):

\[
\mathbb E_A[x_1^2x_2]=\frac{4009679}{138239016960},\qquad
\mathbb E_B[x_1^2x_2]=\frac{253}{13369344}.
\]

Both values were checked exactly and are unequal. Consequently these
particular certificates cannot simply be pasted into a formulation
that identifies that cubic across triples. This does not prove that
such a formulation excludes (7): other local extensions might agree.
No feasibility or gap claim against the manuscript's K system with
shared higher monomials, general four-variable RLT/localizing systems,
or other shared certificates is established here. Conversely, ordinary
sharing of the original degree-two moments is fully covered.

As a redundant implementation check, the independent checker rebuilds
the predecessor polynomial from manuscript `family:definition`, eliminates
its unrestricted scalar \(h\), and applies the 15-support calculation
to the resulting four-parameter matrix. For each of four triples it
checks three choices of distinguished coordinate and all eight
independent box complementations: 96 orientations in total. Their
smallest simplex value is
\(31663/127111823360>0\), as reported by the author. The atom
certificates, rather than this finite family computation, prove exact
triple hull membership.

## 7. Complementations, general bounds, and larger models

For a selected set of complemented coordinates, write
\(z_i=b_i+a_ix_i\), with \((b_i,a_i)=(1,-1)\) if complemented
and \((0,1)\) otherwise. The exact transformed moments are

\[
\begin{aligned}
m'_i&=b_i+a_im_i,\\
Y'_{ij}&=b_ib_j+b_ia_jm_j+b_ja_im_i+a_ia_jY_{ij}.
\end{aligned}                                                     \tag{12}
\]

This includes \(Y'_{ii}=1-2m_i+Y_{ii}\) when complemented.
The affine homogenization gives an invertible congruence
\(M'=TMT^T\), preserving PSD and positive definiteness.
Bound-product RLT rows are permuted. Pushing forward any cube measure
preserves exact triple hull membership. Diagonal surplus is unchanged
because \(a_i^2=1\).

A complemented family member is valid on the box. Its square
coefficients remain \(\alpha^2,\beta^2,\delta^2,\epsilon^2\), and
its mixed support stays on the same path. It is therefore valid on
\(H(P_4)\) as well. Pricing that orientation means using (12) in (2).
There are 16 choices and at most \(16\cdot31=496\) bordered systems
for a prescribed ordered path. Exact checks of all 16 transformations
verify (12), moment congruence, RLT permutation, path support, unchanged
square coefficients, polynomial evaluation, and the corresponding
pricing calculations.

Complementing coordinates 3 and 4 changes the mixed signs
\((-,+,-)\) to \((-,-,-)\). Applying the same involution to the
witness and the polynomial preserves −4/17, dense positive definiteness,
strict RLT, and all exact triple memberships. Thus the construction also
has a submodular path orientation. No nonrepresentability conclusion is
needed for this statement.

For finite bounds \(\ell_i\le y_i\le u_i\), put
\(w_i=u_i-\ell_i>0\) and \(x_i=(y_i-\ell_i)/w_i\).
The moment substitutions are

\[
m_i^x=\frac{m_i^y-\ell_i}{w_i},\qquad
Y_{ij}^x=\frac{Y_{ij}^y-\ell_im_j^y-\ell_jm_i^y+\ell_i\ell_j}
                   {w_iw_j}.                                    \tag{13}
\]

Substitute (13) into the linear cut. It remains linear in the original
first and second moments and uses the same path pairs. Its square
coefficients are the original nonnegative square coefficients divided
by \(w_i^2\), so positive diagonal surplus still increases the value.
The checker verifies evaluation invariance for rational nonzero lower
bounds and unequal positive widths. Fixed variables have zero width
and must be substituted directly, rather than divided by zero.

In a larger model, select an ordered four-variable path and evaluate
the row on those retained means, diagonals, and products. Every feasible
box point satisfies it, so extra coupling constraints and integrality
restrictions preserve validity. The strict witness comparison is proved
for the stated relaxation on four variables; it does not say that this
particular witness satisfies arbitrary additional constraints in an
application. If the model does not retain a required square or path
product, that coordinate is needed before the row can be imposed as
written.

## 8. Actual local predecessors and priority boundaries

The following are primary sources or the specific repository mathematics
being compared. PDF page numbers refer to the frozen local files; printed
page numbers are given where they differ. The accompanying extracted
texts were generated locally from these PDFs.

1. **Known fan and scaling.**
   `literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf`,
   Section 2.2, p.4; Lemma 7.1, p.16. The literal A, copositivity,
   non-SPN status, and positive diagonal congruence are already there.
   `literature/papers/monderer2017-corrigendum-to-spn-graphs-when/original.pdf`,
   p.1 and Theorem 1, p.2, limits the separate T_n claims. The present
   constructive proof requires no uncorrected classification result.

2. **Burer–Dong's stronger cone separation framework.**
   `literature/papers/burer2013-separation-and-relaxation-for-cones/original.pdf`,
   Introduction, PDF p.5 / printed p.345, explicitly applies small cones
   to selected variable subsets in larger models and discusses variable
   scaling. Corollary 1, PDF p.20 / printed p.360, separates the full
   order-five completely positive cone. Corollary 4, PDF p.27 / printed
   p.367, separates the homogenized four-variable box moment cone.
   Example 5 on p.367 discusses copositive cuts and order-five completely
   positive submatrices. These frameworks already encompass validity of
   fan cuts and stronger exact four-variable separation. The present
   restricted family offers explicit sparse rows and a small rational
   pricing routine; it does not introduce four-variable separation or
   copositive improvements over SDP–RLT in general.

3. **Qualizza–Belotti–Margot sparse PSD cuts.**
   `literature/papers/qualizza2012-linear-programming-relaxations-of-quadratically/original.pdf`,
   Section 3.2, pp.4–5, equations (3.1)–(3.2), uses
   \(v^T\widetilde Xv\ge0\). Section 3.3, pp.5–6, gives SPARSE1,
   SPARSE2, and MINOR variants from sparse vectors and principal
   submatrices. Since (6) is positive definite, every one of these PSD
   consequences already holds. The fan cut supplies a valid quadratic
   beyond those PSD consequences. Sparsity and adding linear rows in
   lifted moments are established ideas.

4. **Dey–Kazachkov–Lodi–Muñoz sparse eigen-cuts.**
   `literature/papers/dey2022-cutting-plane-generation-through-sparse/original.pdf`,
   pp.3–4, defines the same full moment matrix and equations (2)–(4)
   restrict \(v^TMv\ge0\) by vector support. Section 3, pp.6–8,
   connects their separation to sparse PCA. These cuts cannot exclude a
   positive definite M either. The folder's year is a repository record;
   the local PDF itself is dated February 18, 2021. The distinction here
   is the enforced cone, not the generic use of small supports.

5. **Exact triple hulls predate this witness.**
   `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`,
   Corollary 4 and Section 4, Theorem 7, p.9, give exact representations
   for triangulated polytopes in at most three variables. The discussion
   explicitly treats the three-cube and six tetrahedra, mentioning a
   five-tetrahedron alternative. Theorem 6, pp.7–8, is exact for boxes
   in two variables and must not be mislabeled an exact triple result.
   Manuscript Appendix D, equation `comp:exact-lift`, specializes the
   tetrahedral construction to five DNN_4 blocks. Those exact triple
   predecessors already enforce every triple quadratic inequality;
   the U128 distributions prove a four-variable cut can still be missing
   when these lifts share just the original moments.

6. **Existing explicit family and 15-system pricing.**
   `paper-box-quadratic-hulls/sections/04-family.tex`,
   `family:definition`, `family:valid`, and `family:lmi`, defines and
   validates the three-variable family and its COP_4/SPN formulation.
   `appendices/D-comparison-tools.tex`, Proposition
   `comp:family-separation`, already contains the full singular-support
   argument. Its `comp:gain-bound` specifies independent auxiliaries.
   `sections/08-computation.tex`, `comp:protocol`, defines B, F, K,
   A, and X, including shared higher monomials in K. Thus B and F and
   independent X are covered by the present strict comparison; a blanket
   assertion about K is not justified.

7. **Other established local triple strengthenings.**
   `literature/papers/anstreicher2025-extended-triangle-inequalities-for-nonconvex/original.pdf`,
   Section 4, equations (14)–(16), Lemmas 4–5, uses a trilinear auxiliary
   and switched/permuted SOC constraints. Valid individual triple
   formulations with independent auxiliary choices are covered by the
   representing-measure argument. This is not a claim about arbitrary
   global identifications of additional moments.

8. **Earlier four-variable path gaps.**
   `research-20261001/three-var-completeness/sources/burer-natarajan-willemsen-2504.03996v3.txt`,
   Example 4, equation (3), already has an all-positive-diagonal
   submodular four-variable path with a gap. Section 6.4, Proposition 12,
   printed p.43, verifies the original gap. The following discussion on
   p.44 gives a rational negative value after full RLT and triangles.
   Therefore a path gap beyond SDP–RLT, even beyond triangles, is not
   itself a new claim. The reviewed U128 comparison goes further by
   providing exact membership in every triple cube moment hull.

9. **Earlier support enumeration in this repository.**
   `research-20261002/new-direction/articulation-copositive-elimination.md`,
   “Two exact calculations in at most p variables,” already presents
   the same simplex-face procedure and polynomial bit-length reasoning.
   The 31-system application should be credited as a specialization.

These comparisons establish meaningful boundaries, not publication
priority for the explicit family, rational R, or all-triple witness.
The offline repository search is not an exhaustive historical search.
Priority remains unresolved and must remain so in a resulting claim.

## 9. Claim-by-claim disposition and practical limits

| Claim | Disposition |
| --- | --- |
| Fan copositivity and scaled validity | Accepted; elementary proof checked; fan and scaling are prior inputs. |
| Three mixed path terms and validity on H with positive diagonal surplus | Accepted; all square coefficients are nonnegative. |
| Exact evaluation by the stated 5×5 B | Accepted, with mass normalized to one. |
| All nonnegative scales priced by 31 bordered systems | Accepted, including singular-support logic and rational bit complexity. |
| All 16 box complementations | Accepted; at most 496 systems per prescribed ordered path. |
| U128 dense moment positive definiteness | Accepted by the explicit congruence and exact principal minors. |
| U128 strict RLT and triangles | Accepted; minima 1/1671168 and 13/417792. |
| Every triple in the exact cube moment hull | Accepted; all atom weights, bounds, orders, reflected copies, and moments verified. |
| q128 nonnegative with true minimum zero and witness value −4/17 | Accepted. |
| Strict strengthening over dense PSD plus every triple quadratic inequality | Accepted. |
| Independent exact triple lifts sharing original first/second moments | Accepted. |
| Formulations sharing higher moments or certificates across triples | Not established; explicit measures even disagree on a shared cubic. |
| U64 proves the stronger comparison | Rejected; it violates known triple inequalities. |
| New scaling principle, new general oracle, or established priority | Unsupported and not claimed. |
| Completeness of the family for the path hull, runtime benefit, or general MINLP speedup | Not established. |
| Non-SOS and arbitrary finite-lift assertions | Outside this review. |

The practical contribution is credible: a single row uses only four
means, four squares, and three path products, and its validity and
separation can be checked with small exact rational calculations. U128
shows that such a row can add strength even after every independent
triple quadratic strengthening is present.

The scope of “cheap” is the fixed selected path. A dense n-variable
graph can contain O(n^4) simple four-vertex paths; up to 12 orders
modulo reversal occur on a four-element set. The 496 bound does not
include searching all paths or selecting useful rows. Floating-point
near-singularity handling needs separate care; the theorem's permission
to omit exactly singular systems is not permission to discard poorly
conditioned invertible ones without losing separation completeness.

The raw −4/17 evaluation also depends on scaling the cut. The much
smaller normalized value in (5) uses the simplex normalization of its
five scales, not a universal measure of cut efficacy. No benchmark,
cut-pool policy, numerical robustness study, or branch-and-bound gain
was established here. These limits leave the exact mathematical
separation and the stronger all-triple comparison intact.
