# Long conservation networks with bounded cyclic-block rank

2026-10-27 UTC. **AUTHOR CANDIDATE; zero of two required independent
non-author full reviews.** This applies to every new theorem, proof,
example, obstruction, complexity claim and comparison below. Parent
suggestions and the previous author work are coauthor input, not review.
Only repository sources were used. Owned paths are this note and
`checks/large_conservation_components/`.

The candidate positive result replaces the affine engine's maximum
connected equality-component size by the **maximum cycle rank of a
biconnected network block**, together with the original bag size. A long
cycle, or many small-rank cyclic blocks joined at articulation vertices,
can have arbitrarily many continuous flow variables. Long paths are
compressed using an existing circulation reduction. The new accounting
weights a path by its original edge multiplicity: after a rational dyadic
scaling, original Euclidean growth and feasible-direction curvature change
by at most a factor four, independently of path length.

The theorem covers explicit objectives of total degree at most four,
including nonconvex mixed flow/integer factors. Network flows are
continuous; independent native integer coordinates may enter the
objective but **never the balance right-hand side**. All injections are
fixed input data. It returns a rational feasible approximation and an
original-domain lower replay; no exact irrational optimizer is claimed.

For general small-width networks with large cyclic-block rank, the target
remains open. A bounded-degree ladder in Section 8 has constant bag size,
one optimal coordinate value and conditioning two, yet one clipped affine
cell contains exponentially many distinct separator-flow vertex values.
This rules out a particular explicit state catalog, not all algorithms.

## 1. The local predecessors already supply the graph compression

The following actual mathematical sources were inspected.

| Source and passage | Existing fact | What this note adds or does not add |
| --- | --- | --- |
| [Network--simplex foundations](../../paper-network-simplex/sections/01-foundations.tex), `lem:block-factorization` and its proof | Fixed-reference flow deviations are independent circulations of cyclic biconnected blocks; bridges are fixed | This factorization is reused, with fixed injections essential |
| [Network--simplex compression](../../paper-network-simplex/sections/02-compression.tex), path suppression, `eq:path-deviation`--`eq:core-domain` | Rank-one cycles use one path; rank-r blocks use at most `3r-3` core paths for `r>=2`; arbitrary path lengths and rational offsets are already covered | No novelty is claimed for suppression, small cores, or cycle coordinates; the objective/growth/curvature and algorithm composition are separate |
| [Current affine engine](affine-feasible-decomposition.md), A1--A23, current `c7cc955f...` | Certified approximation in `f(p,d,a,ceil(kappa)) poly(I+q)` on bounded-size affine equality blocks, with exact clipped-cell identities and paid denominators | Supply an explicit reduction whose new `d` is at most `3r`, preserving scalar projection count and original conditioning up to four |
| [TU coupling theorem](../../paper-decomposition-aware/sections/constraints.tex), `lem:tu-round`, `thm:tu-states`, `thm:tu-approx` | Exact feasible correlated rounding on aligned uniform cells; finite projections and original-domain replay | Large connected TU systems are already included, but its node count has `sqrt(n kappa)` and a pseudopolynomial initial mesh cost; graded clipped corners do not inherit TU alignment |
| [TU limitations](../../paper-decomposition-aware/sections/appendix-tu.tex), final graded-grid examples | Misaligned cells and common graded patterns can miss required feasible corners | The ladder below strengthens the explicit clipped-vertex catalog warning; it does not discover misalignment itself |
| [Exact messages](../../paper-decomposition-aware/sections/limits.tex), `lim:prop:messages` | Exact messages can require exponentially many quadratic pieces at bounded conditioning and bag size three | The new ladder concerns feasible clipped-cell vertex values, not quadratic message pieces or optimization hardness |
| [Flat quotient obstruction](../../research-20261002/new-direction/flat-quotient-obstruction.md), Sections 1--6 | Eliminating one flat direction can destroy every auxiliary-free sparse quotient basis | We keep small constrained cores and bound their entire block dimension; no general sparse-nullspace claim is made |

The manuscript's [value-function theorem](../../paper-decomposition-aware/sections/recourse-valuefn.tex)
requires fixed private domains and charges exact conditional optimization;
it does not make a nonconvex flow subproblem free. Its
[cut-recourse theorem](../../paper-decomposition-aware/sections/recourse-cuts.tex)
uses a different endpoint/submodular class. Neither is called a new flow
algorithm here. Weighted norms and rescaling are also old in the
manuscript setting; the specific path-multiplicity reduction below must
be proved rather than obtained by ignoring the metric change.

