**Two-row forest hulls: an exact quadratic-size lift and a rational support oracle**

Research follow-up and complete independent reconstruction of the input
results, 2026-10-26. Repository sources only.

The useful new candidate is an exact construction for **every forest**, with
arbitrary rational second-row coefficients. It has \(O(n^2)\) nonnegative
PSD blocks of order at most three. More practically, its support function
and the validity of any proposed rational affine cut can be computed in
\(O(n^2)\) rational arithmetic operations and comparisons, without a conic
solve. The algorithm examines quadratic functions on triangles, segments,
and points. Singular quadratics need no limiting argument or algebraic root
oracle. All intermediate numbers have polynomial encoding length.

A five-vertex path gives a precise warning about making the construction
smaller: omitting disconnected four-coordinate supports loses a factor of
two in one scalar optimum and misses an actual atom with every coordinate
and observed product strictly positive. The repair includes unions of two
disjoint edges, rather than only connected path bags.

These are **new author results awaiting two other complete independent
reviews**. This report's independent audit of the old inputs does not count
as an independent review of the results invented here. The construction
uses the existing independent-set kernel lemma and the classical
low-dimensional CP/DNN representation. It sharpens their algorithmic
consequence on forests; it is not a new shifting principle, CP identity,
vertex-pair LP, or general forest-QP tractability claim. External priority
remains unresolved.

**Frozen inputs and independence.** All writes are in this assigned
directory. The three manifests
[input-manifest.json](input-manifest.json),
[comparison-input-manifest.json](comparison-input-manifest.json), and
[primary-input-manifest.json](primary-input-manifest.json) record 25 frozen
inputs, including primary PDFs. Their copies are under `inputs/`. In
particular, the original row-coupling note has SHA256
`2df5ed2343b6211007561a6c79a0ad6f389bd04a07a27df67988a631fa16135a`,
and the strengthened comparison note has SHA256
`913a4fab3be402db9a5f417f1a7ffe39a0ddb3d380efccb494ec112cd4f40d23`.

Before opening any reviewer verdict I reconstructed the complete original
theorem, the exact one-row baseline, the full affine-RLT interpretation,
and both path certificates. I also wrote the new forest arguments in
[reconstruction-before-reviews.md](reconstruction-before-reviews.md).
[independence-receipt.json](independence-receipt.json) records its SHA256,
`b1ee2251c399da9a9373cdbc2c1cf0773b8696110ba3b7612900d2d815166de7`,
at `2026-10-26T21:16:41.920941+00:00`. That file has remained unchanged.
Only afterward did I consult both row-strength reviews and the two original
two-row reviews. The author notes themselves summarize earlier concerns;
this limits any stronger claim of blindness to the research history.
The exact checker was written after the proof checkpoint. It imports no
author/reviewer modules and calls no solver.

**Claim-by-claim disposition.**

1. The original \(O(n^5)\), order-four-block theorem is mathematically
   correct, including its joint-vector assertion, rank degeneracies,
   square hypographs, rational encoding and ordinary-hull convention.
   It supplies the support lemma used below. Its original C5 witness
   alone does not beat the complete one-row hull.
2. The five- and six-variable path witnesses in the strength follow-up
   pass the complete stated baseline. The gap
   \(217181/28125000\) on the six-variable path is exact. Both fresh
   existing reviews agree; the reconstruction and checker here also
   establish it independently. The classical vertex-pair LP supplies
   that same cut.
3. **New candidate:** all forest supports needed by the kernel lemma can
   be generated in \(O(n^2)\) time by singletons, pairs, edge-plus-vertex
   triples and pairs of disjoint edges. The exact support count and
   row-data filtering are proved below.
4. **New candidate:** triangulating these slices gives the exact
   \(O(n^2)\) lift, with blocks of order at most three and a sparse
   \(O(n^2)\) coefficient count. The proof includes both hull inclusions.
5. **New candidate:** scalar support optimization and rational affine-cut
   validation require \(O(n^2)\) rational operations and polynomial bit
   complexity. A rational maximizing original atom has at most four
   positive coordinates. Point separation and fixed-mean envelope
   evaluation are not asserted to take one such call.
6. **New candidate:** connected supports of size at most four, or all
   supports of size at most three, are insufficient, even on a connected
   five-vertex path. The exact loss and a representing-law repair are
   given below. This is a limitation of support pruning, not an
   extension-complexity lower bound.
7. The forest hull and its complete affine-cut family strictly strengthen
   the entire exact one-row hull plus full affine two-row degree-two
   RLT/Shor, by the existing six-variable witness. Neither a strict gap
   from that baseline **intersected with** the vertex-pair LP nor a speed
   advantage in a solver is established.

**Domain and the established support lemma.** Let \(G=([n],E)\) be a
finite simple forest, \(n\geq1\), and set
\[
 P=\{u\geq0:\mathbf1^Tu=1,\ q^Tu=\theta\},\qquad
 H_L=\operatorname{conv}\{(u,(u_iu_j)_{ij\in E},t):u\in P,
                                      \ t_i\leq u_i^2\ (i\in L)\}.
                                                        \tag{F1}
\]
The graph hull has \(L=\varnothing\). The original domain has no
additional coordinate caps, independent equations or integrality conditions.
The lift theorem holds over real row data; the algorithm and encoding
statements below assume rational row data, objectives and cuts.

