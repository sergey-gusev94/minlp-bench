# Exact primal, dual, and Farkas output for affine factor forests

2026-10-26. **FCERT0--FCERT4, FCERT-X1--X5 and every supporting/cost
claim have completed two independent full r2 mathematical reviews.**
The raw-input/output corrections and exact version reconciliation are in
[ACCEPTED.md](../../reviews/ACCEPTED.md). Author checks remain separate.
Only repository-local sources were used.
No publication priority, solver integration, or solver speedup is claimed.

The useful candidate contract has two parts. An infeasible forest has an
explicit original-row Farkas vector recoverable in linear arithmetic work
by interval propagation with scalar provenance. Given any exactly optimal
primal point, optimal row and bound multipliers can also be recovered in
linear arithmetic work: complementary multiplier feasibility is another
affine factor forest with the two vertex classes exchanged. This avoids
subgradient allocation through persistent messages altogether.

The normalized minimum/primal/dual contract inherits O(H log²(2+H)) arithmetic
and polynomial bit complexity from FM0--FM6 within their separately reviewed
scope. Complete raw preprocessing and actual-row output add their charged
O(H_raw) arithmetic and use the full raw/source encoding length below.
The additional certificate algorithms have independent proofs below.
They do not assume FM correctness; the complete fast producer contract
retains the separately reviewed FM dependency.

## Claim register and antecedent boundary

| ID | Statement offered for review | Status |
|---|---|---|
| FCERT0 | Exact feasibility and rational reconstruction on affine factor forests with possibly unbounded closed intervals, in O(H) arithmetic/storage | Classical tree-consistency specialization; independent draft proof; 2 / 2 |
| FCERT1 | O(H) original-row Farkas extraction from scalar endpoint provenance, including empty domains | Candidate certificate implementation contract; 2 / 2 |
| FCERT2 | A feasible primal point is optimal iff its complementary-price forest is feasible; recover optimal inequality/equality/bound multipliers in O(H) arithmetic/storage | Classical polyhedral optimality plus candidate forest specialization; 2 / 2 |
| FCERT3 | Exact lower bounds and dense-cutoff row-combination contradictions, with fixed-input/McCormick row lifting | Existing dual/Farkas algebra plus scoped mapping contract; 2 / 2 |
| FCERT4 | Polynomial auxiliary bit bounds and conditional complete compact-oracle bound | Auxiliary bound proved here; producer bound conditional; 2 / 2 |
| FCERT-X1--X5 | Degenerate, high-arity, disconnected, provenance, and cyclic boundary examples | Supporting examples; all 2 / 2 |

`LOCAL-AUDIT.md` gives local source locators and limitations. Rigorous LP
lower bounds, primal/dual checking, original-row Farkas proofs, tree
consistency, and message/LP duality are established ideas. The October 8
certificate theory already uses the same Lagrangian sign convention and
exact residual-box evaluation. The candidate distinction is the
forest-preserving complementary-price system and its linear recovery,
coupled with sparse endpoint-provenance expansion. Local absence of this
specific construction does not establish publication priority.

Read frozen `../../reviews/inputs/fast-forest-messages-r1/RESULTS.md`,
FM0--FM6: scalar values, persistent sequences, attaining traceback, and
arithmetic/bit claims. None of its unreviewed data-structure claims is
validated here. Read the original model in `../forest-cutoff/RESULTS.md`,
especially §§2--4. Its current header reports reviews, but this assignment
treats these forest sources as concurrent antecedents; their status is not
a proof of FCERT. FCERT0--FCERT3 are derived directly from the rows.

## 1. Model, signs, and returned certificates

Consider the continuous rational LP

```
minimize c0 + c^T y
subject to A y <= b, E y = d, l_i <= y_i <= u_i.             (1)
```

All original variable bounds are finite, including zero-width bounds.
An interval with l_i>u_i is infeasible. Combine repeated entries in a row,
remove exactly zero coefficients, and check constant rows. The bipartite
incidence graph of side rows and variables must be a forest. Each equality
is ONE factor. Coefficient signs and factor arities are arbitrary.
Disconnected components, isolated variables, constant objectives, and
no-variable systems are permitted. Integer domains, cycles, general
polyhedral factors, and several independent dense cutoffs are outside the
minimum theorem. Recognize the graph before using the tree algorithm.

