# Ordered local guards with network constraints and exact global certificates

2026-10-27. **Author candidate; zero of two required independent non-author
full reviews.** Every statement, construction, example and complexity claim
below requires both later reviews. The parent and supporting source, network
and lattice researchers supplied author input; none is a formal reviewer.
Only repository sources were used. The [check record](../checks/structured_guard_decomposition/README.md)
records source identities and targeted commands. No literature priority,
solver-speed or application-prevalence claim is made.

The useful restriction is on a cluster's **whole menu**: all its guards and
affine costs use the same assigned master coordinate. Different coordinates
can still interact through a dense convex submodular quadratic and through
network difference constraints. The construction below compiles each local
menu into ordered intervals and points, and the network into implications
between their thresholds. Submodular minimization on that finite domain
uses exact convex-QP values, without enumerating its product of states.
Continuous optimal values can lie strictly inside the compiled intervals.

The lattice and convex-optimization principles are classical. The proposed
increment is the explicit compiler for arbitrary closed local guards,
including modes available only at a point, the network compatibility
compiler, and a polynomial original-model certificate. This does not claim
that ordinary arrangements, endpoint rounding or finite-width DP are new.

## 1. Original model and candidate theorem

There are continuous master coordinates \(x\in\mathbb R^n\), with explicit
nonempty rational bounds \(L_i\le x_i\le U_i\). The master core is

\[
 C=\{x:L_i\le x_i\le U_i,\quad x_i\le x_j+d_{ji}
                          \text{ for every listed arc }j\to i\}. \tag{SGD1}
\]

The arc offsets are rational of either sign. Opposite arcs allow equalities;
singleton bounds and lower-dimensional cores are permitted. No other
physical coupling constraints are assumed. The common objective is

\[
 \psi(x)=\tfrac12x^THx+b^Tx+c,\qquad H=H^T\succeq0,
                              \quad H_{ij}\le0\ (i\ne j).   \tag{SGD2}
\]

These matrix conditions are checked by exact rational linear algebra.
The matrix and graph may be dense. Neither rank nor graph width is a
complexity parameter.

Every independent cluster \(j\) is assigned one coordinate \(i(j)\).
Its finite explicit menu \(A_j\) has labels \(a\), each with guard

\[
 P_{ja}=\{x\in C:\alpha_{ja,h}x_{i(j)}+\beta_{ja,h}\le0
                                    \text{ for every listed }h\}
\]

and cost \(q_{ja}(x)=p_{ja}x_{i(j)}+r_{ja}\), with rational data.
There may be multiple clusters on one coordinate and arbitrarily many labels.
Zero-row guards, empty individual guards and singleton guards are allowed.
Any one available label per cluster at the same \(x\) is original feasible;
there are no additional label constraints or shared private resources. The
direct model takes these labels as native decisions and has no private
recourse oracle. Its objective is

\[
 f^*=\min\left\{\psi(x)+\sum_jq_{j,a_j}(x):x\in C,
                                      x\in P_{j,a_j}\ \forall j\right\}.
                                                               \tag{SGD3}
\]

Input length \(I\) includes all bounds, arcs, matrix entries, labels, guard
rows, costs and indices. All menus and rows are actually listed. Original
feasibility uses the exact weak inequalities. Compactness and the finite
label menus give attainment whenever SGD3 is feasible.

**Candidate theorem SGD.** There is an algorithm that detects infeasibility
or returns an exact rational original-feasible optimizer, exact value, and
an original-model certificate. Production, output size and certificate
checking have bit cost \((I+1)^C\), for an absolute constant \(C\).
The conclusion uses exact rational convex-QP and strong oracle-LP algorithms
with their polynomial bit costs; it is not a strongly polynomial operation
count. There is no dependence on accuracy, growth, a mode gap, the number
of full label tuples, guard rank, or a tree decomposition.

An optional original private completion is covered only under the explicit
finite-label contract in Section 9. Arbitrary private nonlinear solves are
not provided by the theorem.

## 2. Compile complete local regimes, including their point faces

Intersect each label's scalar guard rows with \([L_i,U_i]\). Exact rational
division and comparisons give a closed interval, a singleton, or an empty
set. Constant contradictory rows give empty labels. Retain their identities
as unavailable; they must not make a different cluster disappear.

