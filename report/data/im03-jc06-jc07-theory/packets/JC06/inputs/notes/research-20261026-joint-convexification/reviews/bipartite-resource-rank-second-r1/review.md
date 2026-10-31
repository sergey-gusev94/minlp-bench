**Whole-claim verdict: PASS for Theorems A, B, and C on the assigned snapshot.** I found no mathematical blocker. The rank-sensitive construction, rational support oracle, and rank-four path transfer all hold within the stated domain. This is an independent review of the complete result, including the interactions between the support reduction, enumeration, local representation, oracle, and imported obstruction. It is not a component audit or a source-only review.

The reviewed parent note is `research-20261026-joint-convexification/directions/bipartite-resource-rank/note.md`, SHA-256 **`a4ac423a703989e14dcd3fe322e8d321bdc6a8dd493e52dd9d404b2ea34a73e8`**. I reviewed its adjacent `check_exact.py`, `checks.json`, and `commands.md` as well. Exact copies of these and every scientific source used below are under `frozen/`, preserving repository paths. `manifest.json` records their full hashes and sizes. All source citations below refer to those frozen versions; paths without the `frozen/` prefix identify their original repository locations.

I reconstructed all three parent arguments before reading the author checker, the forest follow-up report, or any prior positive-path verdict. That reconstruction is preserved in `reconstruction-before-prior-verdicts.md`; its hash is recorded in `independence-receipt.json`. I subsequently consulted the two completed reviews of the imported positive-path theorem to verify their exact contract and input hash. I did not consult the parallel reviewer of this new parent result, contact another reviewer, or spawn a child agent. The parent's proof and finite checks count as author work, not independent review. This report contributes one complete OTHER-agent review; the parent must separately establish that the required other complete review covers the same claims and snapshot.

The dispositions are:

1. **Theorem A: valid.** For actual equality rank $r\leq3$, the ordinary joint graph/square-hypograph hull has the claimed exact lift, block order at most $r+1$, and total sparse size $O((n+m)^r)$ for fixed $r$. This includes empty and lower-dimensional domains.
2. **Theorem B: valid with the stated finiteness qualification.** On a nonempty domain and a finite upper-support direction, the algorithm returns a rational support value and rational attaining original atom with positive support at most $2r$. The operation count is $f(r)(n+m)^r$; bit work is polynomial for every fixed $r$. An empty domain has support $-\infty$, with no attaining atom; a negative unrestricted hypograph coefficient on a nonempty domain gives $+\infty$, with an explicit ray. The note explains these cases, so the qualification is a wording clarification, not a proof repair.
3. **Theorem C: valid.** Four independent resource equations, including conservation in their span, suffice for an eight-variable path graph hull with no arbitrary finite SDP lift. The maximum degree is exactly two. The projection is onto the ordinary compact exact-square $K(P_4)$, not onto its diagonal epigraph and not merely into a relaxation.
4. **Contribution: meaningful structural consequence, with established ingredients.** The existing repository kernel lemma already permits an arbitrary row matrix. Matching theory, low-order CP/DNN equality, simplex moments, fixed-dimensional quadratic face enumeration, and the positive-$P_4$ obstruction are prior ingredients. The useful new assembly is the general-rank bipartite support enumeration, the resulting rank-three guarantee and fixed-rank oracle, and the exact rank-four path transfer. External priority remains unresolved.
5. **Practical evidence: limited and correctly qualified.** An inherited two-row path witness separates the exact hull from full affine RLT/Shor intersected with the exact one-row hull. It is not a new rank-three strength certificate, a speed result, or a separation from that baseline further intersected with the old vertex-pair LP.

**The domain and the common-law reduction.** Write

\[
 P=\{u\in\mathbb R_+^n:Au=b\},\qquad
 A_{1,:}=\mathbf1^T,\quad b_1=1,
\]

where $A$ has its actual full row rank $r$. Thus $P\subseteq\Delta_{n-1}$ is compact. The retained graph is finite, simple, and bipartite; $L$ selects optional coordinates $t_i\leq u_i^2$. These are unrestricted downward hypographs. The implicit simplex bounds follow from the conservation row; arbitrary additional caps or inequalities are outside the theorem.

