**Row coupling beyond full RLT/Shor and the exact one-row hull**

Research follow-up, 2026-10-26. This report uses only repository sources.
All new files are in `directions/row-coupling-strength-r2/` under the active
research workspace. Existing notes, reviews, literature, and solver code
were read only. No subagents, network access, downloads, installations,
commits, project-wide checks, or CI inspection were used.

**Main result, proved below.** The stronger baseline left open in round one
is **not exact**, even when the observed product graph is a path. There is
an exact rational counterexample on a connected six-vertex path, on a
two-row domain of affine dimension four. Every coordinate and every
retained product of this witness is strictly positive. It passes:

- Shor and complete entrywise nonnegativity of the moment matrix;
- both original rows and both multiplied row systems;
- products of every pair of valid affine inequalities for the same
  original two-row polytope, including tight-bound McCormick;
- the **entire exact one-row sparse graph hull**, with the original second
  row still enforced by the preceding moment constraints;
- optionally, the exact one-row hull with **all** square hypographs,
  using the same moment diagonal to dominate their coordinates.

The row-dependent valid inequality that separates it is
\[
 \boxed{12z_{23}+16z_{40}-3z_{12}-9z_{34}\leq8x_0+3x_2.}       \tag{1}
\]
Its exact violation at the six-variable witness is
\(217181/28125000>0\). A five-variable rational core has violation
\(57/6250\), and a fixed-mean version has a proved exact optimum.

This resolves the specific stronger-baseline question. It does not prove
that the full support-enumeration SDP is necessary or fastest. In fact,
(1) has a cheap vertex-pair validity certificate. An elementary LP outer
relaxation in row-vertex coordinates already supplies this cut. That LP
construction is an established type of reformulation, not a novelty
claim. The contribution established here is the explicit strict
comparison, its exact certificate, and its relevance to the prior
two-row theorem. Independent review of this new report is still needed.

**What was read first.** The complete
[prior novelty/practical review](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/two-rows-prior-r1/review.md:1),
the original
[row-coupling note](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/row-coupling/note.md:1),
its numerical probe and recorded comparisons, and the
[mathematical review](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/two-rows-math-r1/review.md:1)
were read before the new experiments. The practical review's
[open comparison](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/two-rows-prior-r1/review.md:129)
is exactly the one addressed here. Its warning about five-variable
dimension-three examples remains applicable to the core example, and
motivates the six-variable extension.

**Precise baseline.** Shift the quality coefficients by the right-hand
side, so the two-row domain is
\[
 P(q)=\{u\in\mathbb R_+^n:\mathbf1^Tu=1,\ q^Tu=0\}.
\]
For a triangle-free graph \(G=(V,E)\), let
\[
 H_G(q)=\operatorname{conv}\{(u,(u_iu_j)_{ij\in E}):u\in P(q)\}.
\]
The baseline \(B_G(q)\) consists of projections \((x,z)\) admitting a
symmetric matrix \(X\) with
\[
 \begin{split}
 &X\succeq0,\quad X\geq0\text{ entrywise},\quad
   X\mathbf1=x,\quad\mathbf1^Tx=1,\quad Xq=0,\quad q^Tx=0,\\
 &z_{ij}=X_{ij}\quad(ij\in E),\\
 &M_G(x,z):=\operatorname{Diag}(x)
       -\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.
 \end{split}                                                   \tag{2}
\]
The Shor matrix is automatically PSD, since
\[
 \begin{pmatrix}1&x^T\\x&X\end{pmatrix}
 =\begin{pmatrix}\mathbf1^T\\I\end{pmatrix}
 X\begin{pmatrix}\mathbf1&I\end{pmatrix}.                         \tag{3}
\]
The two row systems are \(X\mathbf1=x\) and \(Xq=0\), not just
their first-moment counterparts. For triangle-free graphs,
\(M_G\succeq0,z\geq0,x\geq0,\mathbf1^Tx=1\) describes the
exact one-row graph hull. The source formula and its SOCP equivalent are
in the original note,
[lines 420--463](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/row-coupling/note.md:420).
This entire hull is imposed in (2).

