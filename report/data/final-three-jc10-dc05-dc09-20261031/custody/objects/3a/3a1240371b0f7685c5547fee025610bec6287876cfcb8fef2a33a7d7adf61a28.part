# Minimum-arity directed motif decomposition and original-flow approximation

2026-10-27. **AUTHOR CANDIDATE, 0/2 independent ENTIRE full reviews.**
Root and helpers are coauthors, not review votes. This separate complete
source proves the modified compiler, minimum-arity certificates and the
original-flow corollary. Both new ENTIRE reviews must cover all new claims
and the complete unchanged AM449/MT639/producer362/TF667 proofs used below.
Earlier accepts or component checks do not supply a new mathematical vote.
Frozen earlier sources and historical candidate headers remain unchanged.

The compiler minimizes maximum CHILD SLOT arity for one exact directed
substitution grammar. Its graph tools are classical separation/minor
arguments. It does not optimize the running time of every possible flow
algorithm, recognize another graph parameter, or prove a uniform FPT bound.
No SPQR oracle, native benchmark, priority or solver-speed claim is made.

## 1. Models and complete theorem

The structural input is a finite directed multigraph G=(V,E), n vertices,
m>=1 distinct original arc IDs, and distinct ACTUAL terminals S,T. Require
a DAG and every original vertex/arc on a directed S-to-T path. Vertex and
arc labels have finite binary encodings. Admissible motif arity bounds
are integers k>=2. Define

    k_* = min{k>=2: G has a valid arity-<=k TREE in Section 2}. (OM1)

The minimum exists: for m>=2 the entire graph is one m-slot cell with
original leaves; for m=1 the graph is its own leaf. The latter has k_*=2
by the admissible-bound convention. This is not a minimum vertex count,
number of cells, treewidth or physical-feasibility parameter.

**Theorem OM, structural part.** A deterministic polynomial-bit producer
returns k_*, a valid TREE of maximum cell arity k_* (with the floor-two
leaf convention), and an explicit matching lower certificate. For k_*>2
the latter is a simple 3-connected minor H of the original undirected
graph augmented by ONE metadata reference ST, with |E(H)|=k_*+1. Its
branch-set model is produced and checked in polynomial work, without a
minor oracle. For k_*=2 the parameter domain supplies the lower bound.
Every allowed proper-cut choice gives the same optimum value. Given a
binary integer K>=2, existence of an arity-<=K TREE is recognized by
comparing k_*<=K. Failed graph preconditions report unsupported structure,
never physical infeasibility.

For the flow corollary all numerical data are finite rationals, with

    D>=0, u_e>=0, f_e,a_e,b_e>=0, 0<epsilon<=1,
    z_e in{0,1}, 0<=x_e<=u_e z_e, x_e real,
    N x=D(e_S-e_T),
    G(x,z)=sum_e[f_e z_e+a_e x_e^2+b_e x_e].                  (OM2)

N is outgoing-minus-incoming incidence. Every original internal balance
is zero and retained. There is no positive on-flow minimum, signed flow,
extra physical row, negative cost, interacting objective or potential law.
Zero fees, caps and running coefficients are allowed. Linear running
costs are ordinary fixed-charge flow; quadratic running costs remain a
formal extension without an authenticated complete application.

**Theorem OM, flow part.** Apply the unchanged MT producer to the computed
TREE with its computed k_*. It certifies original infeasibility, returns
an exact rational original zero optimum, or returns rational original-
feasible (xhat,zhat) and rational beta,uhat satisfying

    0<beta<=OPT<=uhat=G(xhat,zhat)<=(1+epsilon)beta.           (OM3)

