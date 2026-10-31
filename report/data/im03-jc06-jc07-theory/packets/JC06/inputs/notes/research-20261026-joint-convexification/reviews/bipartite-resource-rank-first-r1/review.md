**Independent whole-result mathematical review, 2026-10-26.**

I recommend **PASS for Theorems A, B and C as stated**, with the ordinary
empty/unbounded support conventions explained below. I found no mathematical
blocker in the rank-sensitive support reduction, the total sparse size bound,
the rational optimization algorithm, or the rank-four path transfer. This is
one complete independent review; a second OTHER whole-result reviewer must
concur before promotion. The parent author is not an independent reviewer of
these new results. This review does not establish external priority, measured
speed, or completeness of any finite cut sample.

The reviewed parent note is
`research-20261026-joint-convexification/directions/bipartite-resource-rank/note.md`,
SHA256 **`a4ac423a703989e14dcd3fe322e8d321bdc6a8dd493e52dd9d404b2ea34a73e8`**.
I reviewed the version with the eight-vertex PATH obstruction, not the earlier
tree example. All four assigned parent files and every additional scientific
source used here are frozen under [frozen](frozen/), preserving repository
paths. [input-manifest.json](input-manifest.json) records the SHA256 and byte
count of all 22 inputs. The parent checker, saved result, and command report
have hashes, respectively,
`5608a10b46f448baae95c7c021012d6fb6bbfd49a40da0a00068b5e59e731c28`,
`3ddcd610e08b32b49df909d4bc95eadf9f29db99a0467a68c1234fb04713eb53`, and
`0e664d7674e61540082757cd872f5984ccd11a9db8ca2b39c3a1732535445e3f`.

I first reconstructed the complete three-theorem argument from the parent
note, before opening prior verdicts or the parent checker. That reconstruction
is [independent-reconstruction.md](independent-reconstruction.md), SHA256
`2476509babc0496849112e6c540084d0ef9f6ce2c7137a57010f37d6fc76292e`.
Only afterward did I inspect the credited antecedents and the two completed
reviews of the imported positive-path theorem. I did not consult the parallel
new reviewer. I used no child agents. All writes, including replay output,
are confined to this assigned review directory. There was no external browsing,
download, installation, other-project access, commit, solver integration,
project-wide verification, or CI inspection.

**The precise claims and verdicts.** Let $G=(V,E)$ be a finite simple
bipartite graph, $n=|V|$, $m=|E|$. Let $A\in\mathbb R^{r\times n}$
have full row rank, its first row be $\mathbf1^T$, and $b_1=1$. Define

\[
 P=\{u\geq0:Au=b\},\qquad
 H=\operatorname{conv}\{(u,(u_iu_j)_{ij\in E},t):
                 u\in P,\ t_i\leq u_i^2\ (i\in L)\}.
\]

The hull is the ordinary finite-convex-combination hull. Square coordinates
are optional hypographs, with no lower bound on their slack. Equality rank
includes conservation.

1. **Theorem A: PASS.** For $r\leq3$, $H$ has the asserted exact SDP
   lift with $O((n+m)^r)$ blocks of order at most $r+1$, and the same
   order for total variables, scalar constraints and nonzero coefficients
   when $r$ is fixed. Rational construction and coefficient bit bounds
   are valid. Forests give $O(n^r)$.
2. **Theorem B: PASS.** For each fixed $r$, rational upper support and a
   rational attaining atom are computable within $f(r)(n+m)^r$ rational
   operations/comparisons and polynomial bit work when the domain is
   nonempty and support is finite. The support has at most $2r$ positive
   original coordinates. Empty and unbounded cases are detected separately.
   This is affine-row validation, not an exact point-separation or
   fixed-mean-envelope algorithm.
3. **Theorem C: PASS using the precise reviewed compact $K(P_4)$ theorem.**
   Four pair equations have rank four including conservation. The retained
   graph is a path on eight vertices with maximum degree two. Its graph
   hull projects exactly onto compact $K(P_4)$, so it cannot have any
   finite SDP lift, even with arbitrary real coefficients and auxiliary
   dimension. Neither non-SPN status nor failure of CP=DNN at order five
   supplies this conclusion.

The following arguments establish the whole claims, rather than only
individual components or source attribution.

**Joint support reduction for arbitrary row matrices.** Suppose the positive
support $S$ of $u\in P$ contains an independent vertex set $I$ with
dependent columns $A_I$. Extend a nonzero kernel vector on $I$ by zero
outside $I$, obtaining $Ad=0$. Since the ones row is in $A$,

\[
 \sum_i d_i=0.
\]

