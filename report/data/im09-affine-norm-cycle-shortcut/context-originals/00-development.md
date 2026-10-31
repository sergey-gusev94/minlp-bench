# BT09: exact ordinary-flow profiles for repeated endpoints

Status: new theory and bounded exact-check packet; conditional family. `ready_for_code=false`; `report_integration_pending=true`; `native_speed_established=false`. ROOT owns later integration and release. No production solver change, archived program execution, native solve, experiment, shared report edit, tag, default, baseline or merge occurs here.

The useful candidate is an exact continuous piecewise-linear (PL) inside/outside profile engine for a **complete bounded ordinary flow LP with a supplied validated binary physical two-terminal series-parallel (TTSP) certificate**. It pays O(H+m²) rational/index operations and total retained/allocated records for all scalar conditional cost profiles; each later scalar value or both cutoff endpoints costs O(log(2+m)), plus input, arithmetic and output. There is no dependence on numeric capacity width in these operation counts. The quadratic setup can dominate. No native workload or solver saving is established. This is a classical dynamic-programming construction with an explicit admission, query, provenance and cost contract, not a publication-priority claim.

## T0. Complete input, authority, and refusal

The input is the entire LP

    F = {f : l_e <= f_e <= u_e (every e), A f = b (every v)},
    v(f) = c0 + sum_e c_e f_e,
    A_ve = 1[tail(e)=v] - 1[head(e)=v].

All variables are continuous. All bounds are finite rational numbers, balances and costs are rational, and arcs/vertices have distinct IDs. Negative flows, signed costs, antiparallel arcs, singleton intervals and arbitrary internal balances are allowed. An arc ID is never identified merely with an endpoint pair. The scalar query gives an original arc ID and a rational target t or a rational cutoff U. The answer is the exact attained conditional minimum q_e(t), or TARGET EMPTY; an optional cutoff test includes equality. Endpoint queries give the exact closed interval {t:q_e(t)<=U}, or CUTOFF EMPTY, and immutable minimizing flow handles. Outside the profile domain, q_e=+infinity as a status, never a numeric infinity operand.

H counts every actual raw/evaluated vertex, arc, bound, balance, coefficient, cost, certificate link and complete source-map record before cancellation. L counts their binary/index encodings. Indexed explicit input is assumed only for the O(H) source pass. String indexing, parsing, source evaluation/expansion, copying, hashing and certificate discovery have their actual additional work and allocated bytes. Hashing unowned mutable bytes requires reading all of them. A filename, sparse substring hit, historical CURRENT status, or network skeleton is not an authentic complete LP.

Every source row and column must map completely to the stated conservation/boxes/objective, including zero, repeated and cancelled raw coefficients, scaling, constants, fixed columns and objective sense. Explicit row coefficient aggregation is compared with actual signed arc incidences and the exact RHS; coverage is bijective in the direct fixture interface. A native adapter with scaled/redundant rows would need its own complete proof, not assertion. Reject any extra coupling row, shared capacity variable, gain, commodity, nonlinear/potential law, integer requirement, additional economic floor, uncovered edge-bearing component, loop, or missing valid TTSP certificate as UNSUPPORTED. This packet makes no row-dropping extension. A fixed-input repair slice has only conditional slice authority, not full-model bound authority.

INPUT INVALID denotes malformed/nonrational fields or bad basic IDs. UNSUPPORTED denotes unsupported model/certificate/map conditions and proves no infeasibility. After full admission, inconsistent boxes, nonzero total balance, nonzero isolated balance, empty partial domains or an impossible root balance prove UNCUT EMPTY. A target outside an admitted projection is TARGET EMPTY. A cutoff below the exact optimum is CUTOFF EMPTY. Validate the entire submitted record even on easy branches; do not turn invalid structure into an infeasibility certificate. No raw Farkas certificate is promised.

For m=0, check all isolates and complete source data. All zero balances give the unique empty flow of value c0; otherwise UNCUT EMPTY. There are no arc endpoints; compare c0 with U exactly. For m>0, require one edge-bearing TTSP root and allow only checked zero-balance isolates outside it.

## T1. Physical certificate and conservation reduction

The binary ownership tree has a root with distinct ordered physical ports (s,t); a leaf names exactly one original arc; P nodes have two children with the same ordered ports; S nodes have two children joined at a supplied original vertex j. Validate all nodes/links, one root, one parent per nonroot, no repeated traversal/cycle, all nodes reached, and exactly one leaf occurrence of every arc. Derive child ports top down. Allocate one global vertex-birth array: root ports are born initially, each S join must be globally fresh. At every leaf its actual physical endpoints must be its derived ports, forward or reversed; write epsilon_e=+1 or -1 accordingly. Marked vertices must equal all nonisolated physical vertices, including full incidence coverage. q=2m-1 nodes then follows.

