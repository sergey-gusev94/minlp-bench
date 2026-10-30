**Recommendation: accept the complete mathematical claim within its stated scope.** I found no blocking mathematical error. The frozen note proves a strict gap on the specified connected six-coordinate path over the **intersection** of full original-coordinate Shor, every valid-affine degree-two RLT product, all affine resource multipliers, and the classical vertex-pair LP. The same retained point also belongs to the entire one-row path graph hull. The exact cut, its global validity, and its violation all check independently.

There is one minor verification-description correction: the author's 144-slack loop uses tight upper bounds and zero lower bounds. The actual lower bound of coordinate 4 is `1/10`. Calling that loop a check of *all tight-bound* coordinate products is imprecise. This does not affect the theorem: the all-affine proof includes the true lower bound, and my separate calculation checks all 144 products using the actual lower and upper bounds. They are strictly positive, with the same minimum `9/111986`. The source file need not change for mathematical acceptance, but its verification description should identify the factors it actually checks.

This is one OTHER whole-claim review of this new frozen result. The author, author checker, accepted-oracle replay, and two reviews of the earlier forest report supply no additional independent approvals of this witness. The parent must obtain the other required whole-claim review before promotion. External priority remains unresolved. I propose no additional research result for promotion.

**1. Frozen target, independence, and evidence.**

The reviewed target is `research-20261026-joint-convexification/directions/forest-combined-baseline/note.md`, SHA256
`53c0476a6cafb50842d28280dcc304aae9960313091cd0a0b220cc974e345712`.
The author's `check.py` has SHA256
`bfb998b7edcb34ff2639f0a9709e61cb5a5e4b5beed53ec4406d33f688e31c89`.
Both match the assignment. I froze and hash-verified all thirteen artifacts listed in `final-seal.json`, all six files listed in `input-manifest.json`, and the seal itself before mathematical verification. The exact paths, byte lengths, and hashes are in [freeze-manifest.json](freeze-manifest.json); the reviewed note is [frozen/note.md](frozen/note.md). The brief, discovery scripts and outputs, work log, final checker outputs, and accepted-oracle replay are included, not only the displayed inequality.

I first reconstructed the full proof and wrote [independent_check.py](independent_check.py), using only Python standard-library rational arithmetic and no imported author code. I recorded the argument in [proof-first.md](proof-first.md), SHA256 `f81dbff13daf830b2c3ef180bec6e6cf601ff4b579d80ff423373cf3bf3fac50`, before reading the author checker, accepted forest report, positive-tree report, or any prior reviewer verdict. At that checkpoint the independent calculation had already checked the full moment certificate, both baselines, the explicit one-row law, all nineteen terminal slices, all fifty-five slice candidates, and the global minimum by a second enumeration of all thirty-one faces of the full row simplex. I have not read any parallel fresh review of this result.

Only after that checkpoint did I compare the accepted reports and retained primary papers, inspect the author implementations, and run copies of the author checks under this review directory. [independent-output.json](independent-output.json) records my independently derived vertices, full matrix, weights, exact stationary systems, per-slice minima and attainers. [supplement-output.json](supplement-output.json) records the true tight-bound checks and a direct reconstruction of why the old witness fails the pair LP. Seven original local PDFs and their inspected page extracts are frozen under `primary-sources/`, with [primary-source-manifest.json](primary-source-manifest.json).

**2. Domain, full vertex list, retained coordinates, and ordinary hull: correct.**

Let
\[
q=(-4,-9,-2,-10,9,-1)^T,\qquad
P=\{u\geq0:\mathbf1^Tu=1,\ q^Tu=0\}.
\]
The resource matrix with rows `1'` and `q'` has rank two because `q` is not constant. Coordinate 4 is the sole positive-quality coordinate and there are no zero qualities. A feasible point therefore has positive coordinate 4 and at least one negative-quality coordinate.

