**Independent mathematical review: product/category and local/image, R1**

The displayed mathematical claims in chapters 32 and 33 are accepted under their stated assumptions. One source-completeness revision remains before claiming that every assigned mathematical type is reconstructed: chapter 32 omits the general-polytope vector-state extension in the endpoint source. This is a documentation/coverage finding, not a counterexample to its scalar proofs. Chapter 33 has no required mathematical revision in this review.

Only this Markdown file and its companion JSON were written. No author document, theory note, source code, original ledger or runtime input was edited.

**Finding R1-01 — vector states over a polytope (medium; source completeness)**

The primary [endpoint note](/home/sgusev/repo/minlp-notes/solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/concave-state-endpoint-reduction.md:15) explicitly extends the fixed-activity concavity argument to a vector of states over a polytope. [Chapter 32](/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/report/chapters/32-product-category-extensions.tex:294) gives scalar endpoint proofs and a coordinate-wise extension with up to `2^k` vertices. That reconstructs the box case, not the general-polytope case. Its exact source entry is correctly called `substantive_scoped_proof`; its scalar claim remains valid. The 42-source assignment join must not be promoted to complete source-body mathematical coverage.

A concrete boundary is the diamond `P={z: |z1|+|z2|<=1}` with `h(z)=-(z1^2+z2^2)`. The cost is jointly concave and has its minimum at the diamond vertices. The four corners of its coordinate bounding box are infeasible. Independent coordinate replacement on the box does not establish the polytope result. This is an analytic example; it was not executed.

A sufficient bounded correction is the following theorem and proof, added beside the existing endpoint results and mapped in that source's coverage record:

Let `P` be a nonempty compact polytope, `X` a state-independent feasible activity/discrete set, and `F(x,b,z)=f(x,b)+g(x,b)^T z+h(z)`, with finite concave `h` on `P`. Every product bound, original row and expression domain must permit each vertex substitution for the same `(x,b)`. Expressing `z` as a convex combination of vertices gives
`F(x,b,z)>=sum_v theta_v F(x,b,v)>=min_v F(x,b,v)`.
Consequently `inf_(X times P) F=min_v inf_X F(x,b,v)`. An original vertex optimizer additionally needs attainment at a vertex realizing that minimum; compact `X` and continuity suffice. Combine vertex floors by minimum and original-feasible uppers by minimum. Vertex enumeration can be expensive; the theorem supplies neither a uniform polynomial bound nor native/performance qualification. Explicitly distinguish this result from coordinate-wise replacement on a box.

No implementation or experiment is needed for this correction. Alternatively, explicitly retaining this subclaim as unreconstructed would make the coverage disposition accurate, but would leave the requested all-types reconstruction incomplete.

**Scope and evidence**

Both complete chapters were read: chapter 32, lines 1–1348, and chapter 33, lines 1–886. Every assigned primary note body was read as text: 82 paths, 220,295 bytes and 1,548 lines. The exact group counts are U07 14, U08 23, U09 5, U10 25, U11 12 and U12 3. All 82 path/SHA pairs match the audit and immutable r243 manifest; there are no duplicate paths or content hashes in this assignment.

The author declarations comprise 71 scoped proof records, eight contract summaries and three design dispositions. Those are source dispositions, not independent algorithms, tests or whole-source approvals. All declared locations and stronger/base references resolve in the checked chapter 20/32/33 label set. The endpoint polytope omission is the only additional source-body mathematical type identified as missing. The inherited 235-source/166-study namespaces, the original 204-note finite assignment and the broader universe remain separate.

The complete handoffs were read. The coverage JSON files were fully parsed; their top-level authority/counts and every assigned source's identity, mathematical claims, limits and location fields were inspected. The code/static-source and raw-evidence assertions in those files were not independently repeated. Chapter 20 was read only at lines 23–95 and 744–972 for the transfer, category, state-envelope and containing-core dependencies. Its other mathematics was not reviewed. The universe JSON was fully parsed for U07–U12 assignment records and selected group metadata; the rest of that 3.2 MB inventory did not receive mathematical review. The audit Markdown's U07–U12 passages at lines 65–105 were read, with additional opening/context passages only. The manifest was parsed for the 82 assigned entries.

Before/after hashes for all 97 recorded inputs are in [the companion JSON](independent-math-product-local-r1.json), together with exact paths, sizes, line counts, read ranges, per-source labels and the independent proof disposition. The first explicit snapshot was at `2026-10-25T11:26:01.681119+00:00`, after initial rules/chapter/handoff and metadata reads and before the primary-body mathematical review. The final snapshot was at `2026-10-25T11:38:44.206842+00:00`. All 97 hashes match; no claim about pre-capture immutability is made.