Write \(A=(\mathbf1^T;q^T)\). A support \(S\) is admissible when
the columns \(A_I\) are independent for every independent vertex set
\(I\subseteq S\). Here is the full argument underlying the old lemma,
so that the new result does not rely on a component-only audit. If a
positive support contains a dependent independent set, take nonzero \(d\)
supported there with \(Ad=0\). The conservation row makes \(d\) have
both signs. Let
\[
 a=\min_{d_i<0}u_i/(-d_i),\quad b=\min_{d_i>0}u_i/d_i,
 \quad u^+=u+ad,\quad u^-=u-bd,\quad p=b/(a+b).
\]
Both endpoints are row feasible and lose positive support; their mean is
\(u\). Direct expansion gives
\[
 p u_i^+u_j^++(1-p)u_i^-u_j^-=u_iu_j+ab\,d_id_j.             \tag{F2}
\]
For every observed edge, \(d_id_j=0\). Thus the same law preserves the
**entire** retained product vector. For squares the increment is
\(ab\,d_i^2\geq0\). Repeat along every branch; support decreases
strictly, so the finite decomposition ends in admissible supports. If its
square means are \(s_i\geq u_i^2\geq t_i\), assign each final atom
its own square minus the same surplus \(s_i-t_i\). This recovers every
hypograph mean with one common law. It does not preserve exact squares.

For completeness, the original triangle-free theorem follows in full from
this lemma. Every independent triple is dependent in a two-row matrix.
A triangle-free graph on six vertices has an independent triple: three
neighbors of a vertex are independent; otherwise three nonneighbors contain
a nonadjacent pair, which joins that vertex. Hence admissible supports have
size at most five. On five vertices, degrees at least three or at most one
would again give an independent triple; degree two everywhere forces C5.
Rank two leaves affine dimension at most three. Rank one means all local
qualities coincide; a nonedge pair would be dependent, so the support is a
clique of size at most two. Slice vertices are the singletons and
straddling pairs described below. A five-coordinate slice has at most six
vertices and admits a cover by at most 56 simplices with at most four
vertices. The CP normalization proof in (F6) below, now with order at most
four, proves its exact finite lift. Enumeration and constant-size rational
maps give \(O(n^5)\) coefficients. This reconstructs every structural
step of the original theorem, rather than only its forest specialization.

**Forest supports and the exact quadratic count.** A forest is bipartite.
An induced support of size at least five has a color class of size at least
three. Thus every admissible support has at most four vertices. On three
vertices, absence of an independent triple is equivalent to the presence
of an edge. On four vertices, the only forests without an independent
triple are \(2K_2\) and \(P_4\): the other forest types are empty,
one edge plus isolated vertices, \(P_3\) plus an isolated vertex, and a
three-leaf star, each of which has an independent triple.

Consequently the following generation is complete:

- Generate all singletons and unordered pairs.
- For each edge generate its union with every other vertex.
- For each pair of disjoint edges generate their four endpoints.
- Remove duplicates, then reject any support with an equal-quality
  nonedge pair. Discard empty row slices.

The first three steps generate exactly the supports with no independent
triple. For a disjoint edge pair, acyclicity permits at most one additional
edge among its four endpoints, producing \(2K_2\) or \(P_4\).
Conversely each such induced graph has its unique perfect matching, so
two different disjoint edge pairs cannot generate the same four-support.
After these steps, only independent singletons and pairs can require a
rank test; a pair is dependent exactly when its qualities are equal.
Thus the row-data filter is also sufficient for admissibility.

Let \(m=|E|\), \(d_v=\deg(v)\), and
\(D=\sum_v\binom{d_v}{2}\). The number of triples with an edge is
\(m(n-2)-D\): an induced \(P_3\) is counted twice by its edges,
and there are exactly \(D\) such triples. The four-support count is
\(\binom m2-D\), the number of disjoint edge pairs. Thus, before
quality filtering and emptiness checks, the exact number is
\[
 K_G=n+\binom n2+m(n-2)+\binom m2-2D.                        \tag{F3}
\]
It is \(O(n^2)\), since \(m\leq n-1\). It can be generated by
\(O(n^2+mn+m^2)\) operations, without enumerating all four-subsets.
An \(O(n^2)\) adjacency table permits constant-size induced-graph tests.
Emit a triple only from its lexicographically first induced edge; each
four-support is already emitted once by its unique perfect matching.
Thus duplicate removal needs no larger table or logarithmic dictionary
cost. On the path with \(n\geq2\),
\[
 K_{P_n}=2n^2-6n+7;\qquad K_{P_1}=1.                        \tag{F4}
\]
These formulas describe this construction, not a lower bound on the
size of every possible exact formulation. In particular, there is no
claim that a path must require quadratically many blocks.

**Each row slice needs at most two triangles.** For an admissible support
\(S\), let \(P_S=P\cap\{u_{\bar S}=0\}\). Its vertices are
exactly
\[
 e_i\quad(q_i=\theta),\qquad
 v_i=\frac{q_j-\theta}{q_j-q_i},\quad
 v_j=\frac{\theta-q_i}{q_j-q_i}
               \quad(q_i<\theta<q_j),                       \tag{F5}
\]
with all other coordinates zero. At a vertex, positive supported columns
must be independent; otherwise a small supported kernel segment contradicts
extremality. Conversely each displayed support has a unique feasible point,
so it is extreme. Equal qualities require no division. On a threshold
endpoint, only unit vertices on that threshold remain.