To check that this is a full affine degree-two RLT baseline, let
\(\ell\) be any affine function nonnegative on the nonempty polytope
\(P(q)\). The affine Farkas lemma gives a representation, on the
affine space of the two equations, of \(\ell(u)\) as \(p^Tu\)
with \(p\geq0\). A nonnegative constant in the usual representation
can be absorbed using \(\mathbf1^Tu=1\). If two such functions have
representatives \(p^Tu,r^Tu\), their product has moment value
\(p^TXr\geq0\). Replacing the affine functions by their representatives
does not change the value: every affine-row multiple of degree at most
two has zero moment value by the two row systems and their first moments.
Thus (2) satisfies all products of valid affine inequalities, including
all coordinate-bound RLT constraints. Adding all such products to the
baseline would leave the witnesses below feasible.

If square hypographs are retained on \(L\subseteq V\), define the
baseline by also imposing
\[
 t_i\leq X_{ii},\qquad
 t_i\leq x_i-\sum_{e\ni i}z_e\quad(i\in L).                    \tag{4}
\]
The second inequalities are exactly the extra inequalities for the
one-row graph hull with square hypographs, by the original
[formula (SQ)](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/row-coupling/note.md:434).
They are already implied by the first inequalities and
\(X\mathbf1=x,X\geq0\). Our witnesses use \(L=V\) and
\(t_i=X_{ii}\). The strict comparison therefore works both without
squares and with every square hypograph. Exact-square hulls are not
claimed.

**A sufficient validity certificate from row vertices.** Suppose
\(P=\operatorname{conv}\{v^1,\ldots,v^N\}\), all vertices satisfy
\(\mathbf1^Tv^r=1\), and let
\(f(u)=\sum_{ij\in E}c_{ij}u_iu_j\). For a proposed linear upper
bound \(a^Tu\), form
\[
 C_{rs}=\frac{a^Tv^r+a^Tv^s}{2}
 -\frac12\sum_{ij\in E}c_{ij}(v_i^rv_j^s+v_i^sv_j^r).           \tag{5}
\]
If every entry of \(C\) is nonnegative, then
\(f(u)\leq a^Tu\) for every \(u\in P\).

**Proof.** Write \(u=\sum_r\lambda_rv^r\), with
\(\lambda\geq0,\mathbf1^T\lambda=1\). Direct expansion gives
\[
 a^Tu-f(u)=\sum_{r,s}\lambda_r\lambda_sC_{rs}\geq0.
\]
This is a pointwise quadratic identity, so the corresponding affine
inequality in \((x,z)\) holds on the ordinary convex hull. No closure
or numerical tolerance is involved. \(\square\)

The test is sufficient, and is not asserted necessary. It is the simple
entrywise-nonnegative inner approximation to copositivity after the
established vertex-coordinate reformulation. Its relevance is that
original-coordinate affine RLT does not necessarily imply it.

**Five-variable path: the valid inequality.** Use the vertex labels
\(0,1,2,3,4\), with
\[
 q=(-4,-2,-1,3,4),\qquad
 E_5=\{12,23,34,40\}.
\]
This graph is the path \(1-2-3-4-0\). Its row polytope has the six
vertices, in the following fixed order:
\[
 \begin{array}{ll}
 v^1=(3/7,0,0,4/7,0),&v^2=(1/2,0,0,0,1/2),\\
 v^3=(0,3/5,0,2/5,0),&v^4=(0,2/3,0,0,1/3),\\
 v^5=(0,0,3/4,1/4,0),&v^6=(0,0,4/5,0,1/5).
 \end{array}                                                    \tag{6}
\]
For completeness, these are all the vertices. At a vertex, the positive
support indexes linearly independent columns of
\((\mathbf1^T;q^T)\), since any supported kernel vector would give a
feasible segment through it. Its support thus has at most two entries.
No quality coefficient is zero, and a feasible two-entry support must
straddle zero. There are exactly the six pairs displayed in (6).

