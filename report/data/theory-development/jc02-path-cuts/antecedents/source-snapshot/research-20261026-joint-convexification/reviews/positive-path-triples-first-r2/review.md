# Independent constructive review: scaled fan cuts and the U=128 triple-hull witness

Date: 2026-10-26. Fresh second-round review of the narrower constructive
claim. The mathematical inputs are frozen under `inputs/`; their SHA-256
digests and sizes are in [input-manifest.json][manifest]. I am not the
author of the U=128 construction. I did not read, import, or execute its
author's checker. The separate checker here uses Python standard-library
integer and `Fraction` arithmetic, including its own linear elimination.

**Verdict: pass within the stated scope.** The scaled sparse fan cuts are
valid on the unit box and on the positive-diagonal-surplus path hull.
Exact separation requires at most 31 bordered rational systems of order
at most six for a selected path and orientation. Singular systems can be
skipped without losing the minimum. All 16 coordinate complementations
therefore require at most 496 such systems. The bit-complexity statement
holds for rational input and exact arithmetic.

The NEW U=128 witness passes the full dense positive-definite moment
condition, every pairwise RLT inequality, and every independent exact
three-variable box first/second-moment hull. All four supplied probability
laws are correct, including their coordinate assignments. Its evaluation
of the valid fan cut is exactly −4/17, while the cut's true box minimum is
zero. Thus this cut strictly strengthens full PSD–RLT plus **all** valid
triple-supported quadratic inequalities, not merely a selected family.

This conclusion concerns triples sharing first and second moments with
independent auxiliary variables. It does not assert compatibility of their
higher moments. It gives no conclusion about formulations that identify
higher moments across triples, four-variable localizing constraints,
arbitrary semidefinite lifts, non-SOS proofs, or ordered-field arguments.
Those latter proofs were not reviewed. No new stronger theorem is proposed
in this report.

The U=128 construction originated in [the earlier review, Section 5][r1].
That report is an author source for this new witness and cannot count as
an independent review of it. This report contributes one other complete
independent review. I have not credited any other review with covering it;
the requested second other reviewer must be established separately.

## 1. Inputs and definitions

The core author input is [the constructive portion of the path note][note].
The new stronger witness and its rational laws are in [Section 5 of the
earlier report][r1]. Their frozen SHA-256 digests are, respectively,

```text
b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db
45ce03b9af395ae4d81c4953f3fe37b0de263ca7d258d68906556fed0c6ff311
```

There are 16 frozen input files in total. References below point to those
copies, so this verdict remains tied to exact inputs if other agents
subsequently edit the live sources. The root AGENTS.md requires targeted
local checks, and no project-wide verification or CI inspection occurred.
Only repository sources were used. No network, download, installation,
solver integration, solver call, commit, or subagent was used.

For path order 1–2–3–4, write

\[
K(P_4)=\operatorname{conv}\{(x,(x_i^2)_{i=1}^4,
                       x_1x_2,x_2x_3,x_3x_4):x\in[0,1]^4\}.
\]

The all-positive hull is \(H(P_4)=K(P_4)+D_+\), where \(D_+\) adds arbitrary
nonnegative surplus only to the four square coordinates. This is the
definition in [Section 7][graph], consistent with [the dense moment
definitions in Section 2][setting]. For a quadratic \(q\), its moment
evaluation \(\mathcal L_{m,Y}(q)\) replaces \(x_i\) by \(m_i\) and
\(x_ix_j\) by \(Y_{ij}\), keeping the constant unchanged. Mixed monomial
coefficients include the factor two when the polynomial is written as a
symmetric quadratic form.

## 2. Standalone validity proof, including zero scales and surplus

Let

\[
A=\begin{pmatrix}
1&-1&1&0&0\\
-1&1&-1&1&0\\
1&-1&1&-1&1\\
0&1&-1&1&-1\\
0&0&1&-1&1
\end{pmatrix},\qquad h(u)=u^TAu.
\]