The current affine engine has two complete full reviews plus the accepted
current clarification chain, recorded in the topic coverage ledger.
Those reports do not review the present graph reduction. Source hashes,
passages and exact targeted diagnostics are bound in the owned directory.
Repository-only comparison establishes neither worldwide novelty nor
practical solver advantage.

## 2. Original model and candidate theorem LC

Let `G=(V,E)` be a finite directed multigraph, allowing parallel arcs,
self-loops, disconnected components and isolated vertices. Its node--arc
incidence matrix is `A`; a loop column is zero. The native domain is

\[
 X=\{(x,z):Ax=b,\ \ell_e\le x_e\le u_e\ (e\in E),\quad
          z_i\in[\ell_i,u_i]\cap\mathbb Z\ (i\le n_z)\}.       \tag{LC1}
\]

Every network arc flow `x_e` is continuous and bounds are finite rational
numbers. The injection vector `b` is fixed rational input, independent
of `x,z` and any operating-mode label. Integer bounds are rounded inward;
empty intervals give immediate infeasibility. There are no other
constraints and no integer network flows. Negative lower flow bounds
are allowed but are unnecessary in the positive example.

Write `F=sum_t F_t` as explicit sparse rational polynomials of total
degree at most four, given by actual monomial lists. A checked supplied
tree decomposition of maximum bag cardinality `p` contains every
complete original factor scope and every original balance-row support,
including all incident nonloop arcs in that row. Every variable appears
in a bag. Let `I>=2` charge the graph, all rows and bounds, integer
encodings, polynomials, decomposition and assignments, and numerical
curvature data and their fixed polynomial verifier.

On the underlying undirected multigraph, let `B` range over cyclic
biconnected edge blocks; a self-loop is its own rank-one block. Bridges
belong to none. Put

\[
 r_B=|E_B|-|V_B|+1,\qquad
 R=\max\bigl(\{1\}\cup\{r_B:B\text{ cyclic}\}\bigr).                                   \tag{LC2}
\]

These are ambient graph ranks, even if capacities reduce the feasible
dimension. No deletion of fixed arcs is silently used to improve them.
Rows of the incidence matrix restricted to `E_B` are denoted `A_B`.
A rational `L>0` has a sound fixed polynomial-time certificate that,
throughout the **full original continuous enclosing box**, including
fractional native integer coordinates,

\[
 w^T\nabla^2_{E_BE_B}F(v)w\le L\|w\|^2\quad(w\in\ker A_B),
 \qquad \partial_{ii}F(v)\le L\quad\hbox{for each }z_i.       \tag{LC3}
\]

The kernel is the original block circulation space. Naive diagonal
curvature alone does not certify (LC3). A conservative full principal
Hessian interval row-sum scan on the original box is one polynomial
verifier at degree four. Tighter directional certificates are allowed
only with their sound fixed polynomial verifier and all data charged.
For quadratics, exact rational projection and semidefinite matrix tests
give another concrete verifier. There is no global nonconvex flow oracle.

If `X` is nonempty, let `f*=min_X F`, `S=argmin_X F`, and assume for
the runtime guarantee that

\[
 a=\max_i|\pi_i S|<\infty,\qquad
 F(v)-f^*\ge g\operatorname{dist}(v,S)^2\quad(v\in X),\ g>0,
 \qquad\kappa=\max\{1,L/g\}.                               \tag{LC4}
\]

Projections include original arcs and native integer coordinates.
All distances use the original physical Euclidean metric. Neither
`a,g,S`, optimal coordinate values nor their separation are supplied.
The zero-coordinate case is evaluated directly, with `a=1`.

**Candidate theorem LC.** Under LC1--LC4 there is a deterministic
algorithm returning, for integer `q>=0`, an original-feasible rational
`vhat`, rational `beta` and original-domain replay certificate with

\[
 \beta\le f^*\le F(\hat v),\qquad F(\hat v)-\beta\le2^{-q},
 \qquad\text{work, output size and replay work}
 \le f(p,R,a,\lceil\kappa\rceil)(I+q+1)^C.                  \tag{LC5}
\]

The function is computable and `C` is absolute for this fixed degree-four
encoding and fixed curvature verifier. Empty original domains have a
polynomial-bit LP/native-interval infeasibility certificate. Returned
lower certificates do not trust LC4. Only eventual success and the
parameterized bound use it. The theorem is an application of the reviewed
affine engine after the fully charged reduction proved below.

