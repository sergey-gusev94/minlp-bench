# Bipartite product hulls: three resource rows permit small SDP blocks; four can prevent every finite lift

Status: new parent-authored candidate. Two OTHER agents must independently
review the entire result before acceptance. No external-priority or solver
performance claim is made. All sources are in this repository.

The main candidate is a resource-rank boundary. On a nonnegative slice with
a conservation row, bipartite retained products have an exact finite SDP
construction when the equality rank is at most three. For a fixed rank r,
the number of local slices is O((n+m)^r), where m is the number of observed
edges. Forests therefore give O(n^r). At rank four, even a path can have a
product hull with no finite SDP lift of any size. Nevertheless the same
support reduction gives rational support optimization in polynomial time
for every fixed r. Representation and optimization are distinct here.

This extends the two-row kernel reduction and the new forest follow-up;
it does not introduce a new matching theorem, a new CP identity, or a new
all-power obstruction. The four-row obstruction imports the already reviewed
positive-P4 theorem through an explicit affine projection.

## 1. Domain and conclusions

Let G=(V,E) be a finite simple bipartite graph on n vertices with m edges.
Let A be an r-by-n real matrix of full row rank, with its first row equal
to the all-ones row. Let b_1=1 and put

    P={u>=0: Au=b}.

Thus P is compact, though it may be empty or lower dimensional. Necessarily
1<=r<=n. For any selected L subset of V, consider the ordinary hull

    H=conv{(u,(u_i*u_j)_(ij in E),t): u in P,
                                             t_i<=u_i^2 (i in L)}.       (1)

Taking L empty gives the graph hull without square coordinates. The square
coordinates in (1) are HYPOgraphs. Arbitrary coordinate caps, exact-square
coordinates, square epigraphs, extra inequalities or integrality are not
included. Those restrictions do not inherit the result merely by being
intersected with the hull afterward.

**Theorem A, candidate.** If r<=3, (1) has an exact finite SDP lift with
O((n+m)^r) blocks, each of order at most r+1. The full variable, constraint
and sparse coefficient counts have this order for fixed r. Rational A,b
give rational coefficients of polynomial encoding length and a construction
using O((n+m)^r) rational operations/comparisons, with constants depending
on r. No exact SDP feasibility or rational CP factorization algorithm is
asserted. For a forest, n+m=O(n).

**Theorem B, candidate.** For each fixed r, rational A,b and a rational
linear support direction for (1), its support value and an attaining atom
are computable with f(r)*(n+m)^r rational operations/comparisons and
polynomial bit work. An attaining u has at most 2r positive coordinates.
For a finite upper support value, all coefficients on the unrestricted
hypograph coordinates must be nonnegative. A negative one gives +infinity
on any nonempty P. This is a support/affine-cut-validation oracle, not an
exact point-separation or fixed-mean envelope algorithm.
The dependence is XP in r: the exponent of n+m grows with r, rather than
being independent of that parameter.

**Theorem C, candidate.** The rank-three range in Theorem A is sharp as a
universal guarantee: there is a rational rank-four slice P and a path G on
eight variables for which the graph hull, with L empty, has no finite SDP
lift. Thus no larger universal rank range is possible even for forests.

## 2. The common-law support reduction works at every rank

Call S admissible if the columns A_I are linearly independent for EVERY
independent vertex set I of the induced graph G[S]. This property is
inherited by subsets. If a positive support S is not admissible, take
nonzero d supported on an independent I subset of S with Ad=0. The
conservation row gives sum d=0, so d has both signs. Define

    a=min_(d_i<0) u_i/(-d_i),
    c=min_(d_i>0) u_i/d_i,
    u^+=u+a*d, u^-=u-c*d, p=c/(a+c).

Both endpoints stay nonnegative, satisfy the SAME equations Au=b, and
lose positive support. Their weighted mean is u. Moreover

    p*u_i^+*u_j^+ + (1-p)*u_i^-*u_j^-
       =u_i*u_j+a*c*d_i*d_j.                              (2)

For every observed edge, d_i*d_j=0 because I is independent. Hence the
same law preserves the entire retained product vector. Square moments
increase by a*c*d_i^2. Repeat on every branch. Supports strictly shrink,
so after finitely many steps every terminal support is admissible.

