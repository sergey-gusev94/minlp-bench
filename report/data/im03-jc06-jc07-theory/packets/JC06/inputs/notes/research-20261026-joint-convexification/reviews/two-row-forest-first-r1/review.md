**Complete first independent review of the two-row forest result — 2026-10-26**

**Recommendation: accept the frozen mathematical result, with its stated scope and contribution limits. No blocking mathematical defect was found.** The quadratic support enumeration, exact sparse lift with PSD blocks of order at most three, rational scalar support/cut-validation algorithm, disconnected-support obstruction, and strict comparison with the full stated baseline are valid. This is one complete author-independent review. The author report's reconstruction and self-audit do not count as another independent review. Promotion still requires the separately assigned second complete independent review. External priority and practical solver performance remain unresolved.

The useful refinement is concrete but narrower than a new general convexification principle: the previous local kernel lemma and classical low-dimensional moment construction yield a quadratic forest construction when supports are enumerated correctly. The rational support oracle and explicit warning against dropping disconnected two-edge supports make that refinement useful for exact bounds and cut certification. The known strictness certificate is also supplied by the classical vertex-pair LP. It establishes no strictness over the baseline intersected with that LP.

**Reviewed bytes and independence.** The assigned author report is `research-20261026-joint-convexification/directions/two-row-path-followup/review.md`, despite its filename. My [frozen copy](frozen/research-20261026-joint-convexification/directions/two-row-path-followup/review.md) has 820 lines and SHA256

`c4ac9dd217ec710f77906927f23455fd43502ad037559a7dd2d70b40a5a65e79`.

I froze the report, author reconstruction, both checkers, all saved exact outputs and manifests before review. [input-manifest.json](input-manifest.json) records 43 initially materialized files. Some author input directories are symlinks; I subsequently materialized all 25 manifest-declared inputs as ordinary byte copies, verified their author-copy and repository hashes, and recorded them in [source-manifest.json](source-manifest.json). They include the six original PDFs, source texts, previous notes and four earlier reviewer reports. Their copies are under `sources/`, and the author-input copies are also materialized under `frozen/`. Three additional local Locatelli source files are frozen under `additional-sources/` with [their manifest](additional-source-manifest.json). Nothing outside this assigned review directory was written.

I reconstructed the entire support reduction, enumeration, lift, support oracle, pruning example, exact one-row baseline, all-affine-RLT argument, five/six-variable certificates and vertex-pair boundary before opening any other reviewer's verdict or either author checker. The checkpoint is [independent-reconstruction-before-verdicts.md](independent-reconstruction-before-verdicts.md), sealed at `2026-10-26T21:53:53.641846+00:00` with SHA256

`f011ac24f35fde92adba990264d99bcd21bd9615122a0a51473cfbe7d0dc21b4`.

[independence-receipt.json](independence-receipt.json) and [review-phase-log.json](review-phase-log.json) record the order. The author report and author reconstruction themselves recount prior concerns; therefore this is independence from other reviewers' proofs and verdicts, not blindness to all research history. Only after sealing did I inspect the four older reports included in the author's inputs. I did not inspect the fresh second forest review. My exact checker imports no author or reviewer module.

The frozen author reconstruction has SHA256 `b1ee2251c399da9a9373cdbc2c1cf0773b8696110ba3b7612900d2d815166de7`. The author `check.py` and `final_check.py` have SHA256 `d9603c53ac5285206eb29831bbd882e397633fbb10a2cb21974fc2098c98b3af` and `1dca4d30d1e9aa68c9310e33e1b12ccfbae5a7ae4829ec6e401cf0b5267cac40`. All six hashes in the author's saved final seal agree with my frozen bytes. The isolated replay reproduces the entire saved mathematical JSON exactly; see [replay-comparison.json](replay-comparison.json).

**Claim-by-claim verdicts.** References F1–F20 below are to the frozen author report.

1. F1–F2: the support split preserves both rows, all coordinate means and the entire retained product vector; it weakly increases square moments. Finite recursive termination and the common-law hypograph argument are valid. Exact squares, square epigraphs, arbitrary extra caps and extra independent rows are not covered.
2. F3–F4: the complete forest support list is singletons, pairs, edge-plus-vertex triples and endpoint unions of two disjoint edges, followed by the equal-quality nonedge test and feasibility filtering. Its count and deterministic quadratic generation are correct. Both induced `2K2` and `P4` four-supports are essential possibilities.
3. F5: every surviving slice has dimension at most two and at most four vertices. Rank-one, repeated-quality and threshold cases are correctly included. A genuine quadrilateral needs two triangles; segments and points use smaller blocks.
4. F6–F7: both lift inclusions are correct, including the optional square hypographs, finite CP decompositions, zero-mass blocks, empty domains, ordinary rather than closed hull, and sparse coefficient count. The order-three bound is applied to barycentric blocks, not an arbitrary large sparse moment matrix.
5. F8–F10: finite scalar support and validation of a proposed rational affine upper cut require O(n²) rational operations/comparisons and polynomial bit work. The finite optimum has a rational attaining original atom of support at most four. The singular-Hessian rule is complete. A negative hypograph coefficient gives unbounded support on a nonempty domain; empty domains must be processed first. This is not a point-separation or fixed-mean envelope oracle.
6. F11–F13: the five-vertex obstruction, ratio two, positive atom with gap 7/400, and explicit two-atom repair are exact. Deleting disjunct blocks gives an inner hull, so it cannot be used as a valid outer relaxation by that operation alone.
7. F14–F20: the entire exact one-row hull plus Shor and all original-coordinate affine degree-two RLT products admits the stated six-variable witness. The separating cut has exact violation 217181/28125000. Both original rows, all multiplied rows, all square hypographs and strict positivity are accounted for. The witness is inherited from the previous strength note, not a new forest witness invented in this review.
8. The CP4 consequence for at most four original variables, the classical vertex-pair outer LP and its O(n⁴) sparse representation, its stated nonexactness example, and the absence of a known gap over its intersection with the baseline are correctly described.
9. The prior triangle-free theorem is also correctly reconstructed: supports have at most five vertices, a five-support induces C5, and order-four CP/DNN blocks give the original O(n⁵) lift. Its old C5 witness does not establish the stronger baseline comparison. The forest improvement should be credited as a specialization and algorithmic refinement of existing ingredients.

