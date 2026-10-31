# Bulk convex PL operations and an attaining affine-forest oracle

2026-10-26. **FB0--FB6 and every helper, example, cost, bit and output
claim have completed two independent full mathematical reviews.**
[ACCEPTED.md](../../reviews/ACCEPTED.md) records the exact frozen target
and both terminal verdicts. This package has its own pair; FM/FC status
was not transferred to the new bulk, overlay or composition proofs.
No children, external research, network, downloads, installations, solver
integration, project-wide verification or CI inspection were used. Only
this new direction and its scratch are authored.

The candidate replaces the two sources of logarithmic-squared work in
reviewed FM: individual segment/hinge inserts and binary-search traceback.
It proposes an exact minimum **and all coordinates of an attaining primal**
for the same bounded continuous affine factor forests, with
`O(H log(2+H))` rational arithmetic operations and **total allocated**
persistent cost and provenance nodes. Bit time is polynomial only. This is
a candidate implementation/composition theorem; optimal sorted-set union,
divide-and-conquer, balanced trees, lazy transformations, persistence,
sorted marginal allocation and tree messages are old tools. Publication
priority and practical value are unresolved, particularly against tree-TV,
slope-trick and series-parallel optimization methods.

## Status and dependencies

- FB0: precise contract and inherited FM scalar/data-structure interfaces;
  2 / 2 for their use and all new scope statements here.
- FB1: bulk convolution and pointwise addition, including all allocations;
  2 / 2.
- FB2: separate immutable allocation overlays and logarithmic attaining
  traceback, including ties and shared pointers; 2 / 2.
- FB3: actual-piece selection and immutable-weight entropy accounting;
  2 / 2.
- FB4: complete forest minimum, primal output and single-cutoff reduction
  in `O(H log(2+H))` arithmetic and total allocated nodes; 2 / 2.
- FB5: polynomial bit bound for the specified implementation; 2 / 2.
- FB6: repeated-call consequence, finite examples and practical limits;
  2 / 2.

Read dependencies: live and frozen `fast-forest-messages/RESULTS.md`,
`VERIFICATION.md`, `check_exact.py`, both terminal full reviews
`../../reviews/fast-forest-messages-{a,b}-r1.md`, and the FM entry in
`../../reviews/ACCEPTED.md`. The frozen input is
`../../reviews/inputs/fast-forest-messages-r1/`. The checker reads that
frozen FM prototype and its frozen FC reference, verifies their hashes,
and overrides algorithms only in its private in-memory namespace.
It never modifies accepted FM or runs an old full suite.

## FB0. Contract and the exact primitive interface

Variables are continuous `y_i in [l_i,u_i]` with finite rational endpoints.
The objective is `c0 + sum c_i*y_i`. Each factor is **one** affine equality
or inequality `sum b_ri*y_i = h_r` or `<= h_r`; signs and arities are
arbitrary. Each equality remains one factor. Read every raw entry, remove
zero coefficients, check constant rows, and require the resulting bipartite
row-variable incidence graph to be a forest. A false constant row or empty
interval is infeasible. Singleton intervals, no variables, isolated
variables, disconnected components and a constant objective are allowed.
Cyclic input is outside the contract and may be rejected.

Let `H=1+n+m+E`, with m the raw row count and E the number of explicitly
listed entries **before** zero removal or cancellation. Let L be the full
binary encoding length of those rational data, bounds and objective,
including indices and entries that cancel. Exact rational arithmetic and
comparisons have unit cost for FB0--FB4. The output is infeasible, or the
exact attained minimum and the full n-coordinate vector. Reading input,
recognition, output and old versions are included.

One may require unique variable indices within each row, as the prototype's
dictionary API does. Alternatively combine duplicate entries in `O(n+m+E)`
arithmetic/index operations with a variable-indexed array, a stamp array
and each row's touched-index list; initialize the n-entry arrays once,
never once per row. Append a graph edge only after that row's summation
and removal of zeros. This preserves the H bound, and L is still measured
before cancellation. The mathematical statement covers either encoding;
the prototype checks the unique-index API, not a raw text parser.

A nonempty convex PL message is `(a,v,T)`, finite on `[a,b]`, where
`v=f(a)` and T has canonical leaves `(d,s)` with `d>0` and strictly
increasing slopes. Set `b=a+sum d`. A singleton has T empty and one value;
infeasibility is separate. Piece count p means positive-length pieces.
FM0 gives these exact operations and bounds:

- Addition intersects domains; singleton intersection evaluates two values;
  on a nondegenerate intersection `p(f+g)<=p(f)+p(g)-1`.
