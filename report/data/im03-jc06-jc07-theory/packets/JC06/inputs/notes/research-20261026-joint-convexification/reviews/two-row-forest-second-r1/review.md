**Second complete author-independent review: two-row forest hull, rational support oracle, and strength/pruning claims.**

**Recommendation: accept the mathematics within the stated scope. No blocking mathematical correction was found.** The report proves an exact forest hull using quadratically many entrywise nonnegative PSD blocks of order at most three, with quadratically many nonzero coefficients in a sparse representation. Its scalar support and specified rational affine-cut validation algorithms use \(O(n^2)\) rational operations and polynomial bit complexity. Disconnected unions of two edges are essential to this construction. The pruning obstruction and the strict comparison with the entire one-row hull plus all affine degree-two RLT/Shor are correct.

The contribution is a useful, elementary forest-specific consequence of the existing two-row kernel lemma and classical small-simplex moment representations. It is not a new generic convexification mechanism. There is no established external priority, solver speed advantage, strictness over the baseline intersected with the vertex-pair LP, one-call point separation algorithm, or fixed-mean envelope oracle. This report is one OTHER whole-claim review; the parent must account separately for the other required independent review. The author reconstruction and parent replay are not independent reviewer approvals.

**Frozen object and independence.** The complete target is `research-20261026-joint-convexification/directions/two-row-path-followup/review.md`. Despite its name, it is the author research report. It has 820 lines, 44,279 bytes, and SHA256

```
c4ac9dd217ec710f77906927f23455fd43502ad037559a7dd2d70b40a5a65e79
```

This matches the parent's supplied hash. [input-manifest.json](input-manifest.json) freezes 43 files at `2026-10-26T22:01:58.087053+00:00`, including the report, author artifacts, its frozen original sources, and its historical reviewer inputs. Copies are under `frozen/`. [original-source-manifest.json](original-source-manifest.json) separately freezes the 25 live original inputs named in the author's three manifests under `originals/`; every hash agrees with the author's frozen version. The final integrity record identifies any later live changes. None was observed in the actual final check.

Before opening any previous reviewer verdict or reading/running an author checker, I reconstructed the entire proof chain in [reconstruction-before-verdicts.md](reconstruction-before-verdicts.md). Its checkpoint at `2026-10-26T22:04:00.797584+00:00` has SHA256

```
b0515846daf1910a627e957de2ba87b239a40cbfb1bb310cea83b09a9955b009
```

[independence-receipt.json](independence-receipt.json) records the ordering. The author report and earlier author comparison note summarize historical objections; I cannot claim blindness to those summaries. After sealing the complete reconstruction, I consulted the historical two-row reviews and row-strength reviews. I never opened the fresh parallel `two-row-forest-first-r1` verdict or its artifacts. My [independent_check.py](independent_check.py) imports no author/reviewer modules and uses only the Python standard library. Neither author checker nor parent replay was run or counted as review evidence.

All repository paths below are relative to `/home/sgusev/repo/minlp-notes`. Every write for this assignment is inside this review directory. No external search, download, installation, other-project access, solver integration, commit, child agent, project-wide verification, or CI status/log inspection was used.

**Claim-by-claim verdicts.**

1. Independent-set kernel splitting preserves the entire mean/product vector and weakly increases every square mean: **correct**. A single representing law is essential.
2. The predecessor's triangle-free \(O(n^5)\), order-four lift, including rank degeneracies and square hypographs: **correct**, reconstructed below. Its C5 witness is removed by the one-row hull.
3. Forest admissible-support generation, including disconnected \(2K_2\), exact count (F3), path count (F4), and \(O(n^2)\) generation: **correct**.
4. Slice vertex formula, at most two triangles per slice, lower-dimensional handling, and rational construction: **correct**.
5. Lift (F6), both hull inclusions, CP3=DNN normalization, zero-mass blocks, ordinary closed hull, and sparse coefficient count: **correct**.
6. Rational support optimization, affine-cut validation, singular-Hessian rule, polynomial bit complexity, and a rational attaining atom with at most four positive coordinates: **correct**, with nonnegative retained-square objective coefficients and rational input. Four bounds coordinate support, not the number of atoms needed for an arbitrary hull point.
7. Connected-support or three-coordinate pruning, the factor-two loss, positive-atom gap \(7/400\), and law (F13): **correct**.
8. Whole one-row hull, optional whole one-row square hypographs, and the all-affine-RLT interpretation of (F14): **correct**, including zero and singular boundaries.
9. Five-core and connected six-path certificates, fixed-mean core optimum, full baseline feasibility, strict positivity, ranks, dimension, and exact gaps: **correct**. The six-domain residual maximum is exactly zero and the baseline witness exceeds it by \(217181/28125000\).
10. Order-four original-coordinate DNN exactness and the vertex-pair LP discussion, including its \(O(n^4)\) size and P4 nonexactness example: **correct**. Neither example establishes strictness over the intersection of that LP and (F14).
11. Empty, endpoint, repeated/constant-quality, singleton, edgeless, disconnected, rank-one, zero-coordinate/product, and zero-mass cases: **handled correctly**. Extra caps, exact squares, arbitrary signed diagonal objectives, extra independent rows, integrality, and other graph classes do not inherit exactness.
12. Prior-work and practical positioning: **appropriately limited**. The forest count and oracle are useful corollaries; generic shifting, CP/DNN, triangulation, vertex-pair certificates, and fixed-dimensional quadratic optimization are existing ingredients. External priority remains unresolved.