**Complete proof of the common-law reduction.** Set
\[
 A=\begin{pmatrix}\mathbf1^T\\q^T\end{pmatrix},\quad
 P=\{u\geq0:Au=(1,\theta)^T\}.
\]
For a positive support containing an independent graph set I with dependent A-columns, choose nonzero d supported on I with Ad=0. Since its coordinates sum to zero, d has both signs. Let
\[
 a=\min_{d_i<0}\frac{u_i}{-d_i},\quad
 b=\min_{d_i>0}\frac{u_i}{d_i},\quad
 u^+=u+ad,\quad u^-=u-bd,\quad p=\frac b{a+b}.
\]
Both step lengths are positive; both endpoints are feasible and lose a positive coordinate. Their weighted mean is u. Expanding and using the zero mean of the scalar step gives
\[
 p u_i^+u_j^++(1-p)u_i^-u_j^-
       =u_iu_j+ab\,d_id_j.
\]
At any retained edge, at least one endpoint is outside I; consequently the correction is zero for every retained product simultaneously. At i=j the correction is nonnegative. There is no substitution of separate product-specific laws here.

Recursive splitting on every branch terminates, because support size falls strictly. A depth bound does not assert a polynomial number of leaves, nor does the later lift need to enumerate this splitting tree. Let its final square means be s_i. For an original hypograph coordinate t_i≤u_i², one has s_i≥u_i²≥t_i. Assign the same constant downward adjustment s_i−t_i to the square coordinate at every final atom. Every atom still satisfies its own hypograph, and its mixture has exactly the requested t_i. This proves the joint-vector assertion for all chosen hypographs with one law and finitely many atoms.

Terminal supports are precisely admissible supports: every independent subset has independent A-columns. Because A has two rows and nonzero first column entries, this means no independent triple, and distinct qualities on every nonedge pair. These are also sufficient: any larger independent set contains a triple. This proves the equal-quality filter, rather than merely a generic rank-two argument.

For the old triangle-free result, a graph on six vertices has either a vertex with three independent neighbors or a vertex with three nonneighbors containing a nonadjacent pair; either produces an independent triple. On five vertices, degree at least three or at most one also gives such a triple; otherwise all degrees are two, forcing C5. Thus the terminal support size is at most five. If the local row rank is two, the slice dimension is at most three. If it is one, all local qualities coincide; every nonedge pair would be dependent, so the support is a clique and has at most two vertices. There are at most six slice vertices. All vertex subsets of size at most four cover the slice by the dimension-three Carathéodory theorem; there are at most 56 such subsets. With CP4=DNN4, the normalization argument below gives the full old O(n⁵) result. None of that argument depends on the new forest enumeration.

**Complete forest enumeration and count.** Every induced forest is bipartite. A support of at least five vertices has a color class of size at least three, which is forbidden. Three supported vertices have no independent triple exactly when they contain an edge. A four-vertex forest with independence number at most two is either two disjoint edges or a four-vertex path: with at most one edge there is an independent triple; with two adjacent edges the remaining vertex completes one; a tree on four vertices is a path or a star, and the star has three independent leaves.

Therefore generating an edge together with every third vertex covers all triples, and generating pairs of disjoint edges covers all four-supports. On the endpoints of disjoint edges a forest can contain at most one cross edge; two would produce a cycle. The induced graph is 2K2 or P4, and both have a unique perfect matching. Thus distinct disjoint edge pairs cannot generate the same four-support. This establishes completeness and the duplicate claim.

Write m=|E|, d_v=deg(v), and D=Σ_v binom(d_v,2). A triple with one edge is generated once. A triple inducing a length-two path is generated twice, and there are exactly D such triples. The triple count is m(n−2)−D. Two distinct forest edges share at most one endpoint, so exactly D edge pairs intersect, leaving binom(m,2)−D disjoint pairs. Adding singletons and pairs gives
\[
 K_G=n+\binom n2+m(n-2)+\binom m2-2D.
\]
For a path with n≥2, m=n−1 and D=n−2, yielding 2n²−6n+7; n=1 gives one. This is a construction count before row-data/emptiness filtering, not a lower bound on any formulation.

