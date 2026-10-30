# A power-substitution obstruction for the positive four-vertex path

Research date: 2026-10-26. Status: proved below, awaiting independent
review; priority is uncertain. Only repository sources were used.
No internet, downloads, installations, solver implementation, commits,
or delegated agents were used. All new files are confined to this
assigned directory.

## Main result for review

**Theorem.** The all-positive graph moment hull `H(P4)` defined in
`paper-box-quadratic-hulls/sections/07-graphs.tex` has no finite
semidefinite lift. Consequently the same holds for every all-positive
graph containing `P4` as a minor.

The proof uses the known five-vertex fan copositive matrix, but its
non-SPN property alone would not prove this theorem. The new intermediate
statement is that its quadratic form is not a sum of squares in the
rational-exponent group ring. A detailed proof and checks follow below.

The four-vertex star question remains open in this note. The theorem
reduces the unclassified connected all-positive graphs to stars, since
every connected graph containing no four-vertex path as a subgraph is
a star or a triangle (or has at most two vertices).

The compact graph moment hull `K(P4)` has no finite lift either:
otherwise adding the polyhedral diagonal cone would give a lift of
`H(P4)`. Both the unrestricted sparse nonnegative-quadratic cone and
its nonnegative-square-coefficient section lack finite lifts. The
unrestricted cone could not have a lift when that section does not.

## Fan form and its nonnegativity

For `u=(u1,...,u5)`, define

\[
 h(u)=\sum_{i=1}^5u_i^2-2\sum_{i=1}^4u_iu_{i+1}
                         +2\sum_{i=1}^3u_iu_{i+2}.                 (1)
\]

Its symmetric matrix is

\[
 A=\begin{pmatrix}
 1&-1&1&0&0\\
 -1&1&-1&1&0\\
 1&-1&1&-1&1\\
 0&1&-1&1&-1\\
 0&0&1&-1&1
 \end{pmatrix}.                                                   (2)
\]

This is exactly the matrix of Shaked-Monderer, *SPN graphs: when
copositive = SPN*, Lemma 7.1, printed p.16, archived at
`literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf`.
The graph is the fan `F5`; vertex 3 is its universal vertex, and deleting
it leaves the path `1--2--4--5`.

For completeness, nonnegativity on the nonnegative orthant follows
without relying on a numerical copositivity test. Writing
`(a,b,c,d,e)=(u1,u2,u3,u4,u5)`, the two polynomial identities are

\[
\begin{aligned}
h&=(b-c+d-e)^2+a^2+2ac+2(e-a)b,\\
h&=(a-b+c-d)^2+e^2+2ec+2(a-e)d.                    \tag{3}
\end{aligned}
\]

Use the first identity if `e>=a` and the second if `a>=e`.
Every term on the chosen right-hand side is nonnegative. In fact these
identities give `h(u)>=min(u1,u5)^2` on the nonnegative orthant.

## Power-substitution theorem

**Proposition.** For every positive even integer `d`, the homogeneous
polynomial

\[
 H_d(z)=h(z_1^d,z_2^d,z_3^d,z_4^d,z_5^d)                         (4)
\]

is nonnegative on `R^5` and is not a sum of squares of real polynomials.
Thus `h` is not a sum of squares in `R[Q^5]`; the same is true of
`h(z1^2,...,z5^2)`.

**Proof.** Nonnegativity follows from (3). Suppose
`H_d=sum_j f_j^2`. Highest and lowest homogeneous terms cannot cancel
in a sum of squares, so every nonzero `f_j` is homogeneous of degree
`d`.

First restrict to coordinates `1,2,3`. The target restricts to

\[
 (z_1^d-z_2^d+z_3^d)^2=L_{123}(z)^2.                           (5)
\]

The polynomial `L123` is irreducible over `C`: view it as a polynomial
in `z2` over `C[z1,z3]` and apply Eisenstein at any linear factor of
`z1^d+z3^d`, which has multiplicity one. It has a nonsingular real
zero with all three coordinates positive, for example
`(1,2^(1/d),1)`. Its positive real zero surface is Zariski dense in
its hypersurface. Therefore each restricted `f_j` is divisible by
`L123`, because its square vanishes at every real zero of (5).
Equal degrees imply

