# Exact forest minima with persistent convex slope sequences

2026-10-26. **Through two full independent mathematical reviews, with
scoped corrections and version coverage in `../../reviews/ACCEPTED.md`.**
All FM0--FM6 and supporting claims have the required pair. Publication
priority and practical benefit remain unestablished. Author work used no
children; the parent arranged the independent reviews. No external research,
downloads, installation, solver integration or project-wide verification
was used. `PROPOSAL.md` is preserved.

The useful candidate is an exact minimum **and an attaining continuous
primal vector** for arbitrary-sign affine factor forests, using
`O(H log²(2+H))` rational arithmetic operations and allocated persistent
nodes. The dense affine cutoff is decided by this attained objective
minimum. Finite rational input gives polynomial bit time; the near-linear
bound is an arithmetic bound, not a bit-operation or wall-time bound.

The main repair to the proposed proof is to charge scans to immutable
**subtree weights directly**. Tracking the identity of each surviving
piece through addition, splitting, and coalescence is unnecessary. The
other important details are canonical equal-slope coalescence, bounded
prefix extensions, and traceback by searches in two old knot sequences.

## Claims and status

- **FM0:** scalar convex PL operations, exact domains, and piece bounds.
  Classical operations, with a self-contained proof for this model; 2 / 2, within the declared scope.
- **FM1:** simultaneous persistent sequence primitives in logarithmic
  time and allocated nodes, including negative argument changes; 2 / 2, within the declared scope.
- **FM2:** immutable-weight accounting for all merges and all persistent
  allocations; candidate composition, 2 / 2, within the declared scope.
- **FM3:** exact binary convolution traceback in logarithmic-squared
  work and allocations, including ties and endpoints; 2 / 2, within the declared scope.
- **FM4:** complete forest minimum, primal lift, and dense-cutoff oracle
  with the arithmetic/storage bounds stated above; 2 / 2, within the declared scope.
- **FM5:** polynomial rational bit bounds for the specified normalized
  implementation, with a conservative concrete bound below; 2 / 2, within the declared scope.
- **FM6:** repeated-oracle cost consequence and scope limits; 2 / 2, within the declared scope.

All supporting lemmas, examples and costs are inside the same scoped
paired review. Finite checks are not independent reviews and establish no
runtime advantage. Substantive changes require fresh reviews of affected IDs.

## Local antecedents and the novelty boundary

All paths here are repository-relative; no linked outside document was
retrieved. A more detailed bounded audit is in `LOCAL-AUDIT.md`.

The concurrent `directions/forest-cutoff/RESULTS.md` FC0--FC5 already gives
the exact model, scalar operations, explicit-message minimization and
traceback, and dense-cutoff reduction. FC1's bound is
`O(H² log(2+H))` arithmetic and `O(H²)` rationals. FC5's equality chain
has quadratic total explicit-message size. Those are antecedents, not
new examples or a lower bound against sharing. This note supplies a
candidate implementation theorem for their oracle; it does not take
credit for FC3--FC4's reservoir/cutoff results.

`paper-decomposition-aware/sections/recourse-convex.tex`, `def:cv-model`
and `thm:cv`, and `research-20261026-decomposition/audit/prior-results.md`,
§§2 and 7, already discuss exact convex conditional recourse and the cost
of finding finite message representations. The relative-message direction
controls oscillation of error under different promises; it does not
provide the absolute, attaining oracle required here. The structural-oracle
literature note already credits bucket elimination, tree messages, and
caching. None of these principles is a contribution of this note.

The retained Gardiner--Lucet 2010 full text, Introduction and §§3--4,
explicitly treats full-graph computational convex analysis, addition,
scaling, conjugacy, and linear-time univariate operations. Its Proposition
4.3 concerns the convex envelope of one explicit PLQ list, not a bound on
all persistent messages in this factor-forest model. Its §6 discussion of
nonconvex inf-convolution is not an obstruction to convex sorted slopes.
The retained Moallemi--Van Roy artifact under `moallemi2010-...` is dated
**28 May 2007**. Its §§2--4 concern convergence of smooth convex min-sum
under diagonal-dominance conditions; §5 discusses quadratic and PL
approximations to continuous messages. It does not supply the exact
bounded-domain persistent construction below. Its convergence hypotheses
are not needed for a finite elimination pass on a forest.