For a starting hypograph vector t, let s_i>=u_i^2>=t_i be the terminal
law's square means. Assign each terminal atom its own square minus the
same surplus s_i-t_i. Its hypograph inequality holds pointwise and its
mean is t_i. This proves the joint-vector reduction, not merely a scalar
objective statement. It does not preserve exact squares.

This is the established independent-set kernel argument with a general
row matrix. The two-row source and the forest follow-up already prove
its essential mechanism. The new consequence below uses bipartite matching
to control support count AND local dimension at higher resource rank.

## 3. Bipartite matching controls count and dimension

Let S be admissible, k=|S| and s=rank A_S. Every independent I subset of
S has |I|<=s, hence alpha(G[S])<=s. A bipartition also supplies an
independent set of size at least ceil(k/2). Therefore

    |S|<=2s<=2r,          dim P_S<=|S|-s<=s<=r,             (3)

where P_S=P intersect {u outside S=0}. This remains valid when its affine
slice has smaller actual dimension or is empty.

We also need to generate these supports without enumerating all 2r-subsets.
The classical bipartite matching principle gives a cover of S by exactly
alpha(G[S]) objects, each an edge or a singleton. Here is a proof to make
the required contract explicit.

Take a maximum matching M of a bipartite graph with parts X,Y. Start at
unmatched X vertices, traverse unmatched edges from X to Y and matching
edges back to X, and let Z be the reached vertices. No unmatched Y vertex
is reached, since that would produce an augmenting path. The set
(X minus Z) union (Y intersect Z) covers all edges. Exactly one endpoint
of every matched edge belongs to it, and no unmatched vertex does; its
size is |M|. Its complement is independent of size |S|-|M|. Conversely
any independent set uses at most one endpoint of each matching edge,
so has size at most |S|-|M|. Thus alpha=|S|-|M|.

Now take the matching edges. For each unmatched nonisolated vertex, add
one incident edge; for each isolated vertex, add its singleton. Unmatched
vertices are pairwise nonadjacent, or the matching could be enlarged.
The added objects are distinct and the total is |S|-|M|=alpha. Every
vertex is covered. A cover cannot use fewer objects, since each object
contains at most one vertex of a maximum independent set.

Consequently every admissible S is the union of at most r objects from
the universe consisting of n singleton vertices and m edges. There are
at most

    K<=sum_(j=1)^r binomial(n+m,j)=O((n+m)^r)               (4)

such object collections. Some collections have the same union. To avoid
a sorting logarithm, fix an ordering of the objects. For each generated
S, compute its canonical smallest cover: first minimize the number of
objects, then choose the first cover in that ordering. Emit S only when
the generated collection is this canonical cover. Since |S|<=2r, the
canonical test enumerates only f(r) internal object collections. Thus
each support is emitted once. Test admissibility by enumerating all
independent subsets of S and their constant-size column ranks, then
discard empty row slices.

For r>=2 an n-by-n adjacency table costs O(n^2), within (4), and makes
the internal graph tests constant-size. For r=1, objects themselves are
singletons/edges and no adjacency table is required. These are arithmetic
and comparison counts. Label and rational bit costs remain polynomial.
The bounds concern this construction, not minimum possible lift size.

## 4. Exact small-block lift for r<=3

Every vertex of P_S has linearly independent positive supported columns:
otherwise a small supported kernel segment contradicts extremality.
Conversely, any nonnegative solution supported on independent columns is
a vertex, because it is the unique row-feasible point on that coordinate
face. Enumerate all column subsets of S of size at most s, solve the
constant-size systems, check every original row and nonnegativity, and
remove duplicates. This includes smaller supports, tied columns,
threshold-like degeneracies and lower-dimensional domains without
division by a vanished determinant.

There are at most 2^(2r) candidate vertices, a constant for fixed r. Cover
P_S by simplices formed from at most dim(P_S)+1 affinely independent
vertices. Caratheodory's theorem proves coverage. A triangulation can
remove redundancy, but is not required for the size bound. When r<=3,
every simplex has at most four vertices. All vertices and simplex maps
are rational of polynomial bit length for rational A,b.