\[
 f_j(z_1,z_2,z_3,0,0)=c_j L_{123}(z).                            (6)
\]

Applying the same argument to coordinates `3,4,5` gives

\[
 f_j(0,0,z_3,z_4,z_5)=c_j(z_3^d-z_4^d+z_5^d).                   (7)
\]

The scalar is the same in (6) and (7), by comparison of the coefficient
of `z3^d`. Thus the coefficients of both `z1^d` and `z5^d` in `f_j`
equal `c_j`.

The next step rules out all but one mixed monomial on coordinates
`1,5`; this is the additional information not supplied by the usual
non-SPN argument. Expand, setting coordinate 4 to zero,

\[
 f_j(z_1,z_2,z_3,0,t)=\sum_{k=0}^d
                   R_{jk}(z_1,z_2,z_3)t^k.                      (8)
\]

On the positive surface `L123=0`, direct substitution in (4) gives

\[
 \sum_j f_j(z_1,z_2,z_3,0,t)^2=t^{2d}+2z_3^d t^d.              (9)
\]

For any fixed positive point of this surface, each polynomial on the
left vanishes to order at least `d/2` at `t=0`. Otherwise the smallest
order among the `f_j` would give a strictly positive coefficient at an
even order smaller than `d` in their sum of squares. Hence `Rjk`
vanishes on the positive surface for `0<=k<d/2`. For `1<=k<d/2`,
`Rjk` has degree `d-k<d`; irreducibility and density imply it is the
zero polynomial. In particular the coefficient of
`z1^(d-k) z5^k` in `f_j` is zero for `1<=k<d/2`.

Use the reverse argument on the positive surface
`z3^d-z4^d+z5^d=0`, with coordinate 2 set to zero and coordinate 1
the small variable. It rules out the coefficients of
`z1^k z5^(d-k)` for `1<=k<d/2`. Combining the two exclusions with
(6)--(7) gives

\[
 f_j(z_1,0,0,0,z_5)
  =c_j(z_1^d+z_5^d)+b_j z_1^{d/2}z_5^{d/2}.                    (10)
\]

But the target on this coordinate plane is just
`z1^(2d)+z5^(2d)`. Its coefficient of `z1^d z5^d` is zero,
whereas the coefficient from the sum of squares of (10) is

\[
                  2\sum_j c_j^2+\sum_j b_j^2.                  (11)
\]

Thus all `c_j` vanish. This contradicts the coefficient of `z1^(2d)`,
which requires `sum_j c_j^2=1`. This proves the proposition.

Finally, an SOS in the rational-exponent group ring would, after
clearing exponent denominators, make an integer power substitution
an ordinary polynomial SOS. Negative exponents in its summands are
excluded by taking the lowest exponent in each coordinate: its
coefficient is a sum of nonzero polynomial squares and cannot cancel.
Doubling the common substitution exponent if necessary makes it even,
contradicting the preceding argument. This is also the precise
equivalence in Bodirsky--Kummer--Thom, Remark 3.2. `[]`

### Algebraic detail behind the density step

The only algebraic fact used above is: if a polynomial `R` vanishes
on the positive real surface `x^d-y^d+z^d=0`, then it is divisible
by `x^d-y^d+z^d`. One justification is to take the resultant with
respect to `y`. If these two polynomials had no common factor, their
resultant would be a nonzero polynomial in `(x,z)`. For every
`x,z>0`, the common real root `y=(x^d+z^d)^(1/d)` would force that
resultant to vanish. A polynomial vanishing on this open quadrant is
zero, a contradiction. Irreducibility supplies the claimed factor.
This also proves directly that a polynomial of degree less than `d`
with the stated vanishing property must be zero.

## Transfer to the positive path hull

Apply the general positive-square separation theorem of
Bodirsky--Kummer--Thom to the group-ring non-SOS polynomial
`p(z)=h(z1^2,...,z5^2)`. The local source is
`literature/papers/bodirsky2026-spectrahedral-shadows-and-completely-positive/fulltext.md`,
Theorem 3.7 and Proposition 3.11. The theorem supplies a real closed
extension field `F` and a linear functional strictly positive on every
nonzero square and negative on `p`. Normalizing at `1`, set
`f(alpha)=T(z^alpha)/T(1)`. Then `f(0)=1`, every finite matrix
`(f(alpha_i+alpha_j))` with distinct indices is positive definite,
and

