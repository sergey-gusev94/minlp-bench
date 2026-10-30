# Two linking rows and a triangle-free product graph

Date: 2026-10-26. Working research note. Proofs below are complete author
proofs; independent adversarial review is pending. External priority is
unverified. Only repository sources were consulted.

## Main finding and claim boundary

**Candidate theorem, proved here:** let

\[
 P(q,\theta)=\{x\geq0:\mathbf1^Tx=1,\ q^Tx=\theta\}.
\]

For **any triangle-free graph** \(G=(V,E)\), the joint hull of
\((x,(x_ix_j)_{ij\in E})\) over this polytope has an exact finite SDP lift
with blocks of order at most four. Its size is \(O(n^5)\), with rational
coefficients and polynomial encoding length for rational row data. The
same lift remains exact when any subset of **square hypographs**
\(t_i\leq x_i^2\) is retained. Thus it also handles separable concave
quadratic epigraph costs together with the products.

The mechanism is a reduction by shifts in the kernel of the linking rows,
supported on independent sets of the product graph. Every atom can be
replaced by atoms with at most five nonzero coordinates. The surviving
five-coordinate supports are induced five-cycles. Each resulting slice
has dimension at most three, where the established completely positive
simplex formulation uses PSD blocks of order at most four.

This is a result about **two equations on the variables being multiplied**.
It is not a polytope times an independently chosen simplex. No integrality
assumption or coefficient sign restriction is needed on the second row.
The first equation supplies nonnegative conservation and boundedness.

The \(O(n^5)\) lift is not claimed to be inexpensive on a large dense
support. Its practical promise is an exact local relaxation for small
coupled row blocks, with all nonlinear conic blocks of size at most four.
Five-coordinate blocks need only be considered on induced five-cycles;
no five-coordinate blocks are needed when the graph has none. One row
alone has a much cheaper exact SOCP and an explicit spectral separator,
derived below as a comparison and credited to its prior-work ingredients.

**What is not claimed:** a first result on simplex quadratic envelopes,
clique reduction, perspective convexification, low-dimensional completely
positive hulls, or Motzkin--Straus inequalities. In particular, Locatelli's
local paper substantially overlaps the one-row part. The proposed new
content is the two-row independent-set kernel reduction and its
dimension-three consequence for the **joint vector hull**. A missing local
match is not proof of external novelty.

## Local prior-work audit

The following sources were read before formulating the candidate result.
Paths are relative to the repository root.

1. `results/row-hull-separable-concave.md`, Proposition 1, Theorem 2 and
   Proposition 6. That work jointly convexifies concave **epigraphs** on
   a bounded row, by generating them from row-polytope vertices. Its
   equal-width description overlaps classical single-node flow hulls.
   It does not retain coupled off-diagonal product graphs. Its warning
   that intersections of individual row hulls need not give a joint hull
   also applies here. The present reduction is not the row-vertex
   argument: final atoms may be interior points of three-dimensional
   slices, and retained products are preserved exactly at each split.

2. `paper-network-simplex/sections/01-foundations.tex`, especially
   `subsec:prior-work` and `prop:disaggregation`, and
   `paper-network-simplex/sections/02-compression.tex`. These identify
   simplex disaggregation and multiplied-row elimination as established
   ingredients, citing Davarnia--Richard--Tawarmalani and
   Khademnia--Davarnia. Their two sets of variables occupy a Cartesian
   product of a flow polytope and a simplex. Our variables occupy one
   nonnegative slice and multiply each other. Their standard
   disaggregation is not being relabeled as a new result here.

3. `paper-convex-order-hulls/sections/04-domains.tex`,
   `domains:simplices`, and `sections/08-joint.tex`, `joint:hull` and
   `joint:separation`. These use a common scalar law to jointly convexify
   ridge functions and products with box-bounded leaves, including
   compatibility between the two. They do not state the sparse-product
   two-row theorem below. Their treatment makes clear that separate exact
   hulls need not have compatible representing measures.