For a positive support $S$, inadmissibility means that **some independent vertex set** $I\subseteq S$ has dependent columns $A_I$. It is essential to test column independence, and to test all independent sets, rather than merely their cardinalities. Choose a nonzero $d\in\ker A$ supported on $I$. Its entries sum to zero, so both signs occur. Because every coordinate in $I$ is positive, both endpoint distances

\[
 a=\min_{d_i<0}\frac{u_i}{-d_i},\qquad
 c=\min_{d_i>0}\frac{u_i}{d_i}
\]

are strictly positive and finite. The points $u^+=u+ad$, $u^-=u-cd$ are nonnegative, preserve every equality, and each loses at least one positive coordinate. With $p=c/(a+c)$, their common law satisfies

\[
 p u^++(1-p)u^-=u,
\qquad
 p u^+(u^+)^T+(1-p)u^-(u^-)^T=uu^T+ac\,dd^T.
\]

Every observed edge has $d_i d_j=0$, since $I$ is independent. Thus one probability law preserves every mean and every retained product simultaneously. Every square mean increases by $ac d_i^2\geq0$. Recursing on both children terminates in finite depth because positive support strictly shrinks along every branch. The tree can be exponentially large; the construction and oracle below do not enumerate that tree.

If the final square means are $s_i\geq u_i^2\geq t_i$, give every terminal atom hypograph coordinate equal to its own square minus the same nonnegative amount $s_i-t_i$. Its coordinate is admissible pointwise, and its average is exactly $t_i$. This proves the required vector hull inclusion. A scalar improvement argument alone would not prove it. Exact squares and square epigraphs are not preserved by this split.

This proof is already present for arbitrary $A$ in `directions/row-coupling/note.md`, Section 1, Lemma 1 and Corollary 1, beginning at original lines 142 and 154. The new note correctly does not claim a new splitting mechanism. Its proof is self-contained and does not depend on accepting the pending forest follow-up.

**Local rank, bipartite matching, and enumeration.** Fix an admissible nonempty $S$, put $k=|S|$, and let $s=\operatorname{rank}A_S$. Every independent $I\subseteq S$ has independent columns, hence $|I|\leq s$. One bipartition class has at least $\lceil k/2\rceil$ vertices. Consequently

\[
 k\leq2s\leq2r,\qquad
 \dim P_S\leq k-s\leq s\leq r.
\]

Here $P_S=P\cap\{u_{V\setminus S}=0\}$. The dimension inequality uses the rank on $S$, not the global rank in place of it. It remains an upper bound when nonnegativity forces additional coordinates to zero. Empty slices are discarded. Repeated columns, tied row values, and zero entries in the additional rows cause no exception; the conservation row makes every single column nonzero.

For completeness, the matching/cover step works as follows. In a maximum bipartite matching $M$, start alternating paths at unmatched left vertices. The reached vertices $Z$ give the vertex cover $(X\setminus Z)\cup(Y\cap Z)$: an uncovered edge would propagate reachability, or violate the matching-edge reachability equivalence. No unmatched right vertex is reached, because that would give an augmenting path. Exactly one endpoint of every matched edge belongs to this cover, and no unmatched vertex belongs to it. It therefore has size $|M|$, and its complement is independent of size $k-|M|$. Conversely, any independent set contains at most one endpoint of each matched edge and at most all unmatched vertices. Hence

\[
 \alpha(G[S])=k-|M|.
\]

Take the matching edges, add an incident edge for each unmatched nonisolated vertex, and add a singleton for each isolated vertex. Unmatched vertices are pairwise nonadjacent, so the added edges are distinct and cannot be matching edges. This covers $S$ with exactly $k-|M|=\alpha(G[S])\leq s\leq r$ objects. Every edge or singleton contains at most one vertex of a maximum independent set, proving minimality. This is the classical bipartite matching/cover argument, not a new matching theorem.

There are $N=n+m$ available objects: one per vertex and one per edge. Enumerating all collections of at most $r$ distinct objects takes

\[
 \sum_{j=1}^{r}\binom Nj=O(N^r)
\]

