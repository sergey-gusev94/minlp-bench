# BT11: bounded laminar derivative screening

BT11 remains conditional for both solvers. This packet proves a finite conditional-value interval and cutoff test on a complete bounded continuous additive rooted row-tree LP. It adds a budgeted, nested adaptive enclosure with early cutoff termination and exact affine-cell termination. It supplies neither a minimizing policy nor a conditional point. Mathematical operation savings on small fixtures do not establish native speed. `ready_for_code=false`, `report_integration_pending=true`, `native_speed_established=false`.

All new work is confined to this packet. The assigned destination was absent at the initial check and immediately before exclusive directory creation. The task SHA256 is `658999533715eaa33d4a815f4171feeb40ca8c347529d841d046972a8c63b5bd`. Both production feature holds remain. No mutable solver source, native build/process, archived scientific program, experiment state, shared report write, tag/default change, merge or checkout operation is used. The immutable source commits are Discopt `8740242d1688072bd9b444cc106a5b2370ccad86`, SCIP `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` and report `31ac5a4d6a1e1a15b22e210476ae07dd898a74ca`.

The input selected by CURRENT.md is the original four-file LS packet. All 21 ordered source pins and all four selected-file digests are authenticated; full originals, review reports and manifest are retained. Historical author 0/2 labels remain physical evidence; CURRENT's acceptance and its two old reviews concern those bytes, not this new packet. The last two STATUS pins are provenance only. BT06 and BT09 are bounded related context, not subjects of a new whole-report review. We rederive the new result below, using a simple full-scan quantity oracle so no unimplemented persistent directory or hidden profile evaluation is necessary. The older faster directory contract is a separately identified antecedent, not a checker performance claim.

# T0. Complete model, validation and authority

The complete LP F has row nodes v, outgoing coordinates x_v, and literal terminals z_j owned by one row o(j):

    x_v = sum_(w child of v) x_w + sum_(j:o(j)=v) z_j + b_v,
    x_r = h_r at each component root,
    V = c0 + sum_v d_v x_v + sum_j c_j z_j.

Every coordinate has a finite rational box I, possibly signed, crossed or singleton. Root fixing intersects its original box; root cost and original query ID remain. Rows form explicitly indexed rooted trees, including empty terminal lists, unary chains and arbitrary degrees. An empty forest has the empty point and value c0. No original ID is created for a purely formal boundary. Domains are continuous. Gains other than the displayed unit coefficients, integer domains, cycles, nonlinear expressions, additional coupling constraints, unknown completeness and genuine ranged factors are outside this result. A complete original model is not replaced by its conservation-row subset. The sole external cutoff is the represented V<=U; it is not another topology row.

Read all raw coefficients, repetitions, zeros, canceled entries, costs/constants, RHSs, bounds, roots, original IDs, source/evaluation fields and normalization maps before recognition or an early mathematical answer. Exact duplicate aggregation is local to its row/objective and retains a raw occurrence replay ledger. Malformed input is INVALID; a valid complete input outside the class is UNSUPPORTED; a contradictory admitted F is UNCUT EMPTY. A source-to-current-LP adapter must account for every row, bound, original and auxiliary coordinate, fixed input, objective sense/offset/scaling and local/global scope. Complete original nonlinear row validity and exact representation of stored LP bytes are separate facts. A source filename is not that adapter.

Let H count all raw and evaluated fields and incidences before cancellation, including IDs/maps; L counts their complete binary encoding. Evaluation of compressed expressions, arbitrary-name indexing, byte copies and source capture are charged at actual cost. In arithmetic/index bounds below, indexed arrays and already validated rational data are available. Building indexes and sorting arbitrary identifiers adds its actual work. We do not assume constant-word arithmetic.

A query is an original ID k, rational target t, positive integer K, and optional rational U. Validate all fields, including their full encodings, before direct or empty branches. K is numeric and uncapped; binary length does not bound its runtime. For feasible F let P_k be its true projection and q_k(t)=min{V(w):w in F,w_k=t}. Return TARGET EMPTY for t outside P, with no infinity arithmetic. Otherwise return finite rational LB<=q<=UB even if U is below the global optimum or q>U. Optional flags are EXISTENCE if UB<=U, EXCLUSION if LB>U, and UNRESOLVED otherwise, provided U>=b=min_F V. If U<b, return the finite interval and GLOBAL CUTOFF EMPTY. Equality can remain unresolved. The checker is a bounded fixture checker, not a public model parser or native admission implementation; its normalized fixture schema does not replace this complete-input validation contract.