Thus $d$ has both signs. Every nonzero coordinate of $d$ lies where
$u_i>0$, so the maximal feasible steps

\[
 a=\min_{d_i<0}\frac{u_i}{-d_i}>0,
 \quad c=\min_{d_i>0}\frac{u_i}{d_i}>0,
 \quad u^+=u+ad,
 \quad u^-=u-cd
\]

are finite. Both endpoints are nonnegative, retain all equations with the
same $b$, and lose a positive coordinate. With probability $c/(a+c)$
on $u^+$ and $a/(a+c)$ on $u^-$, the displacement has mean zero
and second moment $ac$. Direct expansion gives, simultaneously for
every pair of coordinates,

\[
 \mathbb E[U_iU_j]=u_iu_j+ac,d_id_j.
\]

For a retained edge $ij$, $d_id_j=0$, because $I$ is independent.
All means and all retained products are therefore preserved by the SAME
two-point law. For a square, the increment is $ac\,d_i^2\geq0$.
This argument is not a separate choice of a distribution for each edge.

Repeat on every inadmissible terminal support. Positive support strictly
decreases along each branch, so depth is at most $n-1$ and the finite
tree terminates. No polynomial bound on this tree is used by either
algorithm. At termination every independent $I\subseteq S$, not just
each color class or each maximum independent set, has independent columns.
Checking only color classes would be insufficient when dependencies occur
in independent sets using both sides.

If the final square means are $s_i\geq u_i^2\geq t_i$, give each atom
its square coordinate minus the SAME number $s_i-t_i\geq0$. Every atom
satisfies its own hypograph inequality, and the mean coordinate is exactly
$t_i$. This proves the vector reduction for all selected squares at once.
Conversely these terminal atoms are original feasible atoms. Thus the entire
ordinary hull is reduced, not just a support objective. Dependencies,
repeated columns, negative entries in other resource rows, tied endpoint
ratios, and zeros outside the positive support cause no exception. The
conservation row excludes zero columns and nontrivial one-sign kernel
directions on nonempty positive support.

This kernel lemma is already stated for general $A$ in the local
row-coupling note, Section 1, Lemma 1 and Corollary 1. The general-matrix
kernel mechanism is an EXISTING ingredient, not new content of this parent.

**Local rank, dimension, and bipartite cover count.** For an admissible
support $S$, put $k=|S|$ and $s=\operatorname{rank}A_S$. Every independent
set has at most $s$ vertices, since its columns are independent. Therefore

\[
 \alpha(G[S])\leq s.
\]

One color class has size at least $k/2$, including disconnected and
isolated-vertex cases. Hence

\[
 k\leq2\alpha(G[S])\leq2s\leq2r.
\]

If $P_S=\{u\in P:u_{V\setminus S}=0\}$ is nonempty, its affine
equation set has dimension $k-s$. Intersecting nonnegativity can only
reduce dimension, so

\[
 \dim P_S\leq k-s\leq s\leq r.
\]

It is essential to use local rank $s$, not substitute global rank $r$
into $k-r$. A globally independent row can become dependent or zero on
$S$. Nonempty lower-dimensional slices and slices with forced-zero
coordinates are covered by the inequality. Empty slices are discarded.

Here is the matching argument independently. In a maximum matching $M$
of a bipartite graph $G[S]$ with parts $X,Y$, start alternating
reachability at unmatched vertices of $X$, using unmatched edges from
$X$ and matching edges back from $Y$. No unmatched $Y$ can be reached:
that would be an augmenting path. Write $Z$ for the reached vertices.
The set $(X\setminus Z)\cup(Y\cap Z)$ covers every edge. For otherwise
an edge would run from reached $X$ to unreached $Y$, contradicting
reachability, also for a matching edge whose reached $X$ was entered
through its mate. Exactly one endpoint of each matched edge lies in this
cover, and no unmatched vertex does. Its size is $|M|$. Its complement
is independent of size $k-|M|$. Any independent set uses at most one
endpoint from each matched edge, and at most all unmatched vertices, so

\[
 \alpha(G[S])=k-|M|.
\]

Use all matching edges as cover objects. For each unmatched nonisolated
vertex add an incident edge, and for each unmatched isolated vertex add
its singleton. Two unmatched vertices cannot be adjacent, so added edges
are distinct and not matching edges. This covers $S$ with exactly
$|M|+(k-2|M|)=\alpha(G[S])\leq r$ objects. Conversely every edge or
singleton meets a fixed maximum independent set in at most one vertex;
no fewer objects could cover $S$. This is the classical bipartite
matching/cover fact; it is not a new matching theorem.