for fixed $r$. Every admissible support is generated. The collections may repeat a union, but the proposed canonical test removes duplicates without sorting the global list: for each union $S$, minimize cover cardinality and then the ordered list of object IDs among covers with union exactly $S$. Such a cover can use only singletons and edges internal to $S$. Since $|S|\leq2r$, there are at most $2r+\binom{2r}{2}$ internal objects; exhaustive canonical testing costs only $f(r)$. Every minimum cover appears in the global enumeration, and exactly its canonical representative is emitted. This proves both completeness and uniqueness.

For $r\geq2$, an adjacency/object-ID table taking $O(n^2)$ work is within $O(N^r)$; induced-edge and internal-object tests then have bounded cost. For $r=1$, each generated set is a singleton or an input edge, and no table is needed. Admissibility requires at most $2^{2r}$ independent-set/rank tests on bounded matrices. This is a rational arithmetic/comparison bound, not a unit-cost bit bound on arbitrary-size labels. Label costs and rational arithmetic bit costs remain polynomial. For a forest, $m\leq n-1$, so $N=O(n)$ and the count becomes $O(n^r)$.

**Theorem A: vertices, simplex coverage, and both hull inclusions.** A feasible point is a vertex of $P_S$ exactly when the columns on its positive support are independent. Dependence gives a nonzero supported equality direction and a small feasible segment through the point. Conversely, independence makes the point the unique equality-feasible point on that coordinate face. A midpoint decomposition cannot introduce positive coordinates where the point is zero, so uniqueness proves extremality.

Enumerate every column subset of $S$ of size at most $s$, solve only when its columns are independent, and check all original rows and nonnegativity. This lists all vertices, including vertices supported on fewer than $s$ columns. It rejects inconsistent row restrictions and does not divide by a zero determinant. Since there are at most $2^{2r}$ candidate supports, the vertex count and the work per local slice are bounded by a function of $r$. A nonempty compact polytope has a vertex, so this step also detects empty slices.

Let $d=\dim P_S\leq r$. Carathéodory's theorem places every local point in the convex hull of at most $d+1$ vertices. Removing affine dependencies from a positive representation produces an affinely independent subset. Thus enumerating all affinely independent vertex subsets of size at most $d+1$, including singleton simplices, covers $P_S$. A disjoint triangulation is unnecessary. Coverage remains true for segments, points, tied coefficients, forced-zero coordinates, and slices whose dimension is less than $k-s$.

For each such simplex, let $V_a$ contain its vertices as columns, with at most $r+1\leq4$ columns. Use a symmetric block $W_a\succeq0$, $W_a\geq0$ entrywise, with

\[
 \sum_a\mathbf1^TW_a\mathbf1=1,\qquad
 x=\sum_aV_aW_a\mathbf1,
\]
\[
 z_{ij}=\sum_a(V_aW_aV_a^T)_{ij},\qquad
 t_i\leq\sum_a(V_aW_aV_a^T)_{ii}.
\]

For the forward inclusion, decompose each original atom by the common-law kernel argument. Every terminal atom is in a listed simplex and has barycentric vector $\beta\geq0$, $\mathbf1^T\beta=1$. Its mass $\lambda$ contributes $\lambda\beta\beta^T$. Sum contributions in each block. Means and all retained products match; the square hypograph inequalities hold by the established increase of square moments. Convex combinations of original atoms are handled by the same construction.

For the reverse inclusion, the established identity $\mathrm{DNN}_k=\mathrm{CP}_k$ for $k\leq4$ gives a finite factorization $W_a=\sum_jv_{aj}v_{aj}^T$, with $v_{aj}\geq0$. For every nonzero factor set

\[
 \lambda_{aj}=(\mathbf1^Tv_{aj})^2,\qquad
 \beta_{aj}=v_{aj}/(\mathbf1^Tv_{aj}),\qquad u_{aj}=V_a\beta_{aj}.
\]

The atoms lie in $P$; total mass is one; the displayed lift maps reproduce every mean, edge product, and upper square moment. Subtract the constant square surplus at every atom to reproduce $t$ exactly. Zero factors are ignored. A block of zero mass is zero because all its entries are nonnegative, so no division by zero or phantom zero-mass moment occurs. No rational CP factorization is needed: this is an existence proof over real numbers.