For \((a,b,c,d,e)\in\mathbb R_+^5\), exact polynomial expansion gives

\[
\begin{aligned}
h(a,b,c,d,e)
  &=(b-c+d-e)^2+a^2+2ac+2(e-a)b,\\
h(a,b,c,d,e)
  &=(a-b+c-d)^2+e^2+2ec+2(a-e)d.
\end{aligned}
\]

If \(e\ge a\), every term of the first expression is nonnegative. If
\(a\ge e\), use the second. Together they cover the entire nonnegative
orthant, including all boundary points. This proves copositivity of A
directly; no non-SPN assertion is needed for validity. The checker verifies
both identities by exact monomial-coefficient comparison.

For \(s=(\alpha,\beta,\gamma,\delta,\epsilon)\ge0\), substitute
\((a,b,c,d,e)=(\alpha x_1,\beta x_2,\gamma,\delta x_3,\epsilon x_4)\).
The resulting polynomial is

\[
\begin{aligned}
q_s(x)={}&\gamma^2+\alpha^2x_1^2+\beta^2x_2^2
                  +\delta^2x_3^2+\epsilon^2x_4^2\\
&-2\alpha\beta x_1x_2+2\beta\delta x_2x_3
                    -2\delta\epsilon x_3x_4\\
&+2\alpha\gamma x_1-2\beta\gamma x_2
                    -2\gamma\delta x_3+2\gamma\epsilon x_4.
\end{aligned}
\]

Thus \(q_s\ge0\) on \(\mathbb R_+^4\), in particular on the unit box.
The argument permits any zero coordinates or zero scales. At a generator
of \(H(P_4)\) whose square surplus is \(t\ge0\), the linearized value is

\[
q_s(x)+\alpha^2t_1+\beta^2t_2+\delta^2t_3+\epsilon^2t_4\ge0.
\]

Convex combinations prove validity on the hull. The inequality requires
four means, four squares, and exactly the three path products; nonedge
products are absent. Selecting these coordinates in a larger model also
preserves validity.

For a coordinate-complement mask \(c\in\{0,1\}^4\), put
\(d_i=1-2c_i\) and \(z_i=c_i+d_ix_i\). The required transformed moments are

\[
\begin{aligned}
m_i'&=c_i+d_im_i,\\
Y_{ij}'&=c_ic_j+c_id_jm_j+c_jd_im_i+d_id_jY_{ij}.
\end{aligned}
\]

This formula includes \(i=j\), so a complemented diagonal is
\(1-2m_i+Y_{ii}\). The transformation is an involution, uses only the same
retained edges and diagonals, and leaves diagonal surplus unchanged because
\(d_i^2=1\). Hence \(q_s(c+dx)\ge0\) yields all 16 valid orientations on
both \(K(P_4)\) and \(H(P_4)\). Reflected cuts are guaranteed on the box;
the orthant validity claim above concerns the original orientation.

## 3. Exact pricing theorem and bit bounds

Direct coefficient comparison gives \(\mathcal L_{m,Y}(q_s)=s^TBs\), where

\[
B=\begin{pmatrix}
Y_{11}&-Y_{12}&m_1&0&0\\
-Y_{12}&Y_{22}&-m_2&Y_{23}&0\\
m_1&-m_2&1&-m_3&m_4\\
0&Y_{23}&-m_3&Y_{33}&-Y_{34}\\
0&0&m_4&-Y_{34}&Y_{44}
\end{pmatrix}.
\]

Every nonzero nonnegative scale vector can be divided by its coordinate
sum. Homogeneity therefore proves

\[
\forall s\ge0:\ \mathcal L(q_s)\ge0
\quad\Longleftrightarrow\quad
\mu(B):=\min_{s\ge0,\,\mathbf1^Ts=1}s^TBs\ge0.
\]

Here is a complete justification of the finite exact procedure, without
assuming nonsingular principal matrices, positive definiteness, or generic
data. For each nonempty support \(S\subseteq\{1,\ldots,5\}\), form

