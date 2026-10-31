# DC02: Ordered scalar guards and network implications

This packet gives a conditional exact optimization contract and two smaller regime reductions. Its practical recommendation is to try existing propagation and direct enumeration before building a lattice optimizer. The mathematics supports the stated explicit model; neither immutable solver snapshot establishes a paying consumer or native speed improvement. Status: `ready_for_code=false`, `report_integration_pending=true`, `native_speed_established=false`. Both prospective production comparison holds remain in force. This is a replacement proposal for DC02 only; integration belongs to ROOT.

## 1. Evidence and complete original model

The task brief is frozen in `inputs/DC02-TASK.md`, with SHA256:

`2083672d7b0cbe95f94517590b9822cb03f012a32fc03c14bcd7c1459ee3af4a`

The complete [antecedent note](inputs/notes/research-20261026-decomposition/directions/structured-guard-decomposition.md) is frozen, not a file-name proxy for a theorem. It identifies itself as an author candidate with zero of two reviews. This packet re-derives DC02 and reviews its new and affected contracts; it supplies no retrospective review credit to other families. No DC01 arithmetic, archived executable, mutable solver worktree, shared report content or external registry is used. Frozen archived checker text and results identify original models only; they were never imported or run.

Here is the complete original model used for the theorem. All data are explicit finite lists of rationals. The master vector $x\in\mathbb R^n$ has finite nonempty bounds $L_i\le x_i\le U_i$. Its only coupled constraints are

$$C=\{x:L\le x\le U,\quad x_i-x_j\le d_{ji}\text{ for each arc }j\to i\}. \tag{1}$$

Its common cost is $\psi(x)=x^THx/2+b^Tx+c$, where $H=H^T\succeq0$ and $H_{ik}\le0$ for $i\ne k$. For each cluster $j$, one assigned coordinate $i(j)$ owns its **entire menu** $A_j$. Each label $a$ has a closed scalar guard $\alpha_{jah}x_{i(j)}+\beta_{jah}\le0$ for every listed row $h$, and cost $p_{ja}x_{i(j)}+r_{ja}$. Select one available label per cluster. The objective is

$$f^*=\min_{x\in C,\ a_j\in A_j\ \mathrm{available}}\left(\psi(x)+\sum_j(p_{ja_j}x_{i(j)}+r_{ja_j})\right). \tag{2}$$

There are no omitted label constraints, private variables, capacity rows, integer master restrictions or other physical equations. Multiple clusters may share a coordinate; they must all be completed at the same $x_i$. Independence means their label selections can be combined at every master point, without any shared private resource. An empty menu makes (2) infeasible. A label with no guard rows is unrestricted within the original bounds. A zero-row contradiction makes that label unavailable; it does not remove its cluster. Singleton bounds, singleton guards, infeasible labels, singular Hessians and lower-dimensional cores are allowed. A finite union of compact fixed-label feasible sets gives attainment whenever feasible. The case $n=0$ has only constant guards and costs and is solved by per-menu availability/minimum checks. The diagnostic schema deliberately supports $n\ge1$ only.

`model-map.md` maps every original coefficient and constraint of the four antecedent fixtures and two additional diagnostic fixtures to the standalone `checker/models.json`. These are synthetic models, not application evidence. Their original bounds, every guard row, assigned coordinate, affine label coefficient, network arc and Hessian entry are explicit. No benchmark/application applicability follows from them. Recognition of a solver input additionally requires a complete owner map covering every actual variable, row, expression, objective contribution and completion; a substring match cannot establish this.

## 2. Complete local regimes and safe reductions