Let V_a have the simplex vertices as columns. Introduce W_a>=0 entrywise
and W_a positive semidefinite, and impose

    sum_a 1^T W_a 1=1,
    x=sum_a V_a W_a 1,
    z_ij=sum_a (V_a W_a V_a^T)_ij       (ij in E),
    t_i<=sum_a (V_a W_a V_a^T)_ii       (i in L).            (5)

All blocks have order at most r+1<=4. Every original atom first has the
common-law support decomposition above. Each terminal atom lies in a
simplex; its barycentric vector beta and mass lambda contribute
lambda*beta*beta^T to that block. This proves the forward inclusion.

For the reverse inclusion use the classical identity DNN_k=CP_k for
k<=4. Write W_a=sum_j v_aj v_aj^T with v_aj>=0. A nonzero vector gives
mass (1^T v_aj)^2 and normalized barycentric vector v_aj/(1^T v_aj).
The resulting row-feasible atoms reproduce every coordinate in (5).
Their masses sum to one. Constant downward square surplus recovers t.
Zero vectors require no division. Thus (5) is the ordinary hull (1).

The graph moment image is compact: normalization and entrywise
nonnegativity bound every W entry between zero and one. Adding a closed
downward cone in t preserves closedness, by taking a subsequence in the
compact component. Empty P gives no nonempty simplices and makes mass
normalization infeasible. Each block affects only 2r original coordinates
and at most O(r^2) retained moments, so the TOTAL sparse coefficient count
has order (4), rather than being multiplied by n. This proves Theorem A.

These are CP/simplex and triangulation ingredients already established
by Anstreicher--Burer, not new low-dimensional moment-cone results. The
new content proposed is their rank-sensitive bipartite application and
the sharp obstruction at the next rank.

## 5. Rational support without a conic solve, for every fixed rank

For a finite upper support direction, maximize on P

    F(u)=c^T u+sum_(ij in E) d_ij*u_i*u_j
                       +sum_(i in L) e_i*u_i^2, e_i>=0.   (6)

The support reduction preserves all means/products and increases the
nonnegatively weighted squares. A terminal atom therefore has value at
least the starting atom. It suffices to maximize over the generated P_S.
Unlike (5), this argument does not require r<=3 or CP=DNN.

Here is a complete rational quadratic algorithm on one such slice. Write
F=c^T u+u^T Q u. Enumerate every nonempty T subset of S. Select independent
rows B of A_T and the corresponding right side h, and reject inconsistent
remaining rows. Solve the bordered stationary system

    [2Q_T  -B^T] [u     ] = [-c_T],
    [B       0 ] [lambda]   [h   ].                       (7)

Skip singular systems. For a nonsingular system, require u>=0 and all
original equations, then evaluate F. Choose the largest candidate value.
No curvature or inactive KKT sign check is necessary: every evaluated
candidate is feasible, and the list contains a global maximizer.

To prove the latter, choose a maximizer of minimum positive support T.
It is stationary on the relative interior of its coordinate face. If
(7) were singular, a null vector (v,mu) would satisfy Bv=0 and
2Q_T v=B^T mu. Full row rank of B forces v nonzero. The conservation
row also gives 1^T v=0. Stationarity and v^T Q_T v=0 imply that F is
constant on u+tau*v. Moving to an endpoint of the feasible interval
loses support and preserves the maximum, a contradiction. Thus (7) is
nonsingular on a minimum-support maximizer. Zero-dimensional faces are
covered by the same system; a nonempty compact slice always supplies
at least one candidate.

Each support uses only f(r) systems of order at most 3r. Solutions,
values and comparisons are rational. A bounded number of input rationals
and fixed-size determinants per candidate have polynomial encoding length;
best-value comparisons do not multiply all denominators together. This
proves Theorem B, including a rational attaining atom with support <=2r.
An empty domain is detected by the vertex feasibility step. A negative
hypograph coefficient gives an explicit downward unbounded ray instead.

The full upper support family is an exact description of the closed hull.
The algorithm validates a specified rational affine row and returns an
attaining counterexample when that row is invalid. It does not choose
an optimal separating normal for an arbitrary supplied point. No exact
SDP solution, point-separation algorithm or fixed-mean envelope value
is obtained in a single call.