4. `paper-box-quadratic-hulls/sections/01-introduction.tex`,
   `sections/06-representability.tex` and `sections/07-graphs.tex`.
   These explicitly credit the Anstreicher--Burer simplex/triangulation
   construction and the order-four identity \(\mathrm{CP}_k=
   \mathrm{DNN}_k\), \(k\leq4\). Their graph results concern box domains
   with signed diagonal coordinates. They do not supply a theorem about
   a triangle-free graph on a nonnegative two-row slice. Retaining exact
   squares would defeat the reduction used here; square hypographs have
   the compatible direction.

5. `research-20261022-structural-oracles/docs/kernel.md`,
   `docs/residual-oracle.md`, `docs/conditional-supports.md` and
   `docs/prior-work-notes.md`. Those describe binary polynomial
   elimination, conditioning, forest-plus-residual bounds, cache reuse
   and validity authority. They are read-only predecessors. The present
   theorem is continuous and preserves the linking rows in every atom;
   it is not an elimination/cache implementation extension.

The most direct additional literature match is important:

6. `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/fulltext.md`,
   local PDF page markers **1--5**, Sections 2--4, especially
   Observations 1--3. The local PDF is titled *Computing convex envelopes
   of quadratic functions over the unit simplex*, dated May 26, 2014;
   `paper.md` identifies the 2015 journal publication. Observation 2 and
   the following dual formulation reduce scalar simplex envelopes to
   clique faces of the negative-coefficient graph. Stars, cycles and
   general triangle-free graphs are already studied there. Consequently
   the one-row SOCP below is treated as an explicit joint-hull consequence
   of established simplex-envelope geometry, not as a priority claim.
   The pages inspected do not state the independent-triple reduction
   that preserves a second arbitrary equation.

7. `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md`,
   local PDF page markers **3--5**, Section 2, Propositions 1--2,
   Theorem 3 and Corollary 4. These give the completely positive
   formulation on a simplex, the order-four DNN identity, and the
   affine-simplex transfer. Those facts supply the final conic step of
   the new candidate theorem.

8. `literature/papers/monderer2025-cp-graphs-and-spn-graphs/fulltext.md`,
   local PDF page markers **1--5**, especially Section 3. This surveys
   CP graphs and the prohibition on odd cycles of length at least five
   for the statement that every sparse DNN matrix is CP. Our theorem
   includes five-cycles and **does not** replace arbitrary sparse CP
   cones by DNN cones. Instead, it represents low-dimensional row slices
   by small simplex blocks. Confusing these two facts would give a false
   proof. The exact gap witness below exhibits this distinction.

9. `literature/papers/baek2026-sum-of-squares-certificates-for/fulltext.md`,
   local PDF page markers **1--5**, supplies additional context on
   established Motzkin--Straus and copositivity results. Its graph
   polynomial/SOS theorems are not the theorem proposed here.

The broad local searches also found RLT and rank-one convexification
literature. They did not identify a local statement of the two-row theorem.
This is a limited comparison, not a comprehensive literature review.

## 1. A support reduction that preserves all retained products

Let \(A\in\mathbb R^{r\times n}\) include the row \(\mathbf1^T\),
let \(b\) have value one in that row, and set
\(P=\{x\geq0:Ax=b\}\). Other rows may be redundant. We assume
nonemptiness; empty slices can simply be discarded. For a graph \(G\),
call a set \(S\subseteq V\) **admissible** if the columns of \(A\)
indexed by every independent subset of \(G[S]\) are linearly independent.

### Lemma 1: independent-set kernel splitting

Every point
\[
 (x,(x_ix_j)_{ij\in E}),\qquad x\in P,
\]
is a finite convex combination of such points whose positive-coordinate
supports are admissible. In this combination the mean of every square
is at least the square of the original coordinate.