## 3. Fixed-injection circulation decomposition and path reduction

First test `Ax=b, ell<=x<=u` by rational LP. If feasible, obtain one
rational **feasible reference flow** `v`. Its encoding is polynomial
in `I`. This LP optimizes no nonlinear objective. An isolated vertex
with nonzero injection is infeasible and is handled by this test.

For every other feasible flow, `x-v` has **zero node injection**.
The familiar fundamental-cycle basis proves that it vanishes on every
bridge and restricts to an independent circulation on every cyclic
biconnected block. Each fundamental cycle lies in one such block;
subtracting all chord coordinates leaves a forest circulation, which
is zero by leaf elimination. Conversely independent block circulations,
extended by zero, add to a global circulation. Thus

\[
 x_e=v_e\quad(e\hbox{ bridge}),\qquad
 x_{E_B}=v_{E_B}+h_B,\quad A_Bh_B=0                         \tag{LC6}
\]

is an exact product decomposition of feasibility, with the original
arc bounds on each `h_B`. At articulation vertices each block deviation
has zero incidence on its own, so no variable block-injection exchange
is present. This is exactly where the fixed `b` premise is used.
It would be incorrect to apply this proof unchanged when injections
depend on retained variables or integer decisions.

In a cyclic block of rank at least two, suppress maximal paths whose
internal vertices have degree two **within that block**. Fix a traversal
orientation for each path `P`. At its arcs let `epsilon_e=+1` or `-1`
compare the original arc orientation with that traversal. Circulation
balance at the internal vertices gives a common signed deviation

\[
 x_e=v_e+\epsilon_e t_P\quad(e\in P),\qquad
 L_P=\max_{e\in P}l'_e,\quad U_P=\min_{e\in P}u'_e,         \tag{LC7}
\]

where `[l'_e,u'_e]=[ell_e-v_e,u_e-v_e]` for `epsilon_e=1`
and `[v_e-u_e,v_e-ell_e]` for `epsilon_e=-1`.
The chosen feasible reference implies `L_P<=0<=U_P`.
Core-vertex balance says exactly that the path deviations `t` form a
circulation of the suppressed core graph. A rank-one block is one
undirected cycle, including two parallel edges or a self-loop; represent
the full traversal by one core loop and one path variable.

For rank `r_B>=2`, the core is connected and has minimum degree three,
with loops counted twice. If it has `n_B` vertices and `k_B` paths,
then `2k_B>=3n_B` and `r_B=k_B-n_B+1`. Hence

\[
 n_B\le2r_B-2,\qquad k_B\le3r_B-3\quad(r_B\ge2),\qquad
 k_B=1\quad(r_B=1),\qquad k_B\le3R.                        \tag{LC8}
\]

This graph compression and its linear-time combinatorial construction
already appear in the network--simplex source. Building rational interval
offsets and testing incidence identities has polynomial bit cost here.

## 4. Multiplicity weighting preserves the original metric

Let `m_P=|P|>=1`. Choose the smallest dyadic power `d_P=2^s` satisfying
`d_P^2>=m_P`. Exact integer comparisons give

\[
                  m_P\le d_P^2<4m_P.                       \tag{LC9}
\]

Define `y_P=d_P t_P`. The reduced domain has continuous coordinates `y`
and the original native integers `z`, with

\[
 d_PL_P\le y_P\le d_PU_P,\qquad
 \widehat A_B\operatorname{diag}(d_P^{-1})y_B=0
                         \quad\hbox{for each block }B.       \tag{LC10}
\]

Here `widehat A_B` is the core incidence matrix. It has zero column for
the rank-one loop, so there is no equality for a one-path cycle.
The lift `T` reconstructs original flows by

\[
       x_e=v_e+\epsilon_e y_P/d_P\ (e\in P),\qquad
       x_e=v_e\ (e\hbox{ bridge}),\qquad z=z.                \tag{LC11}
\]

LC6--LC7 prove that this is an affine bijection between the reduced and
original native domains. Importantly, **every point of the reduced
enclosing coordinate box**, even one violating its core balances,
maps into the original enclosing coordinate box: LC7 intersects every
original arc's bound before making the reduced interval.

For any two reduced vectors, offsets cancel and path supports are
disjoint. Including the unchanged integer coordinates gives