If the local rank is two, \(\dim P_S\leq |S|-2\leq2\).
If \(k,l,h\) count qualities equal to, below and above the threshold,
the vertex count is \(k+lh\leq4\). A two-dimensional slice is a
triangle or convex quadrilateral, so one or two triangles suffice. A lower
dimensional slice is a segment or point and uses one block of the appropriate
smaller order. If the local rank is one, admissibility makes \(S\) a
clique, hence of size at most two, and the same conclusion holds.

This triangulation can be constructed rationally with a bounded number
of operations per support. Project onto a pair among the at-most-four
supported coordinates that is independent on the two-dimensional affine
hull. For four vertices, test the constant
number of cyclic orders by rational signed areas, then use a diagonal
fan. Actual vertices of a two-dimensional quadrilateral have no collinear
triple. Segment and point cases are processed before any area division.
An alternative redundant cover of at most 14 vertex subsets avoids ordering
altogether, with the same asymptotic bounds.

**The exact lift and both inclusions.** Index the resulting simplices by
\(a\); let \(V_a\) be the matrix of their vertices, with at most
three columns. Introduce symmetric matrices \(W_a\) and impose
\[
 \begin{split}
 &W_a\succeq0,\quad W_a\geq0\text{ entrywise},\qquad
       \sum_a\mathbf1^TW_a\mathbf1=1,\\
 &x=\sum_a V_aW_a\mathbf1,\qquad
 z_{ij}=\sum_a(V_aW_aV_a^T)_{ij}\quad(ij\in E),\\
 &t_i\leq\sum_a(V_aW_aV_a^T)_{ii}\quad(i\in L).
 \end{split}                                                \tag{F6}
\]
There are at most \(2K_G\) blocks, each of order at most three. No dense
aggregate moment matrix needs to be materialized.

For the forward inclusion, the established support lemma replaces every
original graph/hypograph atom by finitely many admissible-support atoms.
Every such atom belongs to one displayed simplex and can be written
\(u=V_a\beta\), \(\beta\geq0\), \(\mathbf1^T\beta=1\).
An atom of mass \(\lambda\) contributes
\(W_a=\lambda\beta\beta^T\). These contributions reproduce all
first and retained second moments and dominate the chosen hypograph means.

For the reverse inclusion, the classical identity
\(\mathrm{DNN}_k=\mathrm{CP}_k\), \(k\leq4\), applies to
each \(k\leq3\) block. Write
\(W_a=\sum_b r_{ab}r_{ab}^T\), \(r_{ab}\geq0\). For each
nonzero vector put
\[
 \lambda_{ab}=(\mathbf1^Tr_{ab})^2,\quad
 \beta_{ab}=r_{ab}/(\mathbf1^Tr_{ab}),\quad
 u_{ab}=V_a\beta_{ab}.                                     \tag{F7}
\]
These are row-feasible original atoms. The weights sum to one by (F6),
their coordinate mean is \(x\), and their second moments give every
\(z\) and the displayed diagonal means. Subtracting the nonnegative
diagonal surplus from each atom's hypograph coordinate recovers \(t\).
Thus the projection of (F6) is exactly the ordinary hull (F1).

All entries of normalized \(W_a\) are between zero and one. The
graph moment image is therefore compact; adding the closed downward cone
in the hypograph coordinates remains closed, since a convergent sequence
has a subsequence with convergent compact components. No general claim
about closed linear images of cones is needed. If \(P\) is empty, no
nonempty simplex is generated and mass normalization is infeasible.

Each block has at most six independent entries. Its vertices use at most
four original coordinates, so its first-, edge- and diagonal-moment maps
have a bounded number of nonzeros. The total variable, constraint and
coefficient count is \(O(n^2)\) in a sparse encoding. Formula (F5),
fixed-size area/rank tests and moment products use a bounded number of
rational operations per support. Coefficient encoding lengths and bit
construction cost are polynomial in the rational input length. This is a
representation result; it does not assume an exact rational SDP solver or
an efficient rational CP factorization.

**An exact rational support oracle with no conic solve.** Let
\[
 F(u)=b^Tu+\sum_{ij\in E}c_{ij}u_iu_j+\sum_{i\in L}d_i u_i^2,
 \qquad d_i\geq0,                                         \tag{F8}
\]
with rational coefficients. Without hypographs the last sum is omitted.
Maximizing a linear functional on (F1) with nonnegative \(t\)-coefficients
is exactly maximizing (F8) on \(P\). The support lemma preserves its
linear and off-diagonal parts and increases its diagonal part in mean.
Therefore at least one terminal atom has value at least the original one.
The maximum over the simplices in (F6) equals the maximum over \(P\).

On a triangle write
\(u=v_0+s(v_1-v_0)+t(v_2-v_0)\),
\(s,t\geq0,s+t\leq1\). Its objective is
\[
 g(y)=\gamma+\beta^Ty+\tfrac12 y^TBy,\qquad y=(s,t),
 \quad B=B^T\in\mathbb Q^{2\times2}.                       \tag{F9}
\]
For the maximum, evaluate these finitely many feasible points:

- The three vertices.
- On each edge, its stationary point if its one-variable quadratic
  coefficient is nonzero and the point lies in the edge.
- The point \(y=-B^{-1}\beta\), if \(\det B\ne0\) and it
  lies in the triangle.