Intersect every label guard with its coordinate bounds by exact rational arithmetic. Each is empty or a closed interval, possibly a point. Keep an identity record for every original label, including unavailable ones. For each coordinate collect its bounds, nonempty guard endpoints and all in-bound roots of differences of affine costs within the **same cluster**. Sorting and deduplication partitions the line into point strata and open interval strata. A midpoint or the point itself decides every guard and cost comparison on its stratum. Discard a stratum if any assigned cluster is unavailable; otherwise choose each cluster's cheapest label with a fixed input-index tie rule. Store the chosen label vector and summed affine cost $a_{is}x_i+q_{is}$. The state's physical range $J_{is}=[l_i(s),u_i(s)]$ is the stratum's closure. In increasing state order,

$$u_i(s)\le l_i(t)\quad(s<t). \tag{3}$$

**Closure lemma.** A stored label is valid on its entire state range. Its guard is closed and contains the original stratum, so contains its closure. Its stored affine expression is its original cost there. It need not remain cheapest at a boundary, since a cheaper point-only mode can appear there. Every original feasible point nevertheless lies in a retained original stratum whose selected cost is no larger than its original selected cost. These two facts, validity and coverage, are separate and both are needed.

Let $A=\sum_j|A_j|$, $R$ be the total guard rows, and $K=2n+2A+\sum_j\binom{|A_j|}{2}$. The number $B=\sum_i T_i$ of retained states is $O(K)$. Bounds with $L_i=U_i$ produce exactly one point before availability checks. Roots from unavailable labels are harmless but unnecessary; this implementation permits them. Constructing all endpoints/roots, sorting, scanning every local menu per stratum and recording original indices takes polynomial bit work. The output contains continuous ranges, not a grid of allowed physical coordinates. If any coordinate has no retained state, stop and certify infeasibility before constructing thresholds or QPs.

Two safe reductions are implemented in the new checker:

* **Dominance within a menu.** Delete label $a$ only in favor of an earlier original label $b$ whose interval contains $a$'s whole interval and whose affine cost is no greater at both endpoints. Affinity proves the inequality throughout. Substituting $b$ preserves original feasibility and cannot increase cost. Earlier-index replacement makes chains acyclic. Retain original identities; a production certificate records or recomputes each substitution. The bounded diagnostic uses selected original indices for reconstruction and does not export a deleted-label substitution map. This conservative rule declines later-index dominators rather than adding a more complicated dominance graph. It relies on independent native labels; private completions require the same proven feasible substitution contract.
* **Coalescing consecutive states.** If two consecutive retained ranges meet and have exactly the same selected original label vector, replace them by their union. That vector is valid on the whole union, and its summed affine cost agrees. Coverage and (3) survive. Repeat only along connected ranges. Do not merge across a gap or across a distinct cheaper point label. This can absorb redundant point strata without deleting point-only improvements.

For propagation alone, comparison roots and objective winners are unnecessary: guard endpoints and per-cluster availability determine the feasible union of scalar ranges. Such a compiler has no objective lower-bound authority. Reusing its arbitrary label choices in objective optimization would be invalid when affine costs cross inside a range. The full objective compiler above includes the crossings.

## 3. Network feasibility, thresholds and the domain lattice

Let $D_{ji}$ be shortest directed path lengths in the original difference graph, $D_{ii}=0$, and $D_{ji}=+\infty$ if unreachable. A negative cycle proves infeasibility. Without one, a tuple of ranges is compatible exactly when

$$l_i(s_i)\le u_j(s_j)+D_{ji}\quad\hbox{for every finite }D_{ji}. \tag{4}$$

Necessity follows by summing path inequalities. For sufficiency set

$$x_i=\min_{j:D_{ji}<\infty}\{u_j(s_j)+D_{ji}\}. \tag{5}$$

The self term gives its upper bound and (4) its lower bound. For an arc $a\to b$, extend a path attaining $x_a$ by this arc to obtain $x_b\le x_a+d_{ab}$. Thus (5) is an exact rational feasible witness, including equalities and zero-width cells. Bounds remain in the ranges and need not be added to the shortest-path graph.

For each finite $D_{ji}$ and level $a\in\{0,\ldots,T_i-1\}$ define