The chapter identities at both snapshots are:

- Chapter 32: `6be1443ff7d32b398f4a9dcdbc0005fd4cd5e7c65242750414d889bf3bba592e`.
- Chapter 33: `57f61984db62e8f5b0da52ecd4b0c6ab651a02fabaf2097eba14f1a8b3cc4fe3`.
- Universe audit JSON: `484e805be14e09535dfb99440badd8ca03045eac0bda5fcab377e1b7107e6d37`.

**Independent proof conclusions**

The following conclusions come from the displayed arguments checked against the primary bodies. Each source name is relative to the retained r243 `compiled-source-r243/theory/` directory. The JSON maps every one to its exact path, before/after hash and chapter labels.

**P01: Scalar conditional oracle.** Sources: `shared-state-scalar-global-search.md`. Locations: `sec:product-ext-r89`.

The derivative q-a/(2 sqrt(s+x)) is increasing, so its sign and the stationary equation give the displayed clipped rational minimizer. Compare its on cost, including the fixed charge, against the off baseline. Exchange proves selection of up to K negative increments; separate rational lower ordering and feasible upper choices avoid assuming an irrational order. The infimum of the fixed-set affine state costs is concave. Its endpoint lower chord and the nonnegative Bernstein partition give a node floor. Complete interval coverage and original-feasible upper witnesses give the global gap.

Independent boxes, at-most cardinality, s>0, positive root coefficient and redundant signed product bounds are essential. M=0 and fixed state are direct cases. No extra balance is solved by this independent selection.

**P02: Semicontinuous off projection.** Sources: `semicontinuous-off-state-dominance.md`. Locations: `sec:product-ext-r88`.

For x>=m>0, replacing d z by its state minimum bounds the on-minus-off difference below. The same convex clamp on [m,M] computes that bound. A nonnegative certified margin makes the off projection nonincreasing only when every original row allows it. This transfers infima; optimizer existence additionally requires attainment.

Positive demand and exact balances can prevent the projection. At m=0, a negative fixed charge makes empty-on strictly preferable to off and cannot be erased.

**P03: Affine corridor reuse.** Sources: `affine-value-corridor.md`. Locations: `sec:product-ext-r90`.

Concavity places the conditional value above the chord of endpoint lower values. One fixed feasible activity/binary witness supplies an affine upper cost across the whole interval. Their affine difference is bounded by its endpoint maximum. Containment of each reused leaf and complete coverage preserve the certificate. The polynomial and cost errors must fit inside the final gap budget.

A positive fixed corridor width cannot certify a zero-gap request. Relative allowances require a proved magnitude bound; U*<0 supplies |f*|>=-U*. A reused witness is an upper witness, not an optimizer at every new state.

**P04: Constant regimes and exact slope counts.** Sources: `constant-conditional-activity-regimes.md`, `few-slope-count-master.md`. Locations: `sec:product-ext-r92`, `sec:product-ext-r93`.

Boundary derivative signs certify constant zero/full activities; d=0 and M=0 are separate constant cases. Within each exactly equal-slope group, exchange selects the cheapest intercepts for every count. Enumerating every admissible count vector is complete. In the special p<=0 double-well quartic case, z<0 has value at least the constant, while z=1 has value at most it; [0,1] is nonincreasing and [1,U] is convex. This proves the stated restriction even for signed lower bounds.

Constant activities need not imply constant binary choices. Count enumeration is polynomial only for fixed group count. Positive aggregate slopes and other state polynomials require global scalar certification.

**P05: Endpoint and separation theorems.** Sources: `concave-state-endpoint-reduction.md`, `theory1739.md`, `theory1746.md`. Locations: `sec:product-ext-r91`, `sec:product-ext-r94`, `sec:product-ext-r95`.

Fixed-activity concavity proves endpoint sufficiency. More generally, exact division of the quartic chord residual gives (z-L)(U-z)Q(z); checking the quadratic's endpoints and any interior minimum proves the above-chord condition. For endpoint lower totals A<=B and m=min Q<0, the lower function exceeds A by at least t[(B-A)/W+(W-t)m], nonnegative under B-A>=-m W^2. Otherwise min(A,B)+min(0,m W^2/4) remains a floor.

The endpoint theorem requires a common state-independent feasible set. Lower enclosures alone do not establish exact endpoint ordering or attainment. The interior-well and equal-endpoint counterexamples correctly limit the conclusions.

The final paragraph of concave-state-endpoint-reduction.md (line 15) gives a jointly concave vector-state reduction over a general compact polytope. Chapter 32 reconstructs the scalar and box-coordinate cases, but does not state/prove this general-polytope extension. See R1-01.

