# Cutoff endpoint brackets for supplied two-terminal flow decompositions

2026-10-27. **Author candidates SP0–SP7. Every new statement, helper,
boundary, validation, map, cost, bit and source interpretation is 0/2
full independent mathematical/issue reviews.** Accepted dependencies and
terminal construction/source opinions supply neither vote. This packet
is proof only: no scientific program, example, fixture or solver run.

A bounded continuous one-commodity flow LP with a supplied, validated
binary two-terminal series-parallel decomposition has a linear-size
bijective affine-incidence TREE formulation. Its original conservation
matrix may have cycles. The compiler acquires finite auxiliary bounds
without a supplied flow, preserves every original arc coordinate and
cost, then applies accepted CE to obtain all original-arc cutoff endpoint
brackets and actual feasible inner flow witnesses. Exact equality between
cutoff and minimum uses CE8's exact optimal-face branch.

The new contract is this complete admission/compiler/application bridge.
Series-parallel composition, scalar conservation, interval feasibility,
complementarity and CE's endpoint algorithm are antecedents. No new
series-parallel optimization principle, unrestricted exact all-marginal
engine, native fit, priority or solver-time advantage is claimed.

## SP0. Full input, statuses and acquisition scope

The actual continuous rational LP is

```
F={f: l_e<=f_e<=u_e for all arcs e,
       div_v(f)=sum_(e out of v) f_e-sum_(e into v) f_e=b_v for all v},
v(f)=c0+sum_e c_e*f_e.                                  (1)
```

It has an explicit vertex list V and arc list E with distinct IDs,
physical tail/head IDs, finite rational bounds, rational balances and
arbitrary signed rational costs. Negative and singleton arc intervals
are permitted. Parallel and antiparallel physical arcs remain distinct;
they are not identified by endpoint pair. The decomposition's reference
orientation need not agree with any physical arc orientation.

For m=|E|>0 the supplied certificate consists of one root with distinct
ordered original vertex IDs (s,t) and a node array: a LEAF names one arc;
a PARALLEL node names two ordered children; a SERIES node names two
ordered children and an original join-vertex ID. SP1 validates the whole
certificate. Decomposition DISCOVERY is not supplied for free. A graph
labelled “series-parallel,” an FNR peeling history, an arbitrary width-two
decomposition or a list of blocks is not automatically this certificate.
Only one edge-bearing root component is admitted. Loops, uncovered
edge-bearing islands and missing valid decomposition are UNSUPPORTED.
Zero-balance isolated vertices are checked constant rows; a nonzero
isolated balance proves EMPTY.

There are no actual side rows beyond conservation and arc boxes. ONE
rational economic upper cutoff v<=U is handled externally by CE. An
additional floor, cut, shared capacity, potential law, product equation,
commodity coupling or other side condition makes this packet's input
UNSUPPORTED; no such row is dropped. All variables are continuous.
Integrality or an original nonlinear graph is not supplied by this LP.

Read every actual raw field before cancellation, including constants,
repetitions and zeros if supplied in an explicit source LP. The primary
input may be the direct graph model (1). If it instead comes with raw
matrix rows, a complete row/column/source map identifying ALL rows as
these nodal equations and boxes is supplied and validated at its actual
size; a network skeleton alone is insufficient. Indexed explicit row
coefficients can be aggregated with touched-index accumulators, checked
against the indicated node's actual signed incidences and RHS, and checked
for complete source coverage. Repetitions, scalings or implicit external
formats retain their actual map/evaluation cost. This is a paid source
interface, not an unspecified recognition oracle.

Malformed syntax, nonfinite/nonrational numeric fields, invalid IDs or
invalid supplied K/delta are INPUT INVALID. A legitimate inconsistent
arc box, false isolated conservation row or nonzero total balance is an
actual EMPTY obstruction. For nontrivial inputs the certificate must
validate before partial-component emptiness is inferred. Bad topology or
coverage is UNSUPPORTED, never evidence of LP infeasibility. No empty LP
is replaced by an invented contradictory formulation: return its proved
EMPTY status. A separately required raw infeasibility certificate is
outside this primal/status contract.

With m=0 all vertices are isolated. If their balances vanish, the unique
flow is empty with value c0; return no endpoint records, or CUTOFF EMPTY
if c0>U. Otherwise return uncut EMPTY. No dummy flow or decomposition is
needed. Supplied numeric parameters are checked even on this branch.
Below assume m>0 and valid certificate/source data.

