# Dense cutoffs on forest lift systems and an all-cutoff reservoir filtration

Date: 2026-10-26. FC0--FC5 and every supporting claim/example have completed
two independent mathematical reviews, with agreed query/output-cost and
plateau clarifications applied. See `../../reviews/ACCEPTED.md` for coverage.
Only local repository sources were used. Publication priority, solver
integration and solver speedup are not claimed.

The original forest-repair candidate includes the objective cutoff in its
incidence test. A dense cutoff usually fails that test. This draft removes
the cutoff factor and minimizes its affine objective on the remaining
forest. Scalar convex piecewise-linear messages have additive piece counts,
giving an exact rational oracle with polynomial arithmetic and bit costs.
This is a specialization of classical convex min-sum elimination, not a new
general message-passing principle.

The stronger OBBT-specific candidate is a simultaneous cutoff construction.
One maximum-cost peeling run labels every cached original projection with
its exact survival threshold. For every finite cutoff U, the projections
whose labels are at most U form the greatest repairable subpool, with lifts
rebuilt on that subpool's own hull. Thus discovery need not restart for
each new incumbent cutoff. The reservoir and side rows must remain fixed.

## Status and review boundary

| ID | Candidate statement | Independent mathematical reviews |
|---|---|---|
| FC0 | Convex PL addition, scaled convolution, and inequality truncation have additive piece bounds, including degenerate domains | 2 / 2, scoped |
| FC1 | Exact forest minimization and rational reconstruction in O(H² log(2+H)) arithmetic operations and O(H²) rational storage | 2 / 2, scoped |
| FC2 | Polynomial encoding length of every normalized number and polynomial bit time | 2 / 2, scoped |
| FC3 | Dense-cutoff repair and greatest-subpool discovery using FC1 | 2 / 2, scoped |
| FC4 | Exact simultaneous all-cutoff survival filtration in O(k²) structured minimizations | 2 / 2, scoped |
| FC5 | Linear single-message growth, quadratic total explicit-message growth, and the running-minimum example | 2 / 2, scoped |

The supplied exact checker is author validation, not an independent review.
The local comparison below is also additional evidence, not a mathematical
review. Substantive revisions require fresh independent review.

## 1. Closest local results and the contribution boundary

Paths below are relative to the repository root. Labels and section names
are locators that do not depend on compiled numbering. No linked external
paper was fetched. Statements about classical literature use the local
source records, with their existing access limitations.

* `research-20261026-bound-tightening/directions/witness-discovery/RESULTS.md`,
  R1, R3, and R4: already gives greatest-subpool deletion given an exact
  oracle, continuous interval feasibility on a forest, reconstruction, and
  O(k²H) work for that linear oracle. R3 explicitly identifies the dense
  cutoff obstruction. FC3 supplies a more costly oracle when only the graph
  after removing the cutoff is a forest. FC4 preprocesses all cutoffs at
  once, whereas R1 says to rerun after a cutoff change. We do not claim R1's
  fixed-point principle again.
* `paper-adaptive-obbt/sections/certificates.tex`, `thm:protected`,
  `prop:fixed-box`, `prop:join`, `prop:round-check`, and `sec:cert-cost`:
  protection, combining witnesses, current-round checking, and the
  discovery/checking distinction already exist. The same all-future
  protection implication is used here.
* `paper-adaptive-obbt/sections/cutoff.tex`, `prop:face-threshold`,
  `prop:box-threshold`, `prop:mixing`, `prop:frontier`, and
  `ex:mixing-hull`: exact thresholds for stored complete lifted points,
  face-restricted relaxation minima, finite convex-pool frontiers, and
  lower-cutoff mixing already exist. FC4 keeps original projections fixed
  but changes their lifts and their common hull. Its labels characterize
  the greatest subpool at every cutoff; they are not the stored objectives
  or the full-relaxation box expiry threshold. Neither result dominates
  the old finite-convex-pool frontier: FC4 does not add new projections by
  mixing, while that frontier does not repair lifts on each new hull.