For each `i` in `{0,1,2,3,5}`, define the vector `v(i)` supported on `{i,4}` by
\[
v(i)_i=\frac9{9-q_i},\qquad v(i)_4=\frac{-q_i}{9-q_i}.
\]
Both entries are strictly positive and the two equations hold. The two supported resource columns are independent, so each such point is extreme. Conversely, for every `u in P`,
\[
\beta_i=\frac{(9-q_i)u_i}{9}\geq0,\qquad
\sum_{i\ne4}\beta_i
=\sum_{i\ne4}u_i-\frac19\sum_{i\ne4}q_i u_i=1,
\qquad u=\sum_{i\ne4}\beta_i v(i).
\]
This is a complete vertex proof, not an assumption that the five selected columns suffice. The five rows indexed by the negative coordinates form a nonsingular diagonal matrix when the vertices are ordered by those coordinates. Thus the five vertices are linearly independent and affinely independent; `P` has dimension four. Their positive barycenter is strictly positive in all six original coordinates. There is no rank-one row degeneration or hidden zero-coordinate restriction.

In the author's order `v(3),v(5),v(0),v(1),v(2)`, these columns are exactly matrix (12). My calculation derives them from `q` rather than transcribing (12), then checks equality with the full declared matrix. The retained vector consists of all six original means and the five products on `01,12,23,34,45`. Neither squares nor square hypographs are retained. All other second moments are auxiliary coordinates of the baseline certificate.

The generating graph in `R^11` is compact because `P` is compact. Caratheodory's theorem bounds the number of atoms in a convex combination by twelve in this ambient space. The graph hull is consequently the continuous image of a compact product with a compact finite weight simplex, hence is compact. All arguments concern the ordinary convex hull, and do not rely on taking a larger closure.

**3. Baseline definitions and the infinite all-affine proof: correct.**

For a full symmetric original-coordinate matrix `X`, the functional has `L(1)=1`, `L(u_i)=x_i`, and `L(u_i u_j)=X_ij`. The baseline includes the complete augmented Shor matrix, every product of two affine functions nonnegative on the actual two-row domain, and both resource residuals multiplied by every affine function. This includes factors valid only because both rows hold. It is stronger than checking coordinate McCormick inequalities alone.

For any actual row vertices collected in `V`, let `R` be symmetric, PSD and entrywise nonnegative, with `1'R1=1`. Set
\[
x=VR\mathbf1,\qquad X=VRV^T.
\]
The coefficients `R1` form a probability vector, so `x` is row feasible. Since `V'1=1` and `V'q=theta 1`,
\[
X\mathbf1=x,\qquad Xq=\theta x.
\]
The complete augmented matrix is
\[
\begin{pmatrix}1&x^T\\x&X\end{pmatrix}
=\begin{pmatrix}\mathbf1^T\\V\end{pmatrix}
R\begin{pmatrix}\mathbf1&V^T\end{pmatrix}\succeq0.
\]
This is one full matrix factorization; no edgewise PSD substitution or unspecified completion is involved.

Write `ell(u)=alpha+beta'u`, `k(u)=gamma+delta'u`, and put `a=alpha 1+V'beta`, `b=gamma 1+V'delta`. Direct expansion, including all constant and linear terms, gives
\[
\begin{aligned}
\mathcal L(\ell k)
&=\alpha\gamma+\alpha\delta^Tx+\gamma\beta^Tx+\beta^TX\delta\\
&=(\alpha\mathbf1+V^T\beta)^T R
  (\gamma\mathbf1+V^T\delta)=a^TRb.
\end{aligned}
\]
If both factors are valid, `a,b` are entrywise nonnegative, so entrywise nonnegativity of `R` proves the inequality. The proof applies to every pair of such factors, including constants, identically zero factors, and factors with negative original-coordinate coefficients. It does not assume that valid factors are coordinate combinations with visibly nonnegative coefficients.

The evaluation vector of `1'u-1` is zero, as is that of `q'u-theta`. Their product with any signed affine multiplier therefore evaluates to zero. This proves the entire resource family, including multiplication by the constant one, and is stronger than merely asserting `Xq=0` without checking the affine constants. The argument is sufficient even if `V` contains only some actual vertices. In this instance the complete list has independently been proved.