Generation costs O(n²+mn+m²)=O(n²), since m≤n−1. A dense adjacency table can be built in O(n²) space/time. Test each triple's constant number of induced edges and emit it only from its first edge. Four-supports already have unique generators. Constant-size nonedge quality comparisons suffice to filter the output. No sorting of O(n⁴) subsets or unaccounted dictionary cost is necessary. Slice emptiness is min_{i∈S} q_i≤θ≤max_{i∈S} q_i, also constant-size. Repeated supports from lower-dimensional slice boundaries cause no failure: they duplicate points, not missing mass or extra feasible atoms.

**Vertices, degeneracies and triangulation.** A vertex of P_S cannot have dependent positive A-columns: a small supported kernel displacement in both signs would contradict extremality. An independent positive support has size one or two. This yields exactly
\[
 e_i\ (q_i=\theta),\qquad
 v_i=\frac{q_j-\theta}{q_j-q_i},\quad
 v_j=\frac{\theta-q_i}{q_j-q_i}\quad(q_i<\theta<q_j).
\]
Conversely each point is uniquely feasible on its independent support and hence extreme. If k local qualities equal θ, l are below and h above, the number is k+lh. With |S|≤4 this is at most four. Equal qualities never require division; when θ equals a pair endpoint, its two-support point reduces to a listed singleton rather than a new vertex.

Rank two gives dimension at most |S|−2≤2, possibly smaller when inequalities force coordinates to zero. Rank one and nonemptiness mean all q_i on S equal θ. Admissibility then makes S a forest clique of size at most two. Thus every surviving slice is a point, a segment, a triangle or a convex quadrilateral. Four actual vertices in dimension two have no collinear triple, since the middle member of such a triple would not be extreme. Choose a pair of coordinate projections independent on the affine hull, order the at-most-four vertices by constant-many exact signed-area tests, and split a quadrilateral across a diagonal. Process segments/points before orientation divisions. All work is rational and bounded per support, including deciding affine dimension; a redundant cover by all subsets with at most three vertices is an alternative proof of constant coverage.

The empty global domain generates no nonempty slices. Feasible singleton domains, edgeless graphs, disconnected forests and forced-zero coordinates are covered by exactly the same rules. If q is constant and θ differs from it, the domain is empty. If q is constant and θ equals it, terminal supports are vertices and edges, as in the one-row result. No claim relies on a strictly positive feasible point.

**Lift proof and representation cost.** Index the simplices by a and let V_a contain their vertices, with k_a≤3 columns and at most four nonzero coordinate rows. Introduce symmetric W_a and impose
\[
 W_a\succeq0,\quad W_a\geq0,\quad
 \sum_a\mathbf1^TW_a\mathbf1=1,
\]
\[
 x=\sum_aV_aW_a\mathbf1,\qquad
 z_{ij}=\sum_a(V_aW_aV_a^T)_{ij},\qquad
 t_i\leq\sum_a(V_aW_aV_a^T)_{ii}.
\]
There are at most 2K_G blocks if actual triangulations are used. Forward inclusion: split an original atom by the common-law reduction, place each resulting atom in one simplex, and express it as V_aβ with β≥0 and 1^Tβ=1. A mass λ contributes λββ^T. Summing gives all first and retained edge moments and square means dominating t. Convex combinations of original atoms are handled by summing their contributions.

Reverse inclusion uses the classical identity CP_k=DNN_k for k≤4, here only k≤3. Write W_a=Σ_b r_ab r_ab^T with r_ab≥0. For each nonzero factor define
\[
 \lambda_{ab}=(\mathbf1^Tr_{ab})^2,\qquad
 \beta_{ab}=\frac{r_{ab}}{\mathbf1^Tr_{ab}},\qquad
 u_{ab}=V_a\beta_{ab}.
\]
Every u_ab is an original row-feasible atom. The weights sum to one, its first moments are x, and its edge second moments are z. Its square means are the displayed diagonal sums. The same constant downward-surplus adjustment recovers any t satisfying the lift. This proves both inclusions with finite combinations and the ordinary hull convention.

For a zero-mass block, entrywise nonnegativity and 1^TW1=0 force every entry to vanish. Thus normalization of a zero factor is never attempted. Globally each W entry is between zero and one. The feasible graph-moment block set is compact, and its projected image is compact. Adding the downward closed orthant in hypograph coordinates gives a closed set: for a convergent sum sequence, take a subsequence of its compact components and subtract to obtain a convergent cone component. This avoids an invalid appeal to general closedness of conic projections.

Each symmetric block has at most six independent scalar entries. All its linear maps involve at most four original coordinates, a constant number of induced forest edges, and at most four retained diagonals. Hence variables, scalar constraints and nonzero coefficients total O(n²), using a sparse representation. A dense n-by-n aggregate matrix or dense coefficient array would obscure this bound and is unnecessary. Vertex coefficients, rank/orientation tests and moment products use fixed-size rational formulas. Their encoding lengths, including index bits, are polynomial in the input encoding length. This is not a claim of polynomial-time exact rational SDP solution or rational CP factor extraction.