Let $N=n+m$, and order the $N$ singleton/edge objects. Enumerate all
collections of between one and $r$ distinct objects. Every admissible
support appears as their union, and there are at most

\[
 \sum_{j=1}^r\binom Nj=O(N^r)
\]

collections for fixed $r$. Every such union has at most $2r$ vertices,
including inadmissible candidates. Its internal object universe has
$O(r^2)$ members. Enumerate internal covers, first by cardinality then
by the fixed object order, to obtain its canonical minimum cover. Emit
the support only at that collection. This takes $f(r)$ work per global
collection, emits every relevant support once, and requires no global
deduplication sort or additional logarithmic factor. Testing all independent
subsets and their column ranks costs another $f(r)$.

For $r\geq2$, a graph adjacency/coefficient table can be built in
$O(n^2)$, within $O(N^r)$. For $r=1$, the candidates are singletons
and individual edges; their internal adjacency and product coefficient
are supplied by the object itself, so no quadratic preprocessing is
necessary. Labels cost $O(\log n)$ bits. This distinction is needed
to retain the rank-one linear arithmetic bound. Forests have $m\leq n-1$
when nonempty, including disconnected cases, yielding $O(n^r)$.

**Constant-size local polytopes and Theorem A.** A feasible point of $P_S$
is a vertex exactly when its POSITIVE supported columns are independent.
If they are dependent, a sufficiently short supported kernel segment
expresses it as a nontrivial midpoint, contradicting extremality. Conversely
any midpoint decomposition must be zero wherever the point is zero;
independence then makes the two endpoints identical. Thus enumerating
column subsets of $S$, solving uniquely whenever the restricted columns
are independent, and checking nonnegativity and EVERY original equation
finds all vertices. Each vertex may be found more than once through zero
coordinates, but the bounded candidate list can be deduplicated in $f(r)$
work. No inversion of a singular chosen matrix is required.

At most $2^{2r}$ column subsets are tried. A nonempty compact slice has
a vertex, so the same procedure detects emptiness. It correctly handles
inconsistent right sides on dependent restricted rows. A compact polytope
is the convex hull of its vertices; affine Caratheodory then puts every
point in a simplex on at most $\dim P_S+1\leq r+1$ affinely independent
vertices. Enumerating all such vertex subsets gives a finite COVER by
simplices. They need not form a disjoint triangulation, and overlap does
not invalidate the normalized union formulation. Lower-dimensional slices
need smaller simplices, including single points. All enumeration constants
depend only on $r$.

For a simplex with vertex matrix $V_a$, let $W_a\succeq0$ be entrywise
nonnegative. Use exactly the displayed parent constraints

\[
 \sum_a\mathbf1^TW_a\mathbf1=1,\quad
 x=\sum_aV_aW_a\mathbf1,\quad
 z_{ij}=\sum_a(V_aW_aV_a^T)_{ij},\quad
 t_i\leq\sum_a(V_aW_aV_a^T)_{ii}.
\]

For $r\leq3$, every block has order at most four. The classical identity
$\mathrm{DNN}_k=\mathrm{CP}_k$, $k\leq4$, is therefore applicable
to each block, regardless of the original number of variables or the
rank of $W_a$. The relevant local original source is Anstreicher–Burer,
Section 2, Proposition 2 and Theorem 3 on PDF page 4, Corollary 4 on page 5;
Section 4, Theorem 7 on page 9 gives the triangulated-polytope consequence.
The repository's original PDF, rather than only an unreadable extracted
formula, was inspected; page extracts are retained in `source-extracts/`.
This is an imported established matrix theorem, not a claimed new proof
or a rational CP factorization algorithm.

For the FORWARD hull inclusion, first split each original atom into the
joint admissible-support law. Put each terminal atom into one covering
simplex, write it $V_a\beta$ with $\beta\geq0$, $\mathbf1^T\beta=1$,
and add its mass times $\beta\beta^T$ to that block. The mass and mean
equalities and all product equalities follow exactly. The square-moment
inequalities hold by the reduction and the common downward surplus.
Combine the same construction over a finite convex combination of
original atoms. This proves $H$ is contained in the projected lift.

For the REVERSE hull inclusion, factor each block as a FINITE sum
$W_a=\sum_jv_{aj}v_{aj}^T$ with $v_{aj}\geq0$. A nonzero factor has
$q_{aj}=\mathbf1^Tv_{aj}>0$; give the atom $V_av_{aj}/q_{aj}$ mass
$q_{aj}^2$. It is in the simplex and hence in $P$. The masses sum to
one, and direct substitution recovers every displayed mean and second
moment. Zero factors are omitted. If an entire block has zero mass,
entrywise nonnegativity forces the entire block to be zero; there is
no hidden zero-mass moment contribution. Finally subtract the same
nonnegative square surplus from every atom to obtain the exact proposed
$t$. This is a finite convex combination in $H$, proving equality.
If $P=\varnothing$, there are no nonempty simplices, and normalization
$0=1$ is infeasible, as required.