- Infimal convolution has base `(a_f+a_g,v_f+v_g)` and the sorted union of
  slope/capacity lists, summing capacities at equal slopes; its piece count
  is at most `p(f)+p(g)`. Its domain is the sum interval.
- For `f(q*t+r)`, q nonzero, lengths divide by `abs(q)`, slopes multiply
  by q and order reverses if q<0; the new left value is f's right value
  when q<0. This includes singleton inverse-image domains.
- `min_{s<=z} f(s)=f(min(z,s0))` for z>=a, where s0 is the first minimum
  (end of the strictly negative-slope prefix). It is infeasible for z<a.
  Restrict to finite row demands, keeping negative slopes, appending at
  most one flat piece, then clipping. All-negative, no-negative, flat and
  singleton cases follow this same formula. No infinite capacity is stored.

FM1's deterministic leaf-oriented persistent AVL sequence stores height,
leaf count, length D, integral I, and first/last slopes. The permitted tag
maps `d->k*d`, `s->alpha*s+beta`, with k>0, alpha nonzero and reversal iff
alpha<0. Update `D->k*D`, `I->k*alpha*I+k*beta*D_old`. Tags compose in
chronological order; exposure copies at most two transformed child roots
and swaps them for reversal. A rebuilt parent clears its tag. No old node
is changed.

The *same* in-order tree supports slope search and cumulative-position
search. Use these FM1 bounds, including lazy exposures, rotations and
transient nodes: join costs `O(1+abs(hA-hB))`; split by position costs
`O(log(2+p))`; rank, prefix integral, value, and slope lower-bound searches
cost logarithmic work and allocations; clipping costs logarithmic; a full
tag costs constant. Split returns fragments of height no greater than the
input height. Its join costs telescope along either output accumulator,
so a split has one logarithm, not two. Traversal into an append-only array
costs `O(p+1)`, including copying exposures. These are reviewed interfaces,
not assumptions that unrelated data structures support incompatible orders.

Raw join does not coalesce equal slopes. Every completed use below either
has strictly ordered boundaries or explicitly combines its one equal slope.
Intermediate position fragments may share an old slope until their
subsequent positive jump separates them.

## FB1. Bulk operations and all allocations

For positive counts m<=n define

```
B(m,n) = m * (1 + log(1+n/m)).
```

Logs in proofs are natural; the choice of base changes constants only.
Both bulk operations cost `O(B(m,n))`, apart from the logarithmic clipping
and domain/base work explicitly separated below. Enumerate the operand
with smaller **actual** count after clipping for addition. This selection
need not agree with immutable-weight order.

### Bulk sorted slope union

Enumerate the smaller input once into an array `A[0:m]` of `(d,s)`.
Index ranges are passed without array slicing. Wrap the larger root for
provenance as described in FB2; for values alone use its cost tree.

```
Union(i,j,T):
    if i==j: return T
    if T empty: return balanced_build(A[i:j])  # index range, linear work
    k=floor((i+j)/2); (d,s)=A[k]
    (L,R)=split T immediately before slope s
    if first slope of R equals s:
        remove its first whole leaf (e,s) from R
    else: e=0
    U=Union(i,k,L); V=Union(k+1,j,R)
    return Join(Join(U, Leaf(d+e,s)), V)
```

The first slope split is a slope lower-bound search followed by one
position split. If an equal leaf exists, its capacity is found by rank
zero and removed by a second position split; there is at most one because
T is canonical. Every partition is at a whole-leaf boundary, so no
position split cuts a slope leaf in this algorithm. Each output boundary
has a strict slope gap. Build a balanced tree by halving an array range;
it uses a constant number of nodes per array element. The empty-small
branch returns the large subtree without scanning or recoloring it.
The empty-large branch's disjoint small ranges together contain at most m
entries, so their builds cost O(m) in total. These branches include
singleton inputs and two singletons at the outer call.

Correctness follows by induction on the array range: partitioned larger
slopes are respectively less than, equal to, or greater than the pivot;
the recursive unions handle exactly the two disjoint side ranges. Thus
the result is the canonical marginal-cost union. FM0's exchange argument
then proves the exact attained convolution value at every resource total,
including interior points and negative or zero slopes. FB2 supplies a
compact allocation plan, not an expanded vector of all descendants.

### Bulk addition at the smaller operand's genuine knots