\[
K_S=\begin{pmatrix}B_{SS}&-\mathbf1\\\mathbf1^T&0\end{pmatrix},
\qquad
K_S\binom{v_S}{\lambda}=\binom0{1}.
\]

If \(K_S\) is nonsingular, solve it exactly. Keep its zero-extended vector
when \(v_S\ge0\), including solutions with some zero entries. Its objective
is \(v_S^TB_{SS}v_S=\lambda\). Singular systems may be omitted, whether
inconsistent, consistent with infeasible solutions, or consistent with a
continuum of feasible solutions.

To prove completeness, compactness gives a global simplex minimizer.
Choose one with the smallest positive support S. Its coordinates on S are
strictly positive, so stationarity on that face gives
\(B_{SS}v_S=\lambda\mathbf1\). If \(K_S\) were singular, there would be a
nonzero \((w,\eta)\) with

\[
B_{SS}w=\eta\mathbf1,\qquad \mathbf1^Tw=0.
\]

The vector w is nonzero. Symmetry and stationarity give
\(\eta=v_S^TB_{SS}w=(B_{SS}v_S)^Tw=0\), hence \(B_{SS}w=0\).
Since w has zero sum and is nonzero, it has both signs. Move from v along
w until the first coordinate reaches zero. The sum stays one, coordinates
remain nonnegative, and the objective remains constant since both its
linear and quadratic changes vanish. This gives a minimizer of smaller
positive support, a contradiction. Thus a smallest-support minimizer is
found on a nonsingular bordered system.

Every retained vector is feasible, so retaining stationary saddles or
maxima cannot lower the reported value below the true minimum. No inactive
KKT sign tests or Hessian tests are needed. A singleton bordered system
has determinant one, so the candidate set is nonempty. If two feasible
solutions of a singular stationary system have multipliers \(\lambda\)
and \(\rho\), symmetry gives
\(\lambda=v^TB_{SS}u=u^TB_{SS}v=\rho\). Their objective values agree;
omitting them still leaves a minimizing smaller support. Singularity of
\(B_{SS}\) itself is not a reason to omit the bordered system.

There are \(2^5-1=31\) supports and \(|S|+1\le6\) rows in each system.
The minimum of the retained rational values is exactly \(\mu(B)\).
If negative, a retained vector supplies rational scale parameters and a
rational violated inequality. This proves rationality of the optimum as
well as exact detection of zero and negative minima.

For the bit bound, let L be the total binary length of rational input
moments. Constructing B and any complemented moments takes a fixed number
of additions and multiplications. Clear all denominators in a bordered
system by their product. Its logarithm is O(L), since dimension is fixed.
The resulting integer coefficients have O(L) bits. Determinants and
adjugates have order at most six and at most 720 determinant terms, so
their bit lengths are O(L). Cramer's rule gives O(L)-bit solution
coordinates; exact signs, objectives, comparisons, and products forming
the cut coefficients have polynomial bit cost. Exact elimination is an
equivalent implementation. There are only 31 systems per orientation and
16 orientations. No conditioning assumption is used.

This is a fixed-dimensional exact arithmetic guarantee. It is not a
constant machine-time or numerically stable floating-point guarantee.
Discarding nearly singular systems can miss a cut. The bound is for a
prescribed ordered path: choosing paths in a large graph is separate,
potentially O(n⁴) enumeration in a dense graph. The simplex normalization
also differs from normalizing the resulting row by a coefficient norm.

The method is classical face enumeration. The local [articulation note][faces]
already gives the same argument, and [Appendix D][appendix] gives the
15-support version with all singular cases for the existing four-parameter
triple family. The path application changes the parameter dimension to
five; the enumeration principle is not new.

## 4. Full moment matrix and the strict U=128 PSD–RLT witness

Use the stated integer matrix

\[
R=\begin{pmatrix}
52&55&1&1&22\\
55&102&55&1&1\\
1&55&102&55&1\\
1&1&55&102&55\\
22&1&1&55&52
\end{pmatrix}.
\]