H0 counts one plus ALL raw vertices, arcs, bounds, balances, costs,
decomposition nodes/links, row/evaluation terms and processed direct
source-map records, before cancellation. L0 counts their complete raw AND explicitly evaluated binary
rational/index encodings, plus U, K_in and requested tolerance when used.
Arbitrary external names, indexing and implicit source expansion have
actual additional costs. Normalized factor size does not replace source
size. Rational/index/comparison work below is not constant-bit time.

## SP1. Vertex-birth validation and exact graph coverage

First validate the certificate's ownership structure: exactly one root,
in-range children, two distinct children for every internal node, no
parent for the root and one for every other node, and one explicit
traversal visiting all nodes once without a cycle. Check operator tags.
Use an arc-occurrence array to check exactly one leaf for EVERY original
arc ID. A shared-subproblem DAG, duplicated/missing arc or extra reachable
node is not this certificate. For a valid full binary tree its q nodes
satisfy q=2m-1. An oversized rejected certificate is still read at its
actual size in H0.

Allocate one GLOBAL birth array indexed by original vertex ID. Mark the
two distinct root ports. At each SERIES node require its join ID to be
fresh globally, then mark it. Repeated join IDs or a join equal to either
root port fail. No mark array is copied per subtree.

Derive ordered ports in one top-down traversal:

```
PARALLEL N(s_N,t_N): L gets (s_N,t_N), R gets (s_N,t_N);
SERIES N(s_N,t_N), join j_N:
                    L gets (s_N,j_N), R gets (j_N,t_N). (2)
```

Each pair must be distinct; optional redundant port labels must match.
At a leaf naming e, compare the ACTUAL tail/head with these two ports.
Set epsilon_e=+1 if tail=s_N, head=t_N, and -1 if reversed; otherwise
reject. Count actual vertex incidences in one arc scan and require that
the marked vertices are exactly the nonisolated vertices. Check all
unmarked isolates as in SP0. Thus no input vertex or arc disappears.

**Soundness.** Construct a formal graph with two root tokens and one NEW
vertex token at every SERIES node. The ownership tree and (2) give its
ordinary series/parallel grammar. Its tokens map injectively to physical
IDs because births are globally fresh. A child's internal tokens are
introduced below that child; different children cannot share them, and
none equals a port inherited from an ancestor. Hence children meet only
at their two prescribed parallel ports or one prescribed series join.
The leaf endpoint and arc-occurrence checks identify every formal edge
with exactly its physical arc, including its reference orientation.
Every token has an incident leaf edge by induction on this grammar;
the explicit incidence/mark check also verifies coverage. The formal graph
is therefore isomorphic to the ACTUAL nonisolated multigraph. Accidental
extra internal sharing, even if local terminal names look right, cannot
pass. Parallel paths may form genuine physical cycles; none are excluded.

**Completeness for this certificate class.** In a genuine binary TTSP
construction, exactly the root ports and the distinct series joins are
vertex births. Their IDs and leaf arcs pass the tests. This is not a
characterization of every generalized SP/block graph or every possible
terminal pair. Rejection says no valid representation was supplied, not
that the underlying flow set is empty.

On dense IDs each array is initialized once, each node/child/arc/vertex
is visited a constant number of times and explicit stacks replace deep
language recursion. Work and TOTAL allocated records are O(H0), including
traversal, occurrence, degree, birth, port and scratch arrays. No union-find,
subtree vertex set, repeated ancestor traversal or dense component map
is needed. External string/index conversion remains paid separately.
All validation helpers and their costs are new SP1 claims, 0/2.

## SP2. Throughflow identities and exact partial-component intervals

For component N let B_N be the sum of b_v over its INTERNAL vertices,
excluding the two ports. Only those internal balances are imposed in a
partial component. Write x_N for its first-port out-minus-in divergence.
Summing divergence over its arcs cancels every arc once positively and
once negatively, so its second-port divergence is

```
div_(s_N,N)=x_N,       div_(t_N,N)=-B_N-x_N.             (3)
```

At a leaf B_N=0 and x_N=epsilon_e*f_e. For parallel P(L,R), interiors
are disjoint and ports shared; hence

```
B_P=B_L+B_R,           x_P=x_L+x_R.                     (4)
```

For series L(s,j),R(j,t), x_P=x_L. Junction divergence is the sum of
the left sink and right source divergences:

```
-B_L-x_L+x_R=b_j.
```

Thus, putting d_P=B_L+b_j,

```
B_P=B_L+b_j+B_R,       x_P=x_L,       x_R=x_P+d_P.        (5)
```

The shift is PLUS and includes B_L. Its sink divergence is
-B_R-x_R=-B_P-x_P, verifying (3) for the parent. Global prescribed port
balances are NOT imposed separately at each parallel child.

SP1's birth proof shows that each nonroot-terminal nonisolated vertex
becomes internal at its unique series join. Parallel children have
disjoint interiors; a series parent's interiors are its two child
interiors plus its fresh join. Consequently every original internal b_v
is counted once and only once in B_root. Compute all B_N and d_P by one
bottom-up scalar pass, not by rescanning descendant vertex sets.

Define J_N as the EXACT attainable range of x_N under original arc
bounds and its partial component's internal balances, with port
balances free. Its recursion is

```
leaf e:     J_N=epsilon_e*[l_e,u_e];
parallel:   J_P=J_L+J_R;
series:     J_P=J_L intersect (J_R-d_P).                 (6)
```

A negative epsilon reverses interval endpoints. An empty child or empty
intersection propagates an EMPTY flag; never subtract nonexistent empty
endpoints. All nonempty intervals are finite and closed.

**Exactness and attainment.** A leaf is immediate. At a parallel node,
independent child assignments fill their two closed intervals, so their
sum fills the sum interval. At a series node, a given x requires exactly
x_L=x and x_R=x+d_P; both extend iff x lies in the stated intersection.
Combining the child assignments satisfies the fresh join balance by (5).
Induction proves both necessity and attainment for EVERY scalar in J_N,
not just its endpoints. Compact arc boxes provide attainment; there is
no assumed feasible baseline or cost-minimum oracle.

At the root check total balance sum_v b_v=0 and require b_s in J_root.
With all internal and isolated balances enforced, (3) then gives the
remaining b_t exactly. Conversely, if those checks hold, start x_root=b_s.
At a parallel assigned x choose, for example, the LOWER endpoint of the
nonempty interval `J_L intersect (x-J_R)` and set x_R=x-x_L; at a series
node pass x and x+d_P. Leaves give f_e=epsilon_e*x_N. This is a finite
O(H0) interval traceback producing an actual feasible flow, with its
own full output/replay cost. It specifies no cost optimization.

No outside arc meets a partial component's internal vertex: in SP1's
formal grammar only its ports are exposed to ancestor compositions.
Thus restriction of a global feasible flow satisfies every such internal
balance. An empty partial interval, nonzero total or root-membership
failure proves uncut EMPTY on this validated input; otherwise it is feasible.
J_N are PARTIAL domains. They need not be the global coordinate
projections after the root is fixed. They are already valid finite
auxiliary bounds; subsequent global projection uses fresh SA calibration.
Negative/zero balances, signs, singleton domains and m=1 require no new
formula or division. Empty inputs return status, not a contradictory
replacement LP.

## SP3. Selected tree compiler, unique extension and objective map

Retain every original f_e with its ORIGINAL box and cost. Introduce one
x_N for EVERY decomposition node, including leaves. Give it the finite
box J_N; replace the root's box by {b_s} after SP2 succeeds. Write

```
leaf e:           x_N-epsilon_e*f_e=0;
parallel P(L,R):  x_P-x_L-x_R=0;
series P(L,R):    x_P-x_L=0,        x_R-x_P=d_P.         (7)
```

Series uses TWO separate pairwise affine factors. Keep an equality as
ONE factor, not two opposite inequalities. Set all x costs to zero;
objective remains c0+sum_e c_e*f_e. In particular reversing a physical
leaf changes epsilon and J_N, not c_e on preserved f_e. c0 appears once.
No root equality row is needed because its box is the singleton {b_s}.

Let p and s be the numbers of parallel and series nodes, so p+s=m-1.
There are exactly 2m-1 x variables and m original variables: 3m-1 total.
There are exactly R=m+p+2s factors and I=2m+3p+4s incidences. Relative
to a signed leaf-alias convention, the selected explicit-f formulation
adds exactly m variables, m leaf equality factors and 2m incidences.
This redundancy is intentional: original arc coordinates remain literal
consumer coordinates with their unchanged costs.