**P06: Endpoint reformulation and monotonicity.** Sources: `theory1750.md`, `theory1759.md`. Locations: `sec:product-ext-r96`, `sec:product-ext-r97`.

For each binary endpoint selector, the four hull inequalities force w=e x, giving exact product reconstruction and endpoint state cost. Under the endpoint theorem this preserves the value and an attained optimum. The cardinality-box extrema of the state slope are attained by filling up to K favorable coordinates. Adding rigorous derivative bounds proves monotone projection to one endpoint. Both unfinished endpoint floors must be retained when that gate fails.

The rewrite preserves optimal value, not every interior-state point. Concave activity minimization does not become convex. Extra independent rows make the box slope extrema outer bounds; they do not authorize the independent conditional solver.

**P07: Nested caps and nodewise outer search.** Sources: `theory1766.md`, `theory1774.md`. Locations: `sec:product-ext-r98`, `sec:product-ext-r99`.

When each product interval contains zero, the signed division formulas give the true nonnegative activity caps. They expand toward zero. Combined with the correct objective monotonicity, this proves projection to the specified endpoint or zero anchor. On a sign node, the nearest-zero cap contains every true conditional set; the relaxed fixed-set value is concave and yields a valid lower chord. With slope bound G and state derivative bound H0, the chord plus h is at least the original-feasible anchor optimum minus (G+H0) times node width.

Only the true anchor cap can supply the anchor upper witness. Far relaxed optimizers are lower-only. Shrinking all covering widths and certified errors proves positive-absolute-gap termination without continuity of the true conditional value at zero; no adaptive runtime bound follows.

**P08: Exact zero-product branches.** Sources: `theory1776.md`, `theory1790.md`. Locations: `sec:product-ext-r100`, `sec:product-ext-zero-pruning`.

If all x_i z vanish, either z=0 or all affected x_i vanish, proving the exact union. Each branch retains all original rows and its own feasibility check. In the independent class the all-zero-activity branch still selects beneficial empty-on charges and globally minimizes h. Branch floors and feasible uppers combine by minimum. A competing branch floor at least the incumbent can stop refinement without deleting its lower certificate.

Zero outside the state interval or an exact positive resource demand can empty a branch. A partial zero set leaves unaffected variables to solve. Tiny nonzero bounds and unsigned aggregate-zero arguments do not establish the disjunction.

**P09: Concave options, exact-balance categories and sorting.** Sources: `theory1797.md`, `theory1815.md`, `theory1844.md`. Locations: `sec:product-ext-r101`, `sec:product-ext-r102`, `sec:product-ext-r103`.

Concavity puts an independent on minimum at an on-interval endpoint, retaining off separately. For an exact equal-effective-cap balance, two interior coordinates permit opposite resource-preserving perturbations, so a vertex has f full items and at most one residual item. Fixed binaries and concavity give a vertex minimum. Full/partial/empty/off counters enumerate this family. The activation counter can be removed only when E=0 or every remaining negative empty charge fits for every candidate; one sorted full-increment prefix and an excluding-j prefix then optimize each partial choice.

R=0 retains empty-on when K>0; K=0 leaves only off. Positive minimum loading changes the family. Mixed convex coupled costs, arbitrary unequal capacities and additional continuous rows do not inherit this master.

**P10: Flow, Monge and compressed assignment certificates.** Sources: `theory1855.md`, `theory1896.md`, `theory1913.md`, `theory1929.md`. Locations: `sec:product-ext-r104`, `sec:product-ext-r109`, `sec:product-ext-r110`, `sec:product-ext-r111`.

At full flow, the three sink-entry quotas sum to n, forcing the full/partial counts and enforcing the empty allowance. Each assignment has an equal-cost integral flow and conversely. Nonnegative reduced costs on every residual arc certify optimality by cycle decomposition. Adjacent Monge inequalities telescope, and inversion exchanges prove the ordered full/partial and negative-empty prefixes. Switch witnesses have distinct tail categories on a simple compressed path/cycle and therefore are distinct items. The lifted item potential pi_i=pi_A-c_i(A), with suitable source/sink potentials, permits the final original-arc check. Minimum-cost partial-flow induction and a constant number of membership changes per augmentation justify the fixed-category lazy-heap arithmetic bound.

Negative costs require valid shortest paths/potentials. Full-network verification remains authoritative. Fixed-count sink elimination is not valid for the interval corner network. Lower and upper matrices may need different orders; no unrestricted cycle-repair bound or bit/runtime bound is claimed.

**P11: Uniform loading and fixed capacity types.** Sources: `theory1870.md`, `theory1987.md`. Locations: `sec:product-ext-r105`, `sec:product-ext-r119`.

