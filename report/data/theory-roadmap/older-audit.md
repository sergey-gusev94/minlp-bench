# Older-theory audit: implementation opportunities outside October 26

Read-only assessment, 2026-10-29. Sources under `/home/sgusev/repo/minlp-notes/`; current report under `/home/sgusev/worktrees/minlp-campaign-report/`. No solver experiments, code edits, proof replays, or CI inspection were performed. Evidence refers to retained source records, not freshly validated measurements. Effort is an engineering judgment in focused person-weeks per solver, including native admission, numerical contract, targeted tests and one qualification iteration; experiments/reviews/revisions can add elapsed time. These are opportunities, not promised speedups or approved experiments.

## Coverage and counting

Read the root instructions and README; enumerated all 16 pre-October-26 `research-*` folders and all 32 `paper-*` folders; read their entrypoints or completion summaries, with deeper spotchecks of October 2/3, October 8/9, October 22, September 22/28/29, support cuts, intersection cuts, convex-order hulls, decomposition-aware, structural exact optimization, potential-flow certificates, network-simplex and formal indexes. `notes/`, `code/` and `formal/` were screened through indexes, directory inventories and owning-source links; this is not a proof-by-proof audit of every file or frozen snapshot. The manuscripts usually consolidate earlier developments and must not be counted as new methods in addition to those notes. The 20 current main-report topics are exclusions from *new method* counts, even where OFF; three engineering and one heuristic archived topics are also existing work rather than backlog.

The following six older method families have concrete source mechanisms distinct from the current 20 topics and warrant explicit backlog rows. Two (OT01, OT02) deserve a bounded current-baseline admission/strength check first. OT03 and OT04 have adverse or neutral historical evidence and should remain deferred until a new narrow hypothesis exists. OT05 and OT06 are optional model-specific projects, not default generic MINLP features. One initial native PR per solver is a sensible unit for OT01–OT04; OT05/OT06 could each require 1–2 PRs per solver for recognizer/certificate producer and native publication. Thus **6 families, roughly 6–8 possible native PRs per solver if all six were selected**, with no implication that all should be built. The first two represent **2 qualification projects and at most 2 initial implementation PRs per solver**, conditional on baseline checks. This is not an exhaustive finite upper bound on possible implementations. Do not add OT07–OT11 below to October-26 counts.

A narrow text search of current `discopt-dev` main at `8740242d1688072bd9b444cc106a5b2370ccad86` found no named `DISCOPT_AL_BOUND` switch or obvious nuclear/curve/calibration implementation. Absence of a matching name does not establish semantic absence; branch-by-branch implementation audits remain prerequisite. Current report inventory and frozen baseline are stronger evidence than historical implementation branch names.

## Six independent older backlog families

### OT01 — Certified joint hulls of shared univariate terms (first qualification tier)

**Mechanism.** Group several functions of the same bounded scalar, e.g. `(t,t²,t³)`, and separate their joint curve hull rather than each graph separately. A numerical direction is allowed; the cut constant must be certified over the full scalar interval and its exported coefficients. This can strengthen water-network relaxation bounds without a large joint block.

**Sources.** `research-20260922/curve-hulls/report.md`, Summary, Corrections after independent review, Regenerated runs, §1 Separator; `research-20260922/curve-hulls/code/curvehull.py` and `model.py`; `results/shared-variable-term-links.md`; later application/branching records in `research-20260929/SYNTHESIS.md` §5.

**Maturity/evidence.** Reviewed prototype and retained cut replay. The source reports all 16,539 saved cuts recertified after a rounding correction, with exact polynomial checks for water cases. Regenerated historical Gurobi final dual bounds on waterno2_06/09/12/18/24 are 225.68/656.03/1572.66/3144.48/4441.52; those are floating-point solver outcomes, not exact complete-solve certificates. The old general elementary-function certification assumes a relative library-function error, so it is weaker than a completely validated transcendental implementation. Older overwritten cut files and old scaling are explicitly retained as limitations. Several other cases show no gain or worse behavior. This is evidence of a useful family-specific bound mechanism, not a SCIP/Discopt speed result.

