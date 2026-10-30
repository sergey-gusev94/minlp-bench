# Solver and report state audit, 2026-10-29

Read-only inspection; no builds, tests, server jobs or source changes. GitHub pull requests were read explicitly with `-R sergey-gusev94/{discopt-dev,scip-dev}` because local default gh repository can follow upstream and give misleading results.

## Scope and accounting

Current report PR: https://github.com/sergey-gusev94/minlp-bench/pull/1, branch `feat/solver-speed-campaign`, report checkout `/home/sgusev/worktrees/minlp-campaign-report`, HEAD `59f7d32` at audit. Parent should preserve existing unrelated dirty data/declaration files.

Authoritative topic membership: `report/data/campaign-execution/topic-map.json`, `document=main`; performance decisions: `report/data/campaign-decisions/measured-decisions.json`. Master map has 24 topics / 44 implementations across main plus archives, so counting its top-level counts as remaining/new mathematical work would be wrong. Main has exactly 20 topics × 2 solvers = 40 measured implementations; 13 accepted ON / 27 OFF, seven Discopt ON and six SCIP ON. Each branch switch default is OFF; every mathematical feature PR is OPEN and unmerged. ON is a recommendation, not current runtime behavior or upstream adoption. Existing isolated gains cannot be added.

Historical selection boundary is explicit in `report/chapters/scope.tex` sections Selection rule and Excluded research mechanisms: previous campaign excluded all Oct26 mechanisms (including superseded earlier continuous methods). New user request broadens the documentation inventory. Add a forward-looking roadmap without silently changing historical campaign membership, decision counts, or calling the completed selected campaign unfinished.

Frozen baselines, peeled annotated tags:

- Discopt `baseline^{}` = `8740242d1688072bd9b444cc106a5b2370ccad86`; local and origin/main same. `official^{}` = `c974c4ac0511ef088040b65756f99c33996f1aa6`.
- SCIP `baseline^{}` = `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` (AB5); local and origin/main remain `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` under no-merge scope. `official^{}` = snapshot `8e21ec6c8aba0fbaad6469140cf486dc58b15584` of SCIP v10.1.0 source tree.

Important: plain `git rev-parse baseline` returns annotated tag object, NOT these source SHAs.

## Exact current main topics and implementations