## 6. Four rows and a path can already forbid every finite SDP lift

Use variables (p_i,q_i), i=1,...,4, and the four independent equations

    p_i+q_i=1/4,    p_i,q_i>=0.                           (8)

Their sum is the conservation row; an invertible row change makes it the
first row of A, so this is rank r=4 in exactly the convention above.
Let G be the eight-vertex path

    p_1--q_1--p_2--q_2--p_3--q_3--p_4--q_4.

Its edges are the four pair edges p_i--q_i and the three bridges
q_i--p_(i+1). It has maximum degree two and is bipartite. Retain means
and these SEVEN products;
do not add any square coordinates.

At each generating point put v_i=4p_i. Then 0<=v_i<=1, and

    v_i^2=4p_i-16(p_i*q_i),
    v_i*v_(i+1)=4p_(i+1)-16(q_i*p_(i+1)).                 (9)

Thus an affine map of the graph coordinates gives every mean, exact
square, and path product of the positive four-vertex path K(P4).
Conversely any v in [0,1]^4 gives p_i=v_i/4 and q_i=(1-v_i)/4,
which satisfies (8) and maps to precisely those moments. Taking convex
hulls commutes with this linear map, so the image is EXACTLY K(P4),
not an outer approximation or a subset.

The already reviewed positive-P4 theorem states that K(P4) admits no
finite SDP lift of arbitrary auxiliary dimension or matrix orders.
A linear image of a finite SDP lift would again have a finite SDP lift.
Therefore the path product hull in (8) has none. This proves Theorem C.
Only this precise imported K(P4) contract is needed; failure of a selected
PSD--RLT relaxation would not establish the conclusion.

The example is also compatible with the support argument. Its full eight
columns are admissible: every independent set contains at most one
endpoint of each pair edge, whose four column types are independent.
The local slice has dimension four. The rank-three method would need a
five-vertex simplex block here, where CP=DNN is no longer true. This is
a structural explanation, not the nonrepresentability proof; (9) supplies
the proof.

## 7. Sources, checks and contribution limits

This note imports the independent-set kernel mechanism from
`directions/row-coupling/note.md`, Sections 1--3, and the new forest
specialization in `directions/two-row-path-followup/review.md`. The latter
is itself awaiting two other whole reviews. The general-rank argument
is given in full above and does not rely on a verdict about that report.
The one-row clique/simplex principle has older Locatelli antecedents;
the matching/cover principle used here is classical and proved above.

For low-dimensional CP and simplex transfer, the parent read
`literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md`,
local pages 1--5, especially Section 2, Propositions 1--2, Theorem 3 and
Corollary 4. The matrix-factorization theorem itself is established
background, not a new claim. The extracted Maxfield--Minc full text
contains only publisher notices; it is not claimed as a readable proof.

For the negative theorem the precise local source is
`directions/positive-tree-lifts/note.md`, SHA-256
`b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db`,
with completed whole reviews `positive-path-transfer-r1` and
`positive-path-full-r2`. They prove the COMPACT exact-square hull K(P4)
as well as its diagonal epigraph version. Equation (9) uses K(P4).

The candidate does not claim that adding an arbitrary fourth row always
destroys representability. It supplies a sharp universal rank guarantee
and an explicit path counterexample. It also does not claim a new
generic quadratic-programming algorithm: fixed-size active-face enumeration
is classical. The proposed contribution is the O((n+m)^r) support reduction
for bipartite graphs, the exact low-rank SDP application, and the sharp
rank-four transfer. Practical promise is selective use on sparse allocation
blocks; full O(n^3) construction can still be expensive. Unknown local or
external prior results may narrow the contribution. A focused literature
comparison and TWO complete independent reviews remain necessary.

`check_exact.py` supplies finite exact diagnostics, including all labelled
three-by-three bipartite graphs, degenerate rank tests, a rank-three cube
slice and the rank-four projection. Such tests do not prove the universal
theorems, CP identity or publication priority. Targeted execution and its
actual results are recorded separately after the checker is run.