Intersect domains and clip both operands, using `O(log(2+H))` work and
allocations per operand. Empty intersection is infeasible. Singleton
intersection returns its evaluated value sum with an empty sequence.
Otherwise both clipped counts are positive. Enumerate the smaller operand
g into positive capacities and slopes `(d_i,s_i)`, and form cumulative
positions `X_0=0`, `X_(i+1)=X_i+d_i` in one linear pass. The larger f has
the same clipped domain length. Start with its old cost root T.

```
AddRange(T,i,j):                   # T spans [X_i,X_j]
    if j-i==1: return Tag(T, beta=s_i)
    k=floor((i+j)/2)
    (L,R)=SplitPosition(T,X_k-X_i)
    return Join(AddRange(L,i,k), AddRange(R,k,j))
```

Set the final base **once** to `f(a)+g(a)`. At a leaf interval the smaller
function has constant derivative s_i, so the tag adds this derivative to
all f pieces there. At an internal cut the new right-minus-left slope
gap is the nonnegative gap of f plus the **strictly positive** jump of g
at its genuine knot. Therefore boundaries remain strictly ordered even
when the cut splits one f piece or coincides with an old f knot. No
coalescence or suffix hinge loop is needed. The derivative sum integrated
from the chosen base proves equality on the whole common domain.

### Work and allocation proof, including joins

For a recursive subproblem let n_j be its large-fragment count and m_j its
small array range count. Splits/searches cost `O(log(2+n_j))`. The two
unions plus a pivot have at most `n_j+m_j` output leaves; addition's two
outputs have at most `n_j+m_j-1`. Each of the at most two joins at that
subproblem costs `O(log(2+n_j+m_j))` by AVL height. This conservative bound
includes all spine descents, all rotations, tag pushes, cost copies,
provenance wrappers/annotations, and discarded temporary join roots.
It is valid even when output heights differ greatly. The recursive calls
are charged separately; do not multiply every recursion level by log n.

At recursion level l there are at most `r=2^l` subproblems. Their small
array ranges are disjoint, so `sum m_j<=m`. For convolution, larger slope
partitions are disjoint and no leaf is cut: `sum n_j<=n`. For addition,
coordinate intervals are disjoint and partition the original common
interval. Each of their at most r-1 cut boundaries can duplicate only one
original large piece. Hence `sum n_j<=n+r-1`. This remains true when many
cuts fall in the same original piece. Persistence copies internal nodes,
not additional semantic leaves in these counts.

Pad absent subproblems by zeros. Concavity of `log(2+x)` gives, in either
case, a level bound

```
O(r * log(2+(n+m+r)/r)),              r=2^l.
```

The depth is at most `ceil(log_2 m)` plus one constant leaf level: every
nonterminal array split halves its count (up to rounding). Put
`K=ceil(log_2 m)` so `m<=2^K<2m` for m>1; for m=1 take K=0. With
`k=K-l`, each level's bound is at most a constant times

```
m*2^(-k) * [log(C*(1+n/m)) + k*log 2 + C].
```

Summing `sum 2^(-k)<=2` and `sum k*2^(-k)<=2` proves `O(B(m,n))`.
Traversal, cumulative arrays, one tag per addition leaf and early balanced
builds cost O(m) extra and fit the same bound. No repeated larger-side
scan, full larger rebuild or ordinary m separate logarithmic insertion
bound is being renamed as a bulk bound.

Allocation is charged to **constructors executed**, not to reachable nodes
or final piece counts. FM1 charges a constant number of cost and tag nodes
per visited primitive step. FB2 charges a constant number of additional
annotations at that step. Therefore the same proof counts all allocations,
including nodes abandoned during split/join rebalancing and query exposure.
Arrays contain O(m) records, recursion uses index ranges, and no per-level
copy of a larger range is allocated. Temporary arrays from successive
merges are included in the sum in FB3 even if never reclaimed.

## FB2. A separate immutable allocation overlay

A convolution's current children are called f and g, regardless of which
is enumerated. The overlay refers only to these **two current children**.
Old descendant provenance is neither recolored nor traversed. Store:

```
Pure(T,color):      cost-root T, color in {f,g}, total f-capacity
MixedLeaf(T,df):    one cost leaf of length df+dg, df>0,dg>0
Mixed(T,A,B):       cost-root Branch(A.T,B.T), overlay children A,B,
                   f-capacity A.df+B.df
```

A pure root's f-capacity is D(T) for color f and zero for color g. In all
cases g-capacity is D(T) minus f-capacity; storing both is optional. Empty
cost tree has an empty overlay. Mixed leaves allocate the f portion first,
then g, at their one tied slope. That tie convention is independent of
which side was enumerated. A leaf with only one positive portion is pure.
Each record has constant many scalar/pointer fields.