**Rational support and proposed-cut validation.** For an upper support direction (b,c,d), the hypograph coordinates impose a necessary sign condition on a nonempty domain: d_i≥0. If d_i<0, fixing any feasible rational row atom and sending that t_i downward yields unbounded support. Otherwise maximize at t_i=u_i², so the problem becomes
\[
 F(u)=b^Tu+\sum_{ij\in E}c_{ij}u_iu_j+\sum_{i\in L}d_iu_i^2,
 \qquad d_i\geq0.
\]
Splitting preserves the first two terms in expectation and weakly raises the last. At least one terminal atom has objective at least the original atom's value. Since terminal atoms are original feasible points, the maximum over the displayed slices equals the maximum over P. This is the scalar consequence of the full common-law proof, not a substitute for the lift proof.

On a triangle use u=v_0+s(v_1−v_0)+t(v_2−v_0), s,t≥0, s+t≤1. Its quadratic is γ+β^Ty+(1/2)y^TBy with rational symmetric 2-by-2 B. The complete candidate list consists of the vertices, feasible stationary points of the three edge quadratics when their curvature is nonzero, and −B^{-1}β if B is nonsingular and that point is feasible. An affine or constant edge needs only endpoints. A boundary maximum is therefore always captured.

An interior maximum is stationary. For nonsingular B it is listed. For singular B choose a nonzero w in ker B. At a stationary y*, the quadratic is constant along y*+rw, since its linear derivative and quadratic curvature along that direction vanish. A line through an interior point of the compact triangle reaches the boundary in finite distance. A boundary maximizer with the same value is therefore captured. This covers singular ridges, constant objectives and all boundary degeneracies without a limiting argument or root oracle. Feasible saddles/minima may be included harmlessly: their actual objective values never exceed the true maximum. Segment and point cases reduce to the corresponding smaller rule.

All candidates are rational, all are tested against exact inequalities, and each uses a bounded number of arithmetic operations on at most four original coordinates. Building the slices and evaluating one direction costs O(n²) rational arithmetic operations and comparisons. Fixed-size determinants and products have polynomial-length numerators/denominators. Comparing each candidate to the current best keeps one rational value, without an accumulated common denominator across all supports. Thus polynomial bit work follows as well. A finite optimum is attained by a rational original atom with at most four positive coordinates. The original t coordinates can be set to its squares; this statement does not promise an attaining atom for +∞ support or an empty domain.

To validate a rational affine upper cut, maximize its residual and test whether its maximum is ≤0. A positive finite maximum provides an exact rational violating atom. A negative square-hypograph coefficient provides an unbounded ray certificate instead. Empty P is checked first and gives support −∞ and vacuous validity for every cut. The resulting family of support inequalities describes the closed hull. Searching for a direction separating a given point, or optimizing such directions to obtain a fixed-mean envelope, is further work; no one-call reduction or exact membership algorithm is established here.

**Disconnected-support obstruction and repair.** On the path 0–1–2–3–4 let q=(−1,−1,0,1,1), θ=0 and f(u)=u_0u_1+u_3u_4. Every row-feasible atom has
\[
 L=u_0+u_1=R=u_3+u_4=(1-u_2)/2\leq1/2.
\]
Using u_0u_1≤L²/4 and u_3u_4≤R²/4 gives f≤1/8, with equality at (1/4,1/4,0,1/4,1/4). Among supports of size at most four, both products can be positive only on S={0,1,3,4}, inducing 2K2. Every other such support gives f≤1/16. This value is attained at (1/4,1/4,0,1/2,0), an admissible triple. It is also contained in the closed slice of connected bag {0,1,2,3}; connected bag pruning allows points on bag boundaries. Thus both the triple-only and connected-bag restrictions have optimum 1/16. The ratio to the full optimum is exactly two.

The uniform atom h=(1/5,...,1/5) is feasible, has every coordinate positive and every path product 1/25, and has f(h)=2/25. The violated pruned-hull bound has gap 2/25−1/16=7/400. This concerns the full graph atom (h,(h_ih_j)); the mean h alone is not an obstruction. The explicit law
\[
 \tfrac13(0,1/5,3/5,1/5,0)
 +\tfrac23(3/10,1/5,0,1/5,3/10)
\]
gives mean h. Its products on edges 01 and 34 average to (2/3)(3/50)=1/25; its products on 12 and 23 average to (1/3)(3/25)=1/25. Both atoms satisfy both rows. The second atom has the missing 2K2 support. Including all disjoint-edge unions gives the general repair already proved. This example does not lower-bound extension complexity or rule out a different exact formulation.

If “connected positive support” were interpreted as requiring every coordinate in a connected set to be strictly positive, a nonclosed family would result and a boundary maximum might only be a supremum. The report's connected **bag/slice** interpretation is the appropriate one for its finite lift and its stated attained restricted optimum.

**Entire exact one-row baseline.** On a triangle-free graph with just the simplex row, independent-set splitting leaves only singleton and edge atoms. For edge e=ij let
\[
 W_e=\begin{pmatrix}d_i^e&z_e\\z_e&d_j^e\end{pmatrix}\succeq0,
 \quad W_e\geq0,\qquad
 \sum_{e\ni i}(d_i^e+z_e)\leq x_i.
\]
This is necessary by collecting split edge moments. Conversely every such 2-by-2 DNN block is CP; normalize its nonnegative factors as above and add leftover singleton mass. Total mass equals total coordinate mean, namely one. This gives the full one-row graph hull, rather than only a few valid inequalities.