For the classical pair LP, set `lambda_aa=R_aa` and `lambda_ab=2R_ab` for `a<b`. Symmetry gives total mass `1'R1=1`. The coefficient of vertex `a` in the pair mean is `R_aa+sum_(b!=a)R_ab=(R1)_a`. Expanding the polarized pair products gives `VRV'` on **every** original matrix entry, including diagonals and nonedges. Hence this certificate has the same full `X` in both formulations. It satisfies even the stronger interpretation that ties the full matrix across the two lifts; the claimed intersection only needs agreement on the retained variables.

Every true atom also passes these baselines: its Shor matrix is rank one, valid affine products are nonnegative, and resource residuals vanish. Writing the atom as `V beta` supplies pair weights `beta_a^2,2 beta_a beta_b`. Convex combinations preserve feasibility. These observations prove the required outer inclusions, rather than treating baseline feasibility of one artificial point as enough to establish a comparison.

**4. Exact common matrix, positivity, ranks, and all pair weights: correct.**

The symmetric integer matrix `B` in (13) has positive entries and total sum `11788`. My independent elimination gives leading principal minors
\[
52,\quad36464,\quad20763136,\quad5588111360,
\quad164259692544.
\]
All are positive, so Sylvester's criterion proves `B` positive definite. Thus `R=B/11788` has every property required in the preceding argument. I computed all thirty-six entries of `X=VBV'/11788`, not only the five observed entries, and verified the augmented factorization entry by entry.

The means are exactly
\[
\left(\frac{7677}{38311},\frac{853}{5894},
\frac{4122}{32417},\frac{828}{55993},
\frac{12087326}{40034995},\frac{6219}{29470}\right),
\]
and the ordered edge products are exactly
\[
\left(\frac{990}{38311},\frac{90}{2947},
\frac{162}{55993},\frac{38124}{13830271},
\frac{1224108}{28596425}\right).
\]
They agree with (14). The independent output lists the entire matrix and all fifteen pair weights. Their total is one and their reconstructed means and every full moment entry agree with `x,X`. I checked `sum x=1`, `q'x=0`, `X1=x`, and `Xq=0` exactly.

Every row of `V` is nonzero and nonnegative; every entry of `B` is positive. Each entry of `VBV'` is therefore positive. Since `V` has column rank five and `R` is positive definite, `rank X=5`. The already verified nonzero vector `q` spans its one-dimensional kernel. The augmented Shor matrix also has rank five; no claim that it is positive definite is needed or correct. Original row dependence imposes these singularities without invalidating PSD feasibility.

The lower and upper coordinate bounds derived from all five actual vertices are
\[
l=(0,0,0,0,1/10,0),\qquad
h=(9/13,1/2,9/11,9/19,10/19,9/10).
\]
[supplement_check.py](supplement_check.py) checks products of `(u_i-l_i)` and `(h_i-u_i)` for all ordered coordinate pairs. All 144 evaluated slacks are strictly positive; their minimum is `9/111986`. The author's loop uses `l=0` instead. Both finite checks are diagnostics. Neither proves the infinite family; the evaluation-vector argument does.

**5. Entire one-row graph hull and the exact scope of its separate law: correct.**

The independently computed values of `delta_i=x_i-2 sum_(j:ij in E) z_ij` are
\[
\left(\frac{5697}{38311},\frac{2449}{76622},
\frac{37134}{615923},\frac{48240}{13830271},
\frac{801715042}{3803324525},\frac{50210091}{400349950}\right).
\]
Each is strictly positive. Put mass `delta_i` at `e_i` and mass `4z_ij` at `(e_i+e_j)/2` for every path edge. All eleven masses are positive and their total is
\[
\sum_i\delta_i+4\sum_Ez
=\sum_ix_i-4\sum_Ez+4\sum_Ez=1.
\]
The incident midpoint contributions to mean `i` sum to `2 sum_incident z`, which the unit mass complements to `x_i`. At an edge midpoint the corresponding product is `1/4`; each other atom contributes zero to that particular edge. The resulting law reproduces all six means and all five products simultaneously. This proves membership in the full one-row graph hull directly.