Let H=1+n+m+N for the normalized forest, with m side rows and N nonzeros
after combining repeated positions and deleting zeros. Let L be its total
binary rational encoding length. This describes the slice-only stage.

For preprocessing or actual-row output also retain H_raw: one plus all raw
variables, bounds, rows, original fixed-input coordinates and listed entries
**before** aggregation/zero deletion, including repetitions and explicit
zeros, plus every processed source/provenance node and coefficient. Let
L_raw be the full binary encoding length of those original data, fixed
projections, objective and explicit rational source coefficients. It is
measured before cancellation or substitution. H and L do not replace these
raw quantities when the slice is smaller. Source row identities, scalings
and fixed-coordinate output are part of this accounting.

Repeated entries can be combined with a column-index accumulator, resetting
only indices touched in that row, in O(H_raw) arithmetic work and O(H_raw)
scratch. Direct fixed-input/McCormick evaluation uses O(H_raw) operations;
the normalized size is O(H_raw) and L is polynomial in H_raw+L_raw for
these explicitly represented direct-product maps. Arbitrary nonlinear
arithmetic-circuit source descriptions are not included. If a primal
point is supplied separately, K bounds its coordinate bit lengths.
Arithmetic costs count exact rational operations and comparisons, not
bit operations or wall time.

Use lambda>=0 for Ay-b<=0, free nu for Ey-d=0, alpha>=0 for l-y<=0, and
beta>=0 for y-u<=0. Stationarity and the dual value are

```
c + A^T lambda + E^T nu - alpha + beta = 0,                 (2)
D = c0 - b^T lambda - d^T nu + l^T alpha - u^T beta.         (3)
```

An optimal output gives y, its attained value, and all four multiplier
vectors. Verify primal feasibility, multiplier signs, (2), and
D=c0+c^T y exactly. The construction also ensures complementarity. Include
every finite bound, even if its multiplier is zero.

An infeasibility output gives the same multiplier types with

```
A^T lambda + E^T nu - alpha + beta = 0,
R = b^T lambda + d^T nu - l^T alpha + u^T beta < 0.          (4)
```

The weighted original rows give 0<=R<0. Equalities may have either sign;
inequality/bound multipliers cannot. Infeasibility stationarity and (4)
contain no objective or c0. A strict negative rational R suffices; no
normalization is needed. Checking either output takes O(H) arithmetic and
O(H) storage, including explicit row-indexed output and residual vector.
The checker needs no basis, message history, or constraint qualification.

## 2. FCERT0: interval feasibility, including infinite endpoints

For this auxiliary result permit variable domains [L_i,U_i] with L possibly
-infinity and U possibly +infinity. Infinite singletons and endpoints at
the wrong infinity are invalid. Each finite endpoint is included as a row.
Coefficients and RHS values remain finite rational numbers.

Root every nonconstant component at a variable. A variable-to-parent
message is its domain intersected with all child-row messages. At row r,
child variables j have intervals I_j. Set J_j=a_rj I_j=[v_j,w_j], reversing
endpoints for negative coefficients, and Slo=sum_j v_j, Shi=sum_j w_j.
For parent variable t with nonzero coefficient a_rp, an equality projects to

```
a_rp*t in [h-Shi,h-Slo].                                  (5)
```

An inequality projects to

```
a_rp*t <= h-Slo.                                         (6)
```

When Slo=-infinity, (6) is unrestricted. Divide by the parent coefficient,
reversing endpoints when negative. With no children Slo=Shi=0. Lower sums
contain only finite values or -infinity; upper sums contain only finite
values or +infinity. These formulas never subtract equal infinities.
Constant false inequalities/equalities are checked directly.

**Exactness and rational reconstruction.** The sum of finitely many
nonempty closed intervals is exactly their endpoint sum. For a finite
s in that sum interval, construct contributions in order. Intersect J_j
with

```
[s_remaining-sum_suffix_upper,
 s_remaining-sum_suffix_lower].                           (7)
```