Implement the FB1 union on **paired cost/overlay roots**. Enumerating the
small input gives its current color for every array entry. Initially wrap
the entire larger current root in one Pure record. At an equal pivot,
combine one capacity from each current child, producing MixedLeaf with
these exact df,dg. With no equality use a pure small-color leaf. An
empty-large range is built from small-color leaves. Returning an
empty-small range returns the whole paired larger subtree.

Paired structural primitives are explicit adaptations of FM1:

- `PairChildren(Pure(T,c))`: expose T using the usual cost tag rule, then
  return two Pure wrappers with color c around those child cost roots.
  This is O(1), including lazy cost copies and two wrappers; it never
  descends recursively just to set a color. A Mixed internal record
  returns its saved paired children directly, in O(1). Its own cost root
  was built untagged. A mixed leaf has no structural children.
- `PairBranch(A,B)`: construct the usual untagged cost Branch and one
  Mixed annotation with f-capacity `A.df+B.df`. All same-color branches
  may still be Mixed; no scan or canonicalization by colors is needed.
- `PairJoin` descends the taller inner spine exactly as FM1 Join. Before
  inspecting a pure root's children use PairChildren. On return perform
  the same rotations using PairBranch. For example a left-heavy
  single rotation sends `(Branch(X,Y),B)` to
  `Branch(X,Branch(Y,B))`; a double rotation with `Y=Branch(U,V)` gives
  `Branch(Branch(X,U),Branch(V,B))`. Use the reflected two cases when
  right-heavy. No record is mutated. These are the four cases in
  `pair_balance` in the checker.
- `PairSplit` uses the ordinary cumulative-length descent and PairJoin
  on return. Its only calls are at full slope-leaf boundaries; endpoint
  cases return `(empty,T)` or `(T,empty)`. The nonendpoint leaf case is
  impossible and is asserted in the checker. Tag exposures, fragments,
  height and split telescoping are the FM1 proofs with a constant number
  of annotation constructors per step. A mixed equal leaf is never cut
  by this construction.

The overlay and cost topology align wherever an overlay is Mixed; a Pure
record can hide an arbitrarily large cost subtree. Pure exposure creates
views lazily in constant time, so rotations cannot force linear recoloring.
An initial or intermediate Pure view is only a view of its represented
current-child fragment, not a certificate that the other input has no
slopes in its numerical slope range. That stronger statement is used only
for subtrees of the **completed** union: the recursive partitioning has
then inserted every intervening other-child slope and combined every tie.
Returning an unchanged Pure subtree occurs only with an empty small range;
otherwise any insertion that enters it exposes and rebuilds the affected
path. Thus no omitted capacity is hidden in a final Pure subtree.
There is no extra H-entry provenance vector or per-leaf descendant list.
Identical cost-root pointers from f and g still denote two capacities;
no pointer-equality shortcut is allowed. The explicit equal-leaf branch
adds both, even if their underlying pointers are identical.

### Colored prefix query

For `0<=Delta<=D(root)` find the amount assigned to current f:

```
F=0; T=root; x=Delta
while T nonempty and x>0:
    if x==D(T): F+=T.df; stop
    if T is Pure(_,f): F+=x; stop
    if T is Pure(_,g): stop
    if T is MixedLeaf(_,df): F+=min(x,df); stop
    let A,B be T's saved overlay children
    if x<=D(A): T=A
    else: F+=A.df; x-=D(A); T=B
return (Delta_f,Delta_g)=(F,Delta-F)
```

Return child coordinates `a_f+Delta_f,a_g+Delta_g` for total
`t=a_f+a_g+Delta`. The query follows one balanced cost-tree path, possibly
stopping at a Pure view earlier, and costs `O(log(2+p_output))`. It is
read-only and needs no new persistent nodes. All additions of skipped
capacities and endpoint/singleton branches are included.

Correctness is an induction on the overlay. Each record describes the
sorted marginal capacities in its cost subtree. Pure records assign all
these capacities to one current child; internal concatenation places
strictly lower costs first; a mixed leaf orders f before g at its equal
cost. The query consumes exactly the cheapest Delta capacity with this
fixed tie convention. Canonical child slopes strictly increase, so this
consumption respects the segment order in each child. It lies in both
child domains and realizes the sorted-union cost for **every real Delta
in the interval**, not only at knots. FM0's exchange proof establishes
that cost as the infimal convolution, hence the returned split attains it.

