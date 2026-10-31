# Existing OBBT results: duplication map and research boundary

Audit date: 2026-10-26. Repository sources only. This audit writes only this
file; it does not change prior studies, run solvers, inspect CI, or establish
publication priority. Independent reviews mentioned below belong to the cited
studies. This audit itself has not received independent proof review.

The main finding is that **validity and conditional convergence theory are
already extensive; cheap discovery, useful certified constants, and downstream
decision value remain the main gaps**. Reusing duals after rebuilding, handling
active-set switches, computing cutoff expiry, and deriving repair-based rates
are already proved. Calling these new directions without a narrower advance
would duplicate existing results.

## Sources and interpretation

Use the integrated manuscript rather than an older sketch when statements
differ. Locators below give source files and exact LaTeX labels or Markdown
section names, so they do not depend on PDF pagination.

| Alias | Local source |
| --- | --- |
| P | [Adaptive-OBBT manuscript](../../paper-adaptive-obbt/main.tex) and its included `sections/` and `appendices/` |
| P-review | [Final review responses](../../paper-adaptive-obbt/evidence/REVIEW-RESPONSES.md) |
| P-lit | [Literature audit](../../paper-adaptive-obbt/evidence/literature-audit.md) |
| A | [October adaptive study](../../research-20261003-adaptive-obbt/README.md), especially [CLOSEOUT](../../research-20261003-adaptive-obbt/CLOSEOUT.md) |
| I | [September iterated theory](../../research-20260922/iterated-obbt/theory.md), [complete composite/boundary proofs](../../research-20260922/iterated-obbt/proofs-12-11.md), and [theory review](../../research-20260922/iterated-obbt/review-theory.md) |
| S | [Structural-oracle report](../../research-20261022-structural-oracles/REPORT.md) and [design](../../research-20261022-structural-oracles/theory/design.md) |
| V | [Solver portfolio assessment](../../solver_improvements/review/assessment-and-protocol.md) and [feature register](../../solver_improvements/review/feature-register.csv) |
| R243 | [Later compiled theory directory](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/) |
| D26 | [Current decomposition adjudication](../../research-20261026-decomposition/results/REVIEWED.md) |
| J26 | [Current joint-convexification results](../../research-20261026-joint-convexification/RESULTS.md) |

The inventory covers the requested manuscript and precursor theory, the
structural-oracle theory/report, selected relevant extracted solver studies,
and pertinent current research. Discovery used bounded directory listings and
targeted `rg`; archived containers, repeated source snapshots, build trees and
experimental run trees were not recursively audited. This is a mechanism-level
duplication map, not an assertion that every historical implementation release
has been individually verified. Later reports contain evolving work; the
scoped result sections below take precedence over stale opening summaries.

P-lit already credits repeated OBBT, incumbent cutoffs, current-round filtering,
dual Lagrangian variable bounds, learned selection, fixed-point methods,
McCormick convergence orders, and cluster thresholds to prior literature.
Its full-text access gaps include Bompadre–Mitsos 2012, Najman–Mitsos 2016 and
other sources. This local audit neither fills those gaps nor draws new negative
claims about their contents. No network source was consulted.

## Mathematical contract that every extension must preserve

For a box $B=[\ell,u]$, cutoff $U$, and projected relaxed objective

\[
K_U(B)=\{x\in B:\phi_B(x)\le U\},\qquad T_U(B)=\operatorname{hull}K_U(B),
\]