It also gives
\[
M=\operatorname{Diag}(\delta)
  +\sum_{ij\in E}z_{ij}(e_i-e_j)(e_i-e_j)^T\succ0.
\]
The law need not satisfy the quality row at each atom. It need not reproduce the diagonals or nonedges of the Shor matrix `X`. My calculation explicitly confirms that its full second-moment matrix differs from `X`. These are two separate lifts tied on the graph coordinates, precisely as required by the baseline. Requiring the same probability law to satisfy the two-row domain atomwise would replace the outer baseline by the true hull and would invalidate the intended comparison; the note does not do that.

The quoted one-row matrix characterization is also justified in its proper domain, which includes `z>=0` and `sum x=1`. One-row splitting on a nonedge pair preserves all observed products and the mean, and ends in clique supports. A forest has no triangles, so only edge and unit supports remain. An edge moment block is a nonnegative PSD two-by-two matrix `[[d_i,z],[z,d_j]]`. Summing its sign-flipped PSD blocks and leftover unit masses gives `M PSD`, proving necessity.

For sufficiency, on each connected component of the positive-`z` graph take a minimum-eigenvalue eigenvector `p` of the symmetric Z-matrix `M`. Replacing a Rayleigh minimizer by its absolute values weakly decreases its quotient, so `p` can be nonnegative. Connectivity and the eigenvector equations force it to be strictly positive. For eigenvalue `lambda>=0`, choose `d_i^ij=z_ij p_j/p_i`, `d_j^ij=z_ij p_i/p_j`. Every edge block is PSD of determinant zero, and
\[
\sum_{j:ij\in E}(d_i^{ij}+z_{ij})=x_i-\lambda\leq x_i.
\]
The remaining budgets are nonnegative unit masses. Each two-by-two DNN block is CP, and normalizing its nonnegative factors supplies edge atoms. Total mass is `sum x=1`. Isolated coordinates and zero edges use just the leftover unit masses; eigenvalue zero uses the same formulas without division by the eigenvalue. Thus the full characterization, including its singular boundary, is valid. In the new baseline `z>=0` is already implied by affine RLT, so the abbreviated display (4) does not drop that condition.

**6. Common-law kernel reduction and all nineteen slices: correct.**

Suppose a feasible atom has a positive independent triple `I` in its path support. The two-row matrix restricted to three columns has a nonzero kernel vector `d`. Extend it by zero. The equation `1'd=0` gives both positive and negative entries, so
\[
a=\min_{d_i<0}\frac{u_i}{-d_i}>0,\qquad
b=\min_{d_i>0}\frac{u_i}{d_i}>0
\]
are well defined. The endpoints `u+ad,u-bd` are feasible and each loses at least one positive coordinate. Weights `b/(a+b),a/(a+b)` give mean `u`. Their quadratic correction on `ij` is `ab d_i d_j`; this is zero for every retained edge, since two adjacent coordinates cannot both belong to the independent support of `d`.

This is one simultaneous law preserving the entire six-dimensional mean and five-dimensional edge vector. It is stronger than an objective-specific support shift. Repeating on both branches gives a finite tree of depth at most six; support strictly decreases on every branch. Therefore every original graph atom is a finite mixture of terminal atoms with no independent triple. Conversely every terminal atom is an original atom. Taking expectations proves exact equality of their graph convex hulls and, in particular, equality of the minimum of this linear-plus-edge objective over their union and over `P`.

Any forest on at least five vertices has an independent triple by its two-coloring. For three vertices the allowed supports are exactly those containing an edge. The only four-vertex induced forests with no independent triple are `2K2` and `P4`. They are exactly the endpoint unions of two disjoint edges. All qualities here are distinct, so no independent pair has dependent resource columns; no additional pair filter is missing.

For this six-vertex path there are six singletons, fifteen pairs, sixteen triples containing an edge, and six disjoint-edge endpoint unions, for `43` supports before the row-feasibility filter. I independently tested the independent-triple property on all `63` nonempty original subsets. The generated family agrees exactly. A row slice is nonempty precisely when it contains coordinate 4 and at least one other coordinate. This leaves five point slices, nine segment slices, and five triangle slices. Each is the simplex on its included negative-coordinate vertices, with no hidden fourth vertex or quadrilateral case.