Its leading principal minors, computed independently over the rationals,
are

\[
52,\quad2279,\quad81106,\quad1364285,\quad2506404.
\]

They are positive, so Sylvester's criterion proves \(R\succ0\).
Every entry is positive. The diagonal contribution to \(\langle A,R\rangle\)
is 410, its four negative-edge contributions total −440, and its three
positive-edge contributions total 6. Thus \(\langle A,R\rangle=-24\).

For U=128, with original fan indices \(I=(1,2,4,5)\), set

\[
m_i=\frac{R_{3,I_i}}{102U},\qquad
X_{ij}=\frac{R_{I_i,I_j}}{102U^2}.
\]

In path order these are exactly

\[
m=\frac{(1,55,55,1)}{13056},\qquad
X=\frac1{1671168}
\begin{pmatrix}
52&55&1&22\\55&102&1&1\\1&1&102&55\\22&1&55&52
\end{pmatrix}.
\]

Let \(P=(3,1,2,4,5)\) be the constant-first index order and
\(D=\operatorname{diag}(1,U^{-1},U^{-1},U^{-1},U^{-1})\). Then

\[
M:=\begin{pmatrix}1&m^T\\m&X\end{pmatrix}
      =\frac1{102}D R_{P,P}D\succ0.
\]

Permutation and nonsingular diagonal congruence preserve positive
definiteness. As a separate arithmetic check, the leading minors of M in
this order are

\[
1,\quad\frac{5303}{170459136},\quad
\frac{40553}{142432926695424},\quad
\frac{1364285}{476058698479476670464},\quad
\frac{208867}{66297838585045839035498496}.
\]

The checker evaluates all 64 ordered-pair unit-box RLT slacks

\[
X_{ij},\quad m_i-X_{ij},\quad m_j-X_{ij},\quad
1-m_i-m_j+X_{ij}\qquad(1\le i,j\le4).
\]

They are all positive; their minimum is \(1/1671168\). This count includes
duplicates from symmetry and diagonal cases. In particular the caps
\(X_{ii}<m_i\) hold, and all first moments lie strictly between zero and
one. For each unordered triple, the three slacks
\(m_i-X_{ij}-X_{ik}+X_{jk}\), one for each distinguished i, and
\(1-m_i-m_j-m_k+X_{ij}+X_{ik}+X_{jk}\) are positive. The minimum of all
16 triangle slacks is \(13/417792\).

With \(s=(128,128,1,128,128)\), the cut becomes

\[
\begin{aligned}
q_{128}(x)={}&1+16384\sum_{i=1}^4x_i^2
-32768x_1x_2+32768x_2x_3-32768x_3x_4\\
&+256(x_1-x_2-x_3+x_4).
\end{aligned}
\]

Its validity follows from Section 2. At \((0,1/128,0,0)\), the fan arguments
are \((0,1,1,0,0)\), whose fan value is zero. This point is in the box, so
\(\min_{[0,1]^4}q_{128}=0\). Multiplying the candidate moments by their
corresponding scales recovers R/102 in fan order. Consequently

\[
\mathcal L_{m,X}(q_{128})=\frac{\langle A,R\rangle}{102}
=-\frac4{17}.
\]

The checker also evaluates the displayed polynomial directly, separately
from the matrix pairing. The equality concerns the value at a feasible
relaxation point; −4/17 is not asserted to be the relaxation optimum.

## 5. Exact rational probability certificates for all four triples

Here are the complete certificates, with their coordinate orders made
explicit. Define law A on ordered coordinates \((x_3,x_1,x_2)\) by

\[
\begin{aligned}
w^A={}&\left(\frac{3025}{10404},\frac{2209}{55172412},
\frac{2100575919}{3223439156},\frac{104945}{1823556}\right),\\
a^A_1={}&(51/3520,1/7040,1/7040),\\
a^A_2={}&(0,5303/6016,5609/6016),\\
a^A_3={}&(0,0,8939/1409088),\\
a^A_4={}&(0,0,0).
\end{aligned}
\]