**Proof.** Suppose the positive support of \(x\) contains an independent
set \(I\) whose columns are dependent. Choose \(d\neq0\) supported on
\(I\), with \(Ad=0\). The conservation row gives
\(\mathbf1^Td=0\), so \(d\) has both positive and negative entries.
Define
\[
 a=\min_{d_i<0}\frac{x_i}{-d_i}>0,\qquad
 c=\min_{d_i>0}\frac{x_i}{d_i}>0,
\quad x^+=x+ad,\quad x^-=x-cd.
\]
Both points belong to \(P\), and each has smaller positive support.
With \(\lambda=c/(a+c)\),
\(x=\lambda x^++(1-\lambda)x^-\).
For every retained edge \(ij\), independence of \(I\) gives
\(d_id_j=0\). Thus
\[
 (x_i+sd_i)(x_j+sd_j)
   =x_ix_j+s(d_ix_j+x_id_j)
\]
is affine in \(s\). Consequently
\[
 x_ix_j=\lambda x_i^+x_j^+
            +(1-\lambda)x_i^-x_j^-\quad(ij\in E).
\]
Convexity of a square gives
\(x_i^2\leq\lambda(x_i^+)^2+(1-\lambda)(x_i^-)^2\).
Repeat separately at every resulting point with a dependent independent
set. Every branch loses a positive coordinate at each split, so recursion
terminates after finitely many splits. Induction proves all assertions.
\(\square\)

This is an exact vector identity for all retained edges. It does not
preserve unobserved products or exact square coordinates. The finite
splitting tree need not have polynomial size; the later formulation does
not enumerate that tree.

For two rows \(A=(\mathbf1^T;q^T)\), the necessary directions are explicit:

- An independent pair \(i,j\) with \(q_i=q_j\) admits
  \(d_i=1,d_j=-1\).
- An independent triple \(i,j,k\) with not all \(q\)'s equal admits
  \[
  (d_i,d_j,d_k)=(q_j-q_k,q_k-q_i,q_i-q_j).
  \]

If all three \(q\)'s are equal, the pair rule applies first. No search
for larger independent sets is needed: any set of at least three columns
of a two-row matrix is dependent.

### Corollary 1: square hypographs and concave epigraphs

The same support reduction describes
\[
 \operatorname{conv}\{(x,z,t):x\in P,\ z_{ij}=x_ix_j,
                                      \ t_i\leq x_i^2\ (i\in L)\}.
\]
Indeed, if the decomposition in Lemma 1 has square means \(s_i\), then
\(s_i\geq x_i^2\geq t_i\). At every atom assign its square minus the
same nonnegative number \(s_i-t_i\). The mean hypograph coordinate is
then \(t_i\). The reverse inclusion is immediate because all final
atoms are original feasible points.

Equivalently, one may retain epigraphs of
\(\alpha_i+\beta_i x_i-\gamma_i x_i^2\), with \(\gamma_i\geq0\).
For \(\gamma_i>0\), apply the affine substitution
\(t_i=(\alpha_i+\beta_i x_i-\tau_i)/\gamma_i\). Affine costs need
no square coordinate.

More general separable concave epigraphs also survive the support
reduction by concavity, but the finite SDP construction below is asserted
only for quadratic terms.

## 2. Two rows plus triangle-free products leave dimension at most three

### Lemma 2: the five-coordinate bound

For \(A=(\mathbf1^T;q^T)\) and triangle-free \(G\), every admissible
support \(S\) has at most five vertices, and
\[
 \dim\{x\geq0:Ax=b,\ x_{V\setminus S}=0\}\leq3.
\]
If \(|S|=5\), its induced graph is a five-cycle.

**Proof.** An independent triple is dependent in a two-row matrix, so
\(G[S]\) contains no independent triple. A triangle-free graph on six
vertices always contains an independent triple: choose a vertex. Three
neighbors would be independent. If it has fewer than three neighbors,
choose three nonneighbors; they contain a nonadjacent pair because they
cannot be a triangle, and that pair together with the chosen vertex is
independent. Thus \(|S|\leq5\).

If \(A_S\) has rank two, the affine solution space has dimension
\(|S|-2\leq3\), and nonnegativity can only reduce dimension. If it
has rank one, all its \(q_i\)'s are equal. Any nonedge would then be
a dependent independent pair, contrary to admissibility. Thus \(S\)
is a clique, of size at most two, and the slice has dimension at most one.

Finally suppose \(|S|=5\). Degree at least three would give an
independent triple. Degree at most one leaves three nonneighbors, again
giving an independent triple. Every degree is therefore two; a simple
triangle-free 2-regular graph on five vertices is a five-cycle.
\(\square\)