# T1. Pointwise objective identity and paid anchor

Put tau_parent(root)=0, tau_v=tau_parent(v)+d_v, sigma_j=c_j+tau_o(j), and kappa=c0+sum_v tau_v b_v. Multiply each row by tau_v and sum. Nonroot x_v has coefficient tau_v-tau_parent(v)=d_v and root coefficient tau_r=d_r. Therefore on every row-feasible vector,

    V = kappa + sum_j sigma_j z_j.

Bias signs are positive as displayed. Root cost is counted once; adding d_r h_r again is wrong. Fixed terminals and their possibly nonzero prices retain their source IDs. Computing tau, sigma, kappa costs O(H) rational operations and records after indexing. Parent-linked identity traces suffice; no ancestor list is copied per terminal. Each price is a sum of at most H input costs and kappa has at most H squared cost-times-bias terms.

Acquire one actual global optimum a and value b, replaying every original row/box/root/raw objective and the pushed identity on the same a. Then q_k(a_k)=b for every original k, since a is feasible and b is globally minimal. An existential anchor or an approximate native optimum is insufficient.

For a self-contained, finite acquisition algorithm, write all equalities as A w=h, obtain r independent rows by exact elimination, and enumerate each choice of n-r coordinate bounds and their lower/upper choices. Solve the resulting square system when nonsingular, test all boxes/equalities, and retain a minimum raw objective. A nonempty bounded polytope has a vertex: iteratively restrict an objective-minimizing face by an independent coordinate until its dimension is zero. At a vertex, equalities plus active coordinate bounds span n dimensions; otherwise a nonzero null direction permits a small feasible movement both ways, contradicting extremality. Thus enumeration includes an optimum, even with redundant rows, fixed boxes, degeneracy or ties. Empty feasible enumeration means empty F. For n=0, validate all constant equations, then return the empty vector. Contradictory equalities are detected before enumeration. Let M=binom(n,n-r)*2^(n-r). A straightforward implementation charges O((M+1)(H+n^3)) rational work and O((M+1)(H+n^2)) total allocated records, including failed/singular systems. This is exponential and is not a speed proposal. The checker uses this small bounded reference.

A practical alternative is a separately proved exact forest optimization with full primal and original replay. The retained FB/BT06 antecedent supplies such a baseline at its stated O(H log(2+H)) rational work/TOTAL under its own implementation and bit contracts. Another option is an independently certified optimum with a valid lower-bound certificate equal to its replayed primal value. Neither alternative is free. Denote actual anchor acquisition and validation work by T_A. Our theorem never hides T_A in an O(1) query branch and never claims the checker implements FB's fast backend.

# T2. Proper domains, sign and exact gluing

Postorder, compute

    D_v = I_v intersect (b_v + sum_children D_w + sum_attached I_j).

Root I already contains its fixing. A row with no inputs has sum interval {0}. Sums of independent intervals fill their entire sum: choose summands successively in the intersection of their own interval and the remaining attainable interval. Induction supplies independent subtree extensions. This proves D exactly, including endpoints. F is feasible iff every root D is nonempty after all validation. Crossed domains propagate as empty flags, never as finite endpoints used in arithmetic.

For a feasible F define reflected outside coordinate r=-x and clipped outside domains

    E_r={-h_r},
    E_w=(-I_w) intersect (E_v+b_v+sum_(s!=w) D_s+sum_attached I_j),
    E_j=(-I_j) intersect (E_v+b_v+sum_children D_w+sum_(i!=j) I_i).

These signs follow by solving the row for -x_w or -z_j: -x_w=-x_v+b_v+siblings+terminals. Restriction gives necessity. Independent side extensions and their chosen boundary summands glue, proving sufficiency and attainment. Hence P_v=D_v intersect (-E_v), P_j=I_j intersect (-E_j). A feasible point witnesses nonempty proper D/E and P. A fixed root has singleton P. Never feed global P back into the proper-subtree recurrence.