Soundness: a formal TTSP grammar makes a fresh token for each series join. Global freshness makes the token-to-original-ID map injective. Descendant internal tokens cannot be shared by siblings or equal inherited ports. Children thus meet only at the required series join or parallel ports. Complete leaf/vertex coverage identifies the formal multigraph with the actual graph. Conversely, a genuine supplied binary physical TTSP construction has exactly these births and passes. This validates this certificate class; it does not discover a certificate or characterize all generalized SP/block graphs. Dense-ID arrays and explicit stacks give O(H) work and total records; no descendant vertex sets or copied maps are needed.

For each component N, let B_N sum prescribed balances at its internal vertices only, and x_N be its first-port divergence. The second-port divergence is -B_N-x_N. Bottom up:

    leaf e: B_N=0, x_N=epsilon_e f_e;
    P(L,R): B_P=B_L+B_R, x_P=x_L+x_R;
    S(L,R,j): d_P=B_L+b_j,
                B_P=B_L+b_j+B_R, x_L=x_P, x_R=x_P+d_P.

At a series join, -B_L-x_L+x_R=b_j, proving the plus sign and the B_L term. Every internal physical vertex is born at one S join, so balances are counted once. Root x=b_s and total balance zero enforce b_t as well. These identities give a bijection between original flows and throughflow assignments obeying these equations and the original leaf boxes. All original arc costs stay on their leaf variables; c0 occurs only at the outside root.

Feasible partial domains obey J_leaf=epsilon[l,u], J_P=J_L+J_R, and J_S=J_L intersect (J_R-d). Independent child interiors prove every scalar in each nonempty closed interval is attained. At the root b_s must belong to J_root. Traceback selects a feasible split at P from J_L intersect(x-J_R), and the forced pair at S. Partial domains are not global arc projections. This is also a simple O(H) feasibility/zero-cost baseline.

## T2. Exact convex PL algebra

A nonempty profile is a finite convex continuous PL function on a finite closed interval, possibly a singleton. Store its lower endpoint, value there, and ordered positive-length affine segments (length, nondecreasing slope), plus prefix positions/values and traceback data. The function is +infinity off that interval. Empty profiles have a separate status. A singleton has a value and zero segments. Zero slopes are ordinary finite slopes.

Three operations suffice:

1. Reflection/translation: h(t)=a(epsilon*t+d), epsilon in {-1,+1}. Reflecting reverses the segment order and negates slopes. Transform the domain and witness coordinate exactly.
2. Restricted sum: h(t)=a(t)+b(t) on the interval intersection. Merge the sorted interior knots in that intersection; add the current affine slopes/values. Disjoint domains give empty. A singleton intersection is evaluated exactly.
3. Infimal convolution: h(t)=min_{x+y=t}[a(x)+b(y)]. Its domain is the sum interval. Start at the sum of lower endpoints and lower values, and merge the two sorted slope lists, consuming segment lengths in increasing slope order. Equal slopes consume the left operand first. Store cumulative contributions of both operands at every merged boundary.

Proof of convolution: increasing either operand from its lower endpoint consumes a prefix of its nondecreasing marginal slopes. The merged list consumes exactly the cheapest available increments for each total length. A greedy exchange of a more expensive consumed increment with a cheaper unconsumed increment reduces cost while preserving total length; sorted lists ensure prefixes remain feasible. Equivalently, the merged prefix has a supporting slope lambda with every consumed increment priced <=lambda and every unconsumed increment priced >=lambda; summing the resulting affine inequalities proves optimality. Any partial last segment gives an attained split. This includes ties and singleton operands. No discretization, integer-grid argument, matrix-product oracle or unknown future solve is used.

Each operation takes O(1+p_a+p_b) rational/index work and total newly allocated records using sequential merges, prefix arrays and no intermediate vector copies. Translation/reflection may copy once. Restricted sum introduces no knot outside the operand knots and clipped endpoints. Convolution has at most p_a+p_b segments. For nondegenerate restricted sums, segment count is at most p_a+p_b (in fact one less when both domains are nondegenerate). A singleton result has zero segments. These facts cover all degenerate cases; isolated endpoint atoms are stored separately.

## T3. Inside/outside profiles and exact scalar queries