At least one child coordinate is an old input knot or endpoint. If the
threshold is in a mixed leaf, the unfilled g portion leaves g at its
pre-leaf knot while f is partial; after f fills, f is at its post-leaf
knot while g is partial. At the switch both are knots. If the query stops
in a partial Pure subtree, the other child has no capacity anywhere in
that subtree's contiguous slope interval. All its lower-cost capacities
have been consumed and all higher ones remain; it is at an old knot or
endpoint. Fully consumed subtrees and exact boundaries also give knots.
This is a semantic assertion about the current canonical children, not
about possibly noncanonical partition coordinates in a different version.
It supplies the affine bit recurrence used in FB5. Proportional tie
splitting would not supply this particular argument and is not used.

### Persistence between operations

Retain `(f,g,overlay_root)` at each convolution expression node. Its
returned cost root may subsequently be clipped, tagged, added or prefixed
by **generic cost operations without colors**. Those operations construct
new nodes and never touch the retained overlay root or its old cost roots.
When another convolution uses such a transformed function, it wraps the
new current cost tree anew in one Pure record. An old convolution overlay
is used only when downward traversal reaches that old expression node.
Therefore no propagation of old colors through generic operations is
needed. All retained roots and expression records cost O(H) references;
their underlying nodes were already charged when allocated. The checker
keeps and re-queries old overlays after intervening clipping, prefixes,
negative maps and newer convolutions.

## FB3. Entropy accounting with actual piece counts

Use the FM2 expression tree: every original variable starts with one
immutable atom; each nonconstant row starts its convolution with a
zero-cost singleton of weight one. Binary merges add disjoint descendant
weights; unary operations keep the weight. There are O(H) expression nodes
and atoms. Each completed accumulator has `p<=w`: affine variable leaves
have at most one piece, convolution sums counts, nondegenerate addition
has the union bound, singleton results have zero, clips/maps do not
increase counts, and a row's one possible prefix-flat piece uses its
reserved row atom. Before that row prefix, the singleton atom has weight
but no piece. There is no claim for arbitrarily many uncharged prefix
births on one row. Forest incidence prevents logical duplication of a
subtree atom even though physical cost nodes are shared across versions.

Extend symmetrically to nonnegative arguments

```
F(p,q) = min(p,q)*log(1+max(p,q)/min(p,q)), if p,q>0;
F(p,0)=F(0,q)=0.
```

F is nondecreasing in each coordinate. For 0<p<=q, its derivatives are
`dF/dq=p/(p+q)>0` and
`dF/dp=log(1+q/p)-q/(p+q)>0`. To check the latter, the function
`log(1+t)-t/(1+t)` vanishes at t=0 and has derivative `t/(1+t)^2>0`.
The symmetric branch has the same property. The branches agree at p=q;
continuity and the zero boundary (limit p log(1+q/p)=0) complete the
monotonicity proof. This is coordinate monotonicity, not a weight-doubling
argument after choosing by actual counts.

For positive counts with m=min(p,q), n=max(p,q), `m<=F(p,q)/log 2`.
Thus FB1 costs `O(F(p,q))`. Let operand weights be a,b. Even if actual
piece order is opposite weight order, monotonicity gives
`F(p,q)<=F(a,b)`. Set `Phi(w)=w*log w`, `Phi(0)=0`. For positive a,b,

```
Phi(a+b)-Phi(a)-Phi(b)
  = a*log(1+b/a) + b*log(1+a/b)
  >= F(a,b).
```

The inequality keeps the term corresponding to the smaller weight.
For zero weights define the same inequality by continuity, though actual
binary operands have positive weights. Telescoping over the expression
forest, with all atom weights one, bounds total bulk work and allocations
by `O(sum_components W_c log W_c)<=O(W log max(1,W))`, where W is the
total atom count. Unary operations keep Phi unchanged. This counts all
small-side arrays, builds, join/split histories and annotations from FB1.
When one actual count is zero, convolution uses a constant-time Pure
wrapper/translation and no enumeration; addition is a singleton or
infeasible domain branch after clipping. Their domain/base overhead is
charged separately.

There are O(H) clips, maps, prefixes, base/domain evaluations and constant
merge records, each costing at most `O(log(2+H))`. This also covers the
two initial addition clips per merge, regardless of lost pieces. Together
the upward pass costs `O(H log(2+H))` arithmetic and total allocated
cost/overlay nodes and array records. If W=0 then n=0 and there are no
nonconstant rows: read/check the constant rows and return the empty vector
or infeasibility. If W=1, the entropy contribution is zero; the O(H)
overhead bound still includes the isolated variable and output. No log 0
or division by zero is used.

