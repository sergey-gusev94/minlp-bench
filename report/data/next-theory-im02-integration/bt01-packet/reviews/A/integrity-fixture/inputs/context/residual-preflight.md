# BT01 / BT03 rapid implementation preflight

Read-only inspection, 2026-10-30 UTC. No repository edits, checkouts, tests, builds, solver runs or server experiments. Wrote only this memo. Read the current report PR protocol and notes AGENTS.md. Checked Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86` and SCIP source via `git show ab5d7f0d` (corrected frozen baseline `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`). No native implementation branch was created.

## Recommendation

**Do not treat BT01 as a small ready-for-queue first feature or automatically budget a SCIP parity port.** It has a real default-route consumer in Discopt, so it is not intrinsically dormant. But matched rebuilt rows, semantic columns, current witnesses and their proof state are not currently retained by its OBBT implementation. Faithful sparse certificate transport is an invasive-enough correctness project to require an explicit source-admission pilot before implementation.

**BT03's narrow objective-only AF1 contract is a more cohesive first bounded investigation**, if an actual supported model can show that paying one certified objective LP and witness check saves a substantial existing OBBT sweep. This is not yet a native speed case, and the restricted grammar may exclude many useful pooling models. I would prioritize the direct cut / exact-optimizer topics ahead of either if the other preflights show native coverage.

There is no evidence in this read-only inspection establishing that either feature saves complete-solver time or even a fresh count of eligible MINLPLib instances. The notes explicitly disclaim such evidence. No server run is ready from these findings alone.

## Protocol obligations relevant to this lane

`/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md` section 3 requires scratch implementation from frozen baseline, switch default OFF, committed tests, activation with the exact proposed cand_opts, deterministic node-limited off-check against baseline, two independent whole-source reviews (one GPT gpt-6.1-sol), prospective structural cohort, then isolated full/60 decision run with normal cache/default profile. A revision renews affected checks and reviews before another run. All wrong flags, completion losses and >2x + >5s slowdowns must be investigated, and no unexplained loss can support ON. Both solver PRs remain unmerged under the user instruction; SCIP targets `baseline/corrected-20261028`, Discopt targets `main`. No certificate or local LP saving supplies the server outcome by itself.

## Existing Discopt behavior and actual ownership

The following paths are relative to `/home/sgusev/repo/discopt-dev` at baseline:

- `python/discopt/_relax/obbt.py:60–208`: `_ns_safe_lp_lower_bound` and `_rigorous_ns_slack_form` already reevaluate a residual-corrected box dual and cap it by a rigorous standard-form evaluator. This is the ordinary weak-duality building block, **not new BT01**.
- `obbt.py:279–397`: `_PersistentProbeLP` builds one CSC per sweep and threads a warm basis. Its solve gets `_x_full` from Rust but deliberately discards it; it returns status, objective, row duals, basis, wall. Keeping optional primal output is feasible but is an API/result change with consumers/tests to audit.
- `obbt.py:1071–1400`: `run_obbt_on_relaxation` row-equilibrates once, keeps the matrix fixed during the sweep, and solves each original/selected auxiliary min and max. It does not preserve per-direction dual/primal records into the next envelope rebuild. Each completed direction is already NS-checked according to existing guards. Generic warm probing or computing NS once is not a new feature.
- `obbt.py:1946–2380`: `obbt_tighten_root` performs up to three default rounds. Every round rebuilds a general factorable LP, optionally runs one objective LP for DBBT when a cutoff exists, then runs directional OBBT. It can rebuild again after DBBT. Products becoming fixed disappear and columns change; its existing carried-aux code explicitly keys by mathematical quantity, not position. The comments document prior erroneous column identity reuse that cut off an optimum. Build truncation also changes layouts.
- `python/discopt/_relax/mccormick_lp.py:70+` contains source-column identity guards for inherited cuts. Reuse those *concepts*, but audit the exact source identities rather than assume all tag formats meet the new certificate consumer.
- `python/discopt/solver.py:18065–18193`: real root path invokes `obbt_tighten_root` for eligible nonconvex continuous/mixed models up to 500 variables and smaller pure-integer nonlinear models. It allocates `min(max(0.1*time_limit,2),15)` seconds, further limited by setup reserve. Default three rounds; optional old `DISCOPT_OBBT_ITERATE` raises that cap but should not be bundled into a new measurement.
- `solver.py:7991–8028`: `_kernel_cutoff_obbt_box` calls the same root OBBT before a native-kernel solve when a seed/cutoff is available, with two rounds and a bounded remaining-time slice. Thus a Python OBBT feature can affect a native-default solve through preprocessing.
- `solver.py:19933–19962,20516–20561`: small per-node spatial OBBT also invokes the same helper, with bounded calls and budgets. For the first feature, stay root/call-local rather than persisting proof state across tree siblings.
- `crates/discopt-core/src/bnb/obbt_sweep.rs:54–113` already implements a native warm min/max sweep. Merely eliminating Python marshaling is already-known engineering work, outside this mathematical feature's contribution.

Potential native source workloads already named by owning source comments include `nvs05`, `nvs22`, `nvs24`, `tanksize`, and smaller nonconvex QCQP/spatial cases. These are **census targets**, not declarations of activation. nvs22 in particular is a layout/conditioning regression target, not necessarily the first admitted pure-bilinear model. A broad model can have many unary, power, ratio, trilinear or generated rows outside the matched family.

## Existing SCIP behavior and why parity is not automatic

Read exact corrected-baseline objects:

- `src/scip/prop_obbt.c:525–735`, `createGenVBound`, already extracts reduced-cost / cutoff-dependent Lagrangian variable bounds. It only publishes globally at root, carries a finite-bound/sign contract and avoids a nontrivial self multiplier.
- `prop_obbt.c:1790–2015`, `findNewBounds`, runs a direction, creates root generalized bounds, can separate the current solution, tightens/probes/propagates, and trivially filters other endpoint queries using the current LP solution.
- `prop_obbt.c:3255–3358`, `propExecObbt`, requires eligible nonlinear/indicator structure, relaxation LP columns and acceptable solve state; root initialization and per-node call restrictions apply.
- `src/scip/prop_genvbounds.c` already owns event-driven propagation of learned bounds and cutoff coefficients, including per-bound dependency events. Generic dual reuse, cutoff reuse, witness filtering or a sparse event list duplicates existing mechanisms.

The new BT01 increment would specifically be **safe reevaluation against changed McCormick coefficient rows** after bound-dependent rebuilding, beyond unchanged root LVBs. SCIP's live LP also contains dynamic cuts, nonlinear handler rows, aggregations and local scopes. The notes' matched labels are not available merely from an LP row pointer/name. A new producer must bind every positive multiplier to a valid row family (or drop it safely) and retain all remappings, finite residual boxes and current source scope. Detecting only touched row coefficients does not prove source validity or sibling/global scope. The baseline has no obvious turnkey whole-pool match that makes this one small additional flag.

For BT03, a live SCIP nonlinear LP is not automatically the notes' direct independent-product McCormick family. You need either a supported complete source-class compiler or a separately proved safe generalization covering every extra row. Do not weaken source constraints while claiming an original-feasible witness. A correct Discopt consumer is not sufficient evidence for a SCIP implementation.

## Precise BT01 mathematical contract

Source `/home/sgusev/repo/minlp-notes/research-20261026-bound-tightening/directions/amortized-dual/RESULTS.md`, current paired reviewed round 2 recorded in `reviews/ACCEPTED.md:637+`; paired source snapshot at `reviews/inputs/amortized-dual-r2`. Supporting `directions/facet-migration/main.md` is shared M2 mathematics, not another feature.

For maximization of signed direction c over valid rows `A z <= b` and finite support bounds Z, **any** nonnegative dyadic/rational proposal lambda gives

`D = lambda^T b + sum_j max((c-A^T lambda)_j L_j, (c-A^T lambda)_j H_j)`.

Then `max c^T z <= D`. Exact stationarity is unnecessary if every nonzero residual has a finite valid support interval. For c=-e_i, publish a lower endpoint `-D`; for c=+e_i, publish upper endpoint D. A feasible witness p yields `c^T p <= h_c <= D`; a checked small bracket can justify declining a repeat directional solve. A stored scalar bound alone is not the decomposition and cannot be updated by this theorem.

Matched McCormick rows retain corner LL/UU/LU/UL, exact original factors, scaling conversion and source domain. Nested boxes and nonincreasing cutoff yield the fixed-multiplier monotonicity decomposition with endpoint-product gains and residual-incidence cancellation. Squares contribute two incidences; exact zero residuals may become nonzero after an update. It is **not** a stronger bound than fresh residual reevaluation; the potential contribution is sparse incremental work and sufficient reusable primal/dual pairs.

S1 permits general changing rows by updating `lambda^T b`, `c-A^T lambda` and support contributions. It accounts for row-record and column-record incidences, not a blanket sublinear bound. Row additions have zero old multipliers, but every cached primal needs a complete new-row feasibility check. A row deletion/invalidity requires removing its weighted contribution; a new same-sized unrelated row is not a safe replacement. Dense dual support or many simultaneous changes can cost as much as an LP. All exported endpoints must use rigorous outward evaluation; an arbitrary floating margin or approximate stationarity is insufficient, especially with unbounded auxiliary columns.

### Smallest defensible BT01 design, conditional on payoff

1. Add an opt-in call-local certificate bank owned by `obbt_tighten_root`, limited initially to a fully recognized finite-box quadratic/bilinear source family with a stable explicit lifting.
2. Give every retained original/aux column and every generated row a semantic identity before equilibration. Preserve the unscaled valid-row meaning and transform dual proposals consistently. Refuse ambiguity, truncated builds, unsupported row replacements and nonfinite residual support.
3. Retain one newest certificate per signed coordinate plus a small finite reservoir of actual primal witnesses; exact duplicate probes in later rounds are the intended saving.
4. On a rebuild, update only changed incidences, validating full witness feasibility. Use rigorous residual recomputation as a verification reference, not a second default LP solve. Sparse transport and fresh certified evaluation must agree/enclose under supported arithmetic.
5. Substitute a transported safe endpoint unconditionally only under its sound bound authority; skip a fresh LP only with a stated selective policy, preferably a current certified primal/dual gap. The theorem does not promise that a strictly improved certificate matches the new LP support.
6. Record counts (captures, invalidations, eligible repeat queries, proved skipped probes) and bounded total acquisition/replay cost in local qualification. No timing claim until the whole-solver protocol run.

This is plausibly one coherent feature PR per solver, but the prerequisite identity metadata and numerical proof work mean it should not be queued immediately. I would first require a tiny real-model trace showing stable supported rows, repeated directional work, retained witness survival and a useful number of closed brackets. Without that, defer BT01 rather than build a bank merely to demonstrate the theorem.

## BT03 / AF1: narrower alternative

Source `research-20261026-bound-tightening/directions/anchor-free-value/main.md`, current paired acceptance at `reviews/ACCEPTED.md:498+`. This note's older comments about concurrent notes' review status are historical; its self-contained AF1/AF2 proof and current acceptance govern.

Admit an arbitrary affine feasible set over a finite box with **objective-only** quadratic/bilinear products, one independent lift per distinct monomial, normal McCormick fibers (optional square nonnegativity), and an unchanged optional objective cutoff. All other fixed rows are affine in original x; no product coupling, extra unary lift restrictions or arbitrary nonlinear constraints. Combine repeated monomials before establishing the fixed family.

Freeze R0. Directional primal lower support information `a^0` and valid outer endpoints b bound exact frozen support endpoints h. Obtain a validated current objective-LP point `(xbar,wbar)` and lower floor L on the rebuilt outer family R(B(b)). Set `a_d=max(a_d^0,s_d^T xbar)`, producing diagnostic inner box A=B(a), which contains xbar but is generally **not an installable search box**. At xbar independently minimize each signed objective coefficient over its McCormick fiber on A, producing V. If the complete row check and `V<=cutoff` pass, then

`L <= current_outer_optimum <= exact_completed_frozen_round_optimum <= V`.

A certified `V-L<=epsilon` means skipping the unfinished frozen OBBT round loses at most epsilon objective-bound improvement relative to completing that one round and rebuilding. It does **not** bound all future rounds, learned variable-bound usefulness, pruning, conditioning or solve time. If V exceeds cutoff or gap is large, return UNKNOWN and keep ordinary OBBT, not an infeasibility/stop conclusion.

### Narrow implementation direction

An optional objective-only consumer in Discopt OBBT can retain validated directional primal witnesses, pay at most a deliberately bounded objective LP checkpoint and evaluate fibers/AF2 weights. The baseline persistent solver already obtains but discards the primal vector, so optional capture is straightforward. However, the checkpoint must actually solve/validate the correct rebuilt envelope R(B(b)); using an old LP point that violates newly rebuilt rows invalidates the claim. Calling a fresh build/LP after every direction is likely counterproductive. A cheap initial or between-stage checkpoint needs an explicit proof of which frozen round it certifies. No unproved inference that an objective LP point alone certifies all future OBBT.

Useful first local source cases: literal affine-constrained indefinite/quadratic objectives with finite bounds and several products. Inspect the actual `.nl`-read Model and native route before choosing named instances; models merely containing a quadratic objective can also have nonlinear side rows and must decline. A constructed large family with objective-irrelevant affine directions is a qualification fixture, not official activation evidence. Existing old OBBT policies already show fewer LPs can increase total time, so both overhead and any search-strength loss need measuring.

## Local facilities and next evidence commands

Existing local baseline build directory is `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline`; inspect its exact source/venv identities before reusing. Several local source clones contain `python/tests/data/minlplib/{nvs05,nvs22,nvs24}.nl` and `python/tests/data/minlplib_nl/tanksize.nl`; the authoritative current solver repository also has its vendored data. These are convenient targeted qualification data; don't substitute their partial corpus for the 1609 benchmark full set.

The next authorized implementer should first do a bounded read/capture census and targeted local trace (not a server run) with current frozen source. Record default owning route, admitted source grammar, number of complete envelope rounds, row/column identity stability, support query repetition, primal survival, and exact certificate availability. For AF1 additionally record whether the objective-only grammar passes and the ratio of a single objective checkpoint's work to existing directional work. If no useful supported source case is found, record a specific deferral and prioritize other topics; do not queue a no-op feature just to keep the runner occupied.

Commands actually run here were bounded cat/sed/rg/ls/git-show/git-rev-parse reads only; no program modules were imported and no numerical checks ran. This is a preflight design assessment, not a fresh independent mathematical review or source qualification receipt.