\[
       \eta=\sum_{i,j=1}^5 A_{ij}f(2e_i+2e_j)<0.                (12)
\]

Order `Q^5` lexicographically with coordinate 3 most significant,
and use the real closed Hahn field `E=F((epsilon^(Q^5)))`.
The coefficient map `Lf` defined by multiplying the coefficient of
`epsilon^alpha` by `f(alpha)` is unital, real-linear, and completely
positive by BKT Theorem 2.13(1).

Put `u3=1`, with the four remaining `ui=xi` for `i in {1,2,4,5}`,
and consider the box quadratic over `E`

\[
 q(x)=\sum_{i,j=1}^5 A_{ij}\epsilon^{2e_i+2e_j}u_i u_j.          (13)
\]

By (3), this is nonnegative on `[0,1]^4(E)`. Its square
coefficients are strictly positive. Its only mixed terms are the
three path edges `12,24,45`; the terms using index 3 are linear or
constant. Consequently it belongs to the nonnegative sparse
quadratic coefficient cone `P^+_(P4)(E)`.

At the box point

\[
          \xi_i=\epsilon^{2e_3-2e_i},\quad i\ne3,               (14)
\]

each coordinate is positive and smaller than 1, since its leading
exponent is positive in the chosen order. Every
`epsilon^(2ei) ui(xi)` equals `epsilon^(2e3)`. Hence

\[
                 L_f(q)(\xi)=\epsilon^{4e_3}\eta<0.            (15)
\]

If `P^+_(P4)` had any finite SDP lift, real-closed-field transfer
would describe it by that same lift over `E`. Applying the unital
real-linear completely positive map to a feasible lifted witness
preserves its affine PSD matrix inequality, so `Lf(q)` would remain
in the cone, contrary to (15).

Thus the sparse cone is not a spectrahedral shadow. The correctly
closed homogenization of `H(P4)` has this cone as its dual, including
the constant coordinate and positive diagonal recession rays. The
normalization and closed-cone duality arguments already proved in
`paper-box-quadratic-hulls/sections/06-representability.tex`, Lemma
`repr:normalization` and equation `repr:duals`, therefore rule out
every finite SDP lift of `H(P4)`. Minor closure in Section 7 proves
the graph extension. `[]`

The graph extension also holds for signed hulls when their
positive-induced graph contains a `P4` minor. The contraction and
slack-restoration proof of `graph:k4` applies with four branch sets
joined in a path; extra edges may be projected away. No argument
requires those branch sets to contain negative-loop vertices.

There is a direct submodular consequence. In path order `(1,2,4,5)`,
the three cross coefficients of (13) have signs `(-,+,-)`.
Complement the last two box coordinates. All three cross coefficients
become negative, while the squares stay positive. The complementation
is a real-linear coefficient map and therefore commutes with `Lf`.
The negative evaluation transfers to the complemented box point.
Thus the submodular cone `S_-(P4)` itself has no finite lift. The
already-proved forest reduction in Section 7 is consistent with this
consequence; it is not the new step of the argument.

## A practical family with exact small separation

For `s=(alpha,beta,gamma,delta,epsilon)>=0`, the following is valid on
the unit four-dimensional box (indeed on the nonnegative orthant):

\[
\begin{aligned}
 q_s(x)={}&\alpha^2 x_1^2+\beta^2x_2^2+\gamma^2
                  +\delta^2x_3^2+\epsilon^2x_4^2\\
 &-2\alpha\beta x_1x_2+2\alpha\gamma x_1
       -2\beta\gamma x_2+2\beta\delta x_2x_3\\
 &-2\gamma\delta x_3+2\gamma\epsilon x_4
       -2\delta\epsilon x_3x_4\ \ge0.                          \tag{16}
\end{aligned}
\]

This is simply `h(alpha*x1,beta*x2,gamma,delta*x3,epsilon*x4)`.
All square coefficients are nonnegative, so it also gives a valid
linear inequality in the positive-diagonal graph hull when the
squares are replaced by their retained upper moment coordinates.
Each fixed inequality uses just the four means, four squares,
and three path products. No nonedge product is required.