For coordinate \(i\), collect its original bounds, every nonempty label
interval endpoint, and every root of a nonconstant difference between two
affine costs in the **same** cluster assigned to \(i\), when the root lies
in \([L_i,U_i]\). Constant comparisons have a checked fixed sign. Sort and
deduplicate the rational points. They partition the scalar domain into
point strata and open intervals between consecutive points. If the bounds
coincide, there is just one point stratum.

Within a stratum every original guard's truth value and every within-cluster
cost comparison have constant signs. Test its rational midpoint, or its
single point. Discard the stratum if any assigned cluster has no available
label. Otherwise, choose each cluster's cheapest available label, with a
fixed input tie rule. Store those native labels and their aggregate affine
cost \(a_{is}x_i+b_{is}\). Let \(J_{is}=[l_i(s),u_i(s)]\) be the
**closure** of this stratum, indexed in increasing numerical order by
\(s=0,\ldots,T_i-1\). If no stratum survives, the original model is
infeasible.

The surviving ranges satisfy

\[
 u_i(s)\le l_i(t)\quad(s<t),\qquad
 l_i(s),u_i(s)\text{ are nondecreasing in }s.                \tag{SGD4}
\]

Adjacent ranges can share an endpoint. Different ranges can therefore give
different labels and costs at the same physical endpoint. A point-only
cheap label has its own state and is never inferred from its neighboring
open intervals.

**Lemma SGD-L (local closure validity and size).** Every label selected on
a retained stratum remains original available on its entire closed range.
Its stored affine cost is its exact original cost there. The compiler has
polynomial size and bit cost.

**Proof.** Selected guards are closed scalar intervals. Containing a point
stratum or every point of an open interval implies that they contain its
closure inside the original bounds. If there are \(A\) labels in all,
at most \(2A\) guard endpoints and
\(\sum_j\binom{|A_j|}{2}\) comparison roots are added, besides \(2n\)
original bound occurrences. There are at most twice as many resulting
strata as distinct points, with the evident singleton adjustment. Hence
\(B:=\sum_iT_i\) is polynomial in \(I\), for example
\(B=O(n+A+\sum_j|A_j|^2)\). All endpoints and roots have polynomial bit
length. Direct scans of the explicit menus and guard rows suffice; no joint
mode assignment is enumerated. ∎

A selected affine extension need not be the cheapest original cost at a
boundary: a cheaper point-only mode can appear there. The proof uses
validity of selected labels on closures and coverage of the original strata
separately, as in the guarded closure-minimum construction.

## 3. Network compatibility without infeasible QP queries

Use the directed arc convention in SGD1. Compute shortest-path distances
\(D_{ji}\) from \(j\) to \(i\), with unreachable pairs \(+\infty\)
and \(D_{ii}=0\). A negative directed cycle proves infeasibility. Suppose
there is none. The original coordinate bounds need not be included as arcs;
they are already contained in every compiled range.

**Lemma SGD-N (box compatibility).** A tuple of retained states \(s\)
has \(C\cap\prod_iJ_{i,s_i}\ne\varnothing\) exactly when

\[
 l_i(s_i)\le u_j(s_j)+D_{ji}
                           \quad\text{for every finite }D_{ji}. \tag{SGD5}
\]

If these tests hold, a rational witness is

\[
 x_i=\min_{j:D_{ji}<\infty}\{u_j(s_j)+D_{ji}\}.             \tag{SGD6}
\]

**Proof.** Every original path gives its implied difference inequality, so
SGD5 is necessary. In SGD6, the \(j=i\) term gives \(x_i\le u_i(s_i)\),
and SGD5 gives \(x_i\ge l_i(s_i)\). For an original arc \(a\to b\),
shortest-path triangle inequalities give
\(x_b\le\min_j(u_j(s_j)+D_{ja}+d_{ab})=x_a+d_{ab}\), where
unreachable terms are omitted. A finite minimizing term for \(x_a\)
exists because \(D_{aa}=0\), and extending that path proves the inequality
even if some other terms are unreachable. Thus every constraint holds. ∎

For finite \(D_{ji}\) and each state level \(a\) of coordinate \(i\),
define