This is the substantive extra-row extension. With one conservation row,
the same splitting argument stops at cliques (a well-established simplex
reduction). With two rows, nonclique supports remain, but their dimension
stays low enough for exact small SDP blocks.

## 3. Exact SDP formulation

For each admissible \(S\), \(|S|\leq5\), let
\[
 P_S=\{x\in P(q,\theta):x_{V\setminus S}=0\}.
\]
Discard empty slices. Their vertices are explicit:

- \(e_i\) when \(i\in S\) and \(q_i=\theta\);
- for \(q_i<\theta<q_j\), the point with
  \[
  v_i=\frac{q_j-\theta}{q_j-q_i},\qquad
  v_j=\frac{\theta-q_i}{q_j-q_i},
  \]
  and all other entries zero.

To justify completeness, a slice vertex cannot have a nonzero kernel
direction supported on its positive coordinates. Its support therefore
has at most two coordinates when the two rows are independent, and one
coordinate when they are redundant. The displayed points give precisely
these possibilities. Degenerate feasible slices supported entirely on
\(q_i=\theta\) are also covered by their unit vertices.

There are at most six vertices per admissible slice. In the rank-two
case write \(k=|\{i\in S:q_i=\theta\}|\), and let \(l,h\) count
strictly lower and higher coefficients. The vertex count is \(k+lh\),
with \(k+l+h\leq5\), and is at most six. In the rank-one case
admissibility gives at most two vertices.

Cover \(P_S\) by all simplices formed from at most four affinely
independent slice vertices. Caratheodory's theorem and Lemma 2 prove
coverage. This deliberately redundant cover avoids any assumption about
a particular triangulation. It has at most
\(\sum_{j=1}^4\binom6j=56\) blocks per support. A triangulation can be
used instead without changing the proof.

Index these simplices by \(a\), let \(k_a\leq4\) be their numbers
of vertices, and let \(V_a\in\mathbb R^{n\times k_a}\) contain their
vertices as columns. For every block introduce a symmetric matrix \(W_a\)
and impose
\[
 W_a\succeq0,\qquad W_a\geq0\quad\hbox{entrywise}.
\]
Define the aggregated moments
\[
 \rho=\sum_a\mathbf1^TW_a\mathbf1,\qquad
 m=\sum_aV_aW_a\mathbf1,\qquad
 Y=\sum_aV_aW_aV_a^T.
\]
Only the required entries of \(Y\) need be formed.

### Theorem 1: the exact two-row joint hull

For triangle-free \(G\), the constraints
\[
 \boxed{\quad
 \rho=1,\qquad x=m,\qquad z_{ij}=Y_{ij}\ (ij\in E),\qquad
 t_i\leq Y_{ii}\ (i\in L),\qquad
 W_a\succeq0,\ W_a\geq0
 \quad}                                                     \tag{SDP}
\]
project exactly to
\[
 H=\operatorname{conv}\{(x,z,t):x\in P(q,\theta),\
                    z_{ij}=x_ix_j,\ t_i\leq x_i^2\ (i\in L)\}.
\]
Dropping \(t\) and its inequalities gives the exact graph hull.

For rational \(q,\theta\), this is a polynomial-size rational SDP
formulation with \(O(n^5)\) blocks, each of order at most four, and
polynomial coefficient encoding length. No closure operation is needed.

**Proof.** Lemma 1 and Corollary 1 reduce the hull to the union of the
admissible slices. Each slice is covered by the displayed simplices.
For a simplex point \(u=V_a\beta\), \(\beta\geq0\),
\(\mathbf1^T\beta=1\), assigning \(W_a=\lambda\beta\beta^T\)
represents an atom of mass \(\lambda\) and all its first and second
moments. Summing represents every finite mixture, including arbitrary
downward hypograph slack.