All weights are strictly positive, their exact sum is one, and their
minimum is \(2209/55172412\). All coordinates are nonnegative and their
maximum is \(5609/6016<1\). Exact summation gives

\[
\begin{aligned}
\sum_r w^A_r a^A_r&=\frac{(55,1,55)}{13056},\\
\sum_r w^A_r a^A_r(a^A_r)^T
&=\frac1{1671168}\begin{pmatrix}102&1&1\\1&52&55\\1&55&102\end{pmatrix}.
\end{aligned}
\]

Define law B on ordered coordinates \((x_4,x_1,x_2)\) by

\[
\begin{aligned}
w^B={}&\left(\frac1{5304},\frac5{65416},
\frac{6713415}{7496422},\frac{31663}{303909}\right),\\
a^B_1={}&(13/32,11/64,1/128),\\
a^B_2={}&(0,37/64,473/640),\\
a^B_3={}&(0,0,5959/1284480),\\
a^B_4={}&(0,0,0).
\end{aligned}
\]

These weights too are strictly positive and sum exactly to one. The
minimum weight is \(5/65416\), and all atom coordinates lie between zero
and \(473/640<1\). Their exact moment sums are

\[
\begin{aligned}
\sum_r w^B_r a^B_r&=\frac{(1,1,55)}{13056},\\
\sum_r w^B_r a^B_r(a^B_r)^T
&=\frac1{1671168}\begin{pmatrix}52&22&1\\22&52&55\\1&55&102\end{pmatrix}.
\end{aligned}
\]

These are exactly the submatrices and means from Section 4, in the
displayed coordinate orders, not increasing numerical order.

The path reversal \(\rho:(x_1,x_2,x_3,x_4)\mapsto(x_4,x_3,x_2,x_1)\)
preserves both m and X entry by entry. Applying \(\rho\) to the order of
law A gives \((x_2,x_4,x_3)\), covering \(\{2,3,4\}\). Applying it to the
order of law B gives \((x_1,x_4,x_3)\), covering \(\{1,3,4\}\). Thus the
four distinct triples are covered as follows:

- \(\{1,2,3\}\): A in order \((3,1,2)\).
- \(\{2,3,4\}\): A in order \((2,4,3)\).
- \(\{1,2,4\}\): B in order \((4,1,2)\).
- \(\{1,3,4\}\): B in order \((1,4,3)\).

This reversal is a coordinate permutation. It is distinct from the 16
coordinate complementations used for fan pricing. The checker tests all
four laws against the actual indexed m and X, rather than relying only on
the reversal argument. For each law it verifies normalization, positivity,
every atom bound, all three means, all three squares, and all three mixed
moments. It also pushes every law through all six coordinate permutations
and all eight triple-coordinate complementations, checking all 192
transformed moment identities exactly.

The same certificates explicitly instantiate the established five-tetrahedron
exact triple formulation in [Appendix D][appendix]. For each atom a, the
checker finds nonnegative rational barycentric coordinates \(\lambda\) in
one of the five listed tetrahedra and adds \(w\lambda\lambda^T\) to that
tetrahedron's block. Thus every block is entrywise nonnegative and PSD,
and

\[
\sum_p\mathbf1^TW_p\mathbf1=1,\qquad
\sum_p\bar A_pW_p\bar A_p^T=\begin{pmatrix}1&m_T^T\\m_T&X_{TT}\end{pmatrix}.
\]

These equalities are checked for each triple; the rational blocks and
rank-one barycentric assignments are recorded in [checks.json][checks].
This is a direct application of the existing formulation, not a new lift
theorem or a solver feasibility inference.

## 6. Why this covers every valid triple quadratic inequality

Let

\[
Q_3=\operatorname{conv}\{(z,zz^T):z\in[0,1]^3\},
\]

and define precisely the stronger baseline