Faltings 1994, §3, Theorem 3.2, already supplies upward/downward continuous
consistency on binary constraint trees. Its concluding discussion explicitly
distinguishes general higher-arity constraints. Here each arbitrary-arity
factor is one scalar affine resource constraint, permitting convolution.

The decomposition manuscript also cites *Total Variation on a Tree*
(Kolmogorov--Pock--Rolinek, 2016) and later tree-TV algorithms. The local
bibliographic record and manuscript discussion are relevant antecedents,
but a matching primary full text was not located in the bounded searches
recorded in the audit. This leaves a material novelty question. Balanced
trees, lazy updates, persistence, small-to-large merging, slope merging,
and convex one-dimensional minimization are classical. The claim here is
only a proved-in-this-draft candidate composition and its useful exact
oracle contract. Repository-local absence does not establish priority.

Existing adaptive-OBBT protection, fixed-box certificates, cutoff thresholds,
and monotonicity in `paper-adaptive-obbt`,
`research-20261003-adaptive-obbt`, and `research-20260922/iterated-obbt`
remain antecedents. This note improves a proposed oracle cost under a
structural promise. It does not supply a new OBBT limit theorem.

## 1. Input and output contract

There are continuous variables `y_i in [l_i,u_i]`, with finite rational
endpoints, affine objective `c0 + sum_i c_i y_i`, and explicitly listed rows

```
sum_i b_ri y_i <= h_r       or       sum_i b_ri y_i = h_r.
```

Coefficients have arbitrary signs. Read and remove zero coefficients.
A constant equality requires `h_r=0`, and a constant inequality requires
`h_r>=0`. An empty variable interval or a false constant row means
infeasibility. A singleton interval is allowed. The bipartite incidence
graph of the remaining rows and variables must be a forest. An equality
is one factor; replacing it by two multi-variable inequality factors
usually violates this graph premise. Cyclic inputs are outside the
theorem and can be rejected in linear graph work.

Let `H=1+n+m+E`, where E counts the listed entries before zero removal,
and let L be the total binary length of all normalized rational input.
Count an arithmetic operation or exact comparison on rationals as unit
cost for FM0--FM4. FM5 accounts for their bit lengths separately. Empty
graphs, isolated variables, multiple components, zero costs, and constant
objectives are included. The output is infeasible, or the exact attained
minimum and all n coordinates of an attaining vector.

At a fixed original projection x in the FC model, interval and RHS
evaluation can precede this oracle. Its cost is additional linear
arithmetic in the explicitly listed evaluation data, and its resulting
encoding length is used for L here. The oracle does not assert that x is
nonlinearly feasible. It repairs continuous relaxation lifts only.

## 2. FM0: exact scalar algebra

A nonempty message is a continuous convex PL function on a compact
interval `[a,b]`, extended by `+infinity` outside it. Store

```
(a, v=f(a), (d_1,s_1),...,(d_p,s_p)),
d_j>0,  s_1<...<s_p,  b=a+sum_j d_j.
```

Adjacent equal slopes are coalesced. A singleton has p=0 and its one
value; infeasibility is a separate flag, never an empty sequence with
an invented value. Thus p counts positive-length pieces throughout
this note, unlike FC0's singleton-count convention.

**Addition.** Intersect the domains first. On an empty intersection return
infeasible. On a singleton evaluate and add the two values. Otherwise clip
both operands to `[a,b]`. Their interior knots have a union of size at most
`(p(f)-1)+(p(g)-1)`, so `p(f+g)<=p(f)+p(g)-1`. For an implementation that
does not scan f, write

```
g(x)=g(a)+s_1(x-a)+sum_{j=1}^{p(g)-1}(s_(j+1)-s_j)(x-t_j)_+.
```

Shift all f slopes by `s_1`; at each g interior knot `t_j`, split the
sequence by horizontal position and increase every suffix slope by the
positive jump. Update the base value by `g(a)`. Integration of these
slopes gives exactly f+g. A new knot splits at most one large-side piece;
an existing knot only increases its already positive slope gap. Thus the
intermediate sequences remain strictly slope ordered. No scan of the
large operand occurs.

**Convolution.** For `f` and `g` define
`(f infconv g)(t)=min_s f(s)+g(t-s)`. Its domain is
`[a_f+a_g,b_f+b_g]`, with starting value `v_f+v_g`. Its slope sequence is
the sorted union of the two slope lists, keeping lengths and adding
lengths when slopes tie. Consequently `p(output)<=p(f)+p(g)`.

