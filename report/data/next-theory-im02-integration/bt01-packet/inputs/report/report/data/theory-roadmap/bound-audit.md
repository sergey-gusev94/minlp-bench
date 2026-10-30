# Bound-tightening research audit, 2026-10-29

## Executive finding

The October 26 bound-tightening directory contains a substantial **reviewed theory backlog**, not an already demonstrated solver-speed backlog. Its final October 29 status records 68 frozen packages and 860 accepted artifact identities. These counts include supporting results, examples, corrections, audits and composition contracts. They are not counts of algorithms or future pull requests. No solver integration or large benchmark campaign was performed in this study; the report explicitly says so at `research-20261026-bound-tightening/REPORT.md:523–530`. The preceding adaptive-OBBT policy saved LP calls without establishing net solver savings.

I would budget **12 possible implementation families for each solver** as an intentionally broad planning inventory, with **four first-tranche candidates per solver** (BT01, BT02, BT03, BT05). The remaining eight depend on detecting a useful native workload and favorable costs first. Some would be dropped or merged into an existing implementation once that scan is done. Twelve is an editorial grouping of distinct interfaces, not a theorem, commitment, or a prediction that twelve PRs will pass performance gates. One family per solver is a useful feature-level PR estimate; actual backend/adapter splits may differ.

The current report's 40 mathematical implementations do not cover these methods: the campaign explicitly excluded OBBT, protected boxes, residual dual reuse and pooling witness repair. This audit therefore expands the **future roadmap**, without invalidating the report's statement that its selected comparisons are complete.

## Source and implementation boundaries