$$t_{ij}(a)=\min\{b:u_j(b)\ge l_i(a)-D_{ji}\}, \tag{6}$$

with sentinel $T_j$ for no such state. It is nondecreasing. Equation (4) is equivalent to all implications

$$(s_i\ge a)\Longrightarrow(s_j\ge t_{ij}(a)). \tag{7}$$

One direction uses monotonicity of the lower endpoints; the other takes $a=s_i$. Encode $z_{ia}=1$ iff $s_i\ge a$ for $1\le a<T_i$, and chain implications $z_{i,a+1}\Rightarrow z_{ia}$. Level zero is always true. Target zero is trivial; an impossible target forces its premise false; a level-zero premise forces its target true, or rejects the model when the target is impossible. Treat these cases explicitly.

Contract strongly connected components (SCCs), propagate forced truth forward and falsity backward, and reject a contradiction. Orient the remaining order so a selected component requires its predecessors. Satisfying assignments are exactly its order ideals; restoring forced bits and decoding chain prefixes gives unique state tuples. Meet and join are coordinatewise min and max. In particular there are no infeasible QP calls after this compiler. If no free components remain, there is one QP. State levels whose exact bit pattern cannot be satisfied need not be attainable individually. The SCC/forced map, not merely an interval hull, owns that distinction.

Floyd--Warshall uses $O(n^3)$ rational additions/comparisons and $O(n^2)$ distance storage. Simple paths have at most $n-1$ arcs when no negative cycle exists, so bit lengths stay polynomial. Monotone two-pointer scans build (6) in $O(nB)$ comparisons after distances, rather than repeated linear searches; there are at most $nB$ implications plus chains. The diagnostic uses simple bounded searches, not this optimized implementation. SCC processing is linear in graph size.

Checking only the original arcs pairwise is insufficient. Take ranges $x_0=0$, $x_1\in[0,10]$, $x_2=10$ and arcs $x_1\le x_0$, $x_2\le x_1$. Both arc-box tests pass, but their path implies $10=x_2\le x_0=0$. Native bound propagation to a fixed point can detect this example; one set of local tests cannot replace path consistency.

## 4. Convex QP values and submodularity

For a compatible tuple define

$$V(s)=\min_{x\in C\cap\prod_iJ_{is_i}}\left[\psi(x)+\sum_i(a_{is_i}x_i+q_{is_i})\right]. \tag{8}$$

It is attained on a nonempty compact polyhedron. Exact rational convex QP yields rational optimizers and values with polynomial encoding length. This is a charged algorithmic requirement, not a claim about a floating point native QP or local NLP method.

**Lattice lemma.** The difference core is closed under componentwise min and max. For $x_i\le x_j+d$, choosing the smaller right coordinate bounds the smaller left coordinate; choosing the larger left coordinate bounds it by the larger right coordinate. Bounds also preserve both operations. Given optimizers $x,y$ at $s,t$, (3) keeps each coordinate's physical values with its own regime when their state indices differ. For equal indices the two values stay in the same interval. Thus $x\wedge y,x\vee y$ are feasible for the meet/join states. The sum of their two affine unary costs is unchanged. The diagonal and linear common terms also cancel in the difference, and every off-diagonal coefficient $H_{ik}\le0$ gives

$$\psi(x)+\psi(y)\ge\psi(x\wedge y)+\psi(x\vee y).$$

Evaluating (8) at those two feasible points proves

$$V(s)+V(t)\ge V(s\wedge t)+V(s\vee t). \tag{9}$$

Convexity is needed for efficient value queries and KKT sufficiency; the sign condition and domain closure establish (9). It is not necessary that $V$ be monotone. The network threshold maps, not the objective, have the required monotonicity.

**Original-value lemma.** Every closure optimizer with its stored labels is original feasible, so $f^*\le V(s)$. Conversely any original feasible point belongs to original strata; selected labels there cost no more than its original labels, and minimizing their closure QP only reduces cost. Taking an original optimum proves $\min_sV(s)=f^*$. This proves attainment in the original model, including optimizers on faces outside the associated open stratum.