For closedness, normalization and entrywise nonnegativity put every $W$
entry between zero and one. The block-feasible normalized set is compact;
its graph-moment image is compact. The hypograph hull is that compact
image plus the closed cone that decreases selected square coordinates.
For any convergent sequence in this sum, choose a convergent subsequence
of the compact parts; the corresponding cone parts then converge and
remain in the cone. Thus the sum is closed. No general claim that sums
or projections of closed sets are closed is being used.

For TOTAL size, each block has only $O(r^2)$ scalar entries, scalar
nonnegativity inequalities, and fixed-order PSD data. Every column of
$V_a$ has nonzeros only on $S$, with $|S|\leq2r$. Therefore its map
affects at most $2r$ mean rows, $O(r^2)$ retained edge rows and at
most $2r$ square rows; each coefficient is a bounded sum of vertex
entries or their products. Do not materialize $V_aW_aV_a^T$ as a dense
$n\times n$ output. Sparse assembly has $f(r)$ nonzeros per block.
There are only $O(n+m+|L|)\leq O(N)$ visible coordinate rows. Together
with the canonical support count this proves the asserted total bound,
without an extra factor of $n$ or a sorting logarithm.

For rational input, all solves have size bounded by $r$. Fixed-size
determinant/rank tests yield vertex coordinates of polynomial encoding
length; the block-map coefficients use only boundedly many sums/products
of them. This gives the asserted rational construction bound. For real
input the corresponding count is an exact real-arithmetic statement;
the bit assertion is only for rational input. Exact SDP feasibility and
rational decomposition of arbitrary feasible blocks are not consequences
of this construction.

**Rational upper support and Theorem B.** If $P\ne\varnothing$ and a
hypograph-coordinate coefficient $e_i<0$, fix a feasible $u$ and let
$t_i\to-\infty$. The objective goes to $+\infty$. If all $e_i\geq0$,
choosing $t_i=u_i^2$ attains upper support at the atom level, including
when some $e_i=0$. Consequently its finite value is

\[
 \max_{u\in P}F(u),\qquad
 F(u)=c^Tu+\sum_{ij\in E}d_{ij}u_iu_j+\sum_{i\in L}e_i u_i^2.
\]

Compactness of $P$ guarantees a maximizer. Kernel splitting preserves
the linear and edge terms and does not decrease expected square terms,
so at least one admissible terminal atom has objective no smaller than
the starting maximizer. It is also in $P$, so it attains the same global
maximum. Thus maximizing over the generated $P_S$ is exact for every
fixed $r$, without CP=DNN or an SDP representation.

Set $Q_{ij}=Q_{ji}=d_{ij}/2$ and $Q_{ii}=e_i$ where appropriate, so
$F=c^Tu+u^TQu$ with symmetric $Q$. On a support $S$, enumerate all
nonempty $T\subseteq S$. Select a full row basis $B$ of $A_T$, with
the corresponding right side $h$. Check that EVERY remaining row has
the same dependency in its right side; otherwise this face is empty.
For a consistent face solve

\[
 \begin{pmatrix}2Q_T&-B^T\\ B&0\end{pmatrix}
 \binom u\lambda=\binom{-c_T}h.
\]

Skip singular systems. For nonsingular systems retain only nonnegative
solutions satisfying all original equations after zero extension. Each
retained point is feasible; inactive multiplier signs and a curvature
test are unnecessary for evaluating a candidate list, since no feasible
candidate can exceed the true maximum.

Completeness needs the singular argument, not a genericity assumption.
Choose a global maximizer on $P_S$ with the smallest positive support
$T$. It is strictly positive on $T$; all sufficiently small directions
in $\ker B$ are feasible. Stationarity gives the displayed system. If
it were singular, a nonzero null pair $(v,\mu)$ would satisfy

\[
 Bv=0,\qquad 2Q_Tv=B^T\mu.
\]

Full row rank of $B$ ensures $v\ne0$, since $v=0$ would give
$B^T\mu=0$ and then $\mu=0$. The row span of $B$ contains the
restricted conservation row, even if that particular row was not selected;
therefore $\mathbf1^Tv=0$ and $v$ has both signs. Also
$v^TQ_Tv=(Bv)^T\mu/2=0$, while stationarity gives
$(c_T+2Q_Tu)^Tv=0$. The expansion