Acquire totals of lower and upper endpoints once per row. Excluding [l,u] from total [L,U] gives [L-l,U-u]; ordinary interval subtraction [L-u,U-l] is wrong here. Degree scans are constant in number per traversal, so D/E/P cost O(H) work/records even for a star. This is the simple interval consistency baseline as well as a premise of economic screening.

# T3. Convex profiles and a full-scan quantity oracle

For proof only, let f_v(y) be the minimum pushed terminal cost inside subtree v at x_v=y, including its own box. Let g_v(r) be outside cost excluding that subtree and its outgoing box; bar_g_v is g restricted to -I_v. At a root g_r is zero on {-h_r}. The outside recurrence combines bar_g_v, sibling f's and attached terminal affines by infimal convolution and a translation by b_v, then clips to the next reflected box. For an excluded terminal remove exactly that literal terminal, including any fixed nonzero offset. The outside prices use the SAME sigma alphabet, not its negative.

Affines on compact intervals are attained convex piecewise-linear functions. Translation and restriction preserve that property. Convolution combines marginal segments by filling nondecreasing slopes in order: consuming a dearer available increment while a cheaper increment remains allows a cost-reducing exchange; sorted filling respects each child's convex precedence. A supporting threshold price proves optimality at each total, including partial capacity and tied prices. Thus every genuine finite slope of each side profile belongs to the fixed terminal alphabet S={sigma_j}. Clipping shortens/deletes pieces and introduces no slope. Singletons have no finite derivatives. With no terminals, all flows are determined by biases; no nontrivial derivative query exists. We use this proof, not stored full profiles.

At price theta minimize h(y)-theta*y for each proper side profile. A terminal's greatest minimizing quantity is its upper bound when sigma_j<=theta and lower otherwise; at equality the entire box minimizes. Convolution's minimizing interval is the translated sum of input minimizing intervals, because tilting separates the objective. Restricting a convex profile to a nonempty interval clamps both extreme minimizers: outside the minimizer interval it is monotone toward it. Therefore greatest quantities satisfy

    X_v=clamp(b_v+sum_children X_w+sum_attached z_j,D_v),
    Y_r=-h_r,
    Y_w=clamp(Y_v+b_v+sum_(s!=w) X_s+sum_attached z_j,E_w),
    Y_j=clamp(Y_v+b_v+sum_children X_w+sum_(i!=j) z_i,E_j).

The analogous least formulas use lower choices at equality. One postorder and preorder scan evaluates greatest quantities for every original boundary in O(H) rational work and O(H) total records. Form row totals once and remove the selected literal quantity; no O(degree squared) scan. Every operand belongs to one theta and the same owned F. Full-scan cost is deliberately explicit; there are no free outside costs, area queries, conditional solves, parent-depth shortcuts or persistent arrays in this reference implementation.

# T4. One-sided derivative inversion and reflection

For a nonsingleton side profile h and greatest minimizer Z^+(s) at each sorted distinct price s, the finite inward derivatives are

    h'_+(y) = FIRST s with Z^+(s)>y,
    h'_-(y) = FIRST s with Z^+(s)>=y.

The first genuine segment extending past y gives the right derivative; a segment ending exactly at y supplies the left derivative. This explains strict versus nonstrict comparisons. Irrelevant prices cannot qualify too early, and an actual inward segment belongs to S, so the search succeeds. At a lower domain endpoint only the right derivative is requested; at an upper endpoint only the left. Equal price groups are queried as complete ties, never partial activations. Singleton profiles are never differentiated.

Binary search costs O(log(2+|S|)) scans per side derivative. For a terminal its inside derivative is sigma_j directly. Deleting the queried boundary separates independent components, so exact restriction and attained gluing give

    q_xv(y)=C_other+f_v(y)+g_v(-y),
    q_zj(y)=C_other+sigma_j*y+g_j(-y).

C_other is a semantic constant, not an acquired outside cost. All original objective constants occur once by T1. On P these identities imply

    q'_+(y)=f'_+(y)-bar_g'_−(-y),
    q'_−(y)=f'_−(y)-bar_g'_+(-y),