* `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R3, R3b,
  R4, and R4b; `theory/certificates.py`, `discover_protected_box`; and
  `CLOSEOUT.md`, “Remaining research questions”, item 1: witness protection,
  cutoff reuse, and proposed hull discovery/checking are antecedents. The
  discovery routine requests endpoint proposals and can fail on their
  stored lifts. FC1 changes only auxiliary product values at a fixed
  projection; FC4 enumerates the complete finite-reservoir cutoff history.
* `research-20260922/iterated-obbt/theory.md`, §1, Lemma 1, and §4,
  Proposition 8: monotonicity, limit boxes, and row-stall witnesses are
  existing. The peeling proof uses monotonicity, not a new limit theorem.
* `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution boundary”,
  entries `tarski1955fixpoint`, `mccormick1976-computability-of-global-solutions-to`,
  `gleixner2017-three-enhancements-for-optimization-based`, and
  `coramin2023filters`; `research-20261003-adaptive-obbt/literature/source-ledger.md`,
  GBMW2017 and Coramin entries: generic greatest-fixed-point reasoning,
  McCormick envelopes, and primal direction filtering are established.
  FC4 is a finite monotone peeling specialization; the general peeling
  mechanism and its minimax characterization are not asserted new.
* `research-20261022-structural-oracles/theory/literature.md`, “Bucket
  elimination and conditioning”, “Two-way tree messages and many related
  queries”, and “Caching and repeated conditional queries predate this
  program”; `theory/design.md`, §§7.2 and 7.4: min-sum elimination, many-query
  reuse, and cache dependency contracts are already explicit background.
  Its implemented oracle concerns finite binary polynomial states and
  its continuous-boundary proposal has different premises. FC1 retains
  arbitrary-sign continuous linear feasibility factors and gives an
  explicit finite representation, cost count, and primal lift.
* `research-20261026-decomposition/audit/prior-results.md`, §§2 and 7;
  `paper-decomposition-aware/sections/recourse-convex.tex`, `def:cv-model`
  and `thm:cv`; `research-20261026-decomposition/directions/relative-message-errors.md`,
  §§1–3: exact convex private-block recourse and conditional values already
  exist; general active-set partitions can be exponential, and the newer
  relative-message result controls error oscillation under additional
  dynamics/margin assumptions. FC1 is an exact convex LP subclass, not a
  solution of their general missing continuous-message oracle. Its extra
  restriction is one scalar linear equation or inequality per factor on
  an incidence forest. That restriction yields the additive slope count.
* `research-20261026-decomposition/directions/decomposable-penalties.md`,
  §§2–3 and §7: continuous interface penalties, exactness, and finite-query
  limitations for unknown PL values are different contracts. Here every
  linear row and interval is explicitly supplied; no hidden-oracle
  regularity constant or finite-sample extrapolation is assumed.
* `research-20261002/new-direction/scalar-message-growth-obstruction.md`,
  “The complete terminal message needs exponentially many pieces”:
  nonconvex scalar quadratic messages can have exponentially many pieces
  even on a chain of small bags. FC1 uses convex PL messages throughout;
  it does not extend that obstruction's class. Small separator size alone
  remains insufficient.
* `research-20261002-decomposition/conditional-messages/note.md`, §1:
  an exact box-stable conditional cut oracle already composes with
  certified search. Its coordinatewise-concave quadratic residual and
  sign-compatible couplings differ from this linear factor forest.
  Merely supplying another exact oracle is not the main contribution claim.
* `research-20261026-bound-tightening/directions/direct-closure/results.md`,
  DC2 and its square-only model: direct computation of the actual OBBT
  limit on a special class is separate. FC4 computes the greatest subpool
  inside a finite reservoir. It neither computes the actual limit nor
  claims completeness over all possible projections.
* `research-20261026-bound-tightening/directions/amortized-dual/RESULTS.md`,
  M2 and V1: fixed-multiplier monotonicity and gap-validity regions already
  address cutoff/domain reuse for dual certificates. FC4 changes primal
  lifts and discovers all greatest finite subpools; no multiplier bank,
  basis, or sensitivity region is used.

This comparison supports only a bounded local distinction. A broader
literature audit may further narrow the contribution.

## 2. Model and input accounting

Let x be the original variables and y_e the auxiliary variables for explicitly
listed products x_i x_j, including squares. Only products of original
coordinates are covered; a recursive expression DAG is outside this model.
Fix a rational box P=[l,u] and a rational original projection x in P.
The four standard linear McCormick inequalities leave an independent interval