## FB4. Complete minimum and attaining primal

Root each nontrivial component at a variable; orient it with an explicit
graph stack. At variable i start `c_i*t` on `[l_i,u_i]` and add each child
row message with FB1, intersecting domains. At a row, start the row's
zero-cost singleton `{0}`. For each child j transform its message to
`g_j(z)=f_j(z/b_rj)` (signed nonzero b), then binary-convolve using FB1/FB2.
Let the resulting function be C on `[A,B]`. The parent variable is i, with
demand `z=h_r-b_ri*t`. Evaluate the finite interval `[zlo,zhi]` induced
by its original bounds. For equality clip C to this interval. For
inequality return infeasible if zhi<A; otherwise retain its negative-slope
prefix, append zero slope up to `max(s0,zhi)` when necessary, clip to
`[max(A,zlo),zhi]`, and map the argument `z=h_r-b_ri*t`. An empty-child row
uses C=0 on `{0}`: equality forces zero demand, inequality nonnegative
demand. There is at most one flat birth per row. An empty intermediate
domain propagates infeasibility.

Inductively a variable message is the exact minimum over its descendant
rows/variables conditioned on its value. Different child row subtrees
share only that variable, or the incidence graph would have a cycle.
Their conditional costs add, and its own affine cost is counted once.
At a row the child subtrees are disjoint and their only remaining coupling
is this scalar row. Signed contribution transforms, convolution and the
prefix formula compute precisely its equality or inequality conditional
minimum. Compact domains ensure attainment. Parent clipping removes no
feasible assignment. Hence independent root minima sum to the exact global
minimum after adding c0. Root first minimizers are found by a slope search
at zero, including singleton and flat roots.

Reconstruct through retained expression records using an **explicit stack**
of `(expression,assigned_coordinate)` frames. Rules are: addition transmits
the coordinate to both operands; clipping transmits it unchanged; a map
`f(q*t+r)` transmits `q*t+r`; a prefix transmits `min(z,s0)` to the old
convolution; a convolution uses FB2's colored prefix to obtain its two
child coordinates. Record a coordinate at its original variable-cost
leaf, which occurs exactly once. A row singleton checks resource zero.
There are O(H) frames total, with at most O(H) simultaneously pending.
No language recursion limit is a mathematical or practical API premise.
AVL/bulk recursion depth is logarithmic and may also be made iterative.

Every rule attains its parent's value. Undoing each signed contribution
map returns child variable coordinates in their old domains. Equality
rows consume exactly their demand; inequalities consume at most their
demand. Thus the returned full vector satisfies every original interval
and row, including raw zero entries and any duplicates after their exact
aggregation, and attains the root objective sum. Check original rows and
the objective in an additional O(H) arithmetic pass if a checked output is
required, as the prototype does for its dictionary input.

Each of O(H) convolution traceback queries takes `O(log(2+H))`; other
frames take constant arithmetic. Root searches/evaluations cost logarithmic
per component. With FB3, graph/raw-input work, c0 and full n-coordinate
output, this proves the **candidate** `O(H log(2+H))` complete arithmetic
and total allocated-node bound. Persistent costs, annotations, lazy copies,
rotations, query copies, arrays, stacks, old roots, and even unreclaimed
unreachable transient nodes are included. A node/record has constant many
rational, index and pointer fields. Metadata indices use O(log(2+H)) bits.
Storage in rationals/records has this bound; bytes require FB5.

One dense affine objective cutoff U is handled by comparison with the
attained minimum. Feasible iff the side system is feasible and `min<=U`;
then the same vector is a witness. Do not insert that cutoff as a graph
factor. This is FC3's existing reduction, not a new dense-constraint
algorithm. Multiple independent dense cutoffs are outside this result.

At a fixed original projection in the OBBT lift application, producing
these rational rows/bounds/objective is separate work. If source data have
D explicitly listed terms, direct affine/bilinear bound evaluation costs
O(D) arithmetic plus input/output work and uses the **full** source
encoding, even if nearly all terms cancel and the resulting H is tiny.
For a more general evaluator add its actual cost and resulting encoding
length; no bound in normalized H alone is asserted for it. Original
source maps or wrapper arrays cannot be charged to normalized slice size.
The oracle repairs continuous relaxed lifts; it does not establish original
nonlinear feasibility, give a useful protected box automatically, or
justify any search-time conclusion.

## FB5. Polynomial bit complexity of this implementation

Use exact fractions reduced after each operation. Let
`N=O(H log(2+H))` bound the total primitive operations/records, including
the O(H) graph/expression work. The following deliberately loose bounds
suffice, with universal constants for the stated operations:

```
B = O(H^2 * (L+log(2+H)+1)),
Q = O((N+H+1)^2 * B).
```

All rational operands, single-operation intermediates before reduction,
lazy tags, annotations and output coordinates have O(Q) bits. This is a
polynomial bound, not a claim of near-linear bit arithmetic.

First bound canonical messages geometrically as in FM5/FC2. Any partial
variable accumulator is the lower boundary of a two-dimensional image
of an original bounded subtree polytope, with distinguished variable and
subtree cost as coordinates. A partial row convolution uses the product
of its disjoint child polytopes and the scalar resource/cost map. Completed
row messages include their original parent variable bound and affine row.
All involve at most H original coordinates and input coefficients. Every
vertex of a compact polytope's linear image is the image of a source
vertex: expose the image vertex, take its optimizing preimage face, and
choose a vertex in that face. At a source vertex, even in a lower-dimensional
polytope, there are ambient-dimension many independent active equations.
Clear all **raw** input denominators by their product (O(L) bits); any
row duplicate summation then has integer coefficients with
O(L+log(2+H)) bits. Determinant expansion and Cramer's rule give polynomial
coordinate sizes. Resource/cost maps, differences and slope quotients fit
B above. Prefix first minima are endpoints of optimal faces; flat-extension
endpoints come from the finite parent demand interval. The two initial
addition clips evaluate input pieces at other canonical domain endpoints,
which also fit B. Canonical completed messages retain no gratuitous
collinear knots.

The new intermediate operations require additional arguments:

1. A convolution's current leaves are input leaves or one tied pair.
   Lengths/integrals therefore use at most H polynomial-bit input pieces.
   Split positions in its union are capacity prefixes at input slopes.
   No mixed leaf is cut. Every new color total at a subtree is the sum
   of that child's capacities in a contiguous slope interval. In a single
   canonical input this equals the difference of two input knot positions
   (or zero); across both children their total is a sum of two such
   differences. Intermediate PairJoin roots also span contiguous ranges;
   they do not combine scattered copies or duplicated provenance. Pure
   totals are lengths of subtrees in that same current canonical input.
   Thus normalized color metadata have polynomial bits independently of
   the number of old overlays. Computing totals by child addition needs
   only one bounded rational operation per constructor.
2. Addition's unfinished fragments have boundaries in the union of clipped
   input knots. Their lengths are differences of these coordinates; a
   leaf's slope is either its old f slope or that slope plus one g piece
   slope, according to whether its leaf-interval tag has been applied.
   Joins are made only after both child intervals are processed. Subtree
   integrals sum at most O(H) such piece integrals. These normalized raw
   quantities have O(HB) bits, including discarded split fragments.
   Cumulative small arrays are sums of consecutive canonical capacities,
   hence input knot differences. Exact knot positions are not obtained by
   repeated midpoint bisection in rational coordinate space.
3. Pending tag coefficients can be much larger than the semantic final
   slopes; they need their own bound. A primitive multiplicative factor
   is an input row coefficient or its reciprocal. A primitive additive
   shift here is a clipped canonical small-side piece slope with O(B)
   bits. Flatten tag histories **only for this proof**. Along a segment
   lineage there are at most N primitive updates. Child pending history
   precedes exposed parent pending history and they do not overlap:
   exposure clears the new parent, and persistence never reapplies an
   old version's update to its own descendant. Splitting branches a
   history; explicit leaf coalescence resets it. No primitive squares a
   current tag. Multipliers are products of at most N input-size factors;
   offsets are sums of at most N bounded shifts multiplied by such
   products. A coarse bound is `O(NB+N^2*(L+log(2+H)))`. Applying one such
   tag to bounded semantic metadata, or computing one composition before
   reduction, still fits Q. Pure exposure applies exactly the same cost
   rule; colors introduce no multiplicative histories. Generic cost
   transformations on later versions cannot feed tags backwards into
   saved overlays.

During a colored-prefix query, skipped color totals and lengths are bounded
as above. The remaining threshold is the assigned Delta minus the lengths
of already consumed subtrees; partial f increments are sums of whole
capacities and at most one residual/minimum. This produces no arbitrary
arithmetic circuit. More sharply, FB2 proves one child coordinate at each
convolution is a canonical old knot/endpoint with O(B) bits; the other is
its assigned total minus that coordinate. Addition/clipping transmit a
coordinate, prefix either transmits it or resets to a canonical minimum,
and a row map multiplies by one input coefficient or reciprocal and adds
an input RHS. Starting at a canonical root minimizer, a path of O(H)
frames therefore expands to O(H) affine terms, each with O(H) input-size
multipliers and bounded offsets. `O(H^2*(B+L+log(2+H)))` bits is safe and
fits Q. Component objective sums and c0 also fit Q.