\[
R_3=\{(m,X):M(m,X)\succeq0,\ \text{all pairwise box RLT hold},
                    (m_T,X_{TT})\in Q_3\ \text{for all }|T|=3\}.
\]

The laws above prove membership in every exact Q3, and Section 4 proves
the remaining conditions, so the U=128 point belongs to R3.

For any triple T and any quadratic r supported on T that is nonnegative
throughout its cube, exact moment matching gives

\[
\mathcal L_{m,X}(r)=\sum_a w_{T,a} r(a)\ge0.
\]

Here \(w_{T,a}\) is the probability assigned to atom a by the law for T.
Each summand is a nonnegative probability times a nonnegative polynomial value. This proof
places no sign restriction on square coefficients. It therefore covers
every valid triple quadratic, including those with negative square
coefficients, all permutations and complements of every parameter family,
and lower-support quadratics. It covers infinitely many inequalities at
once; enumeration of families is unnecessary for this implication.

Conversely, the exact hull Q3 is compact and convex. A first/second-moment
vector outside it can be strictly separated by an affine functional on
these coordinates. Subtracting its separating threshold into the constant
term produces a quadratic nonnegative on the entire triple cube and
negative at that vector. Thus satisfying all such quadratic inequalities
is equivalent to exact triple hull membership. This verifies that the
claimed baseline really includes all valid triple-supported quadratic
inequalities, rather than only familiar lists of them.

Since \(q_{128}\) is valid for the true four-variable moment hull but has
negative evaluation at this member of R3, it is not implied by the full
dense PSD condition, all pairwise RLT, and any collection of valid triple
quadratic inequalities, even the collection of all of them. Adding the
fan family strictly shrinks R3 while retaining every true box moment
point. This is the claimed strong-baseline comparison.

The independent lifts may choose their own higher moments, barycentric
blocks, and probability laws. An exact triple lift X in [the computation
protocol][protocol] therefore accepts the witness. A system that identifies
the same higher monomial across several triples need not accept these
particular extensions. First/second-moment agreement does not establish
equality of their higher moments, and a discrepancy between these laws
would not prove that no alternative compatible laws exist. No conclusion
either way is claimed for the protocol's K system with shared higher
monomials, or for formulations using four-variable RLT/localizing data.

## 7. Independent exact pricing checks and regression scope

For the U=128 moments, the 31-system fan calculation returns

\[
\mu(B)=-\frac{10824}{11613255883},\qquad
s^*=\frac{(163493120,177339008,1468443,177339008,163493120)}{683132699}.
\]

The numerator coordinates sum to the denominator, all are positive, and
direct substitution verifies \(Bs^*=\mu(B)\mathbf1\). All 31 bordered
systems are nonsingular here; 28 give nonnegative candidates. Comparison
of all retained values gives precisely this minimum. All 16 fan
complementations were priced, totaling 496 bordered systems. Only the
uncomplemented family has a negative minimum at this particular witness;
the other 15 minima are positive. Every value and system classification
is recorded in the JSON artifact.

For corroboration, independently construct the existing triple-family
pricing matrix from [Section 4 of the box paper][family]. In ordered
triple coordinates (x,y,z), put

\[
b=(-m_x,-m_y,m_z,-X_{xy})^T,
\quad
C=\begin{pmatrix}
X_{xx}&X_{xy}&-X_{xz}&X_{xy}\\
X_{xy}&X_{yy}&-X_{yz}&X_{xy}\\
-X_{xz}&-X_{yz}&X_{zz}&m_z-X_{xz}-X_{yz}\\
X_{xy}&X_{xy}&m_z-X_{xz}-X_{yz}&X_{xy}
\end{pmatrix}.
\]