with terminal f'=sigma_j. Reflection swaps directions and subtracts the outside derivative. It does not negate outside price keys. A nonsingleton P ensures adjacent intervals exist in both side domains for each required inward derivative. One conditional derivative therefore costs T_D=O(H log(2+|S|)) rational work/TOTAL records with the scan oracle. No conditional value or minimizing policy is evaluated. Sorting prices costs O(H log(2+H)), charged once.

The retained LS directory has a different, stronger antecedent interface: O(H log squared(2+H)) shared setup and O(log cubed(2+H)) derivative work/TOTAL, plus actual anchor, input/bit/map costs already included under its precise chronology. It uses row-heavy chains, oppositely ordered UP/DOWN clamp compositions, a balanced persistent chain directory, complete tied-group versions and paid equal-value propagation. This packet does not replace that proof, implement that directory or count scan-checker records as its cost. T5-T6 apply to either a correctly acquired oracle, with its actual setup and T_D paid. Without that acquisition the faster application remains conditional.

# T5. Uniform finite enclosure and cutoff meaning

For a valid t in P, return [b,b] if t=a_k or P is singleton. Otherwise let e=sign(t-a_k), ell=|t-a_k|, r(u)=q_k(a_k+e*u), 0<=u<=ell. Compact fibers attain q; convex combinations of minimizing fibers prove convexity. Its finite polyhedral epigraph gives continuous PL behavior on P, also following T3. Since r(0)=b is a global minimum, convex secants show r is nondecreasing. For e=-1, r'_+(u)=-q'_−(a_k-u), r'_−(u)=-q'_+(a_k-u); for e=+1 retain directions.

Compute grid coordinates directly as a_k+(i/K)(t-a_k), never by iterated rounded addition. With Delta=ell/K define

    LB = b + Delta sum_(i=0..K-1) r'_+(i Delta),
    UB = b + Delta sum_(i=1..K) r'_−(i Delta).

On each cell the secant is between those finite inward derivatives. Multiplying by Delta and telescoping proves LB<=q_k(t)<=UB. Subtracting gives

    0<=UB-LB
      =Delta*[r'_−(ell)-r'_+(0)
             +sum_(i=1..K-1)(r'_−(i Delta)-r'_+(i Delta))]
      <=(ell/K)*[r'_−(ell)-r'_+(0)].

Interior derivative jumps contribute nonpositive terms. This is 1/K, not 1/K squared. K=1 is valid; an affine target interval is exact. Intersecting the lower bound with b is also safe (and exact arithmetic already has nonnegative outward slopes).

UB<=U proves existence by compact attainment, not a computed point. LB>U proves exclusion. If t>a_k, all farther coordinates are excluded by outward monotonicity, so the weak bound x_k<=t is safe; if t<a_k use x_k>=t. A large UB alone proves no exclusion. Existence at t only proves present-round movement ceilings t-l and u-t on current box [l,u], not a new bound at t. Different coordinate existence flags need not share a common feasible vector or certify a Cartesian box. U<b proves global cutoff emptiness while preserving the valid target interval. For t outside P, TARGET EMPTY has priority and no finite q interval is defined.

No conditional point, exact value, policy, exact cutoff root, integer/nonlinear incumbent, dual, reduced-cost, LVB, Farkas, basis, joint-action result, protected rebuilt region or all-future ceiling follows. A requested conditional minimizing vector requires a fresh target-pinned exact optimization and full original/source/target/objective replay; charge T_point separately. Pinning one box preserves the row tree. We decline a value-plus-policy extension here.

# T6. Improvement: nested, budgeted cell refinement

The new improvement replaces a fixed uniform grid by any finite partition 0=u0<...<um=ell. For cell [l,r] use slopes alpha=r'_+(l), beta=r'_−(r) and contributions (r-l)alpha and (r-l)beta. Secant inequalities prove the same enclosure. Its computable uncertainty is

    W=sum_cells (r-l)*(beta-alpha).

Also W<=max_cell_width*[r'_−(ell)-r'_+(0)], since the cell slope spans telescope with nonpositive interior jumps. Uniform cells recover T5. There is no claimed 1/K rate for the greedy adaptive partition; its actual W is the certificate. Cell gaps are nonnegative. If alpha=beta, monotonicity forces every interior slope to equal it, so the cell contribution is exact and needs no refinement.