Let F_N(x) be the minimum of exactly the original leaf costs inside N, imposing inside internal balances and leaf boxes, with first-port divergence x. Let G_N(x) be the minimum of exactly all outside leaf costs **plus c0**, imposing all remaining original balances with the interface value x. Outside cost ownership is disjoint from inside ownership. Set G_root(x)=c0 on {b_s}. Inside recurrences are

    F_leaf(x)=c_e epsilon_e x on epsilon_e[l_e,u_e];
    F_P=F_L infconv F_R;
    F_S(x)=F_L(x)+F_R(x+d_P).

For P, write reflection Rf(z)=f(-z). Then

    G_L = G_P infconv R F_R,
    G_R = G_P infconv R F_L.

For S,

    G_L(a)=G_P(a)+F_R(a+d_P),
    G_R(b)=G_P(b-d_P)+F_L(b-d_P).

Proof: eliminate the one sibling scalar in x_P=x_L+x_R, or substitute the forced series pair from T1. Conditional child interiors are independent, so minimizing the disjoint owned costs composes with equality and attainment. Induction from the leaf and root proves every F/G is exactly its stated partial LP value. All original costs are counted exactly once; balances are neither reimposed at each child port nor discarded. The nonempty whole flow set implies every resulting original marginal has a nonempty domain, though infeasible partial messages are handled explicitly during admission.

At a leaf e, Q_N(x)=F_N(x)+G_N(x), and

    q_e(t)=Q_N(epsilon_e t).

This is the exact minimum over the **entire original flow LP** with f_e=t, not just a component optimum. Its finite domain is the true uncut original projection. This also proves q_e convex and attained. Construct F bottom up, G top down, then q_e for every leaf. Every directed message owns a subset of original leaves, each once. T2 therefore bounds its segments by its number of owned arcs, with one additional constant-size singleton/root record. Each q_e has at most m segments. There are O(m) messages, so setup, all prefix tables, split provenance, intermediate copies and total allocated records are O(H+m²) on the indexed source interface. Working and retained profile storage can be quadratic, especially on deep certificates; no near-linear setup is claimed. Memory allocation failure is a refusal, never evidence of emptiness. A caller's resource limit may refuse before allocation; this is not a new public solver knob.

A scalar value query checks ID/domain, binary-searches its stored knots and evaluates one affine piece, in O(log(2+m)) operations and O(1) additional records. A cutoff query compares U with the stored minimum. If smaller, return CUTOFF EMPTY. Otherwise binary-search the nonincreasing knot values up to the leftmost minimizer and the nondecreasing knot values after the rightmost minimizer. Keep a domain endpoint when already below U; otherwise solve the single crossing affine segment exactly. Flat minima, U equal to the minimum, flat functions and singleton projections require no division by zero: only a segment with distinct endpoint values is interpolated. Each of the two ends is O(log(2+m)). Its sublevel is an interval because of convexity. The two endpoints are exactly attained by conditional minimizing flows.

Example: two parallel arcs f_a+f_b=1, boxes [0,1], costs c_a=1,c_b=0, c0=0 give q_a(t)=t. At U=1/2 its projection is [0,1/2]. Integral balances, bounds and costs do not make original flows or cutoff endpoints integer. Arbitrary rational widths are handled directly by lengths; no scaling to an integer lattice, rounding, pseudopolynomial D, 2^d corner mixture or determinant-weight solve is necessary for these scalar queries.

## T4. Witnesses, groups, and histories

Every convolution segment retains the actual operand records, split-owner and cumulative operand increments. Binary search at a supplied coordinate gives an attained pair without optimization. Sum/reflection nodes pass the exact forced coordinates to their operands. A q_e handle binds immutable input/map/profile records, e, t, q_e(t), and query/cutoff authority; it is not a promise to solve later.

Decode a full witness by expanding the selected inside and outside records. At each branch the owned leaf sets partition the current set, so each original leaf is emitted exactly once. Only O(m) record operations are visited; each coordinate lookup costs O(log(2+m)). A conservative charge is O(m log(2+m))+O(H) for decoding and full original replay, plus source expansion, actual rational arithmetic and output bytes. Replay **every** original box, vertex balance, raw mapped row, target and objective, c0 once. For endpoint witnesses verify the actual cutoff too. All 2m dense endpoint flows require Omega(m²) emitted scalars in general. Separate endpoint witnesses do not make their Cartesian box jointly feasible. Only the complete exact outer interval has bound-tightening authority; a primal point alone does not.