Here is my independently computed complete list. The fraction after each support is the minimum on the **whole** slice, not a vertex-only minimum:

- `{0,4}`: `801/13`; `{1,4}`: `109`; `{2,4}`: `1476/11`; `{3,4}`: `90000/361`; `{4,5}`: `2547/50`.
- `{0,1,4}`: `4291067/89388`; `{0,3,4}`: `801/13`; `{0,4,5}`: `42573/871`.
- `{1,2,4}`: `27138359/566280`; `{1,3,4}`: `109`; `{1,4,5}`: `2547/50`.
- `{2,3,4}`: `132117/2750`; `{2,4,5}`: `2547/50`; `{3,4,5}`: `5414975/112914`.
- `{0,1,3,4}`: `4291067/89388`; `{0,1,4,5}`: `4531855/94509`.
- `{1,2,3,4}`: `27138359/566280`; `{1,2,4,5}`: `27138359/566280`; `{2,3,4,5}`: `5414975/112914`.

Every value agrees with the frozen note, and `independent-output.json` records an exact row-feasible attaining atom for every slice. The calculation contains 55 candidate occurrences across these slices: 38 vertex occurrences, 13 edge stationary points, and four triangle stationary points. Repeated minima on a larger support are permitted because a slice includes all of its boundary faces.

**7. Exact quadratic minimization, singular cases, and a second global proof: correct.**

With `a=(89,218,164,0,0,70)` and edge coefficients `(-382,-715,-1000,1000,-134)`, define
\[
C(r,s)=\sum_{ij\in E}c_{ij}(r_i s_j+r_j s_i).
\]
On an edge `v+td`, the derivative is `a'd+C(v,d)+t C(d,d)`. If curvature is nonzero, its sole stationary point is the stated rational quotient and is evaluated only when feasible. If curvature is zero, the function is affine; its endpoints attain its minimum, including the constant case. A stationary point at either endpoint is already included.

On a triangle `v+s d+t e`, the Hessian is the two-by-two matrix of `C` on `d,e`, and the initial gradient is `(a'd+C(v,d),a'e+C(v,e))`. A nonsingular interior stationary point is exactly `-K^{-1}g`. All boundary minima are covered by the edge rules. If an interior minimum has singular `K`, choose nonzero `w in ker K`. At a stationary point `y*`,
\[
f(y*+rw)=f(y*)+r\nabla f(y*)^Tw+\tfrac12r^2w^TKw=f(y*).
\]
The line reaches the boundary of the compact triangle, so a boundary point has the same minimum. If no stationary point exists, no interior minimum exists. This covers singular stationary ridges, affine restrictions, constant restrictions, singular-but-inconsistent systems, zero edge curvature, and all active-boundary cases. Nonsingular saddles or maxima can harmlessly be included because their values are at feasible points and cannot fall below the true minimum.

My implementation uses an additional independent formulation. In the full five-vertex barycentric simplex, write the objective as `beta'Q beta`, where
\[
Q_{ij}=\tfrac12\bigl(a^Tv(i)+a^Tv(j)+C(v(i),v(j))\bigr).
\]
On every nonempty subset of its five vertices, eliminate one barycentric coordinate and solve the resulting stationary linear system by rational Gaussian elimination. This checks all 31 faces, including faces omitted by the forest support reduction. The same singular-to-boundary argument is valid in every dimension of this simplex. Eighteen feasible candidate points suffice after the infeasible and singular systems are filtered. Their smallest value is again
\[
\mu=\frac{27138359}{566280}.
\]
Thus even an implementation error in the nineteen-slice selection would not be able to explain the independent global result. The face enumeration is an alternative certificate for the assigned claim, using a classical stationary-face argument; it is not a proposed new optimization principle.

The exact attaining atom is
\[
u_*=(0,6989/25740,5881/15730,0,100403/283140,0).
\]
Its entries are nonnegative, sum to one, satisfy `q'u*=0`, and give objective exactly `mu`. In negative-coordinate vertex order its only nonzero barycentric weights are `6989/12870` at `v(1)` and `5881/12870` at `v(2)`, whose sum is one. All nineteen slice minima are at least `mu`. This proves the asserted exact minimum and attainer, rather than a numerical lower bound or a vertex-only test.