**Incidence tree.** Begin at x_root. A parallel node attaches one fresh
factor and two fresh child variables by three edges, meeting the existing
construction only at x_P. A series node attaches two fresh factors and
two fresh children as two two-edge paths from x_P. Recurse into the
ownership-disjoint children. At each leaf attach one fresh equality
factor and its fresh f_e by a two-edge path. Every graft attaches at one
old variable, so the graph is connected and acyclic. The counts also give
`I=(3m-1)+R-1`. This is a literal scalar affine-incidence tree despite
physical flow cycles, not a multirow factor abstraction.

Forest normalization adds one zero-cost fixed slack per equality in
(7): value 0 for zero RHS and -d_P for the shifted series equality.
These are leaves, so the tree persists. The total augmented coordinate
count is

```
N_aug=(3m-1)+R=5m-2+s <= 6m-3.                         (8)
```

All these slacks remain in profiles, prices and traceback until actual
raw output is reconstructed. Nonzero equality RHSs are not discarded.

**Forward direction.** Given any original feasible f, define each x_N
to be its actual partial first-port divergence. Equations (3)–(5) and
the leaf sign prove (7). The exact ranges in (6) and root balance prove
all compiled boxes. This is a feasible extension of equal cost.
Its coordinates are UNIQUE: leaf values are fixed by f; a parallel
parent is their sum and a series parent its left child's value. A
bottom-up pass computes them. Normalization slacks are unique as well.

**Reverse direction.** Given any compiled feasible (f,x), the leaves
have their physical divergences and arc boxes. Inductively (4) and the
two equalities (5) preserve every child internal balance, enforce the
series join's b_j and preserve the parent sink identity (3). The root
singleton enforces b_s and the checked total gives b_t. SP1 accounts for
EVERY nonisolated vertex as root port or unique series birth; isolates
were checked separately. Thus f satisfies every original nodal row and
box. The same induction identifies all x with its actual divergences,
so projection to f inverts the unique forward map.

We have a bijection between the full nonempty feasible sets, preserving
objective POINTWISE. It consequently preserves original-arc conditional
fibers, their attained minima, uncut projections and the full cutoff
set v<=U, not merely the unconstrained optimum value. At a signed leaf,
`P_x=epsilon_e*P_f` for true uncut projections, so their widths agree;
for this packet CE targets f_e DIRECTLY and no signed output conversion
is needed. The width need not equal the declared u_e-l_e.

This is a PROVED row-replacement extended formulation. Old cyclic nodal
rows are not appended again to (7); their complete logical content is
proved above, mapped to the actual graph and replayed on full original
outputs. They are not silently dropped to manufacture a forest. The
accepted forest recognizer does not already know this compiler; SP1–SP3
are the new admission proof. A requirement to keep all old rows literally
in the optimized matrix without validated equivalent replacement would
not receive this tree conclusion.

The source map stores one node/children/junction record per decomposition
node, actual arc/node IDs, B/d records and root/isolate checks. It has
O(H0) size, without descendant sets or a dense substitution matrix.
Every original nodal row is checked by one original signed arc scan on a
requested full witness. A normalized compiler price is NOT automatically
an original node potential: derived J_N bounds depend on child balances.
No flat raw dual, potential or Farkas map is part of this contract.

## SP4. All original-arc cutoff endpoints through accepted CE

Fresh SA1 calibration on (7), including fixed root and equality slacks,
returns exact full uncut projection P_e for each original f_e and real
endpoint extension handles. This is a paid O(H_F) supporting baseline,
not a claim that J_leaf is the final projection. With literal all-zero
arc costs, v=c0: compare c0 to U and, on success, SA gives all cutoff
endpoints exactly. No FB/BP machinery is required for that shortcut.
Do not assume automatic detection of constancy from nonzero costs and
row identities; those inputs follow the general branch below.

Let H_F,L_F be the complete generated forest/source encoding as in SP5–SP6.
Invoke accepted CE0–CE8 on that actual bounded affine tree, selecting
original f coordinates among its outputs. This reuses a specified proven
engine, not its historical author status header. CE is accepted at 2/2
on the frozen r1 proof; this NEW compiler/composition remains 0/2.

CE pays one exact FB minimum b and full anchor z*. The projection f*
is an original feasible flow of exact cost b by SP3. Uncut EMPTY returns
uncut EMPTY; if b>U, the closed cutoff flow set is EMPTY. Comparisons are
exact, never approximately-zero gap tests. Otherwise b<=U.