A small group of g targets can always use a simpler fresh restricted inside pass: validate all h raw target pairs, sort/coalesce duplicates in O(h log(2+h)), keep contradictory repeated valid targets as TARGET EMPTY after full validation, intersect original target boxes with their singleton values, and rebuild F using T2. Return F_root(b_s)+c0 or TARGET EMPTY and an attained full minimizer. This pays O(H+m²+h log(2+h)) per call plus encodings and witness/replay/output. Targets outside declared boxes are empty; original numeric fields still validate. Arbitrary rational group coordinates are direct fixes, not corner interpolation. This is an exact baseline and deliberately **not** a fast repeated-group theorem. The bounded checker tests two-target calls against the original LP.

For an arbitrary finite history on one immutable source, rows, bounds, costs and certificate, pay setup once plus every query's charges, every handle and serialized answer, every full traceback/replay, and any ownership/hash revalidation. Only U, selected original ID and scalar target can vary freely for the precompiled scalar engine. Changed boxes, balances, costs, rows, fixed columns, objective sense/offset, decomposition or source-to-column map invalidate all compiled profiles. A fresh group restriction does not mutate scalar base profiles. Saved immutable handles remain meaningful only for their bound version. After a solver installs tighter bounds this packet requires reacquisition before treating new queries as exact for the changed LP. No dynamic update, protected rebuilt box, future OBBT limit or all-future primal protection is claimed.

## T5. Arithmetic, export and bit limits

All operations use exact rational arithmetic with gcd reduction; indices and tie comparisons are exact. Geometric breakpoints arise from input bounds/balances by sums, differences and min/max selections. Slopes arise from original costs by signed sums and selections. Neither construction divides by an unknown slope. Heights arise from sums and products of those geometric quantities and slopes plus c0; no height feeds back into a breakpoint or slope. The bounded arithmetic circuit has O(H+m²) additions/selections and only geometry-times-slope products. A product of input geometry denominators and a product of cost denominators control these two categories; value denominators divide their product, including the c0 denominator. Addition circuits with C nodes can multiply coefficient magnitudes by at most 2^O(C). Hence a deliberately loose per-number bound O((H+m²+1)(L+1)) bits covers setup intermediates and reduced stored rationals, with polynomial-size gcd temporaries. Exact endpoint divisions add the binary length of U and a ratio of bounded height/slope quantities, still polynomial. Scalar query t and group targets contribute their full lengths. This is a polynomial bit closure, not constant-bit or strongly polynomial runtime. A simple schoolbook/gcd implementation may conservatively pay the cube of the relevant per-number bound per rational operation; source and output bytes are additional.

Do not convert a rational endpoint to floating point inward. If a future consumer needs a machine lower bound, choose a representable number <= the exact lower endpoint; for an upper bound choose one >= the exact upper endpoint. Verify the directed comparison using the exact rational value of the proposed binary float. If finite export or the comparison cannot be certified, leave that side unchanged. Do not test a near-zero slope or gap approximately, snap a rational target to an integer, infer an empty set from resource failure, or install results into a different node/version. Objective sense and offset must be mapped exactly into a minimization objective before compilation. Native tolerance and bound APIs are additional solver-owner contracts; this packet supplies no implemented adapter, raw dual/LVB, generalized variable-bound or Farkas output.

## T6. Simpler baselines and potential payoff

First, T1 interval propagation and an outside pass with interval operations obtain all uncut arc projections in O(H). With literal zero costs v=c0, compare U with c0 and use these projections. This dominates PL setup. A nonzero cost vector may also be constant on F, but detecting that is not assumed free. Min-cut feasibility, shortest paths/min-cost residual methods, existing warm LPs, current primal filtering and native reduced-cost propagation remain serious baselines; no dominance over their actual runtime follows from fewer named LP calls.

A single-price screen is particularly simple. For any rational node vector pi define

    r_e=c_e-pi_tail(e)+pi_head(e),
    beta=c0+sum_v pi_v b_v+sum_e min(r_e l_e,r_e u_e).

Since Af=b, v(f)=c0+pi^T b+sum r_e f_e, so beta is a valid lower bound without requiring a dual-feasibility oracle. Holding f_e=t gives

    v(f)>=beta+r_e*t-min(r_e*l_e,r_e*u_e).

If r_e>0, U implies t<=l_e+(U-beta)/r_e; if r_e<0, t>=u_e+(U-beta)/r_e; if r_e=0 no coordinate implication arises. U<beta proves cutoff empty. Compute/replay beta in O(H), then one-sided screens in O(1) per arc (and output). Acquiring pi has its actual cost. An existing LP may already supply more useful reduced-cost reasoning; this formula is a baseline, not an asserted new native feature. The checker also verifies these inequalities on the bounded fixtures (see supplemental screen results).