**Independent reconstruction of support reduction and the predecessor.** Put
\[
 P=\{u\geq0:\mathbf1^Tu=1,\ q^Tu=\theta\},\qquad
 A=\begin{pmatrix}\mathbf1^T\\q^T\end{pmatrix}.
\]
Let \(G=([n],E)\) be a finite simple forest, \(n\geq1\), and let \(L\subseteq[n]\). The hull is the ordinary finite convex hull of
\[
 (u,(u_i u_j)_{ij\in E},t),\quad u\in P,\quad t_i\leq u_i^2\ (i\in L).
 \tag{R1}
\]
These hypograph coordinates have no additional lower bounds. The graph-only case is \(L=\varnothing\).

Call \(S\) admissible if every independent vertex subset \(I\subseteq S\) indexes independent columns of \(A\). If the positive support of \(u\) contains a dependent independent set, choose \(0\ne d\) supported there with \(Ad=0\). The conservation row forces both signs. For
\[
 a=\min_{d_i<0}\frac{u_i}{-d_i},\quad
 b=\min_{d_i>0}\frac{u_i}{d_i},\quad
 u^+=u+ad,\quad u^-=u-bd,\quad p=\frac b{a+b},
\]
both steps are positive and finite, both endpoints are feasible, and both lose positive support. Expansion gives
\[
 pu^++(1-p)u^-=u,\qquad
 p u_i^+u_j^++(1-p)u_i^-u_j^-=u_i u_j+ab\,d_i d_j. \tag{R2}
\]
For every retained edge, \(d_i d_j=0\). Thus all products are preserved simultaneously by the same two endpoints and weights. The square increment is \(ab d_i^2\geq0\). Recursion on each branch terminates after finitely many support losses. It need not have polynomially many branches; this is an existence proof, and the lift/oracle enumerate final support types directly.

If the final square mean is \(s_i\geq u_i^2\geq t_i\), assign each final atom \(v\) the hypograph value \(v_i^2-(s_i-t_i)\). It is atomwise feasible and has the required mean. This proves (R1) from a common law, rather than separate scalar hull statements. It also explains the exact-square exclusion: preserving both means and original squares would force zero variances.

For completeness, the same argument reconstructs the predecessor's entire triangle-free theorem. An independent triple is dependent in two rows. A triangle-free graph on six vertices has an independent triple: three neighbors of a vertex are independent; otherwise its at least three nonneighbors contain a nonadjacent pair. On five vertices with no independent triple, every degree is two: a degree at least three gives three independent neighbors, and degree at most one gives a suitable pair among three nonneighbors. Thus the only five-support is an induced C5. Rank two gives slice dimension at most three. Rank one means equal qualities on the support, so any nonedge violates admissibility; the support is a clique of size at most two. A five-coordinate slice has at most six vertices. Carathéodory covers it by the at most
\(\sum_{j=1}^4\binom6j=56\) affinely independent vertex subsets of size at most four. The normalization proof below, using CP4=DNN4, gives its order-four \(O(n^5)\) lift with sparse polynomial encoding. Excluding induced C5 permits a generic \(O(n^4)\), order-three enumeration. These are existing results in `directions/row-coupling/note.md`, Lemmas 1–2 and Theorem 1, not results invented by this review.

The original C5 witness has edge sum \(100/363\), whereas the true simplex/two-row maximum is \(1/4\). It fails the entire one-row hull because
\[
 \mathbf1^TM_G\mathbf1=1-4(100/363)=-37/363<0.
\]
My checker independently verifies its moment-row identity, 31 nonnegative principal minors, and this rejection. Consequently its failure to beat the stronger baseline is substantive, not merely a literature caution.

**Forest classification, exact counts, and construction cost.** A forest is bipartite, so any induced subgraph with at least five vertices has an independent triple. A three-support has no independent triple precisely when it has an edge. A four-support without an independent triple is either \(P_4\) or \(2K_2\). To see completeness, list the other four-vertex forests: no edges, one edge, a three-vertex path plus an isolated vertex, or a three-leaf star. Each has an independent triple. Conversely both listed types have independence number two.

Therefore generate all singletons, all pairs, each edge plus each third vertex, and the endpoint union of each pair of disjoint edges. The last class includes disconnected supports. Acyclicity permits at most one additional induced edge on a matching's four endpoints. Both resulting graphs have a unique perfect matching, so two different disjoint edge pairs cannot generate the same four-support. After this structural generation, the only independent subsets needing rank tests are pairs. Their columns \((1,q_i)^T,(1,q_j)^T\) are dependent exactly when \(q_i=q_j\). Reject equal-quality nonedges and empty slices. This produces exactly the needed admissible-support family, including slices whose actual feasible supports are smaller.

Let \(m=|E|\), \(d_v=\deg(v)\), and \(D=\sum_v\binom{d_v}{2}\). Edge-plus-vertex generation counts an induced \(P_3\) twice and every other generated triple once. The number of such \(P_3\)'s is exactly \(D\), since a forest has no triangles. Thus the triple count is \(m(n-2)-D\). Among edge pairs, exactly \(D\) intersect; disjoint pairs number \(\binom m2-D\), and their endpoint unions are distinct. Hence the exact pre-quality/pre-feasibility count is
\[
 K_G=n+\binom n2+m(n-2)+\binom m2-2D. \tag{R3}
\]
For \(P_n\), \(m=n-1\) and \(D=n-2\) when \(n\geq2\), giving
\[
 K_{P_n}=2n^2-6n+7,\qquad K_{P_1}=1.
\]
Singleton and pair generation costs \(O(n^2)\), triple generation \(O(mn)\), and matching generation \(O(m^2)\). A quadratic adjacency table supports constant-size induced-edge checks. Emit a triple only from its lexicographically first induced edge; four-supports already have unique emitters. There is no required logarithmic dictionary factor. Since \(m\leq n-1\), the total is \(O(n^2)\). Quality, nonemptiness, and dimension tests use constant-size data per support. The count is not an extension-complexity lower bound or proof that quadratically many blocks are necessary.