This intersection is nonempty: each of its two lower bounds is at most
each of its two upper bounds by membership of s_remaining in the remaining
sum interval. Choose zero if contained, otherwise the finite endpoint
nearest zero. Subtract that finite rational contribution and continue.
After the last child the remaining sum is zero. This proves attainment
also for unbounded intervals. No children have just the attainable sum 0.

For an equality choose s=h-a_rp*t. For an inequality choose a finite s in
[Slo,min(Shi,h-a_rp*t)] by the nearest-zero rule, which is possible exactly
under (6). Thus (5)--(6) are exact projections. Conditional on the boundary
variable, child subtrees are disjoint, since a shared descendant would
create an incidence cycle. Intersections at variables are therefore exact.
Induction proves that every message is exactly its subtree's feasible
boundary interval, and an empty message is a genuine subtree conflict.

Choose each root by the nearest-zero rule; use (7) downward. Induction
constructs a rational assignment satisfying every row. Isolated variables
use the same root rule. With no variables only constant-row tests remain.
No compactness, smoothness, or generic LP feasibility solver is used.

**Cost.** Store two endpoints per message and oriented incidence lists.
Every node/edge is visited a constant number of times upward. At each
row build suffix sums once, then use them in (7), taking O(degree) work.
Do not rebuild a suffix for each child or repeatedly concatenate lists.
Summing degrees gives O(H) arithmetic, comparisons, and rational/record
storage. Iterative traversal avoids any recursion-depth assumption.

## 3. FCERT1: scalar endpoint provenance gives original-row Farkas output

First specialize to finite original bounds. A finite endpoint carries a
node proving the normalized unary inequality s*y_i<=s*v, with s=+1 for an
upper endpoint and s=-1 for a lower endpoint. A node stores one weighted
original side row and nonnegative weighted pointers to earlier endpoint
nodes. Original bounds are leaves. Variable intersections retain the
pointers for the selected maximum lower and minimum upper endpoint.
Any attaining source on a tie works; first stable row ID is deterministic.
No row vector is formed at an intersection.

For row r with parent p, use sigma=+1 and, only for an equality, also
sigma=-1. For each child j let

```
k_j = min_{y_j in [L_j,U_j]} sigma*a_rj*y_j.
```

When sigma*a_rj>0, use the child's lower inequality -y_j<=-L_j; otherwise
use its upper inequality y_j<=U_j. Add sigma/abs(a_rp) times the row and
abs(a_rj)/abs(a_rp) times each selected endpoint inequality. Cancellation
gives precisely

```
sign(sigma*a_rp)*y_p
    <= (sigma*h-sum_j k_j)/abs(a_rp).                      (8)
```

All child weights are nonnegative. The own-row weight is positive for an
inequality; a negative weight occurs only on an equality. Induction proves
that these are exactly the projected endpoints (5)--(6), with valid
original-row identities for every coefficient sign and singleton child.

If L_i>U_i, seed weight one on its selected lower and upper nodes. Their
sum is 0<=U_i-L_i<0. An initial empty interval uses its two original bounds.
A false constant inequality 0<=h<0 uses multiplier one; a false equality
0=h, h nonzero, uses multiplier -sign(h), giving 0<=-abs(h)<0. Any first
conflict in any component suffices, with all unrelated weights zero.

**Sparse expansion and cost proof.** There are O(H) nodes/references:
each row creates at most two endpoint nodes, each with at most its degree
in child references plus one own-row entry. Intersections choose old
pointers. Number nodes as created so all references point backward.
Seed the conflict and scan nodes in reverse topological order, accumulating
each node's scalar weight into its references and original row. Process
each node once after all its parents. A shared endpoint is expanded once
even if several paths reach it. This costs O(H) arithmetic/storage,
including initializing the explicit output vector. Its identities prove
(4). There is no H-vector per message and no unfolded recursive expansion.

This returns infeasibility without an optimization call, phase I, or a
cutoff. The same proof applies to unbounded domains whenever a finite
endpoint is produced: its necessary child extrema are finite. An empty
interval has two finite conflicting endpoints. In the auxiliary price
system this conflict rejects a proposed optimum; it must not be mislabeled
as original-LP infeasibility.

## 4. FCERT2: complementary prices form a transposed forest