Conditioning on q on items and subtracting the common lower loading reduces the active box to capacity H-ell. The one-interior-coordinate argument gives exact lower/full/partial/off counts, and minimizing over all feasible q is complete. For t positive exact capacity types, enumerate every full-count vector and residual partial type; type-restricted assignment arcs and the shared empty allowance represent each vertex. Taking the minimum over every retained case proves the floor and exact conditional value.

ell=0 uses empty-on; ell=H needs an integer count; ell>0 and R=0 force q=0. Type counts and partial availability are checked. The conservative generic bound is O_t(n^(t+2) log n); the sharper compressed bound remains conditional. Neither near-equal type clustering nor variable t has the fixed-t guarantee.

**P12: Balance identities and one-solve slope envelopes.** Sources: `theory1871.md`, `theory1872.md`, `theory1888.md`. Locations: `sec:product-ext-r106`, `sec:product-ext-r107`, `sec:product-ext-r108`.

The complete d=gamma w identity and exact balance make the state interaction gamma R z, separating allocation and scalar state only under independent feasibility. Equal-effective-cap slope extrema follow from resource exchange, or the displayed threshold dual inequality with equality at the greedy fill. That fill uses the minimum necessary support and respects K. From one lower value L0, signed slope extrema give the two lower lines; a fixed feasible witness gives the upper line. Their width is at most U0-L0 plus slope spread times maximum anchor distance.

R=0 and full population need no nonexistent next ratio. Approximate alignment is a gap bound, not an equality. Extra quotas can destroy greedy attainment while leaving an outer bound valid. Nonredundant state-dependent product bounds can prevent separation.

**P13: One assignment, stable regimes and breakpoint coverage.** Sources: `theory1945.md`, `theory1956.md`, `theory1960.md`, `theory1973.md`. Locations: `sec:product-ext-r113`, `sec:product-ext-r114`, `sec:product-ext-r115`, `sec:product-ext-r118`.

A lower-cost optimizer evaluated at upper costs gives a feasible upper with width equal to its selected interval widths. If one assignment is optimal at both state endpoints, every affine competitor difference has the required sign throughout. Complete residual difference constraints characterize potentials and hence optimality; eliminating the potentials gives a convex state interval, closed also because the competing assignment set is finite. Enumerating every simple four-category cycle and item witness yields affine expressions with at most four switches. Between all nonconstant roots their signs cannot change, so an interior optimum remains optimal on the closure.

Different endpoint roles do not prove stability. Fixed potentials give only a sufficient interval; LP discovery requires exact certificates. The O(n^4) root superset and O(n^5 log n) assignment work are fixed-topology rational-surrogate statements, with true-cost and scalar errors separate.

**P14: Adaptive chords and endpoint refinement limits.** Sources: `theory1993.md`, `theory1965.md`. Locations: `sec:product-ext-r120`, `sec:product-ext-r116`.

Subtracting the chord from the two extreme-slope upper lines bounds the concave value/chord gap by W(gmax-s)(s-gmin)/(gmax-gmin), at most W times slope spread divided by four. Equal slopes give zero gap. Complete refinement with shrinking cost/scalar errors establishes positive absolute accuracy, while budgets permit open bounds. For a fixed endpoint set, every attainable upper is at least A, so A-L is unavoidable. Under relative r<1, U-L minus the max-magnitude gap threshold increases by at least (1-r) times any increase in U, proving that failure at A persists.

The refinement screen gives no stronger floor and can sacrifice upper tightening useful elsewhere. It does not cover changed endpoint sets or relative r>=1. No favorable adaptive node count is proved.

**P15: Laminar quotas and lower-bounded flows.** Sources: `theory1972.md`. Locations: `sec:product-ext-r117`, `sec:product-ext-lower-flow`.

The quota tree represents nested upper capacities. Compressing item switches while retaining every tree residual arc preserves a shortest augmentation: simple paths use distinct tail leaves and an unassigned first item; nonnegative cycles can be removed. Starting from zero minimum-cost partial flow, induction proves minimum cost at each value. For general lower bounds, f=ell+v gives Bv=b-B ell and retains c^T ell. The dual D(pi)=-pi^T b+sum[ell max(0,r)+u min(0,r)] follows by minimizing each reduced-cost term over its bounds. Feasibility and the residual signs attain that lower bound.

Lower quotas require an actual feasible start and minimum-cost initialization or cycle optimization. Reverse capacity is f-ell. Crossing quotas and arbitrary extra item incidences do not fit the fixed tree. The O(n log n) bound excludes rational bit costs and variable tree size.

**P16: Interval resource and asymmetric monotonicity.** Sources: `theory2004.md`, `theory2023.md`, `theory2042.md`. Locations: `sec:product-ext-r121`, `sec:product-ext-2042`, `sec:product-ext-r122`.