**Slice geometry, degeneracy, and triangulation.** For a support \(S\), every vertex of
\(P_S=P\cap\{u_{\bar S}=0\}\) has independent positive columns; otherwise a small supported kernel perturbation in both directions contradicts extremality. Conversely a feasible point with independent positive columns is extreme: any convex decomposition has those same zero coordinates, and the supported system has a unique solution. Thus the vertices are exactly
\[
 e_i\ (q_i=\theta),\qquad
 v_i=\frac{q_j-\theta}{q_j-q_i},\quad
 v_j=\frac{\theta-q_i}{q_j-q_i}\quad(q_i<\theta<q_j). \tag{R4}
\]
No equal-quality division occurs. If \(k,l,h\) count equal, below, and above qualities, their number is \(k+lh\leq4\) for \(|S|\leq4\).

When \(A_S\) has rank two, the affine dimension is at most \(|S|-2\leq2\). A two-dimensional slice is a triangle or convex quadrilateral. A diagonal splits a quadrilateral into two triangles. An injective projection onto a pair of supported coordinates is found by testing the constant number of two-by-two minors of direction coordinates. Rational orientation tests then order four vertices; extreme quadrilateral vertices cannot have a collinear triple. Segment and point cases are processed first. Rank one makes \(S\) a clique by the equal-quality nonedge condition, hence \(|S|\leq2\) on a forest. Empty slices contribute no simplex. Thus every surviving slice needs at most two simplexes, each with at most three vertices, with a bounded rational construction cost. The author's alternative cover by all at most \(4+6+4=14\) vertex subsets is also valid by two-dimensional Carathéodory, without asserting that it is a disjoint triangulation.

**Exact moment lift, CP normalization, and sparse size.** Index the chosen simplexes by \(a\), with vertex matrix \(V_a\) having at most three columns. Use symmetric blocks \(W_a\) and equations
\[
\begin{split}
 &W_a\succeq0,\quad W_a\geq0\text{ entrywise},\quad
       \sum_a\mathbf1^TW_a\mathbf1=1,\\
 &x=\sum_a V_aW_a\mathbf1,\quad
 z_{ij}=\sum_a(V_aW_aV_a^T)_{ij}\quad(ij\in E),\\
 &t_i\leq\sum_a(V_aW_aV_a^T)_{ii}\quad(i\in L).
\end{split} \tag{R5}
\]
Forward inclusion: apply (R2) to every original atom, including the common diagonal surplus construction, then express each resulting point as \(V_a\beta\) with \(\beta\geq0,\mathbf1^T\beta=1\). An atom of weight \(\lambda\) contributes \(\lambda\beta\beta^T\). Summing these blocks yields exactly all retained first/product means and sufficient diagonal means.

Reverse inclusion uses the classical identity CP\(_k\)=DNN\(_k\) for \(k\leq4\), applied only for \(k\leq3\) here. Its original-source justification is Anstreicher–Burer, Proposition 2, local PDF page 4: no graph on at most four vertices contains an odd cycle longer than four. Write a block as \(W_a=\sum_b r_{ab}r_{ab}^T\), \(r_{ab}\geq0\). For each nonzero factor, set
\[
 \lambda_{ab}=(\mathbf1^Tr_{ab})^2,
 \quad\beta_{ab}=r_{ab}/(\mathbf1^Tr_{ab}),
 \quad u_{ab}=V_a\beta_{ab}. \tag{R6}
\]
The denominator is positive. These are original row-feasible atoms, their weights sum to one, and their coordinate and retained-product means are precisely (R5). If the diagonal means are \(s_i\), assign each atom the hypograph value \(u_{ab,i}^2-(s_i-t_i)\). All coordinates then agree under one finite law. This proves equality with the ordinary hull.

A block with zero total entry sum is identically zero, since every entry is nonnegative. Ignore its zero factors; never divide by its mass. Normalization bounds every entry of every block between zero and one. The feasible block set without hypographs is closed and bounded, and its moment image is compact. Adding the downward coordinate cone is closed: for a convergent sequence choose a convergent subsequence of its compact graph components, after which its downward components converge as well. Thus neither a closure gap nor a limiting law occurs. If \(P\) is empty, there are no nonempty slices and the normalization reads \(0=1\).

There are at most \(2K_G\) blocks and at most six independent entries per block. A block's vertex rows occupy at most four original coordinates. It contributes only constantly many nonzeros to the first-moment map, the observed forest edges on these coordinates, the retained diagonal map, and normalization. The original-coordinate equations have total length \(O(n^2)\) when their sums are stored sparsely. This proves variable, constraint, and nonzero-coefficient bounds, rather than only counting PSD blocks. A dense aggregate \(n\)-by-\(n\) matrix for each block would waste this structure and is not the representation being claimed. Rational vertex formulas, fixed-size rank/orientation tests, and constant-degree products give polynomial coefficient lengths and polynomial construction bit complexity. This does not provide a rational CP factorization algorithm or an exact SDP solver.

**Rational scalar optimization and cut validation.** For rational data consider
\[
 F(u)=b^Tu+\sum_{ij\in E}c_{ij}u_i u_j+\sum_{i\in L}d_i u_i^2,
 \qquad d_i\geq0. \tag{R7}
\]
There is no sign restriction on \(b,c\). Linear optimization over (R1) with these hypograph coefficients equals \(\max_{u\in P}F(u)\), since choosing the atomwise squares is optimal. At each split the first two terms are preserved in mean and the diagonal term increases in mean. Some terminal atom has value at least the starting value. Compactness of nonempty \(P\) then proves that a maximum is achieved in a listed simplex, with at most four positive original coordinates.

