**Recommendation: accept the complete frozen mathematical claim, within its stated projection and scope. No blocking mathematical correction was found.** The new six-coordinate path witness passes the intersection of full original-coordinate Shor, every valid affine degree-two RLT product, every affine resource multiplier, and the classical row-vertex-pair LP. The same full second-moment matrix serves the first and second lifts. The retained means and edges also belong to the entire separate one-row graph hull. The displayed valid inequality strictly separates the witness.

This is one OTHER whole-claim review. The author, author checker, accepted-oracle replay, parent checks, and the two older forest reviews supply no additional independent approval of this new witness. Promotion requires the parent's separate accounting of the other complete independent review. I did not read the parallel fresh review. External priority and practical performance remain unresolved.

**Reviewed bytes and independence.** The target is the entire authored `research-20261026-joint-convexification/directions/forest-combined-baseline/note.md`, SHA256 `53c0476a6cafb50842d28280dcc304aae9960313091cd0a0b220cc974e345712`. Its checker has SHA256 `bfb998b7edcb34ff2639f0a9709e61cb5a5e4b5beed53ec4406d33f688e31c89`. I verified all 13 artifacts against `final-seal.json`, copied the seal itself and all six manifest-declared inputs, and froze their bytes in [freeze-manifest.json](freeze-manifest.json). These are 20 files, including the review brief, both saved exact outputs, both manifests and all numerical-discovery artifacts. The seal's provisional status is an author handoff, not an independent verdict.

I reconstructed the complete mathematical argument before opening either earlier forest reviewer verdict. The checkpoint is [independent-proof.md](independent-proof.md), SHA256 `8a8459a0c72c8ca6aff39c19e7aa8eb2d7f815110f115f9a7ef595aa968ab279`. [independence-receipt.json](independence-receipt.json) seals that proof, the independent checker and its output at `2026-10-26T23:58:59.376250+00:00`. I had already read the new author's checker and the new note's summaries of earlier concerns; independence here means reconstruction of the mathematics without other reviewers' proofs or verdicts, not blindness to those summaries. My independent checker imports no author/reviewer implementation and uses only standard-library exact fractions. I subsequently inspected the frozen older verdicts, the accepted source report and oracle, and retained original papers. No fresh parallel review was consulted.

All paths in this review are relative to `/home/sgusev/repo/minlp-notes` unless linked otherwise. Every write is inside this assigned review directory. Existing author, source, review and coordination files were read only.

**Claim-by-claim verdicts.** Equation numbers refer to the frozen new note.

1. Domain, complete vertex list (12), actual row rank two, affine dimension four and compact ordinary hull (1): correct.
2. The general sufficient common certificate (8)–(11), including constant and linear terms, all affine products and all affine row multipliers: correct.
3. Literal positive-definite matrix (13), full moment construction, every displayed mean/product, all full moment entries, rank five and kernel `span(q)`: correct.
4. All fifteen classical pair-LP weights are positive, normalized and reproduce the same six means and the same entire full matrix, not merely separate edge lifts: correct.
5. Explicit one-row law, positive margins (15), every mean and path edge, and the positive-definite one-row matrix (4): correct. The law is separate from the two-row law and the full unobserved moment lift.
6. Common-law support reduction, all 43 terminal supports, all 19 nonempty slices, all slice minima and all 55 candidate occurrences: correct. I also optimized over all 31 nonempty faces of the full five-vertex simplex independently of the support reduction.
7. Singular/affine/constant quadratic rules, segment and triangle boundaries, rational attaining atom (18), and exact minimum (17): correct.
8. Inequality (6), strict value and gap (7), and strictness over the intersection even with the entire one-row graph hull: correct.
9. Rational encoding and the inherited sparse quadratic-size forest construction/oracle: correct under the stated rational-input and sparse-representation assumptions. This fixed certificate needs no SDP, CP-factorization or numerical optimization oracle.
10. The old row-strength witness is removed by the vertex-pair LP and cannot establish the current comparison. The reused fan/DNN matrix, parent-supplied barycentric route and new projection-specific consequence are distinguished correctly.
11. Discovery, refinement and rejected roundings are reproducibility aids. They are not validity, completeness, optimal-direction or performance certificates.
12. No universal-forest strictness, irreducibility, extra-square/hypograph extension, generic new QP principle, normalized efficacy, speed or external-priority conclusion is proved. The note keeps those limits explicit.