**Remaining.** Recognize shared scalars and exact affine transformations from each solver's authoritative source; reuse existing auxiliaries; start with polynomial moments and exact/interval support; refuse unsupported functions/domains; preserve scaling and row ownership; impose strict discovery/separation budget; compare both bounds and complete solve cost on current baselines. One PR per solver, **2–4 weeks each**. Keep general transcendental extension separate until needed. It may overlap newer JC hull ownership at a framework level, but the concrete many-univariate-functions-of-one-variable class is not automatically a shared-product/ridge hull.

### OT02 — Certified nonnegative-eigenvalue and burnup bounds (first qualification tier)

**Mechanism.** For nuclear reload models, derive valid reactivity caps, rational Collatz–Wielandt/Perron bounds and peaking-aware fractional-knapsack bounds; add root objective bounds and valid structural rows. This changes a nearly unbounded relaxation into a finite useful bound.

**Sources.** `research-20260922/benchmark-observations/nuclear-bounds.md` §§1–3 and `code/nuc_struct.py`, `nuc_verify.py`, `nuc_cuts.py`; `research-20260922/nuclear-global/assessment.md`, Corrections, Summary and §1; its `review-assessment.txt`.

**Maturity/evidence.** Exact rational certificates independently reproduced for 18 historical inputs. The later seven-F1 improvement is 0.22–1.25% over earlier certified bounds. Historical added-cut SCIP/Gurobi runs often get much better dual bounds, but do not establish current-baseline speed. Preserve sign/normalization/age-chain hypotheses and exact decimal data. nuclear104/nuclear10a have a documented data anomaly; use the actual model rather than correcting it silently.

**Remaining.** Algebraic source recognizer binding every used row, safe downward objective publication, optional rational test vector produced numerically and verified exactly, near-miss no-overhead gate. One PR per solver, **2–4 weeks each**, after checking whether current presolve already reproduces the bound. Do not propose full reload-pattern enumeration: its success needs unproved uniqueness and the source assessment is explicitly no-go for closing these models with the present bounds. Improved bounds are the credible deliverable; extra solved cases are unknown.

### OT03 — Certified augmented-Lagrangian regional node bounds (defer)

**Mechanism.** On a region with certified convex PHR augmented Lagrangian, use a tangent to lower-bound all contained node boxes. A fixed-penalty local exactness theorem can reduce endgame clustering under LICQ, strict complementarity and SOSC; multiplier errors cost quadratically under the stated contract.

**Sources.** `research-20261009-broad/README.md` Theory, Solver changes and Negative results; `research-20261009-broad/al/theory.md` revision 3, `al/implementation.md`, reviews `al/review-sol-r1.md` through r4; older `code/augmented_lagrangian_bb/`.

**Maturity/evidence.** Historical Discopt branch `perf/broad-20261009` implements a default-off `DISCOPT_AL_BOUND` producer. It was neutral at default tolerance; a tight-tolerance hydro example reduced 46,011 to 6,271 nodes. The source records corrected false uniform-penalty-neighborhood and multiplier-loss claims and six floating-point defects. None of this establishes a broad speed gain or current baseline inclusion.

**Remaining.** Reconcile old branch with frozen native APIs; prove regional curvature with validated arithmetic and objective authority; account for every region outside the certified neighborhood; bounded invocation and refusal. An isolated native port/qualification PR is possible for each solver, **3–6 weeks each**. Current evidence does not justify immediate porting. Do not turn node reductions at different tolerances into the main 60-second protocol result.

### OT04 — Depth-aware/completed quadratic intersection-cut selection (defer)

**Mechanism.** Choose or upward-complete a quadratic-free set using scaled-depth and conditioning information; evaluate several complementary coefficients rather than maximizing a single corner bound alone. A bounded implementation can seek stronger cuts on selected bilinear/minor corners.

**Sources.** `paper-quadratic-intersection-cuts/sections/02-corners.tex`, `04-depth.tex`, `05-closures.tex`, `06-minors.tex`, `07-repeated-cuts.tex`, `08-computation.tex`, `09-discussion.tex`; `research-20261001/CLOSEOUT.md` scip-rule-fidelity and main answers.

**Maturity/evidence.** Complete proofs and retained prototypes/certificates. The paper explicitly says stronger corner values can weaken the reoptimized LP; tested orbit/efficacy policies show no consistent full-solver benefit. Its 220 paired external-loop instances often show later-round losses. Inside-SCIP historical CPU comparison was withdrawn because batches were incomparable. A convergence theorem for ideal retained cuts with uniform depth does not qualify the practical approximate search.