For (1), take
\(a=(8,0,3,0,0)\) and
\((c_{12},c_{23},c_{34},c_{40})=(-3,12,-9,16)\).
The matrix (5) is exactly
\[
 C=\begin{pmatrix}
 24/7&23/7&12/7&10/7&15/56&0\\
 23/7&0&29/10&2/3&59/16&12/5\\
 12/7&29/10&0&3/5&0&9/25\\
 10/7&2/3&3/5&0&9/4&2\\
 15/56&59/16&0&9/4&0&27/20\\
 0&12/5&9/25&2&27/20&12/5
 \end{pmatrix}\geq0\quad\text{entrywise}.                     \tag{7}
\]
The preceding certificate proves (1) on \(H_{G_5}(q)\).

At the fixed mean \(x=\mathbf1/5\), the exact maximum of
\(12z_{23}+16z_{40}-3z_{12}-9z_{34}\) is \(11/5\).
Inequality (1) gives the upper bound. It is attained by the feasible law
putting weights \(2/5,1/3,4/15\) on \(v^2,v^3,v^5\), respectively.
These weights sum to one, give mean \(\mathbf1/5\), and yield
\(z_{40}=1/10,z_{23}=1/20,z_{12}=z_{34}=0\).

The inequality really uses the quality row. For the actual one-row graph
point \(u=(0,0,1/2,1/2,0)\), its left side is \(3\) and its right
side is \(3/2\). This point has \(q^Tu=1\), so it is outside the
two-row domain. Thus (1) is not a one-row valid inequality in disguise.

**Five-variable path: an exact stronger-baseline witness.** Set
\[
 N=\begin{pmatrix}
 2416&0&132&12&2440\\
 0&3016&0&1904&80\\
 132&0&3519&1349&0\\
 12&1904&1349&1735&0\\
 2440&80&0&0&2480
 \end{pmatrix},\qquad X=N/25000,\qquad x=\mathbf1/5.             \tag{8}
\]
Every row sum of \(N\) is 5000, and \(Nq=0\). Its entries are
nonnegative. Its leading principal minors of orders one through four are
\[
 2416,\quad7286656,\quad25589191680,\quad390272000000,             \tag{9}
\]
all positive. Hence its leading four-by-four block is positive definite.
Since \(q_4=4\neq0\) and \(Nq=0\), the last column is the linear
combination of the first four columns with coefficients
\((1,1/2,1/4,-3/4)\). By symmetry the same relation holds for the
last row. Consequently \(N\) is a congruence of that leading block
and is PSD of rank four. This proves the Shor/RLT part of (2) exactly.

The retained products are
\[
 z_{12}=z_{34}=0,\qquad z_{23}=1349/25000,\qquad z_{40}=61/625.
\]
Only the two disjoint edges \(23\) and \(40\) are positive. The
eigenvalues of the one-row spectral matrix are
\[
 \underbrace{1/5,1/5,1/5}_{\text{three entries}},\qquad
 1151/12500,\qquad3/625,
\]
so \(M_{G_5}\) is positive definite. Equivalently, in the exact
one-row SOCP allocate \(d_i^e=d_j^e=z_e\) on each positive edge and
zero on every other edge. Each endpoint then uses budget \(2z_e\leq1/5\),
and the rotated-cone inequalities hold with equality. This is a direct
feasibility certificate for the entire exact one-row hull.

The value of the left side of (1) is \(13807/6250\), whereas its right
side is \(11/5\). The strict violation is
\[
 13807/6250-11/5=57/6250>0.                                    \tag{10}
\]
This proves \(H_{G_5}(q)\subsetneq B_{G_5}(q)\). Unlike the round-one
five-cycle witness, this point satisfies every one-row spectral cut,
with strict slack in the spectral matrix. Its edge sum is only
\(3789/25000<1/4\), so the old Motzkin--Straus cut has ample slack.

The tight coordinate upper bounds are
\((1/2,2/3,4/5,4/7,1/2)\). All 25 ordered-pair McCormick checks,
including the diagonal pairs, pass exactly. The general Farkas argument
above proves the stronger statement about all valid affine RLT factors.