Its polynomial value is \(h^2+2h b^Tv+v^TCv\), where
\(v=(d_1,d_2,d_3,k)\ge0\) and h is unrestricted. Minimizing h gives
\(v^T(C-bb^T)v\). The checker prices this four-parameter matrix by all
15 nonempty supports for every distinguished coordinate and every triple
complement mask. Interchanging x and y only relabels d1 and d2, so three
choices of z times eight masks give all 24 family orientations per triple.
Across four triples this is 96 minima and 1440 bordered systems.
All minima are positive. The least is

\[
\frac{31663}{127111823360}.
\]

This reproduces the earlier report's family figure. The exact probability
certificates, rather than this finite family computation, prove the
stronger all-triple-quadratics assertion.

The witness itself does not test singular bordered systems. Seven
independent five-variable fixtures therefore check known exact answers:

- B=0: minimum 0; 26 singular consistent systems and five singleton systems.
- B=\(\mathbf1\mathbf1^T\): constant objective 1 with the same singular count.
- B=\(-\mathbf1\mathbf1^T\): constant objective −1, including negative singular minimizing faces.
- B=I: minimum 1/5 at the uniform vector, by the sum-of-squares inequality.
- B=\(I-2\mathbf1\mathbf1^T\): minimum −9/5 at the uniform vector.
- B=diag(1,−1,2,3,4): minimum −1 at the second vertex; support {1,2} has a singular inconsistent bordered system.
- B=diag(0,1,2,3,4): minimum 0 at the first vertex; the full principal matrix is singular but the full bordered matrix is nonsingular.

For the sixth fixture, the objective is at least \(-v_2^2\ge-1\), and
the second vertex attains −1. The seventh is a nonnegative sum of squares.
Thus the expected values are known independently of the enumeration code.
For each retained vector, the checker verifies the stationary equations,
simplex feasibility, and equality of its objective and multiplier exactly.
The fixtures supplement the complete proof in Section 3.

The old U=64 point is checked only to preserve the baseline distinction.
Its triangle value is

\[
m_1-X_{12}-X_{14}+X_{24}=-1/34816,
\]

and the valid triple family member
\(x_1^2+26x_1(1-x_2-x_4)+169x_2x_4\) has value −39/139264.
Thus the old point cannot support the stronger comparison. The new U=128
point and its independently verified laws do support it.

## 8. Local prior work and practical limits

The fan matrix A is exactly the matrix in Shaked-Monderer, *SPN graphs:
when copositive = SPN*, Lemma 7.1, printed page 16. I checked the matrix
in the frozen original PDF using `pdftotext`; the local Markdown extraction
omits the displayed matrix. The [local full text][fan] supplies the lemma's
statement and proof context. Its preliminary facts explicitly give
positive diagonal congruence invariance. The known copositive matrix,
its scale substitutions, and the general copositive validity principle
are prior inputs.

The [earlier repository SPN audit][spnprior] already identifies this fan
as a small non-SPN obstruction, including the distinction between full
nonzero support and the graph of negative entries. The [corrigendum][correction]
withdraws the original proof of the all-Tn SPN claim and establishes T5
by a different argument. It does not invalidate the fan construction used
here. No superseded all-book-graphs theorem is needed for this review.
In particular, non-SPN by itself is not an arbitrary-lift conclusion.

Burer–Dong, *Separation and relaxation for cones of quadratic forms*,
[Introduction][bdintro], explicitly applies low-dimensional cones to
subsets of variables and permits scaling of general finite bounds.
[Corollary 1][bdcp] provides separation for the full order-five completely
positive cone; [Corollary 4 and Example 5][bdbox] cover separation for the
full homogenized four-variable box cone and discuss copositive cuts.
Those are stronger, more general separation frameworks. The present
family does not establish the first four-variable separator or the first
copositive strengthening of PSD–RLT.

The existing triple paper already gives valid family blocks, the exact
three-variable moment formulation, and the 15-system rational pricing
argument. The comparison here is stronger than beating just that family:
the U=128 laws place every triple in its exact moment hull. The local
[Burer–Natarajan–Willemsen discussion][pathgap] and [previous path
investigation][pathprior] already document four-variable path gaps after
PSD–RLT, including triangles. Those broader path-gap observations are
not new here. This review did not re-audit their separate constructions.