Given candidate retained coordinates `(m,Y)`, define the symmetric
five-by-five matrix `B` by

\[
B=\begin{pmatrix}
Y_{11}&-Y_{12}&m_1&0&0\\
-Y_{12}&Y_{22}&-m_2&Y_{23}&0\\
m_1&-m_2&1&-m_3&m_4\\
0&Y_{23}&-m_3&Y_{33}&-Y_{34}\\
0&0&m_4&-Y_{34}&Y_{44}
\end{pmatrix}.                                                  \tag{17}
\]

The candidate evaluation of (16) equals `s' B s`.

**Separation theorem.** All inequalities (16) hold if and only if

\[
                  \min\{s^T B s:s\ge0,\ \mathbf1^Ts=1\}\ge0.    (18)
\]

For rational input this minimum, and an exact violating scale vector
when one exists, can be found by at most 31 rational linear systems
of order at most six, together with sign tests. This is a fixed-small
support-function calculation, with bit work polynomial in the input
encoding length. No SDP solve, new hierarchy variables, or supplied
curvature bound is needed.

**Proof.** Homogeneity gives equivalence with (18). For every nonempty
support `S subseteq {1,...,5}`, form the bordered stationary system

\[
 \begin{pmatrix}B_{SS}&-\mathbf1\\\mathbf1^T&0\end{pmatrix}
 \binom{s_S}{\lambda}=\binom{0}{1}.                              (19)
\]

If the bordered matrix is nonsingular, solve it and retain the point
if `s_S>=0`, extending it by zero outside `S`. Every retained point
is simplex-feasible and has objective `lambda`.

To prove completeness, take a global simplex minimizer with the
smallest positive support. Its relative-interior stationarity gives
(19). If the bordered matrix were singular, there would be a
nonzero pair `(v,eta)` with `B_SS v=eta*1` and `1'v=0`.
Multiplication by the minimizer gives `eta=0`. Necessarily `v!=0`;
moving the minimizer along `v` to the boundary of its positive
support preserves the sum and objective, contradicting minimality.
Thus one retained point attains the true minimum. Singleton supports
ensure the candidate set is nonempty. There are `2^5-1=31` supports.
Rational linear algebra in bounded dimension has polynomial bit
complexity. `[]`

This is the familiar simplex-face enumeration argument already used
in `research-20261002/new-direction/articulation-copositive-elimination.md`.
The new application here is the non-liftable positive-path family;
the enumeration technique itself is not claimed as new.

All 16 box complementations can be separated in the same way after
transforming the retained moments. At most 496 small systems suffice
for all orientations. Permuting a chosen path into this four-coordinate
order permits its use inside a larger coupled MINLP relaxation.
The original orientation alone gives the strict baseline separation
below. The family is not proved to describe the entire path hull,
and no runtime or average-case impact claim is made.

## Rational separation from full SDP--RLT

This example supplies a reviewable baseline gap, not the arbitrary-lift
proof. Let

\[
R=\begin{pmatrix}
52&55&1&1&22\\
55&102&55&1&1\\
1&55&102&55&1\\
1&1&55&102&55\\
22&1&1&55&52
\end{pmatrix}.                                                   \tag{20}
\]

Its leading principal minors are
`52, 2279, 81106, 1364285, 2506404`, so it is positive definite.
It is entrywise positive and `A dot R=-24`.

Take `U=64`, let `I=(1,2,4,5)` in the original matrix indices, and set

\[
 m_i=\frac{R_{3,I_i}}{102U},\qquad
 X_{ij}=\frac{R_{I_i,I_j}}{102U^2}.                              (21)
\]

The full moment matrix `[[1,m'];[m,X]]` is positive definite by
permutation, normalization, and diagonal congruence of `R`.
Every full McCormick/RLT constraint, including all nonedges and
diagonal cases, is strictly satisfied. Among the 64 slacks

\[
 X_{ij},\quad m_i-X_{ij},\quad m_j-X_{ij},
                     \quad1-m_i-m_j+X_{ij}
\]

the smallest is exactly `1/417792`.

Consider

