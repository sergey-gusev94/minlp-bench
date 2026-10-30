# Exact one-core minimization by maximal parametric cuts

Author candidate, 27 October 2026. Provisional; zero OTHER votes. Root
suggested a chord-slope min-cut continuation and is coauthor. Three fresh
OTHER entire reviews and independent prior assessment are required before
promotion. The frozen coefficient theorem is unchanged. No new general
parametric-cut algorithm or external-priority claim is made.

For the one-core submodular coefficient class, exact global minimization
reduces to at most 2n+1 maximal minimum-cut computations and at most n+1
univariate quadratics. Rational inputs give a rational minimizing point
and value in polynomial bit time. Zero-weight leaves remain coupled;
the algorithm neither peels them nor uses a limiting perturbation.

## 1. Input, output and scope

There is one scalar core x and n>=0 leaves z_i, all in [0,1]. The input is

    f(x,z)=r x^2+v x+c+sum_i(a_i z_i+d_i z_i^2)
              +sum_(i<j)c_ij z_i z_j
              -2(s_0+s_1 x)sum_i w_i z_i,             (1)

with arbitrary rational r,v,c,s_0,s_1, nonnegative rational w_i,
nonpositive rational c_ij and d_i. Zero/missing pairs and zero weights
are allowed. Store the nonzero leaf pairs explicitly; let e be their
number. The base theorem has no extra constraints; Section 7 separately
allows precedence orders. Core complementation
can align an equally oriented core-edge sign class, but arbitrary mixed
signs with a fixed negative leaf graph are not included.

The algorithm returns the exact minimum mu, a rational x* in [0,1],
a Boolean leaf vector z* and a finite maximal-cut/chord/scalar trace.
If mu<0, this is a negative-evaluation witness; if mu>=0, it decides box
nonnegativity exactly. Evaluation at the returned point is a separating
linear functional for the cone of box-nonnegative EXPANDED polynomial coefficient vectors.
This is a coefficient-validity/separation oracle on the stated class,
not an ordinary dense moment-hull membership oracle or an SOS Gram
recovery procedure. It does not require the previous C2 theorem as an
accepted premise: all minimization arguments are reconstructed here.

For fixed other variables each leaf restriction is concave, because
d_i<=0. Successively choose a no-worse endpoint of each leaf. A Boolean
minimizer therefore exists. On Boolean leaves replace a_i by a_i+d_i
and discard d_i. Define the normalized submodular set function

    F(S)=sum_(i in S)(a_i+d_i)+sum_(i<j in S)c_ij,
    W(S)=sum_(i in S)w_i, lambda(x)=2(s_0+s_1 x).

Then

    min_z f(x,z)=r x^2+v x+c+min_S[F(S)-lambda(x)W(S)]. (2)

The minimum over continuous leaves equals the Boolean minimum. The final
Boolean witness attains the ORIGINAL polynomial as well.

## 2. One exact maximal-minimizer call

For rational lambda, let M(lambda) be the inclusionwise-largest minimizer
of F(S)-lambda W(S). Submodularity makes minimizers closed under union
and intersection, so this largest member exists and is unique.

Here is an explicit cut reduction, with selected leaves on the SOURCE
side. Put b_ij=-c_ij>=0 for i<j and

    t_i=(a_i+d_i)-lambda w_i-sum_(j>i)b_ij.

Use n+2 vertices, source s and sink t. Add arc i->j of capacity b_ij
for each nonzero pair i<j. If t_i>=0 add i->t of capacity t_i; if t_i<0
add s->i of capacity -t_i. Omit zero arcs. The cut for subset S has cost

    F(S)-lambda W(S)-sum_(i:t_i<0)t_i.               (3)

This follows from -b_ij z_i z_j=b_ij z_i(1-z_j)-b_ij z_i and the two
unary cases. All capacities are nonnegative rationals. There are at most
e+n original arcs, and no infinite-capacity pinning is needed.

Run an exact maximum-flow algorithm to completion. In its positive-
residual graph, let R_t be all vertices that can REACH the sink. The
source is outside R_t. The complement V\R_t is the GREATEST source-side
minimum cut; take its leaf vertices as M(lambda).

To verify this tie rule, any minimum cut has zero outgoing residual
capacity: its capacity minus the max-flow value is the sum of outgoing
residual capacities, including reverse residuals. Therefore its source
side is residual-closed and cannot contain a vertex reaching the sink.
Conversely V\R_t contains the source, excludes the sink, and has no
positive residual arc to R_t, so its cut capacity equals the flow value.
It contains every minimum source side. Isolated vertices and zero arcs
are handled automatically. No infinitesimal perturbation, guessed tie
ordering or additional optimization is used.