A fixed-binary vertex has either no interior coordinate or one interior coordinate with an active resource boundary. Thus corners with an integer full count in range, plus the distinct nonintegral endpoint equality families, cover the conditional minimum. The mandatory full quota forces every value-kmin initial unit to be full; choosing the cheapest kmin full costs proves starting optimality including its nonzero cost. Subsequent reverse capacity is full flow minus kmin. At full assignment the sink remains in residual cycles; the one-item off/empty/full example exhibits the missed improving cycle if it is removed. Nondecreasing variable costs permit lower-resource projection with binaries held fixed.

Fractional coincident boundaries are one family; integral boundaries are corners; an empty corner range does not erase feasible partial-boundary families. The derivative-at-full test includes zero-shift continuity and zero caps. q<=0 alone fails for sqrt(x)-x. Upper-resource projection additionally needs true nonincrease and a feasible extension without increased activation charge.

**P17: Containing cores and complete Lagrangian bridges.** Sources: `theory1942.md`, `relaxation_plan2044.md`, `theory2057.md`. Locations: `sec:product-ext-r112`, `sec:product-ext-plan2044`, `sec:product-ext-r123`.

Keeping all variables, bounds, domains and the whole objective while omitting named rows gives a containing core. Updating each activity, product, binary, state-linear and constant coefficient exactly proves F_lambda=F+sum lambda g over that core. Nonnegative normalized inequality multipliers and unrestricted equality multipliers then imply F_lambda<=F on original feasible points, so any verified modified-core floor transfers. Subtracting the exact penalty from a witness upper recovers an original objective upper only after complete original feasibility checks. If a rounded model overstates the intended modified objective by at most E, subtracting E from its floor is valid.

A violated core winner is lower-only and does not prove original infeasibility. Negative inequality multipliers fail even on a redundant row. The two-item K=1 example has dual optimum 1/2 and primal optimum 1; positive concave root additions preserve the gap. Fresh canonical data, full expressions and original offsets remain part of admission.

**P18: No-benefit screens and bounded dual optimization.** Sources: `theory2064.md`. Locations: `sec:product-ext-r124`.

Any checked core-feasible value upper Ucore bounds that core optimum above. If Ucore<=an existing original floor B, no exact solve of that same core can improve B. For a nonempty witness set, each u_i+lambda g_i upper-bounds the dual; their minimum is a piecewise-affine upper model. Its maximum on the declared box is attained at a box endpoint or line intersection. Verified lower values evaluated inside that box and the upper-model maximum enclose the boxed dual optimum.

The screen adds neither an original floor nor an original-feasible point. Upper-model values are not lower certificates. Box closure excludes neither better multipliers outside it nor a nonconvex primal gap; obtaining B has a real cost.

**P19: Two-witness segment recovery.** Sources: `theory2077.md`. Locations: `sec:product-ext-r125`.

Convex activity interpolation preserves the same boxes and exact balance. Exact activity-only omitted rows cut [0,1] into a closed interval, point or empty set. Integer binaries covering the positive-support union are feasible when its size is at most K. For fixed admissible binaries the activity objective is concave in theta, and its infimum over state is still concave, proving endpoint sufficiency. Interior theta has exactly the union support; at theta=0 or 1, reoptimizing zero-throughput charges only improves the endpoint. Global scalar state certification and full original checking then supply an upper witness.

This construction supplies no global floor. Empty interpolation feasibility is not original infeasibility. Minimum loading, excessive support, state-dependent caps and omitted binary/product/state rows fall outside the endpoint-best theorem.

**P20: Factored verification.** Sources: `theory2086.md`. Locations: `sec:product-ext-r126`.

A successful enclosure check is a predicate of the exact argument, exponent and enclosure endpoints, so memoization by that complete tuple preserves the fact within an immutable run. Per-multiplier full coefficient identities and the original/core descriptor remain separate checks. A final verifier rebinds complete original and canonical data, checks lower proofs and original upper witnesses, and recomputes public gap/status.

This is a valid proposed contract, not an implemented architecture proved by related cached kernels. Mutable names, a partial key, or a caller's verified flag are insufficient.

**L01: At-most-one complete pattern facts.** Sources: `theory2097.md`, `theory2125.md`, `theory2241.md`. Locations: `sec:li-patterns`.

For R>0, positive weights and at most one on binary force exactly one active throughput R/w_i. Substituting every row and bound gives the candidate scalar domain. Inactive products must permit zero; a set of product bounds excluding zero can eliminate all patterns. Off/on endpoint enclosure sums remove known rational endpoints exactly, not uncertain correlated costs. Sparse row lookups and identical complete scalar tuples share work without removing pattern coverage. Per-item capacities require no equal-cap assumption.