**Remaining.** Source-faithful ray formulas, stable coefficient publication, a new selective hypothesis beyond rejected policy, capped candidate generation and actual LP/full solve checks. SCIP already owns an intersection-cut infrastructure, so one focused extension PR is plausible, **3–6 weeks**. Discopt may need a suitable basis/ray interface first; estimate **1–2 PRs, 4–8 weeks**, conditional on architecture audit. This is distinct from global joint-hull support cuts and should not be sold as a general solver cut improvement.

### OT05 — Model-recognized discrete calibration / control certificates (optional domain project)

**Mechanism.** Construct stagewise lower certificates for discretized control/variational structure, including smooth transfer, lifted switch parameters and certified short windows. A verified certificate can close a whole structured task or node without generic spatial exploration.

**Sources.** `paper-control-certificates/README.md`, manuscript `sections/` and `appendices/`; `research-20260929/closing-research-results.md` items 3–4; `research-20260929/theory-bangbang/report.md`, `window-exactness.md`, `kappa-negative.md`; `paper-certified-minlp/README.md` proof/checker scope.

**Maturity/evidence.** Reviewed theorems and exact/saved instance certificates; several MINLPLib transcription families were historically closed. The review scope is source-version-specific. Some reported primal points are only numerically feasible; strict negative-switch curvature, singular arcs, state constraints, close switches and approximate transfer impose separate conditions. The general theory is not an automatic model recognizer or certificate discovery engine.

**Remaining.** Pick one exact quadratic/low-degree transcription family; bind stage ordering, dynamics, original domains and terminal rows; synthesize and independently verify certificate; publish bound/optimum only with the correct primal authority. Begin with one family, not all historical closed models. **1–2 PRs per solver, 6–12 weeks each**, highly uncertain until discovery works. The same certificate kernel may be shared outside solvers, but native ownership/publication differs. This is a new model-specific capability, not a small general performance patch.

### OT06 — Original-instance potential-flow extremum certificates (optional domain project)

**Mechanism.** For fixed balanced nominations and independently uncertain positive resistance laws on the admitted partial-2-tree graph class, an envelope plus rational energy/Bregman certificate identifies or brackets the worst-case edge flow. Exact endpoint-scenario identification can avoid enumerating scenarios.

**Sources.** `notes/potential-flow-certified-envelope-pipeline.md`, especially What is now certified, Exact construction and graph scope, Certified scenario loss, Remaining work; `code/potential_flow_mpd/certified_envelope.py`, `goal_flow_certificate.py`; `paper-potential-flow/README.md` and `formal/topics/16-potential-flow-certificates/COVERAGE.md`.

**Maturity/evidence.** Concrete producer and independent verifier. Ten saved mechanism cases produced valid certificates; nine identify an exactly optimal endpoint scenario. The producer relies on numerical SOCP and rational verification, not a practical implementation of the polynomial-bit oracle. An external water topology is a synthetic quadratic adaptation, not a validated model of the physical system. No generic native solver speed result.

**Remaining.** A concrete source model that actually matches uncertainty extrema and this graph class; strict rejection of capacities/side constraints/nonindependent uncertainties; native original-to-envelope proof and valid bounds; numerical failure fallback. **1–2 PRs per solver, 4–8 weeks each**, conditional on real target discovery. Do not conflate this with DC fixed-injection flow FPTAS (different physical law and authority) or OT01 univariate curve hulls.

## Crosswalk: older theory to merge into newer owners or retain as long-range, not extra PR counts

### OT07 — Certified original-variable star/polytope support and convex-order reciprocal/ridge hulls → JC owner

`research-20261002-convexification`, `research-20261003-convexification`, `paper-certified-support-cuts`, `paper-box-quadratic-hulls`, `paper-convex-order-hulls`, September 25 star studies are foundations/implementations of joint-support work. Exact support of constrained quadratic stars costs `O(m0+(m+k) log(m+k))`; exact small rational polytope face enumeration and complete positive-tolerance polynomial separation have implementations. Reciprocal-anchor shared-scalar hulls have polynomial-bit membership/separation/reconstruction including integer scalar ranges. Merge common kernel work and source contracts into JC packages; don't count each manuscript or ray family as a PR.

