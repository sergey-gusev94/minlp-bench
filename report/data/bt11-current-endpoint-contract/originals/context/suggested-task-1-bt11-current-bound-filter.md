# Suggested task 1: qualify BT11's current-bound existence filter

**Assignment status:** suggestion for ROOT; not released development. **Present disposition:** DEFER for production. Own only a subsequently assigned private output. Existing writable code workspace: **none assigned/available to this task**. `/home/sgusev/repo/scip-dev` is an immutable-object read source here, not a granted workspace. Do not use the reserved Discopt owner or publisher workspace.

## Question and smallest deliverable

Can a BT11 certificate `UB(q_k(t)) <= U`, with `t` exactly the currently requested local lower or upper bound, safely omit that scalar OBBT optimization for one unchanged complete LP epoch? Produce one source-backed transition table and a short eligibility/refusal contract. Distinguish preservation of valid bounds from preservation of optional genvbound/separation/filtering work. A conditional positive answer is not a paying workload or a code release.

Limit the audit to b4 `prop_obbt.c` and directly required LP/variable contracts already captured in BT08. Cover `filterExistingLP`, `filterRound`, `findNewBounds`, `applyObbt`, `nextBound`/`exchangeBounds`, `addObjCutoff` and callback activation. For each proposed skip identify every field read/write and subsequent LP-state dependency. Determine whether a separate present-epoch decision can avoid reading stale LP solution/basis state; do not simply write `filtered=TRUE` or `done=TRUE`. Trace continuation within a node, changed rows/bounds/cutoff, other filtered sides and both convex/nonconvex phases. Do not implement the transition.

## Exact evidence and inputs

Use E01–E04's reviewed BT11 contract, especially T0, T1, T5–T8 and `scip-source-cost.md`. Reviewed core SHA256: `b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983`. It admits a complete finite rational **unit-additive rooted row-tree LP with fixed roots**, not every affine forest; any conversion needs a proved complete bijection. Its anchor must be an acquired exact optimum with full replay. The interval alone supplies no primal vector or native LP state.

Read exact SCIP b4 object `src/scip/prop_obbt.c`, blob `aba54f7fb951d759702d99cda0639bc8973cb485`, SHA256 `cb5b8f25f13da89934de6e67171d31a0d6b2fe6b7cf054d748c51e1d9913acb9` [E13]. Navigation:

- `filterExistingLP`, 959–1074: requires an optimal LP solution, tests current bound attainment, reads column basis status, and can solve again for genvbounds.
- `filterRound`, 1133–1285: optimizes a combined objective; its optional genvbound work also consumes LP state.
- `findNewBounds`, 1804–2038: marks processed sides, changes objective, solves, installs candidate values, derives genvbounds, tightens probing bounds, separates, filters and propagates; stop/error/iteration branches matter.
- `applyObbt`, 2043 onward: continuation flags, pre-existing-point filtering, probing entry, cutoff insertion, objective clearing and restoration.
- `propExecObbt`, 3224–3316: solving/weak-dual/NLP-or-indicator/all-column/status eligibility.

E19–E21 retain complete old `lp.c`, `scip_lp.c`, `var.c` and their ownership limits. `source-bindings.json` also binds their complete b4 objects: `lp.c` and `var.c` changed from the old capture. Read the b4 allocation/link/error changes and `SCIPvarColumn` publication ordering; do not transfer old byte-level approval to them. This triage inspected that exact diff as context and supplies no new SOURCE vote. If additional b4 files are needed, request only named direct dependencies and authenticate exact objects. Do not crawl the solver. E22–E25 supply the completed negative diagnostic, not new native authorization.

No source preimage is authorized for editing. Inputs must be bound by SHA256 and immutable revision before analysis. A future snapshot is explicitly **missing**; no CIP, source filename, aggregate counter or synthetic tree is its substitute.

## Required decisions and bounded qualification

1. At `t=lb` or `t=ub`, exact existence in the complete same-epoch cutoff LP proves that side cannot improve beyond its present endpoint. Interior `t` supplies only a movement ceiling and cannot automatically filter the whole side. `LB>U`, global cutoff emptiness and target emptiness have distinct authority and are outside this proposed existence-only skip. Unresolved intervals and exhausted budgets leave the native path eligible.
2. Identify which native outputs are unnecessary for this skip and which would still be consumed: basis/reduced costs, genvbounds, separation, other-side filtering, propagation and iteration accounting. If preserving required outputs still needs the same solve, reject a claimed avoided LP. Optional lost work needs an explicit later owner decision; do not call it equivalent behavior.
3. Scope any certificate to complete current stored rows/columns/bounds and the original economic objective/cutoff with exact sense/offset/scaling. All-columns-in-LP is a callback gate, not a complete BT11 adapter. Keep original nonlinear-model feasibility separate from a complete valid affine-relaxation statement.
4. List the **single missing acquisition** needed after this source audit: a complete pre-solve snapshot at the specific eligible bound owner, including exact stored numeric bytes, all rows/columns/loose contributions, current local bounds/cutoff, maps, filtered sides, required outputs, epoch changes and stop/error state. ROOT would have to authorize an observer in an assigned existing workspace. Reuse BT06's proposed capture fields; do not launch or rebrand its already completed model scan. No snapshot exists in this triage.

Use only existing captured inputs and fresh small stdlib readers for this first assignment. No native/build/test/corpus calls, retained program execution, children, code/PR/shared writes or new official bodies. Qualify the transition table with bounded hand traces for endpoint/interior targets, already-filtered side, genvbound requested, node continuation, bound/row/cutoff invalidation, unresolved equality, stop and acquisition/arithmetic error. These are contract checks, not another BT11 numerical checker campaign.

## Costs, payoff and later gates

Charge complete acquisition/copy/conversion/normalization/recognition and failures; exact anchor acquisition/replay; price sorting/domains; all adaptive slope scans, heap/history allocation and bit work; predicate/export checks; every invalidated epoch and zero-use scan. The reference derivative costs `O(H log(2+|S|))` per call; numeric budget K can be expensive and equality need not terminate. No free fast directory or existing approximate optimum is assumed. Changed rows, bounds, costs, scope, maps or evaluation bytes require reacquisition. A stopped/failed computation must leave no partial skip or false infeasibility result.

Compare with already available LP points/convex combinations, linear propagation, constant pushed-price cases, reduced-cost/price tests and the **same warm** native probing path. Require total new cost, including lost/recreated native state work, below the cost of solves genuinely made unnecessary. BT06's counters cannot populate that inequality. Repeated useful bound sides within one qualifying epoch and accepted missing-output policy remain unproved.

Stop after the transition/refusal contract and exact missing-evidence list. Review only the new source authority and affected lifecycle/numeric contracts; reuse accepted BT11 proofs and BT06 refusals. Any later observer, engine, local differential qualification, SOURCE reviews, report fragment and ROOT adoption are separate assignments. Official DATA/performance work follows its own qualification gates. No baseline-wide prohibition on independent research is inferred.