Splitting at a rational midpoint m reuses old endpoint slopes and obtains just r'_−(m), r'_+(m). The new lower sum increases because every new right slope is at least its old left slope. The new upper sum decreases because every new left slope is at most its old right slope. Hence intervals nest, including a jump at m. Maintain total lower and upper contributions incrementally. A binary heap keyed by cell gap chooses a largest-gap cell; a serial index breaks ties without comparing cell objects. Initialize one cell, split at most K-1 times, and stop earlier when the interval is exact or a requested cutoff predicate is proved. Thus there are at most K cells and 2K conditional derivative calls, including both one-sided slopes at each split. A zero-gap cell is never selected while W>0. U<b may stop immediately after the first finite interval; the current checker conservatively continues unless already exact. That extra work is paid.

This is a bounded improvement to the interval contract. On easy cutoffs it can avoid most authorized slope calls. It does not promise fewer calls on every input, a better worst-case error at equal budget, finite equality resolution, a production stopping knob or a minimizing point. The checker still computes an independent exact conditional value for validation, outside the screening call and its measured scan count. Those reference solves do not enter the screening algorithm.

For an exact equality example, take r=1=x+o, x=c+d, c in [0,1/3], d in [0,2/3], o in [0,1], objective 3d. The lexicographic optimal anchor used by the checker has x=0 and b=0. Then q_x(t)=max(0,3t-1). At t=1 and U=2, any finite dyadic partition leaves 1/3 strictly inside one cell. Its derivative jumps from 0 to 3 inside that cell, so both secant inequalities are strict there: LB<2<UB. Greedy dyadic refinement remains UNRESOLVED at every finite budget, though its width tends toward zero. This is permitted, not a false exclusion or target emptiness.

# T7. Total work, actual bits, export and invalidation

After validation, cost pushing/domains and price sorting, reference setup costs T_A+O(H log(2+H)) rational/index work and total allocated records, plus actual input/map/index/evaluation/replay work. A nontrivial uniform query costs O(K T_D) work/TOTAL. Adaptive queries cost O(K T_D+K log(2+K)), including every heap push/pop, old and discarded cell, comparison, slope scan, temporary array, arithmetic record, serialized history and emitted interval. The checker intentionally retains audit histories; their O(K) bound records count. Direct branches cost O(1) scalar work only after full field validation/encoding. A finite history sums all actual query costs and T_point calls. TOTAL means every allocation over the history, including freed ones, not live space. For the scan oracle T_D=O(H log(2+|S|)); the checker is not a fast solver. For an authenticated LS oracle insert its own setup/T_D, preserving bit costs and all original antecedent conditions.

Rational operation counts are separate from bit time. Let Q_g be the product of denominators of original geometry data, for proof only. Every domain endpoint and scan quantity is selected from sums over disjoint cutsets of at most H source bounds/biases/root values. Min/max/clamp select such candidates. During leave-one-out arithmetic a constant number of these sums suffices. Thus geometry numbers have polynomial bit length in H+L. Price keys are bounded sums of original costs; derivatives are signed sums/differences of at most 2H costs. Objective potentials have bounded-depth sums of at most H squared primitive products. All original-price slopes share a fixed denominator product; no repeated denominator power is introduced by queries.

The enumeration anchor solves systems with coefficients in {0,1,-1} and rational RHS/bounds. Clearing source denominators gives polynomial-length integer entries; determinant expansion has n! terms, so Cramer's rule bounds reduced vertex numerators/denominators by O(poly(H+L)). Raw Gaussian elimination has entries expressible as determinant ratios; standard exact elimination with reductions and fixed-size unreduced operation scratch preserves a polynomial bound. Anchor costs add at most H products. Failed/singular systems also have these bounds. We claim no efficient enumeration runtime. Other anchor implementations must supply their own actual intermediate bit bound B_A; using a certified native decimal without such acquisition is not authorized.