On a segment, evaluate both endpoints and its feasible stationary point if the quadratic coefficient is nonzero. On a triangle parameterize by \(y=(s,t)\), \(s,t\geq0,s+t\leq1\), and write
\[
 g(y)=\gamma+\beta^Ty+\tfrac12 y^TBy,\qquad B=B^T\in\mathbb Q^{2\times2}.
\]
Evaluate vertices, the feasible stationary point on every nonaffine edge, and \(-B^{-1}\beta\) if \(B\) is invertible and the point is feasible. A boundary maximizer is captured by the edge tests. At an interior maximizer \(\nabla g=0\). If \(B\) is singular, any nonzero \(w\in\ker B\) satisfies
\[
 g(y_*+rw)=g(y_*)
\]
for every \(r\). The line reaches the triangle boundary, where the same maximum is attained and already checked. This includes singular stationary continua, zero Hessians, affine objectives, and constant functions. A nonsingular stationary saddle or minimum included in the list cannot overestimate the maximum because it is an actual feasible point. Point slices need only one evaluation. No square root or limiting perturbation is needed.

There are constantly many candidates per simplex. Each candidate and its value uses only coefficients on at most four original coordinates and a bounded number of rational operations, including determinants of order at most two. Keeping the current best requires comparisons, without accumulating denominators across all supports. Hence construction plus one query uses \(O(n^2)\) rational operations and comparisons. For rational input length \(B_{\rm in}\), fixed-depth expressions have polynomial encoding length in \(B_{\rm in}\); exact comparisons and arithmetic therefore give polynomial bit complexity. This is not an \(O(n^2)\) bit-operation claim. Output may use a sparse rational atom with at most four nonzero coordinates.

To validate a proposed rational affine upper cut, maximize its linear-functional left side on (R1), subtract its rational right side, and compare exactly with zero. If invalid, the returned maximizing atom is a rational counterexample. On a nonempty domain, any negative coefficient on a downward-unbounded hypograph coordinate gives support \(+\infty\); no finite upper cut with that sign is valid. Empty domains are checked first and have support \(-\infty\), so all cuts are vacuously valid. Since the hull is closed and convex, all its finite support inequalities describe it completely. This does not select a separating direction for a supplied point, or solve a fixed-mean envelope problem in a single support query. Minimization with arbitrary positive square coefficients is not obtained by negating a direction covered by (R7).

**The disconnected-support obstruction, including its positive atom.** On \(0-1-2-3-4\), let
\[
 q=(-1,-1,0,1,1),\quad\theta=0,\quad f=u_0u_1+u_3u_4.
\]
The rows force \(u_0+u_1=u_3+u_4=(1-u_2)/2\). Each product is at most \((1-u_2)^2/16\), so \(f\leq1/8\), attained at \((1/4,1/4,0,1/4,1/4)\). Among supports of at most four coordinates, activating both products requires exactly \(\{0,1,3,4\}\), an induced disconnected \(2K_2\). Every other such support has \(f\leq1/16\). This bound is attained by \((1/4,1/4,0,1/2,0)\), which is contained in the connected four-coordinate bag \(\{0,1,2,3\}\). Thus pruning to connected closed bags, pruning to at most three coordinates, or deleting all disconnected four-coordinate matching bags loses exactly a factor of two in this scalar optimum.

Here 'bag' means the closed slice \(P_S\), which permits zeros on coordinates in \(S\); the attaining atom's positive support \(\{0,1,3\}\) is disconnected. This is consistent with the author's slice construction. My sealed reconstruction checkpoint accidentally called that three-coordinate positive support connected. That incidental graph-label error is corrected here without changing the sealed file or any formula, bound, or substantive verdict.

The actual atom \(h=\mathbf1/5\) is feasible, has all coordinates positive and all four observed path products equal to \(1/25\). Its value \(2/25\) exceeds \(1/16\) by \(7/400\). Every mixture of retained closed bags obeys the restricted bound, so this proves a loss in the full joint hull, not merely failure to attain one scalar maximizer. The explicit law
\[
 \tfrac13(0,1/5,3/5,1/5,0)
 +\tfrac23(3/10,1/5,0,1/5,3/10)
\]
has mean \(h\), satisfies both rows at each atom, and gives each path product \(1/25\). The second atom uses the omitted matching support. This checks the repair for the entire vector. Discarding union-lift blocks produces an inner hull; it is not an outer relaxation. The author's correction of the historical prior review's contrary wording is justified. None of this is an extension-size lower bound.

**The strong baseline and the entire one-row hull.** Center \(q\) so that \(\theta=0\). The baseline requires
\[
 X\succeq0,\ X\geq0,\ X\mathbf1=x,\ Xq=0,
 \mathbf1^Tx=1,\ q^Tx=0,\ z_{ij}=X_{ij},\quad
 M_G=\operatorname{Diag}(x)-\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.
 \tag{R8}
\]
Its Shor matrix is \(TXT^T\) for \(T=(\mathbf1^T;I)\), because \(\mathbf1^TX\mathbf1=1\). Thus Shor and both full multiplied-row systems are present, including unobserved moments.