It is equivalent to nonnegative x,z, conservation, and
\[
 M=\operatorname{Diag}(x)-\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.
\]
Necessity follows by summing edge blocks with the off-diagonal signs reversed and adding leftover diagonal budgets. To recover the allocations, consider a connected component of positive z edges. A smallest-eigenvalue eigenvector p of the symmetric Z-matrix M can be chosen nonnegative: replacing a Rayleigh minimizer by absolute values weakly lowers its Rayleigh quotient. If p has a zero entry, its eigenvector equation forces every positive-edge neighbor to be zero; connectivity contradicts p≠0. Thus p is strictly positive. For its eigenvalue λ≥0 set d_i^{ij}=z_ij p_j/p_i. Each edge determinant is zero and
\[
 \sum_jd_i^{ij}+\sum_jz_{ij}=x_i-\lambda\leq x_i.
\]
This proves sufficiency even when λ=0. Isolated vertices and zero edges require no division.

In the resulting law, diagonal means are exactly s_i=x_i−Σ_{e∋i}z_e: the incident edge contribution to its coordinate mean is d_i^e+z_e, whereas its square contribution is d_i^e. Necessity of the upper bound on every original law follows from u_i=u_i²+Σ_{j≠i}u_iu_j and nonnegative omitted products. Consequently the entire one-row hull with any square hypographs adds precisely t_i≤x_i−Σ_{e∋i}z_e. This verifies the strongest one-row component used in the comparison.

**All affine RLT and Shor.** Center q by θ. The baseline uses a symmetric X satisfying X PSD, X≥0, X1=x, Xq=0, 1^Tx=1, q^Tx=0 and z_ij=X_ij, together with the entire one-row M constraint. Shor follows from
\[
 \begin{pmatrix}1&x^T\\x&X\end{pmatrix}
 =\begin{pmatrix}\mathbf1^T\\I\end{pmatrix}X
   \begin{pmatrix}\mathbf1&I\end{pmatrix}.
\]
For a valid affine nonnegative function ℓ(u)=α+β^Tu on nonempty P, LP duality gives y_0,y_1 with s=β−y_0 1−y_1q≥0 and r=α+y_0≥0. Then
\[
 \ell(u)=s^Tu+r+y_0(\mathbf1^Tu-1)+y_1q^Tu.
\]
Replace r by r1^Tu modulo the conservation equation. Thus ℓ is a nonnegative coordinate form p^Tu modulo the two affine equations. The full original and multiplied moment equations make every affine row multiple of degree at most two evaluate to zero. Products of any two valid affine factors therefore evaluate to p^TXw≥0 with p,w≥0. This includes all tight-bound McCormick factors and diagonal factors, even on lower-dimensional domains without an interior point. It covers original-coordinate affine degree-two RLT; higher degrees and factors involving other nonlinear lifted variables are outside the comparison.

If hypographs are present, impose t_i≤X_ii as well. Since X1=x and X≥0, X_ii≤x_i−Σ_{e∋i}z_e. Choosing t_i=X_ii therefore passes both parts with the same X. The separate exact one-row law is not required to realize all its unobserved moments or to satisfy the quality equation atomwise. Requiring such a common law would already change the baseline to the true moment hull.

**Exact strictness certificates.** The five-variable core has q=(−4,−2,−1,3,4), E={12,23,34,40}, a=(8,0,3,0,0), and
\[
 f(u)=-3u_1u_2+12u_2u_3-9u_3u_4+16u_4u_0.
\]
The vertex argument above gives exactly
\[
 \begin{gathered}
 (3/7,0,0,4/7,0),\ (1/2,0,0,0,1/2),\\
 (0,3/5,0,2/5,0),\ (0,2/3,0,0,1/3),\\
 (0,0,3/4,1/4,0),\ (0,0,4/5,0,1/5).
 \end{gathered}
\]
For this order the polarized slack matrix is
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
For u=Vλ, λ≥0, 1^Tλ=1, direct expansion gives a^Tu−f(u)=λ^TCλ≥0. Hence
\[
 12z_{23}+16z_{40}-3z_{12}-9z_{34}\leq8x_0+3x_2
\]
is valid on the true hull. We independently regenerated the vertices and every C entry. At fixed mean 1/5 the upper bound is 11/5; weights 2/5,1/3,4/15 at the second, third and fifth vertices attain it, with products z_40=1/10 and z_23=1/20.

The baseline moment matrix is X=N/25000, where
\[
 N=\begin{pmatrix}
 2416&0&132&12&2440\\
 0&3016&0&1904&80\\
 132&0&3519&1349&0\\
 12&1904&1349&1735&0\\
 2440&80&0&0&2480
 \end{pmatrix}.
\]
Its row sums are 5000, Nq=0, and its first four leading minors are 2416, 7286656, 25589191680 and 390272000000. The last column is the first four combined with coefficients (1,1/2,1/4,−3/4), so N is a congruence of its positive definite leading block and has rank four. The only positive observed products are z_23=1349/25000 and z_40=61/625 on disjoint edges. Taking d_i^e=d_j^e=z_e respects all endpoint budgets. Equivalently M has eigenvalues 1/5 three times, 1151/12500 and 3/625, all positive. The cut's left side is 13807/6250 and its right side 11/5, giving violation 57/6250. All optional t_i=X_ii pass the preceding square inequalities.