Conversely, since \(k_a\leq4\), the classical identity
\(\mathrm{DNN}_{k_a}=\mathrm{CP}_{k_a}\) gives a finite decomposition
\(W_a=\sum_b r_{ab}r_{ab}^T\), \(r_{ab}\geq0\). Ignore zero
vectors. For every remaining vector set
\[
 \lambda_{ab}=(\mathbf1^Tr_{ab})^2,\qquad
 \beta_{ab}=\frac{r_{ab}}{\mathbf1^Tr_{ab}},\qquad
 u_{ab}=V_a\beta_{ab}.
\]
These are feasible simplex points in \(P_S\), with positive weights
whose sum is \(\rho=1\). Their mean is \(m=x\), and their second
moment matrix is \(Y\). In particular they realize every retained edge
coordinate. If hypograph coordinates are present, distribute the
nonnegative mean surplus \(Y_{ii}-t_i\) by the same subtraction at
every atom. This gives a convex combination of original hypograph points.

There are \(O(n^5)\) supports and a bounded number of blocks per support.
Each block has at most ten independent matrix entries and involves at
most five original variables and ten possible products. Hence the count
also bounds the number of nonzero coefficients, up to a constant, apart
from the original-coordinate bookkeeping. Slice vertices use only
differences and quotients of rational row coefficients, so their bit
length, and that of products used in the linear maps, is polynomial in
the input bit length. The finite cover can be generated by enumerating
small subsets and rational rank tests.

Finally, entrywise nonnegativity and \(\rho=1\) bound every entry of
every \(W_a\) between zero and one. The moment projection without
hypographs is compact. Adding the closed downward coordinate cone gives
exactly the displayed hypograph hull and is closed. Thus no limiting
mixtures or closure conventions are hidden in (SDP). \(\square\)

### Special cases and implementation meaning

- Five-coordinate supports occur only on induced five-cycles. On a
  triangle-free graph with no induced five-cycle, support enumeration
  stops at size four and blocks have order at most three: the rank-two
  slices then have dimension at most two.
- Every admissible four-coordinate support induces a triangle-free graph
  with no independent triple: its graph is \(2K_2\), \(P_4\), or
  \(C_4\). This further narrows enumeration. Dependent nonedge pairs
  with equal \(q\)-values must still be discarded.
- If the second row is redundant, admissible supports are cliques of
  size at most two, recovering an SOCP. This degeneracy is handled by
  the same construction.
- A positive weighted conservation row
  \(\sum_i a_i(v_i-l_i)=B\), \(a_i>0,B>0\), is normalized by
  \(x_i=a_i(v_i-l_i)/B\). Original products transform into scaled
  normalized products plus affine terms. An inequality budget is
  handled by one nonnegative residual variable, an isolated vertex in
  the product graph. A second inequality needs another slack and is
  not automatically a two-row normalization: preserve the total count
  of independent equations and the nonnegative conservation domain.
- Exactness allows continuous graph points. Integer restrictions can
  be relaxed to obtain valid cuts, but their mixed-integer hull is not
  asserted to equal (SDP).

The formulation is a concrete conic representation and a separation
problem of polynomial size. This note does **not** assert an exact
polynomial-bit rational SDP membership algorithm, exact rational CP
factorization, or a universally attained finite dual separator without
the usual conic regularity qualifications. Floating point SDP solutions
are numerical evidence unless their resulting cuts are separately
validated. This distinction matters at lower-dimensional slices.

## 4. One-row reference: exact SOCP and direct separation

This section is a proved consequence of the classical clique reduction
and low-dimensional simplex hulls. It is included to identify the cheap
baseline that must be beaten; it is not the main novelty candidate.

On \(\Delta=\{x\geq0:\mathbf1^Tx=1\}\), with triangle-free \(G\),
nonedge-pair splitting in Lemma 1 leaves only edge and vertex atoms.
Introduce nonnegative endpoint allocations \(d_i^e,d_j^e\) for every
edge \(e=ij\). The exact graph hull is
\[
 z_e\geq0,\qquad d_i^ed_j^e\geq z_e^2,\qquad
 \sum_{e\ni i}(d_i^e+z_e)\leq x_i,\qquad
 x\geq0,\quad\mathbf1^Tx=1.                              \tag{SOC}
\]
Each edge contributes the DNN/CP matrix
\(\begin{pmatrix}d_i^e&z_e\\z_e&d_j^e\end{pmatrix}\).
The unused row budget at a vertex contributes a unit-vertex atom. The
sum of all masses is precisely \(\sum_i x_i=1\), which proves the
reverse inclusion. The forward inclusion follows from pair splitting.
Square hypographs, if retained, add exactly
\[
 t_i\leq x_i-\sum_{e\ni i}z_e.                            \tag{SQ}
\]
Indeed the right-hand side is the total diagonal moment in every such
edge/vertex representation. For original graph points it dominates
\(x_i^2\), because the omitted products are nonnegative.