\[
 F(u+\tau v)=F(u)+\tau(c_T+2Q_Tu)^Tv+\tau^2v^TQ_Tv
\]

is constant. The nonnegative feasible line interval has finite endpoints
in both directions; an endpoint loses a positive coordinate and remains
in every original row equation. It is another maximizer with smaller
positive support, a contradiction. Thus at least one global maximizer
has a NONSINGULAR enumerated system. This also handles flat objectives,
singular reduced Hessians, and zero-dimensional feasible faces. Keeping
dependent rows in the border instead of selecting $B$ would invalidate
the singular-skip rule; the parent correctly selects a basis first.

There are $f(r)$ faces per $S$, and bordered order is at most
$|T|+\operatorname{rank}A_T\leq3r$. Each solution and objective value
is rational. For fixed $r$, determinants and intermediate numerators
and denominators have polynomial length in the rational input length.
Evaluating $F$ at an atom with at most $2r$ coordinates uses only
$f(r)$ nonzero objective terms. Comparing the incumbent with one new
rational candidate does not form a cumulative product over all candidate
denominators. Total rational operations are $f(r)N^r$, and total bit
work is polynomial for fixed $r$. This is XP in $r$, not a bound
with parameter-independent exponent.

The same finite vertex checks detect $P=\varnothing$: otherwise a
feasible starting atom could be split to some admissible nonempty slice,
which has a vertex. The support of the empty hull is conventionally
$-\infty$; there is no attaining atom. On a nonempty domain with a
negative hypograph coefficient the answer is $+\infty$ with a downward
ray, again no attaining atom. The parent proof describes these cases;
the theorem's wording about an attaining atom must be read for finite
support on a nonempty domain. Adding this explicit qualification to the
statement would improve clarity, but is not a proof blocker.

For a supplied rational row $\ell(x,z,t)\leq\gamma$, comparing this
support with $\gamma$ validates it exactly, or returns a rational atom
violating it when finite and invalid. The closed hull is described by
all valid support halfspaces. This does not select a separating normal
for an arbitrary point, and does not impose a prescribed mean on an
optimizing atom law. No exact point-separation or fixed-mean envelope
claim should be inferred. Polynomial support optimization is compatible
with Theorem C's lack of any finite SDP lift.

**The rank-four eight-vertex PATH and Theorem C.** Let the four disjoint
pair equations be $p_i+q_i=1/4$, $i=1,\ldots,4$. Their rows are
independent. Use their sum as the first row and the first three pair rows
as the other rows, with right side $(1,1/4,1/4,1/4)$. The fourth pair
equation follows. This row change is invertible, so actual equality rank
is FOUR; the conservation equation is not a fifth independent resource.

Retain the four pair products and three bridge products in

\[
 p_1-q_1-p_2-q_2-p_3-q_3-p_4-q_4.
\]

This is a connected eight-vertex path with seven edges, bipartition
$\{p_1,p_2,p_3,p_4\}$, $\{q_1,q_2,q_3,q_4\}$, endpoint degree one
and every other degree two. No square coordinates or additional
inequalities are used in the original graph hull.

For any feasible atom define $v_i=4p_i\in[0,1]$. Direct identities are

\[
 v_i^2=4p_i-16p_iq_i,\qquad
 v_iv_{i+1}=4p_{i+1}-16q_ip_{i+1}.
\]

In particular the bridge uses the mean $p_{i+1}$. Replacing each
retained product by its graph coordinate defines a linear map on hull
coordinates that outputs the four means, four EXACT squares, and three
path products of $v$. Each original atom maps into

\[
 K(P_4)=\operatorname{conv}\{(v,(v_i^2)_{i=1}^4,
                    v_1v_2,v_2v_3,v_3v_4):v\in[0,1]^4\}.
\]

Conversely, every $v\in[0,1]^4$ has the feasible preimage
$p_i=v_i/4$, $q_i=(1-v_i)/4$. It yields exactly those moments.
Linear maps commute with finite convex combinations; both inclusions
hold for the ordinary convex hulls. The image is EXACTLY compact
$K(P_4)$, not an outer hull, a subset, a dense closure, or a diagonal
epigraph. Original $p,q$ squares were not silently added; pair products
and pair equations recover the needed latent squares.