Uniform grid denominators add K and submitted t's encoding at fixed arithmetic depth. Adaptive endpoints are dyadic affine combinations of a_k and t with depth at most K-1, so their bit lengths grow O(K), not merely O(log K). All cells share a denominator dividing the source/anchor/target product times 2^K; weighted slope sums lie on its product with the fixed cost lattice. Incremental totals have this same denominator lattice and coefficient size polynomial in K and input magnitudes; transient subtraction/addition uses a constant number of such terms. Heap gap comparisons and every discarded probe add fixed-depth cross-products. One deliberately loose per-number allowance is

    B = C*(2+H)^8*(1+L+B_A+B_query+K+log(2+I)),

for sufficiently large universal C and I the actual record count. It covers reduced fields, single-operation unreduced cross-products/gcd operands, source/heap IDs, counters and copied fields. In the uniform-only version K may be replaced by log(2+K). Conservatively pay O(B^3) elementary bit work per rational operation (schoolbook integer arithmetic and Euclidean gcd suffice), or pay actual operand costs. Charge all actual encoded bytes and serialization. This establishes finite bit closure in explicit numeric work, not polynomial time in binary K, constant-word complexity, strong polynomiality or a native runtime guarantee.

Exact rational outputs are preferred. A future dyadic interval export at grid 2^-p must round LB downward and UB upward, and re-evaluate predicates with the enclosing numbers if exact comparisons are unavailable. An exported lower variable bound rounds downward; an upper variable bound rounds upward, then intersects with the original box. An exported upper ceiling on possible movement rounds upward. At exact overflow or inability to produce an enclosing finite value, refuse export; never saturate inward. NaN, infinities, tolerance cancellation and rounded equality are not rational proofs. This task implements no native floating exporter.

Only ID/t/K/U vary on the same owned F. Rows, boxes, roots, costs, biases, fixed inputs, source bytes, evaluated coefficients, normalization or original/current maps changing invalidates geometry, prices, anchor and cached answers for the new model. Reacquire and pay all setup. Hashing unowned sources reads every byte; a hash alone does not prove completeness or original row validity. No answer is fed into later geometry or costs. Tightening a native bound changes F, even if an earlier bound remains logically valid. Reuse on that changed LP needs a new acquisition; this packet proves no incremental update mechanism.

# T8. Baselines, originality limits and improvement dispositions

Interval consistency alone computes exact uncut projections in O(H); unit-objective ordinary OBBT on this entire complete model needs no economic derivative engine. If all pushed terminal prices of a component equal s, summing its rows gives sum z=h_r-sum b_v, so that component's objective is constant. Its exact conditional values then follow from interval consistency plus the other components' attained minima. Retain fixed priced terminals when checking equality. This stronger baseline precedes the derivative machinery. An existing cutoff-feasible point gives immediate existence at its coordinates; convex mixing of already acquired points gives further witness ceilings. Neither operation acquires missing points.

An elementary price test is also fair. For any coordinate k, rational theta and paid lower bound `L_theta<=min_F(V-theta*w_k)`, `q_k(t)>=L_theta+theta*t`. This follows by restriction to w_k=t. Maximize with any other valid lower bounds. Exact shifted minimization or a valid native dual costs its actual acquisition/replay; there is no free price LP. An existing primal upper witness may settle existence more cheaply. Current LP reduced costs, bound propagation and warm optimization may already provide such useful information. Our fixture speed illustration counts scan calls only and compares one uniform and one adaptive interval query, not a dominant native price implementation.

A fresh exact forest optimization returns exact conditional value with a full original primal, while this engine returns an interval without a policy. For few queries, strict accuracy, large numeric K, frequent invalidation or dense witness demand it may dominate. The original LS comparison retains exact IR/BT07 responses on both the original objective and a separately owned pushed-cost objective, with fixed nonzero terminal support counted; BT08/BR policy profiles and actual setup root covers; capped QP/HG profiles with their own policy, actual support and error/cap costs; and exact FB/BT06. Equal numeric budgets do not mean equal accuracy or output. We do not rebuild any of those engines or claim a uniform advantage over them. BT09 handles complete TTSP flow networks with a different topology and exact endpoint/profile contract; its unchanged proof is only related context.