The normalized block set is compact: each entry lies in $[0,1]$, and there are finitely many closed blocks. Its moment image is compact. Adding the closed downward coordinate cone preserves closedness: along a convergent sum, take a convergent subsequence of the compact summands and then pass to the cone. Thus this is the ordinary hull, with finite mixtures, not merely its closure. If $P$ is empty, there are no simplices and the mass equation is infeasible.

The **total** size claim also holds. Each block has bounded order and is associated with a support of at most $2r$ original coordinates. It contributes only to those means, at most $\binom{2r}{2}$ retained products, and at most $2r$ selected squares. Each affected coordinate has only $O((r+1)^2)$ coefficients from that block. The mass row has boundedly many coefficients per block. Output coordinates and their identity coefficients contribute $O(n+m+|L|)=O(N)$. One must store these maps sparsely; materializing a separate dense $n\times n$ matrix for each block would defeat the stated count. With the specified sparse representation, variables, scalar constraints, PSD blocks, and nonzero coefficients are all $O(N^r)$, with constants depending on $r$.

For rational input, every local solve uses bounded-order minors of input matrices. Vertex coordinates, products of vertex coordinates, and all lift coefficients have polynomial encoding length for fixed $r$. Constructing the lift requires no conic feasibility solve, CP factorization, or numerical eigenvalue oracle. For real input, Theorem A is a finite real-coefficient representation statement; exact rational bit complexity is asserted only for rational data.

The original local source is `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`: local PDF p.3, Proposition 1; p.4, Proposition 2 and Theorem 3; p.5, Corollary 4; and p.9, Theorem 7. The last theorem already assembles low-dimensional simplex lifts over a polytope cover. The corresponding extracted pages are in `source-text/`. These sources establish the CP/DNN and simplex machinery used here. The meaningful extra input is the bounded-dimensional support cover of a domain whose original affine dimension can be arbitrarily large.

**Theorem B: finite upper support, stationary systems, and singular faces.** On nonempty $P$, a negative coefficient $e_i$ on unrestricted $t_i\leq u_i^2$ makes upper support infinite: fix any feasible $u$, keep all other coordinates fixed, and send $t_i$ to $-\infty$. If every $e_i\geq0$, choosing $t_i=u_i^2$ attains the maximum over $t$, leaving the compact quadratic problem

\[
 \max_{u\in P}F(u),\qquad
 F(u)=c^Tu+\sum_{ij\in E}d_{ij}u_iu_j+\sum_{i\in L}e_iu_i^2.
\]

Use symmetric $Q$, so an off-diagonal product coefficient $d_{ij}$ contributes $Q_{ij}=Q_{ji}=d_{ij}/2$. The kernel law preserves the linear and edge terms and increases the nonnegatively weighted squares. Its expected terminal objective is at least its initial value, so some terminal atom is at least as good. In particular a global maximizer can be chosen in a generated admissible slice. This does not require CP/DNN equality or $r\leq3$.

On one such $P_S$, enumerate all nonempty coordinate supports $T\subseteq S$. Select a full row basis $B$ of $A_T$ and corresponding right side $h$. Any dependency in the full rows must also hold for their right sides; otherwise reject the support. Equivalently, solve using $B,h$ and reject every candidate failing any original row, as the author checker does. Solve the bordered system

\[
 \begin{pmatrix}2Q_T&-B^T\\ B&0\end{pmatrix}
 \binom{u_T}{\lambda}=\binom{-c_T}{h}.
\]

Skip singular systems. Keep only nonnegative candidates satisfying every original equality. Values at such candidates cannot exceed the actual maximum because each candidate is feasible. It remains to show that this restricted list contains a maximum; neither convexity nor a nonsingularity assumption on $Q_T$ can be imposed.

Choose a global maximizer on this slice having the smallest number of positive coordinates, and let $T$ be exactly those coordinates. Strict positivity permits all sufficiently small directions in $\ker B$. First-order stationarity therefore gives $2Q_Tu_T+c_T=B^T\lambda$. If the bordered matrix were singular, a nonzero null pair $(v,\mu)$ would satisfy

\[
 Bv=0,\qquad 2Q_Tv=B^T\mu.
\]