* At EXACT b=U, CE8 obtains complementary prices on the compiled
  homogeneous equality/slack system, fixes the minimizing augmented box
  endpoints with nonzero residual, and runs FRESH SA. Its full-face proof
  includes every slack, singleton normal cone and priced row endpoint;
  no strict complementarity, basis, unique optimizer or Slater point is
  assumed. Exact original-arc cutoff endpoints and attained handles
  result, with linear additional work after FB. No BP profile build or
  rank roots are selected here. The prices are INTERNAL; no raw-flow
  price map is supplied by their acquisition.
* At b<U, use CE's internal convex BP profiles, uncoarsened roots and
  anchor-sentinel rank searches. For each original e it returns outer
  endpoints l_out,u_out, inner endpoint coordinates l_in,u_in with real
  complete cutoff-feasible flow handles, and the actual anchor f*_e.
  Writing l_true,u_true for the original cutoff projection, SP3 transfers
  CE's complete chain without a sign change:

```
l_out<=l_true<=l_in<=f*_e<=u_in<=u_true<=u_out.           (9)
```

For completeness the numerical interface being transferred is precise.
CE's uncoarsened root A_e(t) is the ACTUAL cost W of its uncut policy,
and uniformly `A_e(t)-e_e<=q_e(t)<=A_e(t)` on P_e, where q_e is the
TRUE full conditional flow minimum. The outer sublevel is A_e<=U+e_e.
At its endpoint t, if W<=U the policy is already an inner flow witness;
otherwise full-vector mixing with the paid anchor uses
`lambda=(W-U)/(W-b)` and has cost U, coordinate
`t_in=(1-lambda)*t+lambda*f*_e`. The bijection respects convex mixing
and costs, so this is an actual feasible ORIGINAL arc vector, not only
a scalar surrogate. CE proves the root search and real decoder; neither
an all-marginal oracle nor a new optimizer is assumed here.

For sigma=U-b>0, CE gives

```
|t_in-t| <= [e_e/(sigma+e_e)]*width(P_e),   e_e<=B/K.     (10)
```

P_e is the TRUE original uncut projection acquired by fresh SA, not the
input arc box or cutoff width. B is the compiled forest's computed
K-independent slope-span budget; this packet promises no small B.
For requested rational delta in (0,1), CE uses
`gamma=delta*sigma/(1-delta)` and chooses
`K=min(N_aug,max(1,ceil(B/gamma)))`. Below the cap it bounds every endpoint
gap by delta*width(P_e); at the retain-actual-knots cap every error is
zero and cutoff endpoints are exact. Fixed width zero has zero gap.
For B=0 choose K=1. An arbitrary smaller fixed K_in returns its actual
brackets, not an unconditional requested-delta guarantee. Validate all
integer/tolerance inputs. At b=U every valid delta is met exactly by
CE8, without a headroom division or cap build.

The requested-accuracy acquisition order is paid FB for b, fresh SA and
CE/BP's O(H_F) K-independent envelope/B prepass, then choice of K BEFORE
its one profile/root run. No hidden first profile build learns B. The
exact cap is a valid positive-headroom fallback, not a selected quadratic
zero-headroom route. Different K need not improve observed errors or
witnesses monotonically. No rate better than CE, free changed-U stream
or future rebuilt projection guarantee is inferred.

Each inner endpoint has its own actual full flow. Their Cartesian
product is not jointly feasible. Outer bounds contain the whole current
cutoff set and can be installed simultaneously with ordinary LP-OBBT
validity when this is the COMPLETE valid current relaxation and U has
appropriate authority. Inner coordinates are witnesses, not installable
outer bounds. The scope qualifications in SP7 remain essential.

## SP5. Real handles, replay and complete work/allocation charges

The selected compiler uses fixed arrays and explicit traversals: SP1
validation, SP2 B/d/J construction, SP3 factor/box/cost/source records
and root/isolate checks each cost O(H0) rational/index/comparison work
and TOTAL allocated records on indexed direct input. External indexing,
raw-source conversion/discovery and actual decoding are charged separately.
One feasible phase-I traceback, when requested, is O(H0) plus its replay
and output. It is not secretly required as a supplied baseline.

A CE handle references the shared compiled input/map, its immutable root
or SA version, original arc ID, acquired coordinate/cost/error and any
actual mixing weight; it refers to a real inherited traceback, not a
promise to solve a new problem later. Selecting the two handles per
original arc costs O(m) fields/records; retaining CE's other O(H_F)
coordinate fields remains paid. No dense original vector is copied per
compact handle and no physical child subgraph is copied per node.