\[
 t_{ij}(a)=\min\{b\in\{0,\ldots,T_j-1\}:u_j(b)\ge l_i(a)-D_{ji}\},
                                                               \tag{SGD7}
\]

using the sentinel \(T_j\) if the set is empty. The function is
nondecreasing in \(a\). By SGD4--SGD5, compatibility is equivalent to

\[
                 (s_i\ge a)\Longrightarrow(s_j\ge t_{ij}(a))
                    \quad\text{for all such }i,j,a.          \tag{SGD8}
\]

Necessity uses SGD5 at the actual \(s_i\ge a\); conversely take
\(a=s_i\). Include \(a=0\), whose premise is always true.

Introduce threshold bits \(z_{ia}=1\) iff \(s_i\ge a\),
\(a=1,\ldots,T_i-1\), and the usual chain implications
\(z_{i,a+1}\Rightarrow z_{ia}\). A target level zero in SGD8 is trivial;
an impossible target forces the premise false. A premise at level zero
forces its target true, or proves infeasibility if impossible. All other
cases give one implication between threshold bits. There are at most
\(nB\) compatibility implications, plus chain implications.

Compute strongly connected components of this implication graph, propagate
forced truth along implications and forced falsity backwards, and reject a
contradiction. Contract the components and remove all forced components.
If \(d\) components remain, \(d\le\sum_i(T_i-1)\). Orient the resulting
partial order so that a selected component requires all its predecessors.

**Lemma SGD-P (explicit finite domain).** Otherwise the feasible state
tuples are exactly the order ideals of this finite poset, with the forced
bits restored. The empty ideal and the full ideal are feasible. Threshold
decoding gives a unique state tuple for each ideal, and preserves meet and
join as coordinatewise minimum and maximum.

This follows from closure under the implications and the chain-prefix
encoding. SCC contraction enforces equality of all bits in a component.
Forced propagation ensures no remaining selected bit can require a removed
false bit and no removed true bit can require a free bit. Thus every ideal
is feasible and every satisfying assignment is represented. No arbitrary
finite replacement of an infeasible value \(+\infty\) is used.

Shortest paths and these graph operations have polynomial bit cost. A
negative-cycle certificate or the explicit forced implication contradiction
certifies the relevant infeasibility branch. A checker can instead recompute
the same polynomial compiler. Original master-bound infeasibility is also
detected by SGD5--SGD8, even when the unbounded arc system has no negative
cycle.

## 4. Convex closure values form a submodular function

For any feasible state tuple define the attained rational convex-QP value

\[
 V(s)=\min_{x\in C\cap\prod_iJ_{i,s_i}}
       \left\{\psi(x)+\sum_i(a_{i,s_i}x_i+b_{i,s_i})\right\}. \tag{SGD9}
\]

Every query made below corresponds to an ideal of SGD-P, so its domain is
nonempty and bounded. The Hessian is the same positive semidefinite \(H\).
Rational convex-QP algorithms give an exact rational value and optimizer
in polynomial bit time. Section 7 spells out its checkable dual evidence.

**Lemma SGD-V (value submodularity).** For feasible tuples \(s,t\),

\[
                 V(s)+V(t)\ge V(s\wedge t)+V(s\vee t).       \tag{SGD10}
\]

**Proof.** Difference-constraint cores are closed under coordinatewise
minimum and maximum. For a row \(x_i\le x_j+d\), if the smaller
right coordinate comes from \(x\), then the smaller left coordinate is
at most \(x_i\le x_j+d\); the maximum case follows by selecting the
larger left coordinate and bounding its right coordinate by the maximum.
Bounds have the same property.

Let \(x,y\) attain the two closure QPs. SGD4 ensures that whenever
\(s_i<t_i\), \(x_i\le y_i\); their minimum stays with state \(s_i\)
and maximum with \(t_i\). For equal states both values stay in the same
closed interval. Thus physical min/max belong to the meet/join QP domains.
The two affine unary terms on each coordinate have exactly the same sum
before and after this operation. For equal states this uses
\(\min(x_i,y_i)+\max(x_i,y_i)=x_i+y_i\); for unequal states each
value stays with its own affine regime, including ties at a shared boundary.