The imported note is
`research-20261026-joint-convexification/directions/positive-tree-lifts/note.md`,
SHA256 `b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db`.
Its “Main result for review” and “Transfer to the positive path hull”
sections give no finite SDP lift for the positive path epigraph hull
$H(P_4)=K(P_4)+D_+$. They explicitly conclude the COMPACT $K(P_4)$
case: if $K(P_4)$ had a finite lift, adding the polyhedral cone $D_+$
would lift $H(P_4)$, a contradiction. The completed whole reviews
`positive-path-transfer-r1/review.md` and `positive-path-full-r2/review.md`
both review exactly this source hash and explicitly cover compact
$K(P_4)$, not just the epigraph hull or a selected relaxation. In the
latter, “Closed homogenization and duality,” lines 204–231 in the frozen
report, explains the recession/height-zero issue and this compact-hull
consequence. The former states the exact compact object at its beginning
and gives its transfer/duality argument later.

I checked that imported contract and the projection independently. I did
not propose a new all-power non-SOS argument or reclassify that prior
result as new work. Its accepted conclusion excludes arbitrary finite
products of PSD cones, auxiliary variables and real lift coefficients.
Affine images preserve that class of lifts. Therefore a finite SDP lift
of the present path graph hull would give one for $K(P_4)$, impossible.
This proves Theorem C at the requested strength. Non-SPN, a finite SOS
probe, or the order-five CP/DNN gap would establish much less and are
not used here.

The entire eight-coordinate support in this example is admissible:
an independent vertex set takes at most one endpoint from each pair edge;
the four pair column types are independent. Its local rank and dimension
are four. This confirms consistency with the general support reduction.
The next simplex order would be five, beyond the used CP=DNN identity,
but that observation is only explanatory. “Sharp” means failure of a
universal guarantee at rank four; it does not mean every rank-four
instance fails to have a lift.

**Strong baselines and the contribution actually supported.** The new
formulation is not merely a mean-level insertion of $Ax=b$ into a
termwise relaxation. It constrains the common law. The old generic
completely positive moment formulation already represents bounded
nonnegative equality domains exactly, but its CP cone is hard in general.
The new ingredient is the controlled union of low-dimensional support
slices, permitting small DNN blocks for $r\leq3$.

For a concrete independent strength diagnostic I used a rank-three
six-variable domain with pair sums $1/3$, and retained only
$p_1p_2,p_2p_3,p_1q_3$. The graph is the four-vertex path
$p_3-p_2-p_1-q_3$ plus two isolated vertices. The diagnostic supplies
an exact rational point satisfying full original-coordinate PSD, every
pairwise RLT inequality with the IMPLIED bounds $0\leq p_i,q_i\leq1/3$,
every second-moment resource equality, AND the exact retained one-row
graph hull. It violates an inequality valid on the three-row hull.
This is a reviewer-created diagnostic, not a promoted additional theorem
or contribution. Any reuse as a new research claim requires TWO OTHER
reviews under the user's rule.

Here are full certificates, so the comparison is not a weak baseline
assertion. In latent box variables set $m=(1/2,1/2,1/2)$ and

\[
 Y=\begin{pmatrix}1/2&3/8&3/8\\3/8&1/2&1/8\\3/8&1/8&1/2\end{pmatrix}.
\]

The covariance $Y-mm^T=(3I-ww^T)/8\succeq0$, $w=(-1,1,1)^T$,
since $w^Tw=3$. Thus the full bordered box moment matrix is PSD.
Apply the affine congruence for $p_i=v_i/3$, $q_i=(1-v_i)/3$ to
obtain all six means and the ENTIRE second-moment matrix $X$, including
nonedges and diagonals. All means are $1/6$, pair products are zero,
diagonal moments are $1/18$, and other moments are $1/24$ or $1/72$.
Congruence proves PSD. The script also checks all 15 principal minors
of the bordered latent matrix exactly, and every one of the 144 ordered
box-RLT slacks, whose minimum is zero.

For the row representation consisting of conservation and the first
two pair sums, the construction gives $Ax=b$ and $AX=bx^T$ exactly.
It also has $X\geq0$. More generally these imply all first-level
affine-RLT inequalities for this standard-form polytope: by LP duality
any valid nonnegative affine form on $P$ equals a nonnegative linear
combination of coordinates modulo its equations, absorbing a nonnegative
constant through conservation. The lifted product of two such forms is
nonnegative by $X\geq0$ and the row moment equalities. No higher-degree
RLT system is claimed.

The three retained values are $z_{p_1p_2}=1/24$ and
$z_{p_2p_3}=z_{p_1q_3}=1/72$. To certify membership in the entire
retained one-row hull, use each edge midpoint $(e_i+e_j)/2$ with mass
$4z_{ij}$, then put remaining mean mass at singleton atoms. The edge
masses are $1/6,1/18,1/18$; residual singleton masses in order
$(p_1,q_1,p_2,q_2,p_3,q_3)$ are
$(1/18,1/6,1/18,1/6,5/36,5/36)$. They are nonnegative, total mass
is one, and all retained means/products agree. This uses a separate
one-row extension, as the retained one-row hull baseline permits; it
does not assert that the same full $X$ is completely positive.