Proof: Start both coordinates at their lower endpoints. Each segment is
an increment of bounded capacity and constant marginal cost. Ignoring
precedence within a child, a cheapest-first allocation is optimal: if a
more expensive used segment and a cheaper unfilled segment exist, exchange
their increments until one ceases to exist. Repeating gives the sorted
allocation. Within either child, nondecreasing costs mean that the sorted
allocation can respect its segment order; ties can be ordered consistently.
It is therefore feasible for the original functions and optimal for a
relaxation of them, proving equality. Every total increment between zero
and the sum of capacities is covered. This proves attainment, convexity,
and the claimed list. Negative and zero costs obey the same exchange
argument. A singleton contributes only its start and value, and two
singletons give a singleton. No children means the function zero on `{0}`.

**Argument change.** For nonzero q and rational r, `F(t)=f(qt+r)` has
inverse-image domain with endpoints `(a-r)/q,(b-r)/q`, sorted. Its lengths
are divided by `abs(q)`, slopes multiplied by q, and order reversed when
q<0. Its starting value is v when q>0 and `v+sum d_j s_j` when q<0.
This follows by substituting in each affine piece and checking the
orientation of the interval. Singletons use the same inverse map and
unchanged value. In particular `z=b_i y_i` replaces a child f by
`g_i(z)=f(z/b_i)` for either coefficient sign.

**Prefix minimum and finite restriction.** Let f have domain `[A,B]` and
let `s0` be its first minimizer. Its negative-slope segments occupy exactly
`[A,s0]`. For `z>=A`,

```
min_{s<=z} f(s) = f(min(z,s0));
```

for z<A it is infeasible. Indeed f strictly decreases before s0, then
never drops below f(s0). A flat minimum starts at s0; if all slopes are
negative take s0=B, and if none are negative take s0=A. For a singleton
s0=A=B.

At a parent variable t with original finite bounds, the row demand
`z=h-b_parent*t` ranges over a finite interval `[zlo,zhi]`. If zhi<A
return infeasible. Retain the negative-slope prefix, append one flat
segment up to `max(s0,zhi)` if that endpoint exceeds s0, and clip to
`[max(A,zlo),zhi]`. This is exactly the required prefix minimum on the
relevant demand domain. It uses at most `p(f)+1` pieces; there is no
unbounded-length segment. For equality just clip f to `[zlo,zhi]`.
Finally apply the argument map `z=h-b_parent*t`.

An equality with no children forces demand zero and yields a singleton
parent domain if feasible. An inequality with no children requires demand
nonnegative and gives constant zero cost on its feasible parent subinterval.
These statements also follow from the singleton convolution `{0}` above.

## 3. FM1: persistent sequence primitives

Use a deterministic leaf-oriented AVL sequence tree. A leaf stores one
segment. An internal node has two children; their heights differ by at
most one. Each node stores height, leaf count, total length D, total
integral I, and first/last slope. Tree keys are implicit cumulative
lengths. Strictly increasing slopes make the same in-order sequence
searchable by slope as well. No second, conflicting key order is needed.

The minimum leaf count of height h satisfies the Fibonacci recurrence,
so height is `O(log(2+p))`. A structural node constructor recomputes
metadata from its two children in constant arithmetic and storage.

### Lazy transformations and old versions

A pending tag consists of `(kappa,alpha,beta,rev)` with kappa>0,
alpha nonzero. It maps each length to kappa*d and each slope to
alpha*s+beta, and optionally reverses the sequence. In permitted uses,
rev is true exactly when alpha<0. The aggregate updates are

```
D_new = kappa*D,
I_new = kappa*alpha*I + kappa*beta*D,
```

where the D on the right is old. First/last slopes are transformed and
exchanged if reversed. Count and height do not change. Reversal commutes
with a uniform leaf transformation. Applying tag 1 and then tag 2 gives

```
kappa = kappa_2*kappa_1,
alpha = alpha_2*alpha_1,
beta  = alpha_2*beta_1+beta_2,
rev   = rev_1 xor rev_2.
```

This is verified by direct substitution on every leaf; summing the leaf
formulas proves the metadata updates. Exposing a tagged internal node
applies its tag to both children, swaps their order if reversed, and
clears the exposed parent tag before rebuilding. This takes constant
new nodes, regardless of subtree size. For a leaf apply the transform
directly. Every modification copies nodes and never mutates a node
reachable from an old root. Induction on the operations proves that old
roots retain their sequence and metadata. Read-only descent may either
carry tags in a context or expose copies; the latter still meets the
allocation bounds below.