I1 cost push, signs, literal fixed terms: implemented and checked. I2 linear-time proper outside exclusion: implemented and checked. I3 derivative inversion with complete ties and reflection: implemented and checked. I4 uniform finite 1/K interval: implemented and checked. I5 adaptive nested partition, exact affine cells and cutoff early stop: implemented and checked. I6 heap/incremental sums instead of quadratic rescanning: implemented; all heap/history costs paid. I7 intersect lower bound with b: implemented. I8 all-equal-price exact route: proved as a stronger baseline, declined as an additional engine branch because no production consumer is released and the existing checker already verifies resulting exact values. I9 elementary price/known-primal test: required comparator, not reimplemented as another oracle. I10 numeric cap/equality guarantee: declined; no such validity or runtime guarantee follows. I11 minimizing policy, exact response/root, dynamic bound-update cache and generic shared API: declined as BT07/BT08 or a larger unproved scope. I12 native adapters/new public knobs: declined without a complete admitted current input, useful consumer and positive payoff. I13 source omission/partial forest witness authority: declined; neither original gas model qualifies. I14 repeated source parsing and full old-report reviews: declined; freeze originals and review only this packet and affected contracts. Every identified material improvement has a disposition; no unresolved implementation promise is hidden in the handoff.

Classical facts used here are tree dynamic programming, convex marginal exchange, price inversion, Riemann/secant enclosures, exact LP vertex enumeration, binary heaps and dyadic refinement. The retained Wainwright–Jaakkola–Willsky and de Givry–Schiex–Verfaillie texts attribute tree conditionals/separator independence and caching; their discrete statements are not continuous oracle implementations. The contribution is a bounded contract and its local adaptive composition, not a publication-priority assertion. The four manuscript sections, October 3 remaining-benefit and September 22 iterated-OBBT notes distinguish a frozen LP, acquired witnesses, paid bookkeeping and rebuilt-box/all-future claims. Our intervals establish present-round scalar facts only. Those complete originals are frozen; unchanged antecedent proofs are not re-reviewed.

# T9. Separate source/cost decisions and exact checks

Discopt and SCIP source dispositions are separate files. Authentic complete selected source bytes pass Git blob and SHA256 checks. Each complete selected model has a static original-column/row/objective map, including restrictions that defeat admission; no model code is executed. This is not a complete evaluated current native LP map. The missing source-to-current-consumer bridge is explicitly OPEN for each solver; a conservation snippet, retained archive header or mathematical proof cannot fill it. The complete source-to-current route would have to map all original restrictions through extraction, transformations, cuts, domains, objective normalization and current consumer state. No actual native admission, paying workload or net speed evidence is established. Both decisions are independently DEFER.

The new stdlib checker uses exact vertex enumeration solely on eight small direct fixtures. It compares the scan oracle with lower convex hulls of all original vertices, independently of the clamp/price recurrence, at every hull side and segment midpoint. A linear image of a polytope is the convex hull of its vertex images, so these hulls give exact conditional minima. It checks all true projections against vertices, original/pushed objective identities, raw repeated/zero occurrence replay, signed biases/root costs, both reflection directions, ties, fixed/unary/terminal-free/empty/disconnected cases, infeasibility, invalid fields, unsupported extra rows and out-of-projection targets. There are 1,856 uniform/adaptive cutoff queries, 80 derivative comparisons and six explicit invalid/unsupported cases. The nondyadic equality fixture remains unresolved at budgets 1,2,4,8,16,32. One easy-cutoff fixture uses 8 quantity scans adaptively versus 800 uniformly at budget 100; no wall time or solver saving is claimed. Coverage is bounded; malformed-complete-source parsing and a fast persistent LS implementation are not validated by these fixtures.

`inputs/origins.json` records exact physical/Git originals, sizes and hashes. `checks/static_sources.py` authenticates them without imports and retains all 130 named-file/pattern screens, including negatives and the 12-hit display cap. Screens prove only those literal results. Full mathematical and affected-contract review obligations are T0-T9 plus checker/reference independence, numeric/TOTAL/export ownership, both solver decisions and artifact consistency. Two non-author scoped reviews bind the final core-manifest digest. Rejected candidates, failed/truncated investigations, revisions and review preparation remain indexed. The final seal hashes all packet files except itself; it releases neither solver code nor external report integration. Stop at that seal; ROOT owns integration and any later implementation gate.