| Topic | Discopt advice / measured source / comparison | SCIP advice / measured source / comparison |
|---|---|---|
| grid-counts | ON / `c50a3fbf8c990a530615c1d61e452fda01ac8f63` / `40457246063` | ON / `0864c85f396ca42fe2b18ee7e169f6e145972d1f` / `40806296755` |
| constrained-counts | OFF / `62ac2b239f6f87a777f9c692ee2725b371fd8377` / `40757300992` | OFF / `79281b5eeb511ea980046f4acd3418c8103dec24` / `40822539609` |
| assignment-flow | OFF / `799ba42248d473407090c14c63677e9044035be9` / `40604050344` | OFF / `3d2bfa9824bdc76a2117b50c673908171dd5300d` / `40823070096` |
| boolean-exact | ON / `4dc4335f362113e7dd4ed5a9726743d08da84e01` / `40533898819` | ON / `b43cf2e1cf650ac5e81b76803c2dbfb9706415a6` / `40799722530` |
| binary-aliases | OFF / `707e35972e940c53ed439eb907aa02fabc95d846` / `40966498449` | ON / `2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9` / `40809990538` |
| potts-elimination | ON / `bb9f4cced732d331468299eac8872596b9d754f8` / `40537297722` | OFF / `09d2c421b14dce42a09ca6b8b4d18f6548b4ed83` / `40822506191` |
| binary-count-forest | OFF / `a153e65970b4efbbc4879a59fcd1a76bfe98cc06` / `40593625949` | OFF / `b2f13cdfa5f47a6656823b17965effc309f2e13c` / `40823035585` |
| count-frontier | OFF / `10e73b336cc44b802d879c5f1f8251b974dcb3fc` / `40616068911` | OFF / `f6a65b63666e5eddaf86b81e451dc85908f7b49b` / `40909287519` |
| cardinality-core | OFF / `3971fe7e6cdda65d3edc451833fb1c47df9b0fba` / `40749185458` | OFF / `ea20c7a84bc3b41899db7b0f42d5a5b1f1e9f9e8` / `40822522397` |
| resource-band | OFF / `828db79b1e0b181e4330ec4697c3dd2e53ff7137` / `40608927549` | OFF / `c72ff8c16cedd9732163101e80eabb1bf10ca013` / `40823078294` |
| concave-cardinality | OFF / `efc711c59354eaa56cc56eb9a3890396a82bd999` / `40750817118` | OFF / `7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a` / `40822530083` |
| reflection-rescue | ON / `2c4d7c3d83949621a95a27d0ed74a74a676c83a2` / `40544625075` | ON / `fc8cc5ddb83f7badba4db4919b558c117daddb2a` / `40801619924` |
| integer-quadratic | ON / `be321d7d363e479be17501eb2e7cc208d78f958b` / `40463321645` | ON / `848168cec8078789386ca6741e0134217fcef0d0` / `40823027721` |
| integer-energy | OFF / `79313220d892c26cfb467429cd772c05d915a4e5` / `40456908790` | ON / `2ff1489366dba2101fb92231215f1ba649f6e163` / `40822143774` |
| integer-aggregate-row | OFF / `32625d85c40617f7976871ee53bfb7a08f90db8b` / `40623523333` | OFF / `a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7` / `40848954543` |
| finite-energy-cover | OFF / `a6a7e1078063bbf381527bbad86020be07c19d14` / `40584616452` | OFF / `ac66093de8a602f8b10c4b92c9cb5a937a3c06a2` / `40822562687` |
| diagonal-attainment | ON / `546f119c5b118e8566d8afc99c71b0dbf7907106` / `40457775266` | OFF / `5a43b4777b3904e3c018e5396284cd91b0420c0b` / `40822555330` |
| finite-fibers | ON / `dc4d20007c040d7a93cf1a84fdac92c63e50f671` / `40564946748` | OFF / `cc69bfab3193ca142479335e0ccbdc97fcf086de` / `40822498108` |
| finite-log-images | OFF / `fb07c4b8fa65517722616e3d56b06ec6d22518a8` / `40777038152` | OFF / `18376ef338b945ed5240dfa8a4185d43ae37322c` / `40822547169` |
| matching-certificate | OFF / `1b79181049233acf46875e594eec0bf60dfce34c` / `40598708912` | OFF / `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c` / `40823044067` |

## Existing open mathematical PRs (do not count as new theory work)

Discopt 20 OPEN mathematical PRs: #1 integer-energy, #2 grid-counts, #3 diagonal-attainment, #4 integer-quadratic, #6 boolean-exact, #7 potts-elimination, #8 finite-fibers, #10 cardinality-core, #11 constrained-counts, #12 finite-log-images, #14 assignment-flow, #15 finite-energy-cover, #16 resource-band, #18 binary-count-forest, #19 matching-certificate, #20 integer-aggregate-row, #21 count-frontier, #22 reflection-rescue, #23 concave-cardinality, #24 binary-aliases. URL prefix `https://github.com/sergey-gusev94/discopt-dev/pull/`.

SCIP 20 OPEN mathematical PRs: #1 grid-counts, #2 boolean-lowreach, #3 integer-quadratic, #4 potts-elimination, #5 finite-fibers, #6 binary-aliases, #7 diagonal-attainment, #8 integer-energy, #9 cardinality-core, #10 constrained-counts, #11 finite-log-images, #12 finite-energy-cover, #13 assignment-flow, #16 resource-band, #17 binary-count-forest, #18 count-frontier, #19 matching-certificate, #20 integer-aggregate-row, #21 reflection-rescue, #22 concave-cardinality. URL prefix `https://github.com/sergey-gusev94/scip-dev/pull/`.