For a valid affine nonnegative function \(\ell(u)=\alpha+\beta^Tu\) on nonempty \(P\), LP duality gives \(y_0,y_1\) with
\(s=\beta-y_0\mathbf1-y_1q\geq0\) and \(r=\alpha+y_0\geq0\). Modulo the two rows, \(\ell(u)=s^Tu+r=(s+r\mathbf1)^Tu\). The moment value of a product of two valid affine functions is therefore \(p^TXw\geq0\) for nonnegative representatives \(p,w\). Replacing representatives changes the product only by affine multiples of the defining rows, all annihilated by the original and multiplied equations. This proves the all-affine-factor degree-two RLT assertion, including tight McCormick and diagonal factors, without a positive feasible point. It does not include higher-degree RLT or new factors involving additional nonlinear variables.

To verify that \(M_G\) is the *entire* one-row hull, apply one-row nonedge splitting. On a triangle-free graph it leaves only edge/unit atoms. For each edge \(ij\), write an order-two CP/DNN block with diagonals \(d_i^{ij},d_j^{ij}\) and off-diagonal \(z_{ij}\). Its endpoint mean contributions are \(d_i^{ij}+z_{ij},d_j^{ij}+z_{ij}\), so exactness is equivalent to
\[
 d_i^{ij},d_j^{ij},z_{ij}\geq0,\quad d_i^{ij}d_j^{ij}\geq z_{ij}^2,
 \qquad\sum_{e\ni i}(d_i^e+z_e)\leq x_i. \tag{R9}
\]
The residual mean is singleton mass. Normalizing each nonnegative rank-one factor proves the reverse inclusion, with total mass \(\sum_i x_i=1\). For order two, a direct factorization follows by subtracting the outer product of \((\sqrt{d_i},z/\sqrt{d_i})\) when \(d_i>0\); the remainder is nonnegative diagonal. If \(d_i=0\), PSD forces \(z=0\).

Sign-flip each edge block's off-diagonal and sum with the leftover diagonal masses to obtain \(M_G\succeq0\). Conversely consider a connected component of the positive-\(z\) graph. A minimum-eigenvalue eigenvector of its symmetric Z-matrix can be chosen nonnegative, since absolute values weakly reduce its Rayleigh quotient. Connectedness forces strict positivity: a zero in the eigenvector equation forces all adjacent positive-edge entries to vanish, and then all entries vanish. For \(Mp=\lambda p\), \(\lambda\geq0\), set
\[
 d_i^{ij}=z_{ij}p_j/p_i.
\]
Then \(d_i^{ij}d_j^{ij}=z_{ij}^2\), and
\(\sum_jd_i^{ij}=x_i-\sum_jz_{ij}-\lambda\) gives the budgets. Zero edges and isolated vertices require no division; singular components permit \(\lambda=0\). This proves the equivalence, including boundaries.

Every resulting edge/unit law has square mean \(D_i=x_i-\sum_{e\ni i}z_e\). Necessity of \(t_i\leq D_i\) follows from \(u_i^2=u_i-\sum_{j\ne i}u_i u_j\) and nonnegative omitted products. Sufficiency follows by constant downward surplus in the edge/unit law. Thus these are exactly all added one-row hypograph inequalities. In (R8), \(X_{ii}=x_i-\sum_{j\ne i}X_{ij}\leq D_i\), so \(t_i=X_{ii}\) passes both the moment-diagonal and entire one-row square baseline. The one-row law need not realize unobserved \(X\) entries or satisfy the quality row atomwise; demanding that would already impose the true joint moment hull.

**Complete strictness certificates and fixed-mean core optimum.** The five-core qualities are \((-4,-2,-1,3,4)\), edges \(12,23,34,40\), linear coefficients \(a=(8,0,3,0,0)\), and quadratic coefficients \((-3,12,-9,16)\). The full vertex list is
\[
\begin{split}
v^1&=(3/7,0,0,4/7,0),&v^2&=(1/2,0,0,0,1/2),\\
v^3&=(0,3/5,0,2/5,0),&v^4&=(0,2/3,0,0,1/3),\\
v^5&=(0,0,3/4,1/4,0),&v^6&=(0,0,4/5,0,1/5).
\end{split}
\]
Formula (R4) proves completeness. Polarization of \(a^Tu-f(u)\) on these vertices gives
\[
C=\begin{pmatrix}
24/7&23/7&12/7&10/7&15/56&0\\
23/7&0&29/10&2/3&59/16&12/5\\
12/7&29/10&0&3/5&0&9/25\\
10/7&2/3&3/5&0&9/4&2\\
15/56&59/16&0&9/4&0&27/20\\
0&12/5&9/25&2&27/20&12/5
\end{pmatrix}\geq0.
\]
For \(u=V\lambda\), \(\lambda\geq0,\mathbf1^T\lambda=1\), the slack is \(\lambda^TC\lambda\geq0\). Thus the cut
\[
 12z_{23}+16z_{40}-3z_{12}-9z_{34}\leq8x_0+3x_2 \tag{R10}
\]
is valid on every two-row atom and its entire hull. At mean \(\mathbf1/5\), weights \(2/5,1/3,4/15\) on \(v^2,v^3,v^5\) give \(z_{40}=1/10,z_{23}=1/20\), other observed products zero, and value \(11/5\). The cut's upper bound is the same, proving the exact fixed-mean core optimum. This is a specific certified example, not a general fixed-mean oracle claim.