## 5. Exact finite-lattice algorithm and global certificate

Let $d$ be the number of free SCCs, $F(S)=V(s(S))$ on ideals, and $F_0=F(\varnothing)$. For any predecessor-first total order $\pi$, every prefix $S_h$ is an ideal. Define $w^\pi_{\pi(h)}=F(S_h)-F(S_{h-1})$. Submodular diminishing returns on ideals proves

$$w^\pi(S)\le F(S)-F_0\quad\hbox{for every ideal }S. \tag{10}$$

To see the direction, insert the elements of $S$ in order $\pi$. Each insertion has a smaller context than the corresponding full prefix, so its marginal is at least that prefix marginal. Summing yields (10). No values outside the ideal domain are queried.

Let $Q=\{\rho\in[0,1]^d:\rho_u\le\rho_v\text{ for }u\Rightarrow v\}$. Sort $\rho$ decreasingly, breaking ties predecessor-first. Its threshold sets are ideals, and telescoping with (10) gives

$$F_0+\max_\pi (w^\pi)^T\rho=\int_0^1F(\{u:\rho_u\ge\tau\})\,d\tau. \tag{11}$$

Minimize the convex piecewise affine left side over $Q$ using its epigraph LP. Explicit order inequalities separate points outside $Q$; the sorted chain supplies the strongest greedy row on $Q$, using at most $d+1$ exact QP calls. Equation (11) is an average of ideal values, so the optimum is $\min F$. Evaluate the optimal sorted chain and choose a prefix attaining that value. A modular minimizer of a dual vector alone is not a valid recovery rule.

Exact strong oracle-LP optimization and dual extraction give a convex combination $\bar w=\sum_{h=1}^q\lambda_h w^{\pi_h}$, $\lambda_h\ge0$, $\sum_h\lambda_h=1$, with $q\le d+1$ after rational Caratheodory compression, such that

$$\min F=F_0+\min_{S\ \mathrm{ideal}}\bar w(S). \tag{12}$$

The epigraph dual makes the weights sum to one; its other constraints are the dual of modular minimization over $Q$. Threshold integration proves $Q$ is the convex hull of ideals, so this agrees with the discrete modular minimum. Bounded coefficient heights give a well-described rational epigraph even though it is unbounded above. GLS Theorem 6.4.9 and Lemma 6.5.15 supply the exact oracle-LP and dual-output steps, not a practical cutting-plane termination claim. Rational compression preserves $\bar w$ and the sum of weights. All their arithmetic and output costs are charged.

For modular minimization, put arcs $u\to\mathsf t$ with capacity $\max(\bar w_u,0)$, $\mathsf s\to u$ with capacity $\max(-\bar w_u,0)$, and $u\to v$ with capacity $M=1+\sum_u|\bar w_u|$ for each implication. For an ideal source set $S$,

$$\bar w(S)=\sum_u\min(0,\bar w_u)+\operatorname{cap}(S). \tag{13}$$

The empty ideal's cut costs less than $M$, while any invalid source set cuts an implication arc of capacity $M$. Hence exact max flow and a matching cut attain the modular minimum. A feasible flow of value $v$ alone certifies the lower bound

$$\beta=F_0+\sum_u\min(0,\bar w_u)+v\le f^*. \tag{14}$$

An original feasible point and labels give an upper bound $U$. Equality $U=\beta$ certifies optimality; inequality does not certify attainment of the lower bound. These bounds assume full model recognition and menu completeness. A feasible private plan alone gives $U$, not the recourse equality required for (14).

For each chain QP, the checker must verify original matrix PSD exactly and, for its actual $Ax\le b$ and objective $x^THx/2+g^Tx+q$, a rational primal point and rational multipliers satisfying

$$Ax\le b,\quad\mu\ge0,\quad Hx+g+A^T\mu=0,\quad \mu_k(A_kx-b_k)=0. \tag{15}$$