Let y* be any exactly feasible point of (1). Introduce one price pi_r per
side row. Its domain is free for an equality, [0,+infinity) for an inequality
tight at y*, and {0} for a strict inequality. Test activity exactly.
For original variable i put t_i=sum_r a_ri*pi_r, including both row types.

| Position of y*_i | Price condition |
|---|---|
| l_i<y*_i<u_i | t_i=-c_i |
| y*_i=l_i<u_i | t_i>=-c_i |
| y*_i=u_i>l_i | t_i<=-c_i |
| l_i=u_i=y*_i | no condition |

Normalize a lower inequality by negating the entire row. In this graph,
original row nodes become price variables, and original variable nodes
become price factors. The edges are the original incidence edges, with
nodes/edges deleted when singleton factors are omitted. Fixing inactive
prices at zero adds no edges. Therefore it is a forest. Arbitrary arity
in either vertex class costs only its listed incidences. Keep an equality
as one factor. A price factor with no variables is a constant condition.

Run FCERT0 on this system. For its rational price vector set
r_i=c_i+sum_r a_ri*pi_r. At an interior variable set alpha_i=beta_i=0.
At a lower-only bound set alpha_i=r_i,beta_i=0. At an upper-only bound
set alpha_i=0,beta_i=-r_i. At a singleton use

```
alpha_i=max(r_i,0), beta_i=max(-r_i,0).                     (9)
```

The price conditions ensure nonnegativity and stationarity. Split pi into
lambda and nu using original row types. Their domains ensure inequality
signs and complementarity. A singleton has the whole real line as its
normal cone. Requiring a finite derivative interval or r_i=0 there is wrong.

**Existence at every optimum, without Slater.** This is classical
polyhedral optimality; the following proof supplies the needed hypotheses.
At y* let C be the cone generated by normals of tight inequalities, active
bounds, and both signs of each equality normal. This finitely generated
cone is closed. Indeed, a conic representation can be reduced to linearly
independent used generators: subtract a linear dependence by the largest
step preserving nonnegativity until one positive coefficient vanishes.
Repeat. For a convergent sequence in C, take a subsequence using one of the
finitely many independent subsets. Its coefficients converge by a left
inverse and remain nonnegative, so the limit remains in C.

If -c is outside C, project -c onto C at p and set v=-c-p. Projection
optimality and the cone property give v^T g<=0 for every generator,
v^T p=0, and v^T(-c)=||v||²>0. Thus Ev=0 and A_r v<=0 for tight
inequalities; v respects active bounds. A sufficiently small positive
epsilon preserves all inactive inequalities/bounds because their finitely
many slacks are positive. Hence y*+epsilon*v is feasible with smaller
objective, a contradiction. Consequently -c belongs to C. Its conic
representation gives nonnegative inequality/bound prices and free equality
prices satisfying stationarity and complementarity, and therefore the price
conditions above. This proves real feasibility. FCERT0 then constructs
rational prices; it does not need that conic representation as input.

Conversely, feasible prices and (9) give a dual lower bound. Multiply
stationarity by y*, use complementarity, and obtain D=c0+c^T y*.
So y* is optimal. We have proved: a feasible y* is optimal if and only if
its complementary-price forest is feasible. A feasible but nonoptimal
producer point fails certification; the original LP is not thereby empty.
No strict feasibility, unique optimum, differentiability, basis, or
active-set rank assumption appears.

Checking primal feasibility/activity, forming the transposed system,
FCERT0, residual/bound-price construction, and final identity checking
cost O(H) arithmetic and O(H) additional storage. There are no message
queries, dense solves, or active-set enumeration. Any attaining primal,
including an interior point of a flat optimum face, is admissible.

## 5. FCERT3: dense cutoff and actual-row mapping

Weak duality under (2) gives D<=c0+c^T y for every feasible y. At the
recovered optimum D=q_min. If D>U, combine its certificate rows with the
dense cutoff c^T y<=U-c0, giving that row multiplier one. Their left sides
cancel, producing

```
0 <= b^T lambda+d^T nu-l^T alpha+u^T beta+U-c0
  = U-D < 0.                                              (10)
```

This is an explicit row-combination contradiction for the system WITH
cutoff. The dense row never enters the tree. If U=D, the attainer meets
the cutoff, so strict comparison is required for deletion under a closed
cutoff. A verified lower bound D>U suffices for (10); a primal attainer
is needed for the complete exact-optimum contract, not for contradiction.