### Join and split, with their cost

`join(A,B)` concatenates two sequences. If either is empty return the
other. If their heights differ by at most one, make a parent. Otherwise
descend along the taller tree's inner spine until the heights agree to
within one, join there, and rebalance on return by a single or double AVL
rotation. Expose a node's tag before inspecting or rotating its children.
The local rebalance has height discrepancy at most two; inspection of the
two possible taller-child orientations gives the usual one-rotation or
two-rotation correction. Each correction preserves in-order leaves and
returns a tree of height equal to the greater input height or one more.
There is one level of descent per decrease of the height difference.
Thus join takes `O(1+abs(height(A)-height(B)))` work and copied nodes.

Split by length x descends using left-child lengths. At x=0 or total
length return an empty side without traversal. A split strictly inside
a leaf makes two positive-length leaves with its same slope. On return,
join the appropriate fragment with the untouched sibling. All returned
trees are balanced and have the prescribed sequence and lengths.
Each fragment's height is at most the input height: a split leaf returns
leaves of height one; inductively a recursive fragment is no taller than
the old path child, and its join with the sibling has height at most
one plus the maximum old child height.

The joins in a split do **not** introduce an extra logarithm. Consider
the accumulator on either side while unwinding the search path. Its
height never decreases. At each join the untouched sibling has height
at least the height of the original path child minus one, whereas the
accumulator has height at most that path child's original height.
Therefore the accumulator can exceed the sibling's height by at most
one. The join cost is bounded by a constant plus the positive increase
in accumulator height. Telescoping over either side bounds the total
by the original tree height plus the search-path length. Endpoint leaf
splits change this bound by a constant. Hence split costs
`O(log(2+p))` time and new nodes, including rebalancing and lazy exposure.

### Derived primitives

Rank selection uses leaf counts. A cumulative-length query uses lengths;
an integral query adds I for each fully traversed left subtree and the
appropriate fraction of the last leaf. Value evaluation adds the base
value. One-sided derivative queries choose the right leaf at a knot
for a right derivative and the left leaf for a left derivative. At a
domain endpoint use only the derivative pointing into the domain.
Every such query descends one path and costs `O(log(2+p))`.

A slope lower-bound search uses first/last slopes and descends one path,
summing skipped lengths. Combining it with a position split partitions
the list before a supplied slope. To insert `(d,s)`, split there, merge
with the first leaf of the right side if that leaf has slope s, and join
the resulting at most three parts. The inputs are canonical, so at most
one existing leaf can have that slope. Each insertion costs logarithmic
work and allocations and preserves canonical form.

Clipping evaluates the value at the new left endpoint and splits at both
endpoints, retaining the middle. It does not increase the retained piece
count. A singleton retained domain has an empty sequence and the evaluated
value. Hinge addition uses one position split, a suffix tag with
alpha=kappa=1 and beta>0, and a join. FM0 proves the join is slope
compatible and strictly ordered. Full argument changes use one root tag
and the base/domain formulas in FM0. The first minimum is the end of the
strictly negative-slope prefix, found by a slope lower-bound search at zero.
Prefix restriction is a split, at most one zero-slope leaf and join, and
a clip. All these primitives cost logarithmic time and new nodes.

Traversal of p leaves costs O(1+p), using a stack and append-only output
or a generator. Do not repeatedly concatenate lists during recursive
traversal. Each internal node is visited once and exposes O(1) copies,
so traversal also allocates O(1+p) nodes in the copying version.

These proofs establish the required simultaneous operations, rather than
postulating a tree that independently supports incompatible orders.

## 4. FM2: arithmetic and persistent-node accounting

Build an expression tree of binary additions and convolutions and unary
clips, argument changes, and prefixes. Give each original variable one
atom: its initial affine cost on its own interval, with at most one piece.
Give each nonconstant row one atom: the zero-cost singleton `{0}` used
to start that row's convolution. An expression's **immutable weight** is
its number of descendant atoms. Unary operations retain the weight;
binary operations add their operands' disjoint weights. There are O(H)
atoms, expression nodes, and unary operations. The graph forest ensures
that a subtree is not used twice in the upward expression tree.