```
L_e = max(l_i*x_j+l_j*x_i-l_i*l_j,
          u_i*x_j+u_j*x_i-u_i*u_j),
H_e = min(u_i*x_j+l_j*x_i-u_i*l_j,
          l_i*x_j+u_j*x_i-l_i*u_j).
```

Absorb any additional unary product rows into these intervals if desired.
Empty intervals imply infeasibility. Singleton intervals are retained. At
this fixed x the remaining side rows are

```
sum_e b_re*y_e <= h_r(x)   or   sum_e b_re*y_e = h_r(x),
h_r(x) = d_r - A_r*x.                                      (1)
```

Remove exactly zero coefficients, check factors with no y directly, and form
the bipartite row–product incidence graph. **This graph, excluding the
objective cutoff, must be a forest.** A side equality is one factor, not
two inequality factors. Splitting a multi-variable equality into two
factors generally creates a cycle and loses this recognition condition.
The coefficient signs and row degrees are arbitrary. There are no integer
restrictions on the lift variables. The protection contract concerns the
continuous rebuilt relaxations. Integer rounding and other integer-valid
deductions need a separate witness check and are outside that contract.

The arbitrary dense affine objective is

```
v(x,y) = a0 + a*x + c*y.
```

It is not inserted as a graph factor. Let F(P,x) be the compact lift-feasible
polytope from the intervals and side rows. Set

```
q(P,x) = min_{y in F(P,x)} v(x,y),
q(P,x) = +infinity if F(P,x) is empty.                       (2)
```

Every finite minimum is attained. The question is whether q(P,x)<=U.
There is one scalar cutoff; several independent dense cutoff rows are not
covered by this reduction to a scalar minimum.

Let H=1+n+q+m+nnz(A)+nnz(B), including original coordinates, products,
side rows, and their listed nonzeros. The objective has at most n+q
coefficients. Let L be the total binary encoding length of these rational
data, P, and x. Graph recognition, interval evaluation, and RHS evaluation
cost O(H) arithmetic operations. All complexity bounds count their work.
They do not treat a generic LP oracle as unit cost. Multiplying and
comparing arbitrary rationals is not a constant-time machine operation.

## 3. FC0: exact scalar operations and additive piece counts

A proper message is a finite continuous convex PL function on a nonempty
compact rational interval, extended by +infinity outside it. A singleton
domain has one stored value and no positive-length segment. An empty-domain
message is infeasible. Count p(f) as its number of positive-length affine
pieces, using p(f)=1 for a singleton. Store endpoints, value at the first
endpoint, slopes, and positive segment lengths; merge adjacent equal slopes.

**FC0(a), variable addition.** Intersect a variable's own interval with all
child-message domains. An empty intersection is infeasible. On the
intersection, add its linear objective c*t and the child messages.
The breakpoints belong to the union of the child breakpoints; hence

```
p(output) <= 1 + sum_j p(child_j).                          (3)
```

This deliberately loose bound includes a singleton intersection, no child
messages, and children with singleton domains. Convexity follows by addition.
For a nondegenerate common interval every child is nondegenerate and its
internal breaks number at most p(child)-1, which proves the bound.

**FC0(b), scaled infimal convolution.** For child costs f_j and nonzero
coefficients b_j, set z_j=b_j*y_j and g_j(z)=f_j(z/b_j). Negative b_j reverse
the endpoints and segment order; the transformed slopes are original
slopes divided by b_j in that reversed order. The result is still convex.
Define

```
g(s) = min {sum_j g_j(z_j) : sum_j z_j=s}.                  (4)
```

Its domain is [sum_j low_j, sum_j high_j]. Start all z_j at their lower
endpoints. A segment with slope d and length w permits an increment in
that child's z of up to w at unit cost d. Sort all child segments by slope,
breaking equal slopes by child index and then their within-child order.
Fill them in that order as the total resource increases. There are at most
sum_j p(f_j) positive-length pieces in g, with equal slopes merged.
If every child is singleton, g is singleton. For no children define
g(0)=0 with singleton domain {0}.