\[
\begin{aligned}
 q(x)={}&1+4096\sum_{i=1}^4x_i^2
 -8192x_1x_2+8192x_2x_3-8192x_3x_4\\
 &+128(x_1-x_2-x_3+x_4).                                      \tag{22}
\end{aligned}
\]

It is `h(64x1,64x2,1,64x3,64x4)`, hence nonnegative. It has minimum
zero, attained at `(0,1/64,0,0)`. Its evaluation on (21) is exactly
`-4/17`. It is therefore separated from full SDP plus every pairwise
RLT inequality by (16) with scales `(64,64,1,64,64)`.

The exact support-enumeration separator (18) gives minimum

\[
 -\frac{10824}{2915805643}
\]

at normalized scales

\[
 \frac{(40966784,44424512,735387,44424512,40966784)}{171517979}.
\]

Complementing coordinates 3 and 4 gives an equally strict example
with all three interactions submodular, and the same positive square
coefficients. Full SDP--RLT is invariant under this complementation.

The fan matrix and the general non-SPN-to-box-gap transfer are prior
work. This explicit simple rational witness is included for checking
and for evaluating a concrete cut, without a priority claim.

## Source comparison and claim boundaries

The following local sources were read before deriving the result.

1. `AGENTS.md`: targeted checks only; no project-wide verification or CI
   duplication. No existing research file was modified.
2. `paper-box-quadratic-hulls/sections/07-graphs.tex`, especially
   `graph:minor-closure`, `graph:small-components`, and the subsection
   "The remaining path and star question"; and
   `sections/09-discussion.tex`. These explicitly leave both four-vertex
   cases open. The already-proved forest sign reduction is not claimed
   as a contribution here.
3. The same paper's `sections/06-representability.tex`, especially
   `repr:normalization`, `repr:duals`, and `repr:threshold`; and
   `appendices/C-representability.tex`, `repr:field-inputs`. The new
   box transfer follows their existing Horn transfer with matrix `A`
   replacing Horn. The new mathematical obligation is the all-power
   non-SOS proof for `A`, fulfilled above.
4. `literature/papers/bodirsky2026-spectrahedral-shadows-and-completely-positive/fulltext.md`
   and `paper.md`: published JEMS article, DOI `10.4171/jems/1509`.
   Remark 3.2, Example 3.4, Theorem 3.7, Theorem 2.13(1), and Remark
   3.17 supply the general machinery. Example 3.4 uses the dense Horn
   form and odd-cycle coefficient contradiction; it does not state
   the present sparse fan proposition.
5. `literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf`,
   printed p.16, Lemma 7.1, read with `pdftotext -f 16 -l 16 -layout ... -`;
   the companion `fulltext.md` and `paper.md`. The matrix (2), its
   copositivity, and its non-SPN status are established there. That
   statement concerns the ordinary PSD-plus-nonnegative cone; it does
   not assert all-power non-SOS or arbitrary-lift nonrepresentability.
6. `literature/papers/monderer2017-corrigendum-to-spn-graphs-when/fulltext.md`,
   Theorem 1; and
   `literature/papers/hogben2019-spn-graphs/paper.md`. The corrected
   `T5` SPN theorem is relevant to the star, but cannot be applied
   directly to bounded leaves. No superseded all-book-graphs theorem
   is used.
7. `literature/papers/burer2025-on-the-semidefinite-representability-of/fulltext.md`
   and `paper.md`: Theorem 1, Example 4, and the sparse-relaxation
   discussion establish the three-variable baseline and failure of
   a specified SDP in dimension four. They do not exclude arbitrary
   finite lifts on the path.
8. `literature/papers/khajavirad2026-tight-semidefinite-programming-relaxations-for/fulltext.md`,
   Section 4, and `paper.md`: existing positive-component and signed-loop
   construction. The current manuscript's three-positive-component
   extension and `K4`-minor obstruction were already proved.
9. `research-20260925/disjunctive-exploration.md`, especially the
   three-vertex gluing counterexample and the four-vertex finite-linear-cut
   limitation; `star-hull-proof-exploration.md`;
   `star-copositive-transfer-review.md`; `four-star-analytic.md`;
   `four-star-one-sided-review.md`; and
   `publication-continuous-star-review.md`. These rule out treating
   ordinary tree gluing, scalar leaf elimination, the one-sided `T5`
   argument, or the five-variable star gap as a new result.