Let I include all original graph/model data, labels, epsilon and any
requested K encoding, and I' the model plus computed TREE. Then I'=poly(I).
With C=O(m/epsilon), and J=poly(I') the paid probe count (J=1 on an
infeasible/zero branch), production, explicit output and replay cost

    poly(I)+2^{O(k_*)} J m(C+1)^{k_*}
                              P(I'+log(C+1)+k_*),            (OM4)

for an absolute polynomial P. For EACH FIXED k_* this is an FPTAS in
binary input and numerical inverse accuracy, with a k_*-dependent
exponent. It is not h(k_*)poly(I,1/epsilon) with an absolute exponent,
accuracy-bit polynomiality, strong polynomiality or global runtime
optimality. Structural minimization itself is polynomial on EVERY
eligible graph; the subsequent flow algorithm can be exponential.

## 2. Literal target grammar, prechecks and original data

A leaf e=(p,q), p!=q, has its actual ordered endpoints, two vertices and
one original arc. Leaves are bijective with E. A cell has d distinct
children and exactly d directed motif slots, 2<=d<=k, bijective with
the children; parallel slots are allowed. Its motif is a DAG with distinct
ordered poles and every vertex/slot on their forward terminal path.
Motif labels are injective original vertex IDs. Hence it has <=2d vertices.

A child replaces its ordered slot endpoints. Child leaf sets are disjoint;
child interiors avoid all motif vertices and other child interiors.
Children intersect EXACTLY at endpoints prescribed by their slots. The
assembled cell is precisely those unions/identifications and its actual
poles are the motif poles. The root equals the ENTIRE original graph
with S,T. No shared circuit, unary cell, unlisted vertex or extra terminal
identification is permitted. This is the literal MT grammar.

Verify tree parents/reachability, every leaf/slot bijection, ordered maps,
arc disjointness, exact vertex intersections, motif paths/orders and
root equality by explicit sets and traversals. With m leaves and arity
>=2 there are <=m-1 cells and <=2m-1 nodes. All original internal balance
rows remain part of the flow model and its checker.

For graph prechecks, topological sorting and forward/reverse reachability
from S/to T suffice. A slot ab then joins an S-to-a prefix to a b-to-T
suffix; a repeated vertex would contradict acyclicity. Do not delete
dead, isolated or zero-capacity arcs to force the promise. Reindex input
IDs, retain their lookup and choose the smallest ready index in sorting.

Numerical data remain caller-owned lookup records on original leaf IDs.
References, markers and motif slots introduce no original flow variable,
gate, cap, fee, objective term or balance. Every original leaf occurs
exactly once, so every f_e z_e and original running cost occurs once.
This is analytic preservation by identity, not a claim that a structural
diagnostic executed numerical capacities, fees, gates or a flow optimizer.

## 3. Complete reference-aware proper-cut compiler

A carrier has original-vertex set W and ordered p,q. Each physical slot
owns a nonempty program over original leaves. Programs have disjoint
leaves/interiors; their interiors avoid W. Their exact assembly is the
represented module. Every carrier vertex/slot lies on a forward p-to-q
path. Initially its programs are original leaves. Keep one fixed original
topological order throughout.

Add ONE distinguished UNDIRECTED metadata reference pq to the carrier.
It has no physical program or leaf. A physical pq arc is distinct even
when parallel to it. The augmentation is biconnected for |W|>=3: after
deleting w, a path through any remaining v has a prefix to p or suffix
to q avoiding w. If w is internal, reference pq joins those anchors.
If w=p all remaining suffixes reach q; if w=q all prefixes reach p.
Two-vertex bonds are handled directly without a convention for them.

Enumerate unordered pairs lexicographically and choose the first PROPER
two-cut: deleting its poles leaves at least two NONEMPTY components.
A direct uv edge plus one connected rest is not a proper cut. Splitting
only that edge could leave the same large graph and loop, so is forbidden.
Order components by their least indexed vertex. Each component attaches
to BOTH cut poles; otherwise its sole attachment is a cut vertex.

Every physical slot with an endpoint in a component belongs to that side.
No slot joins two components. ALL direct physical uv slots stay once in
the parent; induced child graphs that duplicate them are not used. An
earlier marker moves with its WHOLE owned program, never a cloned leaf.

If a reference endpoint survives deletion, retain its component C_ref.
If both survive they are in the same component, joined by the reference.
If neither survives, C_ref is empty: the reference itself is a trivial
bridge on the cut poles, not a fictitious vertex component. All other
components have neither current terminal in their interiors.

Every nonreference side is a forward two-terminal module. A carrier
p-to-q witness through any of its vertices/slots enters and leaves through
the cut poles. A DAG path cannot enter/leave at the same pole or revisit
a pole. Its segment joins distinct poles; the original topological order
gives the SAME direction for all such segments. Rename the earlier pole
u and the later v. This also covers every marker's represented program.

Recursively compile each nonreference C_i union {u,v}, with its own
metadata reference uv; replace it in the parent by one forward uv marker
owning the resulting program. The parent keeps C_ref union {u,v}, old
reference pq, all direct uv slots and reference-side slots. Its actual
ordered poles remain p,q. Contracting witness segments proves its path
invariant, and the fixed topological order excludes cycles. Recursively
compile the parent. Cuts containing neither, one or both old poles are
therefore covered by the same explicit rule.

New child carriers meet the parent and each other only at their declared
cut poles. Old program interiors avoid every current vertex and each
other. A later cut moves an old marker as a whole. Thus nested markers
preserve exact grammar intersections and leaf ownership. A child hides
no original terminal or nonzero internal injection.

Run with atom threshold h=n, so no valid graph is rejected on atom size.
Every recursive child and parent has fewer carrier vertices. For the
sharper count, give a carrier weight w=|W|-2. Component sizes sum to w;
recursive nonreference sides have weights |C_i| and the parent has weight
|C_ref|, or zero. Positive weights are conserved and each split has at
least two positive descendants. For n>=3 there are <=n-3 splits, <=n-2
positive terminal calls and <=n-3 zero-weight parent terminal calls,
hence <=3n-8 calls total. For n=2 there is one call.

## 4. Modified atom emission and exact nested ownership

At a carrier with no proper two-cut, exclude the metadata reference FIRST.
Group ALL physical slots with equal ordered endpoints, including markers,
by binary parallel cells. Order endpoint pairs lexicographically, programs
by least owned leaf ID, and left-associate each bundle. Keep each program
and its original data separately; no numerical cap/cost is merged.
The remaining physical carrier is a simple DAG; opposite directed slots
would form a cycle. Emit by exactly these rules:

1. If |W|=2, the sole grouped physical slot is p-to-q. Return its program
   without a unary cell. Its binary bundle cells, if any, remain.
2. If |W|>=3 and NO grouped physical p-to-q slot exists, emit the entire
   remaining motif with its current programs.
3. If |W|>=3 and grouped physical p-to-q exists, move its whole program
   P to one child of a new binary parallel root on p,q. Its other child
   is the cell on W containing ALL other grouped slots/programs. These
   root slots are distinct parallel p-to-q slots. The reference is never
   a child or physical leaf.

A directed p-to-q carrier path using the direct slot consists ONLY of
that slot: it starts at p, reaches q immediately, and cannot revisit a
pole. Thus every non-direct slot and internal carrier vertex has a
terminal-path witness avoiding that slot. Deleting it preserves those
witnesses and acyclicity. Since |W|>=3, an internal vertex requires a
remaining path with at least two slots. The remaining motif therefore
has arity >=2, with every vertex/slot on its p-to-q path.

The moved program's interior avoids W and all other program interiors.
The remainder is exactly W plus those other programs, so it meets P
EXACTLY at p,q. Its old child/motif intersections remain exact; the outer
binary motif has only p,q. This covers a direct group containing previous
markers with many original interior vertices. Move P once without cloning
or truncating it. No unary remainder or shared program is introduced.
Factoring is one emission, not another separator recursion; its remainder
has no direct pole-pair slot and cannot trigger a factoring loop.

The resulting TREE is the entire original graph with each leaf exactly
once. It covers one original arc, two-vertex parallel bonds, triangle
atoms and physical/reference parallels. All new cells have arity >=2,
so the <=m-1 cell and <=2m-1 node bounds still hold despite factoring.

## 5. Paid root-minor-model production

Structural minor witnesses are separate from physical programs. Let
G^+ be the original UNDIRECTED multigraph with its m physical edge IDs
and ONE extra metadata reference ST, giving m+1 root edge IDs. A caller
minor model stores, for each carrier vertex, a nonempty connected set of
root vertices. These branch sets are disjoint. Each carrier edge, including
its reference, has a DISTINCT root edge witness crossing its endpoint
branch sets. Initially all sets are singletons and edges witness themselves.
All directions are ignored in this model only; no physical row is altered.

For a parent step choose a simple u-v path through EACH removed nonempty
component. Connectivity and attachment at both poles produce these paths
by ordinary searches. Their interiors are disjoint and avoid retained
vertices. Delete other removed material and contract every path edge
except its last edge into u, leaving v separate. Keep the last edge as
the new marker witness. The OLD reference is retained and never used by
these paths: nonreference sides contain neither surviving reference
endpoint, and a direct reference on {u,v} is not a path through a nonempty
component. Direct retained uv physical edges remain separate too.

For an individual child choose a simple u-v path in ANY OTHER component
side, which exists at a proper cut, and contract all but its last edge
to obtain the child's NEW reference. Delete all other outside material;
retain only child-side physical slots. A direct old reference can instead
be used when available, but is not kept a second time. Distinct children
have SEPARATE minor models and may reuse the same outside root material.
No global disjoint packing of all references is assumed.

To compose with the caller model, union its branch sets along each
contracted prefix into the u set. They remain connected via the contracted
edges' root witnesses. Keep the last root witness for the new marker or
reference, and retain the witnesses of other surviving edges. Distinct
last edges and surviving edges were distinct caller edges; disjoint path
interiors and injective caller witnesses preserve distinct root IDs.
Removed branch sets not on retained paths are discarded. Thus models
are produced by explicit searches, unions and retained root IDs, not an
existential graph-minor or original-flow oracle.

Each model contains <=n root vertices across its sets and <=m+1 edge
witnesses. There are O(n) calls. Storing every separate model costs a
polynomial number of O(log(n+m))-bit IDs, even if branch sets are copied
explicitly. A final simple augmented atom H retains one carrier witness
per unordered endpoint pair after dropping directions/parallel duplicates.
It is therefore a produced minor of G^+. Vertex sets may contain root
vertices outside a module's physical program; they are structural
witnesses only and never change cost or leaf ownership.

## 6. Every-hidden-parse lower bound and exact minimum

An augmented hidden cell kernel with d child slots has d+1 multigraph
edges, counting its ONE terminal reference separately even when parallel.
An augmented original leaf has two. A hidden arity bound k>=2 therefore
gives at most k+1 edges in every actual augmented kernel.

Here is the full needed localization argument. In a clique 2-sum the
summands meet exactly at u,v and each ALREADY contains uv. For a simple
3-connected minor H with >=4 vertices, at most two branch sets meet u,v;
every other set lies wholly on one side. If both sides contain such sets,
deleting those at-most-two boundary H vertices disconnects H, impossible.
Choose the side containing all other sets and restrict the boundary sets.
A set meeting only u (or only v) remains connected: an outside excursion
returns only through that same vertex. If one contains both, the existing
uv edge connects its pieces. If distinct sets contain u and v, uv preserves
any lost adjacency between them. Other required adjacencies remain.
Thus H is a minor of ONE actual summand, without adding an edge there.

Substitution glues a chosen parent slot to the child's reference and
deletes exactly those edges. Other parallel slots and the parent reference
remain. Exact grammar intersections make this an edge 2-sum, a subgraph
of the clique union retaining uv. Both pre-deletion summands already had
that edge; there is no free completion on an absent pair. Localization
therefore descends through the finite hidden TREE to one augmented cell
kernel or leaf. Minor operations cannot increase total multigraph edges;
distinct H edges need distinct inter-branch-set host edges. Hence, for
EVERY hidden valid arity bound k,

    |E(H)|<=k+1, so k>=|E(H)|-1.                             (OM5)

For a compiler atom of >=4 vertices, its simple augmentation H is
biconnected and has no proper two-cut, hence is 3-connected. Section 5
produces its root minor model, so OM5 applies. If d is its grouped
physical slot count, then without physical pq, |E(H)|=d+1 and emission
has d=|E(H)|-1 slots. With physical pq, |E(H)|=d and factoring leaves
d-1=|E(H)|-1 slots plus a binary parallel root. DAG orientation makes
physical pairs distinct unordered pairs. Thus in both cases its remaining
cell arity is <=EVERY hidden k; parallel bundles/root cells have arity two.

A three-vertex atom has ordered vertices p,a,q. Paths through a require
p-to-a and a-to-q, with only p-to-q optional. Emission is the two-slot
series path, optionally under a binary parallel root. Two-vertex atoms
and bundles also contribute only binary cells; a leaf uses convention two.
Therefore the entire output maximum r' satisfies r'<=EVERY valid hidden k.
Its own valid TREE witnesses k_*<=r'; use a minimum hidden parse to get
r'<=k_*. This proves r'=k_* for every allowed proper-cut choice.
No canonical atom system or minimum hidden parse is computed or assumed.

More explicitly, for the computed atoms,

    k_* = max(2, max_{atoms |W|>=4} [|E(H_atom)|-1]).         (OM6)

Small atoms/bundles contribute at most two and every large atom emits
the displayed remaining arity. The empty atom maximum contributes nothing.
This is a consequence of the output analysis, not an imported structural
characterization. Comparing the computed integer with any requested
binary K>=2 proves the recognition claim; no loop over numerical K occurs.

## 7. Finite minimum-arity certificates and structural work

The emitted TREE is an upper certificate verified by Section 2. For
k_*=2 its matching lower is just the admissible-domain condition k>=2.
For k_*>2 choose an attaining large atom in OM6. Output its simple H and
the produced root branch sets and crossing root edge IDs. Check that H is
simple, loop-free and has >=4 vertices; check nonempty disjoint branch
sets, connectivity in G^+, all crossing endpoints and DISTINCT root edge
IDs, and 3-connectivity by traversals after each vertex/pair deletion.
Also check |E(H)|=k_*+1. OM5 then supplies the universal lower for EVERY
possible hidden TREE, while the emitted TREE proves the matching upper.
No original hidden parse or NP-style minimum assertion is trusted.

Each carrier has <=m physical slots: every removed nonempty side has a
u-v path with >=2 slots, so its one replacement cannot increase the parent
count. Across O(n) calls, testing O(n^2) pairs by components on O(n+m)
data, forming programs and carrying the explicit root models takes a safe
O((n+m)^6) elementary graph/ID operations. Reindexed IDs and original
lookup data give polynomial bit work; checking a lower model and all
single/pair deletions is also polynomial. The sum of TREE cell arities is
O(m), and motif vertices are <=twice arity, so its encoding adds
O(m log(n+m)) bits beyond original input/lookup. Lower-model sets/edges
are polynomial size as proved in Section 5. No capacity or physical
accuracy parameter is a structural counter.

To reproduce the deterministic TREE, regenerate lexicographic choices,
reference handling, program group order and factoring, then compare its
IDs/slots. For certification alone, checking the TREE plus the structural
lower witness suffices; the checker need not reproduce a canonical parse.
These certificates concern minimum SLOT arity, not a lower objective bound.
The latter comes from the separate MT coverage proof below.

## 8. Original-flow corollary: complete paid MT interface

The ENTIRE frozen [AM449](automatic-motif-flow-decomposition.md),
[MT639](bounded-motif-flow-fptas.md),
[producer362](../checks/flow_width_two_frontier/scout.md) and
[TF667](two-terminal-flow-fptas.md) are immutable proof inputs in this
packet. All were read in full. The source hashes and whole used-review
scope are explicit in the packet. No accepted header supplies a free
optimization primitive or a new vote. The new compiler supplies MT's
EXACT verified grammar with computed arity k_* and the original m leaves.

| Complete used proof | Obligation consumed here |
| --- | --- |
| MT 2-3; producer 1,3; AM grammar | All-real original restriction, compact-face vertex existence, full-rank active-row enumeration, all-cut max-flow equality and fixed rational requested-flow production |
| MT 4; TF 3 | Full/free transfer and ACTUAL original cuts, infeasible/zero cases, all positive-scale coefficient-set branches and a recovered original UB |
| MT 5-8; producer 2,4; TF 4-7 | Rational inverse, reserve on EVERY original leaf, ALL budget tuples/cuts, all-point dominance/coverage, wrong-probe/capped lowers, schedule and relative aggregation |
| MT 9-10; producer 5-6; TF 8-9 | Distinct-leaf sums, TU/common grid, actual rational heights, complete original output and replay |

For completeness the composed algorithm and all interface branches are
explicit. If D=0 return all-off value zero. Otherwise run the full-cap
motif recursion with v_e=u_e, taking at each cell its ordinary maximum
flow with child capacities. MT proves a paid producer: enumerate all
independent active systems, solve rationally, check every row/bound and
keep a maximizing vertex; enumerate all directed cuts to certify it.
No capacity-range augmentation, numerical LP or unit-cost flow oracle is
used. Requested q in[0,capacity] is produced by fixing q and enumerating
active vertices, not by repeatedly scaling rational maximizing flows.

Recover the full endpoint in original arcs and its ACTUAL residual
reachable vertex cut. D above its capacity proves original infeasibility.
Otherwise recover D, close zero-flow gates and evaluate actual UB. The
original feasible set is a finite union of bounded closed support
polytopes with a continuous objective on each, so its optimum is attained.
Repeat with capacities u_e on FREE arcs f_e=a_e=b_e=0, zero elsewhere.
Its endpoint/cut gives C_free. Exactly D<=C_free admits an original zero
optimum, including all-zero coefficients and zero caps. A positive-flow
nonFREE arc would contribute positive cost, proving the converse.

On the feasible positive branch delta=D-C_free>0 and q0=delta/m. Every
original feasible point sends >=delta nonFREE flow across the restricted
ACTUAL cut, so one such arc has flow >=q0. A positive-fee ON gate gives
f_min; otherwise that nonFREE arc has a positive running coefficient and
gives c_min min(q0,q0^2). Use LB=min(f_min,c_min min(q0,q0^2)) if both
positive sets exist, only f_min if just fees exist, or only the variable
bound if just running coefficients exist. Both sets empty is impossible
here. These are global all-point bounds 0<LB<=OPT<=UB, not support guesses.

Put tau=epsilon/8. For integer j=0,1,2,... through the first
U_j=2^j LB>=UB, set U=U_j, sigma=tau U/m and
C=ceil((1+2tau)m/tau). Budgets are integers c=0,...,C. For each leaf
return zero if sigma c<f_e, its full u_e if affordable, otherwise a
rational inward bracket lower endpoint of width <=sigma/[2H_e], where
H_e=1+2a_e u_e+b_e. Ordered direct cases include zero cap, flat cost,
B=f_e and FREE zero-budget capacity; no zero logarithm or derivative
division is used. MT's exact bisection and derivative-bound proof give
coverage whenever leaf budget >=original leaf cost+sigma.

At every cell enumerate ALL child budget tuples summing to c and all
motif cuts, retaining a maximum capacity, attaining tuple, primal and
cut. Saved layouts attain every smaller rational requested flow at
actual cost <=sigma c. Every arbitrary allocation is dominated by its
tuple and child capacities. Recover D at the least containing root index
c*, unfolding ALL selected children; if none, label CAP-EMPTY only.
All original balances/gates and costs are recovered without tolerance.

For ANY original point with G<=U, the proof allocation
c_e=ceil(cost_e/sigma)+1 on EVERY original leaf, including OFF leaves,
satisfies sigma sum c_e<G+2tau U and fits C. Leaf slack and domination
preserve exact demanded D. Hence the original global lower is
min(U,sigma c*-2tau U) for a nonempty probe, or U for CAP-EMPTY.
Wrong low/high probes remain valid; capped failure is never original
infeasibility. A recovered upper is actual G<=sigma c*, not merely its
budget. An attained optimum has a probe OPT<=U<=2OPT with gap <=4tau OPT.
Aggregate beta=max(0,LB,all probe lowers) and the least actual feasible
upper among UB and probe values. The MT proof gives
beta>=(1-4tau)OPT>0 and uhat/beta<=1+4tau/(1-4tau)<=1+epsilon.
Thus OM3 holds on the ENTIRE original feasible domain with no objective
shift, physical grid, omitted fee or unproved value-query assumption.

## 9. Full bit work, flow output and replay

The compiler/lower-certificate encoding is polynomial, so I'=poly(I).
MT's positive LB/UB have polynomial rational heights, making
J<=2+ceil(log2(UB/LB)) polynomial in I'; zero/infeasible branches use J=1.
Each leaf inverse has polynomially many exact comparisons in the binary
height of 2u_e H_e/sigma, and every produced endpoint has polynomial
height in I'+log(C+1)+k_*. Large numerical caps, costs, demand and inverse
slopes enter bit lengths, not enumerated ranges.

At a cell, all c jointly test <=(C+1)^{k_*} budget tuples and
2^{O(k_*)} cuts/active systems, with polynomial bit work per operation.
There are <=2m-1 nodes. This and polynomial structural work give OM4.
Across probes table records number O(J k_* m(C+1)) polynomial-height
rationals/indices, plus leaf brackets, full/free cuts/flows, recovered
original points and the structural minimum certificates. Explicit output
and replay are paid by OM4, not merely an arithmetic operation count.

The MT denominator argument applies without change to the factored TREE.
Each message is a sum of DISTINCT selected original leaf endpoints:
cuts select disjoint child leaf sets and min/max select existing values.
For a recovered layout unfold ALL endpoints v_e and set
Q=denom(D) product_e denom(v_e). Directed incidence and unit bounds are
TU by the square-minor expansion proof in MT. Every fixed-q active solve
therefore keeps every slot flow in the SAME Q^-1 Z through all levels.
Initial full/free endpoints use their analogous input-cap grid. Q has
polynomial bit length, never a state range. Original degree-two G uses
the same rational flows and original coefficients/fees. Factoring neither
duplicates a physical leaf nor multiplies arbitrary old denominators.

Replay checks graph preconditions, the TREE and k_* lower certificate,
original OM2 signs, full/free recurrences and ACTUAL original cuts, every
zero/LB coefficient-set branch, all probes/brackets, EVERY budget tuple
and cut minimum, selected active witnesses/ties, least indices or capped
failures. It checks every ORIGINAL flow, cap, gate and incidence row,
recomputes unchanged G and all lower/upper selections, and checks OM3.
Its universal objective lower rests on the complete MT slack/domination
proof, not the structural minor lower or a finite diagnostic. Extra
requested rational flows pay their input height; no slice/value oracle
is invoked. Constant/zero/singleton capacity faces and deep trees retain
the proved active-system/TU branches.

## 10. Graph examples, limits, classical credit and evidence

The triangle Sa,aT,ST has no proper two-cut. Emission factors ST into
a binary parallel root and a two-slot series child, giving k_*=2; the
old emission had arity three. On a complete forward DAG with h>=3 ordered
vertices, actual S first and T last, emission removes physical ST and
leaves binom(h,2)-1 slots under a binary root. Every remaining edge keeps
a path: Sa continues to T, aT has prefix Sa, and internal ab has Sa,ab,bT.
For h>=4, its simple augmentation K_h is a 3-connected minor with
binom(h,2) edges, giving the matching OM5 lower. For h=3 the answer is
two by convention. Thus the produced value/certificate is exact on this
infinite family, without a numerical experiment.

There are no minimum values three or four. A simple 3-connected H on
>=4 vertices has minimum degree >=3: deleting <=two neighbors of a
lower-degree vertex would separate it from another remaining vertex.
It has >=6 edges, hence remaining arity >=5. OM6 gives k_*=2 or >=5.
Two-slot forward motifs are exactly a series path or parallel pair, so
hidden arity-three/four parses compile to actual-terminal TTSP trees.
Wheatstone Sa,Sb,ab,aT,bT augments to K4: OM5 gives lower five and its
one five-slot cell gives upper five. No moving boundary theorem is read
or imported through these elementary graph deductions.

Bounded original network width alone does not bound k_*. Take rim path
S=v_0->...->v_(q-1)=T, q>=3, and hub c between v_j,v_(j+1) in the
topological order. Add spokes v_i->c for i<=j and c->v_i for i>j.
All arcs are on S-to-T paths. Bags {c,v_i,v_(i+1)} form a size-three
path decomposition of the fan. Reference ST makes a wheel on q+1
vertices, with no proper two-cut: two rim deletions leave the hub joining
the rest; hub plus one rim deletion leaves a connected rim path. Its
2q edges give k_*>=2q-1 by OM5, and the whole physical (2q-1)-slot
fan is a matching upper cell. This is a structural limit, not physical
hardness, a full-row-width assertion or a solver comparison.

Exact minimum concerns only this grammar. Other physical rows, supplies,
terminals, positive on minima, signed/nonmonotone costs or potential laws
do not gain MT's recovery/coverage proof through decomposition. Minimizing
slot arity does not show that every implementation or solver runs faster;
separable, fixed-support, direct enumeration and other special methods
remain stronger baselines on their own classes.

[Eppstein's actual primary](../../literature/papers/eppstein1992-parallel-recognition-of-series-parallel/original.pdf),
physical pp.1-2,14-15, already gives TTSP recognition AND decomposition,
its actual-terminal/orientation distinctions and stated parallel bounds.
The frozen source gate reports no cached genuine SPQR producer primary;
that is a corpus limit, not novelty clearance. Separation, minor
localization, flow cuts, finite interface enumeration and cost scaling
are classical tools. No unread SPQR equivalence is assumed, and missing
primaries are not evidence of world priority. MT/TF preserve their
actual native/potential/continuous-flow comparisons and limits.

The [complete author packet](../checks/optimal_motif_flow_decomposition/README.md)
archives ENTIRE449/639/362/667 and all used support, the frozen OA268 and
QA201 notes, source/evidence/control identities and explicit membership.
The old structural diagnostic is archival only: its ONE earlier run
checked 342 compilations/2,638 arc-ID/endpoint records and exact TREE
invariants. It did NOT execute physical numeric data, the new factoring,
root-minor production, minimum-arity certificates or flow optimization.
No old result is retargeted as evidence for these new operations. TF's
historical numeric examples/counters are not newly executed or adopted
as tests of this compiler. Current graph examples are analytic proofs.

Only fresh bounded metadata captures/checks are run. No saved program,
validator, new reviewer/preparation report, moving other proof, network,
CI or project-wide check is used. Previous packages and shared ledgers
remain unchanged. Both fresh NONAUTHOR ENTIRE reviews must personally
cover this whole source, ENTIRE268 support and every used449/639/362/667
proof, source/example, producer, bit/output/minor certificate and replay
claim. Exact unchanged same-reviewer earlier audits may be retained only
under identity/scope checks; old acceptance, root and helpers are not new
votes. No new result is promoted by the author freeze.