Finally SGD2 gives
\(\psi(x)+\psi(y)\ge\psi(x\wedge y)+\psi(x\vee y)\).
The diagonal and linear terms cancel coordinatewise, and each off-diagonal
term has the stated inequality because its coefficient is nonpositive.
Evaluating at the two feasible min/max points gives SGD10. ∎

This is a concrete application of classical submodular partial minimization.
Convexity makes the value queries efficient; it is not needed for the
min/max inequality itself.

**Lemma SGD-E (original global value).** The minimum of SGD9 over its
feasible state domain equals the original value SGD3.

Every closure optimizer with its stored labels is original feasible by
SGD-L, so \(f^*\le V(s)\). Conversely any original feasible point lies
in one original scalar stratum per coordinate. Those strata are retained;
their selected labels are individually cheapest there. Its state tuple is
network compatible, and its selected-label cost is no larger than its
original label cost. Its closure QP is no larger still. Apply this to an
original optimum to obtain the reverse inequality. The reconstructed
closure optimizer need not lie in the open stratum whose labels it uses;
closed-guard validity is sufficient.

## 5. Exact production on the explicit poset

Write \(F(S)=V(s(S))\) for ideals \(S\) of the \(d\)-element poset,
and \(F_0=F(\varnothing)\). For any compatible total order \(\pi\),
its prefixes \(S_0=\varnothing,S_1,\ldots,S_d\) are ideals. Define

\[
                 w^\pi_{\pi(h)}=F(S_h)-F(S_{h-1}).          \tag{SGD11}
\]

**Lemma SGD-G (greedy lower functions).** For every ideal \(S\),
\(w^\pi(S)\le F(S)-F_0\). Indeed, insert the elements of \(S\) in
their order in \(\pi\). Every predecessor is already present. The
submodular diminishing-returns inequality compares each selected-prefix
marginal with the marginal at the larger full prefix. Summing the latter
marginals over \(S\) gives the stated lower bound by telescoping the
selected-prefix marginals. The proof uses ideals only, not unsupported
values at arbitrary Boolean subsets.

Let

\[
 Q=\{\rho\in[0,1]^d:\rho_u\le\rho_v
                                  \text{ for every implication }u\Rightarrow v\}.
\]

For \(\rho\in Q\), sort its entries in decreasing order, breaking ties
compatibly with the poset. Every threshold set
\(S_\tau=\{u:\rho_u\ge\tau\}\), outside finitely many ties, is an ideal.
The sorted compatible greedy order satisfies

\[
 F_0+(w^\pi)^T\rho
       =\int_0^1 F(S_\tau)\,d\tau
       =F_0+\max_{\sigma\text{ compatible}}(w^\sigma)^T\rho. \tag{SGD12}
\]

The first equality is telescoping. For the second, apply SGD-G to every
threshold ideal and integrate; the sorted order attains equality.
Consequently the right side is a convex piecewise-linear function on \(Q\).
Its minimum equals \(\min F\): every integral ideal vector gives its
value, while the displayed integral is an average of ideal values.

Solve the rational LP

\[
 \min\eta:\quad \rho\in Q,\qquad
       \eta\ge F_0+(w^\pi)^T\rho
                          \text{ for all compatible total orders }\pi. \tag{SGD13}
\]

Its strong separation oracle first checks the explicit order-polytope
inequalities. On \(Q\), the sorted order and its \(d+1\) exact QP
queries give the most violated greedy row by SGD12. Rational oracle-LP
algorithms therefore produce an exact optimum in polynomial bit time,
with the coefficient-height bounds in Section 7. This invokes the exact
separation/optimization and oracle-dual extraction results of GLS, rather
than assuming that an unspecified cutting-plane heuristic terminates.

An optimal \(\rho\) supplies an actual minimizing ideal: evaluate its
sorted chain prefixes and take a prefix of minimum value, including the
empty prefix. SGD12 makes their weighted average optimal, and at least
one has that optimal value. In particular, a minimizing modular ideal of
a dual greedy combination is **not** used as a substitute for this step.

Oracle dual extraction for SGD13 gives a convex combination
\(\bar w=\sum_{h=1}^{q}\lambda_h w^{\pi_h}\),
\(\lambda_h\ge0,\sum_h\lambda_h=1\), such that

\[
       \min F=F_0+\min_{S\text{ ideal}}\bar w(S).            \tag{SGD14}
\]