Every completed message or merge accumulator has at most its weight in
pieces. Proof by induction:
variable initialization has at most one; addition on a nonsingleton
has the FM0 union bound, and singleton output has zero; convolution
adds piece counts; clips and argument changes do not increase them.
Immediately before a row prefix, convolution has at most the sum of
the child weights in pieces, excluding the row's singleton atom. The
possible new flat piece uses this one row atom. This proves the bound
after prefixes too. Infeasibility stops that component and needs no
sequence representation.

At each binary merge choose the operand of **smaller immutable weight**
for enumeration, breaking ties arbitrarily. For addition enumerate its
clipped version; for convolution enumerate its segments. On addition the
other operand receives a full slope shift and the small operand's hinges.
On convolution insert the small operand's segments by slope, coalescing
ties. The cost is at most a constant times

```
(1 + small_operand_piece_count) * log(2+H).
```

Domain intersection, singleton branches, traversal, base values, endpoint
splits, and comparisons are included. The bound on pieces remains true
after clipping, even if clipping removes almost the entire smaller or
larger function.

Let W be the total atom count. At a merge with smaller weight w, charge
one unit to each of its w atoms. If W=0, there are no variable or nonconstant
row atoms, so checking constant rows completes the empty-variable case
without any merge. For W>0, each charged atom enters a new subtree of
weight at least 2w. Along its unique path to the expression root, its
subtree weights never decrease, so it is charged at most
`floor(log_2 W)` times. Therefore

```
sum_over_merges min(weight_left,weight_right) <= W floor(log_2 max(1,W)).
```

Since `1+p_small<=2w`, the total small-side work is
`O(H log(2+H))` segment/hinge operations and constant merge overhead.
The O(H) other operations each cost O(log(2+H)). Applying FM1 proves
`O(H log²(2+H))` arithmetic and allocated sequence nodes upward.

This charges **all** small-side scans, without asserting that an individual
piece token survives or doubles. Addition may replace a small operand's
knots by splits in large-side leaves; convolution may coalesce them; prefix
and clipping may discard them. None invalidates the atom charge. Choosing
by current pieces and then claiming immutable-weight doubling would be
an invalid proof; the algorithm must actually choose by immutable weight.

Endpoint splits and prefix leaves may create allocations without increasing
the active piece count. They are charged to their logarithmic primitive
calls, not hidden inside a linear live-piece budget. Persistent path
copies, lazy exposure, rotations, and small-side traversal copies have
already been charged separately. Retaining both pre-merge operand roots
and all unary provenance needs only O(H) additional root references and
scalar records. Counting even unreachable transient nodes as allocated
does not exceed the bound. This is a bound on total allocation and hence
on simultaneously retained nodes, not just on the current root's size.

## 5. FM3: exact traceback from old roots

For a binary convolution and an assigned total t in its domain, minimize

```
h(s)=f(s)+g(t-s),
L0=max(a_f,t-b_g) <= s <= U0=min(b_f,t-a_g).
```

If L0=U0 there is one feasible split. Otherwise, for `s in [L0,U0)`,

```
h'_+(s)=f'_+(s)-g'_-(t-s).                         (T)
```

The derivatives in (T) exist at L0 when L0<U0: then s<b_f and t-s>a_g.
Rightward motion in s moves leftward in g's argument, explaining the left
derivative in the second term. Convexity of f and g makes (T)
nondecreasing. At U0 no outward derivative is queried.

If (T) is nonnegative at L0, choose L0. Convexity implies h never decreases
after L0, so it is optimal. Otherwise form the two ordered arrays of
**interior** knots of f and of reflected interior knots `t-knot(g)` in
increasing order. They need not be materialized. Define a predicate on
either array by

```
P(s)=false     if s<=L0,
     true      if s>=U0,
     [h'_+(s)>=0] otherwise.
```

This predicate is monotone. Binary-search each array for its first true
entry and take the least of the returned entries and U0, treating a
missing entry as U0. Every interior change in (T) is in the union of the
two knot arrays. Starting from a negative derivative at L0, the first
nonnegative right derivative therefore occurs at the selected interior
entry, if it exists. Before that entry h decreases and after it h cannot
decrease, so it is a minimizer. If no such entry lies below U0, h decreases
to U0, which is optimal. This also selects the left endpoint of a flat
minimum interval. Simultaneous knots and tied slopes require no perturbation.

A rank query returns an array entry in O(log(2+H)); a derivative query has
the same cost. There are O(log(2+H)) binary-search iterations per array,
so the split uses `O(log²(2+H))` arithmetic and at most the same number
of new nodes if lazy query descent copies nodes. An empty knot array
takes constant work. A singleton operand makes L0=U0 before derivatives
are queried. The proof covers the case in which both arrays are empty.