**Absorbed bounds.** Every effective bound must retain a source proof.
For direct fixed-input McCormick intervals at x=barx choose one maximizing
lower and one minimizing upper source, breaking ties by stable row ID:

```
L=max(l_i*barx_j+l_j*barx_i-l_i*l_j,
      u_i*barx_j+u_j*barx_i-u_i*u_j),
U=min(u_i*barx_j+l_j*barx_i-u_i*l_j,
      l_i*barx_j+u_j*barx_i-l_i*u_j).
```

The source y coefficients are -1 and +1, respectively, so send alpha and
beta directly to the selected rows. For a general unary source a*y<=h,
a normalized-bound multiplier w maps to w/abs(a) on that actual inequality.
For a unary equality and normalized side s*y<=s*v, it maps to
sign(s*a)*w/abs(a). Sum contributions when sources coincide. Do not assign
the full multiplier to every tied source.

For a FCERT1 provenance DAG, seed recovered alpha/beta at its endpoint
nodes, reverse-accumulate once, and add side-row prices. The actual bound
is O(H+V+J) for V provenance nodes and J references. FCERT1's own DAG has
V+J=O(H); an arbitrary supplied DAG need not. Each node must have a verified
row identity. An external bound without provenance can be an explicit
compact-LP input assumption, but cannot be called an original-row proof.

**Fixed-input lifting.** An actual row A_x*x+B_y*y<=h becomes the slice
row B_y*y<=h-A_x*barx; the equality transformation is the same. First map
absorbed bounds to actual rows. For an optimum certificate in full x,y
coordinates let g_x be the x coefficient of the objective plus the weighted
actual rows. Add price -g_x to the coordinate equalities x=barx. This
cancels x stationarity. Its dual contribution is g_x^T barx, exactly the
constant introduced by substitution. For a Farkas vector or (10), compute
g_x from the combined rows, including the cutoff if present, with no
separate objective, and again add -g_x on x=barx. Cancellation preserves
the slice RHS. Check against actual emitted rows.

This certifies THIS projection and THIS rebuilt box P. It does not prove
failure under another hull, cutoff, or side-row system. The parent
reservoir algorithm needs its own deletion/monotonicity argument. Fixed-input
equalities are necessary for a claimed actual-row proof in full x,y:
y<=U(barx) is not generally valid at other x. Squares/repeated operands
are covered by combining their actual x coefficients before computing g_x.
Original x-box rows may have zero prices since the fixed equalities suffice.

Evaluation, source selection, expansion for direct McCormick sources, and
fixed-input lifting take O(H_raw) arithmetic in the original listed data,
including all mapped coordinates and certificate entries. Their bit/output
bound uses L_raw, not only the evaluated slice length L.
For guarded floating rows prove the actual correspondence or use the actual
coefficients; ideal rational McCormick formulas alone do not certify them.

## 6. FCERT4: complete cost and polynomial bit bounds

Use the following contract with exact arithmetic and stable row identities.

1. Normalize/check input and recognize the forest. Run FCERT0 with FCERT1
   provenance. If infeasible return (4), with no optimization call.
2. Otherwise obtain an exact minimum and attainer from a correct forest
   minimization producer. Verify its primal. Recover and check the dual
   by FCERT2. Return both, and (10) when its value exceeds U.
3. Map effective bounds and fixed-input equalities when actual-row output
   is requested. Recheck the expanded identity.

If a producer uses T(H) arithmetic, S(H) rational/record storage, and has
primal coordinate length K, the normalized auxiliary stage adds O(H)
arithmetic/storage and O(H) certificate entries, for direct normalized bounds
or O(H)-size provenance. The complete procedure, including preprocessing
and actual-row mapping, uses T(H)+O(H_raw) arithmetic and S(H)+O(H_raw)
resident storage, with O(H_raw) explicit original-coordinate certificate
entries, for the charged direct bounds or source graph. This includes scanning,
preliminary feasibility/witness work, activity tests, output, and identity
checks. Discard the preliminary witness before retaining a producer
history. Infeasible inputs use O(H_raw) complete arithmetic/storage without
T or S; the normalized pass itself uses O(H).