Schoolbook integer operations and gcd reduction can conservatively be
charged `O(Q^3)` per rational operation/comparison. Thus total bit work
`O(N*Q^3)` and stored numerical bits `O(N*Q)`, plus graph indices and the
full input encoding, are polynomial. A cutoff with L_U bits adds its input
reading and comparison cost with operands of size O(Q+L_U). For a wrapper,
use its full source encoding and include evaluation costs before applying
this bound to evaluated oracle input. It would be invalid to infer this
polynomial statement in the initial OBBT encoding for an unbounded sequence
of later coefficient/endpoint encodings without bounding their growth.

## FB6. Use, comparisons and limits

For M independent oracle calls with H a uniform raw-size bound, sum FB4
to get `O(M H log(2+H))` arithmetic, including a fresh primal on each
feasible call. No dynamic reuse between calls is proved. Sum per-call
FB5 bounds using that call's evaluated full encoding and cutoff length.
Keeping only one history at a time bounds working nodes by one call;
retaining all histories costs their sum, and retaining all returned vectors
costs an extra O(Mn) rationals. Applying this to any separately correct
finite-reservoir discovery with a known call bound substitutes the new
per-call cost only; it proves no new call bound or OBBT convergence theorem.

The closest reviewed local oracle is FM0--FM6: same model, output and
polynomial-bit contract with `O(H log^2(2+H))` rational arithmetic and
allocated nodes, including traceback. FC0--FC5 already supplies exact
explicit PL elimination, dense-cutoff removal and all-cutoff discovery;
FC1's complete bound is `O(H^2 log(2+H))` arithmetic and O(H^2) stored
rationals. FB changes the implementation bound, not their mathematical
conditional-value or cutoff principles. The old FC equality chain gives
quadratic total explicit message pieces; it remains an example against
materializing every list, not a lower bound against sharing or a new FB
counterexample. `paper-adaptive-obbt`, October 3 and September 22 already
supply the protection, cutoff, screening, iteration and discovery-cost
context. See LOCAL-AUDIT.md for exact local locators.

The checker includes an actual-count/weight inversion: a 96-piece function
of hypothetical weight 1000 is clipped to one piece and added to a two-piece
function of weight 2 on the same short domain. The algorithm enumerates
the one-piece side. This would invalidate FM's old *doubling* proof if
used unchanged; FB3 uses monotonicity and entropy instead. Equal zero slopes
of capacities 2 and 9 give one output piece, with first-child increment
`min(Delta,2)` for every total. Identical root pointers must still yield
twice the capacity. These examples and their interpretations are **2 / 2**.
Finite allocations in VERIFICATION.md illustrate executed constructors;
they are neither asymptotic evidence nor byte-memory or runtime ratios.

Material limitations: continuous bounded intervals, scalar affine factors,
a forest after removing just the one objective cutoff, and exact rational
operations are essential premises. General cyclic side rows, integer lift
domains, nonconvex costs, multivariate separators and independent multiple
cutoffs are outside scope. Arbitrary repeated prefix operations require
additional atom budget. Persistent-tree constants, gcd costs and operand
sizes can overwhelm arithmetic savings. No matching lower bound, strongest
baseline comparison, net solver-time saving, search-tree reduction or
publication novelty is established. The separate forest-network-reduction package now has its own completed
full pair, with a sparse series-parallel flow baseline but no improved
applicable engine runtime. No FNR claim is a premise of this proof. A matching retained primary
source for the tree-TV bounds was not located; priority remains unresolved.

## Review handoff

All FB0--FB6 and every supporting statement have **2 / 2** full reviews.
The author checker remains separate evidence. The completed reviewers received
this entire directory, original brief, frozen FM dependencies and full
reviews. They should separately challenge (i) the per-level disjointness
and all join/temporary-allocation charges, (ii) simultaneous cost/overlay
balance under lazy exposure, (iii) knot/endpoint allocation at every interior
tie and partial Pure view, (iv) actual-count/weight-order reversal and
zero-weight conventions, (v) full forest input/output and prefixes, and
(vi) all intermediate/tag/coordinate bit arguments. Record corrections by
ID and arrange fresh reviews after substantive revisions. No part of this
candidate inherits the predecessor's two approvals automatically.