There is also a single original-coordinate matrix test:
\[
 M(x,z)=\operatorname{Diag}(x)
          -\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T
       \succeq0.                                         \tag{M}
\]
Under \(z\geq0\), (SOC) and (M) are equivalent. To see the forward
implication, change the off-diagonal sign of each edge's 2-by-2 matrix
and sum; leftover diagonal budgets are nonnegative. Conversely, \(M\)
is a symmetric matrix with nonpositive off-diagonal entries. On each
connected component of its positive-edge graph, a smallest-eigenvalue
eigenvector \(p\) can be chosen strictly positive: take absolute values
in the Rayleigh quotient; the eigenvector equation prevents a zero next
to a positive entry. If the component eigenvalue is \(\lambda\geq0\),
set
\[
 d_i^{ij}=z_{ij}\frac{p_j}{p_i}.
\]
Then \(d_i^{ij}d_j^{ij}=z_{ij}^2\) and
\(\sum_jd_i^{ij}=x_i-\sum_jz_{ij}-\lambda\leq
x_i-\sum_jz_{ij}\). Isolated vertices have no allocation to make.
This proves (SOC).

A violated eigenvector produces the explicit valid affine inequality
\[
 \boxed{\quad
 \sum_{ij\in E}(v_i+v_j)^2z_{ij}
       \leq\sum_i v_i^2x_i\quad}                         \tag{CUT}
\]
for any fixed \(v\in\mathbb R^n\). A nonnegative vector suffices for
separation, and a sufficiently accurate rational approximation to a
strictly violated eigenvector gives rational coefficients and a strict
violation. Evaluating a specified cut takes \(O(n+|E|)\) arithmetic
operations. The matrix eigenvalue test has its ordinary numerical cost;
this is not an asserted exact rational eigenvalue oracle.

For a star with center zero this reduces to the explicit condition
\[
 x_0-\sum_i z_{0i}\ \geq\
       \sum_i\frac{z_{0i}^2}{x_i-z_{0i}},\qquad
 x_i-z_{0i}\geq0.                                       \tag{STAR}
\]
Use the closed perspective convention: a summand is zero at
\((z_{0i},x_i-z_{0i})=(0,0)\), and infinite when its denominator is
zero but its numerator is nonzero. Equivalently
\(\sum_i x_i^2/(x_i-z_{0i})\leq1\). A nonzero leaf may be
realized by the single edge atom with center value \(z_{0i}/x_i\),
leaf value \(1-z_{0i}/x_i\), and weight
\(x_i^2/(x_i-z_{0i})\); the remaining weight sits at the center
vertex. This recovers the original means and products directly.

Taking \(v=\mathbf1\) in (CUT) gives the established triangle-free
Motzkin--Straus bound \(\sum_ez_e\leq1/4\).

## 5. Exact gap beyond termwise McCormick, RLT and Shor

Let \(G=C_5\), with vertices numbered \(0,\ldots,4\), and impose
\[
 \mathbf1^Tx=1,\qquad q^Tx=0,\qquad
 q=(0,5,-8,8,-5).
\]
The objective is to maximize \(\sum_{i=0}^4x_ix_{i+1}\), indices
modulo five. Its true value is **exactly \(1/4\)**: the triangle-free
bound proves the upper bound, and
\(x=(0,0,1/2,1/2,0)\) satisfies both rows and attains it.

Define a symmetric nonnegative matrix \(B\) by
\[
 B_{ii}=(17/10,\ 8/5,\ 13/8,\ 13/8,\ 8/5)_i,\qquad
 B_{i,i+1}=B_{i+1,i}=1,
\]
with other off-diagonal entries zero. Let
\[
 T=\mathbf1^TB\mathbf1=363/20,\qquad
 X=B/T,\qquad x=X\mathbf1.
\]
Then
\[
 x=(74/363,\ 24/121,\ 145/726,\ 145/726,\ 24/121),
 \qquad Xq=0,
 \qquad\sum_iX_{i,i+1}=100/363>1/4.                     \tag{WITNESS}
\]