For addition pass its assigned coordinate unchanged to both original
operands, including when their common domain is a singleton. For clipping
pass it unchanged to the pre-clip operand. For an argument map `f(qt+r)`
pass `qt+r`. For a prefix pass `min(z,s0)` to the pre-prefix function;
the construction guarantees this lies in its original compact domain.
For convolution pass s and t-s to the two stored operands. All these
rules attain their respective function value by FM0 and the split proof.
Consequently no destroyed child lists, fresh optimization, or rescanning
of a large stored convolution plan is needed.

## 6. FM4: the complete forest oracle

Root each component at a variable. At a variable i, start from `c_i*t`
on `[l_i,u_i]` and add each child-row message using FM2. At a row, transform
each child-variable function to its contribution coordinate `z_j=b_rj*y_j`,
convolve all such functions starting from the row singleton atom, and use
the equality or inequality construction of FM0 at demand
`h_r-b_ri*t`. Restrict using the parent's original finite interval. If
any child is infeasible propagate infeasibility. Minimize each final root
message, sum the minima, and add c0.

**Conditional-value proof.** Induct upward. A variable message is exactly
the optimum of its descendant variables and rows conditional on that
variable's value. Different child-row subtrees share only this variable;
another shared vertex would create an incidence cycle. Their costs add,
and the variable contributes its own cost exactly once. At a row the child
variable subtrees are disjoint. Their only remaining joint restriction
is this row's equality or inequality. Scaling converts that restriction
to a scalar sum, FM0 convolution computes its exact conditional equality
value, and FM0 prefix computes its inequality value. Compact domains
guarantee attainment. Intersecting with the parent's original interval
removes no possible assignment. This proves the induction and the empty
domain tests. Disjoint components give the asserted objective sum.

Choose a first minimizing root coordinate and apply FM3 downward through
the retained expression tree. The variable-cost leaf records its assigned
y_i. Every variable has exactly one such leaf; every row has its own
resource reconstruction. Induction on the downward pass shows that each
chosen child value attains its conditional message and satisfies its
domain. Undoing the contribution transformations returns original y
coordinates for both coefficient signs. Each equality uses exactly its
assigned demand; each inequality uses a sum at most its demand. Therefore
every original row and interval is satisfied, and summing the variable
leaf costs equals the computed minimum. Constant rows were checked
initially. Unary, singleton, flat, isolated, and empty-system cases follow
from the explicit FM0 branches, with no strict-convexity assumption.

There are O(H) binary splits and unary traceback steps. FM3 adds
`O(H log²(2+H))` work/allocations; root minima and graph processing are
smaller. Together with FM2 the complete minimum and primal reconstruction
cost `O(H log²(2+H))` rational arithmetic and allocated persistent nodes,
plus O(H) graph and expression records. Each tree node has a constant
number of rationals, integers, and pointers. This includes retained old
roots needed for reconstruction; no quadratic explicit lists are stored.

For a supplied dense affine cutoff U, an admissible point exists exactly
when the attained minimum is at most U. If so the same minimizing vector
is a witness. The cutoff is **never added to the incidence graph**. This
is the existing FC dense-cutoff reduction with a cheaper candidate oracle.
Several independent dense cutoff constraints cannot generally be replaced
by minimizing one affine scalar objective and are not covered.

## 7. FM5: a polynomial bit bound, with a specified arithmetic discipline

Use reduced fractions, canonical equal-slope coalescence, and the tag
composition in FM1. No arbitrary arithmetic circuits, repeated squaring,
or evaluation through expanded persistent expression trees are permitted.
Let N bound the number of arithmetic, comparison, traversal, and node
operations in FM4, so `N=O(H log²(2+H))`. One conservative bound on all
normalized rational operands, intermediates, stored tags, and output
coordinates is

```
B = O(H² (L+log(2+H)+1)),
Qbits = O((N+H+1)² B).                              (B)
```

The constants are universal for the stated primitives. These bounds are
deliberately loose. They assert polynomial encoding and bit time, not
near-linear bit complexity.

### Canonical message numbers

