---
title: 'DC10: Certified pruning for passive mixed-port gas components'
author: 'Independent theory/source-cost investigation'
date: '2026-10-30'
geometry: margin=24mm
fontsize: 10pt
---

# Result and scope

This packet develops a cheap, exact **conditional pruning certificate** and a separate **comparison-envelope certificate** for a connected passive gas component with fixed positive resistances, actual prescribed Dirichlet potentials and fixed injections at every remaining vertex. The pruning certificate bounds a global pressure error using a residual and a rooted forest. It needs no optimization, matrix factorization, Hessian inverse, or lower bound on nonzero flows. Comparison envelopes can also enclose the unique unboxed physical state. Neither certificate returns a rational feasible incumbent.

The contribution is the explicitly proved residual-to-original-bounds pruning contract and its bounded reference checker, not mixed-boundary existence, energy minimization, the comparison principle, or a speed result. No arbitrary-accuracy producer or guaranteed decision at a bound is claimed for these cheap checks. Their usefulness depends on source recognition, an inexpensive candidate, a useful certified margin, and work remaining after native propagation. These gates are presently unproved for both solvers.

Status: `ready_for_code=false`, `report_integration_pending=true`, `native_speed_established=false`. Both prospective production-feature holds remain in force. ROOT owns integration and every later code release. Only this private packet was written. Immutable source reads are pinned to Discopt `8740242d1688072bd9b444cc106a5b2370ccad86`, SCIP `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, and report `f3be14920181387a7ec71b1fa7ee6c6d3438bb25`.

# Complete physical query

Let a connected, loopless oriented multigraph have vertex set $V$, edge set $E$, and incidence matrix $N$ with $+1$ at an edge tail and $-1$ at its head. Parallel edges and either flow sign are allowed. Every edge has a fixed rational resistance $\beta_e>0$ and an original signed flow box $[\ell_e,u_e]$. Every vertex has an original finite potential box $[L_v,U_v]$. For gas, potential means squared absolute pressure; its required nonnegativity must remain in the model map.

A nonempty set $B$ of **actual Dirichlet ports** has prescribed absolute potentials $p_B$. Let $R=V\setminus B$. Every vertex in $R$ has a fixed rational injection $b_v$, including zero injections and fixed Neumann ports. The component equations are

$$N_Rx=b_R,\qquad \beta_ex_e|x_e|=(N^T p)_e,\qquad p|_B=p_B. \tag{1}$$

Boundary net flows $b_B=N_Bx$ are outputs. They are not prescribed, free independent inputs, or zero by default. Their sum with the prescribed injections is zero. Supplying another fixed boundary injection requires an additional constraint and is refused by this query. External rows may restrict the outputs further; they cannot be discarded when declaring a complete model feasible.

There are no compressors, switches, valves, variable diameters, adjustable resistances, non-passive elements, or omitted physical equalities in (1). Variable potential/injection boxes do not count as fixed input data. A certificate at one selected point in such a box cannot prune the entire box. Uncertain resistance extrema belong to OT06 and are outside this packet.

Dictionary vertex IDs must be canonical decimal strings: aliases such as `"0"` and `"00"` are refused before conversion so no physical row can be silently discarded. The bounded checker accepts at most 20 vertices, 40 edges and 256 square-root precision bits. These are explicit fixture limits, not proposed production parameters. It refuses missing roots, disconnected graphs, nonpositive resistances, inconsistent dimensions, unordered boxes and unsupported modes. A one-vertex component and an all-Dirichlet component are admitted without divisions by the number of free vertices.

# Energy signs, existence, uniqueness and gauge

Define $h=N_B^Tp_B$. On the nonempty affine space $N_Rx=b_R$, minimize

$$F(x)=\sum_{e\in E}\frac{\beta_e}{3}|x_e|^3-h^Tx. \tag{2}$$

To see that the affine space is nonempty, root a spanning forest at every vertex in $B$, with one root per tree. Its $|R|$ forest edges give an invertible reduced incidence matrix: eliminate leaves toward their root. Equivalently, $N_R$ has full row rank: if $N_R^Ta=0$, extend $a$ by zero on $B$; the extended vector is constant by connectivity and therefore zero.

For at least one edge, the positive cubic term dominates the linear term as $\|x\|$ grows, so $F$ is coercive. It is strictly convex. It therefore has a unique minimizer $x^*$ on the affine space. Stationarity gives a unique multiplier $p_R^*$ with

$$\beta_ex_e^*|x_e^*|-h_e=(N_R^Tp_R^*)_e.$$

This is exactly (1), with the **minus** sign before $h^Tx$ in (2). Conversely, every state satisfying (1) is stationary and is that minimizer. The resulting potential vector is unique because all prescribed potentials are retained. A common gauge shift would change actual Dirichlet data and is forbidden. With one root its value fixes the usual gauge. In the one-vertex case $p=p_B$, $x$ is empty and $b_B=0$.

The original boxes are deliberately absent from (2). Inserting them changes stationarity through bound multipliers and need not solve (1). They are checked on the physical state or used as **conditional assumptions for pruning**, as explicitly distinguished below.

The classical overlap is substantial: Vuffray--Misra--Chertkov, Theorem 2 and equations (10)--(13), already use fixed terminal potentials and other injections, recover boundary flows, and prove mixed uniqueness by convex energy. Groß et al. retain signed flows, potential laws, and all flow/potential boxes, and provide stronger reductions for their special graph classes. The earlier local mixed-port note supplies an expensive arbitrary-accuracy energy/enclosure route. This packet imports no optimizer or bit-complexity theorem from that note; the proofs below are self-contained finite-certificate arguments.

# Exact inverse law and residual

Write

$$g_e(d)=\operatorname{sgn}(d)\sqrt{|d|/\beta_e},\qquad A(p)=Ng(N^Tp).$$

Then $A_R(p^*)=b_R$. Choose any rational candidate $\phi$ with $\phi_B=p_B$. It need not satisfy balances, be inside the original boxes, or solve an energy problem. Its exact residual is $r=A_R(\phi)-b_R$.

For a nonnegative rational $q=a/b$ and a precision $s\geq0$, set $k=\lfloor\sqrt{a2^{2s}/b}\rfloor$. Integer square root gives

$$k/2^s\leq\sqrt q\leq(k+1)/2^s.$$

An exact rational square is recognized first and returned as a singleton. Negation reverses interval endpoints. All comparisons and arithmetic use exact integers and fractions. Residual terms with identical rational radicands and opposite signs cancel before interval evaluation. This simple cancellation handles the irrational series fixture without claiming general algebraic equality testing. Other radical cancellations may remain unresolved. No decimal approximation is a certificate.

Obtain outward residual intervals $[r_v^-,r_v^+]$ and set

$$\varepsilon=\sum_{v\in R}\max(|r_v^-|,|r_v^+|). \tag{3}$$

Thus $\|r\|_1\leq\varepsilon$. Increased precision only improves a valid interval; exhaustion of the finite budget is a refusal or unresolved outcome, never an inferred sign.

# Conditional global residual bound

Here the original potential boxes are assumptions on **any putative bounded physical state**, not a proved enclosure of the unboxed state. For each edge $e=(t,h)$ set

$$D_e=\max\{|L_t-U_h|,|U_t-L_h|,|\phi_t-\phi_h|\}.$$

Choose any positive rational $M_e$ with $\beta_eM_e^2\geq D_e$. The checker uses the maximum of 1 and an outward upper square-root endpoint. Define $w_e=2\beta_eM_e$ and $c_e=1/w_e$. A multi-source breadth-first forest rooted at every actual port gives each vertex a root path $P_v$. Put

$$K=\max_{v\in V}\sum_{e\in P_v}w_e,\qquad H=K\varepsilon. \tag{4}$$

The root path is empty for a port; when all vertices are ports, $K=0$. Paths need not be shortest in weighted distance. A fixed deterministic adjacency order makes the certificate replayable.

**Theorem 1 (conditional error bound).** Every state satisfying (1) and all original potential boxes obeys

$$|p_v-\phi_v|\leq H\quad(v\in R),\qquad p_B=\phi_B. \tag{5}$$

**Proof.** Let $e=p-\phi$, with $e_B=0$. On each edge the two drops lie in $[-D_e,D_e]$. Their inverse-law flows lie in $[-M_e,M_e]$. Since $\beta x|x|$ has derivative $2\beta|x|$, the mean-value/Lipschitz inequality on this interval implies that the secant slope $a_e$ of $g_e$ is at least $c_e$. This also covers opposite signs and zero flow. If the drops agree, assign $a_e=c_e$; the secant identity still holds. Consequently

$$A(p)-A(\phi)=N\operatorname{diag}(a)N^Te,$$

and, after multiplication by $e$ and use of $e_B=0$,

$$\mathcal E:=\sum_e a_e(N^Te)_e^2=-e_R^Tr\leq\|e\|_\infty\varepsilon. \tag{6}$$

For a root path, weighted Cauchy--Schwarz gives

$$|e_v|^2\leq\left(\sum_{e\in P_v}w_e\right)\left(\sum_{e\in P_v}c_e(N^Te)_e^2\right)\leq K\mathcal E.$$

Take a vertex attaining $\|e\|_\infty$ and combine with (6). If that norm is zero the result holds directly. Otherwise cancel it to get $\|e\|_\infty\leq K\varepsilon$. This proves (5). The proof does not assume a positive flow or differentiability of the inverse law at zero. $\square$

Intersect $[\phi_v-H,\phi_v+H]$ with the original potential box, retaining exact port singletons. Empty intersection proves that no bounded physical state exists. Otherwise, monotonicity gives each flow interval

$$\left[g_e(p_t^- -p_h^+),\ g_e(p_t^+ -p_h^-)\right] \tag{7}$$

with outward rational endpoint enclosures. A flow interval strictly disjoint from its original box proves infeasibility. If none is disjoint, return the conditional tightened intervals and `UNRESOLVED`. Sum the edge intervals with incidence signs for boundary output intervals. Correlations can make these wide, but cannot invalidate them.

**Critical limitation.** Even if every conditional interval lies within its original box, this argument does not establish that the unboxed state lies there or that a bounded state exists. A conditional certificate is never promoted to `ENCLOSED_PASSIVE_STATE`, feasible completion, or incumbent. The fixture `coarse-residual-remains-unresolved` has its physical pressure outside its original box but intentionally does not prune: a weak necessary condition is allowed to miss infeasibility.

# Unconditional comparison envelopes

A separate certificate supplies rational vectors $l\leq u$, with $l_B=u_B=p_B$. Verify, using outward residual arithmetic,

$$A_R(l)\leq b_R\leq A_R(u). \tag{8}$$

This is an unconditional bracket: it does not assume the physical state satisfies its original boxes.

**Theorem 2 (comparison).** If (8) is certified then $l\leq p^*\leq u$ for the unique unboxed state.

**Proof.** Suppose $\max_v(l_v-p_v^*)=d>0$. It is not attained at a port. The set attaining $d$ has an edge to its complement by connectivity. At an incident maximizing vertex every drop difference from a neighbor is nonnegative, and at that edge it is positive. The strictly increasing inverse laws imply $A_v(l)>A_v(p^*)=b_v$, contradicting (8). Thus $l\leq p^*$. The upper comparison is identical with signs reversed. It also covers parallel edges and zero flows. With all vertices ports the assertion is immediate. $\square$

Use the uninterrupted bracket $[l,u]$ in (7) for flows and incidence sums for boundary outputs; this mode does not clip it to original boxes. Check every original flow and potential box, including ports. If any enclosure is strictly disjoint, return `PRUNE`. If every **unintersected** potential enclosure and every resulting flow enclosure is contained in its original box, return `ENCLOSED_PASSIVE_STATE`. Otherwise return `UNRESOLVED`. Intersecting with original boxes cannot justify a feasible declaration. Refuse the comparison certificate if signs in (8) cannot be certified.

`ENCLOSED_PASSIVE_STATE` means that this passive subsystem has its unique exact real state in its boxes. It says nothing about unprocessed external rows. It does not mean the rational interval centers satisfy pressure laws, and it is not a solver incumbent. In the series fixture, $p=(0,2/3,2)$ and both oriented flows equal $-\sqrt{2/3}$. Irrationality follows because the reduced denominator 3 is not a rational square. Boundary outputs are $(-\sqrt{2/3},+\sqrt{2/3})$, not prescribed zero injections.

If an unconditional enclosure has every coordinate radius at most $\delta/4$, true inside margins of at least $\delta$ ensure containment, and a true violation of at least $\delta$ ensures strict disjointness. Exact contact can remain unresolved. This is an implication about supplied enclosures, **not a completeness or convergence claim for a cheap producer**. The residual contract has no corresponding feasibility promise.

# Algorithm, arithmetic, cost and export

The sequence is: authenticate the complete component map; let native propagation and obvious reductions run first; validate fixed data and port boxes; replay either certificate; intersect necessary intervals; reconstruct flows and boundary outputs; check every relevant box; emit only the supported status. The checker processes finite synthetic maps directly and supplies no solver recognition or scheduling layer.

Given a candidate and certificate vectors, the residual mode uses one graph traversal, one residual pass and one endpoint pass: $O(|V|+|E|)$ rational operations and $O(|E|)$ integer square-root calls. Comparison uses two residual passes. Equal-radicand grouping uses dictionaries with expected linear operation count; deterministic ordered maps would add a logarithmic factor. Let $J$ include the actual expanded rational bit lengths and requested precision. Integer square root, rational arithmetic, finite graph traversal and all output bytes have polynomial bit cost in $J$. This counts verification only; it does not pay for discovering a graph, producing a good candidate, general exact-radical sign testing, or producing arbitrary-accuracy enclosures. No runtime or solver-speed inference follows from the operation count.

A future solver export must preserve rational lower endpoints downward and upper endpoints upward, recheck finite representability and strict separation after rounding, and use the receiving solver's tolerance rules. Refuse if the conversion loses the exclusion margin. An exact source-decimal coefficient and an inexact solver coefficient cannot be silently equated. Either prove the certificate for the actual represented data or carry a certified coefficient envelope and prove its effect. Neither conversion adapter is implemented here. No bound is written to a solver and no node is pruned by this packet.

For pruning, additional outside rows do not invalidate a necessary-condition exclusion provided all admitted subsystem equations are true constraints of the original problem. For completion, every omitted physical row, shared output, objective row, integrality requirement, variable transformation and bound must be checked. A nonempty interval of possible state values is not a feasible assignment to any of those rows.

# Owner and invalidation contract

A future component owner must bind graph topology and edge orientation; original variable/row identifiers; exact resistances and scaling; pressure-to-potential transformations; every original bound; actual Dirichlet and Neumann rows; all eliminated/aggregated variable maps; and every external use of the component outputs. It must prove that all admitted equations hold for every point in the current node. A missing, ambiguous or conditional physical row refuses admission.

Structural data may survive only while its source/transformation identity remains unchanged. Changes to topology, orientation, coefficients, scaling, port classification, fixed potentials or fixed injections invalidate the certificate. The conditional constants and exported conclusions are local to their bound assumptions: tightening permits replay with the old wider assumptions, but relaxing or backtracking beyond them invalidates them. Never export a node-local prune or bound globally without proving its assumptions global. A new candidate changes the residual and drop constants and requires replay. Precision changes require a new arithmetic receipt. External boundary-flow constraints remain outside the fixed-input query and require separate validation; additional equality constraints may support pruning but never justify ignoring their feasibility at completion. All arithmetic/proof/version identities belong to the cache key. This describes required ownership, not a proposed new generic cache architecture.

# Validation and evidence limits

`checker.py` is a newly written stdlib-only exact reference checker. `fixtures.json` freezes every complete synthetic query. The run checks 21 fixtures, 361 scalar cubic-modulus pairs and 2,337 rational square-root enclosure cases. Fixtures cover irrational state representation and exact radical cancellation; a flow-box prune; face contact; uncertified sign refusal; a deliberately unhelpful conditional residual; nonzero injection and orientation; zero flow; singleton and all-Dirichlet cases; a fixed-port exclusion; invalid roots, extra fixed port injection, resistance, connectivity, precision and aliased port/injection IDs; and parallel edges with a cycle. A separate constructed-state regression checks 90 complete synthetic queries with known exact physical states: 60 conditional residual cases with nonzero candidate perturbations and 30 exact comparison cases, across orientations, parallel edges, cycles and one or multiple roots. It checks that no feasible state is pruned and that every reported interval contains its independently constructed coordinate and boundary output. Results record full exact inputs, states, intervals, constants and statuses. Finite fixtures do not prove the theorems; the proofs above supply their universal meaning.

No saved producer, checker, reproducer or recovery program was run or imported. No native solver, build, server or performance experiment ran. Source screening uses only newly written static code and immutable Git objects. Original PDFs were rendered to text for scoped predecessor checks; no full-paper read is asserted. The applicable notes instruction requires targeted checking only; no project-wide checks or CI inspection occurred.

All used source bytes are frozen with original locators, SHA-256, byte counts and, for Git files, blob identifiers in `inputs/receipts.json`. Tree listings authenticate the revision/path maps; they do not prove that every repository file was inspected for a consumer. The older note's historical demand for entire accumulated antecedent reviews is not adopted: the present release explicitly scopes review to these new proofs and affected contracts. No old review vote is inherited. Preparation failures and bounded negative searches are retained in `logs/session-incidents.md`. Separate source maps, improvement dispositions and solver gates follow in this report.