Append q_5=0 and edge 05, obtaining connected path 1–2–3–4–0–5. Its domain has dimension four because the two rows are independent and h=1/6 is strictly positive and feasible. The cut remains valid: for r=1−u_5>0 the normalized core y=u_{0:4}/r is core-feasible and
\[
 f(u)=r^2f(y)\leq r\,a^Tu\leq a^Tu,
\]
using a≥0 and r≤1. For r=0 both sides vanish. Put
\[
 X'=(999/1000)\operatorname{diag}(X,0)+(1/1000)hh^T.
\]
Both summands satisfy both multiplied row systems, PSD and entrywise nonnegativity. The new means are 5999/30000 on the old coordinates and 1/6000 on coordinate 5. Every entry is at least 1/36000. The extended core M is PSD. At h, 36M has diagonal 6−deg(i), off-diagonal −1 on the path and strict diagonal dominance; hence its contribution makes the mixed M positive definite. The kernels of diag(X,0) and hh^T intersect in span((q,0)): the first kernel is span((q,0),e_5), while h is orthogonal to (q,0) and not e_5. Thus X' has rank five.

The residual at h is −25/18. Its mixed residual is
\[
 (999/1000)(57/6250)-(1/1000)(25/18)
       =217181/28125000>0.
\]
The true residual maximum is zero by validity and the zero-extended second core vertex attaining equality. My independently written unrestricted-face rational optimizer returns exactly zero on both domains. All principal minors of X/X', their Shor matrices and their one-row M matrices were separately checked using fraction-free elimination; all 378 required inequalities pass, with all M minors strictly positive. All 25/36 ordered tight-coordinate-bound pairs and all square bounds also pass. These exact finite checks prove the relevant finite matrix properties and arithmetic; the general baseline interpretation follows from the proofs above.

**Classical vertex-pair LP and what the comparison does not prove.** For any row vertex list v^r, pair generators have means (v^r+v^s)/2 and product coordinates (v_i^rv_j^s+v_i^sv_j^r)/2. Expanding u=Vλ gives a convex combination with weights λ_r² and 2λ_rλ_s. This proves the outer inclusion. It is the normalized symmetric entrywise-nonnegative barycentric matrix construction after dropping CP, with no PSD requirement. Here O(n²) row vertices give O(n⁴) pair variables. Each row vertex has at most two coordinates and each pair uses at most four; its coefficient column is sparse with polynomial-length rational entries.

The matrix C above is nonnegative precisely on all these pair generators, so the pair LP already supplies this particular cut and removes X'. The forest exact hull is contained in both relaxations, but their intersection has no established strict gap here. On P4 with q=(−1,−1,1,1), pair vertices v=(1/2,0,1/2,0) and w=(0,1/2,0,1/2) give mean 1/4 and z_01=z_23=1/8. True atoms have each group sum 1/2 and each such product at most 1/16, proving pair-LP nonexactness. Full PSD already removes this small example; it does not address the intersection question.

For n≤4, full original-coordinate DNN moments are exact by CP4=DNN4: factor X=Σrr^T with r≥0, and use 0=q^TXq=Σ(q^Tr)² to force every factor to satisfy the quality row. Normalize by 1^Tr; row normalization supplies total mass one. Square downward slack is recovered as before. Thus no original-coordinate baseline obstruction is available in that size. The six-variable example has a genuine dimension-four domain, but its separator is inherited from the five-variable core. It is not an irreducible dimension-four moment obstruction, a necessity result for this lift, or a runtime benchmark.

**Primary local sources and contribution boundary.** The following locators were checked against the original local PDFs, not only paraphrased in older reviews. PDF page numbers refer to the stored files. Frozen page extracts are under [source-text/](source-text/); the initial eight exact extraction commands and exit codes are in [source-text/commands.json](source-text/commands.json).

