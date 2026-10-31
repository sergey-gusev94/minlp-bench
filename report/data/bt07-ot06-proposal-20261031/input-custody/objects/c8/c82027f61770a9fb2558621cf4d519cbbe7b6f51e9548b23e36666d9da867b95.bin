---
title: "BT06: Exact affine-forest optimization backend"
author: "Independent theory and source-cost investigation"
date: "2026-10-30"
---

# Decision and scope

BT06 remains **conditional and deferred for both solvers**. A complete bounded continuous affine incidence forest admits exact minimum and attaining-point computation by convex piecewise-linear messages. The bulk algorithm below improves the explicit-list implementation's arithmetic and allocation bounds; it is the same backend, not another family. Mathematics does not qualify a solver replacement. Neither source currently supplies a demonstrated complete authentic forest state, useful compatible consumer and positive total payoff together. `ready_for_code=false`; `report_integration_pending=true`; `native_speed_established=false`.

This packet is confined to BT06. No implementation of BT07/BT08, production code, solver execution, archived program import, experiment, merge, tag, default, baseline or shared-report change occurred. The immutable source references are:

- Discopt: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- SCIP: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`.
- Shared report: `f3be14920181387a7ec71b1fa7ee6c6d3438bb25`.

The source comparison uses complete selected Git blobs. The assigned directory did not exist on arrival. The frozen report status says 27 complete theory/source families; a bounded search of the three retained report files found no completed BT06 entry. This is a bounded conflict check, not a search of every historical report packet.

The packet derives the required mathematics directly. Tree dynamic programming, convex marginal allocation, balanced sequences, LP duality and interval consistency are established tools. The local bulk and certificate antecedents already contain the corresponding composition results. This is a self-contained development and solver-cost disposition, not a publication-priority claim. Their full used texts and local audits are frozen under `inputs/notes`; no antecedent checker was run. Old review-status headers do not count as either of this packet's reviews.

# T1. Exact model and recognition contract

The input is the rational continuous LP

$$\min_{x}\ c_0+\sum_{i=1}^n c_i x_i,\qquad
 l_i\leq x_i\leq u_i,\quad
 a_r^T x\leq h_r\ (r\in I),\quad a_r^T x=h_r\ (r\in J).$$

Every variable bound is finite; singleton and crossed intervals are allowed as cases to handle. Coefficient signs and row degrees are arbitrary. One equality is **one factor**. The bipartite graph has variable nodes and nonconstant side-row nodes, and one edge per nonzero coefficient after exact duplicate aggregation. The graph must be a forest. Isolated variables, disconnected components, no variables, constant objectives and constant rows are included. A crossed interval or false constant row proves infeasibility. A cycle, unsupported row type, integer domain, unknown completeness, invalid rational encoding or missing map causes **refusal**, never infeasibility. This packet's minimization interface supports equality and upper inequality rows. A lower inequality may be negated exactly. A genuine ranged row must either be implemented as one interval factor with its own proved policy or refused; blindly splitting it into two factors can create a cycle. We decline that extension here.

Let $H=1+n+m+E$ count all raw rows and listed entries, including duplicates and explicit zeros. Let $L$ be the total raw binary encoding length, including objective, indices and bounds. Exact summation must precede zero removal and graph recognition. A touched-index accumulator initialized once gives $O(H)$ arithmetic/index work; reinitializing $n$ entries per row does not. A forest traversal and explicit orientation stack cost $O(H)$. A maximal acyclic subset is not a complete model.

An original-model map must account for every variable, domain, side row, row constant, objective term/constant, sense change, scaling, substitution, bound source, fixed coordinate, aggregation and current local/global scope. All omitted original constraints require a proved implication or an explicit relaxation label. Native slacks and transformed columns require reconstruction maps; unbounded slacks are not silently finite. Exact dyadic interpretation of stored floats certifies only those stored bytes, not an earlier decimal or nonlinear model. NaN/infinity sentinels are classified before rational conversion. No tolerance-based cancellation or coefficient dropping is authorized.

A forest extracted from a relaxation can supply a checked lower bound on that relaxation if omitted rows only enlarge its feasible set. Its attainer need not satisfy omitted rows. It cannot be labeled the original optimum or native incumbent. This packet does not release such a partial-model consumer. Complete recognition and proof of usefulness remain separate gates.

# T2. Scalar messages and exact attainment

Represent a nonempty convex piecewise-linear function $f$ on $[a,b]$ by $f(a)$ and positive lengths $d_k$ with strictly increasing slopes $s_k$. A point domain has no segments. Empty domains are separate. Knots are rational, values between knots are affine, and $f$ is infinite off its closed domain. Coalesce equal slopes for the cost function; keep a separate attaining policy when they arose from different children.

Root each component at a variable. At a variable $i$, sum $c_i t$ and its child-row messages, intersecting domains with $[l_i,u_i]$. At a row with parent $p$, transform each child message $f_j$ to $g_j(z)=f_j(z/a_{rj})$ on the signed contribution interval. If a coefficient is negative, reverse segment order, multiply lengths by its absolute value and divide slopes by that coefficient. More generally $f(qt+r)$ has lengths divided by $|q|$, slopes multiplied by $q$, reversed for $q<0$, and new left value $f(b)$ for $q<0$.

The row's resource function is the infimal convolution

$$C(z)=\min\{\textstyle\sum_j g_j(z_j):\sum_j z_j=z\}.$$

It has domain $[A,B]=[\sum_j a_j,\sum_j b_j]$ and left value $\sum_j g_j(a_j)$. Its marginal segments are the sorted union of child slopes and capacities. To prove this, view a coordinate increase as consumption of marginal capacity in that child. Convexity requires a child's lower slopes to precede its higher slopes. Globally sorted consumption respects that requirement. If an allocation consumes an expensive marginal portion while a cheaper one is still available, transferring the smaller available amount lowers cost. Conversely the sorted allocation has no such exchange and its supporting threshold slope gives a lower bound met by that allocation. This proves the formula for every real resource total, including interior fractions. Compact intervals make the minimum attained. Zero children give the singleton zero function.

For an equality use $C(h_r-a_{rp}t)$. For an upper inequality use

$$P(z)=\min_{s\leq z}C(s)=C(\min(z,s_0)),\qquad z\geq A,$$

where $s_0$ is the first minimum of $C$, the end of its strictly negative-slope prefix. For $z<A$ it is infeasible. Thus retain that prefix and extend with zero slope only as far as the finite parent demand interval needs. There is at most one new flat piece per row. Clip to the demand interval from the parent's original bounds and map back by $z=h_r-a_{rp}t$. This handles no negative slopes, all negative slopes, flat minima and point domains without an infinite stored capacity.

For addition, intersect domains and sum derivative values on the union of knots. A positive-domain sum has at most $p(f)+p(g)-1$ pieces; convolution has at most $p(f)+p(g)$. Intersections at a single point evaluate the values and return zero pieces.

Induction on the rooted graph proves every message is the exact optimum of its descendant system conditioned on its parent coordinate. Child subtrees share only that coordinate; another shared variable or row would make a cycle. Row convolution accounts for their sole remaining coupling. Each original objective term is counted once at its variable. Root first minima therefore give the exact global optimum after component addition and $c_0$. Empty messages certify no extension in that component.

Keep an expression record at each operation. Traceback transmits the coordinate unchanged through addition and clipping, sends $qt+r$ through a map, sends $\min(z,s_0)$ through a prefix, and uses the convolution allocation policy to split a resource total. Original variable leaves record their coordinate exactly once. Explicit stacks avoid depth-dependent language recursion limits. Every operation attains the value it reports, so induction proves a full feasible original-coordinate vector attaining the root value. Recheck all original rows, bounds and the objective exactly in $O(H)$ arithmetic work.

# T3. Cheap queries and the complete bulk bound

Explicit sorted lists are a useful specification, not the preferred large-history representation. There are $O(H)$ messages, each with $O(H)$ pieces, so a direct implementation storing every list can use $O(H^2)$ rationals and $O(H^2\log(2+H))$ arithmetic work. The checker uses this simpler representation. It does not validate a fast data structure.

For the improved algorithm use persistent balanced segment sequences. Each node stores height, count, total length $D$, integral $V$, and first/last slopes. A lazy affine tag maps length by $k>0$ and slope by $\alpha s+\beta$, with reversal when $\alpha<0$. Update the integral by $k\alpha V+k\beta D_{old}$. Exposing a node copies at most its two child roots with the composed tag; old versions stay immutable. Join descends the taller inner spine, rebuilds and makes constant-size AVL rotations. Split by cumulative length descends one path and rejoins the fragments. Each split fragment's height is no greater than its input's height, so join height differences telescope along each output accumulator. Join costs $O(1+|h_A-h_B|)$ and split/search/clip costs $O(\log(2+p))$, counting all copies and abandoned temporary nodes. Traversal/build from an indexed array range costs linear work. These bounds require the stated implementation; a generic persistent container is not sufficient.

For binary convolution with actual piece counts $m\leq n$, enumerate the smaller tree into a sorted array. Take its middle slope, split the larger tree below that slope, extract its unique equal leaf if present, recursively merge the two smaller array ranges with the two tree fragments, then join the results with the combined pivot. Empty array ranges return the large fragment unchanged; empty tree fragments build the corresponding small array range once. No array slicing or repeated larger-side scan is allowed.

For addition first clip both operands to their common domain and select the smaller **actual** piece count after clipping. Enumerate its slopes and cumulative knot positions. Recursively split the larger tree at the middle knot of that array range. On a one-piece small range, add its constant slope by a lazy tag to the entire larger fragment. Join the processed halves. At a genuine small knot the derivative jump is strictly positive plus a nonnegative old jump. Thus joined boundaries remain strictly ordered even when an old large segment was split. Set the base value once to the sum of left values. Clipping/evaluation overhead is logarithmic per binary merge.

At recursion level $\ell$, at most $r=2^\ell$ subproblems have total small count at most $m$. Convolution's large fragments total at most $n$ pieces. Addition can split an old piece once at each boundary, so the total is at most $n+r-1$. Search/split and at most two joins in a subproblem cost $O(\log(2+n_j+m_j))$. Concavity bounds a level by $O(r\log(2+(n+m+r)/r))$. Depth is at most $\lceil\log_2 m\rceil+1$. Writing levels in reverse as $r=O(m2^{-k})$ and summing $2^{-k}$ and $k2^{-k}$ gives

$$O\bigl(m[1+\log(1+n/m)]\bigr).$$

This counts arrays, builds, rotations, tag exposure and transient allocations, not merely final reachable nodes.

Convolution also retains a separate immutable overlay for its two **current** children. A pure overlay points to any whole cost subtree plus its child color. An internal mixed overlay stores children and total first-child capacity. At an equal-slope leaf retain two capacities, consuming the first child before the second in a fixed expression-child order. Pure exposure creates two pure views in constant work; rebuilding/splitting/rotating creates constant many annotations per cost operation. Never identify capacities just because two pointers are equal. At completion the overlay describes a globally sorted capacity sequence. A prefix query follows one balanced path, accumulating first-child capacity of skipped subtrees; a partial pure subtree belongs entirely to one child, and a partial mixed leaf consumes its first capacity before its second. It returns both child resource totals in $O(\log(2+p))$ without scanning descendant coordinates.

Later generic clipping, tags or addition operate on new cost versions and never mutate a saved overlay. A later convolution wraps its current child trees anew; it does not recolor old descendant overlays. Traceback reaches each old overlay only at its saved expression node. These rules prevent linear recoloring or a full descendant vector per message.

For the global bound assign one immutable atom to each variable leaf and one to each row for its possible new flat piece. Binary operations merge disjoint descendant atom sets; unary operations preserve weight. Every message has piece count at most its weight. Let

$$F(p,q)=\min(p,q)\log(1+\max(p,q)/\min(p,q))$$

for positive counts and zero when either is zero. It is nondecreasing in either argument: for $p\leq q$, the derivatives are $p/(p+q)>0$ in $q$ and $\log(1+q/p)-q/(p+q)>0$ in $p$. Thus actual counts may be bounded by their immutable weights even when clipping reverses their ordering. For $\Phi(w)=w\log w$,

$$F(a,b)\leq\Phi(a+b)-\Phi(a)-\Phi(b).$$

Telescoping over the expression forest bounds all bulk merges by $O(H\log(2+H))$. Zero-piece cases are singleton/empty branches with logarithmic clipping overhead. There are $O(H)$ maps, clips, searches and expression records; each costs at most logarithmic work. Traceback has $O(H)$ frames and at most $O(H)$ logarithmic convolution queries. Therefore the complete specified bulk backend uses $O(H\log(2+H))$ exact rational arithmetic operations and **total allocated** constant-field records, including input recognition, old versions, discarded transient nodes, arrays, stacks, optimum and full point output. This is an algorithmic bound, not a measured implementation result.

Once a fixed-objective message tree exists, a conditional message value query costs $O(\log(2+H))$; the top-level optimum is already stored. One binary policy split costs logarithmic work. Recovering the full $n$-coordinate vector still costs $O(H\log(2+H))$ and at least $\Omega(n)$ output work. There is no logarithmic full-point query. Changing bounds, rows or objective coefficients is a new problem; no dynamic update or amortized repeated-OBBT claim is proved.

# T4. Bit growth is a separate bound

Reduced fractions are required. A unit-cost rational bound is not a byte/time bound. Each canonical partial message is a lower boundary of a two-dimensional linear image of a bounded original-subtree polytope, with coordinate/resource and cost as the image coordinates. Every image vertex lifts to a source vertex: expose that image vertex, take a vertex of its preimage face. Even a lower-dimensional bounded polytope has a vertex with ambient-dimension many independent active equations. Clearing all raw denominators uses $O(L)$ bits. Determinant expansion and Cramer's rule bound original-coordinate vertex sizes polynomially. Their resource/cost images, differences, and slope quotients fit a conservative

$$B=O(H^2(L+\log(2+H)+1)).$$

This also covers partial row products, canonical prefix minima and finite demand-extension endpoints. It does not by itself bound arbitrary data-structure tags.

Let $N=O(H\log(2+H))$ count constructors and primitive operations. In bulk convolution, capacities and color totals are differences of contiguous current-child knot coordinates, or sums of two such differences. Mixed equal leaves are never split by slope union. In unfinished addition, fragment boundaries belong to the union of the two inputs' knots; each raw slope is an old slope or that slope plus one small-input slope. Integrals sum at most $O(H)$ such pieces. These intermediate semantic quantities have polynomial bits.

Pending tags need a separate history argument. A primitive multiplicative factor is a raw coefficient or its reciprocal; a primitive additive shift is a canonical slope with $O(B)$ bits. Along a persistent lineage there are at most $N$ updates. Child history precedes exposed parent history and they do not overlap: exposure clears the rebuilt parent and no old version mutates a descendant. Multipliers are products of at most $N$ fixed factors; offsets are sums of at most $N$ bounded shifts times such products. No computed tag is squared. Therefore a deliberately loose bound for all scalars and one-operation unreduced temporaries is

$$Q=O((N+H+1)^2B).$$

For traceback the fixed tie order ensures at least one coordinate in each binary split is an old knot/endpoint. The other is assigned total minus that coordinate. A partial pure subtree likewise leaves the other child at an old boundary. Prefixes either transmit a value or reset to an old minimum. Maps multiply by fixed coefficients and add RHS values. Thus a path of $O(H)$ frames expands to only $O(H)$ affine terms with $O(H)$ fixed factors each; it fits $Q$. Proportional tie splitting would require another bit proof and is declined.

Schoolbook integer arithmetic with conservative rational/gcd cost $O(Q^3)$ yields $O(NQ^3)$ bit work and $O(NQ)$ numerical storage bits, plus input and indices. These intentionally loose polynomial bounds are not near-linear bit claims. A source wrapper must also charge its full original source encoding, evaluation and mapping graph, even if substitution/cancellation leaves a tiny forest. Repeated calls require their own encoding-length bounds.

# T5. Feasibility, dual and Farkas contracts

A cheaper exact **feasibility** pass precedes optimization. Variable messages are intervals. At a row with child contribution intervals $[v_j,w_j]$, put $S_l=\sum v_j$, $S_u=\sum w_j$. An equality projects $a_p t$ to $[h-S_u,h-S_l]$; an upper inequality projects to $a_p t\leq h-S_l$. Intersect at variables, divide with sign reversal. Empty intervals propagate conflict. Sums of intervals are intervals, so every surviving parent assignment has a row extension. A downward pass chooses child contributions successively within the intersection of its interval and the target minus the remaining interval sum. Choose the nearest feasible value to zero. This proves feasibility and rational reconstruction in $O(H)$ arithmetic/storage, including possibly unbounded closed intervals for the auxiliary price problem. Lower sums use only finite or negative infinity, upper sums only finite or positive infinity; no infinity minus itself occurs.

Record endpoint provenance as a DAG of scalar weights. To derive an upper inequality on $a_p t$, add the row and child endpoint inequalities canceling their contributions. For an equality use either sign. Divide by $|a_p|$ to normalize to $t\leq U$ or $-t\leq-L$. Every inequality weight is nonnegative; equality weights can be signed. Intersections select existing endpoint proofs. At conflict combine the lower and upper proofs to obtain $0\leq U-L<0$. Constant false rows and crossed original bounds are immediate seeds. Each row creates at most two nodes and $O(\deg r)$ references. Reverse topological accumulation expands shared endpoint proofs once, yielding explicit original-row multipliers in $O(H)$ arithmetic/storage. Dense multiplier vectors at every endpoint would lose that bound.

Use row multipliers $\lambda\geq0$ for inequalities, free $\nu$ for equalities and $\alpha,\beta\geq0$ for lower/upper bounds. An optimum certificate satisfies

$$c+A^T\lambda+E^T\nu-\alpha+\beta=0,$$
$$D=c_0-b^T\lambda-d^T\nu+l^T\alpha-u^T\beta=c_0+c^Tx.$$

For infeasibility omit $c$ and require $R=b^T\lambda+d^T\nu-l^T\alpha+u^T\beta<0$. Checking original-row stationarity, signs and primal/objective identities costs $O(H)$. A claimed failed optimality certificate never proves original infeasibility.

Given any exact optimum point, introduce a price variable for each original row. Its interval is free for equality, nonnegative for a tight inequality and zero for a strict inequality. Write $t_i=\sum_r a_{ri}\pi_r$. At an interior original variable impose $t_i=-c_i$; at lower-only impose $t_i\geq-c_i$; at upper-only impose $t_i\leq-c_i$; at a singleton impose nothing. This exchanges the graph's node classes, so the auxiliary price system remains a forest. Infinite domains occur only in this auxiliary pass.

To justify existence without Slater or differentiability, at an optimal point consider the cone of tight inequality/bound normals and both signs of equality normals. A finitely generated cone is closed: reduce each conic representation to an independent generator subset by eliminating dependencies; on a convergent sequence choose one of finitely many such subsets and apply its left inverse. If $-c$ lies outside that cone, its projection leaves a direction with nonpositive product against every active normal and strictly negative objective derivative. A sufficiently small positive step preserves every inactive slack, contradicting optimality. Hence the cone contains $-c$, giving exactly the price restrictions above. Conversely such prices give a matching dual lower bound. Interval feasibility therefore recovers prices in $O(H)$ arithmetic work. Put $r_i=c_i+t_i$ and choose $(\alpha_i,\beta_i)=(r_i,0)$ at lower-only, $(0,-r_i)$ at upper-only, zero at interior, and $(\max(r_i,0),\max(-r_i,0))$ at a singleton. These satisfy the certificate equations.

The auxiliary interval/provenance computation is a linear circuit in fixed input coefficient ratios after branches are fixed. It never multiplies two generated endpoints. Expanding paths gives products of at most $O(H)$ fixed factors and at most exponentially many terms, adding only polynomially many bits. With primal coordinate encoding $K$, a conservative bound is $O(H^2(L+K+\log(2+H)+1))$ per auxiliary scalar. Final identity products enlarge this by only a constant factor. Raw source maps need their own size/encoding charge. This proves polynomial auxiliary bit cost; it does not certify arbitrary arithmetic-circuit provenance.

Optional dual/Farkas recovery is fully specified here but not implemented as a fast producer in the checker. The checker verifies supplied original-row examples and a corrupted sign. Production must recover and independently verify whatever certificate its consumer needs, or refuse that certificate request.

For one dense objective cutoff $c_0+c^Tx\leq U$, compare the optimum with $U$ **outside** the graph. If $D>U$, adding that cutoff with weight one to the dual identity gives $0\leq U-D<0$. If $D=U$, retain the attaining point. Multiple independent dense rows are outside this reduction. Absorbed bounds must map prices back to one selected proving source or a checked provenance DAG; tied sources do not each get the full price. A unary source $a x\leq h$ receives normalized-bound price divided by $|a|$. For a fixed slice, lift the weighted original rows and cancel each remaining fixed-coordinate coefficient with its fixed-coordinate equality; verify the full original-coordinate identity. Ideal McCormick formulas alone cannot certify guarded floating rows.

# T6. Native baselines and owner/invalidation contract

Run cheap validity and feasibility checks first. Isolated variables minimize at endpoints. Unary equalities and rows reduce to intervals. A zero-cost leaf in an equality can be eliminated by projecting its bound onto the remaining row and saving $x=(h-\text{rest})/a$; this can dominate a persistent optimizer on reducible instances. With nonzero leaf cost, substitution changes the objective and the finite leaf interval induces a ranged restriction; ordinary general presolve may handle it, but a naive scalar endpoint elimination is not the full convex-message optimizer. For an inequality, choosing a leaf endpoint only by the sign of its cost can destroy feasible extensions. No claim says a forest needs this backend after ordinary presolve.

If the objective is a single coordinate, exact forest feasibility projection is the relevant cheaper mathematical baseline. This packet does not implement a new bound-tightening consumer or claim it replaces current OBBT. For small components or one-off calls, ordinary presolve plus an already-warm LP may win. The bulk arithmetic bound does not compare its constants, fraction costs or conversion work with a few native pivots.

A future owner must retain a complete immutable state: original/transformed variable IDs, affine reconstruction, current finite bounds and their validity scopes, all active row IDs/bytes, objective sense/offset, cutoff semantics, source proof graph and node epoch. The backend owns its cost trees, expression records and overlays; no pointers into mutable solver rows may survive a call. Any row/column insertion, deletion, coefficient/sense change, bound change, objective change, aggregation, fixing, local-node transition or source-map change invalidates the state. The simple robust contract rebuilds on any such change; no incremental architecture or public knob is proposed. A narrower reuse claim would need a separate proof.

Export a lower bound only by directed downward rounding for minimization; export an upper coordinate bound upward and a lower coordinate bound downward. Exact stationarity can be rechecked before scalar export. A rounded attaining point must pass every native/original bound and row check required by the consumer; rounding an equality point need not preserve equality. Failure to export a point does not make the rational LP infeasible. An exact optimizer gives neither a simplex basis nor an analytic-center point. Refuse basis-dependent replacement rather than fabricating basis state. Local conclusions must never become global bounds. Time, storage or arithmetic limits cause clean refusal without partial fixings or model mutations.

# Separate Discopt source/cost disposition

The nine complete selected Discopt source files are authenticated against their exact Git blob IDs in `inputs/index.json`. Their full repository tree is retained. `source-audit.json` records bounded term scans, full match counts, the 16-hit display cap and negative results; those scans do not establish repository-wide absence or validate model extraction.

The actual native sweep in `crates/discopt-core/src/bnb/obbt_sweep.rs`, lines 27, 43--52 and 69--96, calls `solve_lp_cols_warm`, carries a basis from probe to probe, and uses structural-plus-slack standard form. `lp/simplex/mod.rs` exposes statuses, options and basis-dependent LP machinery. `lp/simplex/presolve.rs` already performs dimension-preserving bound tightening. `presolve/eliminate.rs` handles unary equalities; `presolve/aggregate.rs` describes constrained two-variable affine aggregation and records reconstruction, with an explicit limit on objective appearances. These are concrete simpler baselines; they do not prove complete forest elimination.

`python/discopt/_relax/obbt.py` imports existing LP selectors and contains `_ns_safe_lp_lower_bound` with row-dual sign conversion and equality handling. Its explanatory source comments are historical implementation context, not new performance or rigor evidence endorsed here. `presolve/obbt.rs` uses floating linear extraction, including a constant-division threshold. That extractor cannot be declared an exact complete original-row recognizer by its name. Complete relaxation assembly, all maps and the current paid consumer state were not acquired in this release.

**Authenticity gate:** passed for every selected full blob; not established for a complete proposed live model or all consumer paths. **Mathematical fit gate:** conditional on a complete bounded continuous forest, which has not been exhibited from the current route. **Consumer gate:** a checked scalar bound could have a future OBBT use, but the existing sweep's basis, slack conventions, directed export and full objective handling are unresolved. Ordinary OBBT's unit objectives favor the simpler projection baseline. No useful exact forest-repair consumer was acquired. **Total cost/payoff gate:** unknown. Charge extraction, exact conversion, cancellation, recognition, feasibility, preprocessing, message history, traceback, certificate/source lifting, export, checking, invalidation and lost warm-basis reuse. Zero-use scans also cost time. No official-input opportunity count, remaining LP work or native runtime is measured. **Disposition:** defer; no production PR or experiment release.

# Separate SCIP source/cost disposition

The seven complete selected SCIP source files are independently blob-authenticated. `cons_linear.c` contains singleton stuffing, variable fixing, two-variable aggregation and multiaggregation calls; `cons_components.c` already recognizes independent components and can solve sub-SCIPs. Those are existing mechanisms, not proof that every affine forest is already removed. `presol_dualagg.c` has a more specialized lock/binary aggregation contract; its filename is not a general continuous leaf-elimination guarantee. `presol_dualinfer.c` adds another existing dual-presolve baseline, without a new dominance claim here.

`prop_obbt.c` concretely changes probing objectives and invokes `SCIPsolveProbingLP`. The captured bilinear path at lines 2448--2541 creates an additional equality row, reads primal values and row duals, and backtracks the probing node. A forest recognized before that row is not automatically a forest afterward. `scip_lp.h` exposes LP rows/columns and basis/inverse-basis access. Returning an exact value/point alone cannot satisfy those APIs. `lp.c` is retained in full as the relevant LP owner, without an assertion that all its dependencies have been traced.

**Authenticity gate:** passed for selected full blobs; a complete active constraint/LP source map remains unacquired. All supported constraint handlers, local cuts, ranged rows, pricing state and transformed domains require explicit treatment. **Mathematical fit gate:** conditional and unexhibited; a ranged row split can itself cause a cycle, and integer columns require refusal or a separately labeled relaxation. **Consumer gate:** no released direct consumer for this optimizer. General LP replacement would need row duals, reduced costs, basis/state expectations, probing chronology and all applicable constraints; that larger project is declined. **Total cost/payoff gate:** unknown against existing presolve, component handling and probing reoptimization. Fresh rational work could cost more than the LP being skipped and may leave all later LP work necessary. **Disposition:** independently defer. Discopt's possible scalar consumer does not transfer to SCIP.

Both solvers' prospective new-feature comparison holds, stated in the release and frozen report, remain in force. This read-only investigation neither diagnoses nor repairs their shared-core correctness issues.

# Improvement dispositions

1. **Bulk messages and separate attaining overlays:** adopted in the new theory. They eliminate repeated larger-list scans and repeated logarithmic inserts, giving the stated complete arithmetic/allocation bound. The executable checker deliberately remains an independent explicit-list specification; a production persistent AVL implementation is outside this release.
2. **Linear feasibility before minimization:** adopted in the algorithm and proof; a conflict needs no optimization. Fast endpoint-provenance recovery remains a specified certificate stage, not falsely claimed as checker code.
3. **Complementary-price dual recovery:** adopted as the optional certificate contract. It avoids differentiating persistent message provenance, handles singleton normal cones, and preserves the forest by graph transposition. Checker coverage is identity examples only, not fast recovery implementation.
4. **Cheap conditional value/policy queries:** adopted with honest output costs. Full traceback remains linear-logarithmic. Dynamic objective/bound reuse, logarithmic full-point claims and proportional tie splitting are declined for lack of a proved cost/bit contract or necessary consumer.
5. **Full-row recognition and strict refusal:** adopted as required preconditions, including raw cancellation, equality identity, original maps and local scope. No finite substring screen is upgraded to a model proof.
6. **Simpler leaf/presolve baseline:** adopted as the first comparison and a reason to defer both ports. Generic LP replacement, ranged-factor support, speculative public options and BT07/BT08 consumers are declined as outside the concrete task.
7. **Bit/output/storage accounting and independent recheck:** adopted. Unit-cost rational asymptotics alone do not support runtime or memory-byte claims.
8. **Shared production changes, native acquisition and experiments:** declined under the explicit release boundary and current holds. No speed or admission decision follows from a theory vote.

# Exact checks, failure history and limits

`checker/exact_check.py` is new self-contained standard-library code. It imports no notes or solver code. All 108 original models, including all raw rows and duplicate entries, are in `checker/fixtures.json`. A fixed seed of 61031 generates 100 tiny forests with one to four variables, plus eight named boundaries. A separately implemented rational Gaussian vertex enumerator checks the minimum/existence for each; compact polytopes justify this independent oracle even when lower-dimensional. Final results: **100 optimal and 8 infeasible**, with every returned point checked on every raw-normalized row and bound. Four additional inputs are refused for cycles, integer domains, floating rational declarations and unsupported row type. A valid singleton dual and an original-row Farkas identity are checked; a negative inequality price is rejected. Cutoff tests below/equal/above the optimum preserve the equality case. Twenty-five interior/end resource queries check a tied-slope convolution policy, including a singleton child.

Four fully saved chain inputs use $x_i=x_{i+1}+z_i$, $z_i\in[0,1]$, $x_k=0$, $x_i\in[0,k]$, and cost $\sum_{i=0}^{k-1}(i+1)z_i$. The incidence graph is a tree. A suffix resource message has one piece for each available distinct marginal cost, hence the stored explicit messages accumulate quadratically: at $k=2,4,8,16$ the implementation records 8, 24, 80, 288 pieces, respectively. These deterministic counts illustrate the representation cost; they are not native runtime evidence or a lower bound against sharing.

The first chain fixture accidentally left $x_k$ free, so it could supply resource at zero cost. It produced 7, 13, 25, 49 pieces and **did not demonstrate quadratic growth**. That candidate source, complete fixtures/results and log are retained in `history/checker-r0` and `logs/checker-first.log`. Fixing the terminal bound repaired the intended example; no old result was relabeled. The corrected pre-primitive candidate is preserved as `history/checker-r1`. No checker assertion failed in these runs. This ineffective witness is still a failed design claim and is retained.

The preliminary recursive file-name search was too broad and its tool display was truncated (reported 163299 tokens); it was abandoned as evidence. Subsequent inspection used explicit ancestor paths and immutable selected blobs. Other capped search displays similarly establish only their stated bounded screens. No global absence claim rests on a truncated output. Source origins and full used file bytes are retained in `inputs/index.json`; diagnostic command history and scope are in `logs/intake-ledger.md`. No scientific archive program, solver process, build or performance benchmark ran.

This checker does not implement persistent AVL/bulk primitives, logarithmic overlay queries, linear price recovery, sparse Farkas DAG expansion, general source acquisition or directed native export. It has dense/list work, repeated exact normalization and a deliberately exponential tiny vertex reference. Its bounded agreement supports the recurrence and listed contracts, not asymptotic implementation correctness, source completeness, publication novelty, global absence or solver speed. Both independent reviews cover this packet and its affected source contracts, not unchanged accumulated reports. Their final receipts bind the frozen content manifest.

The first PDF rendering exposed an overfull source-reference line that clipped the report SHA in text readback. Its full TeX, PDF, text and build logs are preserved in `history/render-r0`. The source references were laid out on separate lines, then the final PDF was rebuilt and checked.