**Complete reconstruction of the domain and lifts.** Write
\[
q=(-4,-9,-2,-10,9,-1)^T,\quad
P=\{u\geq0:\mathbf1^Tu=1,\ q^Tu=0\},\quad
E=\{01,12,23,34,45\}.
\]
The result retains all six means and these five exact products, and retains no squares, square hypographs or other nonlinear coordinates. Since only `q_4` is positive, a feasible point has `u_4>0` and at least one other positive coordinate. For `i != 4`, define
\[
v(i)_i=\frac9{9-q_i},\qquad v(i)_4=\frac{-q_i}{9-q_i},
\]
with the other coordinates zero. Both rows hold. The two supported columns of `[1^T;q^T]` are independent, so each point is extreme. Conversely, for every feasible `u`,
\[
\beta_i=\frac{9-q_i}{9}u_i\geq0,\qquad
\sum_{i\ne4}\beta_i=1,\qquad u=\sum_{i\ne4}\beta_i v(i).
\]
The sum identity uses `sum_{i!=4} q_i u_i=-9u_4`, and the coordinate-4 identity follows from the same equality. Thus there are exactly five vertices. In the note's column order `(3,5,0,1,2)` their matrix is
\[
V=\begin{pmatrix}
0&0&9/13&0&0\\
0&0&0&1/2&0\\
0&0&0&0&9/11\\
9/19&0&0&0&0\\
10/19&1/10&4/13&1/2&2/11\\
0&9/10&0&0&0
\end{pmatrix}.
\]
The five negative-quality rows form an invertible diagonal matrix after reordering. The five vertices are therefore linearly and affinely independent, and `P` is a four-dimensional simplex. The two original rows are independent because `q` is not constant; their actual rank is two. There are positive feasible points, for example an average of the five vertices, so the affine dimension is exactly four rather than only an upper bound.

The domain is a closed subset of the unit simplex and hence compact. Its mean/product graph is a continuous image of that compact set. Caratheodory's finite bound represents its convex hull by a continuous image of a finite product with a compact weight simplex. Consequently the ordinary convex hull `H` is compact and closed. No closure convention is being used to insert the witness or lose boundary atoms.

Now let `R=R^T` be entrywise nonnegative and PSD, with `1^T R1=1`, and use actual feasible vertex columns. Set
\[
x=VR\mathbf1,\qquad X=VRV^T.
\]
The vector `R1` is nonnegative and normalized, so `x` is row feasible. Since `V^T1=1` and `V^Tq=0`,
\[
X\mathbf1=x,\quad Xq=0,\qquad
\begin{pmatrix}1&x^T\\x&X\end{pmatrix}
=\begin{pmatrix}\mathbf1^T\\V\end{pmatrix}
R\begin{pmatrix}\mathbf1&V^T\end{pmatrix}\succeq0.
\]
This is the full original-coordinate Shor matrix, with every diagonal and nonedge included.

For arbitrary affine factors `ell(u)=alpha+beta^T u` and `k(u)=gamma+delta^T u`, let `a=alpha 1+V^T beta`, `b=gamma 1+V^T delta`. Expand every term:
\[
\begin{split}
a^TRb
&=\alpha\gamma\,\mathbf1^TR\mathbf1
 +\alpha\,\mathbf1^TRV^T\delta
 +\gamma\,\beta^TVR\mathbf1+\beta^TVRV^T\delta\\
&=\alpha\gamma+\alpha\delta^Tx+\gamma\beta^Tx+\beta^TX\delta
=\mathcal L(\ell k).
\end{split}
\]
If the factors are valid nonnegative affine functions on `P`, then `a,b>=0`, so the last quantity is nonnegative by entrywise nonnegativity of `R`. This covers the infinite all-affine family, including factors valid only after both rows are imposed. For a resource identity, its evaluation vector is identically zero; its product with any affine function has zero evaluation, with no sign restriction on that multiplier. The constant-one multiplier includes the original row identities. The more general `q^Tu=theta` statement also works because `V^Tq=theta 1` gives `Xq=theta x` and the centered resource evaluation vector is zero. The 144 coordinate tight-bound checks in the author output are examples, not the proof of this family.