**8. Validity, strict violation, and the stronger intersection comparison: correct.**

The exact minimum exceeds the displayed right side by
\[
\mu-479/10=\frac{13547}{566280}>0.
\]
Consequently (6) holds at every feasible original atom. Its left side is linear in the retained means and edge products, so it holds on their ordinary convex hull.

Direct substitution of the common moment certificate gives
\[
L(x,z)=\frac{13876219223}{292563425},\qquad
479/10-L(x,z)=\frac{275137669}{585126850}>0.
\]
The preceding arguments establish that this *same point* satisfies every stated Shor/RLT/resource constraint, the pair LP, and the complete one-row graph hull. Therefore the true hull is properly contained in that intersection. Separate examples that fail different baselines would not establish this claim; the present common certificate does.

I also checked the comparison with the earlier row-strength witness directly. For the old six-coordinate domain `q=(-4,-2,-1,3,4,0)` I generated all seven actual vertices and all 28 unordered pairs. Its old cut has nonnegative polarized slack at every pair, but the old moment witness violates that cut by `217181/28125000`. Hence the classical pair LP rejects that witness. The previous reviews' acceptance of the forest theorem therefore could not establish the new intersection claim. The current cut and full rational witness supply the missing comparison.

**9. Inherited forest representation and arithmetic claims: valid, with the original assumptions.**

The new note invokes the accepted forest report's exact hull and `O(n^2)` rational support oracle. Its use is sound. The support argument above extends to a general forest by rejecting equal-quality nonedge pairs as well as independent triples. Writing `m=|E|` and `D=sum_v binom(deg(v),2)`, the support count is
\[
K_G=n+\binom n2+m(n-2)+\binom m2-2D=O(n^2).
\]
Generate singletons, pairs, edge-plus-vertex triples and disjoint-edge unions. Emit triples from their first induced edge; each allowed four-support has a unique perfect matching. This gives the quadratic operation count without sorting a larger collection of all four-subsets.

Every admissible row slice has local rank two and dimension at most two, or local rank one with a clique support of size at most two. Its vertices are the threshold units and straddling pairs. A four-coordinate rank-two slice has at most four vertices; a quadrilateral takes two triangles, while points and segments use smaller blocks. Empty slices are discarded before normalization and zero denominators from equal qualities are avoided by the rank/threshold cases.

For each resulting simplex introduce an entrywise nonnegative PSD block `W_a` of order at most three, impose `sum_a 1'W_a1=1`, and map to means `sum_a V_a W_a1` and observed moments `sum_a(V_a W_a V_a')_ij`. A graph atom split to terminal supports gives rank-one blocks. Conversely `DNN_k=CP_k` for `k<=3`, so write `W_a=sum_b r_ab r_ab'` with `r_ab>=0`. Each nonzero factor gives original atom `V_a r_ab/(1'r_ab)` with mass `(1'r_ab)^2`. These masses sum to one and reproduce all retained coordinates. Zero factors are ignored; a nonnegative block of zero total mass is zero. This proves both hull inclusions and covers the zero-mass boundary.

Each block touches at most four original coordinates and contributes a bounded number of nonzero coefficients. The quadratic bound concerns a sparse encoding of variables, constraints and coefficient entries, with indexed access to the objective data. It does not justify materializing a dense original matrix separately for every block. Rational vertices, constant-size rank/area tests and fixed-size stationary systems give polynomial coefficient lengths and bit complexity. Candidate comparisons retain the current best fraction; they need not multiply all candidate denominators together. The finite formulas do not assume an exact rational SDP solve or an efficient CP factorization algorithm.

For this specific new inequality, all data and all enumerated systems are fixed in size and rational. The proof requires only rational arithmetic, determinants, and comparisons; it does not use the general lift as a numerical oracle. The author replay of the accepted scalar oracle on `max(1000-L)` returns `539141641/566280`, exactly equivalent to the minimum above, but remains an author-code consistency check. It is not an independent proof or an independent review.

**10. Local original sources, existing ingredients, and contribution boundary.**