For any requested full point, decode the ACTUAL complete compiled point,
including every auxiliary/slack needed by its engine. Project the literal
f fields and replay original arc boxes, EVERY original vertex balance,
objective c0+sum c_e*f_e, and the claimed endpoint coordinate. An outer
uncut policy is checked in F with its claimed W<=U+e_e; it need not meet
v<=U. An inner witness or CE8 endpoint additionally meets the ACTUAL cutoff.
Any fixed-source coordinates or external source rows are reinserted and
checked at their actual size. Copying, index/source expansion, original
raw-row arithmetic and emitted fields/bytes are all paid per point.

Let T_idx be a charged bound covering BOTH actual external indexing/
map/discovery work and its total allocated records, when not already
included in direct H0. No size-independent bound on that term is assumed. One direct selected run has these rational/index/
comparison and TOTAL allocated-record bounds, plus actual encodings:

| Branch or supporting operation | Complete compact work/records |
|---|---|
| compiler, certificate validation, finite bounds and source records | O(H0)+T_idx |
| literal zero-cost cutoff | compiler + O(H_F) fresh SA |
| one general exact FB minimum and full anchor | compiler + O(H_F log(2+H_F)) |
| general exact b=U endpoints | compiler + O(H_F log(2+H_F)) FB + O(H_F) FCERT/face/fresh SA |
| b<U fixed or directly chosen budget | compiler + O(H_F log(2+H_F)) FB + O(K H_F log(2+K H_F)+H_F log^2(2+K H_F)) |

All O(H_F) validation/domain/envelope passes made by separate engines
are real work; they fit the displayed orders rather than disappearing.
The accepted engines count persistent old versions, sort scratch, deleted
constructors, query copies, temporary ranks, cost/error/seed records and
all allocation history. Compiler arrays and stacks add only O(H0).
The whole bound is not merely live storage. Since H_F=O(H0), this is a
linear-size compiler composition, not a count in an artificially tiny
normalized graph. T_idx includes actual source arrays/records as well as
work; no bound for unspecified discovery follows from the table.

Each requested full point costs O(H_F) SA reconstruction in the zero-cost
or b=U branch; in b<U it costs CE's
`O((K+1)H_F log(2+K H_F))` decoder/allocation, plus O(H0) original
projection/copy/replay and actual source expansion/serialization. Each
of r requested points pays its own charge and emitted encoding. Printing
all 2m full vectors has at least Omega(m^2) scalar output in general.
Compact near-linear acquisition does not include dense output for free.

If J budgets are rebuilt by doubling to K_last on unchanged data, pay
every build/search/check/output. CE's correct cumulative core is paid
reusable FB plus `O(K_last H_F log(2+K_last H_F))` profile work AND
`O(J H_F log^2(2+K_last H_F))` root work, plus actual repeated source
validation and requested outputs. Do not absorb the J-fold term into
the last-run order without another proof. Direct accuracy selection is
one run. New balances, bounds, costs, rows or cutoff streams have their
actual new validation/construction/search costs and encodings.

## SP6. Compiler bits and composition with consumer bit bounds

Let h=2+H0 and ell=1+L0+ceil(log2 h). All primitive rational source fields
are explicit. Every B_N is a sum of distinct original internal balances.
Every d_N is a left internal sum plus its fresh join balance. J operations
use only addition/subtraction/sign reflection and min/max selection.
Fix the comparison branches: the entire compiler is an acyclic linear
circuit of O(H0) bounded-fanin operations with coefficients 0,+1,-1 and
primitive rational seeds. A product D of all seed denominators has at
most L0 bits; every reduced denominator divides D. A circuit path uses
an operation once, and at most 2^O(H0) paths contribute to an output.
Magnitude is at most 2^O(H0) times the largest seed magnitude. Thus
O(H0+L0+1) bits would already suffice up to constants; the explicit loose
bound

```
R_comp=O(h*ell)                                        (11)
```

covers all compiler rationals, comparisons and single-operation
unreduced temporaries. Exact gcd reduction after each operation prevents
representation growth from unreduced additions. There is no division by
a computed balance or cost and no product of two derived coordinates.
Index arrays need O(log h) bits per entry on valid indexed data.