For the classical vertex-pair LP set `lambda_aa=R_aa`, `lambda_ab=2R_ab` for `a<b`. Their sum is one. The mean coefficient of column `a` is `R_aa+sum_{b!=a}R_ab`, and their polarized product sum is `VRV^T` entry by entry. This proves simultaneous feasibility on every full moment coordinate. For a true atom `u=V beta`, the same expansion uses `beta_a^2` and `2 beta_a beta_b`; averaging over atoms proves `H` is contained in the LP. Its pair products are polarized cross products; one must not replace them by the actual products at the pair midpoint. The argument makes no such replacement.

For the literal certificate use
\[
B=\begin{pmatrix}
52&220&4&4&88\\220&1632&880&16&16\\
4&880&1632&880&16\\4&16&880&1632&880\\
88&16&16&880&832
\end{pmatrix},\qquad R=B/11788.
\]
The entry sum is 11788 and every entry is positive. Recursive exact determinants give the leading minors
\[
52,\quad36464,\quad20763136,\quad5588111360,\quad164259692544.
\]
Sylvester's criterion proves positive definiteness, including the last pivot; the proof does not rely on numerical eigenvalues. The fifteen pair weights, in lexicographic upper-triangular order `00,01,02,03,04,11,12,13,14,22,23,24,33,34,44`, have numerators
\[
(52,440,8,8,176,1632,1760,32,32,1632,1760,32,1632,1760,832)
\]
over 11788. They are all positive and sum to one.

The complete matrix is defined by `X=VBV^T/11788`. This single exact expression specifies all 21 independent entries; [independent-output.json](independent-output.json) lists all 36 ordered entries. My checker summed the pair formula on every entry and found precisely this matrix and the same six means. It also checked the full Shor congruence entry by entry. The retained data are exactly
\[
x=\left(\frac{7677}{38311},\frac{853}{5894},\frac{4122}{32417},
\frac{828}{55993},\frac{12087326}{40034995},\frac{6219}{29470}\right),
\]
\[
z=\left(\frac{990}{38311},\frac{90}{2947},\frac{162}{55993},
\frac{38124}{13830271},\frac{1224108}{28596425}\right).
\]
Each row of `V` is nonzero and nonnegative, so entrywise positivity of `B` proves every `X_ij>0`, not just the observed products. Positive definiteness of `R` and rank five of `V` give rank five of `X`. Its one-dimensional kernel contains the nonzero vector `q`, hence is exactly `span(q)`. These statements do not weaken the full PSD requirement to edgewise PSD conditions.

**Entire one-row baseline and its precise scope.** Let `delta_i=x_i-2 sum_{e incident to i}z_e`. The independently computed margins, in original coordinate order, are
\[
\left(\frac{5697}{38311},\frac{2449}{76622},\frac{37134}{615923},
\frac{48240}{13830271},\frac{801715042}{3803324525},
\frac{50210091}{400349950}\right)>0.
\]
Put mass `delta_i` at `e_i` and mass `4z_ij` at `(e_i+e_j)/2`. There are eleven atoms. Their total mass is
`sum_i delta_i+4 sum_E z=1`, their coordinate-i mean is
`delta_i+2 sum_{e incident to i}z_e=x_i`, and only the atom for edge `ij` contributes to that observed product, with value `4z_ij*(1/4)=z_ij`. This is an explicit law in the complete one-row graph hull, not a check of a necessary relaxation. Its one-row matrix also satisfies
\[
M=\operatorname{Diag}(x)-\sum_Ez_{ij}(e_i+e_j)(e_i+e_j)^T
=\operatorname{Diag}(\delta)+\sum_Ez_{ij}(e_i-e_j)(e_i-e_j)^T\succ0.
\]

For completeness, the general one-row equivalence used in the note can be reconstructed without this witness's strict margins. On a triangle-free graph, one-row splitting on a nonedge preserves all means/edges and leaves only unit/edge atoms. An edge law has an order-two nonnegative PSD block with off-diagonal `z_ij` and diagonals `d_i^e,d_j^e`, with endpoint budgets `sum_e(d_i^e+z_e)<=x_i`. Sign-flipping its off-diagonal and summing with leftover unit masses proves necessity of `M>=0`. Conversely, in each connected positive-z component a minimum-eigenvalue eigenvector of the symmetric Z-matrix `M` can be chosen nonnegative by absolute values in its Rayleigh quotient. Connectivity forces it strictly positive. For `Mp=lambda p`, `lambda>=0`, set `d_i^{ij}=z_ij p_j/p_i`; the product of the edge diagonals is `z_ij^2` and their sums obey the budgets by the eigenvector equation. Order-two CP normalization then gives a law. Zero edges and isolated coordinates use no division, and `lambda=0` is allowed. This proves the equivalence with the necessary nonnegative `x,z` and conservation conditions, which hold in the stated baseline.