- `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`: Section 2, Proposition 1 on page 3; Proposition 2 and Theorem 3 on page 4; Corollary 4 on page 5; Section 4, Theorem 7 on page 9. These provide normalized CP moments, CP=DNN in orders at most four, affine simplex transfer and the triangulated-polytope construction in dimensions at most three. Matching `fulltext.md` markers are lines 41, 53, 57–61, 79 and 179. This is the classical lift mechanism used here. The local version is dated February 6, 2007, inside the package identified by the 2010 publication. It does not itself give a quadratic forest support list on an arbitrarily high-dimensional two-row slice.
- `literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf`: Theorem 1 and proof, local pages 1–2, journal pages 533–534. The nonedge transfer at an interior optimum and induction are explicit on page 2. The shift and graph bound are classical. The independent-set kernel lemma is already a previous local two-row extension; this review does not recast shifting as new.
- `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf`: Section 2, Observation 2, page 3; Section 3, equation (3), page 4; Observation 3, page 5. These give simplex clique-face optimization and the scalar envelope/supporting-hyperplane framework. The stored PDF is the May 26, 2014 report. Applying scalar support statements in every direction can imply a joint hull; the word “joint” is not a novelty boundary. These inspected statements use the unit simplex, not an arbitrary additional quality equation.
- The same Locatelli PDF, Introduction page 1 and references [16]/[20] on page 31, identify the broader convex-face SDP method of Locatelli, *Operations Research Letters* 41:370–372 (2013), and the Scozzari–Tardella clique algorithm. Their complete original theorems have not been established by this repository-only review. Neither an absent source nor a failed text search clears priority.
- `literature/papers/burer2009-on-the-copositive-representation-of/original.pdf`: Section 2, Proposition 2.1, pages 4–5; Lemma 2.2, pages 4–5; Corollary 2.5, page 6. Matching `fulltext.md` markers are lines 77, 85 and 141. These are the existing nonnegative-equality CP moment framework and bounded-domain equality. Inserting the row only at the mean is not equivalent to that framework and would not prove the result.
- `literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf`: Section 2, Lemma 1, local page 3/journal page 647, with its attribution discussion on local page 2. Matching `fulltext.md:71` states the entrywise transformed vertex-pair copositivity certificate. The report correctly treats its C matrix and associated LP as classical. Exact triangle optimization here tests more than that sufficient entrywise condition, including interior stationary points.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf`: Introduction, local pages 1–3; Section 2, Theorem 1 on page 4. Theorem 1 already gives O(n²) arithmetic-operation forest quadratic optimization on a box, with unrestricted diagonal signs, by a leaf-to-root argument. The Introduction also credits fixed-dimensional face enumeration. It does not permit adding two independent equations for free. The present rational two-row result is not a first generic forest box-QP tractability result and does not subsume that box theorem.
- `literature/papers/locatelli2016-on-the-computation-of-convex/original.pdf`: Introduction and Section 2, Assumption 2.1, local pages 1–2, checked by an additional `pdftotext -f 1 -l 3 -layout` extraction. It treats bivariate functions with an indefinite interior Hessian and specified edge restrictions, followed by a KKT-based envelope derivation. It confirms that neither stationary-point calculations nor bivariate envelope methods are new. It does not state the arbitrary-size two-row forest enumeration. The three source files are separately frozen in `additional-source-manifest.json`.
- `results/row-hull-separable-concave.md`: Proposition 1, line 134, Corollary 1', line 148, and Proposition 6, line 449. The first uses common vertex mixing for concave epigraphs; the last shows failure of intersections of individual row hulls. Preserving an arbitrary graph product vector needs the kernel argument, since row-vertex mixing alone does not preserve products.
- `results/common-factor-fixed-linking-optimization.md`: Theorem 1, line 19, and signed/zero Corollary 1b, line 27. Polynomial support optimization for a common-factor star with a fixed number of linking inequalities is already local prior work. The present all-forest count, rational optimizer and explicit lift are the relevant refinements; star tractability itself is not new here.

The most direct predecessor is `research-20261026-joint-convexification/directions/row-coupling/note.md`: Lemma 1 at line 151, Theorem 1 at line 320, and the no-induced-C5 special case at lines 381–391. It already states order-three blocks in this case and lists 2K2, P4 and C4 four-supports. For forests, C4 disappears. The new report does not discover the small block order; it improves the enumeration from generic four-subsets to O(n²) graph-generated supports, makes the exact rational support/cut-validation consequence explicit, and supplies the pruning obstruction. Those are elementary but meaningful refinements. The exact stronger-baseline witness comes from `directions/row-coupling-strength-r2/note.md`, equations (1), (2), (7)–(10) and its six-variable extension, which I verified independently rather than relying on its previous reviews.

My scoped search in `results/`, `literature/papers/` and `paper-box-quadratic-hulls/`, using two-row/forest, independent-set/kernel and disjoint-edge/support terms, found no primary printed statement of this exact forest specialization in the inspected sources. Unrelated textual matches were not treated as evidence either way. This bounded local check does not establish absence from every local theorem under different terminology, and it says nothing conclusive about external priority. The general scalar face methods cited locally could subsume parts of the mechanism.

After my proof checkpoint, the four older reviews agree with the inherited support/baseline results and their priority cautions. The prior practical review `reviews/two-rows-prior-r1/review.md:137` describes selecting a few supports as a relaxation. If that means deleting blocks of the normalized union lift, that sentence is wrong: deletion yields an inner hull. The current author report explicitly corrects it, and the pruning proof confirms the correction. Selecting valid local outer-hull constraints is a different construction. This older wording does not invalidate the current theorem.

**Targeted checks actually run.** All commands ran from `/home/sgusev/repo/minlp-notes`. The main independently written mathematical command was

```sh
python research-20261026-joint-convexification/reviews/two-row-forest-first-r1/independent_check.py
```

It passed; [independent-check-output.json](independent-check-output.json) records the results and exact certificates. The checker uses only Python's standard library, without a solver. Its reference optimizer enumerates **all** coordinate faces of each small P, constructs a rational particular solution/nullspace by row reduction, and solves the full restricted stationarity system on each face. It does not use the forest reduction, triangulation, or author oracle. Singular stationary faces reduce to boundaries by the same general quadratic argument, and all coordinate boundaries are enumerated. This is an exponential small-instance reference, not the claimed O(n²) implementation.

The successful checks include:

- All 3,271 labeled forests of orders one through six, identified by leaf deletion. Direct enumeration of every coordinate subset agrees with graph generation and F3. For every such forest, three quality patterns test the full definition of admissibility, giving 9,813 independent equal-quality/rank-filter comparisons.
- 240 reproducible rational instances of orders one through six, including disconnected forests, absent edges, repeated and constant qualities, threshold and empty domains, signed edge/linear coefficients and nonnegative square coefficients. Unrestricted-face maxima agree with maxima restricted to the proposed admissible supports. The output records 104 empty instances.
- An exact independent-set split preserving every coordinate and path product, with the predicted square increments; the P5 full/pruned optima and positive atom gap; all coordinates/products of the explicit representing law; a genuine two-dimensional stationary maximum and a singular ridge; and the stated P4 pair-LP obstruction.
- The full five/six-variable certificates: every principal-minor PSD/PD check, both multiplied rows, normalization, nonnegative entries, complete vertex lists and polarized slack matrices, all tight-bound factor products, every optional square-hypograph bound, both exact violations, the fixed-mean attaining law and zero true residual maximum via unrestricted-face optimization.

I also replayed both frozen author scripts in an isolated repository-shaped copy, entirely under this review directory:

```sh
python research-20261026-joint-convexification/reviews/two-row-forest-first-r1/author-replay/research-20261026-joint-convexification/directions/two-row-path-followup/check.py
python research-20261026-joint-convexification/reviews/two-row-forest-first-r1/author-replay/research-20261026-joint-convexification/directions/two-row-path-followup/final_check.py
```

Both passed. The first reports 3,271 forests, eleven named oracle tests, exact six-variable violation 217181/28125000, forest residual maximum zero and all 25 unchanged declared inputs. The second reports 25 inputs, 21 local links and the exact assigned report hash. A separate JSON comparison found the complete replayed mathematical output equal to the frozen author output. The code's imports, determinant, admissibility, triangulation, oracle and sign handling, baseline certificate and manifest logic were inspected. Its dense small-instance representation, exhaustive forest checks, set/sort operations and full-length vectors do not implement or prove the sparse asymptotic bound. The report already states that limitation. The bit and completeness claims follow from the proof, not these tests.

Primary-PDF extraction used `pdftotext -f ... -l ... -layout` on the frozen original PDFs: Anstreicher–Burer pages 3–5 and 9; Locatelli pages 1–5 and 31; Burer pages 4–6; Safi pages 2–3; Motzkin–Straus pages 1–2; Del Pia–Khajavirad pages 1–5; and the additional Locatelli 2016 pages 1–3. All nine commands exited zero. The first eight exact argument arrays are retained in `source-text/commands.json`; the ninth input/output is stated in the source paragraph above. Read-only inspection used `cat AGENTS.md`, scoped `rg --files`, `rg -n`, `sed -n` and `wc -l` on the named report, inputs and source packages. Some combined source displays were truncated and followed by focused reads. Python heredocs froze/hash-checked bytes, materialized author symlinks inside this review, compared exact JSON and sealed artifacts. No mathematical check failed.

The final targeted artifact command was

```sh
python research-20261026-joint-convexification/reviews/two-row-forest-first-r1/final_check.py
```

It passed; [final-check-output.json](final-check-output.json) records 71 matching input records, no live-input changes, the unchanged reconstruction seal, exact author-output equality, local links and delivery hashes. The live report still has the assigned 820-line SHA256, so this review covers its complete current frozen version. Any later bytes or claims require separately stated coverage. Finite arithmetic tests prove the stated finite certificates; they do not establish completeness, general lift exactness, universal bit bounds, novelty or speed. No project-wide verification or CI checks were run or inspected.

**Scope, blockers and final disposition.** There is no required mathematical correction to the frozen theorem. Keep the following qualifications with any promotion: real row data for lift existence, rational input for the exact arithmetic/encoding algorithm; sparse coefficient representation and constant-time indexed coefficient access for the O(n²) arithmetic count; unrestricted square hypographs and the support sign test; no arbitrary caps, third independent row, integrality, exact-square coordinates or square epigraphs; no point-separation, fixed-mean envelope, exact rational SDP, CP-factorization or solver-speed conclusion.

Extra constraints can be intersected with the hull to obtain a valid relaxation of their constrained model, but hull exactness need not survive. Small PSD order alone does not make a quadratic number of blocks cheap on very large rows. Choosing useful support directions, measuring application frequency and comparing solver time remain unproved. The known cut is already vertex-pair-valid; strictness over the baseline intersected with that LP is unresolved. None of these limits is a mathematical blocker to the precise forest result.

This review proposes no additional research theorem for promotion. Its proofs and small illustrative checks substantiate the assigned author claims. Accept it as the first complete independent review of this exact frozen version, obtain the second complete independent review before promotion, and retain external priority as unresolved. No other topic was started, no child agents were created, and no external browsing, downloads, installs, other-project access, commits, solver integration, project-wide verification or CI inspection occurred.