Consider any completed variable accumulator or row convolution accumulator.
The participating original subtrees are disjoint except for the variable
conditioned on at a variable addition. Their feasible assignments form a
bounded rational polytope Q in at most H variables, using original rows
and original bounds. At a variable the message is the lower boundary of
the image under `(distinguished variable, subtree objective)`. At a row
convolution use `(sum of weighted child variables, subtree objective)`.
An empty-child accumulator is a point. After the row equality/inequality
and bounded parent restriction, use the original row and include that
parent variable in Q. These descriptions also apply to any subset of
children already merged, and introduce no coefficients other than the
given affine data. Repeated occurrences of a bound are the same bound.

Every vertex of a linear image of a compact polytope is the image of an
original vertex: expose the image vertex, take its nonempty preimage face,
and choose an original vertex of that face. This holds for segments and
points too. A vertex in d-dimensional ambient space has d independent
active equations even if the polytope is lower dimensional. Clear input
denominators by their product, with O(L) bits. Each resulting integer
coefficient has O(L) bits. Determinants have
`O(H(L+log(2+H)))` bits by expansion, and Cramer's rule gives polynomial
vertex coordinate lengths. Applying the objective or resource map,
taking differences and quotients for slopes, and allowing a conservative
factor H gives the bound B in (B).

Thus genuine endpoints, knots, slopes, first-minimum coordinates, and
values of every completed canonical accumulator have O(B) bits. Prefix
creates only its first-minimum knot and a flat extension to the endpoint
of the parent demand interval; the latter has O(L) bits. Clipping the two
addition operands at their common domain endpoints evaluates affine pieces
at other O(B)-bit message endpoints and likewise preserves an O(B) bound.

Canonicalization matters: arbitrary extra collinear partition points need
not be vertices of the projected polygon. The algorithm does not retain
such points across a completed operation. Addition's strictly positive
hinges preserve strict slope order, convolution immediately coalesces tied
slopes, and prefix retains only negative slopes and one flat segment.

### Intermediate lists, tree metadata, and lazy tags

During a binary convolution, all segments come from its two O(B)-bit
canonical inputs; equal-slope lengths are sums of at most one segment from
each input. Partial totals and integrals sum at most H such quantities.
During a hinge-addition loop, the new knots are input knots. After each
processed hinge the additional function agrees with g up to that hinge
and has the current g slope thereafter. Thus intermediate slopes are sums
of an f slope and a g slope; intermediate leaf lengths are differences of
input knot coordinates. Position split endpoints and clipping add only
such differences. Raw segment quantities and sums over a subtree therefore
have O(HB) bits. This is a bound on actual intermediate semantic quantities,
not just on final answers.

For tags, flatten their history **for the proof only**. A primitive full
length/slope scaling uses an input row coefficient or its reciprocal;
its multiplicative factors have O(L) bits. A primitive slope shift or
hinge jump is a slope or difference of slopes of the canonical smaller
operand, with O(B) bits. No primitive tag squares a previously accumulated
factor. A tag on a segment lineage is the composition of at most N such
primitive updates. Lazy exposure partitions chronological histories into
the already pending child history and the later parent history. They
do not overlap: the parent tag is cleared on rebuilding. Path copying
retains another version but does not apply that version's tag again to
the new version. Splitting may branch a history into two descendants;
coalescing resets a leaf to its explicit current length and slope.

Hence a multiplicative tag factor is a product of at most N O(L)-bit
numbers. Its additive tag part is a sum of at most N O(B)-bit shifts,
each multiplied by at most N such factors. Reduced numerator/denominator
length is at most `O(NB+N²L)`. Metadata updates combine these tags with
O(HB)-bit recorded sums by a fixed number of arithmetic operations.
Recomputation at a branch sums at most H semantic leaf quantities; it
does not evaluate an exponentially unfolded expression. Stale children
and old versions are historical instances of the same bound. Even the
unreduced numerator/denominator of each single rational operation has
at most a constant times these bounds before normalization. All fit
within Qbits in (B).

This addresses the cancellation risk: small final slopes alone would
not bound a lazy affine tag. The explicit product/sum history does.

### Traceback numbers

The binary search of FM3 performs comparisons and derivative lookups;
it does not solve an equation by rational bisection in coordinate space.
Its selected split is an endpoint, an f knot, or a reflected g knot.
Therefore at least one child coordinate is a stored endpoint/knot; the
other is its parent's assigned sum minus that coordinate. At an endpoint
of the feasible split interval this is also true by the formulas for L0
and U0. Unary argument maps multiply by one input coefficient or its
reciprocal and add an input RHS. Prefix either transmits the demand or
resets to a stored first-minimum coordinate. Addition and clipping only
transmit a coordinate.