This list is complete. A boundary maximizer is captured by the edge rule.
An interior maximizer is stationary. If \(B\) is nonsingular it is the
listed point. If \(B\) is singular, choose nonzero \(w\in\ker B\).
At a stationary point \(y_*\),
\[
 g(y_*+rw)=g(y_*)+r\,\nabla g(y_*)^Tw
                              +\tfrac12 r^2 w^TBw=g(y_*).
\]
A line through the interior of the compact triangle reaches its boundary,
so a boundary point attains the same maximum. Thus singular stationary
ridges, constant quadratics and affine objectives need no special interior
candidate. Including a feasible stationary saddle or minimum cannot increase
the computed value past the true maximum because it is an actual feasible
point. The segment and point cases use the corresponding elementary rule.

All candidates, objective values and comparisons are rational. Each simplex
uses a bounded number of operations, with matrices of order at most two.
Only coefficients on its at-most-four-coordinate support are accessed.
Construction plus one support query therefore takes \(O(n^2)\) rational
operations and comparisons. Every expression uses a bounded number of
input rationals and fixed-size determinants; bit lengths stay polynomial.
Keeping the best candidate uses comparisons rather than accumulating a
product of all candidate denominators. This also gives polynomial bit
complexity and a rational maximizing original atom of support at most four.

Equivalently, for any rational direction \((b,c,d\geq0)\) in the
hypograph coordinates, compute \(\eta=\max_P F\). Then
\[
 b^Tx+\sum_{ij\in E}c_{ij}z_{ij}+\sum_{i\in L}d_it_i\leq\eta
                                                               \tag{F10}
\]
is a sharp row-aware cut. All such directions give the complete affine
support description of (F1). To validate a specified rational affine upper
cut, maximize its violation by the same algorithm and check whether the
maximum is nonpositive. The maximizer is an exact counterexample when
invalid. For a finite upper cut on unrestricted hypographs, every
\(t\)-coefficient must be nonnegative; a negative one makes its support
value infinite by sending that coordinate downward. Minimizing (F8) with
arbitrary positive square coefficients is not included in this theorem.

This oracle is useful for cut certification and support bounds. It does
not itself choose a separating direction for a supplied point or compute a
fixed-mean envelope value. Those require optimization over directions or
the explicit lift. No exact point-membership algorithm, one-call separation
claim, or implementation-performance claim follows merely from (F10).

**A negative path example and a precise repair.** Use
\[
 G:0-1-2-3-4,\quad q=(-1,-1,0,1,1),\quad\theta=0,
 \qquad f(u)=u_0u_1+u_3u_4.                                  \tag{F11}
\]
For every feasible atom,
\[
 L=u_0+u_1=R=u_3+u_4=(1-u_2)/2\leq1/2.
\]
The arithmetic-geometric mean inequality gives each of its two products
at most \(1/16\), and their sum at most \(1/8\). The latter bound
is attained at \((1/4,1/4,0,1/4,1/4)\).

An atom supported on at most three coordinates activates at most one of
these two disjoint edges. An atom supported on at most four coordinates
can activate both only on \(S=\{0,1,3,4\}\), whose induced graph is
\(2K_2\). Every other at-most-four support, including every connected
one, therefore satisfies \(f\leq1/16\). This restricted optimum is
attained at \((1/4,1/4,0,1/2,0)\). Convex mixing of such atoms
preserves the bound.

But \(h=\mathbf1/5\) is an actual row-feasible atom with every
coordinate positive and every path product equal to \(1/25\). It has
\[
 f(h)=2/25>1/16,\qquad 2/25-1/16=7/400.                     \tag{F12}
\]
Thus neither three-coordinate supports nor connected four-coordinate bags
generate the joint hull. Discarding all \(2K_2\) supports fails on this
same example. This does not rely on the tested point having a zero mean
coordinate. The full scalar optimum is twice the pruned optimum.

The exact generation above repairs the omission. In this example its
necessity is visible in the explicit law
\[
 h=\tfrac13(0,1/5,3/5,1/5,0)
       +\tfrac23(3/10,1/5,0,1/5,3/10).                     \tag{F13}
\]
Both atoms satisfy the two rows. This law preserves each of the four
path products at \(1/25\), not just their sum. The second atom uses the
missing \(2K_2\) support; the first uses a three-vertex path. Including
all disjoint-edge unions and edge-plus-vertex triples gives the general
repair proved in (F3)–(F7). A truncated atom cover is an **inner** hull.
It must not be presented as a valid outer relaxation. Projecting a genuine
outer hull onto selected local variables and intersecting such projections
is a different operation; its exactness would need its own proof.

**The strong baseline, reconstructed completely.** Center the row so that
\(\theta=0\). The baseline admits a symmetric \(X\) with
\[
 \begin{split}
 &X\succeq0,\ X\geq0\text{ entrywise},\ X\mathbf1=x,\ Xq=0,
       \ \mathbf1^Tx=1,\ q^Tx=0,\ z_{ij}=X_{ij}\ (ij\in E),\\
 &M_G(x,z)=\operatorname{Diag}(x)
       -\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.
 \end{split}                                                \tag{F14}
\]
Shor follows from the congruence
\(\begin{pmatrix}1&x^T\\x&X\end{pmatrix}
 =(\mathbf1^T;I)X(\mathbf1,I)\). Both multiplied row systems
are present, including every unobserved moment entry.