R=0 needs no-on and every empty-on pattern; R<0 is impossible. Unsupported nonlinear rows/domains need separate proofs. Positive fixed-resource component admission does not inherit zero-resource or variable-resource implementation support.

**L02: Anchors, Farkas inclusion and affine transport.** Sources: `theory2132.md`, `theory2134.md`, `theory2147.md`, `theory2156.md`. Locations: `sec:li-affine`, `sec:li-transport`.

At the same state, common h cancels, and the outward constant difference plus the signed affine endpoint maximum bounds target-minus-source cost. Direct retained anchors give complete finite replacement chains. Multiplying source polyhedral rows by nonnegative rational multipliers proves every target row and the affine cost bound. Under z'=Tz+t, transformed rows and T^T s_j-s_i give the same argument. Expanding the quadratic proves all three invariance identities, including the constant identity.

Coverage cannot delete every member of a tie cycle. Enclosed midpoint constants do not define an exact hull. Farkas discovery failure is inconclusive; T need not be invertible. Transport of an interface needs complete outside compatibility, not merely local evenness.

**L03: Polynomial residual and ranked union replacement.** Sources: `theory2169.md`, `theory2170.md`, `theory2185.md`. Locations: `sec:li-union`.

Exact substitution gives the complete polynomial residual D. Nonpositive Bernstein coefficients prove D<=0 on a compact interval; a singleton is evaluated directly. Identity/reflection inverse target domains intersected with affine cost half-lines give closed replacement intervals. A touching/overlapping union covering both endpoints proves pointwise replacement. Strictly decreasing ranks and whole-target coverage compose those replacements to a retained terminal by induction.

A positive Bernstein coefficient is inconclusive. Subdivision needs complete closed coverage. Cycles, dangling targets and uncovered boundary points fail. Higher-dimensional union coverage and general polynomial region construction are separate algorithms.

**L04: Resource-band boundaries and incumbent screening.** Sources: `theory2171.md`, `theory2184.md`, `theory2183.md`. Locations: `sec:li-band`, `sec:li-screen`.

On a complete throughput/state rectangle, concavity in throughput proves endpoint coverage at each state. With affine-throughput coupling rows alpha(z)x+beta(z)<=0, each fixed-state feasible interval endpoint lies on a fixed bound or a row curve -beta/alpha. Checking all candidate curves, denominator signs and exceptional zero-denominator states gives finite boundary coverage. A common h floor plus the signed affine state minimum separately provides a branch floor for incumbent screening.

The curve objective need not remain quartic; a complete scalar solver is not supplied by finite boundary enumeration. Zero denominators can exclude a state or remove just that row. Incumbent screening keeps skipped floors and may remove tied optima; it is not pointwise dominance.

**L05: Local incidence, root correlation and proof lifetime.** Sources: `theory2197.md`, `theory2206.md`, `theory2207.md`, `theory2219.md`, `theory2220.md`. Locations: `sec:li-local`, `sec:li-roots`, `sec:li-events`.

Full private incidence and the exact decomposition F(z,w)+f_i(x,z) make an interface-preserving local replacement valid in the full model: every outside row and F is unchanged. Coalescing exact root IDs before interval bounding cancels shared coefficients, then signs select upper or lower root endpoints. A local fixing needs this pointwise certificate and terminal coverage, not a local minimizer. Signed affine difference thresholds describe when interface tightening makes a comparison valid.

Canceled operands still retain original domains. Outside-only changes preserve identity replacement only within its proved interface domain and complete incidence. Private changes, unavailable node targets, backtracking and hidden/lazy semantics invalidate reuse as stated. Threshold crossing alone is not a global proof or native event implementation.

**L06: Preservation classes and closed near-optimal sets.** Sources: `deployment_contract2195.md`, `theory2196.md`, `theory2227.md`, `theory2234.md`. Locations: `sec:li-preservation`.

Empty-domain removal preserves all feasible points. Nonincreasing covered replacement preserves the value and an existing optimizer, while strict improvement removes no optimizer. A uniform improvement delta gives f(source)>=f*+delta; delta>epsilon therefore excludes every deleted point from the closed additive epsilon-optimal set. Finite closed-region maxima give a positive rational margin when strictly negative, and ranked edge-plus-target margins compose by induction.

Equality delta=epsilon fails: costs 0 and epsilon give a deleted boundary epsilon-optimal point. Strict dominance still removes feasible nonoptimal points. Relative gaps, solution-pool settings and numerical feasibility tolerances are not additive epsilon without a proved conversion.

**L07: Variable-resource complete upper comparison.** Sources: `theory2238.md`, `theory2252.md`. Locations: `sec:li-resource`, `sec:li-resource-ratio`.