SCIP additionally has ten OPEN correctness PRs: #14 integer-log-secant, #15 log-domain-dualfix, #23 variable-power NL assertion, #24 power-domain locks, #25 entropy-domain locks, #26 power-simplification domains, #27 original zero-expression domains, #28 quotient enclosures/poles, #29 LP infeasibility/objective-cutoff certificates, #30 exact symmetry numeric labels. These support the reviewed correctness foundation; they are not ten new speed-theory developments. See report baseline chapter and baseline-correctness appendix for current foundation, qualifications and limits. The old source and baseline correction history should not be confused with missing implementations.

## Measured evidence most relevant to prioritization

`report/chapters/final.tex`, Current isolated recommendations, gives full and affected SGM, clear/borderline gains/losses. Examples:

- SCIP Boolean quotient DP: 15 clear new finishes, 0 clear losses; full SGM ratio 0.953302 and affected 0.241883.
- Discopt Boolean elimination: 11 clear new finishes, 0 losses; full ratio 0.975326 and affected 0.687324.
- Discopt ordered-grid counts: 5 clear new finishes, full 0.989447, affected 0.035397; SCIP 4 clear new finishes, full 0.988233, affected 0.002187.
- Reflection rescue: 5 clear new finishes per solver in separate comparisons; full ratios 0.990667 Discopt and 0.987754 SCIP.
- Discopt aliases OFF: 1 clear gain / 1 clear loss and 2 borderline losses; full 1.025102; unexplained tspn08 loss and parabol_p watchdog risk remain.
- SCIP aliases ON by bounded judgment: 3 clear gains / 2 borderline losses, full 1.004067; baseline controls reproduce cutoff proof losses but do not identify a unique cause; quality deficits/costs remain.
- SCIP integer quadratic ON by explicit override of strict numerical OFF: full 1.0101338957715873 exceeds unchanged 1.01 guard; affected 0.058222; 2 borderline losses and adverse full-set observations retained.
- Many broader exact topics are OFF due to zero official admission/gain or setup cost. Valid theorem, prototype speed, fewer nodes, and constructed fixture activation do not by themselves establish full-solver speed. Source census and a bounded cost policy should precede more native ports.

No selected port, old-baseline rerun, or feature measurement remains under current selected campaign. Temporal controls complete: Discopt slots 40644002760/40771856920; SCIP 40817702688/40876751066. These are descriptive observations, not timing distributions or refreshed noise references.

## Archives, omissions, and integration