**Auxiliary bit proof.** Fix all comparison/source/nearest-zero branches
of a run. Finite interval endpoints, assignments, provenance coefficients,
and residuals use O(H) additions/subtractions and multiplication/division
by fixed input coefficients or their ratios. Generation never multiplies
two computed quantities together. Final complementarity checks may do so;
their operands already satisfy the bound below, so these checks enlarge
bit lengths by only a constant factor. Original constants are rational seeds; supplied
primal coordinates are seeds for activity checks. Original fixed-input
row evaluation precedes this normalized-stage statement; here use its
resulting encoding length L. Its raw cost and the later actual-row mapping
are separate and depend on H_raw,L_raw. Infinity flags require no numeric arithmetic.

Expand this linear circuit only for analysis. A term is one seed times a
product of O(H) fixed rational factors. There are at most 2^{O(H)} paths
in its O(H)-size bounded-fanin circuit; replace each degree-k sum by k-1
binary additions. A common denominator is the product of all seed
denominators and every individual fixed-factor denominator used at an
operation. A path visits each operation at most once, so the product
suffices even with shared subexpressions. The denominator has polynomial
binary encoding length. Each term has polynomial numerator length by the
O(H)-factor bound; exponentially many paths add only O(H) bits to the
length. Reverse-provenance accumulation has the same property, since it
multiplies by fixed coefficient ratios. Min/max choose circuit branches.
Single-operation unreduced temporaries have at most a constant multiple
of the operand bit lengths. One conservative per-rational bound is

```
B_aux = O(H² * (L+K+log(2+H)+1)).                           (11)
```

For infeasibility take K=0. This is a normalized-stage bound. Direct original
fixed-input evaluation uses O(H_raw) operations on explicit rational data
and increases encoding lengths only polynomially in H_raw+L_raw. For large
supplied provenance count its processed graph and coefficient lengths in
H_raw,L_raw. No polynomial bit claim is made for arbitrary arithmetic-circuit
provenance with computed products.

Schoolbook integer arithmetic with the conservative O(B_aux³) normalized
rational-operation bound gives O(H B_aux³) auxiliary bit time and
O(H B_aux) numeric storage bits plus O(H log(2+H)) index bits. A cutoff of
length L_U adds comparison/combination costs polynomial also in L_U.
These are loose polynomial bounds, not near-linear bit bounds.

**Raw preprocessing and mapped output.** The complete bit bound must also
include H_raw,L_raw. Original fixed-input evaluation and direct source
normalization take bounded-degree rational products and explicit sums, so
their evaluated constants have polynomial encoding in H_raw+L_raw. The
actual-row map is linear in the normalized output prices, with these fixed
source/row coefficients; any final cutoff combination also uses its encoded
cutoff and the already bounded output values. Expanding O(H_raw) such
linear operations by the same path/common-denominator argument gives a
per-rational bound polynomial in H_raw,L_raw,B_aux,K,L_U. Thus preprocessing,
full mapped output, and its checking have polynomial bit time in the full
raw/source/native-primal/cutoff input, and the producer's own bit cost is
added. No bound in L and K alone is asserted for mapped certificates.
The examples in RAW-SCOPE.md show why this distinction is necessary.

**Conditional compact contract.** If frozen FM0--FM4 correctly give their
exact minimum/attainer in O(H log²(2+H)) arithmetic and persistent-node
storage, the normalized certificate work preserves that total order.
The complete wrapper costs O(H_raw+H log²(2+H)) arithmetic/records. In the
standalone already-normalized case H_raw=O(H); original-input wrappers
must count their larger data. If FM5's specified discipline and polynomial
bit bound hold, K is polynomial in H,L; (11) and the raw-map argument prove
polynomial complete certificate bit costs in H_raw,L_raw and the actual
primal/cutoff lengths. Slice encoding alone is insufficient.
This does not validate FM1's primitive implementation, FM2's allocation
accounting, FM3's traceback, or FM5's lazy-tag bit analysis. FM6's repeated
call consequences also need the parent's actual call count and other work.
No dynamic certificate-reuse theorem follows here.