Necessarily $v\ne0$, because $B$ has full row rank and hence $B^T$ is injective. All rows of $A_T$, including conservation, are in the span of $B$, so $\mathbf1^Tv=0$. Thus $v$ has both signs. Stationarity gives $(2Q_Tu_T+c_T)^Tv=0$, and the null relation gives $v^TQ_Tv=0$. Expanding the quadratic shows that $F(u_T+\tau v)$ is constant for every real $\tau$. The maximal nonnegative interval has finite endpoints, and an endpoint loses a positive coordinate while preserving all equations and the maximum. This contradicts minimum positive support. The bordered system at this maximizer is therefore nonsingular, and the enumeration includes it.

This argument also covers flat objectives, flat ridges, singular restricted Hessians, and zero-dimensional faces. In a zero-dimensional face $B$ has full column rank as well, so the same bordered argument gives nonsingularity without a curvature condition. Nonminimal faces may have singular bordered matrices and may safely be skipped. Inactive nonnegativity KKT signs and second-order tests are unnecessary because the list contains a global maximizer and every compared point is feasible.

Every system has order $|T|+\operatorname{rank}A_T\leq3r$, and the number of faces per generated support is bounded by $2^{2r}$. Fixed-size rational elimination, objective evaluation, and comparison take $f(r)$ operations per support. Input edge coefficients can be indexed along with the graph; reading input and constructing the table are within the earlier budget. The algorithm keeps only a current best value, so it never multiplies denominators across all candidates. Determinants of bounded order, rational sums of bounded length, and comparisons by cross multiplication have polynomial bit length for fixed $r$. A rational attaining $u$ follows from a nonsingular rational system; set $t_i=u_i^2$ to return an original atom. Empty $P$ is detected by the vertex enumeration and has no atom.

The result is XP in resource rank: the exponent of $n+m$ grows with $r$. It validates a supplied rational affine inequality and returns an attaining counterexample when finite support exceeds its right side. It does not select a separating normal for a supplied point, solve an exact fixed-mean envelope problem, or solve the SDP exactly. The full support family describes the closed hull, but that fact does not turn one support-oracle call into exact point separation. Optimization can remain easy at a fixed rank even where a finite SDP lift is impossible.