An exact Edmonds--Karp implementation suffices. Start with zero flow;
each residual-path augmentation preserves capacity bounds and flow
conservation. When no source-to-sink residual path remains, the cut
V\R_t has capacity equal to the flow, proving optimality by weak
duality. Scale a query's rational capacities to integers; choose shortest
augmenting paths by BFS, with
arbitrary deterministic choices among paths of equal length. Distances
from the source never decrease. A directed residual arc saturated on a
shortest path cannot become critical again until its tail distance has
increased by at least two: its reverse must first occur on a later
augmenting path. Thus each directed arc is critical O(n+2) times, and
there are O((n+2)(e+n+1)) augmentations. Each BFS/update costs
O(e+n+1), using adjacency lists. One query costs

    O((n+2)(e+n+1)^2) arithmetic operations/comparisons. (4)

The residual complement rule works for ANY maximum flow; it is not a
claim that the BFS's usual reachable source cut is maximal. That usual
source-reachable set is the smallest source side and is insufficient
for the chord stopping test below.

## 3. Monotone maximal minimizers with zero weights

If alpha<beta, A=M(alpha) and B=M(beta), then A subseteq B, even when
some weights vanish. Optimality and submodularity give

    (beta-alpha)W(A\B)<=0.

Thus W(A\B)=0. Equality must hold in the underlying inequalities, so
A union B is also a minimizer at beta. The maximality of B forces
A union B=B. This is the step that a positive-weight-only nesting proof
would miss.

If A and B have the same weight, the two endpoint optimality inequalities
also give F(A)=F(B). They are then both minimizers at alpha, and maximality
of A gives B subseteq A. Hence A=B. Consequently every STRICT change of
maximal minimizer adds at least one positive-weight vertex. There are
at most p such changes, where p is the number of positive weights.
Zero-weight vertices can join a change, or remain fixed at both ends.

Let alpha=min(lambda(0),lambda(1)), beta=max(lambda(0),lambda(1)). It is
unnecessary to force a chain from empty to all leaves. M(alpha) and
M(beta) may be neither empty nor all, because zero-weight or strongly
preferred vertices can remain fixed. That causes no loss for (2).

## 4. Recursive chord-slope decomposition

If n=0, use the single empty pattern and no cuts. If all weights are
zero, use one call at lambda=0; its pattern minimizes F independently of
x. If s_1=0, one call at lambda=2s_0 suffices. Otherwise query A=M(alpha)
and B=M(beta), with alpha<beta, and use this procedure:

    Chain(a,A,b,B):
        if A=B: return [A]
        gamma=(F(B)-F(A))/(W(B)-W(A))
        C=M(gamma)
        if C=B: return [A,B]
        return Chain(a,A,gamma,C)
               followed by Chain(gamma,C,b,B), dropping duplicate C.

The denominator is positive by Section 3. Endpoint optimality gives
 a<=gamma<=b. In fact gamma>a: if gamma=a, A and B tie at a and
maximality of A contradicts A proper subset B. By monotonicity,
A subseteq C subseteq B; if gamma=b, C=B.

If C=B, A and B tie and minimize at gamma. A minimizes at both a and
gamma, so its affine cost lies below every subset cost on [a,gamma].
Likewise B minimizes on [gamma,b]. Thus these TWO patterns already
represent the exact lower envelope on this whole interval. Intermediate
sets tied only at gamma need not be listed.

If C!=B, it is STRICTLY between A and B. It cannot equal A, since their
chord tie would then make B a minimizer too and maximality would give
C=B. Moreover its cost at gamma is strictly below the common chord
value. Both weight increments are positive: equal weight with A or B
would make the strictly smaller intercept dominate that endpoint at its
own parameter, contradicting endpoint optimality. Both child intervals
therefore have the same valid contracts, with fewer changing vertices.
Induction proves termination and the exact pointwise lower envelope.

Every terminal strict interval consumes a disjoint nonempty set of
positive-weight vertices. If there are k terminal strict intervals,
k<=p<=n. The full binary recursion has k-1 split nodes and k terminal
nodes, hence at most 2k-1 chord queries, plus the two endpoint queries.
For n>=1 there are at most 2n+1 maximum-flow calls and at most n+1
returned patterns. Repeated rational query parameters can be cached;
this only improves the bound. Equal endpoint sets require only the two
endpoint calls and one pattern. The special constant/zero-weight cases
use one call. The prototype uses an explicit stack, avoiding an
implementation recursion-depth limit.