Convexity and the polyhedral normal cone make these necessary and sufficient, without Slater assumptions. This covers singular $H$, equality pairs and singleton ranges. Exact Schur complements with zero-pivot row checks can certify PSD. A rational solution of the appropriate active-face linear system/polyhedron gives polynomial-height primal and multiplier witnesses; it does not license active-set enumeration as a polynomial producer. The certificate records complete compiler maps, compatible orders, weights, chain witnesses, feasible flow and original completion. Its $O(d^2+1)$ QP witnesses suffice. With $d=0$, use the single QP and omit the mixture/flow machinery.

If $I$ is explicit original bit length, compiler and QP encodings have length $L=\operatorname{poly}(I)$. Write $T_{\rm QP}(L)$ for exact rational QP work and $P_{\rm LP}(d,L)$ for the polynomial number/overhead of strong oracle-LP operations including output recovery. The honest production cost is compiler work plus $P_{\rm LP}(d,L)[(d+1)T_{\rm QP}(L)+\operatorname{poly}(d,L)]$, rational flow, compression and final original verification/completion. No constant-time recourse oracle, strong-polynomial bound, numerical tolerance or empirical exponent is claimed. A classical polynomial algorithm may be much slower than branch enumeration on a small menu product. The new bounded checker implements neither GLS nor a general QP/SFM producer.

## 6. Boundaries, completion and export authority

On $[0,2]$, common cost $(x-3/2)^2$, a universal zero-cost mode and a $-1$ mode guarded by $x=1$ have optimum $-3/4$ at the point-only mode. Discarding the point loses it. For two coordinates with $x_1\le x_2\le x_1+1$, common cost $(x_1-3/2)^2+(x_2-3/2)^2+(x_1-x_2)^2$ and per-coordinate off $x_i=0$ or active $1\le x_i\le2$ with cost $1/8$, the optimum is $1/4$ at $(3/2,3/2)$. Endpoint enumeration misses it. The singular equality fixture $x_1=x_2$ retains zero-width faces and KKT witnesses.

Convexity alone fails: $(x_1+x_2-1)^2$ on binary singleton ranges gives values $0+0<1+1$ at the crossed states versus meet/join. A resource equality $x_1+x_2=1$ destroys the domain lattice. Offering alternatives on different coordinates within one menu destroys the unary regime contract. Monotone arbitrary label coupling does not become a difference constraint by calling it a network. Strict guards invalidate closure feasibility; local stationary recourse points do not establish conditional global values. These cases are refused, not approximated into the theorem.

If original private variables are present, a separate contract must prove: a complete explicitly bounded cover of the conditional feasible master domain; equality of its minimum listed affine costs to each original global conditional recourse value at every point; independently composable original feasible completions at the same rational master point; and a completion algorithm with polynomial charged description, work, output bit length and verification. Completion applies at closure boundaries, not just sampled interiors. No such original private model is recognized or implemented here. Parametric basis enumeration, an unknown recourse oracle, or merely feasible listed plans does not satisfy this contract for free.

Exact rationals mean signed integer numerators and positive denominators, reduced for export; binary floating point inputs may be read as their exact dyadic values only when they are the actual model data. Do not reinterpret tolerances as exact weak guards. Export the original variable/row/label identities, coordinate map, rational certificates, scope (global or node-local), and objective offset. Validate every original constraint and private completion at the exported point. A solver-side incumbent requires its own feasibility acceptance. A solver lower bound requires an accepted outward-safe conversion of (14), compatible objective sense/offset and local scope. Unsupported arithmetic, ambiguous ownership, omitted rows, incomplete menus, nonconvex or positive-cross common terms, extra coupling or failed completion requires refusal. Failure of a numerical QP call is not an infeasibility certificate.