The minimal plausible additional consumer is a sequence of endpoint/value requests at changing economic cutoffs for the same authenticated complete TTSP LP. It can receive exact answers without a new LP per request and can decode witnesses when needed. Payoff requires

    capture + map + certificate + profile setup + all query/output/replay costs
      < actual skipped native work and foregone native outputs.

This inequality has no measured inputs here. A standalone ordinary LP already solves globally by one min-cost flow/LP call; repeated OBBT may be unnecessary. Nonlinear B&B consumers commonly introduce extra rows and therefore fail T0. Calling their network skeleton a complete TTSP LP would invent the missing consumer. No joint shared code owner is released. Both solvers' prospective holds remain.

## T7. Antecedents and scope distinctions

The retained SP RESULTS/CURRENT supply the earlier complete physical TTSP compiler and CE endpoint-bracket bridge. Its arbitrary-rational admission is retained and rederived in T0–T1. Its CE/forest-profile, approximation, B/headroom and optimal-face engines are **not** mathematical premises for T2–T5: this packet proves a separate exact continuous PL method with a larger explicit quadratic setup. The prior CQ RESULTS/CURRENT restrict all bounds/balances to integers and uses bounded-width clipped tables, rational corners and a dense convex product. That fast small-group mechanism has a different amortization regime; this packet does not supersede it. It offers exact scalar profiles without numeric-width dependence, with quadratic setup and a fresh expensive group baseline. No logarithmic-time arbitrary group update follows.

The frozen source audit documents classical SP recognition, flow optimization and sensitivity antecedents, including Eppstein's supplied decomposition topology and Végh's minimum-cost flow discussion/Tamir pointer. These are attribution/background, not a novelty or unmatched-literature claim. The full retained primary bytes and exact origins are included. No internet research was undertaken because this is a local source/theory release with the notes' local-only research rule. The proofs here require no unverified external theorem about all-marginals.

The retained adaptive OBBT constraints section defines exact frozen coordinate supports and separates fixed rows from rebuilt McCormick rows; its effort section charges real work. October 3 remaining-benefit R2 separates primal witnesses from installable outer bounds and foregone LVB benefits. September 22 iterated-OBBT distinguishes frozen rounds and rebuilding. This packet changes a structured producer, not those authority rules. The opposite affine-forest-to-flow FNR map and BT06 are distinct admission routes. Fixed-charge DC09 has binary opening decisions; SCIP's MCF separator has cross-commodity capacity variables. Neither belongs to this ordinary-flow theorem.

## T8. Bounded checks, evidence, and release boundary

`checks/exact_profiles.py` is new self-contained stdlib code. It implements PL operations and the complete bounded fixture-map validator; its independent reference enumerates original-LP vertices with exact Gaussian elimination. It imports no archived scientific or native program. `checks/fixtures.json` retains six complete direct graph models with all original rows/columns; results retain the seventh integer-data counterexample and every negative input in full. The largest model has five arcs. The first run passed 112 exact comparisons and 146 whole-flow witness replays. Negative cases preserve extra-row, shared join, missing/duplicate arc, inconsistent box, nonzero total, nonrational value and isolated-nonzero refusals. T6 is checked separately. Test scope is deliberately small; proofs, not tests, justify generality.

The checker uses generic sorts and linear endpoint scans to reduce code risk. It validates the theory's values, attainment and refusals; it does **not** implement or benchmark the linear merges and binary endpoint searches required for T2–T3's operation bound. This distinction rules out using Python elapsed time as a profile performance claim. Recursive checker tracebacks are bounded fixtures; the general algorithm uses explicit stacks to avoid deep-certificate recursion failure.

Complete immutable Git source bytes, recomputed Git blob IDs and SHA256 identities are in inputs/origins.json. Source authenticity, a current useful consumer, and net cost/payoff are three separate gates, documented independently in discopt-disposition.md and scip-disposition.md. The bounded path screens are not a full model-corpus search and establish no global absence. A complete synthetic TTSP source is not an official native admission. No prior completed packet existed at the assigned output destination; the immutable published report's tracked-path family screen is separately retained. No output outside this directory is authorized.

The two independent reviews cover only T0–T8, the checker, this report and the affected solver contracts and final evidence bytes, not the accumulated campaign. Rejected/corrected versions remain in history when applicable. The final packet is sealed only after PDF text extraction and full page-image readback and after both reviewers bind the same final core manifest. Review objects and the final seal are outside that noncircular core. `ready_for_code` remains false even after mathematical approval.