The useful specific result is a path-supported restricted fan family with
an exact small rational oracle, and an explicit rational witness proving
strength beyond independent exact triple first/second-moment hulls.
Priority for this particular specialization remains unresolved under the
repository-only source search.

A fixed cut adds a linear inequality in existing means, squares, and
three adjacent products, without requiring nonedge products or higher
moments. Finite variable bounds can be normalized to the unit box by an
affine substitution; fixed variables can be removed. Restricting the
feasible domain further by coupling constraints or integrality preserves
validity. These properties make the family a plausible inexpensive
addition where the required moments already exist.

No measured solver improvement follows. Exact rational bit complexity
does not measure repeated floating-point separation cost, path selection,
cut management, or branch-and-bound behavior. Raw violation −4/17 changes
under cut rescaling; the much smaller simplex-normalized minimum is a
different quantity. No completeness for K(P4), H(P4), or the full
four-variable box moment hull has been shown, and the restricted family
is not a substitute for an exact full four-variable separator.

## 9. Targeted commands, artifacts, and review limits

The mathematical checks are in [check_review.py][checker], and their full
exact output is [checks.json][checks]. The targeted command actually run was

```text
python3 -B research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/check_review.py > research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/checks.json
```

It exited zero with `status: PASS`. It was run once, then repeated after
adding direct feasibility checks for the existing five-tetrahedron lifts.
It checks both fan identities, all R and M minors, the exact R pairing,
all 64 RLT and 16 triangle slacks, the cut value and zero atom, all four
rational laws and 192 symmetries, all 16 fan pricing problems, all 96
triple-family pricing problems, seven degenerate/nonsingular fixtures,
and the two U=64 regression values. Input hashes are verified on every run.

[commands.md][commands] records the targeted commands and results,
including final frozen-input and link/artifact verification. These are
local checks only; no CI result is asserted. Arithmetic checks do not
substitute for the validity, singular-support completeness, bit-bound,
and all-triple-quadratics proofs supplied above.

All retained artifacts are in the assigned review directory. During report
creation I briefly created a placeholder under a misspelled sibling path;
I immediately deleted it and removed those empty directories. No file
remains there, and no existing research source was edited. This was a
transient exception to the requested write boundary, recorded explicitly.

[manifest]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/input-manifest.json
[checker]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/check_review.py
[checks]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/checks.json
[commands]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/commands.md
[note]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/research-20261026-joint-convexification/directions/positive-tree-lifts/note.md:272
[r1]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/research-20261026-joint-convexification/reviews/positive-path-cuts-r1/review.md:264
[setting]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/paper-box-quadratic-hulls/sections/02-setting.tex:1
[graph]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/paper-box-quadratic-hulls/sections/07-graphs.tex:10
[appendix]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/paper-box-quadratic-hulls/appendices/D-comparison-tools.tex:22
[family]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/paper-box-quadratic-hulls/sections/04-family.tex:182
[faces]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/research-20261002/new-direction/articulation-copositive-elimination.md:32
[protocol]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/paper-box-quadratic-hulls/sections/08-computation.tex:19
[fan]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/monderer2016-spn-graphs-when-copositive-spn/fulltext.md:525
[spnprior]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/research-20261002/prior-art/spn-graph-prior.md:47
[correction]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/monderer2017-corrigendum-to-spn-graphs-when/fulltext.md:17
[bdintro]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/burer2013-separation-and-relaxation-for-cones/fulltext.md:101
[bdcp]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/burer2013-separation-and-relaxation-for-cones/fulltext.md:659
[bdbox]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/burer2013-separation-and-relaxation-for-cones/fulltext.md:896
[pathgap]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/literature/papers/burer2025-on-the-semidefinite-representability-of/fulltext.md:1095
[pathprior]: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/positive-path-triples-first-r2/inputs/research-20260925/disjunctive-exploration.md:159