Proof: Each individual child's slopes are nondecreasing, so the sorted
order respects that child's segment precedence. It therefore constructs a
feasible child vector for every total resource s. If segment precedence
were dropped, allocating a fixed amount among linear segments of bounded
capacities has the stated sorted solution: an allocation using a dearer
segment while a cheaper one has capacity can exchange their increments
without increasing cost, and strictly decreases cost when slopes differ.
Thus the sorted allocation optimizes that relaxation and, being feasible
for the original child functions, also optimizes (4). Ties do not affect
the value. The stored ordering gives an exact allocation for every s,
including knots and endpoints. This proves convexity, the count, attainment,
and constructive reconstruction.

**FC0(c), one resource inequality.** For g in (4), let s0 be its leftmost
minimizer. Then

```
min_{s<=z} g(s) = +infinity               if z<low(g),
                 g(z)                   if low(g)<=z<=s0,
                 g(s0)                  if z>=s0.          (5)
```

On [low(g),s0] every segment slope is negative, unless the domain is
singleton. After s0 a constant extension supplies one possible extra
segment. This is a convex PL function with a closed feasible half-line.
The formula follows from convexity: g decreases up to its first minimum
and no feasible argument beyond that minimum improves it. It handles
increasing g (s0=low), decreasing g (s0=high), and a flat minimum interval
by choosing its left endpoint. For singleton g it is a constant function
on [low(g),+infinity).

At a row with parent variable t, substitute z=h-b_parent*t into either
g(z) for equality or (5) for inequality. Finally restrict to the parent's
own supplied bounded interval. An affine substitution, including a
negative coefficient, preserves convexity, and interval restriction adds
no affine pieces. The resulting compact row message satisfies

```
p(row message) <= 1 + sum_j p(child-variable messages).     (6)
```

A unary equality gives a singleton parent domain; a unary inequality gives
a constant message on a closed subinterval. A zero parent coefficient
would not be an edge and is removed before this operation. Infeasible
children give an infeasible row message. This completes FC0.

## 4. FC1: exact optimization and reconstruction on the forest

Root every nontrivial component at a variable. Isolated variables are
components too. A variable-to-parent message is its linear objective plus
the row messages from child factors, restricted to its interval. A
row-to-parent message is the optimized sum of all child-variable messages
subject to its one equality or inequality, computed by FC0. Count the
objective term of each variable exactly once at that variable.

**FC1.** These upward messages return infeasible exactly when the component
is infeasible. Otherwise minimizing the root message gives its exact
objective minimum. The sum of component minima plus a0+a*x is q(P,x).
An attaining rational lift can be reconstructed. A direct implementation
with sorted slope lists and sweeps uses O(H² log(2+H)) arithmetic operations
and O(H²) stored rationals, including reconstruction plans.

Proof of correctness: By induction a variable message is exactly the
conditional optimum of its descendant subtree given that variable's
value. Child subtrees are independent conditional on that value, since a
shared descendant would form an incidence cycle. Their values add. At a
row, the child-variable subtrees are mutually disjoint; their optimized
costs can be minimized subject only to this row. FC0(b) gives exactly the
conditional equality value, and FC0(c) gives exactly the inequality value.
Compactness ensures all these minima are attained. Restricting a row
message to its parent's supplied interval discards no allowed assignment.
The induction proves the claimed conditional semantics and infeasibility
test. Components are disjoint, proving the sum formula.

For reconstruction choose a root-message minimizer, taking the left endpoint
of any flat minimum. At a row whose parent t is assigned, choose total
s=h-b_parent*t for equality and s=min(h-b_parent*t,s0) for inequality.
Its finite row message guarantees s is in g's domain. Use the stored
sorted allocation to find each z_j, and set y_j=z_j/b_j. Recurse into
the child variables at those values. Each value lies in its child-message
domain and attains the row's conditional minimum. Thus induction gives a
feasible lift attaining the total minimum. Flat segments, equal slopes,
singleton children, and unary rows require no perturbation or strict
convexity. If there are no variables, only the checked constant rows and
the constant objective remain.

For the cost, give every variable and row node weight one. Equations
(3) and (6) imply by induction that any upward message has at most the
number of nodes in its descendant subtree as pieces. There are O(H)
messages, so at most O(H²) pieces across all stored lists. Each row collects
child slopes, scales them, sorts them, forms prefix sums, truncates if
needed, and clips to the parent interval. Its work is
O((1+sum_j p_j) log(2+H)). At a variable, evaluate all child lists at the
common left endpoint, sort their slope-change positions, and sweep the
sum of slopes and the current value. This has the same bound. Each list
is consumed once by its parent operation. Summing over the tree gives
O(H² log(2+H)). Merged-slope reconstruction plans retain child identities
and may store more entries than the coalesced value list, but their lengths
are bounded by the uncoalesced child segment counts already charged.
One downward scan of each row plan costs O(H²). Graph processing and
original-row evaluation cost O(H). This proves the bound.