The displayed eleven-atom law is not asserted to satisfy `q^Tu=0` atomwise. In fact its unit atoms do not. Nor does it reproduce all unobserved entries of `X`; its nonedge products are zero while `X` has positive nonedges. The baseline requires only a separate one-row graph law tied on all six means and five edges. Requiring a common full one-row moment law with the quality row atomwise would be a different, stronger condition. No square or hypograph coordinate is retained in this comparison.

**Independent complete proof of the cut.** The original-coordinate objective is
\[
L(u)=89u_0+218u_1+164u_2+70u_5
-382u_0u_1-715u_1u_2-1000u_2u_3+1000u_3u_4-134u_4u_5.
\]
Suppose the positive support of an atom contains an independent triple `I`. The restricted two-row matrix has a nonzero kernel direction `d`, extended by zero elsewhere. Its coordinates sum to zero, so it has both signs. The positive finite endpoint steps
\[
a=\min_{d_i<0}u_i/(-d_i),\qquad b=\min_{d_i>0}u_i/d_i
\]
give feasible points `u+=u+ad`, `u-=u-bd`. Each loses a positive supported coordinate. With probabilities `b/(a+b)`, `a/(a+b)`, the mean is `u` and
\[
\mathbb E[U_iU_j]=u_iu_j+ab\,d_i d_j=u_iu_j\quad(ij\in E).
\]
The last equality follows from independence of `I`. Thus the same split preserves all six means and the entire five-product vector in expectation, not separate laws for separate products. Recursing along every branch terminates by strict support decrease. At least one terminal atom has objective at most that of the starting atom. A global minimum therefore occurs on a support with no independent triple. Exact squares are not preserved by this argument and are not part of the claim.

Every forest on at least five vertices has an independent triple, because its bipartition has a color class of size at least three. Allowed triples contain an edge. The only four-vertex induced forests without an independent triple are `P4` and `2K2`, each the endpoint union of two disjoint edges. Thus singletons, all pairs, edge-plus-vertex triples and disjoint-edge unions give the complete family. For this six-path there are 6 singletons, 15 pairs, 16 triples and 6 four-supports, totaling 43. The triple count is `5*(6-2)-4=16`; the four-support count is `binom(5,2)-4=6`. All qualities are distinct, so there is no extra equal-quality independent-pair degeneracy. A row slice is nonempty exactly when it contains coordinate 4 and some other coordinate. Exactly five pairs, nine triples and five four-supports survive, totaling 19.

Each such slice is the simplex on `v(i)` for its negative-quality coordinates, with at most three vertices. Here is my complete exact table, including the number of candidate occurrences on each slice. These values were independently recomputed, not copied from an accepted oracle output.

| Support | Minimum of L | Candidates |
|---|---:|---:|
| 0,1,3,4 | 4291067/89388 | 4 |
| 0,1,4 | 4291067/89388 | 3 |
| 0,1,4,5 | 4531855/94509 | 6 |
| 0,3,4 | 801/13 | 2 |
| 0,4 | 801/13 | 1 |
| 0,4,5 | 42573/871 | 3 |
| 1,2,3,4 | 27138359/566280 | 6 |
| 1,2,4 | 27138359/566280 | 3 |
| 1,2,4,5 | 27138359/566280 | 5 |
| 1,3,4 | 109 | 2 |
| 1,4 | 109 | 1 |
| 1,4,5 | 2547/50 | 2 |
| 2,3,4 | 132117/2750 | 3 |
| 2,3,4,5 | 5414975/112914 | 6 |
| 2,4 | 1476/11 | 1 |
| 2,4,5 | 2547/50 | 2 |
| 3,4 | 90000/361 | 1 |
| 3,4,5 | 5414975/112914 | 3 |
| 4,5 | 2547/50 | 1 |

The enumeration is complete for the following exact reason. For edge coefficients `c`, define the symmetric polar form `C(r,s)=sum_E c_ij(r_i s_j+r_j s_i)` and let `a=(89,218,164,0,0,70)`. On an edge `u=v+td`, the derivative is `a^T d+C(v,d)+t C(d,d)`. Evaluate both endpoints and, when `C(d,d)!=0`, its stationary point if strictly between them. If that coefficient vanishes the function is affine, so endpoints suffice, including the constant case.