Here is an exact PSD proof. Under the reflection fixing vertex zero and
exchanging \(1\leftrightarrow4\), \(2\leftrightarrow3\), the matrix
decomposes into an antisymmetric block
\[
 \begin{pmatrix}8/5&1\\1&5/8\end{pmatrix}\succeq0
\]
and, in normalized symmetric coordinates, the block
\[
 \begin{pmatrix}
 17/10&\sqrt2&0\\
 \sqrt2&8/5&1\\
 0&1&21/8
 \end{pmatrix}.
\]
The latter has leading principal minors
\(17/10,18/25,19/100\), all positive. Thus \(B\succeq0\).
Furthermore,
\[
 \begin{pmatrix}1&x^T\\x&X\end{pmatrix}
   =\begin{pmatrix}\mathbf1^T\\I\end{pmatrix}
       X\begin{pmatrix}\mathbf1&I\end{pmatrix}\succeq0.
\]
The witness therefore satisfies Shor, complete entrywise nonnegativity,
the conservation equations \(X\mathbf1=x\), and the multiplied second
row \(Xq=0\). These are the full first-level RLT moment equations
for the defining nonnegative two-row polytope, not just a selection of
product McCormick inequalities. It also satisfies every McCormick
inequality formed from the **tight coordinate upper bounds**
\((1,8/13,1/2,1/2,8/13)\), as checked exactly in `check.py`.

In fact, products of arbitrary valid affine inequalities for this
polytope also pass. By the linear Farkas representation, each such
inequality is, on the two-row affine space, a nonnegative combination
of coordinates plus a nonnegative constant. Constants can be
homogenized with \(\mathbf1^Tx=1\). Products then evaluate to
nonnegative combinations of entries of \(X\); row-vanishing factors
evaluate to zero because \(X\mathbf1=x\) and \(Xq=0\).

Both the exact two-row lift and the simpler one-row cut
\(\sum_ez_e\leq1/4\) exclude (WITNESS). The certified witness gap is
\[
 100/363-1/4=37/1452\approx0.0254821,
 \qquad\frac{100/363}{1/4}-1=37/363\approx10.1928\%.
\]
This proves a strict strength gap against the stated RLT-plus-Shor
baseline. It does **not** prove a gain over the exact one-row hull,
nor is the separating Motzkin--Straus inequality new.

## 6. Targeted computation and an inconclusive stronger comparison

All new computation is contained in this directory. No network call,
package installation, solver implementation, project-wide check or CI
inspection was used.

### Exact arithmetic checks

Command actually run from the repository root:

```sh
python3 research-20261026-joint-convexification/directions/row-coupling/check.py
```

Result: success. The adjacent `check-output.json` records:

- 120 seeded cases on small odd cycles and bipartite graphs, with
  repeated and distinct integer second-row coefficients;
- 1,074 exact terminal atoms, all preserving both rows, all means and
  every retained product, with square means increasing as claimed;
- support bound five attained, maximum slice vertex count six attained;
- exact rational simplex embeddings for all 1,074 atoms, including
  sixteen embeddings using four simplex vertices;
- all 31 principal minors of the rational five-cycle witness checked
  nonnegative, both moment row equations checked, and 25 pairs checked
  against tight-bound McCormick inequalities;
- exact gap \(37/1452\) and relative witness gap \(37/363\).

All assertions in this script use `fractions.Fraction`; no floating point
tolerance is used. These are small independent finite checks of the
construction, not substitutes for the proofs or an external novelty audit.

### Numerical comparison against a stronger baseline

Command actually run:

```sh
python3 research-20261026-joint-convexification/directions/row-coupling/probe.py
```