10. `research-20261002/new-direction/articulation-copositive-elimination.md`
    and its related copositive residual/strictness notes: the standard
    finite-support linear-algebra argument used for (18) is already
    present locally and is attributed accordingly.

**Novelty uncertainty.** The all-power fan proposition and its `P4`
finite-lift consequence were not found in the scoped local sources
read or in the prior local investigations. No external search was
authorized, so this is a candidate new result relative to this
repository, not an established priority claim. In particular, the
fan matrix, all general real-closed-field machinery, the earlier
box transfer, and support enumeration remain attributed prior inputs.

## Failed or insufficient routes

* First/second-moment gluing across the tree is false already on three
  vertices; the existing explicit witness was read and not reproduced
  as a new theorem.
* A non-SPN matrix proves failure of ordinary SDP--RLT after a suitable
  box scaling, but says nothing by itself about arbitrary lifts. The
  power-substitution argument is essential. The one numerical SOS
  probe below was only a diagnostic; infeasibility at one degree does
  not establish the all-degree claim.
* Pure coefficients propagated through the two square triples give
  identical endpoint coefficients in every SOS summand, but this alone
  does not suffice at higher degree. For example

  \[
  1+t^8=(1-2t^2+t^4)^2+(2t^3-\tfrac32t)^2
                                      +\tfrac74t^2.
  \]

  The first summand has identical constant and leading coefficients.
  The vanishing-order step (8)--(10) is what removes the extra
  monomials that could otherwise repair the missing-edge coefficient.
* The existing star leaf-bound-release argument is correct but already
  known locally. Its premise can fail even on a two-variable instance.
  No inference about `K1,3` is drawn from `T5` alone, and no new random
  star search was run.
* Exact separation of the scaled fan family does not imply a finite
  SDP representation of the entire path hull or prove completeness
  of this inequality family. It supplies a concrete strengthening,
  while the main theorem limits exact finite SDP convexification.

## Targeted checks actually run

The persistent exact checker is `checks.py`, and its saved output is
`checks.json`. The final recorded command is

```text
python3 -B research-20261026-joint-convexification/directions/positive-tree-lifts/checks.py > research-20261026-joint-convexification/directions/positive-tree-lifts/checks.json
```

It checks the two global nonnegativity identities, five restrictions
used in the vanishing proof, the middle-monomial coefficient for
degrees `2,4,6,8,10,20,64`, all 25 Hahn exponent identities and four
infinitesimal signs, path support, exact positive definiteness of
(20), all 64 unit-box RLT slacks, the relaxed value `-4/17`, the
exact fan separator and four singular/boundary support-oracle
fixtures. Finite degree checks corroborate algebra; the proposition
for all degrees is established by the proof, not these checks.

Two small numerical discovery commands were also run:

```text
python3 -B research-20261026-joint-convexification/directions/positive-tree-lifts/fan_power_probe.py --degree 4
python3 -B research-20261026-joint-convexification/directions/positive-tree-lifts/baseline_probe.py
```

The former used a 36-dimensional reduced Gram basis and 338 coefficient
equalities and returned `infeasible` from CLARABEL. The latter found
a DNN separator with approximate value `-0.4119610014398034` under
trace normalization 5. Rounding and strictly perturbing that numerical
discovery produced the literal rational matrix (20), whose verification
is entirely exact. Neither numerical status is used as a proof.

An initial direct run of `checks.py` and a small inline rational check
of (20)--(22) also passed. The environment probe imported only existing
`scipy`, `sympy`, and `cvxpy`, finding versions `1.18.0`, `1.14.0`,
and `1.9.3`; nothing was installed. The numeric probes used CLARABEL
already available through CVXPY. No project-wide checks, CI status,
or CI logs were inspected.

## Review handoff

The decisive review target is the all-degree argument (8)--(11),
especially the order-of-vanishing exclusion and the irreducible-surface
degree comparison. After that, the field transfer is the already-used
manuscript argument with the fan matrix and its universal vertex in
place of Horn and its chosen constant coordinate. An independent
reviewer should check this new proof before the parent promotes the
result or changes the paper's open-question statements. The `K1,3`
problem and priority assessment remain open.