The accepted repository predecessor is `research-20261026-joint-convexification/directions/two-row-path-followup/review.md`, SHA256 `c4ac9dd217ec710f77906927f23455fd43502ad037559a7dd2d70b40a5a65e79`. In its frozen copy, (F2) proves the common-law kernel reduction; (F3)–(F7) give the forest count and exact small-block lift; (F8)–(F10) give the rational support and cut-validation rules; (F14)–(F16) specify the strong one-row/Shor/RLT comparison; and (F17)–(F20) and the following pair-LP discussion explain the old witness and explicitly leave strictness over the intersection open. I checked the invoked arguments rather than importing that report's or its reviews' verdicts. The two older forest reviews agree with those boundaries after my proof checkpoint, but concern a different result.

The reused matrix source is `research-20261026-joint-convexification/directions/positive-tree-lifts/note.md`, SHA256 `b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db`, equation (20). Calling that integer matrix `R0`, the new matrix is exactly `B=S R0 S`, `S=diag(1,4,4,4,4)`. It is a positive diagonal congruence of an already available DNN/non-CP example, not a new such example. The report's equation (2) supplies the fan matrix and equation (3) supplies the two square identities. The assignment also supplied the barycentric-construction route; the author correctly attributes that input.

I read the following retained **original** paper pages, after the independent reconstruction. The inspected PDFs and page extracts are frozen in my review directory. The paths below link to the repository originals, not to an external website or a secondary review:

- [Anstreicher–Burer, original PDF](../../../literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf), Section 2, Proposition 1 on local PDF page 3; Proposition 2 and Theorem 3 on page 4; Corollary 4 on page 5; Section 4, Theorem 7 on page 9. These establish normalized CP simplex moments, the order-at-most-four CP/DNN identity, affine simplex maps, and triangulated-polytope moment lifts. The local version is dated February 6, 2007 in the package named for the 2010 publication. These ingredients are classical. The four-dimensional original domain here is not covered by the low-dimensional exact-DNN conclusion merely by applying it globally.
- [Burer, original PDF](../../../literature/papers/burer2009-on-the-copositive-representation-of/original.pdf), Section 2, Proposition 2.1 and Lemma 2.2 on local pages 4–5, and bounded-domain Corollary 2.5 on page 6. These provide the established nonnegative-equality CP moment framework and the atomwise consequences of the squared equality constraints. The new result does not make a general hard CP cone tractable by enforcing only a mean equation.
- [Safi et al., original PDF](../../../literature/papers/safi2021-a-modified-simplex-partition-algorithm/original.pdf), Section 2, Lemma 1 on local page 3, journal page 647, with its attribution discussion on local page 2, journal page 646. The entrywise transformed vertex-pair copositivity test is established there and attributed to prior simplicial methods. It supports the classical status of the pair test. A pair test is sufficient, and does not check a quadratic's full minimum on a triangle. This paper is not evidence that the present projected gap itself was previously known.
- [Shaked-Monderer, original PDF](../../../literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf), Section 7, Lemma 7.1, local/printed page 16. Its displayed matrix is exactly the fan matrix `A` used in the diagnostic; the lemma establishes its copositivity and non-SPN status. It does not display the particular reused integer `R0`; that rational certificate is already in the repository's positive-tree report. No assertion from the neighboring, subsequently corrected book-graph theorem is needed here.
- [Locatelli, original PDF](../../../literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf), Section 2, Observation 2 on local page 3, and Section 3, equation (3) on page 4. These already relate simplex quadratic optimization on selected faces to convex envelopes and supporting affine functions. The local report is dated May 26, 2014 in the package named for the 2015 paper. Its introduction on page 1 also cites a broader maximal-convex-face SDP approach. Neither joint-hull language nor fixed-face stationary enumeration is by itself a priority distinction.
- [Motzkin–Straus, original PDF](../../../literature/papers/motzkin1965-maxima-for-graphs-and-a/original.pdf), Theorem 1 and its proof on local pages 1–2, journal pages 533–534. The nonedge shift in the proof is a classical precursor of the support argument. It does not by itself preserve an arbitrary second affine resource row or prove this common retained-coordinate gap.
- [Del Pia–Khajavirad, original PDF](../../../literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf), definition of box problem (QP) on local page 1, introduction on pages 1–3, and Theorem 1 on page 4. It already gives `O(n^2)` arithmetic-operation forest quadratic optimization over a box, using a different domain and mechanism. The new note does not establish a first general forest-QP algorithm, and adding two equalities to that box theorem is not justified by its statement.