The owner is the recognized original model/component and its complete variable/row/objective map. Cache keys include exact model identity, menu/guard/cost bytes, coordinate assignment, objective decomposition and offset, network/bounds, local scope and transformation epoch. Changed bounds can reuse a proved global implication when the new domain is a subset, but invalidate the current state numbering, QP values and optimizer certificates unless revalidated. Widening bounds, changing guards/costs or network arcs, aggregation, variable substitution, added rows, shared resources, transformed-variable identities or changed private completion invalidates recognition and affected caches. A new coupling row may preserve an old lower bound only by an independently checked relaxation argument; it invalidates DC02 exact recovery and submodularity authority in general. Never transfer node-local bounds to siblings or silently treat menu state bits as original native label bits.

## 7. Separate solver source and cost dispositions

`inputs/source-index.json` authenticates ten **complete** immutable source files by Git blob and SHA256; the full commit objects and recursive tree listings are frozen too. Discopt uses exactly `8740242d1688072bd9b444cc106a5b2370ccad86`; SCIP exactly `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Selected paths are not the complete solver implementation. Path-name screens are retained with 135/3711 Discopt and 120/2928 SCIP matches. They establish only their listed bounded matches, not global absence of an optimizer. Authentication of a file does not authenticate the scientific applicability of a model or the current mutable solver. No runtime source or performance comparison was made.

**Discopt.** Frozen `python/discopt/gdp/propagate.py` already has partial declared-logic/indicator-only-linear-row refutation and a pruned configuration iterator (lines 104--219); coefficients and tolerance use float64 (117--157). `crates/discopt-core/src/presolve/implied_bounds.rs` derives variable bounds from scalar linear rows (77--91, 165--232); the orchestrator owns repeated rounds (43--52). `presolve/cliques.rs` handles pairwise not-both-one conflicts on binary scalar rows (6--25, 89--156), which differs from a threshold implication unless complemented literals are represented. `python/discopt/_relax/quadratic_form.py` forms floating Q and uses spectral slack for PSD (153--214, 349--360). `presolve/fbbt.rs` is frozen as the interval-propagation baseline; no narrower invocation/total-cost proof is inferred from its file name. These sources support investigating native propagation/reduction before full SFM. They do not provide a verified exact-rational DC02 QP/KKT consumer, nor a complete original-menu recognition map. Source authenticity passes for selected files; current DC02 consumer and total payoff gates are unresolved. Decline production implementation now.

**SCIP.** Frozen `src/scip/cons_indicator.c` implements an implication, not equivalence (30--41); indicator/slack propagation (3918--3950) and implication registration (6265) are existing mechanisms. `cons_linear.c` already tightens bounds and extracts cliques/implications (6980, 7902, 8068--8116). `presol_implics.c` compares implications for binary fixings to derive unconditional bounds/aggregations (109--260). `cons_varbound.c` requires an integer/binary bounding variable for its specialized form (35--40); a continuous-continuous difference row belongs to ordinary linear constraints. `nlhdlr_quadratic.c` is the frozen quadratic interval-propagation baseline, not evidence of exact rational QP-value oracles. New threshold bits would require valid linking/reconstruction and could duplicate existing implications. Source authenticity passes for selected files; recognized original DC02 models, exact certificate acceptance, current consumer and total payoff gates remain unresolved. Decline production implementation now, independently of Discopt.

The source inspection is bounded to affected files, with exact lines as navigation rather than a claim to global uniqueness. The mathematical improvement avoids enumerating all label tuples in its theoretical complexity, but the native paying workload is unknown for both solvers. Smaller baselines can dominate: existing bound/indicator/clique propagation; direct original-label enumeration plus convex QPs for small products; a single convex QP when each coordinate has one proven globally cheapest affine selection throughout its full feasible support and that support is a single interval, or one relevant state tuple remains; an LP per fixed state/label tuple when $H=0$, and a single LP only in the globally affine continuous subclass; and minimum-weight closure only when the state objective is actually modular. In general (8) is submodular, not modular or necessarily pairwise graph-representable; one cut does not solve it. It is unsound to assert that ordinary LP relaxation attains the mixed-label value without a separate integrality argument.

## 8. Improvement decisions and bounded verification

Every material improvement considered has a disposition:

1. Complete point/interval compilation, shared-coordinate aggregation, zero rows, explicit unavailable modes and exact network witnesses: retained in theory and new exact diagnostics.
2. Dominated earlier-label deletion and identical-label connected coalescing: proved and implemented. All six fixtures preserve their original optimum after both reductions.
3. Guard-only propagation without comparison roots: a proved narrower feasibility contract; decline native code because no complete original-menu consumer/payoff is established. It has no objective authority.
4. Transitive shortest-path implications: retained; an original-arc-only replacement is rejected by the explicit three-coordinate counterexample. Native fixed-point propagation remains a competing baseline.
5. SCC/forced-bit lattice and exact QP/greedy/flow authority: derived; finite diagnostics check values, implications, greedy rows, coarea and a nonzero flow. A full polynomial producer is declined because there is no justified native consumer or exact substrate. The diagnostic does not claim to exercise that complete producer.
6. Full native implication/clique/convex/LP/enumeration baselines: retained in the decision order. No new public knob, generic recourse framework, automatic sign switch or arbitrary label coupling is added.
7. Reusing DC01 arithmetic: declined; no proven matching source contract is imported. The new checker uses only Python stdlib fractions and its own bounded code.
8. Private nonlinear completion, application prevalence and speed claims: declined for lack of complete original models, exact value/completion proof and native measurements. Prospective feature comparisons remain held.

The final `checker/results.json` binds program and all model bytes. Six fixtures give 39 original label tuples, 146 state/network implication equivalences, 96 feasible network witnesses, 119 rational KKT witnesses and 2574 submodularity inequalities. Connected coalescing removes 22 state records across the six runs; the conservative dominance pass deletes two labels, one in each of two fixtures. Reduction counts describe synthetic work only. The checker also covers point-only optima, interior optima, singular/equality and singleton domains, extra-coupling/positive-cross/wrong-coordinate refusal, negative cycles, unavailable/empty modes, corrupted KKT objective evidence and malformed witness dimensions, greedy lower bounds, coarea, and a feasible nonzero closure flow. All costs are exact fractions. There is no elapsed-time comparison or speed claim.

The initial checker invocation failed on a Fraction/string addition, before completing its cases. Its exact program/model bytes and failure logs are retained in `history/checker-initial` and `logs/check-initial.*`. A second successful version and its result are retained in `history/checker-second`; later versions add explicit schema/refusal checks and reject malformed KKT witness dimensions before arithmetic. Reviewer B caught a zip-truncation hole in the internal KKT helper; generated fixture witnesses were unaffected, and the narrow fix plus a failing-witness regression are retained with their prior bytes in `history/dimension-repair-before`. The new checker never executes archived programs. Active-set and state/label enumeration are deliberately bounded diagnostics, with a missing witness treated as failed diagnostic search, not as a mathematical infeasibility claim.

## 9. Scoped review and sealed handoff contract

The final content manifest binds this development, report-ready LaTeX, standalone compiled PDF and every used input, source, new checker/result, render output and author log. Two independent non-author scoped reviews cover the new DC02 mathematics, affected contracts, exact diagnostics and source/cost gates; each binds the identical final content-manifest hash. Review prep, independent checks and any rejected candidates/reviews are retained separately and included in the outer seal. Reviews do not mutate the primary packet. Significant corrections require fresh affected review of final bytes; unchanged accumulated reports are out of scope.

The outer manifest covers all packet files except itself and the seal; the seal binds both manifests and both final reviews, avoiding self-reference. Physical captured originals are indexed with their full origins and hashes. LaTeX compilation logs, complete PDF text extraction and every page raster are retained with text/visual readback. No shared metadata, solver, default, tag, checkout or PR is modified or merged. Stop at this sealed packet.