Fixed-dimensional face enumeration is established. `literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf`, local p.1, Introduction, explicitly credits that fact; local p.4, Theorem 1, gives an $O(n^2)$ forest algorithm over a **box**. Its domain and arbitrary diagonal signs differ from the present nonnegative equality slice and restricted support directions. `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and signed Corollary 1b, already establish fixed-linking-row star support tractability by a different argument, without a finite conic hull claim. The parent should not claim the first forest or star optimization algorithm. Its general bipartite rank-sensitive reduction and rational original optimizer are the concrete statement reviewed here.

**Theorem C: exact rank and exact compact image.** Index the variables in path order

\[
 p_1,q_1,p_2,q_2,p_3,q_3,p_4,q_4
\]

and impose $p_i+q_i=1/4$, $i=1,\ldots,4$. The four pair rows have disjoint nonempty supports and are linearly independent. Their sum is conservation with right side one. Replacing one pair row by this sum is an invertible row transformation, so the matrix can have conservation as its first row while retaining **rank four**. There is no fifth independent row.

The retained edges are all four pair edges and the three bridges $q_i p_{i+1}$. In the displayed order these are exactly seven consecutive edges: the graph is a connected eight-vertex path, bipartite, with endpoint degree one and all other degrees two. No square coordinate is retained in the parent hull.

The linear map to compact path moments is

\[
 m_i=4p_i,\qquad Y_{ii}=4p_i-16z_{p_iq_i},
\qquad Y_{i,i+1}=4p_{i+1}-16z_{q_ip_{i+1}}.
\]

On every generating parent atom, $q_i=1/4-p_i$ and $v_i=4p_i\in[0,1]$, so these coordinates equal $v_i,v_i^2,v_iv_{i+1}$. Conversely, for **every** $v\in[0,1]^4$, setting $p_i=v_i/4$, $q_i=(1-v_i)/4$ is feasible and maps to that exact generating moment vector. Both inclusions hold atom by atom, including cube endpoints. Linear maps commute with ordinary finite convex hulls, proving

\[
 T\bigl(\operatorname{conv}\{(p,q,z(p,q))\}\bigr)
 =\operatorname{conv}\{(v,(v_i^2),(v_iv_{i+1})):v\in[0,1]^4\}
 =K(P_4).
\]

This is a compact ordinary hull. There is no projection closure, additional diagonal slack, or unspecified nonedge product. The atomwise surjectivity and commutation with ordinary convex hulls are sufficient for Theorem C.

The imported scientific contract is the compact-$K(P_4)$ conclusion in `directions/positive-tree-lifts/note.md`, SHA-256 `b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db`, its opening result and “Transfer to the positive path hull.” That exact version has the complete independent reviews `reviews/positive-path-transfer-r1/review.md` and `reviews/positive-path-full-r2/review.md`, which state the same hash and include the compact hull. In particular the latter's “Closed homogenization and duality,” original lines 204–230, explicitly verifies arbitrary finite auxiliary dimensions, real lift coefficients, and finite PSD products, and concludes that $K(P_4)$ has no lift.

I checked that this contract uses the compact exact-square definition from `paper-box-quadratic-hulls/sections/07-graphs.tex`, beginning at line 13. The imported argument first excludes the positive-diagonal coefficient cone using the established all-power and field transfer result. The closed homogenization has the full diagonal recession cone at height zero, as required by `sections/06-representability.tex`, Lemma `repr:normalization` and equation `repr:duals`; it does not silently use an unclosed cone. A lift for compact $K$ would lift $K+D=H$, so the no-lift conclusion for $H(P_4)$ implies it for $K(P_4)$. The relevant original general machinery is `literature/papers/bodirsky2026-spectrahedral-shadows-and-completely-positive/original.pdf`, Theorem 3.7, local p.11; Proposition 3.11, p.12; and Remark 3.17, p.14. These provide the separation/transfer and closed-cone duality framework, not by themselves the sparse path result.

This review imports that already reviewed theorem; it does not invent or rerun a new all-power proof. Non-SPN status, CP/DNN failure at order five, or failure of a particular SDP-RLT formulation would each be insufficient to exclude arbitrary lifts. The imported compact obstruction is stronger. If the parent hull had any finite SDP lift, its exact linear image would have one, contradicting that obstruction. This proves Theorem C. The rank-three range is therefore sharp as a **universal** guarantee. No assertion says every rank-four instance is nonrepresentable.

The entire eight-coordinate support is admissible: an independent set cannot contain both endpoints of any pair edge, and columns chosen from different pairs are independent. The local slice has dimension four. This is consistent with the support bound and explains why the rank-three simplex proof no longer applies. It is not the proof of nonrepresentability.

**Strong-baseline validation and its limits.** A suitable general first-level baseline uses a full symmetric moment matrix $X\succeq0$, $X\geq0$, $X\mathbf1=x$, and $AX=bx^T$, together with $Ax=b$. The Shor matrix follows by congruence from $X$ and conservation. This includes all multiplied equality rows and all nonedge moments; checking only observed-edge McCormick inequalities would be too weak.

It also includes products of all valid affine nonnegative factors on the equality slice. Indeed, LP duality writes any such factor, modulo the equality rows, as $s^Tu+\delta$ with $s\geq0$, $\delta\geq0$. Conservation absorbs $\delta$ into a nonnegative coordinate coefficient vector. Equality factors and their products with affine functions evaluate to zero under the moment equations. Products of the resulting nonnegative coordinate representatives evaluate to $p^TXw\geq0$. This proof works on boundary-only feasible domains; it does not require a strictly positive feasible point. It describes degree-two affine RLT, not an unlimited higher-degree hierarchy.

The stronger established comparison also intersects this baseline with the **entire exact one-row graph hull**. On a bipartite graph that hull is represented by $x,z\geq0$, conservation, and

\[
 M_G(x,z)=\operatorname{Diag}(x)-\sum_{ij\in E}z_{ij}(e_i+e_j)(e_i+e_j)^T\succeq0.
\]

To check the contract, one-row kernel splitting leaves edge/vertex atoms. Their CP order-two blocks give nonnegative allocations $d_i^e,d_j^e$ with $d_i^ed_j^e\geq z_e^2$ and budgets $\sum_{e\ni i}(d_i^e+z_e)\leq x_i$. Summing sign-changed blocks gives $M_G\succeq0$. Conversely on each positive-edge component a minimum-eigenvalue vector of this symmetric Z-matrix can be chosen strictly positive. With eigenvalue $\lambda\geq0$, allocations $d_i^{ij}=z_{ij}p_j/p_i$ meet both product and budget conditions. Isolates need no division. The resulting law has diagonal means $x_i-\sum_{e\ni i}z_e$, so selected square hypographs add exactly $t_i\leq x_i-\sum_{e\ni i}z_e$. This reconstructs the baseline used here.

I independently verified the inherited connected six-variable path witness from `directions/row-coupling-strength-r2/note.md` and `directions/two-row-path-followup/review.md`, formulas (F14)–(F20). In zero-based labels it uses path $1-2-3-4-0-5$, row $q=(-4,-2,-1,3,4,0)$, and valid inequality

\[
 12z_{23}+16z_{40}-3z_{12}-9z_{34}\leq8x_0+3x_2.
\]

The witness is $X'=(999/1000)\operatorname{diag}(N/25000,0)+(1/1000)hh^T$, $h=\mathbf1/6$, with the exact $N$ reproduced in `independent_check.py`. The independent checker verified every principal minor of $X'$, its $7\times7$ Shor matrix, and $M_G$: **253 exact minors** in total. It checked every moment row, nonnegative entries with minimum $1/36000$, and the exact strict violation **$217181/28125000$**. It independently enumerated all seven row vertices and checked the 49 polarized vertex-pair slacks of the displayed valid cut. Those nonnegative slacks prove validity for the entire row polytope. The exact quadratic maximum of the cut residual was independently computed as zero. All calculations used `Fraction`, without tolerances or a conic solver.

Thus the complete exact construction includes a proven strict improvement over full affine RLT/Shor plus the exact one-row hull on an existing rank-two path instance, including optional square hypographs. For the latter, take $t_i=X'_{ii}\leq x_i-\sum_{e\ni i}z_e$, using nonnegativity and row sums. This evidence is inherited and credited. The same vertex-pair certificate means a cheaper old LP already supplies this particular cut. Neither the parent note nor this review establishes a gap from the baseline further intersected with that LP, or a new strict gap specific to rank three.

The exact one-row baseline and vertex-coordinate certificates have clear antecedents. `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf`, local p.3, Observation 2, and p.4, equation $3$, already reduce simplex support/envelope calculations to clique faces. A scalar theorem applied to all support directions can already imply a joint hull consequence; “joint” alone is not a novelty distinction. `literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf`, local pp.1–2 / printed pp.533–534, Theorem 1 and its proof, supplies the classical nonedge endpoint shift. `literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf`, local p.3 / printed p.647, Lemma 1, gives the established entrywise vertex-pair copositivity certificate and credits earlier simplicial work. These inspected results do not supply the arbitrary resource-rank consequence by themselves.

`literature/papers/burer2009-on-the-copositive-representation-of/original.pdf`, local pp.4–5, Proposition 2.1, and p.6, Corollary 2.5, already establish the bounded nonnegative-equality CP moment framework. Inserting mean row equations alone does not establish atomwise feasibility or make its large CP cone tractable. The small-dimensional support cover is the additional work here. `literature/papers/burer2025-on-the-semidefinite-representability-of/original.pdf`, abstract/local p.1 and its finite-relaxation discussion, distinguishes low-dimensional tightness of a specified SDP from its failure at dimension four; it is not a source for arbitrary finite-lift impossibility. The new note correctly relies on the reviewed positive-path theorem for that stronger conclusion.

These are focused comparisons to actual local primary texts, not proof that no local or external theorem already implies the new assembly. I found no conflicting statement in the inspected sources. I make no external-priority claim and performed no external search.

**Checker audit and actual targeted evidence.** The frozen author checker uses only standard-library exact arithmetic, writes `checks.json` beside itself, and pins the imported positive-path note hash. Its original `ROOT=HERE.parents[2]` expects the repository-shaped directory hierarchy. I replayed an unchanged copy in an isolated repository-shaped subtree under this assigned review directory, with the frozen obstruction note at its expected relative path. Thus it did not overwrite author files or frozen inputs. The generated JSON is byte-identical to the frozen `checks.json`.

The replay reproduced all reported author diagnostics: 512 graphs on the fixed $3+3$ bipartition; 30,455 covered supports; 1,067 admissible-rank tests; 64 rank-three cube moment reconstructions; 14 support comparisons; and 81 rank-four projection points with maximum degree two. The claims in the author's `commands.md` agree with the code and replay. Its qualification about a fixed balanced partition is correct.

The checker is diagnostic rather than a complete implementation of A or B. Its cover test uses a dictionary to compare union/minimum-cover sizes; it does not implement or benchmark the proposed per-support canonical enumeration. The cube test uses an explicit tetrahedral cover, not arbitrary degenerate polytope construction. The full-variable and box-parameter support routines both use stationary face enumeration, so their agreement does not independently prove singular-skip completeness. The imported hash and grid do not prove nonrepresentability. None of these limitations invalidates the mathematical proof, but the finite results must not be presented as universal certification, independent review, or novelty evidence.

The separately authored `independent_check.py` imports no author code and uses only the standard library. Its successful output is `independent-checks.json`:

- 50 arbitrary-row kernel cases at ranks one through five, producing 455 terminal atoms, with exact means, row equations, all retained products, square increases, and hypograph-surplus recovery.
- 3,024 support checks across 12 graphs and four rank budgets, including isolated vertices, repeated columns, redundant local rows, and cycles; 2,027 unique canonical emissions agreed with the minimum-cover criterion.
- Twelve analytically known pair-slice quadratic objectives, including flat objectives; 220 singular faces safely skipped; 24 comparisons of full versus admissible-support optimization; explicit empty and forced-zero singleton domains. Full $2r$-coordinate stationary cases were exercised through rank four; this is diagnostic evidence, not a new theorem promoted by this review.
- Independent small-simplex searches on a rank-three cube slice, exact moment reconstruction, nonzero and zero CP factors, zero-mass handling, and constant downward surplus.
- The complete inherited strong-baseline check described above.
- Eleven exact polynomial coefficient identities for the rank-four atom map, pair equations, squares, and bridge products, rather than merely a projection grid; exact equality rank, admissibility, and maximum degree checks.

The commands actually run and their outcomes, including unsuccessful discovery commands and truncated displays, are recorded in `commands.md`; the nine successful targeted original-PDF extraction commands are also recorded verbatim in `source-extraction-log.json`. The two substantive execution commands were the isolated author replay and `python3 -B .../independent_check.py`, both exiting zero. No project-wide verification or CI checks were run or inspected. No network, download, install, other-project read, solver integration, commit, or child agent was used. All writes were inside this assigned directory.

**Corrections, practical limits, and recommendation.** No mathematical correction is required for this snapshot. Two small editorial refinements would help: make the “attaining atom” phrase in B explicitly conditional on finite support over nonempty $P$, and cite Anstreicher–Burer Theorem 7, local p.9, alongside its simplex statements when crediting the assembled cover formulation. Both are already supported by the surrounding note and do not block acceptance.

The result does not authorize arbitrary caps, new inequalities, integrality, exact squares, or square epigraphs. Such restrictions can block endpoint support loss or reverse the favorable diagonal direction. Intersecting the exact relaxed hull with those restrictions afterward is a valid relaxation when the restrictions themselves are valid, but does not establish the hull of the restricted nonlinear domain. Rank must include conservation and use the actual full equality rank. At fixed rank greater than three, the support oracle survives but the universal finite-SDP conclusion does not.

The word “cheap” needs restraint. Constant order-three/four PSD blocks are useful, and total sparse size is genuinely controlled. However $O((n+m)^3)$ output and the constants from redundant simplex covers can be large. The older one-row SOCP and vertex-pair LP can be cheaper useful additions. No implementation timing, cut-selection policy, average gap, or benefit per unit of solver time was established. The useful recommendation is a structural exactness result and a small rational cut-validation mechanism on selected low-rank allocation blocks, with empirical usefulness still to be tested separately if authorized.

I recommend accepting A–C as mathematically valid within their stated scope once the parent confirms the required independent whole-claim review coverage of this exact version. Retain the prior attributions, the compact-$K(P_4)$ dependency, the practical limits, and the unresolved priority statement. Do not count the author, the author checker, or this single report twice. No additional scientific result invented during this review is proposed for promotion; any such extension would require two other reviewers.