For $v\in[0,1]^3$,

\[
 v_1-v_1v_2-v_1v_3+v_2v_3
 =v_1(1-v_2)(1-v_3)+(1-v_1)v_2v_3\geq0.
\]

Substituting the pair equations gives the valid retained row
$9(-z_{p_1p_2}+z_{p_1q_3}+z_{p_2p_3})\geq0$. At the diagnostic
point its value is $-1/8$. Thus the exact hull does add strength beyond
that specified strong baseline on this fixture. The original theorem
does not need this new example for correctness, and it remains separate
from its already credited two-row/forest baseline examples. Neither
this comparison nor the parent checker establishes an advantage over
every other possible strengthening, or a measured runtime benefit.

The focused source comparison is as follows. All scientific paths below
are frozen and hashed; PDF pages mean the local original PDF's pages.

- `literature/papers/anstreicher2010-computable-representations-for-convex-hulls/original.pdf`,
  dated February 6, 2007 within the 2010 package: Section 2, Proposition 1,
  p.3; Proposition 2 and Theorem 3, p.4; Corollary 4, p.5; Section 4,
  Theorem 7, p.9. These already provide normalized CP simplex moments,
  the low-order DNN identity and dimension-three polytope/simplex lifts.
  Their Section 3, pp.5–8 also describes full PSD–RLT and its limits.
  The present parent should explicitly add Theorem 7, p.9 to its source
  discussion: it credits simplex transfer already, but cites only pp.1–5.
  This is an attribution improvement, not a missing mathematical premise.
- `literature/papers/locatelli2015-convex-envelopes-of-some-quadratic/original.pdf`,
  Section 2, Observation 2, p.3; Section 3, equation $3$, p.4. These are
  existing simplex clique-face optimization/envelope results. Its local
  introduction already refers to the more general maximal-convex-face
  SDP method. Calling an application “joint” or using arbitrary support
  directions alone is not a novelty distinction. The inspected results
  do not state this arbitrary-resource-rank bipartite enumeration and
  the rank-three/rank-four boundary.
- `literature/papers/burer2009-on-the-copositive-representation-of/original.pdf`,
  Section 2, Proposition 2.1 and Lemma 2.2, pp.4–5; Corollary 2.5, p.6.
  This is the old bounded nonnegative-equality CP moment framework,
  including the role of squared equations and zero-mass directions.
  It does not make a high-order CP cone an SDP merely from equality
  rank three. The rank-sensitive local slices provide that extra step.
- `literature/papers/pia2026-treewidth-and-the-complexity-of/fulltext.md`,
  Introduction, local p.1, and Theorem 1, local p.4. Fixed-dimensional
  quadratic face enumeration is explicitly existing. Its $O(n^2)$
  forest algorithm concerns a BOX with arbitrary diagonal signs, a
  different domain from the resource slice here. Neither theorem can
  be obtained from the other by silently adding arbitrary constraints.
- `results/common-factor-fixed-linking-optimization.md`, Theorem 1 and
  signed/zero Corollary 1b, already proves polynomial support optimization
  for a common-factor star with fixed linking constraints, potentially
  algebraic optimizers. The present parent is not the first star or
  fixed-linking tractability result. Its arbitrary bipartite graph,
  explicit $N^r$ count and rational quadratic optimizer are the
  particular consequences to assess.
- `research-20261026-joint-convexification/directions/row-coupling/note.md`,
  Section 1, Lemma 1 and Corollary 1, already contains the arbitrary-
  matrix joint kernel split. Section 3 supplies the two-row low-order
  lift; Section 4 identifies the exact one-row baseline. The new parent
  must not recast this kernel mechanism as new.
- `research-20261026-joint-convexification/directions/two-row-path-followup/review.md`,
  especially its forest-support count, normalized block lift, support
  oracle, and source comparison, already gives the rank-two forest
  $O(n^2)$ consequence. It is a prior candidate report, not a replacement
  for two independent reviews of the present result. The present proof
  does not rely on accepting its verdict.
- The positive-path note and its two completed whole reviews supply the
  arbitrary-lift obstruction described above. The old fan matrix,
  general nonrepresentability machinery and that entire positive-path
  theorem remain imported ingredients; the present new deduction is
  the resource-rank-four path projection.