## 5. Exact scalar minimization and witness

For each returned pattern S form

    g_S(x)=r x^2+[v-2s_1 W(S)]x+c+F(S)-2s_0 W(S).    (5)

The chain proof gives min_S g_S(x)=min_z f(x,z) for EVERY x in [0,1].
Taking the minimum over x commutes with this finite list. It is safe to
minimize each g_S on the entire scalar interval, not just where S is a
maximal minimizer: each pair (x,S) is a genuine feasible point.

For r>0 compare x=0,1 and the stationary rational point
-[v-2s_1 W(S)]/(2r) if it is in [0,1]. For r<=0 compare the endpoints;
a constant quadratic needs no special division. Choose the smallest
result, breaking ties deterministically. These are at most n+1 exact
univariate quadratics. They handle either sign of s_1, affine/concave/
convex core, all-zero weights, zero-width parameter range and all ties.
All selected leaves are Boolean, so the returned witness is rational.

## 6. Rational bit and data costs

The model is explicitly encoded: its n leaf entries, e pair entries,
indices and all rational coefficients are listed. Let B be their FULL
raw binary input length, including signs, every numerator and positive
denominator before cancellation, n and indices. Bounds below do not
replace B by reduced denominator lengths or normalized objective size.
For n=0 the scalar routine alone has polynomial bit cost.

Take D as the product of all input denominators. Its bit length is O(B).
Every input coefficient is an integer over D, with O(B) bits. Every
F(S),W(S) is therefore an integer over D with
H=O(B+log(n+e+2)) bits. Each chord parameter is a ratio of TWO such
integer differences. It has O(H) numerator/denominator bits, independent
of recursion depth: recompute F,W from the ORIGINAL input, rather than
nesting recursively constructed algebraic expressions. Endpoint
parameters have the same bound. This also covers very small positive
weights and avoids a numerical gap or minimum-weight assumption.

For lambda=P/Q, every query capacity has denominator dividing DQ and
O(H)-bit numerator when written over DQ. Scale the network by DQ (or
its smaller common denominator) to nonnegative integers. Integer residuals
and flows stay bounded by the sum of capacities, with O(H) bits including
the log(e+n+1) factor. Exact BFS augmentation uses only comparisons,
addition, subtraction and minima on these integers. No denominator grows
with the number of augmentations. Rebuilding every query from original
F,W also prevents cross-query denominator multiplication.

Combining (4) with at most 2n+1 calls gives

    O((n+1)(n+2)(e+n+1)^2) rational-arithmetic operations/comparisons, (6)

plus input normalization and scalar routines of smaller polynomial cost.
With ordinary exact integer arithmetic, an O(H^3) bit bound per rational
operation/gcd/quotient is a safe conservative choice. Input denominator
products and gcds also fit polynomial cost. For example the complete
algorithm fits

    O(B^3+(n+1)(n+2)(e+n+1)^2 H^3) bit operations.     (7)

This is a deliberately loose bound, not an optimized flow complexity.
It does not assert a strongly polynomial bit runtime independent of
input encoding. Equation (5) and their stationary quotients involve
only a constant number of products/divisions of O(H)-bit rationals,
so every scalar candidate, mu and x* has O(H) bits. The witness takes
O(n+H) bits apart from input-coordinate naming.

A returned chain has O(n^2) membership bits. If desired, save each
query's scaled network, feasible max flow, maximal source-side cut,
chord endpoints/answer and scalar candidates. Each query has O(e+n+1)
capacities/flows of O(H) bits, so the complete trace has
O(n(e+n+1)H+n^2) bits, plus the input. A verifier checks original-arc
flow feasibility/conservation, equal flow/cut value and the residual
maximal-cut rule, then every chord and scalar relation. The proof above
turns this trace into an exact global-minimum certificate. No PSD/SOS
Gram is computed. Explicitly returning all minimizing points is neither
necessary nor claimed.

## 7. Optional precedence constraints, with an explicit finite penalty

The same algorithm minimizes (1) subject to any supplied list of leaf
orders z_i<=z_j. Cycles and coupled zero-weight vertices are allowed.
All-zero leaves are always feasible. Self-orders are tautologies and
repeated orders may be coalesced. No unrelated model rows are included.

At fixed x, common-threshold rounding Z_i=1[U<=z_i] preserves all these
orders simultaneously. It preserves leaf means and core-leaf products,
raises every leaf square to z_i and every pair product to min(z_i,z_j).
Because the own and pair coefficients are nonpositive, its expected
objective is no larger. Hence a constrained Boolean optimum exists.
This proof is needed: independent leaf rounding would not preserve orders.