On a triangle `u=v+sd+te`, the tangent Hessian has entries `C(d,d),C(d,e),C(e,e)` and the initial gradient is `(a^T d+C(v,d),a^T e+C(v,e))`. Evaluate the feasible stationary point obtained by exact inversion when the Hessian is nonsingular, in addition to the boundary candidates. An interior minimum must be stationary. If its Hessian is singular, a nonzero kernel vector gives a line along which the value is constant at that stationary point. This line reaches the compact triangle's boundary and preserves the minimum. If there is no stationary point, there is no interior minimum. Thus singular, affine and constant restrictions require no missing interior candidate. Feasible stationary saddles or maxima can be included harmlessly because every included point is actually feasible.

My [independent_check.py](independent_check.py) uses exact recursive determinants and Cramer's rule. It first constructs all 31 nonempty faces of the full five-vertex simplex, including tetrahedral faces and the four-dimensional interior, and applies this same general stationary/boundary proof in every dimension. It finds the same global minimum without using the forest reduction or the old oracle. Separately, it enumerates all 63 nonempty original-coordinate subsets by independent-triple tests, checks the structural 43-support description exactly, and evaluates all 19 surviving slices. The 55 occurrences are 38 vertex occurrences, 13 edge-stationary occurrences and four triangle-stationary occurrences. Actual reduced triangles are nonsingular; the general singular proof remains necessary for the stated candidate rule. The full-face enumeration also encounters a singular edge restriction. The arithmetic enumeration supplies the finite table; the argument above supplies completeness.

The exact global value and an attaining atom are
\[
\mu=\frac{27138359}{566280},\qquad
u_*=(0,6989/25740,5881/15730,0,100403/283140,0).
\]
Direct rational checks give nonnegativity, `1^Tu*=1`, `q^Tu*=0` and `L(u*)=mu`. Every table entry is at least `mu`, and
\[
\mu-\frac{479}{10}=\frac{13547}{566280}>0.
\]
The cut is therefore valid on every atom and on the entire joint hull. At the common-baseline point its value is
\[
\frac{13876219223}{292563425}
=\frac{479}{10}-\frac{275137669}{585126850}<\frac{479}{10}.
\]
This proves the exact strict intersection comparison. Non-CP of a barycentric matrix alone would not suffice for this projection; this cut and its complete validity proof are essential.

**Encoding, classical lift ingredients and limits of the complexity statement.** The fixed-size certificate uses rational arithmetic and comparisons on explicitly encoded integers and fractions. No floating tolerance determines feasibility, rank, singularity, signs or the final gap. Fixed-dimensional determinant and stationary equations have bounded expression depth, hence polynomial bit length. Comparing candidate values rather than multiplying every denominator together avoids artificial growth.

The inherited general forest claim can also be reconstructed from the same reduction. For `m<=n-1`, singletons/pairs, edge-plus-vertex triples and pairs of disjoint edges take `O(n^2+mn+m^2)=O(n^2)` operations to generate. Emit each triple from its first induced edge; a four-support has a unique perfect matching. This gives deterministic duplicate avoidance with constant-size tests, without assuming constant-time set insertion. Equal-quality nonedges must be filtered for general row data. Every surviving support has at most four coordinates; a rank-two slice has dimension at most two and at most four vertices, so at most two triangles suffice. Rank-one admissible slices are cliques of a forest and have at most two coordinates. Empty slices, threshold unit vertices and segments are processed without zero denominators.

On each simplex use a nonnegative PSD barycentric block `W` of order at most three, with total normalization `sum 1^T W1=1`, mean map `sum V W1`, and observed moment map `sum V W V^T`. For the forward inclusion a row-feasible atom in that simplex contributes `lambda beta beta^T`. For the reverse inclusion, classical `CP_k=DNN_k` for `k<=4` gives nonnegative factors `W=sum rr^T`; each nonzero factor supplies mass `(1^Tr)^2` and row-feasible atom `Vr/(1^Tr)`. Zero-mass blocks vanish by nonnegativity and require no division. These formulas prove both graph-hull inclusions. A block uses at most four original coordinates, so it contributes only a bounded number of nonzero coefficients. The quadratic coefficient count assumes sparse encoding and indexed access to row/objective data, not a separate dense original matrix for every block. The scalar oracle evaluates a bounded number of rational candidates per simplex. Neither the prototype's runtime nor finite tests establish these general bounds; the support count and formulas do.