**A connected six-variable counterexample on a dimension-four domain.**
Append one coordinate, with
\[
 q'=(-4,-2,-1,3,4,0),\qquad
 E_6=E_5\cup\{05\}.
\]
The graph is the connected path \(1-2-3-4-0-5\). The two equations
are independent, and \(\mathbf1/6\) is a strictly positive feasible
point, so the domain has affine dimension \(6-2=4\).

Inequality (1), with coefficient zero on the new edge and coordinate,
is still valid. To prove this directly, for a feasible \(u\) let
\(r=\sum_{i=0}^4u_i=1-u_5\). If \(r=0\), both sides vanish.
Otherwise \(y=(u_0,\ldots,u_4)/r\) belongs to the original
five-variable row polytope because \(q'_5=0\). Writing \(f\) for
the quadratic left side of (1), homogeneity and its five-variable
validity give
\[
 f(u_0,\ldots,u_4)=r^2f(y)
 \leq r^2a^Ty=r\,a^T(u_0,\ldots,u_4)
 \leq a^T(u_0,\ldots,u_4).
\]
The last step uses \(a\geq0,u\geq0,0<r\leq1\). This proves validity
on the full six-variable graph hull, without restricting its atoms to
five-coordinate faces.

For an exact baseline witness, define
\[
 \varepsilon=1/1000,\quad h=\mathbf1/6,\qquad
 X'=(1-\varepsilon)\begin{pmatrix}X&0\\0&0\end{pmatrix}
                              +\varepsilon hh^T,\qquad
 x'=X'\mathbf1.                                               \tag{11}
\]
Both summands satisfy the two row moment systems. Both are PSD and
entrywise nonnegative; \(h\) is an actual feasible row point. The
zero-extended five-variable one-row moment point and the graph point
at \(h\) each satisfy the exact one-row hull, so their mixture does too.
More explicitly, the new spectral matrix is the same convex combination
of the old zero-extended spectral matrix and \(M_{G_6}(h,h_ih_j)\).
The latter is positive definite: multiplied by 36, it has diagonal
\(6-\deg(i)\), off-diagonal \(-1\) on the path, and strict diagonal
dominance margin \(6-2\deg(i)\geq2\). Hence the mixed spectral matrix
is positive definite.

In this example
\[
 x'_i=5999/30000\ (0\leq i\leq4),\qquad x'_5=1/6000.
\]
Every entry of \(X'\) is at least \(1/36000\), and every retained
product, including the new edge \(05\), is strictly positive. The kernel
of \(X'\) is exactly \(\operatorname{span}\{q'\}\): this follows
by intersecting the kernels of the two PSD summands in (11). Thus this
moment point has maximum possible rank five under its quality row.
It avoids reliance on zero moment entries or a dimension-three domain.

At the true atom \(h\), the left side minus right side of (1) is
\(4/9-11/6=-25/18\). Combining this with (10), the exact mixed
violation is
\[
 (999/1000)(57/6250)-(1/1000)(25/18)
     =\boxed{217181/28125000}>0.                              \tag{12}
\]
All original rows and multiplied rows are still present. This proves
\(H_{G_6}(q')\subsetneq B_{G_6}(q')\) on a connected triangle-free
graph beyond the prior dimension-three theorem. For the objective equal
to left side minus right side of (1), the true maximum is exactly zero:
validity gives the upper bound, and the zero-extended vertex \(v^2\)
attains it. The baseline value is at least (12). No numerical optimum is
being asserted for the baseline.

Taking \(t_i=X'_{ii}\) for all six coordinates also passes (4), because
\(X'_{ii}=x'_i-\sum_{j\ne i}X'_{ij}\leq x'_i-\sum_{e\ni i}z_e\).
Since (1) does not involve \(t\), it separates the exact two-row hull
with these square hypographs as well.

**Why five coordinates are the first possible moment obstruction.**
For \(n\leq4\), \(X\succeq0,X\geq0\) implies complete positivity.
Write \(X=\sum_kr^k(r^k)^T\), with \(r^k\geq0\). From
\(q^TXq=0\) it follows that \(q^Tr^k=0\) for every summand. Normalize
each nonzero summand to \(u^k=r^k/(\mathbf1^Tr^k)\), with mass
\((\mathbf1^Tr^k)^2\). These are row-feasible atoms; their masses sum
to one, and they realize all first and second moments. Thus full
RLT/Shor alone is exact in at most four original coordinates, regardless
of which product entries are observed. The one-row hull adds no needed
strength there. This is an established consequence of the order-four
CP/DNN identity, not a new theorem. It explains why a smaller example
could not have resolved the present comparison.

**A cheaper additional relaxation exposed by this example.** For the
vertices of any bounded \(P\), define the unordered vertex-pair points
\[
 m^{rs}=(v^r+v^s)/2,\qquad
 b_{ij}^{rs}=(v_i^rv_j^s+v_i^sv_j^r)/2,
 \quad1\leq r\leq s\leq N.
\]
Then
\[
 H_G(P)\subseteq R_V:=
 \operatorname{conv}\{(m^{rs},(b_{ij}^{rs})_{ij\in E}):r\leq s\}. \tag{13}
\]
Indeed, for \(u=\sum_r\lambda_rv^r\), use pair weights
\(\lambda_r^2\) on \(rr\) and \(2\lambda_r\lambda_s\) on
\(rs\), \(r<s\). Expanding verifies both means and every product.
The weights are nonnegative and sum to one. Formula (5) is exactly the
test that an affine inequality holds on every generator of (13).

For the two-row nonnegative polytope, there are at most
\(n+\lfloor n^2/4\rfloor=O(n^2)\) row vertices, each supported on
at most two coordinates. Therefore (13) has an LP lift with \(O(n^4)\)
pair weights, and only a constant number of nonzero coefficients per
pair in the first-moment/product projection. Rational row data give
rational coefficients of polynomial encoding length. A specified
candidate inequality can be certified by \(O(n^4)\) fixed-size pair
evaluations. For a fixed product objective, a linear program in \(a\)
can search for the best certificate (5) at a supplied mean. No such LP
search or solver feature was implemented here.

This is the nonnegative-matrix relaxation in vertex barycentric
coordinates. It is valid for general graphs, and is not asserted exact.
Some pair generators are not realizable quadratic moment points. It
should be intersected with other valid relaxations when used for bounds.
In this example it contributes strength absent from (2): inequality (1)
holds on every generator of (13), but is violated by the exact rational
baseline points. Thus an LP addition can already address this particular
gap, without the full exact bounded-block SDP. This is a concrete cheaper
option for small local row blocks, rather than evidence that complete
enumeration of the exact formulation is always affordable.

**Prior-work and novelty limits.** The one-row geometry is established:
Locatelli's
[Observation 2](/home/sgusev/repo/minlp-notes/literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/fulltext.md:71)
gives clique-face optimization, and the original note explicitly derives
the exact joint one-row SOCP/spectral formula from that geometry. The
present witness passes that complete formula. Anstreicher--Burer's
[Proposition 1 and low-order CP/DNN discussion](/home/sgusev/repo/minlp-notes/literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md:33)
provide the classical moment framework, and
[Theorem 7](/home/sgusev/repo/minlp-notes/literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md:173)
already covers every quadratic moment hull on a polytope of dimension
at most three. The repository's
[representation proof](/home/sgusev/repo/minlp-notes/paper-box-quadratic-hulls/sections/06-representability.tex:67)
states that consequence explicitly. The five-variable core is within
that old result. The six-variable domain has dimension four, but its
separator was deliberately obtained from the five-variable core and a
homogeneity extension. This report does not disguise that origin as a
new general dimension-four representability theorem.

Vertex-coordinate CP reformulation and its nonnegative-matrix outer
approximation are elementary established constructions. The finite local
search did not locate this exact row-aware path certificate or the
strong-baseline counterexample. That absence establishes neither their
external novelty nor novelty of a general LP relaxation. The unresolved
Locatelli 2013/general convex-face priority lead in the
[prior review](/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/reviews/two-rows-prior-r1/review.md:95)
remains unresolved. No external search was permitted or performed.

The practical conclusion is narrower and proved: retaining the second
row only through full degree-two original-coordinate RLT/Shor, even
together with the exact one-row hull, can miss a row-dependent valid
inequality on a tree. The prior exact two-row hull has a strict strength
advantage over that baseline. This particular advantage can already be
obtained by the cheaper vertex-pair LP. Which row structures make that
LP or its intersection with (2) exact, and how to choose useful local
blocks without full enumeration, remain open. No equality conjecture is
being made from the unsuccessful initial probes.

**Targeted commands and actual results.** All commands were run from the
repository root. The only numerical research runs were:

```sh
OPENBLAS_NUM_THREADS=1 python3 research-20261026-joint-convexification/directions/row-coupling-strength-r2/search.py
OPENBLAS_NUM_THREADS=1 python3 research-20261026-joint-convexification/directions/row-coupling-strength-r2/fixed_mean.py
```

The first run compared 12 informed/support objectives for each of seven
small graph/row configurations: a five-cycle, six-cycle, seven-cycle,
three-edge matching, complete bipartite graph, five-cycle with a pendant,
and five-cycle with a twin. These 84 comparisons found no meaningful
gap; the maximum recorded differences are below \(2.4\times10^{-8}\).
They motivated imposing a fixed interior mean to probe common-law
compatibility. The second run stopped after its third five-cycle
comparison, at \(q=(-4,-2,-1,3,4),x=\mathbf1/5\), when it found
a gap about \(0.0046075\) for edge coefficients
\((-5,-5,3,-5,4)\). Both statuses for that comparison were `optimal`.
The first run emitted an accuracy warning on a numerical baseline solve.
These are small diagnostic searches, not a solver-performance benchmark
or proof of an optimum. Their complete retained records are
`search-output.json` and `fixed-mean-output.json`. The square-hypograph
branch in `fixed_mean.py` was never reached; the square-hypograph result
above is proved and checked exactly instead.

Read-only Python/SymPy calculations then parameterized the moment row
equations and zero entries near that numerical point. Rational choices
gave (8). One preliminary exploratory heredoc failed by applying `.subs`
to a Python integer; wrapping constants with `sympify` corrected it.
That failed calculation changed no files. Separate exact calculations
removed the unnecessary observed edge \(01\), reduced the penalty
coefficients, and produced the vertex matrix (7). Those exploratory
calculations are superseded by the self-contained checker below.

The proof certificate was independently encoded using only standard
library exact rational arithmetic. The actual final mathematical command
was:

```sh
python3 research-20261026-joint-convexification/directions/row-coupling-strength-r2/check.py
```

Result: every assertion passed. The adjacent `check-output.json` records:

- all 31 principal minors of \(X\) and all 31 of \(M_{G_5}\), with
  the latter strictly positive;
- all 63 principal minors of \(X'\) and all 63 of \(M_{G_6}\), with
  the latter strictly positive;
- normalization, both row moment systems, Shor congruences, every tight
  coordinate-bound ordered-pair McCormick test (25 and 36 pairs), and
  all square-hypograph coordinates for both witnesses;
- the complete exact matrix (7), and entrywise nonnegativity of the analogous
  seven-vertex certificate for the six-variable polytope;
- the attaining law for the fixed-mean exact value \(11/5\), both exact
  violations (10) and (12), and strict positivity of every six-variable
  moment entry and retained edge product;
- hashes of the principal read-only sources and the full rational
  six-variable witness matrix.

Other read-only inspection used `cat AGENTS.md`, focused `rg` searches,
`sed`, `nl -ba`, and the installed-solvers query
`python3 -c 'import cvxpy as cp; print(cp.installed_solvers())'`
(the actual query used an equivalent heredoc). A final artifact check
verified balanced math delimiters, local source links, saved source
hashes, and numerical-record counts. Its reproducible command was:

```sh
python3 research-20261026-joint-convexification/directions/row-coupling-strength-r2/artifact_check.py
```

It passed; `artifact-check-output.json` records the result. No project-wide verification or
CI checks were run. Passing finite checks supports the displayed
certificates; the general assertions rely on the proofs above.