Compute the explicit rational bound

    C=|r|+|v|+sum|a_i|+sum|d_i|+sum|c_ij|
                         +2(|s_0|+|s_1|)sum w_i,
    M=C+1.

For every box point, f(x,z)>=c-C. At any forbidden Boolean pattern,
sum_(i->j)z_i(1-z_j)>=1. Consequently

    f_M=f+M sum_(i->j)z_i(1-z_j)>c

at every forbidden Boolean pattern, whereas x=0,z=0 is feasible with
value c. The penalized problem remains in the same submodular class:
add M to a_i and -M to the unordered pair coefficient for each order
arc. Its Boolean global optimum must satisfy all orders, and equals
the constrained optimum. The oracle thus runs on this explicit finite
penalty model; no unknown optimum or infinity is used. Every returned
minimizing witness is checked against the original orders/objective.

If k directed orders are listed, coalesce their effects into e'<=e+k
unordered pairs and use (6)--(7) with e'. C and M have O(H) bits when
raw input B includes all order indices. Their common denominator divides
D^2 rather than D, which still has O(B) bits. Sums of at most k penalties
only add a log(k+1) factor, already included in the input-size bound.
Thus the same polynomial rational/data guarantees apply. This is a
classical finite-penalty/closure min-cut specialization, not a new
constraint-handling principle.

This is EXACT OPTIMIZATION on the ordered continuous box, after the
proved rounding. No assertion identifies its ordinary full moment hull
with a Booleanized moment model or the face equations
L[z_i(1-z_j)]=0. Those face equations exclude some continuous ordered
generators; mean orders alone are also a different relaxation. No
constrained C2 certificate theorem is imported from the frozen source.

A rational core interval [l,u], l<u, may first be normalized by
x=l+(u-l)t. The own curvature and s remain quadratic/affine, and the
leaf sign restrictions persist; a constant number of rational operations
per coefficient preserves polynomial bit length. For l=u simply fix
the core and make at most one leaf cut; l>u is an empty-domain input error.
The prototype's direct interface uses the already normalized [0,1]
core; this affine reduction is mathematical preprocessing, not a second
numerical optimizer.

## 8. Prior, implementation and verification limits

Parametric submodular optimization, monotone cut chains, graph-cut
representations and chord/decomposition methods are established tools.
We reconstruct this specialization and its zero-weight, maximal-tie and
bit contracts; we do not claim a new general parametric algorithm.
The repository Dadush primary Section 5 studies h_delta(S)=h(S)-delta a(S)
and its concave lower envelope. The Kolmogorov--Zabih primary paper
Sections3--4 gives binary pair-energy graph representations and exact
min-cut optimization. The prior pooling algorithm already uses exact
flow arithmetic and symbolic submodular support for a different path/
capacity model; its claims are not silently imported here. A local
filename hit for Hochbaum--Naor1994 proved unrelated (two-variables-per-
inequality LPs), so it is not used as the parametric-cut antecedent.
Narrow source ranges, hashes and search limits are saved separately.
Repository-only no-hits do not establish publication priority. Independent
prior assessment remains required before any promotion.

The pure stdlib prototype implements rational chord arithmetic and an
integer Edmonds--Karp min-cut, without numerical optimization packages,
external solvers or scientific source imports. Small fixtures are checked
against exhaustive Boolean-leaf/scalar minimization; a separate verifier
imports none of the oracle and checks saved exact traces directly.
The first driver execution failed because a set collapsed equal parameter
endpoints before an unpack operation. Its original source and receipt are
preserved; only the driver endpoint assignment was corrected. The oracle
was unchanged. The corrected driver passes 879 assertions on 48 fixtures;
the separate literal verifier passes 15,515 assertions, checking 103
flows/cuts, 642 original arc records, 45 chord nodes and 64 scalar
quadratics. These saved finite counts are evidence, not the arbitrary-n
proof. Tests include tied cuts that distinguish smallest from maximal source
sides, coupled zero weights, nonempty initial/nonfull final patterns,
all-zero weights, constant parameter, both parameter orientations,
nonpositive leaf own squares and all core curvatures. They guard the
implementation; the proofs establish the quantified complexity.

All mutations are canonically confined to this exact new owner. The
frozen coefficient theorem and all other sources remain immutable.
No helper was spawned for this continuation. No network, download,
installation, numerical solver, solver integration, original writer,
project-wide checks, CI or commit is used. Author/root and all antecedent
reviews supply zero OTHER votes; three fresh whole reviews are needed.