\[
 \|T(u)-T(w)\|^2
   =\sum_P(m_P/d_P^2)(u_P-w_P)^2+\|u_z-w_z\|^2,
 \qquad \tfrac14\|u-w\|^2\le\|T(u)-T(w)\|^2\le\|u-w\|^2.
                                                                    \tag{LC12}
\]

The same inequalities hold for distances to corresponding optimal sets
by taking infima over the bijection. Thus original growth transfers
with `g_reduced=g/4`. This comparison keeps original path multiplicities;
it does not replace original distance by distance on an arbitrary
unweighted cycle basis.

Every reduced `y_P` is an invertible affine function of one representative
original arc coordinate. Therefore its optimal projection count is
exactly that representative's count, at most `a`. Integer projections
are unchanged. No union of all optimal levels, product `a^R`, or list
of full optimizers is introduced.

For a feasible core direction `w_B`, its lift is a circulation supported
on original block `B`. The lifted Hessian quadratic form, chain rule
and LC3 give

\[
 w_B^T\nabla^2_{y_By_B}(F\circ T)\,w_B
 \le L\sum_{P\subseteq B}(m_P/d_P^2)w_P^2\le L\|w_B\|^2.
                                                                    \tag{LC13}
\]

This is valid throughout the full reduced enclosing box by the box
mapping observation above. The integer diagonal bounds are unchanged.
If the new equality graph splits within a core, extend a component
direction by zero; it remains a core circulation, so the same bound
holds for every actual affine-engine component. Consequently the
accepted reduced curvature can be `L`, its growth is at least `g/4`,
and its condition parameter is at most `4kappa`.

A fixed sound verifier checks the original LC3 evidence, topology,
lift identities, bound intersections and LC9, and then uses this exact
chain-rule certificate. All original evidence remains charged in the
reduced input. No tighter original curvature is inferred from compression.

## 5. Factor scopes, occurrence subtrees and explicit quartics

In each original decomposition bag replace any arc in cyclic block `B`
by **all** its `k_B` path variables; delete fixed bridge coordinates;
keep every native integer coordinate. Duplicate path variables are
removed within a bag. The resulting cardinality is at most `3Rp`.

For a nonloop cyclic block, the union of original bag subtrees of its
arcs is connected: every original balance row has a containing bag
which joins the subtrees of all incident nonloop arcs of that block,
and its edge--vertex incidence graph is connected. A self-loop block
has one arc and already has a connected occurrence subtree. Thus all
path variables of a block occur on a connected union of bags after this
replacement. Native integer occurrence subtrees do not change. The new
bags therefore satisfy running intersection.

Every new core balance row is contained in any bag touching its block.
Every original factor retains its containing home bag after substitution.
This proves a valid decomposition for the reduced problem with

\[
             p'\le3Rp,\quad d'\le\max\bigl(\{1\}\cup\{k_B:B\text{ cyclic}\}\bigr)\le3R.          \tag{LC14}
\]

There are no equality links between different cores or to the integers.
This uses the **block** occurrence union, not the false general assertion
that an arbitrary grouping of distant variables preserves treewidth.
The proof charges the enlarged bags explicitly, even if an original
factor uses just one arc of a long block.

Substitute LC11 into each original polynomial explicitly. A monomial
of total degree at most four expands into at most `2^4=16` terms:
each original scalar is replaced by a constant plus one scaled path
coordinate, or is kept as its integer coordinate. Powers are expanded
by ordinary binomial arithmetic and equal monomials collected. Constants
from fixed bridges are evaluated exactly. Rational offsets and dyadic
scales have polynomial encoding length. All new coefficients, factors,
scope lists and decomposition bags have fixed polynomial total size in
`I`; no symbolic dense nullspace substitution is used.

The degree restriction is deliberate. For an unbounded charged degree
`D`, this explicit expansion may have `2^D` terms. A compact affine
composition evaluator could avoid expansion, but requires a separate
representation/engine interface proof. The present theorem does not
silently invoke it, does not charge `I^D` as a fixed polynomial, and
does not claim the unrestricted-degree guarantee of the affine source.

## 6. Applying the reviewed engine and returning original certificates