For the optional non-CP diagnostic, the two identities for `h(a,b,c,d,e)` establish fan copositivity by splitting into `e>=a` and `a>=e`. Equality, zero coordinates, and the common boundary of the cases are included. With `T=diag(4,1,1,1,1)`, positive diagonal congruence preserves copositivity, and my exact pairing is `<TAT,R>=-96/2947`. A CP decomposition would make that pairing a sum of nonnegative quadratic values, so `R` is not CP. This is consistent with the reused obstruction. Non-CP of the full barycentric matrix alone would not rule out a different representing law for its **projected** mean/edge vector. The exact cut and complete minimization are the additional argument that rules out that possibility here.

The meaningful new consequence relative to the accepted forest report is the explicit common-certificate projected witness and its exact graph inequality. It resolves that report's stated comparison gap on this particular instance. The inspected local sources establish many ingredients, and do not establish external priority of this exact consequence. A bounded repository-only inspection cannot prove absence from the literature, and neither failed searches nor finite computations establish novelty.

**11. Discovery scope, practical limits, correction, and final disposition.**

The sealed discovery scripts use existing numerical packages to search and refine directions, then round coefficients before exact checking. The recorded initial candidate has eight coordinates and two unused coordinates. The surviving connected path in original indices is `3-2-4-1-7-6`; these map to the final coordinates `0-1-2-3-4-5`, with precisely the final `q`. The selected vertex order maps to `v(3),v(5),v(0),v(1),v(2)`. Deleting the two unused coordinates is not used as a theorem about preserving gaps: the final six-coordinate domain, complete vertex list, certificate and cut have all been verified afresh. The refinement output records 68 iterations; its floating-point support values are discovery evidence only. I did not rerun the numerical search or install its dependencies. The rejected rounding and intermediate author corrections in the work log do not affect the frozen literal certificate.

This is a concrete strength result, not a solver-performance result. The cut can be evaluated with a fixed number of operations and the inherited exact forest representation uses small PSD blocks, but the number of blocks is quadratic in row size. The result does not identify the best cut normal, prove normalized efficacy, show that such rows are frequent in applications, or measure runtime, conditioning or implementation overhead. The largest displayed coefficient `1000` and the raw rational violation do not imply any normalization-independent strength measure.

The scope is the displayed graph projection on this two-row simplex slice. It does not establish strictness for every forest, irreducibility, a new general QP principle, point separation from a single support query, fixed-mean envelope evaluation, exact rational SDP solution, or an efficient CP factorization. Arbitrary extra caps, further independent resource rows, integrality, exact squares, square epigraphs, or square hypographs require separate retained-coordinate arguments. In particular the earlier report's square-hypograph comparison cannot automatically be attached to this new graph-only witness. A stronger baseline demanding one common full one-row moment law is also outside the claim.

The sole suggested correction is the description of the author's finite coordinate-bound loop stated at the beginning of this review. There is no missing global-validity case, no unsatisfied baseline in the claimed intersection, and no unresolved exact arithmetic blocker. Accept the mathematics with the stated scope and source attribution; correct that verification wording when editing the author report; retain the provisional status until the other required independent whole-claim review is complete; and retain external priority and practical performance as unresolved.

The actual targeted commands and their results are recorded in [commands.md](commands.md). The independent rational check, supplement check, author-check replay and accepted-oracle replay all passed. The two replay outputs are byte-identical to their sealed counterparts, and their full matrices and all nineteen slice minima agree with the independently written check. These are local targeted results. No project-wide verification or CI status/log inspection was performed. All writes stayed within this assigned review directory; no child agents, external browsing, downloads, installs, other-project reads, commits, or solver integration occurred.