This uses already installed CVXPY/CLARABEL, on only five variables. The
baseline includes **both** Shor/RLT for the two-row domain and the exact
one-row spectral condition (M). The exact comparison uses the full
dimension-three slice with six vertices, covered by twelve nondegenerate
four-vertex simplices. Row data are
\(q=(-3,-1,2,4,7)\), \(\theta=0\); 24 seeded integer linear
objectives in \((x,z)\) were compared.

No meaningful separation was observed. The largest reported baseline
minus exact value was about \(6.0\times10^{-9}\); that baseline solve
had status `optimal_inaccurate`, and CVXPY emitted its numerical accuracy
warning. These values do not establish a strict gap or equality of the
two relaxations. The full numerical record, statuses and best reported
point are in `probe-output.json`.

**Unresolved question, not a conjecture supported by proof:** can
Shor/RLT together with (M), perhaps with suitable row-dependent spectral
cuts, already describe the exact two-row graph hull? The present exact
small-block representation remains valid regardless. Establishing a
strict gap against that stronger cheap baseline, or proving equality,
would materially sharpen the practical contribution.

Other targeted preliminary commands actually run were the local
`importlib.util.find_spec` availability check for NumPy, SciPy, SymPy and
CVXPY, and a five-by-five NumPy eigenvalue/row-kernel calculation used
to choose the rational witness:

```sh
python3 - <<'PY'
import importlib.util
for n in ['numpy','scipy','sympy','cvxpy']:
 print(n, bool(importlib.util.find_spec(n)))
PY

python3 - <<'PY'
import numpy as np
r=1.6
X=np.diag([1.7,r,1+1/r,1+1/r,r])
for i in range(5): X[i,(i+1)%5]=X[(i+1)%5,i]=1
print(np.linalg.eigvalsh(X))
print(X.sum(axis=1), X.sum(),5/X.sum())
print(X@np.array([0,1,-r,r,-1]))
PY
```

The availability check found all four packages. The latter reported eigenvalues
approximately \((0,0.02304,2.225,2.27145,3.63051)\) for \(B\), row
sums \((3.7,3.6,3.625,3.625,3.6)\), and zero row-kernel residual to
displayed precision. Those preliminary floating point values were
superseded by the exact principal-minor checks above. Source reads and
`rg` searches supplied the local audit, not experimental results.

## 7. Limitations and next review questions

1. **No arbitrary box caps in the exactness theorem.** Independent-set
   shifts may hit an upper bound without removing a coordinate. For
   example, a box-constrained slice may have all six coordinates fixed
   positive even when its product graph has no edges. Thus the support
   theorem cannot be extended by simply retaining extra upper bounds.
   Dropping those bounds gives a valid relaxation; intersecting them
   afterward need not recover the full bounded-domain hull.
2. **No exact-square claim.** With exact square coordinates, a
   nontrivial split changes their means. The direction
   \(t_i\leq x_i^2\) is essential. Positive square epigraphs are
   not covered by the reduction.
3. **No arbitrary third equation claim.** An independent triple can
   have independent columns for three rows. The five-coordinate bound
   and dimension-three conclusion then fail. Lemma 1 still holds,
   but this note supplies no equally small exact conic theorem there.
4. **No uniform computational speed claim.** \(O(n^5)\) is an
   explicit polynomial-size result, not a fast root separator for every
   MINLP. The one-row SOCP has only \(O(|E|)\) variables and a spectral
   separator, and is an essential stronger practical comparator.
5. **No general nonlinear or integer hull.** General concave costs
   retain only the support-reduction part; arbitrary graph functions,
   exact squares and integrality need additional arguments.
6. **Prior work may already imply part or all of the theorem.** An
   independent review should compare the two-row support reduction with
   general polytope convex-face results and sparse standard-quadratic
   programming, beyond the finite repository search. No external
   priority statement should be made from this note.

All new/changed files for this assigned turn are:

- `research-20261026-joint-convexification/directions/row-coupling/note.md`
- `research-20261026-joint-convexification/directions/row-coupling/check.py`
- `research-20261026-joint-convexification/directions/row-coupling/check-output.json`
- `research-20261026-joint-convexification/directions/row-coupling/probe.py`
- `research-20261026-joint-convexification/directions/row-coupling/probe-output.json`

No files outside this assigned directory were modified. No commits were
created. CI was not inspected or duplicated.