The reduced instance is exactly in the current affine engine's native
class: rational affine equalities within continuous blocks, independent
native integer intervals, explicit degree-four rational factors, supplied
valid bags, and a fixed sound curvature certificate. Sections 4--5 give
finite projection count at most `a`, growth at least `g/4`, curvature
`L`, `p'<=3Rp` and `d'<=3R`. The expanded input length is a fixed
polynomial in `I`, including all verification evidence. Applying A4
therefore gives LC5 with an absolute input exponent. Neither a factor
of network size in conditioning nor a network-size base raised to `R`
is hidden in that invocation.

This application imports the affine engine's actual vertex enumeration,
separated recovery, scalar-cell min-marginals, invalid-trial caps,
determinant-batch denominators and all-qualifying-cell replay. It does
not enumerate the vertices of the original large flow polytope. A core
has at most `3R` coordinates, so all vertex/state work stays in the
engine's stated parameter factor. Large integer intervals outside
balances remain native intervals, with their existing integer accounting.

The output lift evaluates LC11 for every original arc and keeps the
computed native integer values. It uses only rational arithmetic and
has polynomial encoding size beyond the reduced output. It is exactly
balanced and meets every original bound, with the same rational
objective and lower value `beta` as the reduced problem.

The original-domain replay consists of:

1. the original data and feasible reference flow;
2. the cyclic-block/path partition, orientations, representative arcs,
   path bound intersections, dyadic scales and reduced core rows;
3. the original-to-reduced factor identities and enlarged decomposition;
4. the complete reduced affine-engine certificate and lifted output.

The checker verifies incidence/graph structure and balance identities,
the path multiplicities and bound equivalence, all degree-four polynomial
identities and scopes, and the affine engine's complete original-reduced
domain replay. The affine bijection then transfers its lower bound to
**every** original feasible flow/integer point. Correctness does not
trust a growth certificate, parameter guesses, optimal anchors or the
nonlinear recovery trajectory. Construction and replay pay every original
arc, row, factor and output coordinate; suppressing a path does not erase
its input or reconstruction cost.

For forests there are no cyclic blocks and every flow is fixed by the
reference. The theorem reduces to the original integer product-box
engine, or direct evaluation when there are no integer variables.
Rank-one blocks, parallel cycles, original loops, singleton path intervals,
capacities forcing smaller affine dimension and disconnected graphs are
included. None changes the graph-rank upper bound used above.

## 7. Long cycles and why unweighted suppression loses conditioning

**Nonconvex irrational scope example.** Let one consistently oriented
cycle have `m>=3` arcs, bounds `[0,2]`, zero injections and

\[
                         F(x)=\sum_{e=1}^m(x_e^2-2)^2.      \tag{LC15}
\]

Every feasible flow is `x=t 1`, `0<=t<=2`. The unique optimizer has
`t=sqrt(2)`, so `a=1`, and
`F=m(t-sqrt(2))^2(t+sqrt(2))^2>=2 dist(x,S)^2`.
The original full-box diagonal Hessian is at most 40 and is negative
at zero, so `L=40,g=2,kappa<=20` are valid independently of `m`.
The original balance/factor graph is a cycle, with bags of size at most
three. Its single equality component has size `m`, but `R=1` and
the compressed problem has one scaled path variable. This is a genuine
nonconvex quartic with an irrational optimum, while its displayed
sum-of-squares structure makes it easy; it is a scope example, not a
benchmark or an advantage over direct scalar reduction.

**Actual unweighted distortion.** Take a theta graph with three paths
between two vertices, of lengths `N,1,1`, oriented so their signed
circulation deviations satisfy `t_1=t_2+t_3`. Allow a neighborhood of
zero by symmetric finite bounds, and let `F(x)=sum_e x_e^2`.
Originally `L=2,g=1,kappa=2`, and the unique optimum is zero.
After unweighted suppression the objective and physical metric are
`N t_1^2+t_2^2+t_3^2`. In the unweighted three-coordinate metric, the
direction `(0,1,-1)` has Rayleigh quotient one, whereas `(2,1,1)`
has quotient `(4N+2)/6`. Thus the largest valid uniform growth
constant is one and the necessary tangent upper curvature grows with
`N`. Its condition ratio is at least `(4N+2)/3` for this unweighted
engine contract. Taking `d_1` near `sqrt(N)` and `d_2=d_3=1` gives
LC12--LC13 and removes this path-length inflation. This is a metric
counterexample, not an optimization-hardness family; the original
convex QP has a stronger direct polynomial solver baseline.

## 8. Constant-width ladder with exponentially many clipped vertices

**Candidate catalog obstruction.** For `m>=1`, create vertices
`u_0,...,u_m` and `v_0,...,v_m`. There are arcs