Independently reconstruct
\[
 X=\frac1{25000}\begin{pmatrix}
2416&0&132&12&2440\\
0&3016&0&1904&80\\
132&0&3519&1349&0\\
12&1904&1349&1735&0\\
2440&80&0&0&2480
\end{pmatrix}=N/25000.
\]
Its row sums are \(1/5\), \(Nq=0\), and entries are nonnegative. The first four leading minors of \(N\) are \(2416,7286656,25589191680,390272000000\), positive. Its last column is the combination of the first four with coefficients \((1,1/2,1/4,-3/4)\). Symmetry therefore gives a congruence of the positive definite leading block, proving PSD rank four. The observed nonzero products are disjoint: \(z_{23}=1349/25000\), \(z_{40}=61/625\). The one-row matrix has eigenvalues \(1/5\) three times, \(1151/12500\), and \(3/625\), all positive. Alternatively (R9) is feasible with \(d_i^e=d_j^e=z_e\). The cut residual is exactly \(57/6250>0\).

Append \(q_5=0\) and edge \(05\), giving connected path \(1-2-3-4-0-5\). Its positive feasible atom \(h=\mathbf1/6\) shows affine dimension \(6-2=4\). Cut validity extends as follows. For \(r=1-u_5>0\), \(y=u_{0:4}/r\) is core feasible, so
\(f(u)=r^2f(y)\leq r a^Tu\leq a^Tu\); the last step uses \(a,u\geq0\). If \(r=0\), both sides vanish. Set
\[
 X'=(999/1000)\operatorname{diag}(X,0)+(1/1000)hh^T. \tag{R11}
\]
Both summands are nonnegative PSD and obey both full moment row systems. Its means are \(5999/30000\) in the five core coordinates and \(1/6000\) in coordinate 5. Every entry, hence every observed product, is at least \(1/36000>0\).