Historical computational caveat: October 3 study solved the same 25/30 holdouts under all three modes; repaired affected cohort solved the same 4/8 plus 4/7 historical cases. Native SCIP remains recommended. `paper-certified-support-cuts/README.md` reports 274,489 campaigns-3–5 cut records passed replay, MINLPLib neutral outcomes and synthetic root-strength gains; those are distinct from complete-solve gains. Three-variable completeness and some four-node positive sparse lifts remain open, and finite SDP representability fails generally from four positive variables. Neither should be scheduled as routine implementation of an established complete hull.

### OT08 — Corrected grids, min-marginal pruning, recourse and sparse indicator DP → DC owner

`research-20261002-decomposition/README.md`, its `solver/` and `completion/`, `paper-decomposition-aware`, `paper-separator-certificates`, `paper-sparse-indicator-quadratics`, September 29 decomposition and B&B complexity all contain related certificate machinery. The mature exact reference DP uses corrected grids, automatic heuristic decomposition, certified affine/convex/min-cut recourse and exact replay; width/coefficient/conditioning dependence can make tables huge. General width-only FPT, broad unknown optimal-set discovery and automatic cheap constants remain open. Spectral indicator reference uses supplied tree decomposition and rational bounds; it is not a demonstrated native speedup. Consolidate with DC rather than adding overlapping DP implementations.

### OT09 — Parent-dual transport, quadratic slack-block strengthening, and structured message reuse → BT/DC owners

`research-20261008-discopt/certificate-theory.md` has exact incremental certificate transport, a stagnation theorem for ordinary fixed-multiplier McCormick transport and repairs/shared-affine-factor cases. `rank-one/lp-gap-block-native-integration-design.md` has an explicit small post-LP integration contract and original-region/row-map gates. The README reports a stronger NVS18 root lower bound about 265.53, but native pruning and speed unmeasured; capped conditional-quadratic fixtures did not improve final useful endpoints enough to justify production. These strengthen the BT cost/reuse backlog, not additional independent packages unless implementation owners choose distinct proof contracts.

October 22 `research-20261022-structural-oracles/REPORT.md` priorities include calibrated upward/downward messages, node-local conditional reuse, multi-bit supports, small cutsets and graph cuts. Root exact/count attainments overlap current count-forest/cardinality/core topics; source snapshots and physical wrapper details do not create another mathematical method. Three frozen complete-solver studies fail all 16 engineering gates; zero price wins every completed pricing query. Cheap capture produced eight exact closures, count sparse larger native run had 55/96 externally accepted proofs, and complete-process timing-kit qualification remained incomplete in this source report. A new native PR must identify a missing non-root message/query benefit rather than reimplement the current report's exact count solver. Add only after checking actual frozen implementations.

### OT10 — Structural nonlinear-dimension/exact arithmetic methods → long-range capability, no immediate count

`paper-structural-exact-optimization`, `research-20261003-arithmetic`, `paper-exact-arithmetic` (97 mathematical developments), September 27 Hessian-span/common-range notes provide exact algorithmic guarantees, rank compression, rational/algebraic output and hardness/output boundaries. These are not 97 solver PRs. Fixed-parameter vs polynomial-for-fixed-parameter distinctions, elimination cost, algebraic representation and source-domain certificates matter. A bounded exact nonlinear core recognizer could eventually own a specialized solver route, but no concrete target/competitive primitive is established by these indexes. First task is prototype/admission evidence, not a promise to port a theorem with huge constants. Existing finite images/fibers/integer quadratic main-report topics already cover a narrow subset.

Sparse SOS (`paper-sparse-sos`, September 28) and quadratic aggregation (`paper-quadratic-aggregation`) give valid cones, certificates, rates and sharp limits, but integrating them may require a new SDP/certification backend. Do not invent that dependency solely to enlarge backlog: first show a current model needing a supported small sparse block and a meaningful advantage over existing SCIP relaxation.

### OT11 — Rank/threshold binary separation and other domains → qualification/open research, no immediate count

`paper-binary-separation/README.md`, `research-20261001/CLOSEOUT.md` establish tractable fixed-exact-rank and fixed-positive-normalized-threshold regimes against strong general separation hardness. Numerical rank is insufficient to apply the exact theorem. No benchmark-supported native policy follows. Treat a future bounded separator as a candidate only after exact structure/violation and cost evidence; do not count each hard family as an opportunity.