- Notes root: `/home/sgusev/repo/minlp-notes/`.
- Principal study: `research-20261026-bound-tightening/`.
- Current source summary: `README.md`, `REPORT.md`, `ASSESSMENT.md`, first sections of `WORK.md`, `reviews/ACCEPTED.md`, and individual `directions/*/CURRENT.md` where supplied.
- The study's current parent report says the latest LS/BR/CQ/RC/IR and other accepted contracts have two independent agent mathematical reviews, with version reconciliation. That is useful review evidence, not external peer review or formal verification.
- Local notes HEAD is `6b3f53d3b11cd1233c3001ea8c206df2af90a301`, but the entire October 26 directories are **untracked** in that checkout. A GitHub blob URL at this HEAD would not preserve these sources. Capture local paths, sizes and SHA256 in the report provenance if using them.
- Discopt local main is `8740242d1688072bd9b444cc106a5b2370ccad86`; SCIP local main is `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. These checked-out mains are not the complete collection of campaign feature branches, and the current SCIP report uses a later corrected baseline AB5. Existing report scope inventories were consulted to avoid double counting.
- Existing Discopt OBBT is in `crates/discopt-core/src/bnb/obbt_sweep.rs` and `presolve/obbt.rs`: the native warm-started min/max directional sweep already exists. Moving the Python loop into Rust is therefore not a new theory feature.
- Existing SCIP `src/scip/prop_obbt.c` already has trivial LP-primal filtering (default true), aggressive filter rounds (default false), generalized variable bounds (default true), cutoff rows and bilinear-inequality generation. `createGenVBound` begins around line 523; `filterExistingLP` is used after directional solves around 1987–1991. Reintroducing these principles is not a new SCIP development.
- Current campaign scope locators: `/home/sgusev/worktrees/minlp-campaign-report/report/data/campaign-scope/scope-audit.md` (excluded directions), `final-coverage-audit.md` (selected finite methods), and `discopt-inventory.md`/`scip-inventory.md` (existing baseline behaviors). The latter explicitly exclude A02 dual reuse and H02 OBBT from the selected campaign.

## Deduplicated candidate register

Effort below is judgment for one solver after a useful target has been identified. Small is roughly 1–3 engineer-weeks, medium 3–6, large 6–12; these ranges include a conservative native implementation, narrow correctness checks and preparing qualification, but exclude queue time and unpredictable numerical/debugging work. They are not elapsed-time promises. Shared mathematical work can be reused across solvers, but SCIP and Discopt adapters still need separate source ownership, arithmetic and publication contracts.

### BT01 — Transport a bank of residual-corrected certificates through matched rebuilds

**First tranche; medium; one candidate per solver.**

Primary source: `directions/amortized-dual/RESULTS.md`, M1/M1a/M2/S1/V1 and sections 2–3; supporting `directions/facet-migration/main.md`. Both have paired scoped review and exact finite checkers. No native implementation or speed measurement.

Fixed nonnegative multipliers yield a monotone residual-corrected support bound under nested **matched** McCormick rebuilds. An exact decomposition includes endpoint-product gains and residual cancellation. S1 maintains many certificates and fixed primal witnesses by changed incidences rather than rescanning every record. V1 provides validity/gap regions for a specific stored pair.

Potential saving: avoid fresh endpoint LPs when transported dual and primal bounds already close the required gap. Native destination: Discopt OBBT sweep/relaxation rebuild; SCIP OBBT and genvbounds. Increment over SCIP LVBs must be specifically the matched coefficient-change transport and complete sparse event accounting, not dual reuse itself.

Requirements: stable row/corner/column identities, nonnegative sign-checked multipliers, finite residual support, node/cutoff scope, directed arithmetic and witness revalidation. A row rescale, refactorization, new cut or replacement is not a matched row without a proved record transform. Dense incidence can erase savings; monotone corrected bounds are not guaranteed to be tight. Do not count facet migration or the old scalar dual-fusion optimizer as extra PRs.

### BT02 — Face-first protected-box discovery from existing primal projections

**First tranche; medium with an existing exact repair oracle, otherwise dependent on BT04/BT06; one candidate per solver.**

Primary source: `directions/face-first-discovery/main.md`, FD0–FD4 and sections 2–5; `directions/witness-discovery/RESULTS.md`, R1–R5; `directions/forest-cutoff/RESULTS.md`, FC0–FC5; numerical extension `directions/tolerance-aware-discovery/RESULTS.md`. All have their own paired review entries. Exact finite checkers exist; no native integration/measurement.

Recover the greatest box certifiable by one finite reservoir by testing only current face candidates. At most `2*n*k` exact repair/minimum calls replace potentially quadratic whole-reservoir peeling. A final scan obtains the greatest entire subpool if needed. A cutoff filtration reuses immutable projection and side-row data across cutoffs.

Potential saving: stop repeated OBBT once checked face witnesses protect an economically sufficient box. This is most appealing when reservoir size k is large relative to dimension n. It does not find the largest box among arbitrary new points or convex combinations.

Requirements: exact empty-slice oracle for deletions; failed heuristic repairs cannot justify deleting a point. Box changes invalidate successful repairs unless revalidated. Tolerance-aware positive results require genuine rebuilt cutoff-feasible inner witnesses, not merely approximate or outer diagnostic points. The returned protected box is a diagnostic movement ceiling, not an installable replacement search domain. Integer rounding, branching, new cuts and cutoff changes require explicit scope treatment.

### BT03 — Objective-relevant OBBT stopping and endpoint precision

**First tranche; small/medium for objective-only AF1, larger for general coupled rows; one candidate per solver.**

Primary sources: `directions/anchor-free-value/main.md` AF1/AF2, `directions/objective-benefit/main.md` T1–T5, `directions/inexact-precision/main.md` P1–P4. Generalized witness implementations belong to the same family: `component-local-ceilings/RESULTS.md` CL1–CL4 and `movable-block-ceilings/RESULTS.md` MB1–MB4. These have paired scoped review and exact example checks; no native qualification or measurement.

AF1 automatically rebuilds a diagnostic-box feasible witness for objective-only quadratic/bilinear products and certifies loss from leaving **one frozen round** unfinished. T1–T5 instead repair touched products and certify a ceiling for **all future tightening restricted to a specified coordinate set**, retaining fixed rows/cutoff. Component-local ceilings reuse validated values in unchanged components; movable blocks enlarge the input proposal class but remain T5 witnesses at the chosen input.

Potential saving: stop endpoint solves when their remaining potential improvement of the relaxation objective is below a chosen tolerance, and spend precision on economically relevant queries. The narrow objective-only AF route is easier to test than a fully automatic general coupled recourse method.

Requirements: actual validated LP point/lower certificate, correct product ownership, checked cutoff and fixed state. Diagnostic boxes are not valid search boxes. An objective ceiling is not a bound on pruning, later LVB usefulness, numerical conditioning or total solve time. Individually useless actions can jointly help; the sources give a four-variable counterexample. General coordinate scheduling in `coordinate-allocation/RESEARCH.md` A1–A4 needs a verified uniform comparison matrix, invariant domain and enforceable complete costs; do not promise that automatically for generic MINLP. Treat it as a later extension of this family, not another immediate PR.

### BT04 — Batch native P-form pooling singleton/star/ratio screens

**Coverage-gated; medium; one candidate per solver.**

Primary sources: `directions/native-model-bridge/RESULTS.md`, `native-simultaneous-screening/RESULTS.md` NS0–NS6, `native-ratio-screening/RESULTS.md`, `star-local-actions/RESULTS.md`, `native-small-pool-cuts/RESULTS.md`. Paired scoped reviews and exact small checkers, no native performance qualification.

After fixing physical inputs in an uneliminated concentration P-form model, lift repair becomes bounded circulation; a pool–terminal forest admits all singleton flow/concentration/affine-only decisions in O(H+n) work via cavity intervals and joint star tests. Ratios automatically propose concentration repairs; bounded-small-pool cyclic extensions cost exponentially in pool count.

Potential saving: replace n separate feasibility/support solves with one structural batch and lazy witness handles. A concentration action fixes its entire product star; checking each product independently is insufficient.

Requirements: literal direct P semantics, no hidden eliminated/recursive/PQ or STP products, complete row/box/cutoff checks, multigraph-aware topology. The retained seven-file audit found cyclic graphs; a literal native P core was checked in Lee2 with normalization/activation caveats. That bounded sample does not establish prevalence. Classical bounded circulation already works on cycles; compare against that and native propagation. Singleton flags do not certify arbitrary unions; selected joint actions need another joint repair check. Do not split the generic star and native pooling corollary into independent claimed algorithms.

### BT05 — Coupled PQ whole-pool margin-preserving repair and persistent ceilings

**First tranche, but admit only after a useful retained-state pass is found; medium; one candidate per solver.**

Primary source: `directions/pq-repair-bridge/RESULTS.md`, PB0–PB6/PB1Q/PB-X; overlapping `directions/pq-native-repair/RESULTS.md`, PR0–PR6; sparse proposal extension `directions/economic-repair/RESULTS.md`; shared implementation support `directions/shared-affine-repair/RESULTS.md`. These are reviewed theory packages. Here “PR0–PR6” names propositions in the q-only theory package, **not a GitHub pull request**.

The canonical patch preserves a pool's path row/column margins, updates proportions and outlets, and restores every selected product exactly. O(H+P) acquisition/validation retains **all** affine capacity, quality and fixed RLT rows without a forest or small attribute premise. Additive path economics is preserved when its checked coefficient decomposition holds. The q-only specialization requires actual pointwise column consistency; it overlaps PB1Q and counts once.

Potential saving: cheaply acquire original-input representatives supporting objective ceilings instead of solving a large fixed-input repair LP; then skip q/y OBBT that cannot improve the bound. This is better motivated than forest-only repair because retained PQ graphs are cyclic and coupled.

Requirements: complete rectangular pool ownership, exact current relaxation point, q/y bounds and integrality interpretation, all original affine and product checks, full sparse delta accounting and selected-set joint validation. Other variables/rows, objective and cutoff must remain fixed under the promised ceiling. Fixed RLT rows are covered; arbitrary bound-dependent RLT regeneration is not. This is one sufficient canonical patch, not the full best T5 repair. The retained Adhya2 data prove a zero q/y gain for one pool with physical gap >6; another pool and all five default ER singleton proposals fail. Useful automatic cheap acquisition on broad data remains unresolved.

### BT06 — Exact affine-forest optimizer with attaining and certificate recovery

**Coverage-gated foundational backend; large; one candidate per solver, potentially shared backend work.**

Primary sources: `directions/fast-forest-messages/RESULTS.md` FM, `fast-forest-bulk/RESULTS.md` FB0–FB6, `forest-certificates/RESULTS.md`, `forest-network-reduction/RESULTS.md`. Complete paired review and exact prototypes/checkers. FB is the accepted bulk improvement over FM, so do not count implementing both as separate features.

For a complete bounded continuous signed affine row-variable incidence forest, convex PL messages provide an exact minimum **and an attaining full point** in O(H log(2+H)) rational arithmetic and total allocated records. FB improves FM's log-squared insert/traceback accounting. Certificate recovery adds scoped dual/Farkas recovery with charged original-data maps.

Potential saving: replace general LP calls for structured conditional repair or current LPs, and provide the exact oracles required by BT02 and later query backends. This is mathematical algorithm theory with an exact prototype, not a production solver plugin.

Requirements: complete raw-row admission, constant-row/empty/unsupported distinction, persistent PL operations and policy traceback, rational or verified numerical implementation, honest total historical allocations and dense outputs. Arithmetic operation counts do not give near-linear bit-time or numerical stability. Novelty against slope-trick/tree-TV/flow engines remains unresolved; compare those concrete baselines. Few-coupling-row extension FR is supporting tractability, with 771 calls even in one small example and quadratic parametric-search overhead; do not make it an initial native extension.

### BT07 — Immutable exact forest response sessions

**Coverage-gated; large and dependent on BT06; one candidate per solver.**

Primary current contracts: `economic-support-forest-endpoints/CURRENT.md` ES, `economic-core-forest-endpoints/CURRENT.md` EC, `implicit-economic-core-responses/CURRENT.md` IR, `root-cover-forest-responses/CURRENT.md` RC, `branch-compiled-forest-responses/CURRENT.md` BR. Each contract has its own paired full review. Latest interfaces are proof-only; no new scientific program or native workload ran.

Acquire original-coordinate conditional values/cutoff endpoints once and answer repeated scalar/batch queries with actual minimizing choices on one immutable complete affine forest. IR gives O(H log(2+p)+p²log(2+p)) setup for raw original objective support p, logarithmic-squared scalar queries, and O(H log²(2+p)) all-coordinate batches. RC supports dense path-core regimes; BR removes degree-square query terms while retaining all paid root-cover setup. ES/EC/IR/RC/BR are alternative parameter regimes of a common exact response interface, not five automatic independent PRs.

Potential saving: amortize many OBBT supports/cutoff updates over the same relaxation. Small support/path cores must occur in native data. At most one priced variable per component has a simpler linear SA baseline. BR does not remove the number of root runs q; IR can already be stronger for small support. Full minimizing vectors remain separately paid. Changed rows, boxes, costs, source or normalization require reacquisition; no dynamic rebuilt-model reuse is proved. Most nonlinear root relaxations need complete admission or only qualify as conditional slices, whose bounds lack global LP-OBBT authority.

### BT08 — Certified inexact forest endpoint profiles and heterogeneous accuracy

**Coverage-gated; large and dependent on BT06; one candidate per solver.**

Primary current contracts: `bounded-convex-forest-profiles/CURRENT.md` BP, `forest-cutoff-endpoint-brackets/CURRENT.md` CE, `quadratic-accuracy-forest-profiles/CURRENT.md` QP, `greedy-forest-witnesses/CURRENT.md` GW, `heterogeneous-forest-endpoint-budgets/CURRENT.md` HG. Anchored unquantified witness batching AW is the simplest precursor. Each has paired review. Latest contracts are proof-only; no native or speed evidence.

Produce conditional-quality brackets and endpoint brackets at a chosen work budget. QP improves the certified error from B/K to B/K² using up to 2K−1 pieces. HG charges work to sum K_i, gives a fourfold conservative reservation bound and an explicitly reviewed internal-CE integration with cheap greedy full witnesses. These are refinements of one backend, not five new native methods.

Potential saving: avoid full exact forest profiles when a small certified budget resolves the stopping query. Useful B/headroom and heterogeneity remain unmeasured; dense output may dominate. At U=b, use the stronger exact optimal-face route. The fourfold allocation guarantee concerns a conservative mathematical reservation, not observed error or runtime. GW's actual V<=C differs from exact-C decoding; only explicitly reviewed compositions transfer. No free QP/SP/public-query integration follows.

### BT09 — TTSP flow exact scalar and small-group endpoint queries

**Coverage-gated; large and dependent on BT06; one candidate per solver.**

Primary contracts: `series-parallel-flow-endpoints/CURRENT.md` SP, `residual-path-flow-endpoints/CURRENT.md` RF, `bounded-width-flow-endpoints/CURRENT.md` BW, `few-arc-flow-queries/CURRENT.md` GQ, `convex-chain-flow-queries/CURRENT.md` CQ. All have their own paired reviews; latest interfaces proof-only without native measurement.

Validate a supplied two-terminal series-parallel ordinary flow LP decomposition and compile it bijectively to a forest. RF gives exact continuous endpoints for selected unit-width arcs on integral-data LPs with O(H log H) setup. BW extends selected widths with explicit numeric state cost. GQ supplies joint small-group values; CQ reduces GQ's numeric-state product from D³ to D²log(2+D), while D=2*r_max*k+1 remains uncapped.

Potential saving: amortize repeated flow supports rather than general LP solves. Literal original flows remain continuous; integral data is a premise for certain exact profiles, not a promise of MINLP integrality. Requirements: complete flow rows, validated supplied TTSP certificate, ordinary one-commodity semantics and no extra coupling rows. Discovery of decomposition is additional work. Clipping preserves selected minima; it is not a safe unselected variable-bound update. Rational groups pay corner queries and weight acquisition, each dense minimizer separately. Classical specialized network sensitivity may already beat it. Combine refinements as one family initially, allowing optional scalar/group sub-PR only after both workloads are demonstrated.

### BT10 — Transfer endpoint certificates across validated pooling objective-floor events

**Optional, source-specific and coverage-gated; small/medium; one candidate per solver if event frequency justifies it.**

Primary contracts: `retained-coupled-floor-projection/CURRENT.md`, `retained-coupled-lower-image/CURRENT.md`, `coupled-component-floor-projection/CURRENT.md`, `component-floor-positive-lower-budget/CURRENT.md`, `floor-price-precision-transport/CURRENT.md`. Paired reviewed source-specific mathematics and exact retained fixtures. The CFB current contract explicitly says its event algorithm is unimplemented/unbenchmarked.

Eligible matched sppb0pq states preserve all 3,074 scalar support endpoints across globally valid objective-floor events, even where the joint feasible set shrinks and LP bound improves by about 4.05. Positive lower bounds in up to three owner components remain admitted under the checked component-cost certificate. A future event gate could reuse already certified supports instead of rerunning endpoint LPs solely for that floor event.

Limits: this does not acquire supports, positive bounds or useful states, does not show events occur in a solver, and does not transport arbitrary old dual vectors/bases. Canonical planes, other rows, upper cutoff and scope must match. Changed envelopes can make an old floor q-effective: a separate three-variable counterexample gives q-support change 1/24 after partner-envelope rebuilding. The price-precision theorem is classical supporting math; no retained priced record or measured gain. All projection/floor examples are one family, not one PR per theorem/model.

### BT11 — Laminar derivative interval-only scalar screening

**Optional, coverage-gated; large; one candidate per solver.**

Primary contract: `directions/laminar-derivative-screening/CURRENT.md`, LS0–LS12. Final two full independent reviews pass all 118 obligations and WHOLE; current source records no scientific execution. This is a distinct inexact output contract; the earlier exact value-plus-minimizing-policy engine remains OPEN.

For a complete additive rooted row-tree LP with literal terminal resources, O(H log²(2+H)) immutable setup and O(K log³(2+H)) target queries give finite rational conditional-value intervals and cutoff predicates with error O(1/K). Quantity/price events and persistent chain products avoid materializing full profiles. Conditional minimizing vectors need a fresh full forest solve.

Potential saving: many scalar yes/no screening calls when small numeric K resolves them. Requirements exclude general gain/ranged forests, cycles, integer/nonlinear restrictions and hidden couplings. Equality may remain unresolved for every finite K. K is uncapped numeric work; its binary length is not runtime. Stronger paid pushed-cost IR, SA/simple constant-price cases, exact BR/IR, QP/HG and fresh FB are all required comparisons. This is a separate implementation from BT08's policy-bearing profile engine, but could be omitted if another backend dominates.

### BT12 — Entire integer OBBT cutoff-closure event path

**Optional, coverage-gated; medium; one candidate per solver.**

Primary source: `directions/integer-events/README.md` IE1–IE6; `check_events.py`; current accepted-review ledger governs the stale author-time “unreviewed” table in the note. The header and final report say the scoped pair is complete. No native speed evidence.

For integer coordinates with total width W and continuous bounds held fixed, precompute at most W+1 strict-cutoff closure transitions using at most 2*n*(W+1) exact face LP queries. Replay later decreasing cutoffs without new LPs, using no arbitrary numerical epsilon. Binary W is polynomial; general W is pseudopolynomial.

Potential saving: repeated incumbent changes on one fixed relaxation family with many relevant integer cutoff events. Requirements: lifted-monotone rebuilds, exact threshold handling and fixed continuous bounds/row family. Branching, continuous tightening or new cuts require new path analysis. SCIP already has binary probing/strong branching, cutoff-driven genvbounds and dependency propagation. The novelty/useful increment is only the complete shared all-cutoff cascading closure; precomputation may cost much more than the realized path, so prefer demand-driven development only after a native event trace shows a target.

## Important results that should not become standalone native PR counts

1. `dual-fusion/RESULTS.md`: its scalar multiplier optimizer already appears in October 8 `certificate-theory.md` section 6. Remaining pair-bank maintenance is supporting, with no demonstrated advantage. It belongs inside BT01 if useful.
2. `scalar-cache-closure/` and `facet-migration/`: the former has severe value objections because cheap stronger inference can dominate the example; the latter overlaps M2 and supports BT01. Do not port a historical example merely because a proof exists.
3. `direct-closure/results.md`: the special source model is already linearizable in square variables. A native special OBBT engine is not justified without a stronger baseline comparison.
4. `lifted-tangent/theorems.md`: supplied minimizer/KKT, regularity and finite-scale constants make this structural theory, not an immediately available scheduling rule.
5. `automatic-sensitivity/main.md` and `coordinate-allocation/RESEARCH.md`: uniform comparison matrices/invariant domains and complete costs are substantive inputs. A sparse dependency graph alone does not acquire them. These are conditional extensions within BT03 rather than ready generic improvements.
6. `joint-action-selection/`: one-resource count-indexed tree DP and restricted hardness are mathematically reviewed, but its hardness example has zero objective. No useful OBBT selection hardness/speed implication follows. Integrate only if BT03/04/05 produce real joint-action candidates.
7. `few-coupling-rows/`: exact tractability is not cheapness; the retained 771-call example and overhead argue against a first implementation.
8. Retained source certificates (`retained-certificate-acquisition`, `retained-input-reparameterization`, `retained-outlet-reparameterization`, `retained-post-propagation-protection`, `retained-coupled-*`, quality-face packages) are correctness/value fixtures and acquisition evidence for BT03/05/10, not a new solver method per model or proof.
9. Standard q3 bound propagation plus envelope rebuild yields a certified LP gain about 4.12814934445 on nominal Adhya2. Adding the implied bound alone gives zero. The report explicitly calls this standard presolve, not a new algorithm, and nominal certificates cannot silently survive the changed state.
10. On sppb0pq one q85-only restricted update class gains <1e−7 despite an original gap >4−1e−7; a separate original-valid objective cut changes the relaxation family and gains about 4. None implies that all OBBT is useless or that the cut is a generic automatic method.
11. The strong-triple obstruction remains a useful regression: all four original factor intervals stay fixed despite a gap beyond PSD–RLT and all exact triple hulls; a joint fan cut closes it without width changes. It motivates choosing cuts instead of OBBT in the right case, but the cut belongs to the joint-convexification backlog, not a second BT PR.
12. The scalar-mask complexity result rules out an inexpensive complete interval/basis cover from one shared nonlinear factor; it is an output-size obstruction, not another optimization backend.

## Recommended sequence and work assessment

Start with a **native eligibility and cost trace**, not broad implementation: record OBBT work shares, actual current row/variable/owner mappings, pool form, reservoir sizes, stable-model query counts, rebuild event incidence, objective support and cutoff/floor event frequency. Reuse the benchmark report's existing source and measurement gates. This trace is a qualification step within each selected family, not an extra theory-derived PR count. It can reject theoretical regimes before spending weeks on persistent PL data structures.

Implement narrow BT01 and AF1-based BT03 first. Add BT05 if a validated retained state produces a useful q+y patch with all coupling rows. BT02 follows once an exact cheap repair backend exists. Those four families provide an initial **four candidate feature PRs per solver**, with independent performance outcomes expected. Rough first-pass engineering judgment is several engineer-months across both solvers, not a short cleanup, and no result establishes that even one will ultimately merit ON.

BT04 and BT06–BT09/BT11 should be conditional follow-ups after a measured structural-fit scan. Their theory is extensive, but source recognition, safe numerical evaluation, original/live ownership, faithful full-policy output and repeated-model invalidation are major remaining engineering work. BT10 and BT12 are lower priority until native event traces show amortization opportunities. Integrating selected methods and measuring interactions is additional work beyond isolated feature PRs and cannot be estimated by adding isolated speedups.

## What was actually done for this audit

Read-only local source inspection of the study summaries, current accepted contracts, representative core proofs/results, acceptance ledger and review verdicts, exact checker file inventory, existing report scope inventories and checked-out solver OBBT code. No mathematical or solver checkers, benchmarks, project-wide checks or CI inspection were run. No repositories were changed. The reported agent-review status is the existing notes' evidence; this audit is not a new independent proof review or full hash authentication of 860 artifacts.