validity means $\phi_B\le f$ on original feasible points in $B$.
Monotonicity means $\phi_{B'}\ge\phi_B$ on $B'\subseteq B$.
Literal reuse of a lifted point additionally needs compatible lifted variables,
the same objective, and lifted nesting $R(B')\subseteq R(B)$, or a new
feasibility check. These are different assumptions.

P, `sections/foundations.tex`, `eq:validity`, `eq:monotonicity`,
`eq:closed-family`, and `prop:fixed-limit` distinguish:

- compactness/attainment of each support problem;
- monotonicity of the **whole construction**, including cuts and auxiliary bounds;
- closedness along decreasing boxes, needed to identify the iteration limit
  with a fixed box;
- nonempty iterates and a cutoff at least the relevant optimum when a retained
  minimizer is required.

A global incumbent outside a node is not a protected point of that node.
An empty cutoff set establishes absence of points with objective at most the
cutoff, not necessarily infeasibility of the original model. Changing the
formulation, relaxation, row scope, or integrality treatment changes the
operator whose behavior is being certified.

## Result status and duplication map

Here **proved** means a mathematical statement with its stated premises and
proof in the local source. **Conditional** emphasizes substantive inputs not
generally discovered by the existing method; it does not mean a missing proof.
Implementation and performance require separate evidence.

| Result already available | Closest precise locator | Status, assumptions, and duplication boundary |
| --- | --- | --- |
| Validity, isotonicity, persistent fixed boxes, greatest fixed box, fair directional limits | P `foundations.tex`: `lem:order`, `lem:sequential`, `lem:fixed-persist`, `lem:greatest-fixed`, `prop:fixed-limit`; I §§1, 5 | **Proved.** Exact directional updates in the same monotone family; equality of the limit with the greatest fixed box requires decreasing-family closedness. Arbitrary selective schedules need not reach that limit. A generic fixed-point or order theorem is not new. |
| Sharp-growth quadratic convergence; quadratic-growth linear envelope and cutoff floor | P `local-rates.tex`: `prop:sharp-growth`, `prop:quadratic-growth`; I Propositions 2–3 | **Proved, conditional on uniform growth and relaxation error.** The scalar sufficient condition is $4\tau/\mu<1$, with width floor at most $2\sqrt{\epsilon/(\mu-4\tau)}$. This is not necessary and is already related to established cluster thresholds. |
| Shape/position-dependent second-order model and homogeneous OBBT map | P `local-rates.tex`: `ass:tangent`, `thm:tangent-contraction`, `cor:tangent-rate`; I Theorem 4 | **Proved conditional local analysis.** Uniform second-order remainder, admissible comparison boxes and a strict tangent-map contraction are required. This gives an upper geometric rate and $O(\sqrt\epsilon)$ floor, not a universal exact successive ratio. |
| Exact model-specific rates, nonunique eigenboxes, row/face stalling tests, boundary minimizers | P `local-rates.tex`: `prop:tangent-eigenrate`, `prop:two-variable-rate`, `prop:rectangle-map`, `prop:asymmetric-eigenboxes`, `prop:quadratic-rows`, `thm:boundary` | **Proved.** Matching rate needs exact tangent model, zero slack and a positive eigenvector/sandwich. Exact lower-rate claims are Jacobi-specific. General nonzero-remainder stall tests require a strict negative face margin. Boundary results have separate coarse-step and refined-regime premises. |
| Ordinary clipped composite McCormick second-order expansion | P `local-rates.tex`: `thm:composite-expansion`; `appendices/local-proofs.tex`; I Theorem 12 | **Proved** for the specified smooth factorable construction with clipping. Generic composition/order rules are established prior work. Auxiliary variables occurring in separately relaxed constraints do not automatically fall under this objective-only tangent theorem. |
| Critical behavior between strict contraction and strict stall | P `local-rates.tex`: `ex:critical-scalar`; P-review resolved-findings table | **Proved example.** Sublinear convergence and a cubic-root cutoff floor already show that the two sufficient regimes are not exhaustive. A sublinear example alone is not a new classification. |
| Frozen-round primal ceilings | P `certificates.tex`: `prop:current-round`; A `theory/remaining-benefit.md`, R2 | **Proved, implemented and used as numerical screening.** A relaxed feasible point bounds how much a support can move. It cannot authorize moving a variable bound to the witness coordinate. No monotonicity of future rebuilt relaxations is needed for this one-round statement. |
| Protected boxes, short certificates, merging, original-point hulls, objective ceilings | P `certificates.tex`: `thm:protected`, `prop:fixed-box`, `prop:join`, `cor:original-points`, `cor:objective-ceiling`, `cor:limit-ceilings`; A R3 | **Proved; exact reference checker exists.** Endpoint witnesses must be feasible on their own rebuilt hull. At most $2n$ face witnesses suffice; an objective witness may be added. Projected monotonicity proves persistence; literal lifted reuse needs lifted nesting. A protected box limits OBBT, and is not a replacement search domain. |
| Cutoff expiry and exact cached-pool frontier | P `cutoff.tex`: `prop:face-threshold`, `prop:box-threshold`, `prop:mixing`, `prop:frontier`, `prop:cutoff-response`, `prop:continue`; A R4 | **Proved.** The pool threshold is the maximum over faces of the least objective among retained witnesses on that face. The true box threshold minimizes over the full rebuilt relaxation on each face. Convex-pool frontiers need only single points and two-point cutoff mixtures. Continuing from an old tightened box versus restarting is already compared by order. |
| Remaining movement from a matrix majorant | P `residual.tex`: `thm:residual`, `prop:least-majorant`, `cor:witness-residual`, `cor:cutoff-tail`; A R5 | **Proved, conditional on a uniform comparison matrix on an invariant region.** For $p=(-\ell,u)$, $d=p-F(p)\le\bar d$, $\bar d+Me\le e$ bounds total motion by $e$ and motion after $m$ exact rounds by $M^m e$. Global $\rho(M)<1$ is sufficient, not necessary. Finding a useful $M$ is unresolved in general. |
| Fixed-matrix dual envelopes, primal–dual brackets, exact no-change cutoff | P `constraints.tex`: `prop:dual-envelope-con`, `cor:cutoff-multiplier-con`, `prop:bracket-con`, `prop:threshold-con`; A C1–C3 | **Proved.** Cached feasible duals remain upper bounds on signed supports after RHS changes; retained primal points give lower bounds. Exact no-change threshold minimizes the objective on the old support face and can require another LP. A zero cutoff multiplier only gives local/basis information, not global insensitivity. |
| Dual reuse after rebuilding coefficients | P `constraints.tex`: `lem:frozen-con`, `prop:corrected-dual-con`, `ex:rebuilt-dual-con`; `appendices/numerical-validation.tex`: `prop:dual-residual` | **Proved.** The old dual with new RHS alone is generally invalid. The corrected upper support bound is $\pi^Tb+\max_{z\in Z}(c-A^T\pi)^Tz$, for $\pi\ge0$ and valid residual-column bounds. If only original-variable columns change and auxiliary residuals cancel, original box bounds suffice. Repeated LP-free reuse is already illustrated by the square example. |
| Exact basis regions with rebuilt matrices and a complete coverage test | P `constraints.tex`: `prop:basis-region-con`, `prop:rebuilt-basis-con`, `thm:cover-con`, `prop:coverage-con`; `appendices/parametric-proofs.tex`; A C2, C4 | **Proved conditional verification.** Nonsingularity, primal feasibility and dual sign on each proposed region; derivative bounds and a complete invariant-region cover for every direction. Rebuilt derivatives include $\pi^T(\partial b-\partial A\,z)$. Coverage is already finitely decidable for proposed polyhedra; the tuple count can be combinatorial. Merely adding this finite test would duplicate P. |
| Affine equality changes the exact map; nonlinear repair transfers growth | P `constraints.tex`: `prop:equality-con`, `thm:repair-con`, `cor:repair-rate-con`, `ex:graph-con`; A C5 | **Proved, conditional uniform constants.** With $r=\kappa(\beta w^2)^\alpha$, $w(T(B))\le2r+2\sqrt{(\epsilon+\tau w^2+Lr)/\mu}$. Repair stays in the certified growth/Lipschitz neighborhood; it need not stay in the box. A KKT residual does not prove these constants. Formulation elimination can outperform repeated tightening. |
| Safe floating rows, arbitrary approximate-dual bounds, certified closure with honest failure states | P `numerical-validation.tex`: `prop:row-correction`, `prop:dual-residual`; P `algorithms.tex`: `lem:lp-certificate`, `thm:closure`, `prop:sidecar-validity` | **Proved contracts and separate implementations.** Exact rational primal/dual replay commits an exact round or returns inconclusive/unfinished while preserving prior rounds. Directed residual evaluation supports conservative numerical bounds. Neither validates an incorrectly scoped cutoff or every part of a native solve. General inexact validity and primal/dual stopping brackets are not open. |
| No tail guarantee from finite history; no baseline comparison from an enhancement ledger | P `residual.tex`: `prop:history`; P `effort.tex`: `prop:ledger`, `prop:no-comparison`; `appendices/scheduling.tex`: `thm:interleaving`, `prop:rescue`; A `theory/effort-allocation.md` | **Proved counterexamples and conditional scheduling guarantees.** Any strictly decreasing finite history can precede stall or full collapse in valid monotone closed families. Independent baseline interleaving/rescue bounds already exist. A work ledger concerns the enhanced trajectory and cannot bound its native work against an unchanged baseline. |

### Corrections that materially change the baseline

P-review explicitly records these resolutions; do not reopen them using the
older wording in I or A.

1. **After-round residuals.** A R5 says an upper residual cannot be subtracted.
   P proves the stronger valid conclusion for the exact image:
   $p_1-p_\infty\le Me\le e-\bar d$. It follows by summing the bounds on
   later exact increments. The caveat remains for a partially updated state,
   which need not equal $F(p_0)$.
2. **Repair constants.** A's graph example uses a coarse objective Lipschitz
   constant and factor $15/16$ in a small neighborhood. P `ex:graph-con`
   already derives the one-sided repair constant $L=1/2048$, uniform factor
   $25/48$ on its entire admitted family, and factor $1/3$ at width at most
   $1/8$. It also gives a finite graph-tangent variant with factor $3/4$.
   Rediscovering these sharper constants is not an advance.
3. **Exactness and schedules.** I's review identified overclaims of an exact
   arbitrary-box rate and transfer to sequential lower rates. P instead
   states geometric sandwiches/kth-root rates and explicit Jacobi scope.
4. **Fixed limits and lifted witnesses.** Compact nested boxes alone do not
   prove fixedness; projected order alone does not allow literal auxiliary
   reuse. P supplies the missing separate premises and counterexamples.

## Later studies that constrain proposed novelty

### Structural oracles: exact marginals and reuse already developed

S `theory/design.md`, Theorems 1–3, proves exact conditional binary
elimination, bounded bucket-query correctness and dependency-local message
reuse for an immutable compiled plan. A message is reusable only when its
dependency domains match; weaker old lower bounds can remain valid after
restriction even when they are no longer exact query answers. Width-based
work is exponential in induced width. Rational operation counts must also
charge coefficient bit lengths, compilation, traceback and full output.

S [conditional supports](../../research-20261022-structural-oracles/theory/conditional-supports.md)
proves $f(x)\ge B_{i0}+(B_{i1}-B_{i0})x_i$ on binary source points.
Its §“Interrupted prefixes and selection” already proves the weaker valid
root-plus-one-slice row when the other slice is unfinished. S design §7.2
already proves min-marginal cutoff pruning $L_{ib}>U$, with the separate
strict-improvement interpretation of equality. These statements do not imply
feasibility of a box attainer under ignored rows.

The [calibrated-marginals handoff](../../research-20261022-structural-oracles/experimental/calibrated-marginals/HANDOFF.md)
contains a bounded upward/downward prototype with full one-bit witnesses and
retained complete prefixes. The later S report records scoped mathematics/
kernel approvals and a prepared, unmeasured 252-attempt component plan.
Thus “compute all marginals with two-way messages” is already a mathematical
and prototype baseline, not a fresh idea. Returning $q$ full $n$-coordinate
witnesses costs $\Omega(nq)$ even if floor computation is shared.

S [residual theory](../../research-20261022-structural-oracles/theory/residual.md)
already supplies forest-plus-residual floors and quantified loss examples.
S [priced theory](../../research-20261022-structural-oracles/theory/priced.md)
already supplies rational Lagrangian prices for ignored affine rows, complete
retained-price floors, conditional supports and ownership rules. A finite
price portfolio does not require optimizer convergence for validity.

Count-aware elimination is implemented and separately reviewed. S report
§“Count-aware exact attainment” records original-row authority, not merely box
authority, and original feasible attainment checks. Resource states can be
pseudopolynomial or multiply across resource dimensions. Merely proposing an
extra count state repeats an existing extension.

### Specialized continuous projection and bound-event methods

R243 [shared-reciprocal-projection.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/shared-reciprocal-projection.md)
already specifies all exact coordinate projections for

\[
0<L_i\le y_i\le U_i,
\quad\sum_i y_i\le R,
\quad\sum_i b_i/y_i\le B,\qquad b_i>0.
\]

Sorted water-filling events, deletion queries and quadratic endpoint equations
give $O(n\log n)$ exact-real operations and $O(n)$ storage. Its operation
model gives unit cost to square roots and exact comparisons. A rational-weight
subclass has an exact `Fraction` prototype and directed quadratic-root
enclosures; the note reports 401 checks. This does **not** establish general
irrational-weight polynomial bit complexity. It does refute any claim that
shared all-coordinate projection is wholly undeveloped locally.

R243 [extended-concentration-theory.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/extended-concentration-theory.md),
C6–C8, already derives capped common-concave-cost resource oracles, exact
subset projections with potentially multiple holes, cost normalization,
one-row knapsack certificates and lower-bound shifts. Source-validity,
root-enclosure and domain assumptions matter; prototype checks are not native
deployment evidence.

R243 [two-pass-chain-hulls.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/two-pass-chain-hulls.md)
already proves exact forward/backward state and control hulls for a pure
monotone nearest-neighbor chain, using exact inverse oracles. Cross-stage
constraints and an objective cutoff are outside its exact-projection theorem
unless incorporated. The note explicitly says full native backward hull
tightening is unimplemented and gives no uniform bit bound.

Further cheap-node ingredients already exist as derived, unintegrated results:

- R243 [theory2219.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/theory2219.md): exact interface-bound thresholds for local dominance, with private-domain and rollback checks.
- R243 [theory2481.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/theory2481.md): group-price bounds updated through changed-item minima after branch restrictions.
- R243 [theory_embedded_network_fixing3761.md](../../solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/theory_embedded_network_fixing3761.md): transfer of certified binary-network budget fixings into a larger MINLP, with local bound provenance.
- [Discopt dual-ray-repair.tex](../../solver_improvements/unpacked/discopt-latest/discopt/docs/performance-research/dual-ray-repair.tex): bounded dual-damping proposals followed by directed validation; open columns impose residual sign conditions. It also documents why empirical safety margins fail under cancellation/box amplification.

These block a broad novelty claim for event-driven reuse, cheap branch-local
dual bounds, specialized projection replacing LPs, or approximate-dual repair.
The unresolved part is a stronger, precisely scoped guarantee or an affordable
verified implementation, not the general principle.

### Other intervening studies: conditional bounds and interruption

[October 8 conditional-quadratic theory](../../research-20261008-discopt/rank-one/conditional-quadratic-bound-candidate.md)
already gives an independently reviewed pre-LP rule combining an energy
certificate, a conditional sign argument and a positive quadratic remainder
to bound a variable. Its [study overview](../../research-20261008-discopt/README.md)
records a 122-input census: improved declared integer endpoints occurred only
on NVS13/NVS18 in one family. Better intermediate endpoints did not improve
NVS18's final root box, and the ordinary NVS13 route obtained a stronger box
without the new caps while still issuing thirty OBBT probes. Therefore
"derive cheap coupled quadratic bounds before OBBT" also has a concrete
local predecessor, with negative evidence about incremental usefulness.

The [October 8 closing checkpoint](../../research-20261008-discopt/STOP-CHECKPOINT.md)
records passive capture of 96 matching consecutive paired LP calls, but no
evaluation of intermediate multiplier bounds or early-stop speedup. This is
an acquisition artifact, not evidence that interrupting a support solve is
already profitable. Its [literature audit](../../research-20261008-discopt/literature-audit.md)
specifically credits established sibling learning, bilinear-plane multiplier
adjustments, Lagrangian range reduction and OBBT-derived variable bounds.

The [October 9 broad study](../../research-20261009-broad/README.md) reports
whole-solver improvements from a bundle of routing/backend changes. They
cannot be attributed to a new OBBT policy: its diagnosis explicitly includes
relaxation building and root OBBT overhead. Its augmented-Lagrangian theory
already provides certified exclusion regions under convexity and regularity
premises, with opt-in implementation and no general default-tolerance gain.
This is an alternative downstream bounding mechanism, not proof that every
later local solver study failed to improve performance.

### Adjacent 26 October research and current OBBT candidates

D26 [inexact-oracles.md](../../research-20261026-decomposition/directions/inexact-oracles.md)
is a candidate for gap-dependent selective refinement of finite recourse
brackets, including stale jobs and explicit oracle costs. Its own comparison
already credits inexact decomposition and additive error budgets to
`paper-separator-certificates`. D26
[relative-message-errors.md](../../research-20261026-decomposition/directions/relative-message-errors.md)
develops shared-sensitivity and discrete-margin relative-message certificates.
These are not general OBBT theorems, but an OBBT allocation theorem should
compare with them rather than claim newness for certified brackets or
selective refinement alone. Full feasible recovery and an absolute bound
are stronger authorities than relative-value accuracy.

J26's reviewed coupled-hull and cut-oracle results show an alternative to
spending more on an unchanged weak termwise relaxation. They do not establish
an OBBT scheduling theorem or a speed gain. They are relevant stronger
baselines when a proposed width metric is meant to measure relaxation value.

The same-topic parent currently has two **unreviewed candidates**:

- [Facet migration](../directions/facet-migration/main.md) gives sharp
  corresponding-facet slack gains and monotonicity of a fixed corrected dual
  bound on nested McCormick boxes. Its residual formula and dual reuse are
  already P; the proposed addition is the quantitative row identity.
- [Scalar cache closure](../directions/scalar-cache-closure/main.md), SC1–SC2,
  claims exact closure of fixed cached multipliers while only one original
  endpoint varies. Under rational original-factor quadratic McCormick rows,
  auxiliary balance and fixed other endpoints, it gives piecewise quadratic
  inequalities, algebraic degree at most two and polynomial bit work. The
  comparison is with P's repeated corrected-dual example and established
  nonlinear range reduction. The potential advance is the explicit finite
  closure/bit-cost theorem, not LP-free propagation itself. Its cache-work
  separation is more specific than P's existing sublinear-OBBT example.

Neither candidate certifies that exact OBBT has reached its fixed box. Neither
is promoted by this audit; proofs and prior-art comparisons need independent
review. Concurrent files can change after this audit.

### Cost premises that must not disappear in a new statement

P `certificates.tex`, `sec:cert-cost`, charges $O(kN+kn)$ arithmetic operations
to check $k$ lifted witnesses against rows with $N$ nonzero coefficients,
plus objective evaluations. Finding the witnesses can still require $2n$
support proposals. Computing the true face cutoff threshold can require
$2n$ face minimizations. P `residual.tex`, `sec:residual-cost`, charges
$O(\operatorname{nnz}(M)+n)$ exact operations for a supplied majorant, while
explicitly excluding discovery of the uniform comparison matrix.

These are arithmetic counts. Rational numerators/denominators, row generation,
root enclosures, exact comparison and certificate storage also cost work.
The basis-cover tuple count and bounded-width message tables can be
combinatorial even with exact individual checks. One-dimensional real-oracle
formulas do not imply bounded bit complexity, especially at algebraic equality.
Any claim of cheap native information must count capture, conversion,
recognition failures, publication and invalidation; those phases dominate
several retained studies. No LP-count result alone bounds these costs.

The separate [monotone-system FBBT hardness result](../../results/fbbt-monotone-system-hardness.md)
proves PosSLP-hardness of approximating a designated limiting lower bound
within $1/4$, even with tiny directed defining-equation components and a
promised feasible unit-cube system. It concerns a different propagation
operator and does not prove hardness of the parent's scalar cache closure
or of every OBBT family. It does show why small feedback components and
simple formulas alone cannot justify a general polynomial bit-cost claim.

## What failed or remains unestablished in practice

| Study and source | Retained observation | Permitted conclusion |
| --- | --- | --- |
| I [experiment report](../../research-20260922/iterated-obbt/experiment-report.md); P `experiments.tex` and `appendices/precursor-study.tex` | Repeated external tightening reduced widths/nodes on some cases but did not offset its cost; first-round expense was concentrated in integer-only nonlinear models. P corrects historical solved-count and interrupted-round interpretations. | No general external repeated-OBBT payoff. Slow observed ratios do not identify a theorem-level stall, especially under positive cutoff slack and selected long trajectories. |
| A CLOSEOUT; P `experiments.tex`, `tab:campaign`, `tab:work` | 120 runs, 20 models, two seeds, three arms. Each solves 14/40. Additional LPs: fixed 2,172, adaptive 1,719. Total sidecar time rises 19.530 to 23.123 seconds; only two directions screened by cached witnesses. PAR-2 means: native 13.855, fixed 13.988, adaptive 13.997 seconds. | 20.9% fewer LPs does not prove less enhancement work or faster solving. No demonstrated speedup, no isolated effect of future-round certificates, no reliable slowdown claim from small shared-host differences. Native SCIP remains the supported default. |
| V r110 `research/sparse435_decision.json`, `aggregation420_decision.json` | Sparse pinned-row screening and aggregation confirmation fail their declared general-speed screens. Sparse screening has 1,136 calls; its primary shifted-geomean ratio is about 1.020 with unchanged qualified count and an incumbent-availability loss. | Retain optional/off decisions. Selected objective improvements do not override full-population failures. |
| V r110 `research/obbt_budget322_summary.json`, `obbt_budget323_summary.json` | Complete 720/558-row SCIP budget comparisons. Qualified counts tie across base/half/fifth: 161 per arm in 322, 160 in 323; source decisions explicitly withhold default change without full comparison/confirmation. | Lower nominal effort settings need not produce less actual work, better quality or a qualified general-speed improvement. These settings are already studied. |
| [Discopt screen-selection.tex](../../solver_improvements/unpacked/discopt-latest/discopt/docs/performance-research/screen-selection.tex) | 162 comparisons; each arm certifies 33/54. Adaptive skips occur on development cases; no held-out case exercises skipping. Mixed bounds and large inactive-control timing variation remain. | Component savings and individual affected-case wins do not validate the adaptive schedule generally. Experimental options remain off. |
| S component study, report §“First component results” | Same floors/supports on 48 arms and 816 query checks; reuse has about 65–76% lower component time on fixed path workloads. Imports/serialization/independent validation excluded. | A finite component result, not a whole-solver or population speed theorem. |
| S exact/residual/priced frozen studies | Three studies of 432 attempts each; all 48 engineering gates fail. Pricing completes 15,145 price trials with zero price winning every completed query. Some favorable Discopt penalty scores change route/provenance while cold/native clocks worsen. | No accepted whole-solver gain. Pricing did not strengthen this panel. Provenance/route effects cannot be relabeled stronger mathematical bounds or faster optimization. Strict endpoint discrepancies and failed checks remain failures. |
| S later count and cheap-attainment sections | Larger count run: 55/96 accepted exact external proofs, 41 failed cases; enlarged policies succeed 47/48, but all successful queries are cold with zero reuse. Cheap wrapper: eight exact closures, then one failed and fifteen unstarted cases. Final 432-slot cost comparison remains unrun. | Genuine scoped functional progress; no accepted complete-process cost benefit, fallback qualification or incremental reuse savings. Headline opening summaries are older than these scoped sections. |
| R243 reciprocal and deployment notes | Supplied-schema tight-family wins coexist with small/loose-control regressions. `no-regression-deployment-contract.md` rejects unconditional recognition after a 96-call negative-control diagnostic. | Specialized mathematics and prototype correctness do not establish beneficial automatic recognition or default deployment. |

These are retained historical observations, not newly rerun measurements.
Failure of a tested policy does not prove the mathematical research direction
impossible. Conversely, increasing repeats without changing a failed mechanism
would not supply a new hypothesis.

## Short proof checks that prevent false extensions

These are audit diagnostics, not novelty claims. Their complete arguments are
included because each distinguishes two easily confused authorities.

**1. A current-round witness cannot certify all later rounds.** On $[0,u]$,
relax $s=x^2$ by $s\ge0$, $s\ge2ux-u^2$, $s\le ux$, with cutoff
$s\le0$. Then $s=0$ and $x\le u/2$; $(u/2,0)$ is feasible and
attains that support. On its hull $[0,u/2]$, the new tangent requires
$s\ge ux-u^2/4$, which this point violates by $u^2/4$ when $u>0$.
Repetition halves $u$ forever and tends to zero. The initial witness bounds
only one-round movement. Closest source: P `ex:halving`, A R2.

**2. A fixed cached update need not be exact-OBBT fixed.** In the same example,
choose the legal cache multiplier $\pi=0$ for the support objective $c=x$.
The corrected bound is $G(u)=\max_{0\le x\le u}x=u$, so the cached update
is already fixed for every $u$, while exact OBBT returns $u/2$. This
one-line counterexample applies even with perfect row provenance and exact
arithmetic. A closure theorem for a cached surrogate must say which process
it closes; it is not an exact-OBBT stopping theorem.

**3. Rebuilt RHS substitution can exclude a true incumbent.** P
`ex:rebuilt-dual-con`: cutoff $s\le1$, box $[0,2]$, tangent
$4x-s\le4$. Multipliers $1/4$ on tangent and cutoff prove support $5/4$.
Rebuild at upper endpoint $5/4$. Keeping multipliers and using only the new
RHS yields $25/64+1/4=41/64<1$, yet $(1,1)$ is original feasible.
Residual $1-2(5/4)/4=3/8$ contributes at most $15/32$, giving the valid
corrected bound $71/64$; exact rebuilt support is $41/40$. Therefore
changing coefficients must be accounted for even if the previous dual was
exactly optimal.

**4. A conditional value cannot be pruned at equality without a
search convention.** For one binary variable and $f\equiv0$, both states
have exact conditional floor $0$, and incumbent $U=0$ is valid. Removing
every state with $L_{ib}\ge U$ removes every optimum. Using $>U$
preserves all solutions of value at most $U$; equality is usable only under
a strict-improvement contract that separately retains the incumbent answer.
Closest source: S design §7.2. A new downstream threshold must specify that
contract rather than hide it in a tolerance.

## Most useful genuinely open extensions

These are **research questions**, not proved new results. The requested audit
does not invent an unsupported theorem merely to populate a contribution list.

| Priority | Sharply stated gap beyond the existing result | Evidence and obligations for a useful advance |
| --- | --- | --- |
| 1 | Obtain useful native certificates with **changed-data cost**, rather than checking every point against every row after every event. | Existing row checks, message dependency caches, facet monotonicity and branch-price updates are the baseline. State immutable source/row ownership, changed-row/column incidence, cutoff events and rollback semantics. Count initial capture, failed checks, storage and full witness output. A positive result needs a nontrivial admitted model class and an amortized bound relative to an explicit reuse sequence. |
| 2 | Automatically construct a **useful** uniform sensitivity or repair certificate over a region containing subsequent iterates. | P already supplies finite coverage and rational verification. New work must reduce the discovery/coverage burden, include singular/degenerate boundaries and all supports, certify neighborhoods and constants, and show the constants can establish a useful bound on a meaningful class. Reproving implicit-function or Hoffman transfer is insufficient. |
| 3 | Extend scalar cached closure to coupled endpoint changes with controlled representation/bit complexity. | Parent SC1–SC2 is the current narrow candidate; P already has fixed-point theory and corrected duals. Even one shared auxiliary can couple scalar problems. A theorem must state whether it computes the cache closure, exact OBBT closure, or only safe original-point bounds; it must count algebraic degree, root comparison and repeated invalidation. General polynomial solvability cannot be inferred from degree two in each scalar restriction. |
| 4 | Choose inexact endpoint effort by **certified downstream events**, rather than width alone. | Primal–dual brackets already stop an endpoint solve at a requested support gap. A stronger result could target integer rounding, a rigorously certified objective-bound threshold, or a declared downstream oracle's decision. Define what decisions are preserved, handle threshold equality explicitly, and include certificate/refinement work. Compare with D26's existing selective-refinement work theorem and stronger relaxation baselines. No generic search-time conclusion follows. |
| 5 | Compile recurring cutoff/domain queries more cheaply than separate OBBT calls on a broad recognized class. | Reciprocal-budget all-coordinate projection, chain hulls, conditional elimination and calibrated marginals already supply special cases. A genuine extension needs a new class or a stronger bit/amortized guarantee, with recognition and event ordering counted. Avoid treating exact-real root/sum-of-radicals comparisons as unit-cost bit operations. |
| 6 | Identify a testable structural condition under which a certified bound on residual tightening predicts a meaningful **objective decision** or a bounded search process. | P already bounds remaining relaxation-gap improvement and disproves inference from a generic ledger/history. State a specific downstream algorithm and cost model; compare against that algorithm's baseline. An objective certificate can be valuable without implying wall-clock speed. A theorem about expected search time additionally needs a justified probability/workload model. |

The strongest near-term mathematical direction is **finite closure and
amortized use of native cached inequalities with explicit algebraic and
dependency costs**, starting from the parent's scalar closure candidate.
It builds on the integrated paper's actual corrected-dual theorem rather
than reproving it, and it addresses the expensive repeated-use gap exposed
by the experiments. The immediate bar is independent proof/prior-art review
of SC1–SC2, followed by a scoped coupled or changed-data theorem. A broader
controller, extra LP budget heuristics or another generic safe-dual bound
would not meet that bar.

## Commands and verification

Read root `AGENTS.md`, this program's `AGENTS.md` and `PROGRAM.md`. Source
inspection used `rg --files`, targeted `rg -n`, bounded `find -maxdepth`,
`cat` and `sed` on the sources linked above. Representative discovery commands
actually executed include:

```sh
rg -n -i 'obbt|bound.tight|tightening' solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory -g '*.md' -l
rg -n -i 'OBBT|bound.tight|scheduling|effort|dual|reuse' solver_improvements/review/feature-register.csv solver_improvements/consolidated/README.md solver_improvements/review/assessment-and-protocol.md
find research-20261026-bound-tightening -maxdepth 3 -type f
```

An inline `python3` JSON inspection loaded the two r110 OBBT budget summaries
and printed their keys, per-arm counts and recorded decisions; results are
reported in the practical-evidence table. No historical solver or checker
was rerun, and historical test counts remain attributed to their sources.
The final inline Markdown check validates local link targets and the named
manuscript labels only. The final results are recorded below; this is a
document check, not mathematical verification, project-wide testing or a
CI result.

Final targeted result: the inline `python3` document check passed all 38 local
link targets and all 68 cited manuscript labels, with no control characters
or unbalanced inline-math lines. No project-wide checks or CI checks ran.