The generated matrix has only unit signs; all RHS/box values have the
bound (11), and costs are copied only on f. Including all direct source
references, the explicit full generated encoding satisfies
`L_F=O(h^2*ell)` and `H_F=O(H0)`. Equality slacks add fixed -d or zero,
not a numerical amplification. External map evaluation whose output is
not an explicit primitive seed must pay its actual operations and its
resulting encoding in L0; arbitrary compressed arithmetic circuits are
not covered by (11) in a smaller source description.

Apply consumer theorems to ACTUAL H_F,L_F, not maximum input coefficient
length. FB5 has `N_FB=O(H_F log(2+H_F))`,
`B_FB=O(H_F^2*(L_F+log(2+H_F)+1))` and per-number bound
`Q_FB=O((N_FB+H_F+1)^2*B_FB)`. BP7 covers its profile/error/decoder data;
CE6 gives `Q_CE=O((2+H_F)^20*(1+L_F+log(2+H_F)))` for its inherited
and cost-derived roots, seed weights, prices and mixtures. The compiled
geometry introduces no extra ratio feedback into those constructions.
Consequently Q_CE=O(h^22*ell) here. An H0-term original activity/objective
replay adds at most one polynomial factor for bounded sums/products.
A deliberately loose common per-number composition bound is

```
Q_SP=O(h^24*ell).                                      (12)
```

For b=U, CE6 already composes FB with FCERT4's
`O(H_F^2*(L_F+Q_FB+log(2+H_F)+1))` price bound and fresh SA's
fixed-coefficient endpoint arithmetic. Fixing a residual sign only
selects an existing augmented endpoint; no residual division is added.
Constant-cost SA has its own smaller primitive-coefficient encoding
bound. These are reused mathematical contracts, not new executions.

The bounds concern points actually produced by these specified algorithms.
They do NOT bound every feasible rational flow in input size: bounded
numerical intervals allow externally supplied points of arbitrarily large
encoding. Reading/checking an external point or certificate pays its
actual total length P. Its forward extension uses linear sums/copies of
those coordinates, so the same argument applies with L0 replaced by
L0+P; raw replay likewise counts those actual operands. No unspecified
arithmetic-circuit certificate receives a uniform bit bound.

Elementary exact integer/gcd arithmetic can conservatively charge the
cube of the applicable per-number bound per rational operation/comparison.
Thus multiply each displayed operation bound by O(Q_SP^3) for a loose
algorithmic bit-work bound and count its numeric/index bits as well.
Actual source reads, string comparisons, decoding, whole-file buffers and
output bytes remain separate. Requested full points pay their own engine
reconstruction and replay at those encodings. A later OBBT rebuild is a
new paid input with a new L0; no identical trajectory, constant-bit stream,
conditioning guarantee or strongly polynomial bit/runtime claim follows.

## SP7. Mathematical authority and limits

SP1–SP3 supply a new compiler premise for accepted CE; CE is not being
reproved or generalized to arbitrary polyhedral factors. Physical cycles
are admitted only through this verified single-commodity TTSP structure.
Four McCormick planes, potential equations, shared state-throughput laws
or bilinear observations cannot be called one affine factor or discarded
to fit it. Compiling individual state flows does not remove coupling
between states or produce a joint bilinear hull.

For the COMPLETE valid current LP relaxation, original-arc safe outer
bounds have ordinary frozen LP-OBBT authority under the admitted cutoff.
For a fixed-original-input flow repair slice, results concern only its
conditional arc/repair projections and emptiness, not global bounds on
movable original inputs or a full-relaxation lower certificate. Inner
points are continuous LP witnesses, not automatically original nonlinear
or integer incumbents. They do not certify a feasible Cartesian product,
protected rebuilt box, all-future survival or integer rounding.

FNR's opposite forest-to-flow map and its explicitly proved raw dual
maps are strong antecedents, not an inverse certificate map for this
compiler. Derived finite J bounds have their own balance provenance;
normalized prices cannot simply be returned as original potentials.
Raw dual/Farkas/potential acquisition, flattening and replay would be
additional work with an additional proof, not a hidden free output.

Exact favorable-core CB methods, repeated FB conditional solves, classical
flow methods, warm coordinate LPs and native propagation remain baselines.
This packet supplies no cheap unrestricted exact all-marginal oracle,
useful B/headroom, native workload frequency, economic-gain measurement,
publication priority or solver saving. All SP0–SP7 claims/helpers/costs
and their complete combination await two fresh full independent reviews.