To verify the claimed all-affine-RLT strength, let
\(\ell(u)=\alpha+\beta^Tu\geq0\) on nonempty \(P\).
LP duality gives \(y_0,y_1\) with
\(s=\beta-y_0\mathbf1-y_1q\geq0\) and
\(r=\alpha+y_0\geq0\). Thus
\[
 \ell(u)=s^Tu+r+y_0(\mathbf1^Tu-1)+y_1q^Tu.
\]
Absorb \(r\) into \(r\mathbf1^Tu\), adjusting the conservation
multiple. Modulo the two affine equations, every valid affine nonnegative
function is \(p^Tu\) with \(p=s+r\mathbf1\geq0\).
Every degree-at-most-two affine-row multiple has zero moment evaluation by
the original and multiplied equations. Hence a product of two such valid
factors, with nonnegative representatives \(p,w\), has value
\(p^TXw\geq0\). This covers all affine factor
products, including tight-bound McCormick and diagonal factors, without
assuming a positive feasible point. It does not include higher-degree RLT
or new factors involving other lifted nonlinear variables.

The matrix \(M_G\), together with nonnegative \(x,z\) and conservation,
is the **entire** exact one-row graph hull on a triangle-free graph.
For a complete reconstruction, one-row nonedge splitting leaves edge and
unit-vertex atoms. An edge contributes
\[
 W_e=\begin{pmatrix}d_i^e&z_e\\z_e&d_j^e\end{pmatrix}\geq0,
 \quad W_e\succeq0,
 \qquad\sum_{e\ni i}(d_i^e+z_e)\leq x_i.                  \tag{F15}
\]
These order-two blocks are CP, so normalized factors and leftover unit
masses give the reverse inclusion. Changing their off-diagonal signs and
summing proves \(M_G\succeq0\). Conversely, on each connected
component of positive \(z\)-edges, take a nonnegative minimum-eigenvalue
eigenvector \(p\) of this symmetric Z-matrix. Absolute values cannot
increase its Rayleigh quotient, and connectivity forces each entry of
\(p\) to be strictly positive. With minimum eigenvalue \(\lambda\geq0\),
put \(d_i^{ij}=z_{ij}p_j/p_i\). Then
\(d_i^{ij}d_j^{ij}=z_{ij}^2\), and the eigenvector equation gives
\(\sum_jd_i^{ij}=x_i-\sum_jz_{ij}-\lambda\), proving the
budgets. Zero edges and isolated vertices use no division. Singular
components allow \(\lambda=0\).

The diagonal mean in every resulting edge/vertex law is exactly
\(x_i-\sum_{e\ni i}z_e\). Consequently retaining any or all square
hypographs adds exactly
\[
 t_i\leq x_i-\sum_{e\ni i}z_e.                              \tag{F16}
\]
Necessity follows because the omitted nonneighbor products are nonnegative;
sufficiency follows by constant downward surplus at every atom. In (F14),
\(X_{ii}=x_i-\sum_{j\ne i}X_{ij}\leq x_i-\sum_{e\ni i}z_e\).
Thus choosing \(t_i=X_{ii}\) passes the complete one-row square hull
with the same \(X\). This does not require the separate one-row law to
realize every unobserved entry of \(X\) or to satisfy the quality row
at each atom. Requiring one such common law would already ask for the true
moment hull.

**Exact strictness certificate inherited from the reviewed path result.**
For the five-variable core take
\[
 q=(-4,-2,-1,3,4),\quad E=\{12,23,34,40\},\quad
 a=(8,0,3,0,0),\quad
 f(u)=-3u_1u_2+12u_2u_3-9u_3u_4+16u_4u_0.
\]
The complete row vertices are
\[
 \begin{split}
 v^1&=(3/7,0,0,4/7,0),&v^2&=(1/2,0,0,0,1/2),\\
 v^3&=(0,3/5,0,2/5,0),&v^4&=(0,2/3,0,0,1/3),\\
 v^5&=(0,0,3/4,1/4,0),&v^6&=(0,0,4/5,0,1/5).
 \end{split}
\]
Formula (F5) proves completeness. The polarized slack matrix
\(C_{rs}=(a^Tv^r+a^Tv^s)/2
 -\frac12\sum c_{ij}(v_i^rv_j^s+v_i^sv_j^r)\) is exactly
\[
 C=\begin{pmatrix}
 24/7&23/7&12/7&10/7&15/56&0\\
 23/7&0&29/10&2/3&59/16&12/5\\
 12/7&29/10&0&3/5&0&9/25\\
 10/7&2/3&3/5&0&9/4&2\\
 15/56&59/16&0&9/4&0&27/20\\
 0&12/5&9/25&2&27/20&12/5
 \end{pmatrix}\geq0.                                      \tag{F17}
\]
For \(u=V\lambda\), \(a^Tu-f(u)=\lambda^TC\lambda\geq0\).
This proves the row-aware cut
\[
 12z_{23}+16z_{40}-3z_{12}-9z_{34}\leq8x_0+3x_2.             \tag{F18}
\]
At the fixed mean \(x=\mathbf1/5\), its exact optimum is \(11/5\):
the cut gives the bound, and masses \(2/5,1/3,4/15\) at
\(v^2,v^3,v^5\) attain it with that mean.

The baseline matrix is \(X=N/25000\), where
\[
 N=\begin{pmatrix}
 2416&0&132&12&2440\\
 0&3016&0&1904&80\\
 132&0&3519&1349&0\\
 12&1904&1349&1735&0\\
 2440&80&0&0&2480
 \end{pmatrix}.
\]
Its row sums are 5000 and \(Nq=0\). Its first four leading minors are
\(2416,7286656,25589191680,390272000000\), all positive.
The last column equals the combination of the first four with coefficients
\((1,1/2,1/4,-3/4)\), so symmetry gives a congruence of that positive
definite leading block. Thus \(X\succeq0\) has rank four and is
entrywise nonnegative. The only positive observed edges are disjoint:
\(z_{23}=1349/25000,z_{40}=61/625\). The one-row matrix spectrum is
\(1/5,1/5,1/5,1151/12500,3/625\), strictly positive. Directly in
(F15), use \(d_i^e=d_j^e=z_e\) on those edges. The cut violation is
\(57/6250\). This proves the five-variable comparison, including every
square hypograph by (F16).