- Engineering archive: three topics/implementations, native HiGHS node LP (#5), unused LP preparation (#13), separable refusal (#17), Discopt only. Their PRs CLOSED as not planned, unmerged, and measured ON/OFF/OFF preserved. Their data are excluded from the main 40 and should not return to the mathematical backlog.
- Heuristic archive: functional-repair (Discopt #9), CLOSED/unmerged; incumbent-only result excluded from mathematical speed scope. Main mathematical certificates may still reconstruct an attaining primal; callback names do not determine scope.
- C11 common independently attainable resource lattice: explicit distinct finite theorem, unimplemented and unqualified, no original-source/native-speed case. See `report/data/campaign-scope/lattice-remaining-audit.md` and source `minlp-notes/solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/extended-concentration-theory.md:119–125`, related ordered-capacity-theory.md:5–19. Could be a conditional backlog qualification task; do not claim covered by grid/energy/diagonal methods or ready native speed PR.
- No integrated configuration has been built or measured. The 13 ON source branches would need conflict resolution, common capture/ownership decisions, per-method regression checks, refusal/default tests, and then combined-feature performance validation. This is integration work, separate from new theory count, and remains subject to later user authorization under existing no-merge instruction. A merge is not authorized by the current report/backlog request.
- Existing source-specific feature qualification, two-review gate and protocol runs cannot transfer automatically to integrated source. No combined speedup can be estimated by multiplying SGM ratios or summing gains.

## Existing architectural hooks and duplicate-implementation traps

Read baseline source at SHAs above; file presence and documented APIs are confirmed, not global correctness or benchmark effectiveness.

### Discopt

- `python/discopt/_relax/obbt.py` already owns OBBT. `_ns_safe_lp_lower_bound` (~60) safely reevaluates a residual dual on a box, `_PersistentProbeLP` (~279) reuses a CSC matrix and warm simplex basis; `run_obbt` (~811), `run_obbt_on_relaxation` (~1071) already provide budgets and `top_k` width×reduced-cost ranking (~1236). New Oct26 economic/protected-box/endpoint screening must be an incremental contract; generic OBBT, residual-dual evaluation, top-k and warm probes are not missing features.
- `crates/discopt-core/src/bnb/obbt_sweep.rs` already runs in-kernel min/max coordinate sweeps with warm basis threading; `crates/discopt-core/src/presolve/obbt.rs` already extracts linear rows and has filters. Native loop elimination is engineering, not new theory.
- `python/discopt/_relax/uniform_relax.py`, `operator_relaxations.py`, `multilinear_separation.py` already build relaxations and separate vertex multilinear envelopes. `psd_cuts.py` has moment-matrix/clique cut separation; `rlt_cuts.py` has constraint/bound and quadratic RLT rows; `soc_cuts.py` has SOC gradient cuts. Candidate joint hull must prove a stronger jointly valid relation under additional assumptions, with new native activation evidence.
- `python/discopt/_relax/perspective.py` and uniform_relax already provide on/off convex-square perspectives and optional disaggregation, as do GDP hull consumers. Shared-service or reciprocal joint hulls are not automatically these existing perspectives, but generic perspective implementation is not new.
- `python/discopt/decomposition/` already has structure.py/detect_decomposition, executable Benders `benders/solver.py:164`, GBD `benders/gbd.py:246`, Lagrangian `lagrangian/solver.py:74`, node_bounder, advisor, graph/IR/coordinator infrastructure. `docs/design/decomposition-advisor.md` documents Phases 1–7 implemented. `crates/discopt-core/src/decomp/mod.rs` exports connected components, SCC, articulation/bridges via CSR graph. New Oct26 projection/finite-mode/response theorems need their own supported consumer, not a generic new decomposition framework.

### SCIP

- `src/scip/prop_obbt.c` already owns optimization-based bound tightening, trivial/aggressive filtering options, LP iteration budgets, bilinear inequality discovery, and root-derived generalized variable bounds. `createGenVBound` region ~523–724 uses dual reduced costs and cutoff coefficients; `src/scip/prop_genvbounds.c` owns event-driven bound propagation and cutoff contributions. Therefore plain persistent dual/cutoff bounds or bound filtering are not automatically new contributions. Root/local scope must be preserved; code explicitly restricts global genvbounds to root.
- `src/scip/nlhdlr_bilinear.c` already constructs bilinear relaxations using extra linear inequalities; nlhdlr_quadratic.c already has quadratic propagation and optional intersection cuts. `src/scip/sepa_rlt.c` already implements RLT with McCormick substitutions, equality and hidden-product choices (not every possible extension); nlhdlr_perspective.c and nlhdlr_soc.c already own related nonlinear handling. `sepa_interminor.c` etc. provide further lifted structure. New Oct26 hulls must be checked against actual existing closure, not just textbook McCormick.
- `src/scip/relax_benders.c`, benders_default.c, decomp.c, and public plugin APIs already support user-supplied decomposition and Benders master/subproblems. Relaxator is opt-in using decomposition/applybenders, requires supplied structure; automatic new finite-projection or moment-safe-recovery theorem is a distinct consumer implementation.
- Existing baseline contains numerical/domain correctness fixes and needs to remain the basis for native development; main a767 is a historical reference, not current audited AB5 baseline.

## Suggested workflow/effort interpretation (judgment, not measurement)

Separate three quantities: already completed measured implementations (40), new deduplicated mathematical mechanisms (from other audit agents), and solver-specific PRs needed to implement those mechanisms. Each method may need one PR per solver; shared mathematics does not reduce port count, while a new lemma/counterexample/file does not add a PR. Count admission/source census tasks separately from conditional native feature PRs.

A practical first tranche should prioritize a small number of methods with official source admission and bound/search leverage; first do a no-server source census plus one sound kernel/admission fixture, then native consumer and whole-solver comparison. Do not implement every research direction simply because it is accepted mathematics. Integration of current ON recommendations is a separate potential delivery tranche; no effort total for it is counted into theory PR totals here.