A slower independently correct minimizer can instantiate the same contract
with its own T,S,K. Polynomial-size rational optimal vertices exist by the
usual determinant argument: clear input denominators, choose a vertex of
the nonempty optimal face, which is a vertex of the original compact
polytope, and use n independent active equations.
Lower-dimensional polytopes still have vertices and such equations.
Cramer's rule and determinant expansion give polynomial coordinate length.
This existence proof does not make vertex enumeration fast.

## 7. Boundary examples (both full r2 reviews complete)

**FCERT-X1: singleton normals and no Slater.** On y in {0}, minimize 3y.
There are no price restrictions, r=3, alpha=3,beta=0,D=0. For -3y use
alpha=0,beta=3. Requiring r=0 rejects valid optimal outputs. More generally,
y0+y1=0, y1+y2=0 on [0,1]^3 has only point zero and no strict bound
feasibility. The normal-cone proof/price pass applies to any cost vector.

**FCERT-X2: high arity and flat/tied minima.** On [0,1]^3 impose
y0-2y1+3y2=1 and minimize the same form. Every feasible point is optimal
with value 1. Equality price nu=-1 gives r=0 and zero bound prices for
every attainer. The transposed system has one free price and at most
three unary factors. An isolated y3 in [2,2] with cost -3y3 contributes
-6 and beta3=3. Components and singleton normals compose by addition.

**FCERT-X3: negative repair and long provenance.** On [0,1]^3 take
y0+y1<=0 and -y1+y2<=-1. Weight both rows and lower bounds of y0,y2 by
one: their sum is 0<=-1. For a long example take n>=2,
y_i-y_(i+1)=1 for i<n-1 and y_(n-1)=0, all domains [0,n] except
y0 in [0,n-2]. Weight each equality by -1 and the upper y0 bound by one.
Their sum is 0<=-1, with n+1 nonzero entries. The checker expands this
path up to n=1024 without recursion or dense per-message vectors. This
example illustrates linear-size output, not a lower bound for every
possible certificate format.

**FCERT-X4: actual McCormick sources.** Let P=[0,1]^2 and
x1=x2=1/2. For w representing x1*x2, McCormick gives w in [0,1/2].
Min -w has value -1/2. Choose upper source w-x1<=0 on its tie with
w-x2<=0. For cutoff -w<=-3/4, weight that source and cutoff by one,
and the fixed equality x1=1/2 by one. The sum is 0<=-1/4. Omitting
that equality leaves -x1<=-3/4, not whole-box infeasibility. For nonunit
normalization, -2w<=-1 gives L=1/2. Min 3w has alpha=3, mapping to
actual-row price 3/2. Cutoff 3w<=1 then gives 0<=-1/2.
For equality source 2w=1, the same lower normal maps to price -3/2;
the cutoff again yields 0<=-1/2. Adding -2w<=-3/2 to the McCormick
slice instead gives the empty interval [3/4,1/2]. Prices 1/2 on this
added row, one on w-x1<=0, and one on x1=1/2 give 0<=-1/4.

**FCERT-X5: graph and rejection limits.** Two copies of y0+y1=1
form a bipartite cycle as two factors; the theorem rejects that
representation though the LP is easy. The promise is sufficient, not
necessary for short certificates. Splitting one equality with at least
two variables into opposite inequality factors also creates a cycle.
For y in [0,1], cost y, proposal y=1/2 is feasible but its price condition
0=-1 is false; reject optimality without declaring the LP empty. Empty
domains and no-variable false rows use immediate contradictions in §3.

No theorem here proves publication novelty, optimal arithmetic complexity,
floating-point correctness, reservoir completeness, general cyclic LP
recovery, or solver-time improvement. The checker has no fast minimization
producer and imports no FM code. Its tiny exhaustive vertex enumeration
is an independent source of test primals, not part of the fast contract.

## Review coverage

Two distinct independent full r2 reviewers covered FCERT0--FCERT4 and
FCERT-X1--X5 including unbounded interval reconstruction, singleton
normals, cone closure/separation, signs, graph transposition, reverse
accumulation, linear-circuit bit proof, and actual-row mapping. Record
coverage by ID, corrections, and unresolved objections; substantive changes
require fresh reviews. No reviewer was spawned by this researcher.