Along any expression-tree path, a newly produced coordinate is consequently
a stored O(B)-bit number, or an affine function of its predecessor with
an O(B)-bit offset and a multiplier given by an input coefficient,
its reciprocal, or ±1. A root minimizer is a stored knot. Expanding a
path of O(H) such affine steps gives at most O(H) terms, each containing
at most O(H) factors. All traceback coordinates therefore have
`O(H²(B+L))` bits, also below (B). Broadcasting the same coordinate at
an addition branches this argument but does not lengthen any path.

With schoolbook integer arithmetic and even a conservative O(Qbits³)
bound for exact rational normalization/operation, total bit work is
`O(N Qbits³)` and stored bit data are `O(N Qbits)` plus graph indices.
These are coarse polynomial bounds. A separate rational cutoff of length
L_U adds its comparison cost and includes L_U in that final operation's
operand length. There is no claim that bounded-machine arithmetic is
exact, or that the prototype measures this worst-case bit cost.

## 8. FM6: usefulness, costs, and boundaries

Given M calls to this oracle, with H bounded uniformly and fresh intervals
and RHS data of the stated form, the total arithmetic cost is
`O(M H log²(2+H))`, including fresh reconstruction on every feasible call.
This follows by summing FM4; it asserts no dynamic reuse between calls.
Per-call bit bounds use each call's evaluated input length. If later
intervals or RHSs acquire longer encodings, sum FM5's bit costs over those
lengths, including each separate cutoff encoding. The arithmetic total
does not imply polynomial bit time in the initial OBBT input alone.
Only one call's persistent nodes need remain resident if previous full
expression trees are released after returning their primal vectors.
Retaining all vectors additionally costs O(Mn) rationals. Retaining all
oracle histories instead multiplies persistent storage by M.

For example, a discovery construction for d original coordinates and a
reservoir of size k, making at most `2dk` calls, could substitute this
bound to obtain `O(dk H log²(2+H))` oracle arithmetic.
This is conditional on that construction's own correctness and call
bound; hull maintenance, its other work, and its independent-review
obligations remain. FC4's `O(k²)` minimization count similarly gives
`O(k² H log²(2+H))` oracle arithmetic, without taking credit for FC4.

The chain from FC5 remains an instructive inherited stress family:
`s_i=s_(i-1)+z_i`, `s_0=0`, `z_i in [0,1]`,
`s_i in [0,i]`, objective `sum i*z_i`, rooted at s_N. It has i slopes
in the upward s_i message and `N(N+1)/2` variable-message pieces if all
lists are materialized. FM4 shares the old roots and inserts the new
leaf slopes; this family is not an impossibility result for the target.
Author checks in `VERIFICATION.md` compare both quantities on four
finite chain sizes. Those observations are not an asymptotic proof or
a solver benchmark. The family and its list count are inherited FC5
claims and still require their own independent reviews.

The method has material limits. It requires an incidence forest after
removing exactly the scalar objective cutoff, finite continuous intervals,
and one affine row per factor. Arbitrary general polytope factors,
nonconvex costs, integer lift domains, multiple dense cutoffs, cyclic
couplings, and multivariate separators are not covered. Each equality is
represented as one factor. Persistent-tree constants, gcd reduction, and
large rational operands may outweigh saved list work on small instances.
No lower bound proves this arithmetic complexity optimal, and no
solver-time, search-tree, or practical speedup is inferred.

## Verification and handoff

`check_exact.py` is a standard-library persistent-AVL research prototype
plus targeted author checks. It includes every scalar primitive, upward
forest construction, binary traceback, and exact row/objective validation.
Tiny instances are compared with independent exhaustive LP vertex
enumeration; PL operations are also compared with the sibling explicit
FC checker. It checks immutable-weight ledgers and preservation of old
roots. See `VERIFICATION.md` for commands, observed output, and limitations.

The strongest verdict supported here is **a complete unreviewed candidate
proof of the target arithmetic and persistent-storage bound, with exact
primal reconstruction and a conservative polynomial bit refinement**.
No exact obstruction to that target was found. Priority relative to
specialized tree convex-optimization algorithms remains unresolved.
Before promotion, two independent agents must separately attack FM0--FM6,
especially AVL split accounting, lazy-history bit bounds, the reflected
one-sided derivative in traceback, and the distinction between weight
and current piece count. No reviewer was spawned by this researcher.