Other papers are primarily domains or limits: switching/graph switching, measurement design, GCS rounding, structured bilevel response, integer-dimension lower bounds, multilinear/cubic gaps, resistive/AC hardness and exact penalties. Some supply application-specific algorithms, but they require native semantic inputs absent from a generic nonlinear expression stream, change the objective (smoothed sampled objectives), or prove limitations rather than speed mechanisms. They are research resources, not automatically solver PRs. `paper-lbesh` is an existing GDPlib-specific radial/point cut comparison; it is not evidence for the same policy in SCIP or Discopt. Formal packages verify stated mathematics, not solver/source-capture/publication correctness or practical runtime.

## Negative results that must remain visible

- `research-20261003-adaptive-obbt/CLOSEOUT.md`: 120 runs, all arms solve 14/40; adaptive reduces LPs 2172→1719 but sidecar time rises 19.530→23.123s and native remains recommended. Strong all-future certificate machinery was not deployed in the measured policy. New BT low-overhead reuse is a distinct hypothesis; don't re-port the rejected policy unchanged.
- `research-20260922/README.md`: iterated external OBBT on 339 QCQPs is 1.2–1.7 times slower; parent dual reuse captured 2.3% of gain in an old scout; ridge cuts reduce nodes but Python B&B slower and clocks inconsistent.
- `research-20260928b/README.md`: branch-clamp refinements did not exceed seed noise on MINLPLib and original clamp protected against LP-boundary optima. Complexity theorems do not license changing the native rule for speed.
- October 22 exact/residual/pricing studies failed engineering gates, with strict numerical/publication discrepancies preserved. Faster oracle kernels are not faster complete optimization.
- Archived heuristic/engineering work excluded by the current report is already developed; no claim that its unmerged state creates fresh theoretical work.

## Captured source identity

MINLP notes HEAD during audit: `6b3f53d3b11cd1233c3001ea8c206df2af90a301`. Tracked worktree status was clean when captured. SHA-256 of key read sources:

| Source | SHA-256 |
|---|---|
| `research-20260922/curve-hulls/report.md` | `e10f50b309d845756e0d4cab0f3494dc2697e4b84ec5ba1eacced8261765993b` |
| `research-20260922/benchmark-observations/nuclear-bounds.md` | `f81cfc92dfaa79a497ba6b1e362b1f2ef26ec36a60ff72607ad361e96a44dc1e` |
| `research-20261009-broad/README.md` | `ea20e05f918ab0614e52912127e056b3e45738c8f3f575fc8699cfe41746246e` |
| `paper-quadratic-intersection-cuts/sections/09-discussion.tex` | `2080304082b7d24efde25df8bff67a04d851e17b7ba609fc2a996a4e367f7e88` |
| `paper-control-certificates/README.md` | `9f788f6f2f5d0de94798b87ad3479efb0b4eec2947f593437cca050c8b1e74ca` |
| `notes/potential-flow-certified-envelope-pipeline.md` | `3c25e8b3b2a674faebfbe4ff96f570bef470c1637247a22b3b3cfafc87ec8987` |
| `research-20261003-adaptive-obbt/CLOSEOUT.md` | `d8410e0c0c3a91562c6a24d655fd2ab5e4ff7c11d0be2f0d6e285ca812dc9eed` |
| `research-20261022-structural-oracles/REPORT.md` | `12004fef4247afb5d64a433840b7de71218bcd730fb22e3b0789a4dacce6d359` |

**Dedup instruction for parent:** Under broad family units, OT01 can be a subrow in the JC joint-support family rather than a seventh/new family. OT02 (nuclear), OT03 (AL regional bounds), OT04 (intersection-free-set/ray cut selection), OT05 (control calibration), and OT06 (physical potential-flow envelope certification) are the five clearest residual older families after removing JC/DC/BT/import overlap. Only OT02 is a first-wave residual candidate; OT03/04 have negative historical outcomes; OT05/06 depend on specialist source admission. If parent JC owns OT01 broadly, older residual contribution is **5 families** and **5–7 conditional native PRs per solver** if all were pursued (Discopt intersection API could add one more). Do not count source capture, exact count forest, messages, rational proof infrastructure, or the 97 arithmetic results again.