These are existing forest results and classical moment ingredients, not additional claims being promoted by this review. The new instance needs neither general quadrilateral handling nor repeated-quality handling, but the background statements it invokes are consistent with them. It does not inherit exactness under caps, a third independent row, integrality, exact retained squares or arbitrary other nonlinear coordinates. In particular, the current graph-only strictness statement does not automatically become a full square or hypograph comparison. A support query validates a specified direction; choosing a separating direction for a supplied point, fixed-mean envelope computation and solver integration are separate tasks.

**Source comparison and what is contributed.** I used only retained repository sources. Seven original PDFs were separately frozen in [primary-manifest.json](primary-manifest.json), and the stated pages were extracted from those PDFs with `pdftotext`. The primary locations below identify what is established prior work; summaries and failed text searches are not priority certificates.

- `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`, Section 2, Proposition 1 on local PDF page 3, Proposition 2 and Theorem 3 on page 4, Corollary 4 on page 5, and Theorem 7 on page 9. These establish normalized CP simplex moments, low-order CP/DNN equality, affine simplex transfer and triangulated-polytope lifts. The local PDF is dated February 6, 2007 in the package for the 2010 publication. The general machinery and the presence of joint moment coordinates are not new here.
- `literature/papers/burer2009-on-the-copositive-representation-of/original.pdf`, Section 2, Proposition 2.1 and Lemma 2.2, local pages 4–5, and Corollary 2.5 on page 6. These give the classical nonnegative-equality CP moment framework and bounded-domain hull equality. Replacing CP by DNN in dimension five can lose exactness; adding only a mean row is not its exact theorem.
- `literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf`, Section 2, Lemma 1, local page 3/journal page 647, with attribution on local page 2. Entrywise nonnegativity of the transformed vertex-pair quadratic matrix is an established sufficient copositivity certificate. The pair-LP formulation in the note follows by direct expansion/duality of this classical test; the inspected source is not a priority claim for the exact notation used here. Checking the true quadratic minimum inside slices is stronger than this entrywise sufficient test.
- `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf`, Section 2, Observation 2, local page 3, and Section 3, equation (3), local page 4. This retained May 26, 2014 report in the 2015 package already uses scalar simplex clique-face optimization and supporting-affine-minorant envelope descriptions. The inspected statements do not insert the present independent quality row for free.
- `literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf`, Theorem 1 and proof, local pages 1–2/journal pages 533–534. The nonedge endpoint transfer is classical. The two-row independent-set kernel extension and the accepted forest enumeration are previous local work, not new shifting principles in this note.
- `literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf`, Section 7, Lemma 7.1 and its proof, local/printed page 16. It displays exactly the fan matrix `A` and proves its copositivity and non-SPN status. Those properties are prior ingredients. No other theorem on the extracted page is needed for this review.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf`, Introduction, local pages 1–3, and Section 2, Theorem 1 on page 4. This gives an existing `O(n^2)` arithmetic-operation forest quadratic optimization result on a box and explicitly credits fixed-dimensional face enumeration. Its domain is a box rather than this two-row simplex slice. The present result is not a first generic forest-QP algorithm or a new stationary-point principle.

The direct local predecessor is `research-20261026-joint-convexification/directions/two-row-path-followup/review.md`, SHA256 `c4ac9dd217ec710f77906927f23455fd43502ad037559a7dd2d70b40a5a65e79`. Its support reduction (F2), forest count (F3)–(F4), lift (F6)–(F7) and rational quadratic oracle (F9)–(F10) already supply the machinery. Its polarized slack matrix (F17) is entrywise nonnegative, so its cut (F18) is already enforced by the classical pair LP. I recomputed this entire six-by-six polarized slack matrix from the old complete core vertex list and cut. For the older six-variable extension, the added zero-quality unit vertex has cross slacks `a^Tv/2>=0` and self-slack zero, so the old six-path witness is also removed by that LP. Thus the old witness cannot answer the new intersection question. The new note's distinction is necessary and correct.

The matrix source is `research-20261026-joint-convexification/directions/positive-tree-lifts/note.md`, SHA256 `b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db`, equation (20). With its integer matrix `R0` and `S=diag(1,4,4,4,4)`, direct entrywise multiplication gives `B=S R0 S`. Hence this is a positive congruence and normalization of an already used DNN/non-CP example. The two fan-polynomial identities in the new note expand to the same matrix `A`; on `e>=a` the first expression is nonnegative, and on `a>=e` the second is. Positive diagonal congruence preserves copositivity. For `T=diag(4,1,1,1,1)` I independently obtain `<TAT,R>=-96/2947`. A CP factorization would make that pairing nonnegative, so `R` is non-CP. This verifies the optional diagnostic, while the projected gap still depends on the separate cut proof above.

The barycentric route was supplied by the parent assignment; the note credits it. What the new work adds relative to these frozen local inputs is a concrete common-certificate instance and a projection-specific exact forest inequality that survives both old relaxations simultaneously, with an explicit additional one-row law. That is a meaningful strength result, narrower than a new general convexification mechanism. It neither establishes external priority nor shows typical MINLP frequency, better node bounds in practice or better time per solved instance. A maximum coefficient of 1000 and a raw gap `275137669/585126850` do not measure normalized efficacy; affine row multiples and scaling can change a coefficient-based comparison. No most-effective-normal conclusion follows.

After sealing my proof, I consulted the two frozen forest reviews `reviews/two-row-forest-first-r1/review.md` and `reviews/two-row-forest-second-r1/review.md` under the `research-20261026-joint-convexification` prefix. They agree on the earlier theorem and explicitly leave the intersection comparison unresolved. That agreement is historical source context, not approval of the current witness. Their original-source cautions support retaining external priority as unresolved. No external literature search was authorized or performed, and neither finite enumeration nor a favorable review establishes novelty.

**Discovery and artifact audit.** All thirteen sealed artifacts were hash-checked. The mathematical contents of `check-output.json` agree with my independent reconstruction on all six means, all five observed products, every full matrix entry and every one of the nineteen slice minima. Isolated replays reproduce both `check-output.json` and `accepted-oracle-output.json` byte for byte; [replay-comparison.json](replay-comparison.json) records the comparison. Those replays are reproducibility checks, not independent reviewers.

`search.py` and `refine.py` use the already installed numerical LP routine to choose directions and a fixed DNN matrix, with floating tolerances in the support computation. I did not run either numerical optimization script. The frozen discovery has eight original coordinates and two identically zero rows in its selected vertex matrix, at coordinates 0 and 5. Removing these and taking new-to-old coordinate order `(3,2,4,1,7,6)` gives exactly the final quality vector and connected six-path. I checked this relabeling and the induced edges. The final mathematical proof independently rederives the complete vertex list and support problem after deletion, so validity does not rely on an unproved preservation claim.

The refinement reports 68 iterations and coefficients bounded by 100 before rounding; neither iteration count nor near-convergence establishes the most efficacious direction. Scale-ten rounding gives coefficients of `1000-L` exactly:
`(911,782,836,1000,1000,930;382,715,1000,-1000,134)`. Conservation converts it to the note's simpler `L`. I used the frozen accepted oracle only after the independent proof to check the reported scale-one rejection and scale-ten/scale-hundred strict candidates. Scale one has negative candidate gap and was correctly rejected. The exact scale-ten maximum is `539141641/566280`, so `1000` minus that maximum is `27138359/566280`, with the same attaining atom and 19/19/55 support/simplex/candidate counts. [scope-output.json](scope-output.json) records these post-proof source/discovery checks. They do not validate floating discovery as a general exact oracle.

The author checker is a coherent standard-library exact finite certificate for this instance. Its resource and pair computations use all full entries, its support list agrees with all original subsets, and its singular/constant and interior-edge examples are relevant boundary diagnostics. Its mathematical completeness still rests on the support and stationary/boundary arguments. The saved checker has no numerical SDP certificate, unjustified SOS step or vertex-only minimization standing in for those arguments.

**Targeted commands actually run and results.** The following mathematical commands were executed from the repository root, each with exit 0:

```text
python -B research-20261026-joint-convexification/reviews/forest-combined-second-r1/independent_check.py
python -B research-20261026-joint-convexification/reviews/forest-combined-second-r1/author-replay/check.py
python -B research-20261026-joint-convexification/reviews/forest-combined-second-r1/author-replay/replay_accepted_oracle.py
python -B research-20261026-joint-convexification/reviews/forest-combined-second-r1/scope_checks.py
```

The first returned PASS for all 31 full-simplex faces, 63 original subsets, 43 terminal supports, 19 slices, 55 reduced candidate occurrences, the full common moment/LP certificate, Shor congruence and eleven-atom one-row law. It gives minimum `27138359/566280`, candidate value `13876219223/292563425` and strict cut gap `275137669/585126850`. The second verified six frozen inputs and the author's exact certificate. The third reproduced the accepted-oracle result. The fourth verified positive congruence to the old matrix, the old cut's full vertex-pair slack matrix, discovery relabeling and the three exact rounding decisions. The latter three are post-reconstruction corroboration; they supply no extra independent approval.

The eight PDF commands had this exact argument form, on the frozen files under this review's `primary/` directory, and all exited 0:

```text
pdftotext -f 3 -l 5 -layout primary/anstreicher2010-computable-representations-for-convex-hulls/original.pdf primary/anstreicher2010-computable-representations-for-convex-hulls/pages-3-5.txt
pdftotext -f 9 -l 9 -layout primary/anstreicher2010-computable-representations-for-convex-hulls/original.pdf primary/anstreicher2010-computable-representations-for-convex-hulls/pages-9-9.txt
pdftotext -f 4 -l 6 -layout primary/burer2009-on-the-copositive-representation-of/original.pdf primary/burer2009-on-the-copositive-representation-of/pages-4-6.txt
pdftotext -f 2 -l 3 -layout primary/safi2021-a-modified-simplex-partition-algorithm/original.pdf primary/safi2021-a-modified-simplex-partition-algorithm/pages-2-3.txt
pdftotext -f 3 -l 4 -layout primary/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf primary/locatelli2015-convex-envelopes-of-some-quadratic/pages-3-4.txt
pdftotext -f 16 -l 16 -layout primary/monderer2016-spn-graphs-when-copositive-spn/original.pdf primary/monderer2016-spn-graphs-when-copositive-spn/pages-16-16.txt
pdftotext -f 1 -l 2 -layout primary/motzkin1965-maxima-for-graphs-and-a/original.pdf primary/motzkin1965-maxima-for-graphs-and-a/pages-1-2.txt
pdftotext -f 1 -l 4 -layout primary/pia2026-treewidth-and-the-complexity-of/original.pdf primary/pia2026-treewidth-and-the-complexity-of/pages-1-4.txt
```

The actual Python subprocess arguments prefixed each displayed path by `research-20261026-joint-convexification/reviews/forest-combined-second-r1/`; no working-directory or original-PDF mutation occurred. Read-only inspection used `pwd`, `cat AGENTS.md`, scoped `rg --files`, `rg -n`, `sed -n` and `cat` on the named author/source/review files and extracted pages. Large combined displays that truncated relevant material were followed by focused reads. Python heredocs copied bytes, recorded hashes and compared JSON only under the assigned directory. All 20 live handoff files and all six live source originals matched their frozen hashes at comparison time.

The final targeted delivery command was:

```text
python -B research-20261026-joint-convexification/reviews/forest-combined-second-r1/final_check.py
```

The first two delivery-check attempts caught bookkeeping defects: a serialization-only attainer comparison (integer zeros versus strings), followed by checking this command's own output link before creating that output. I corrected the first comparison to parse exact fractions and deferred the self-link existence check until after output creation, without changing either mathematical output or the sealed reconstruction. The completed run passed all 60 live/frozen input hash records, the unchanged reconstruction checkpoint, exact replay equality, 38/13/4 candidate occurrences, all 144 coordinate RLT slacks (minimum `9/111986`), and review links/delimiters. [final-check-output.json](final-check-output.json) records the final checks and delivery hashes. Neither delivery-check defect was a failed mathematical certificate.

**Corrections, blockers and final disposition.** No required mathematical correction was identified in the sealed note or checker. Keep the baseline's retained-coordinate definition, full shared-matrix LP certificate, separate one-row-law scope, exact support-table proof, singular-Hessian rule and all-affine expansion with the result. Keep the intersection comparison distinct from the older cut, the reused non-CP ingredient distinct from the projected gap, and the raw gap distinct from practical efficacy. The second OTHER whole review is a promotion requirement managed by the parent, not evidence supplied by the author or old forest reviews.

I recommend accepting this exact frozen version as a valid concrete strictness result with useful local strength content. This review introduces no additional research theorem for promotion; the full-face computation is an independent verification route for the assigned inequality. Any later new claim invented by a reviewer requires two OTHER reviewers before promotion. No project-wide verification or CI status/log inspection was performed, and none of the local results is a CI result. No external browsing, downloads, installs, other-project access, commits, solver integration or child agents were used.