The weights sum to one by the epigraph coordinate of SGD13. LP duality on
the explicit \(Q\) gives the remaining minimum. A basic dual solution has
at most \(d+1\) positive greedy weights (the LP has \(d+1\) variables),
or an algorithmic Carathéodory compression in \(\mathbb R^d\) preserves
\(\bar w\) with that support. This is polynomial certificate production,
not just existence of a short unproduced combination.

## 6. A certificate checked without optimization

For a rational vector \(\bar w\), encode modular ideal minimization as a
minimum cut. Give node \(u\) unary arcs \(u\to\mathsf t\) of capacity
\(\max(\bar w_u,0)\) and \(\mathsf s\to u\) of capacity
\(\max(-\bar w_u,0)\). For every implication \(u\Rightarrow v\),
add arc \(u\to v\) with capacity
\(M=1+\sum_u|\bar w_u|\). For an ideal \(S\), the cut whose source
side is \(\{\mathsf s\}\cup S\) has

\[
 \bar w(S)=\sum_u\min(0,\bar w_u)+\operatorname{cap}(S).    \tag{SGD15}
\]

The empty ideal has cut capacity below \(M\), whereas an invalid source
set cuts an implication arc of capacity \(M\). Thus a minimum cut is an
ideal and computes the modular minimum exactly. Standard rational max
flow yields a feasible flow and a cut of equal value in polynomial bit
time. This cut construction is classical minimum-weight closure.

A replay contains:

- the original data, the complete scalar compiler and its selected native
  labels, shortest-path closure, threshold implications and SCC/forced map;
- at most \(d+1\) compatible total orders, rational convex weights and
  their chain-QP values, each with rational primal/KKT certificates;
- the resulting \(\bar w\), a feasible flow in the network above, and
  an original feasible optimizer with its stored labels and objective.

The checker recomputes the polynomial compilers and checks SGD2. A queried
QP is \(\frac12x^THx+g^Tx+q\) subject to \(Ax\le b\). It verifies
\(Ax\le b\), multipliers \(\mu\ge0\), stationarity
\(Hx+g+A^T\mu=0\), and
\(\mu_l(A_lx-b_l)=0\) for every row. These conditions prove exact global
QP optimality by convexity, including singular Hessians, singleton ranges
and lower-dimensional feasible sets. No Slater condition is required for
polyhedral normal-cone optimality.

It then forms the greedy vectors and convex combination and checks all
flow capacities and conservation equations. If the flow value is \(v\),
weak duality and SGD-G/SGD15 prove the original global lower bound

\[
              \beta=F_0+\sum_u\min(0,\bar w_u)+v.            \tag{SGD16}
\]

Finally it checks original constraints, selected-label guards and costs at
the reported point and verifies its objective equals \(\beta\).
This proves exact original optimality by SGD-E. A matching modular cut may
also be recorded, but is not needed for validity when the feasible flow
and original objective already attain equality. There is no replay
enumeration of all label tuples, all state tuples or all arrangements.

If \(d=0\), there is one compatible state tuple and one exact QP; the
orders, mixture and flow can be omitted. If \(n=0\), every original
guard and cost is constant, so direct per-cluster availability/minimum
checking handles the singleton master domain. Empty local menus are
infeasible input cases. All these branches have polynomial certificates.

## 7. Bit cost and original continuous output

Scalar roots and interval endpoints are ratios of explicit rational guard
or comparison coefficients. Polynomially many additions, multiplications,
divisions and exact sorts give polynomial bit lengths. Aggregated unary
coefficients sum explicit input terms; denominator products have polynomial
total bit length. Shortest paths can use simple paths when no negative
cycle exists; each distance is a sum of at most \(n-1\) arc weights.
The state count, implication graph and all QP data have polynomial encoding
length in \(I\).

Each feasible rational convex QP has an exact rational optimizer and value
of polynomial height, with exact polynomial-bit production. Rational KKT
multipliers of polynomial height exist as well: after fixing a supporting
active row set, primal feasibility and stationarity are a rational linear
system with nonnegative multipliers. A polynomial-height feasible solution
exists by standard rational-polyhedron bounds; the active-set determinant
argument is also the classical convex-QP height proof. This statement does
not suggest enumerating active sets to produce the optimizer.