For the connected six-variable path \(1-2-3-4-0-5\), append
\(q_5=0\). The uniform point \(h=\mathbf1/6\) is strictly
positive and row feasible, so the two-row domain has dimension four.
Inequality (F18) remains valid: for \(r=1-u_5>0\),
\(y=u_{0:4}/r\) is core feasible and
\(f(u)=r^2f(y)\leq r\,a^Tu\leq a^Tu\), using \(a\geq0\).
For \(r=0\), both sides vanish. Set
\[
 X'=(999/1000)\operatorname{diag}(X,0)+(1/1000)hh^T.
                                                               \tag{F19}
\]
Both PSD nonnegative summands satisfy the two moment row systems.
Its mean is \(x'_i=5999/30000\) for \(i<5\), and
\(x'_5=1/6000\); every entry of \(X'\) is at least \(1/36000\).
The core's extended one-row matrix is PSD. At \(h\), \(36M\) has
diagonal \(6-\deg(i)\), off-diagonal \(-1\) on the path and strict
diagonal dominance margin at least two. Thus the mixed one-row matrix is
positive definite. The kernels of the two PSD summands intersect exactly
in \(\operatorname{span}\{(q,0)\}\), so \(X'\) has rank five.
The residual at \(h\) is \(-25/18\), hence the strict mixed violation is
\[
 (999/1000)(57/6250)-(1/1000)(25/18)
                     =217181/28125000>0.                    \tag{F20}
\]
The true maximum of this residual is zero, attained at the zero-extended
\(v^2\). The new complete forest oracle independently returns that exact
maximum, without using (F17). Thus (F6) and (F10) beat the strong baseline
(F14) on a connected path beyond affine dimension three. The example is
still deliberately embedded from the smaller core; it is not an irreducible
dimension-four moment-theory claim.

For \(n\leq4\), full original-coordinate RLT/Shor is already exact:
write a DNN matrix as \(X=\sum r_kr_k^T\) by the old order-four
identity. Then \(q^TXq=\sum(q^Tr_k)^2=0\) forces every factor
to be quality-orthogonal; normalize as in (F7). This explains why a smaller
original-coordinate baseline obstruction is unavailable. It does not
prevent essential four-coordinate atoms in the forest construction.

**The classical vertex-pair LP remains distinct.** For an arbitrary vertex
list \(P=\operatorname{conv}\{v^1,\ldots,v^N\}\), its pair
generators are
\[
 m^{rs}=(v^r+v^s)/2,\qquad
 b_{ij}^{rs}=(v_i^rv_j^s+v_i^sv_j^r)/2.
\]
Their convex hull is an outer relaxation: expansion of \(u=V\lambda\)
uses masses \(\lambda_r^2\) and \(2\lambda_r\lambda_s\).
It is the normalized entrywise nonnegative barycentric-matrix relaxation,
obtained by dropping CP, with no PSD requirement. Here
\(N=k+lh=O(n^2)\), so its standard sparse lift has \(O(n^4)\)
pair weights with rational coefficients of polynomial length. Matrix (F17)
certifies (F18) on every pair generator, so the old LP already removes the
particular witness (F19). This LP is not being renamed as the forest result.

Its nonexactness is elementary even on a nondegenerate two-row path: take
\(P_4\) with \(q=(-1,-1,1,1)\). Pair the row vertices
\(v=(1/2,0,1/2,0)\), \(w=(0,1/2,0,1/2)\). Their LP generator
has mean \(\mathbf1/4\) and \(z_{01}=z_{23}=1/8\). But the row
fixes each two-coordinate group sum at \(1/2\), so every true law has
each of those products at most \(1/16\). The PSD baseline already repairs
this small example. It proves no gap for the intersection of that baseline
with the pair LP. The new exact lift is contained in both relaxations;
strictness over their intersection is left open.

**Boundary and representation checks.**

- Feasibility is \(\min q_i\leq\theta\leq\max q_i\). Outside
  this interval return the empty hull and support value \(-\infty\).
  At an endpoint, variables away from that level are forced to zero.
  Repeated and constant qualities are handled by unit vertices, the
  equal-quality nonedge filter and smaller-dimensional slices. The
  singleton, edgeless and disconnected forest cases need no exception
  beyond these rules.
- Zero-mass blocks are harmless: entrywise nonnegativity and zero total
  entry sum force the block to vanish. Zero coordinates and zero edge
  moments need no positive-definiteness assumption. Quadrilateral
  triangulation never divides by a zero area, and the oracle's singular
  Hessian rule covers all stationary continua.
- Rational row coefficients of large magnitude or almost equal value
  can worsen numerical conditioning, but not exact bit validity. The
  checker includes an 80-bit rational scaling and a 100-bit shift of the
  quality row. These preserve the exact maximum of (F18)'s residual.
- Arbitrary extra caps do not inherit exactness. For example six caps
  \(u_i\leq1/6\) force a six-coordinate atom; the support reduction
  cannot delete a coordinate while preserving those caps. Intersecting
  (F6) with additional constraints remains a valid relaxation of the
  constrained model, but need not give its hull or exact optimum.
- Exact squares and arbitrary signed diagonal objectives are excluded.
  Preserving both means and their exact squares forces zero variances;
  the nontrivial support reduction raises squares. Concave quadratic
  epigraphs are included by the affine substitution
  \(t_i=(\alpha_i+\beta_i x_i-\tau_i)/\gamma_i\) for
  \(\gamma_i>0\). Affine costs need no diagonal coordinate.
- A third independent row, a graph outside the forest class, or integrality
  does not inherit the quadratic support count and oracle. The old
  triangle-free lift still applies to graphs within its scope.
  A positive weighted conservation
  equation can be normalized before applying the theorem, as in the old
  note; zero or negative total mass must be handled before division.
  No application to arbitrary two-row bounded boxes is asserted.

**Local prior comparison and contribution boundary.** The following are
actual repository primary sources. PDF pages mean the locally stored
version's pages, not a different journal pagination. Frozen PDF extracts
are in `source-text/`.

- [Anstreicher–Burer original PDF](../../../literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf),
  Section 2, Proposition 1, page 3; Proposition 2 and Theorem 3, page 4;
  Corollary 4, page 5; **Theorem 7, page 9**. These already give normalized
  CP moments, low-order DNN equality and the simplex/triangulated-polytope
  lift through dimension three. The local document is dated February 6,
  2007, in the repository package for the 2010 publication. Its
  [full text](../../../literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md)
  has the matching page and theorem markers. The new lift uses this
  established mechanism. The original forest domain can have arbitrarily
  large affine dimension; the new input is the quadratic-size list of
  low-dimensional slices, not a new low-dimensional moment theorem.
- [Locatelli original PDF](../../../literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf),
  Section 2, Observation 2, page 3, and Section 3, equation (3), page 4,
  already give scalar simplex clique-face optimization and envelope
  formulation. The local PDF is the May 26, 2014 report identified in
  the package for the 2015 paper. An arbitrary support objective already
  yields a joint-hull consequence; the word “joint” is no priority
  distinction. These inspected statements do not preserve an arbitrary
  second row.
- [Motzkin–Straus original PDF](../../../literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf),
  Theorem 1 and its proof, local pages 1–2, journal pages 533–534,
  contain the classical nonedge shift and clique edge-sum bound. The
  forest construction uses the existing two-row extension of this
  principle, not a new endpoint-shifting result.
- [Burer original PDF](../../../literature/papers/burer2009-on-the-copositive-representation-of/original.pdf),
  Section 2, Proposition 2.1, local pages 4–5, and Corollary 2.5, page 6,
  gives the old bounded nonnegative-equality CP moment framework. The
  original hard cone is not made tractable on a forest merely by
  inserting the row equation at the mean.
- [Safi et al. original PDF](../../../literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf),
  Section 2, Lemma 1, local page 3/journal page 647, states the established
  entrywise vertex-pair copositivity certificate and attributes the
  simplicial approach to earlier work. This is the relevant attribution
  for (F17), not a source of a new LP relaxation. Unlike that sufficient
  pair test, (F9) checks the exact quadratic minimum or maximum on each
  triangle, including its interior.
- [Del Pia–Khajavirad original PDF](../../../literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf),
  Introduction, local pages 1–3, and **Theorem 1, page 4**, already gives
  \(O(n^2)\) arithmetic-operation forest quadratic optimization on a
  **box**, with arbitrary diagonal coefficients. Its leaf-to-root value
  function argument and domain differ from the nonnegative two-equation
  slice here. The introduction also explicitly notes fixed-dimensional
  face enumeration as established. I claim neither a first quadratic-time
  forest-QP algorithm nor novelty of the stationary-point calculation.
  Adding the two equations to that box theorem is not justified by its
  inspected statement. Conversely the present restricted diagonal signs
  do not subsume its box result.
- [Prior separable row hull](../../../results/row-hull-separable-concave.md),
  Proposition 1 and Corollary 1', beginning at lines 134 and 148, uses
  compatible vertex mixing for concave epigraphs; Proposition 6, line
  449, shows failure of intersections of individual row hulls. Coupled
  exact products generally cannot be preserved just by replacing an
  atom by row vertices. The essential four-coordinate nonvertex atom in
  (F11) illustrates that distinction.
- [Prior common-factor linking result](../../../results/common-factor-fixed-linking-optimization.md),
  Theorem 1, lines 9–21, and signed/zero Corollary 1b, line 27, already
  gives polynomial support optimization for a common-factor star with
  a fixed number of linking inequalities. The present claim should not
  be promoted as new star tractability. Its forest scope, quadratic
  arithmetic count, rational optimizer and explicit uniform lift are
  the concrete refinements supplied here.

The original [row-coupling note](../row-coupling/note.md), Lemma 1 and
its no-induced-C5 special case, already implies small order-three blocks
on forests with a generic \(O(n^4)\) support enumeration. The current
refinement counts only edge-plus-vertex triples and disjoint-edge unions,
giving \(O(n^2)\), and supplies the exact scalar oracle and pruning
obstruction. These are elementary but useful algorithmic consequences of
that earlier result. The strengthened [path comparison](../row-coupling-strength-r2/note.md)
and both whole-claim reviews,
[first](../../reviews/row-strength-first-r1/review.md) and
[second](../../reviews/row-strength-second-r1/review.md), establish the
strict baseline used here, while explicitly crediting the old pair LP.
The two original reviews accepted the support theorem and correctly
identified the old C5 witness's weaker comparison. I found no conflicting
mathematical objection in those reports.

One practical statement needs a precise correction. The original
[prior review, line 137](../../reviews/two-rows-prior-r1/review.md)
calls selection of a handful of supports a relaxation. If this means
deleting disjunct blocks from the normalized union lift, the resulting
set is an inner hull, as (F11) proves. Selecting valid local outer-hull
constraints can give a relaxation, but it is a different construction.
The main theorem and the accepted strict comparison are unaffected.

External priority cannot be cleared within this task. Locatelli's local
introduction, page 1, cites the general convex-face SDP method in reference
[16], identified on page 31 as the 2013 ORL paper on quadratic envelopes
over polytopes; reference [20] points to Scozzari–Tardella. Their full
theorems have not been established by this repository-only audit. Such
general scalar support results could subsume the mechanism. No absent
search match, finite certificate or favorable review establishes novelty.

**Targeted checks actually run.** From the repository root, the mathematical
command was

```sh
python3 research-20261026-joint-convexification/directions/two-row-path-followup/check.py
```

It passed initially, then passed again after adding the explicit law,
single-coordinate cases, large rational-row transformation, fixed-mean
attaining law and full input-integrity checks. The final exact record is
[check-output.json](check-output.json). It contains:

- All 3,271 labeled forests of orders one through six: independent
  subset enumeration agrees with the edge-generated supports and exact
  count (F3). The path formula also agrees at every checked order.
- Eleven named oracle checks, covering the nonsingular two-dimensional
  interior maximum \(1/8\), singular stationary ridge \(1/16\),
  redundant and repeated qualities, threshold endpoints, empty domains,
  feasible/infeasible singletons, linear objectives and all positive
  square coefficients. It verifies the full and pruned optima in (F11),
  the positive atom gap and every coordinate/product in (F13).
- Both old baseline witnesses, every principal minor of each moment,
  Shor and one-row spectral matrix (378 minors total), both multiplied
  rows, all 25 and 36 ordered coordinate-bound pairs, all square
  hypograph bounds, the full vertex-pair certificates, fixed-mean
  attaining law and both exact strict violations.
- The full forest oracle's exact maximum zero for (F18)'s residual on
  the six-variable domain, with a rational attaining atom. An 80-bit
  rational scale and 100-bit shift of its quality row give the same
  result.
- Equality of all 25 live input hashes with their frozen copies and
  manifests, and equality of the sealed independent reconstruction hash.

The checker is a research certificate prototype with dense small-instance
vectors and exhaustive finite diagnostics. Its runtime is not evidence for
the sparse \(O(n^2)\) algorithmic count; that count follows from (F3),
constant-dimensional sparse maps and (F9). Finite tests do not establish
the general support reduction, exactness, bit bound or novelty. Those
mathematical assertions depend on the proofs above and the cited old
CP/DNN identity.

The seven actual PDF checks used `pdftotext -f ... -l ... -layout` on the
frozen primary PDFs, with pages and outputs as follows: Anstreicher–Burer
3–5 to `source-text/anstreicher-pages3-5.txt` and 9 to
`source-text/anstreicher-page9.txt`; Locatelli 3–4 to
`source-text/locatelli-pages3-4.txt`; Del Pia–Khajavirad 4 to
`source-text/pia-page4.txt`; Burer 4–6 to `source-text/burer-pages4-6.txt`;
Safi et al. 2–3 to `source-text/safi-pages2-3.txt`; Motzkin–Straus 1–2 to
`source-text/motzkin-pages1-2.txt`. All seven commands exited zero.
Read-only inspection used `cat AGENTS.md`, scoped `rg --files`, `rg -n`
and `sed -n` on the named direction, review and primary-source files.
The initial `rg --files` also named this not-yet-created output directory
and returned exit 2; the directory was then created here. Some combined
source displays were truncated and followed by focused reads. No failed
mathematical assertion occurred. Python heredocs froze and hashed inputs.

The final artifact command is

```sh
python3 research-20261026-joint-convexification/directions/two-row-path-followup/final_check.py
```

Its result is [final-check-output.json](final-check-output.json), recording
input integrity, report links and delimiters, the exact checker results and
the output seal. No project-wide verification, CI status/log inspection,
external browsing, downloads, installs, other-project access, commits,
solver integration or child agents were used. Every output is inside the
assigned directory.

**Practical limits and final recommendation.** This is a concrete candidate
for inexpensive row-block bounds and exact cut certification on allocation
forests: quadratic construction, order-three blocks, arbitrary second-row
qualities, and exact rational support queries. It proves strength beyond
the complete one-row hull plus all affine two-row RLT/Shor, with explicit
certificates. The cost still grows quadratically; thousands of variables
can make full materialization expensive. No benchmark, application-frequency
claim, cut-selection rule or advantage per unit of solver time is established.

No mathematical blocker was found in the input results or the arguments
presented here. The corrections to tempting shortcuts are substantive:
retain disconnected \(2K_2\) supports, preserve exact products through
the common-law proof, handle singular quadratics by their boundary
maximizers, and keep the pair LP and fixed-mean/point-separation questions
distinct. Do not claim necessity of this lift, exactness after extra caps,
or strictness over the baseline intersected with the pair LP.

Send this complete frozen version to **two other independent reviewers**
before promoting any new claim. They should each review the entire support
count, lift, rational oracle, degeneracies, obstruction, strong-baseline
comparison and prior-work boundary. The existing input reviews do not cover
these new results. Retain external priority as unresolved.