The one-row matrix of the extended core is PSD. At \(h\), \(36M\) has diagonal \(6-\deg(i)\) and off-diagonals \(-1\) on the path, so its strict diagonal dominance margin is \(6-2\deg(i)\geq2\). It is positive definite; its mixture with the extended core is too. The extended core moment kernel is \(\operatorname{span}\{(q,0),e_5\}\). Intersecting with \(h^\perp\) leaves exactly \(\operatorname{span}\{(q,0)\}\), since \(\sum q_i=0\). The kernel of a positive sum of PSD matrices is their kernel intersection, so \(X'\) has rank five.

The residual at \(h\) is \(-25/18\). The mixed residual is
\[
 (999/1000)(57/6250)-(1/1000)(25/18)
 =217181/28125000>0. \tag{R12}
\]
The true residual maximum is zero, attained at zero-extended \(v^2\). My full forest oracle returns exactly zero independently of the polarized certificate, including after an 80-bit rational scaling and 100-bit shift of the quality row. Setting \(t_i=X'_{ii}\) passes every optional one-row square bound as shown above. This proves strictness against the entire baseline in (R8), including all its affine degree-two RLT factors. It remains an embedded smaller-core construction; affine dimension four does not establish an irreducible dimension-four obstruction.

**The vertex-pair LP and the small-order threshold.** For any row vertex list \(v^r\), define pair means \((v^r+v^s)/2\) and products \((v_i^rv_j^s+v_i^sv_j^r)/2\). Expanding \(u=\sum_r\lambda_rv^r\) gives nonnegative pair weights \(\lambda_r^2\) and \(2\lambda_r\lambda_s\) summing to one. Thus their convex hull is an outer relaxation. It is equivalent to dropping CP and keeping entrywise nonnegativity in normalized barycentric moments, without PSD. There are \(k+lh=O(n^2)\) row vertices and \(O(n^4)\) pairs; each uses at most four original coordinates, so the usual pair-weight lift has sparse polynomial-size rational coefficients.

Every entry of \(C\) being nonnegative makes (R10) valid on this old LP. The six-variable extension adds only \(e_5\), whose pair slacks are nonnegative since \(a\geq0\). Therefore this LP already cuts off (R11). No strictness over its intersection with (R8) follows.

For the nondegenerate P4 qualities \((-1,-1,1,1)\), pair the row vertices \(v=(1/2,0,1/2,0)\), \(w=(0,1/2,0,1/2)\). Their pair generator has mean \(\mathbf1/4\) and \(z_{01}=z_{23}=1/8\). Every true row atom has each of these products at most \(1/16\), since each group sum is \(1/2\). Hence the pair LP alone is not exact. The original-coordinate PSD baseline repairs this example: on \(n\leq4\), DNN is CP, and \(Xq=0\) implies
\[
 0=q^TXq=\sum_k(q^Tr_k)^2
\]
in a nonnegative factorization. Every factor is quality-orthogonal. Normalization by its positive coordinate sum gives a row-feasible law with the entire moment matrix. This proves the claimed small-order exactness and explains why it does not contradict the essential four-coordinate atoms of the forest representation.

**Boundary and scope audit.**

- \(P\neq\varnothing\) exactly when \(\min q_i\leq\theta\leq\max q_i\). Outside this interval the hull is empty. At an endpoint, coordinates with another quality vanish. A constant quality equal to \(\theta\) is a redundant row; a different constant quality is infeasible. Singletons obey the same rule. No rank-zero positive support is possible because of the conservation row.
- Repeated qualities require equal-quality nonedge rejection. This prevents rank-one supports of size greater than two. A rank-two slice may still be a point or segment because nonnegativity forces additional zeros. The vertex and triangulation rules use actual dimension, not just the rank upper bound.
- Edgeless and disconnected forests are covered. In particular, empty edge sets do not justify deleting nonadjacent pairs whose qualities differ. Their two-row slice can have a unique feasible two-coordinate atom.
- Zero coordinates, zero products, zero simplex weights, singular moment blocks, and singular one-row matrices cause no missing division. Zero-mass nonnegative blocks vanish. Positive eigenvectors are used only on connected positive-edge components. Singular objective Hessians are reduced to boundary maxima, not inverted.
- Rational data with large magnitude or small quality differences may be poorly conditioned numerically, but the exact rational formulas have polynomial bit lengths. The claim does not bound floating point stability or certify an approximate SDP cut automatically.
- Extra caps need their own hull analysis. Six caps \(u_i\leq1/6\) force the six-coordinate uniform atom, so support deletion cannot preserve all these atomwise constraints. Intersecting the unconstrained hull with caps is a valid outer relaxation of the capped problem, but need not be its hull. Downward square coordinates with extra lower bounds would likewise need a new argument.
- Exact squares and arbitrary signed diagonal objectives are outside the theorem. Separable concave quadratic epigraphs follow from \(t_i=(\alpha_i+\beta_i x_i-\tau_i)/\gamma_i\), \(\gamma_i>0\); affine costs need no square coordinate. A third independent row, integrality, nonforests, or arbitrary bounded boxes do not inherit the forest count and oracle.
- A positive weighted conservation equality can be normalized by positive coordinate scaling after checking positive total mass. Zero or negative mass must be handled first. This does not authorize a general claim for two arbitrary box equations.

**Original-source verification and contribution boundary.** I extracted the following pages afresh from the frozen original PDFs using `pdftotext`, rather than relying only on the author's extracts. [source-extraction-results.json](source-extraction-results.json) records exact arguments, exit codes, and output hashes; all eight commands succeeded. PDF page numbers below refer to the repository versions.

- `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`: Section 2, Proposition 1 on page 3, Proposition 2 and Theorem 3 on page 4, Corollary 4 on page 5, and **Theorem 7 on page 9**. These already establish normalized CP moments, CP=DNN through order four, affine-simplex transfer, and triangulated-polytope moment lifts in dimension at most three. The author's forest result supplies the efficiently enumerable low-dimensional slice list; its final conic mechanism is classical. The local document's 2007 date differs from its 2010 publication package, correctly acknowledged in the author report.
- `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf`: Section 2, Observation 2 on page 3, and Section 3, equation (3) on page 4. These give scalar clique-face optimization and the envelope formulation. A support theorem for arbitrary coefficients yields joint-hull consequences, so the word 'joint' alone is no priority distinction. The inspected simplex statements do not preserve an arbitrary second row. The stored report is dated May 26, 2014 in the 2015 package.
- The same Locatelli PDF, introduction page 1 and references page 31: reference [16] is *Computing the value of the convex envelope of quadratic forms over polytopes through a semidefinite program*, ORL 41, 370–372 (2013); [20] is Scozzari–Tardella's *A clique algorithm for Standard Quadratic Programming*, DAM 156, 2439–2448 (2008). The introduction explicitly describes maximal-convex-face SDP methods. A reference summary does not establish the full scope of those theorems; they remain an external-priority blocker, not a blocker to the present proof.
- `literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf`: Theorem 1 and proof, local pages 1–2, printed pages 533–534. The classical nonedge shift and clique edge-sum theorem are present. The forest report is not a new version of that one-row ingredient.
- `literature/papers/burer2009-on-the-copositive-representation-of/original.pdf`: Section 2, Proposition 2.1 and Lemma 2.2, pages 4–5, and Corollary 2.5, page 6. These establish the existing equality-constrained CP moment framework and bounded-hull identification. Merely replacing its large CP cone by DNN is not the forest proof.
- `literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf`: Section 2, Lemma 1, local page 3/printed page 647, with context on local page 2/printed page 646. It gives the established nonnegative vertex-pair copositivity certificate and credits earlier simplicial algorithms. This is the appropriate existing mechanism for \(C\geq0\), while exact interior quadratic checking is a different, classical fixed-dimensional calculation.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf`: Introduction pages 1–3 and **Theorem 1, page 4**. The theorem gives \(O(n^2)\) arithmetic operations/comparisons for forest quadratic optimization on a box, including arbitrary diagonal signs; page 1 explicitly credits fixed-dimensional face enumeration. Its domain is \([0,1]^n\), without the two global equations. Neither its theorem statement nor the present report establishes a reduction between these domains preserving the respective graph structure. The present result must not be called the first quadratic-time forest QP algorithm or credited with the box theorem's broader diagonal scope.
- `results/row-hull-separable-concave.md`: Proposition 1 at line 134 and Corollary 1' at line 148 give established simultaneous vertex mixing for concave epigraphs; Proposition 6 at line 449 shows loss from intersecting individual row hulls. Their common-law idea is relevant, but row vertices alone do not preserve the observed products here. The nonvertex four-coordinate maximizer of the pruning example shows the distinction concretely.
- `results/common-factor-fixed-linking-optimization.md`: Theorem 1 at line 19 and signed/zero Corollary 1b at line 27 already establish polynomial support optimization on fixed-linking common-factor stars. Their theorem returns bounded-degree algebraic optimizers and is not a compact conic formulation. Forest scope, the quadratic rational-operation count, a rational attaining atom, and the explicit uniform small-block lift are the refinements under review, rather than first star tractability.
- `research-20261026-joint-convexification/directions/row-coupling/note.md`: Lemma 1, Lemma 2, Theorem 1, and the no-induced-C5 special case already contain the generic support reduction and order-three consequence for forests. The new edge/vertex and matching count replaces a generic quartic enumeration by a quadratic one. `directions/row-coupling-strength-r2/note.md` already contains the full path strictness certificate. These two internal predecessors have hashes `2df5ed2343b6211007561a6c79a0ad6f389bd04a07a27df67988a631fa16135a` and `913a4fab3be402db9a5f417f1a7ffe39a0ddb3d380efccb494ec112cd4f40d23`.

After the sealed reconstruction, the historical `two-rows-math-r1` and `two-rows-prior-r1` verdicts agreed with the predecessor proof and correctly identified the old C5 baseline weakness. The historical `row-strength-first-r1` and `row-strength-second-r1` reports agreed with the later path comparison and pair-LP limits. I independently derived those facts above; those reports do not review the new quadratic count, complete forest oracle, or pruning theorem. The historical prior review's statement that selecting a handful of union supports is a relaxation must be corrected to an inner hull if it means deleting disjunct blocks. The present author already makes that correction.

The forest result is useful for exact local support bounds and rational cut certification on nonnegative allocation forests with one conservation and one quality row. Its objective-independent lift handles arbitrary means without needing to select an objective-specific support list. The total size still grows quadratically; small PSD order alone does not make a full model cheap. No application-frequency evidence, cut-selection policy, benchmark, solver integration, or advantage per unit of solve time was established. Neither a local nonmatch nor finite tests establish novelty.

**Targeted commands and actual results.** Root `AGENTS.md` was read. Read-only discovery used scoped `rg --files` and content inspection used `rg -n`, `cat`, and `sed -n` on the named report, its predecessors, historical verdicts after the checkpoint, and the cited repository sources. The initial file-list commands included nonexistent paths (`directions` in one invocation and a misspelled research path in another) and returned exit 2; their available output was inspected and subsequent reads used exact scoped paths. Some batched source displays were truncated, followed by focused reads. No mathematical assertion failed.

The independent mathematical command, from the repository root, was

```sh
python3 research-20261026-joint-convexification/reviews/two-row-forest-second-r1/independent_check.py
```

It passed, then passed again after adding a separate exact reconstruction of the predecessor C5 diagnostic. [independent-output.json](independent-output.json) records:

- All 3,271 labeled forests of orders one through six: counts by order \(1,2,7,38,291,2932\). Independent subset enumeration equals generated supports and (R3), including paths and matching unions. Distinct, constant, and repeated-quality row filters agree with independent admissibility tests.
- 339 common-law splitting instances on all forests through five vertices: both rows, every mean/product, admissibility of terminal atoms, and nondecrease of all squares agree exactly.
- Seventeen rational oracle fixtures: nonsingular interior maximum, singular stationary ridge, affine and zero objectives, positive/individual diagonals, rank-one edge/edgeless cases, repeated qualities, two endpoint cases, both sides of empty feasibility, feasible/infeasible singletons, and a segment stationary maximum. These fixtures verify returned atoms as well as optimum values and at-most-two-simplex slice construction.
- Full/pruned optimum \(1/8\) versus \(1/16\), the positive atom's \(7/400\) gap, and every mean/product of the repairing law. The connected-bag check uses closed slices, as qualified above.
- Both strong-baseline witnesses: 378 principal minors across their moment, Shor, and one-row matrices; 61 ordered tight-coordinate-bound pairs including diagonal pairs; both complete multiplied rows; all one-row square bounds; the full polarized matrix; fixed-mean attaining law; and both exact strict violations. The all-affine assertion relies on the proof, not the 61 finite bound-pair checks.
- Exact forest-oracle residual maximum zero on the six-variable domain, a rational attaining atom, and invariance under an 80-bit rational scale and 100-bit quality shift. The P4 pair-LP false products are exactly \(1/8\) each.
- The old C5 matrix's 31 principal minors, row identity, edge sum, and one-row rejection, recorded separately from the 378 path-certificate minors.
- Integrity of all 43 frozen files and the unchanged reconstruction seal; no observed changes in live reviewed inputs.

The mathematical checker is a small diagnostic prototype with dense vectors and exhaustive finite enumerations. Its runtime does not verify the asymptotic sparse implementation bound. The general count, exact lift, scalar completeness, and bit bound are proved above, rather than inferred from tests.

The original-PDF commands were the following pattern, with exact full argument arrays retained in `source-extraction-results.json`:

```sh
pdftotext -f FIRST -l LAST -layout FROZEN_ORIGINAL.pdf REVIEW_SOURCE_TEXT.txt
```

The eight actual page ranges were Anstreicher 3–5 and 9; Locatelli 1–4 and 31; Del Pia–Khajavirad 1–4; Burer 4–6; Safi 2–3; Motzkin–Straus 1–2. Every output is under `source-text/`, and every command exited zero. Python heredocs copied bytes and recorded hashes only under this assigned directory. The final targeted artifact command was

```sh
python3 research-20261026-joint-convexification/reviews/two-row-forest-second-r1/final_check.py
```

It passed, verifying frozen/live hashes, original-source hashes, the checkpoint, Markdown links and math delimiters, and sealing the final output. Its actual result is [final-check-output.json](final-check-output.json). No result here is a CI check.

**Corrections, blockers, and final recommendation.** No blocking mathematical defect was found. Retain the closed-bag terminology qualification in the connected-pruning example, nonnegative hypograph-direction requirement, sparse representation assumption, and distinction between rational arithmetic count and bit cost. Disconnected matching unions must stay in the construction; deletion is an inner approximation. The existing vertex-pair LP already supplies the displayed strong-baseline cut. Claims about its intersection with the baseline, arbitrary caps, exact squares, point separation, fixed-mean envelopes, external priority, and solver gains remain outside the proved result.

Accept this frozen report as a valid forest-specific corollary with concrete algorithmic value, subject to the parent's independent accounting of both OTHER whole reviews. The proofs and diagnostics in this review reconstruct the author's claims; they do not promote a new theorem invented by this reviewer. Any further claim suggested here would require two other independent reviewers before promotion. External priority remains unresolved.