Preserving both r and z fixes active throughput r/w_i and product rz/w_i. Target normalized resource capacity and product intervals, together with every other private restriction and inactive zero state, establish domain inclusion. The cost difference is A r^p+B r+C r z+D. Since r>=0, maximizing z selects max(CL,CU), reducing to A r^p+T r+D. For A<=0 the function is convex and endpoint maxima suffice. For A>0 it is concave; T>=0 is increasing, while T<0 requires the possible stationary maximum (Ap/(-T))^(1/(1-p)).

The ratio subcase uses a lower ratio-power bound and N<=0; division by an upper positive denominator makes N/denominator larger, giving a safe upper A_U. Signs and uncertain stationary membership need certification. Zero resource includes no-on and empty-on; shifted/different powers, missing lower bounds or outside incidence cannot be ignored.

**L08: Unique retained alternative and objective translation.** Sources: `theory2259.md`. Locations: `sec:li-elimination`.

After permitted positive-resource deletions leave one alternative, private variables are exactly reconstructed by the displayed substitutions. Retaining its complete interface domain and copying outside rows gives equivalence to the retained model. From f=tilde f+C and C in [C_L,C_U], a reduced floor plus C_L is an original floor; a fully lifted feasible point or an upward evaluation with C_U gives an original upper. Offset width contributes to the gap.

Value equivalence does not restore deleted ties. Rational substitution coefficients and new bounds need exact emitted representation or a proved error bridge. Native reduced relative-gap termination does not establish the original gap.

**L09: Conditional tangent and secant proposals.** Sources: `theory2263.md`, `theory2278.md`, `theory2296.md`. Locations: `sec:li-polish`.

A finite supergradient gives f(y)<=f(x)+g^T(y-x). Exact linear minimization over a complete conditional polytope containing x makes the last difference nonpositive. Chord slopes instead form lower estimators and supply proposals only. The chapter's loose-box sqrt(x)+2 sqrt(y) example produces a strictly worse proposal, so it correctly refuses to transfer the tangent guarantee. Restricting the actual movable subset preserves affine constraints and concavity, but not discovery completeness.

Zero power bases may lack finite derivatives even when individual variables are positive. Jointly moved variables can introduce bilinearity. Numerical original-point acceptance plus a certified cost decrease is postprocessing authority, not exact feasibility or a global floor.

**L10: Rigid blocks, rank-one images and line fibers.** Sources: `theory2283.md`, `theory2291.md`, `theory2313.md`. Locations: `sec:li-image`, `sec:li-fiber`.

Exact equality row-space membership fixes every cost-relevant argument in the rank-zero case. Including the linear objective, B=HA+alpha v^T and c^T=lambda^T A+gamma v^T reduce the objective on Ax=b to a concave function of t=v^T x. A nonempty compact convex conditional domain projects to an attained interval; concavity proves that one endpoint is a conditional optimum. Along an exact feasible nullspace direction, every signed row/bound ratio defines the finite line interval, and its two endpoints contain a non-worsening line move.

Both endpoint primal/dual bounds and full objective enclosures are needed for computational exact conditional optimization. Active inequalities cannot masquerade as equalities. A line move solves only that line and preserves any preexisting equality residual. No global MINLP claim follows without outside-state coverage.

**L11: Parameter scaling and polynomial identities.** Sources: `theory2314.md`, `theory2325.md`, `theory2346.md`, `theory2348.md`. Locations: `sec:li-scaling`, `sec:li-polynomial`.

Substituting the exact nonzero diagonal row scaling into the base factorization proves the displayed parameter-uniform quotient rank bound. Full polynomial identities p=k+sum lambda h prove constancy, and p=q+sum lambda h prove affine argument reduction; checking all linear terms and constants is essential after matching quadratic terms. Single-row normalized nonconstant vectors are a sound restricted recognizer only after the full identity is checked. Equality residuals bound argument error by sum |lambda| eta, then a valid Lipschitz bound or endpoint modulus controls outer cost error.

The z x=0 example invalidates divided-row reuse at z=0. Lifted polynomial rank one is not an affine two-LP theorem; x^2 on [-1,1] exposes the distinction. Domains survive cancellation. The restricted span/lookup is not general polynomial ideal membership and can miss valid identities.

**L12: Signed constants and actual affine export.** Sources: `theory2331.md`, `theory2334.md`. Locations: `sec:li-constant`.

Signed enclosures must be summed before choosing one finite downward constant d<=L. With unchanged exact feasible set and f=g+C, any reduced floor ell_red gives ell_red+L-d<=f*. This is a lower approximation with a bridge, not an exact binary64 representation of irrational C. For affine delivery, reconstruct all variable coefficients and the total constant, require exact variable representation, round that total once and verify the actual reread objective through its column permutation.