The reference checker deliberately evaluates short PL lists repeatedly for
clarity; it does not implement these sweeps and is not a runtime benchmark
for the stated bound. Arbitrary factor polytopes, multivariate separators,
or nonconvex PL costs do not satisfy this additive-count proof.

## 5. FC2: exact rational bit complexity

**FC2.** In reduced-fraction arithmetic, every canonical message endpoint,
slope, value, reconstruction coordinate, and intermediate accumulator of
the described algorithm has bit length polynomial in the explicit input
length L. FC1 therefore has polynomial bit time and polynomial output
length. This is not a constant-precision runtime claim.

Proof: First consider any fixed subtree and include its boundary variable
t in its own original supplied bounded interval. Its feasible assignments
form a bounded rational polytope Q using only input row coefficients and
intervals. The relevant conditional cost is an input linear objective
on its variables. Project Q into the two coordinates (t,cost).
This is a compact rational polygon, possibly a segment or a point.
The lower boundary is exactly the finite part of its message. Every
endpoint and every genuine slope-change point on that boundary is a
vertex of the projected polytope.

Each vertex of a linear image of a polytope is the image of some source
vertex: expose that image vertex by a linear functional, take its
preimage optimizing face, and choose a source vertex in that face.
For a source vertex in d<=H variables, active rows contain d linearly
independent equations, including in lower-dimensional cases. Let L' be
the total encoding length of the evaluated intervals, RHSs, and linear
coefficients. It is polynomial in L: each evaluated number is a sum of
O(H) products of input rationals, with at most one additional division
for an absorbed unary bound. Clear these evaluated denominators with
their product D. Its bit length is at most L'; every integer coefficient
after clearing has O(L') bits. Determinant
expansion bounds the absolute numerator and denominator of a vertex
coordinate by d! times a product of d integers with O(L') bits. Thus
coordinate bit lengths are O(H(L'+log(2+H))). Mapping that vertex to its
cost and taking differences/quotients to obtain slopes still gives a
polynomial bound. No enumeration of these vertices is used algorithmically.

The same argument covers the convolution g before resource truncation:
use the product of the child-subtree polytopes and the resource coordinate
s=sum_j b_j*y_j. The first minimizing resource s0 is an endpoint of an
optimal face of this projected polygon, hence has polynomial bits.
Prefix minima introduce only this s0 and a horizontal segment; clipping
to a supplied parent interval evaluates at a rational input endpoint.
Consequently every canonical operation output has polynomial bits.

This geometric bound alone would not justify arbitrary arithmetic circuits.
Here the actual intermediate operations also have bounded length. Scaling
each child list uses one input coefficient per entry. Merged-resource
coordinates and costs are sums of O(H) rational segment lengths or slope
times length products. The variable sweep sums O(H) slopes and evaluates
polynomial-bit affine pieces at polynomial-bit knots. Sorting uses rational
cross-products of polynomial-bit integers. Reduced fractions and sums of
polynomially many polynomial-bit numbers have polynomial size; intermediate
partial sums have the same property. The canonical outputs at each node
are bounded geometrically as above, so repeating the operations over nodes
does not accumulate a new unbounded expression-size recurrence.

For traceback, a row's sorted fill uses complete segments except for at
most one partial segment. Every child except possibly that one is at a
stored child-message knot. If the resource inequality is inactive at its
minimum, the total resource is the stored rational s0 and all reconstruction
arithmetic has polynomial bits independently of the parent. Otherwise the
total is h-b_parent*t. The possibly partial child's value is therefore

```
y_j = (h-b_parent*t-sum_{other children} b_i*y_i)/b_j,        (7)
```

where the other child values are stored knots. Thus along a descendant
path a generated coordinate is either a polynomial-bit stored number or
an affine function of its parent's coordinate, with coefficient ratio
from input row entries and a polynomial-bit offset. Path length is O(H).
Expanding these affine recurrences uses O(H) products of O(H) such numbers,
so their bit lengths remain polynomial. The root value is a stored knot.
This proves polynomial-bit reconstruction, including ties and flat minima.
Combining these size bounds with the polynomial operation count proves
polynomial bit time using ordinary integer arithmetic and gcd reduction.

## 6. FC3: dense-cutoff repair and fixed-cutoff discovery

**FC3(a).** At a fixed original projection, a feasible lift obeying the
dense cutoff v(x,y)<=U exists if and only if q(P,x)<=U. When it exists,
FC1 returns one; otherwise its exact minimum or its infeasibility status
proves failure. This follows immediately from the attained minimum (2).
The augmented graph including the cutoff can be cyclic. Only the side-row
graph must be a forest. No generic endpoint LP is required.

For example take y in [0,1]^3 and side rows

```
y1+y2 <= 1,       -y2+y3 <= 0,
v(y) = -y1-y2-y3.                                         (8)
```

The side-row incidence is a path. The dense objective cutoff creates
cycles with both side rows, and compatible column signs also fail.
Every feasible point satisfies y1+y2+y3<=1+y2<=2.
The vector (0,1,1) attains 2, so min v=-2. Every U>=-2 admits a repair,
and U<-2 does not. These intervals can arise from actual McCormick
lifts: set x=0 on P=[-1,1]^3 with y_i representing x_i², giving intervals
[-1,1], and absorb the unary side bounds y_i>=0. Thus the example need
not be an unrelated abstract LP. Its repaired lift is relaxed, not
original nonlinear feasibility.

For completeness the finite-reservoir consequence is proved here without
relying on the separate R1 theorem. Let V be a finite set of k rational
original projections. For S nonempty set P(S)=hull(S), and write
q(S,x)=q(P(S),x). All fixed side rows and the objective are unchanged.

For Q subset S and x in Q,

```
F(P(Q),x) subset F(P(S),x), so q(Q,x) >= q(S,x).             (9)
```

To check the interval inclusion directly, the gaps between the graph
x_i*x_j and the two McCormick lower planes are
(x_i-l_i)(x_j-l_j) and (u_i-x_i)(u_j-x_j).
The upper gaps are (u_i-x_i)(x_j-l_j) and
(x_i-l_i)(u_j-x_j). Shrinking a containing box decreases each of these
nonnegative products. The maximum lower plane therefore increases and
the minimum upper plane decreases. This includes squares and singleton
coordinates. Fixed side constraints preserve inclusion, proving (9).

**FC3(b).** Repeatedly delete any x with q(S,x)>U from the current S,
including q=+infinity. When none remains the result is the greatest
repairable subpool at U, denoted S*(U). With full rescans it needs at most
O(k²) calls to FC1 and O(k² n) hull work, hence
O(k² H² log(2+H)) arithmetic work and polynomial bit time.

Proof: Every self-repairable Q subset V survives every deletion. If it is
still in S, then q(S,x)<=q(Q,x)<=U for x in Q, by (9), so none of its
members is removed. Each deletion reduces cardinality, and the terminal
set itself is repairable or empty. It contains every repairable Q and
is therefore the unique greatest one. With exact costs, no heuristic
failure can remove a potentially repairable projection. Full rescans
test at most k+(k-1)+...+1 projections, with an additional harmless final
scan if implemented synchronously. Each hull endpoint is selected from
the fixed reservoir, so FC2's input-size bound holds uniformly.

If S*(U) is nonempty, choose its minimizing lifts on P=hull(S*(U)). These
lifts satisfy the cutoff and attain every face of P in their original
projections. On any larger box C containing P the same lifted points remain
relaxation-feasible by (9). Thus a sound endpoint minimization cannot move
any lower bound above P's lower endpoint or any upper bound below P's
upper endpoint. Induction gives preservation of P by every subsequent
relaxation-sound tightening step at cutoffs at least U, with the same
relaxation family and side rows. This is the existing protection argument.
It is not authority to replace the actual current domain C by P. It bounds
remaining possible movement from C by its endpoint distances to P. A small
P deep inside C can provide a weak stopping certificate.

## 7. FC4: one peeling run for all cutoff values

For a nonempty subset S define

```
M(S) = max_{x in S} q(S,x),
theta_x = min_{nonempty S subset V, x in S} M(S).           (10)
```

Values may be +infinity. The minimum is over a finite collection. This
formula defines a survival threshold but appears to require exponentially
many subsets. The following algorithm computes every threshold together.

```
S = V; level = +infinity
while S is nonempty:
    compute q(S,x) for every x in S
    choose any p in argmax_{x in S} q(S,x)
    level = min(level, q(S,p))
    label[p] = level
    record p and remove it from S
```

Let the deletion order be p1,...,pk, the pre-deletion sets be S1,...,Sk,
and m_j=M(S_j). Then lambda_j=label[p_j]=min_{i<=j} m_i is nonincreasing.
Use exact extended-real comparisons, with min(+infinity,a)=a.

**FC4.** For every finite real U,

```
S*(U) = {x in V : label[x] <= U},
label[x] = theta_x.                                      (11)
```

Labels and the resulting filtration are independent of tie choices.
There are at most k distinct thresholds and k+1 possible subpools,
including the empty one. A point with label +infinity belongs to none
of the finite-cutoff subpools. Equality at a finite threshold is included.

Proof: Fix U. The labels larger than U form a prefix of the deletion
order, since labels are nonincreasing. Every deletion in that prefix
has actual cost m_j>=lambda_j>U, so it is a valid invalid-point deletion
for FC3(b). Thus all repairable subpools survive the prefix. If a nonempty
suffix remains, let j be its first index. At the first crossing,
lambda_{j-1}>U and lambda_j<=U, with lambda_0=+infinity. Consequently
m_j=lambda_j<=U. The current suffix S_j is itself repairable because
all of its costs are at most m_j. It contains every repairable subpool,
so equals S*(U). If no suffix remains, the empty result likewise
contains every repairable subpool. This proves the first formula.

Independently x belongs to some repairable subpool at cutoff U exactly
when M(S)<=U for some S containing x, which by finiteness is equivalent
to theta_x<=U. The greatest-subpool property then gives equality between
the finite label and theta_x by comparing their closed upper-ray
membership for every finite U. A +infinity label has no finite membership,
so its theta is also +infinity. This proves the second formula and tie
independence. Closed thresholds follow from attained minima and the
non-strict cutoff inequality. The cardinality bound follows from the
ordered labels.

The exact minimization count is at most k(k+1)/2. With FC1 the arithmetic
bound is O(k² H² log(2+H)), with O(k² n) hull work absorbed. Bit time is
polynomial in the original reservoir's total encoding length: every
queried hull endpoint comes from the reservoir, (1) is unchanged, and
the label is one of the polynomial-bit minima already computed.

After preprocessing, return the suffix index for any cutoff in O(log(2+k))
comparisons. Precompute every suffix hull in O(kn) work by scanning the
deletion order backwards; storing these hulls takes O(kn) rationals, and
returning a chosen box costs O(n). Enumerating its projections costs
O(k) in the worst case. For a stream of decreasing cutoffs, maintaining
the suffix boundary takes O(k+number of queries) comparisons in total.
Cutoffs may also be queried in arbitrary order by binary search.

These query counts do not silently include materializing fresh lifts.
During preprocessing one may store a minimizing lift for every feasible
tested projection in every suffix, using O(k² q) extra rationals. The crossing
proof identifies a suffix whose stored lifts all satisfy the requested
cutoff, so it needs no new structured minimization. Alternatively retain
only labels, order, and hulls, use O(kn+k+H²+kq) rational working storage,
and reconstruct witnesses for a requested suffix with at most k fresh
calls to FC1. Witness enumeration and exact row verification cost extra.
The graph and objective coefficients are unchanged across cutoff queries.

This is an amortized discovery statement: O(k²) preprocessing minimizations
determine every cutoff subpool and hull. Membership/hull queries require no
new minimizations. Witness queries also require none when all tested lifts
are retained; the low-storage mode may instead require up to k fresh
minimizations per requested witness pool. Rerunning the fixed-cutoff discovery at
each of M values would only give O(Mk²) as a worst-case bound. It does not
establish a matching lower bound or an optimal preprocessing complexity.

Lookup uses the first position with label at most U. An arbitrary suffix
within a label plateau need not itself be repairable at that cutoff; only
the crossing suffix is guaranteed. Labels and returned subpools are
tie-independent, not every deletion ordering or intermediate suffix.
The query count is in comparisons. Bit work for a rational query includes
its encoded cutoff length; arbitrary real queries presume exact comparisons.

The filtration is for this immutable reservoir and side-row family.
Adding projections can improve old labels. New side rows, changed objective
coefficients, or deleting original projections excluded by a new domain
need a new computation for completeness. A previously certified hull still
gives a valid protected box on a descendant domain that contains that hull.
Arbitrary clipping of stored hulls is not justified. These restrictions
are the same source/model dependencies already emphasized in local work.

## 8. FC5: size and threshold boundaries

**Linear piece growth is attainable.** Let z_i in [0,1] have costs c_i*z_i
with strictly increasing distinct c_i, and let t in [0,N] for N children.
An equality t=sum_i z_i is one factor. The conditional value has one
piece of unit length and slope c_i
per child, so one message has exactly as many pieces as children. The
proof is the sorted resource allocation in FC0(b).

**Quadratic total list size is attainable.** Consider an equality chain

```
s0=0,  s_i=s_(i-1)+z_i,  0<=s_i<=i,  0<=z_i<=1,
objective=sum_{i=1}^N i*z_i.
```

The factor incidence is a path of s variables and equality factors with
one leaf z_i per factor. Root at s_N. The upward s_i message has exactly
i pieces: its cost is the resource allocation over z1,...,z_i with
distinct slopes 1,...,i. All intermediate s bounds are redundant for
those increments. Summing i gives N(N+1)/2 stored pieces across those
variable messages alone, although the graph has O(N) nodes and incidences.
Thus O(H²) total explicit lists are an honest possibility; no linear-list
claim is made. This is not a lower bound on implicit data structures.

**The running minimum in FC4 is necessary.** Take the one-dimensional
projection reservoir {-1,0,1}, square lift y, no side rows, and objective
-y. On hull [-1,1] the McCormick upper bound is y<=1 at all three points,
so every repaired objective minimum is -1. Break the first tie by deleting
-1. On the remaining hull [0,1], the cost of x=0 becomes 0 and that of
x=1 stays -1. The actual maximum m_j has increased from -1 to 0.
Delete 0, then 1. The running-minimum labels are all -1.

Indeed the original full pool is repairable at cutoff -1, and no nonempty
pool is repairable below -1: every nonempty pool has a face projection
where y=x² and -x²>=-1. Assigning each deletion its unadjusted current
cost would incorrectly label 0 with threshold 0 and exclude it at cutoff
-1. This example uses real McCormick intervals, not a synthetic monotone
cost table. These FC5 claims are covered by both recorded reviews.

## 9. Targeted validation and remaining work

Run from the repository root:

```
python3 research-20261026-bound-tightening/directions/forest-cutoff/check_exact.py
```

The command passed. It compares 144 small rational forest LPs against
independent exhaustive vertex enumeration, verifies reconstruction and
row activities, checks 1,333 subset/cutoff combinations for FC4 against
exhaustive subpool membership, and checks the dense-cutoff example,
flat minima, signs, zeros, empty and singleton domains, equality factors,
cyclic refusal, the running-minimum example, and a 24-stage piece-growth
chain with 300 accumulated variable-message pieces. A separate 24-row
rational equality chain checks exact traceback; its largest coordinate
has 110 numerator/denominator bits. These finite checks do not establish
the general piece or bit bounds. See `CHECKS.md` for the exact output.

The two recorded reviews independently cover the geometric bit-size
argument, lower-dimensional polytopes, intermediate arithmetic, traceback,
flat/tied slopes, inequality truncation and first crossings with infinite
or equal labels. Their acceptance does not establish that FC4 is a major
new contribution relative to prior finite-pool or peeling frameworks;
the local source comparisons and practical limits remain material.

No faster dynamic-message maintenance theorem is proved. The O(k²) total
oracle count may still be expensive for a large reservoir, and O(H²)
message storage can be attained. A bound for changing box domains with
new projection exclusions is open here. Multiple dense cutoffs, a cyclic
side-row graph, and general nonlinear factor oracles are outside scope.
The assumptions do not show that a useful protected box will be found or
that its movement ceilings justify stopping. No wall-time or search-tree
improvement follows from the arithmetic bounds alone.