Thus every coefficient in SGD11--SGD13 has polynomial bit length, uniformly
over the exponentially many potential orders. Strong separation costs
\(d+1\) polynomial-bit QP solves plus sorting and graph checks. The
well-described rational LP and oracle-dual extraction theorems give a
polynomial number of such calls and polynomial-height dual weights.
The final certificate uses at most \(O(d^2+1)\) QP witnesses, polynomial
network data and one rational original optimizer. All flow arithmetic and
KKT/identity checks have polynomial bit cost. This proves theorem SGD's
absolute unspecified exponent \(C\), without an input power depending on
rank, width or a menu-size parameter.

This output retains continuous master decisions and their actual values.
The finite states identify feasible intervals and affine label choices;
they are not a discretization of physical coordinates. No optimal-coordinate
separation, growth promise, reciprocal accuracy factor or exact-real oracle
is hidden in the argument.

## 8. Scope examples and necessary distinctions

**Interior activation example.** Let \(0\le x_1,x_2\le2\), with network
constraints \(x_1\le x_2\le x_1+1\), and
\(\psi=(x_1-3/2)^2+(x_2-3/2)^2+(x_1-x_2)^2\).
Each coordinate has an off label guarded by \(x_i=0\), cost zero, and
an active label guarded by \(1\le x_i\le2\), cost \(1/8\).
Both active coordinates have unique optimum \((3/2,3/2)\), cost \(1/4\).
All off costs \(9/2\). The only feasible mixed state has
\((x_1,x_2)=(0,1)\), cost \(29/8\); the opposite mixed state violates
\(x_1\le x_2\). Hence the original optimum is the continuous interior
point \((3/2,3/2)\), outside all guard endpoint sets \(\{0,1,2\}\).
The theorem computes it through a convex closure QP.

**Point-only example.** On \([0,2]\), let
\(\psi=(x-3/2)^2\), with a universally available zero-cost label and
a label of cost \(-1\) guarded by \(x=1\). The optimum is \(-3/4\)
at the point-only label. Open-interval states alone would miss it.
The explicit point state and closure validity handle the jump exactly.

Real operating-band models may have more than two intervals, overlapping
labels, affine running costs and multiple local menus per coordinate.
Ramp and lag bounds have the form SGD1; attractive quadratic penalties
\(w_{ij}(x_i-x_j)^2\), \(w_{ij}\ge0\), and convex unary quadratics
have SGD2's sign structure. These are model-scope examples, not benchmark
or prevalence evidence.

The restriction is stronger than saying that each individual guard is
univariate. If a cluster offers alternatives on different coordinates,
its cost is no longer a unary regime function: the guard-rank GR-U
construction already encodes Clique with such menus and zero common cost.
Likewise, general convexity of the common core is insufficient for SGD10.
On singleton states \(x_i\in\{0,1\}\),
\(\psi=(x_1+x_2-1)^2\) gives
\(V(1,0)+V(0,1)=0<2=V(0,0)+V(1,1)\); its cross coefficient is positive.
General resource equalities need not preserve the domain lattice either:
\(x_1+x_2=1\) admits states \((1,0),(0,1)\) but not their meet or join.
Neither arbitrary convex coupling nor flow-balance constraints are included
merely because a network-shaped model name is used.

## 9. Private completions and bounded source comparison

If a label represents original private recourse rather than a native finite
choice, supply a complete explicit label cover and exact affine value on
each scalar guard, plus an actual algorithm returning a rational original feasible
private completion at a rational argument with that cost. Charge its description,
verification, output height and work by a fixed polynomial in the original
input and argument length. Conditional independence must hold at the same
master point, as in the native model. Completeness here means that the
minimum of the available listed affine values equals the original cluster's
global conditional recourse minimum at every original master point; merely
listing some feasible private plans does not establish that equality.
The compiler and all QP value queries
use only those verified affine records; call the completion algorithm on
the final chosen labels, charging every call and its output. This composes
the certificate with the stated contract. Enumerating parametric LP bases
to build such a cover is not supplied for free, and a local private NLP
stationary point supplies neither completeness nor a global affine value.

The closest local sources limit the contribution:

- [Guarded strata](guarded-recourse-strata.md), G1--G4 and G-D, already
  supplies finite guarded labels, explicit remainder/primitive costs and
  the all-face closure-minimum principle. [Adaptive guarded recourse](adaptive-guarded-recourse.md)
  uses a different common-safe-point and repair contract. The present
  compiler needs neither a global arrangement nor a common safe point;
  it restricts whole-menu scopes and the master lattice structure instead.
- [Gómez--Han, local primary text](../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/fulltext.md),
  `[[gomez2025-convex-submodular-minimization-with-indicator]] p.5-7`,
  `p.12-17`, and `p.41`, already gives lattice SFM, Lovász cuts, the Topkis
  partial-minimization theorem and convex-submodular indicator methods.
  Theorems 1--2 cover on/off intervals and a sign lifting; Lemma 1 is the
  general classical principle behind SGD-V. The inspected passages do not
  explicitly give this arbitrary affine-regime and network-compatibility
  compiler. This is a bounded comparison, not an assertion of absence from
  the literature. No strong-polynomial claim from a general oracle model
  is imported into the exact rational-QP bit model here.
- [Bach 2018, local primary text](../../literature/papers/bach2018-efficient-algorithms-for-non-convex/fulltext.md),
  `[[bach2018-efficient-algorithms-for-non-convex]] p.1-5`, already treats
  continuous submodular minimization with isotonic constraints, common
  thresholds, coarea and scalar discretization. SGD's finite regime and
  network compiler avoids a physical accuracy grid for its rational
  piecewise-affine/convex-QP class; it does not replace Bach's general
  continuous-function framework.
- The manuscript's [mixed residual note](../../paper-decomposition-aware/sections/recourse-mixed.tex)
  and [greedy certificate proof](../../paper-decomposition-aware/sections/appendix-recourse-cuts.tex),
  `prop:cr-submod` and `prop:cr-greedy`, already combine submodular partial
  minimization, convex-QP oracles, exact greedy dual production and primal
  verification. Their binary endpoint domain is a strong baseline.
  [Balanced grids](../../paper-decomposition-aware/sections/recourse-balanced.tex),
  `lem:chaincut`, already handles arbitrary unary tables on heterogeneous
  finite grids with a cut. [Concave residuals](../../paper-decomposition-aware/sections/recourse-cuts.tex)
  already use endpoint reduction. Neither endpoint discretization nor a
  new graph-cut mechanism is asserted here; SGD retains positive-curvature
  continuous coordinates, regime closures and an explicit poset domain.
- [Kozlov--Tarasov--Khachiyan, local primary text](../../literature/papers/kozlov1980-the-polynomial-solvability-of-convex/fulltext.md),
  `[[kozlov1980-the-polynomial-solvability-of-convex]] p.1-3`, supplies
  exact polynomial-bit rational convex QP and the active-set height
  argument. [GLS](../../literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md),
  `[[grotschel1988-geometric-algorithms-and-combinatorial-optimization]] p.191-192`
  and `p.198-199`, Theorem 6.4.9 and Lemma 6.5.15, supplies exact strong
  oracle-LP optimization and oracle-dual extraction. Their arithmetic and
  output costs are charged rather than replaced by exact-real calls.

The proposed gain over a full rank arrangement or exhaustive mode list is
an absolute polynomial input exponent for this explicit structured class.
Recognition of the matrix sign/PSD and network/menu restrictions is
effective. Other signed coordinate changes may give further subclasses,
but no automatic sign-switching extension of the difference network is
claimed. No generic constrained MINLP guarantee follows.

## 10. Evidence limits and full-review handoff

[Owned author checks](../checks/structured_guard_decomposition/README.md)
record exact small compilers, closure-QP examples, submodularity, threshold
implication equivalence, forced/SCC cases, greedy/coarea lower functions and
flow identities. Supporting authors' reproduced diagnostics are separately
identified. No finite diagnostic supplies an independent proof review,
universal proof or performance measurement.

Both later independent non-author full reviewers must check every SGD1--SGD16
statement, boundary case, native-label/completion obligation, compiler,
negative example, source comparison, polynomial producer and certificate.
In particular they must check the supported ideal domain, compatible-order
separation, original boundary coverage, exact QP/dual bit costs and optimizer
recovery. All new claims remain candidate. No prior mathematical source,
shared ledger, solver, CI status, commit or publication was changed.