I also inspected the abstract/domain distinction in the local Gusev
quadratic GDP hull paper and the relevant three-variable tightness/four-
variable specified-relaxation statements in the Burer 2025 local text.
They give no basis for claiming a new generic perspective reformulation
or inferring arbitrary nonrepresentability from a relaxation gap.
These limited local comparisons are not a comprehensive priority search.
No external priority conclusion is justified or attempted.

The meaningful proposed contribution is therefore the efficient
$O((n+m)^r)$ generation of all needed bipartite supports, together with
their LOCAL dimension bound, its exact rank-at-most-three sparse SDP
application, the resulting rational fixed-rank support oracle, and the
explicit sharp rank-four PATH transfer. These are useful structural and
algorithmic consequences of established ingredients. Merely restating
kernel splitting, matching theory, CP4=DNN, simplex triangulation,
stationary enumeration, or the earlier positive-path obstruction would
not be an additional contribution. The $r=1$ and much of $r=2$
content are particularly close to existing local work.

**Boundary cases and practical limits.** The proof requires nonnegativity,
conservation, the actual full equality rank, and bipartiteness. It includes
empty domains, singleton slices, isolated graph vertices, repeated columns,
local rank loss, forced zeros and singular blocks. Optional square
hypographs may be omitted entirely. Rational support can use arbitrary
signed linear and retained-product coefficients, but must have nonnegative
square-hypograph coefficients for a finite upper value on a nonempty
domain. Rational data are needed for the rational bit/oracle claim;
the real-coefficient representation statement has its separate meaning.

Additional coordinate caps and inequalities are not obtained by intersecting
the old hull and claiming exactness. For example, an independent-set split
on a two-variable simplex can use its endpoints, which violate newly added
upper caps below one. Exact squares fail because the split increases their
moments; square epigraphs have the wrong direction for the same reason.
Extra integrality is not covered. Conversely an upper bound already IMPLIED
by the equations and nonnegativity changes no domain; the $1/3$ bounds
used in the baseline comparison are of that kind. These distinctions are
material, not cosmetic qualifications.

Worst-case $O(n^3)$ size on sparse rank-three blocks, and $O(n^{2r})$
when $m=\Theta(n^2)$, can be substantial. The constants in all-vertex
simplex covers and internal canonical tests also depend on rank. The
fixed-rank oracle is a finite enumeration method, not a demonstrated
fast separator in a solver. Deleting disjunct blocks from the exact
normalized-union lift generally gives an inner hull, not a valid outer
relaxation; selective use needs a separately justified outer construction.
No solver integration or benchmark evidence was produced here. The likely
practical use is on selected small or sparse allocation blocks, with that
scope preserved.

**Targeted checks and final disposition.** Actual commands and their
results are recorded in [commands.md](commands.md). I replayed the frozen
parent script in a separate review-local mirrored root; its generated
`checks.json` agrees exactly with the frozen saved parent result. It
reproduces 512 fixed-three-by-three graphs, 30,455 covered supports,
1,067 rank tests, 64 cube reconstructions, 14 support comparisons and
81 rank-four projection points. This verifies the saved result and
command report; it is not my proof or an independent review in itself.

The independently written [independent_check.py](independent_check.py)
uses only standard-library rational arithmetic. Its latest run passed;
[independent-results.json](independent-results.json) and
[independent-run.log](independent-run.log) retain output. Distinct checks
include 50 kernel-splitting cases with 352 terminal atoms; all 64 graphs
on a fixed two-by-three partition and their 1,984 induced nonempty
supports; 3,926 canonical emissions across ranks one through three;
analytically known interior matching optima at ranks one through five,
including support $2r$; flat singular systems and dependent/inconsistent
row cases; cube/square/empty vertex counts 8/4/0; a multi-factor normalized
CP4 reconstruction with a zero factor; the strong-baseline diagnostic;
and coefficientwise polynomial verification of all four square identities,
three bridge identities and four pair equations for the rank-four path.
The last check is a polynomial identity check rather than another finite
projection grid. All tests are finite; none establishes universal
completeness, the imported no-lift theorem, or novelty.

The proofs above supply the universal assertions. I found no correction
needed to those assertions. Recommended editorial refinements are to
qualify attainment explicitly for finite nonempty support and to credit
Anstreicher–Burer Theorem 7, p.9, alongside its simplex results. There is
no authorization here to modify the parent note, and I have not done so.

Final recommendation: accept A, B and C mathematically after the required
second OTHER independent whole-result review concurs. Keep external
priority and runtime claims open. Keep this review's extra baseline
diagnostic unpromoted until it receives two OTHER reviews. This report
counts once as an end-to-end review of all three new parent theorems;
parent finite checks, the parent author's own argument, and prior reviews
of imported components do not supply the remaining new-result review.