- `a_i:u_(i-1)->u_i`, and `b_i:v_i->v_(i-1)` for `1<=i<=m`;
- `r_i:u_i->v_i` for `1<=i<=m`;
- `y:v_0->u_0`.

All injections are zero. Give rung `r_i` bounds `[0,2^-i]` and every
rail/root arc bounds `[0,1]`. Balance forces exactly

\[
 a_i=b_i=\sum_{j=i}^m r_j,\qquad
 y=\sum_{j=1}^m r_j,\qquad 0\le r_i\le2^{-i}.               \tag{LC16}
\]

The rail/root bounds add no restriction, since the total upper sum is
less than one. Thus the original flow polytope is affinely isomorphic
to the `m`-box of rung values. Each of its `2^m` endpoint assignments
is a distinct vertex, and its `y` value is a distinct binary fraction
`sum_i epsilon_i 2^-i`. A vertex of this affine image cannot be written
as a convex combination of other points of the polytope, because its
rung projection is an extreme point of that box.

The graph has degree at most three, cycle rank `m`, and is biconnected
apart from the harmless rank-one smallest case. The balance/factor
primal graph has a path decomposition of bag size at most five: use
`{y,a_1,b_1}`, then bags
`{a_i,b_i,r_i,a_(i+1),b_(i+1)}` for `1<=i<m`, then
`{a_m,b_m,r_m}`. Adjacent bags share just the next rail pair; every
balance row is contained and running intersection holds. With unary
objective

\[
                             F=\sum_{e\in E}x_e^2,          \tag{LC17}
\]

the original unique optimum is zero, `a=1`, `g=1`, `L=2` and
`kappa=2`. The input has polynomial bit length, including the rung
denominators whose total encoding is `O(m^2)`.

At the initial common mesh `h=1` with source center zero, every scalar
grid consists of its original endpoints. There is one product cell:
the whole original box. Clipping it by the exact network equalities
gives the flow polytope above. Therefore an explicit catalog containing
**all** clipped-cell vertices, or all their exact separator-root flow
values, contains at least `2^m` entries despite `p<=5,a=1,kappa=2`.
Even the rail-pair separator near the root carries `2^m` distinct
physical flow values.

Adding finitely many graded planes does not fix a catalog that still
lists every clipped vertex of a cover of the **full original** domain.
Every original extreme point lies in at least one covering product cell
and remains extreme in its intersection with the flow polytope: a
nontrivial convex representation there would also be one in the original
polytope. Thus the union of all these cell-vertex catalogs still contains
the same `2^m` distinct root values. This statement does not apply after
a different valid certificate has already excluded noncompetitive regions.

This disproves a polynomial catalog bound based only on bag size,
finite original projections and original conditioning for that specific
representation. It does not prove that every feasible rounding,
relaxation, implicit message or nonconvex decomposition algorithm needs
exponential work. LC17 is an elementary convex QP and is solved directly
in polynomial time; one can certify its optimum by nonnegativity. The
point is the cost of retaining all exact clipped vertices, not hardness.
The bounded-rank positive result is consistent with the obstruction:
here the single cyclic block has rank `R=m`.

## 9. Scope, evidence and review requirements

Fixed injections, continuous network flows, independent outside integers,
bounded maximum cyclic-block rank, finite optimal projections and
original growth are substantive premises. Large series-parallel blocks
can have unbounded cycle rank; graphwidth alone is insufficient for this
reduction. Endogenous balances, integer network feasibility, arbitrary
uncharged degree and generic mixed recourse are not covered. Direct
convex flow/QP and separable convex resource algorithms remain stronger
baselines on their own classes. This theorem addresses conditioned
nonconvex degree-four optimization and the explicit original replay.

The owned exact diagnostics test path metrics and their dyadic scaling,
theta conditioning, balances and every enumerated ladder corner on
small instances, source-grid endpoint behavior, degree-four expansion
and integer coordinates outside balances. Finite checks are not proofs,
CI, benchmarks or a general optimization implementation. Exact commands,
outputs, source hashes and inspected passages are in the check directory.

Two later independent non-author full reviews must each cover LC1--LC17,
every original-metric and curvature transfer, fixed-injection factorization,
all graph edge cases, subtree/width and degree-four input-size arguments,
the exact accepted affine-engine interface, replay and all examples.
The representation obstruction must retain its explicit-catalog scope.