Returned original points need the untouched objective, especially with equality residuals. An earlier downward symbolic constant does not protect later export arithmetic. Native floating floors retain numerical qualifications and original gap comparison is mandatory.

**L13: PSD/DD potentials, negative screen and rank-one clique.** Sources: `theory2370.md`, `theory2371.md`, `theory2372.md`. Locations: `sec:li-psd`, `sec:li-dd-screen`, `sec:li-gram`.

Equality subtraction retains every linear term and constant. A rational PSD factorization or the pairwise DD decomposition makes the quadratic tangent difference one-half (x-anchor)^T H (x-anchor)>=0. In a complete shared binary McCormick lift, the positive adjusted pair is at most c max(0,x+y-1)<=cY, while the negative pair is at most -a min(x,y)<=-aY. DD leaves nonnegative multiples of x_i^2-x_i<=0, proving g<=gbar=fbar and hence domination of all such affine supports. A checked global d v v^T factor is not required to be DD; its triangle support has value 3/8 at the all-half point where termwise McCormick permits zero.

The triangle example proves fractional-point strengthening, not an optimum-bound improvement; unrestricted all-zero binaries still attain zero. All block pairs, objective remainder terms and constants require an exact partition. Zeros/missing edges cannot be invented. Four real no-gain diagnostics remain source-reported negative evidence. Outward coefficient compensation is correctly signed and does not supply native qualification.

**Global conditions and authority**

The mathematical acceptance above includes the full original domain obligations: both signed product-bound directions, all rows and bounds, integrality, complete objective constants, private/interface incidence and operands whose coefficients are zero or cancel. A formal simplification of `0 sqrt(x)` or `0(1/x)` does not remove its original domain. Positive-capacity category theorems do not admit zero-capacity data by omission; zero/empty-on states belong only to the explicitly admitted families. Fixed states, zero resource, zero cardinality, zero residuals, missing partial categories, coincident boundaries, vanished row factors and empty conditional families are handled or excluded as stated.

A valid whole-objective floor is different from a whole-model exact optimum. A nonempty core's violating minimizer remains lower-only. An original-feasible witness plus rigorous objective evaluation supplies an upper; exact equality with a verified floor supplies exact optimality. Infimum identities alone do not supply attainment. A nonzero enclosure gives its actual gap, and a native numerical bound retains its numerical qualification.

This review does not approve original-source code, retained assertion-based verifiers, raw study payloads, current consumers, native registration, useful feature exposure, SCIP/Discopt parity, runtime, performance or defaults. Those reviews remain separate. The chapter implementation paragraphs and handoffs remain attributed static/source reports. In particular, derived-only and archive kernels do not acquire current native, reuse or positive-performance authority here. No extra implementation is requested merely because a theorem is not implemented. The negative-q failure, genuine Lagrangian dual gap, endpoint-refinement limitation, DD no-strengthening result and source-reported real no-gain Gram diagnostics retain their stated scopes.

No new novelty or literature claim is made. Local primary notes supplied the mathematical basis; cited literature was not independently surveyed. Report references to established principles were not used to bypass a displayed proof.

**Actual targeted operations and limits**

Scoped `cat`, `sed`, `nl -ba`, `wc -l` and `rg` reads were used. Inline Python used standard-library JSON, SHA256, path and regex operations only. It did not import a project module. Targeted document checks actually run compared the exact 42/40 assignment sets, all 82 source hashes against the manifest, chapter identities, source locations, stronger/base labels and chapter references. They passed at the recorded bytes. The 97-input rehash also passed. These were document/provenance checks, not executable mathematical tests, project verification or CI.

The initial recursive filename search was oversized and received no coverage credit. Combined U11/U12 output was slightly truncated near `theory2325.md`; a standalone full reread supplied that note's coverage. Oversized combined audit/coverage and metadata output likewise received no full-read credit; bounded source-claim/limit extracts and concise identity checks replaced it. The JSON records these read limits and the actual command shapes.

The final owned-output document check also passed: JSON parses, all 82 source records map exactly once into the 33 review bundles, R1-01 is the sole finding, all 97 input hashes remain unchanged, and both output files have final newlines and no trailing whitespace. A scoped `git status --short --` showed only the two named output paths as new/untracked; it was not a repository-wide change audit.

No project import, test collection, test or sanity script, formal proof checker, TeX compilation, native/ASL/solver call, build, benchmark, resource job, scheduler job, CI status/log inspection or delegated work ran. No tests or sanity scripts were prepared. The only remaining requested action from this review is the bounded R1-01 report/coverage correction.

