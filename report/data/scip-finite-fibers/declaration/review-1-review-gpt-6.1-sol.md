# Independent review by GPT gpt-6.1-sol

Reviewed commit: `7b85e870a714c2a0243f7cb63b8a83368339598a`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Worktree: `/home/sgusev/worktrees/minlp-scip-finite-fibers`.
Protocol: `/home/sgusev/repo/minlp-bench/PROTOCOL.md`, section 3.4.

Verdict: **approved for the protocol decision run**. No correctness or implementation blockers remain. This review makes no speed claim or merge decision. The coordinator must finalize the complete structural affected-instance declaration before starting the decision run, as recorded in the handoff.

## Scope

I independently read the complete native presolver, all committed tests, plugin/build registration, `REPORT.md`, `handoff.json`, activation records and off-check records. I reviewed the final cancellation and decoder-scope delta against `22ee1e82994c0a89f4b7642868ce618e1de450f8`, and verified that the worktree was clean at the exact reviewed SHA. I made no solver code changes.

The implementation captures the full supported original problem, optimizes in exact rational arithmetic, verifies ownership and current feasibility, and applies only original integer fixings that retain an attaining optimum. It does not publish the internal exact optimum as a floating-point bound. Nonrepresentable continuous rational lifts remain with SCIP's constraint handlers.

## Mathematical assessment

The source grammar is deliberately narrow. Exact interpretation of stored binary64 coefficients is coherent. Every expression child is parsed before simplification. Unsupported operators refuse, including hidden unsupported children under zero coefficients or powers. Negative powers require a monomial nonzero across its original source box; this conservative condition preserves all admitted denominator domains after normalization. Degree, depth, node, sparse-term, rational-bit and operation limits prevent unbounded symbolic growth.

Private binary and signed integer-alias decoding gives exact finite image intervals. Child-use checks retain real coupling rows. Image bounds intersect the original target bounds and any image restriction already present. Original decoding equalities and all original bounds are checked after reconstruction. Affine offsets and weights are checked under the rational budget, and derived image endpoints are restricted before conversion to finite integer loop bounds.

The carrier reduction chooses the correct finite endpoint of a free isolated epigraph/hypograph variable after objective-sense normalization. Every original feasible point has objective at least that endpoint, and the reconstructed endpoint is checked in its original row.

Product-image optimization covers all distinct images of both support halves. After fixing one half-image, the objective is quadratic in the other: a positive quadratic coefficient gives the two neighbors of the exact vertex, while a nonpositive coefficient gives endpoints. This holds for signed images and both original objective senses. Keeping one preimage per image is valid because all remaining rows are private decodings or the isolated carrier; final exact source feasibility is still required.

The conditional quadratic-coordinate route enumerates every assignment of the other coordinates and tests the exact discrete vertex neighbors or endpoints. It admits no unrelated remaining constraints. The generic route retains explicit integer domain sets, including holes, and uses conservative termwise exact row intervals for contraction and pruning. Every surviving core assignment is then checked with its uniquely forced rational affine lift. A contradictory constant equality rejects that assignment; an unresolved continuous degree of freedom declines the entire proof. Complete exhaustion can therefore establish either the optimum or source infeasibility.

The live guard is central to publication. It requires direct variable ownership, current domains contained in original domains, preserved required integrality, an objective equal up to a positive factor and a constant, and the presence and exact identity of every mapped original row. Added live rows are checked at the attaining witness. Therefore the live feasible set is a restriction of the source set, and an exact source minimizer that is live-feasible remains a live minimizer. Original infeasibility likewise remains valid for the restricted live problem. Aggregation or unsupported transformations safely refuse.

## Resource and dispatch assessment

The default is off. The disabled callback reads its parameter and returns. Enabled work respects strong dual reduction permission and refuses exact mode, sub-SCIPs, active pricing and Benders decomposition. These checks prevent applying an optimum-preserving source reduction in incompatible solver settings.

During review I requested cooperative stop handling in addition to the existing work/bit caps. The final SHA checks `SCIPisStopped` periodically, latches cancellation in the shared budget across all search fallbacks, and checks it again after the live guard before any fixing or infeasibility publication. Interrupted searches publish no partial result. There is no claimed fixed two-second wall budget for this native feature.

Boost.Multiprecision headers are an explicit new build requirement. The CMake and Makefile source registrations are consistent; default-off behavior still requires compiling this dependency. This is documented and is a maintenance consideration for the eventual decision.

## Independent execution

Using the author's release build at `/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers`:

- All **26 committed Criterion tests passed**, including the test with **100 original-grid constrained min/max comparisons**. Independent output is saved in `reviewer_tests.log`.
- I wrote and compiled `reviewer_adversarial.c` against the public SCIP API and this library. It checks **120 signed product-image quadratic models**, alternating minimization and maximization, against exhaustive original integer grids. It additionally checks **two private copies of one target with unequal source domains** and a **reflected affine integer alias with an offset**. All **122 models matched their original optima**, and the feature performed **243 integer fixings**, confirming activation. Output is saved in `reviewer_adversarial.log`.
- `git diff --check` passed.

The independent harness was compiled with the reviewed worktree's source headers, the configured build headers, and `-L.../scip-finite-fibers/lib -lscip` with an explicit runtime path to that same library. Both the Criterion suite and independent harness were rerun after the final SHA was supplied.

The supplied protocol off-check records cover five instances, each solved twice per build under single-threaded settings, a node limit, and a nonbinding time limit. They show identical status, objective, bound, nodes and displayed LP iteration categories within and between builds. Target records distinguish successful proof activation from `nvs12`'s safe refusal. Local observations support correctness and activation only.

Approval applies only to `7b85e870a714c2a0243f7cb63b8a83368339598a`; later implementation changes require review of their delta.


## Final authority re-review: `38415a7223a3dca7b3a1f7c35cd6102d003f984b`

Verdict: **approved for the protocol decision run**, with no remaining blockers found. This receipt supersedes the earlier approval of `576e671e27e09e7dd8e52218a2209411a3ca9ca7`. A second reviewer identified authority gaps that my earlier review did not cover adequately: native restrictions outside explicit rows, disabled source constraints, and strengthened integrality of rational continuous lifts.

I read the complete replacement delta against that earlier SHA and rechecked its use in both feasible-optimum and infeasibility publication. The final guard conservatively refuses native cliques, implications, variable lower/upper bounds, and original/global domain holes. It requires exact declared and implied variable types, refuses an originally continuous source marked implicitly integral, and checks integrality of the attaining live witness. Mapped source rows must be active, enabled, enforced, checked and nondeleted. Their sides and freshly parsed polynomials must still match the original source, so generic public expression mutations are detected even when no high-level constraint replacement API is used. The rational bit test now implements the stated 2048-bit threshold exactly.

Independent execution on the final SHA:

- All **23 committed Criterion cases passed**, including the five new public API authority regressions and the existing 100 exhaustive constrained min/max comparisons. The new cases cover native cliques, source-row disabling, a continuous lift promoted to integer, a generic transformed sum-constant mutation, and an implicitly integral original continuous variable.
- All **122 independent original-grid and decoder models passed again**, with **243 feature fixings**.
- I added `reviewer_native_state.c` and independently checked **three more live restrictions**: a native variable lower bound, a native variable upper bound, and a binary-to-general-integer implication. Each test explicitly verifies that the finite-fibers presolver executed and performed zero fixings. These cases exercise the additional refusal guards beyond the committed clique case. Results are saved in `reviewer_native_state.log`.
- The worktree was clean, HEAD matched the exact final SHA, and `git diff --check` passed.

With these guards, the publication argument covers the represented live state: every admitted live feasible point remains inside the captured source problem, all relevant integrality and source rows are preserved, and no unrepresented native restrictions are accepted. The original attaining point must also satisfy current bounds and every additional explicit live row. The earlier review's mathematical image/fiber analysis and cooperative cancellation assessment remain applicable.


## Final row-budget re-review: `8028578fbe8846be90dbc3540c2910aa2bb699cd`

Verdict: **approved for the protocol decision run**, with no remaining blockers found. This supersedes the `38415a7223a3dca7b3a1f7c35cd6102d003f984b` receipt.

I verified the clean final SHA and inspected the entire delta: one `budget.step()` at entry to `captureRow`. This ensures that added live rows consume work and periodically check cancellation even when they contain no polynomial terms. It closes a resource-accounting gap without changing mathematical recognition, search or publication semantics.

On this exact final build I reran all **23 committed Criterion tests**, all **122 independent original-grid/decoder models** (243 feature fixings), and the **three independent native-state refusal probes**; all passed. `git diff --check` also passed. Earlier mathematical and authority assessments remain applicable.


## Final handler-scope re-review: `9aa052840cd0b700d2559167452f5b0325fe1b18`

Verdict: **approved for the protocol decision run**, with no remaining blockers found. This supersedes the `8028578fbe8846be90dbc3540c2910aa2bb699cd` receipt.

I inspected the complete delta and the relevant default handler implementations. A constraint handler with `NeedsCons == FALSE` can reject an original source minimizer without any entry in `SCIPgetConss`; the original-row proof therefore cannot authorize an optimum-preserving fixing in that general setting. The new live guard rejects unknown handlers of this kind, using a narrow list of standard handlers whose represented feasibility is already covered or whose relevant modes are excluded. Standard components has no solution-check callback; exactsol returns feasible outside exact mode, which the feature already refuses. Integrality and fixed-variable restrictions are checked elsewhere in the live guard. Active Benders decomposition already refuses. Active countsols mode is now explicitly rejected because its checker intentionally rejects counted points even while strong dual reductions can remain enabled. The handler scan also charges the shared budget.

The two new committed public API tests provide distinct evidence. The custom-handler test first demonstrates that `SCIPcheckSol` invokes the hidden checker and rejects the source optimum; it then asserts that finite-fibers executes and makes zero fixings. The counting-mode test verifies that strong dual reductions remain enabled while finite-fibers refuses its source fixing.

On this exact clean final SHA, all **25 committed Criterion tests**, all **122 independent original-grid/decoder models** (243 feature fixings), and the **three independent native-state refusal probes** passed. `git diff --check` passed. The previous image/fiber mathematics, source ownership checks and resource assessments remain applicable within this narrower handler scope.


## Final ownership-scope re-review: `7b85e870a714c2a0243f7cb63b8a83368339598a`

Verdict: **approved for the protocol decision run**, with no remaining blockers found. This supersedes the `9aa052840cd0b700d2559167452f5b0325fe1b18` receipt.

The cross-feature metadata audit prompted two conservative scope refinements. The live guard now explicitly refuses local domain holes in addition to original/global holes, avoiding reliance on an unaudited equality between local and global hole lists at root presolve. It also scans `SCIPgetFixedVars` under the shared budget and rejects every unmapped owner. SCIP documents that this list includes both fixed and aggregated variables; together with the existing active-variable ownership scan, the guard no longer omits added transformed variables after they leave the active array. Existing mapped original variables remain subject to direct-status, bounds, type and metadata checks.

I inspected the complete production and test delta and verified the clean exact final SHA. The new public API regression installs an earlier presolver that creates, adds and fixes an extra transformed variable, explicitly verifies its FIXED status, then asserts that finite-fibers executes with zero fixings.

All **26 committed Criterion cases**, all **122 independent original-grid/decoder models** (243 feature fixings), and the **three independent native-state refusal probes** passed again. `git diff --check` passed. These changes narrow admission and do not change the accepted image/fiber mathematics or search candidates. No automatic benchmark rerun or publication is implied by this review.

## Bounded inactive original-owner cross-check at `7b85e870a714c2a0243f7cb63b8a83368339598a`

The coordinator's bounded inactive-owner example was checked explicitly. `reviewer_inactive_owner.c` creates binary x,y, an original continuous z in [0,1], and z=x+y, then an earlier public-API presolver legally multiaggregates z=x+y and deletes the defining transformed row. The probe asserts that z has status `SCIP_VARSTATUS_MULTAGGR`, that the transformed owner actually appears in `SCIPgetFixedVars`, and that finite-fibers executes with zero fixings. All assertions pass; evidence is in `reviewer_inactive_owner.log`.

For this original owner, the direct original-to-transformed status check already refuses MULTAGGR before relying on active-variable substitution or a reduced cube. The fixed/aggregated-array membership assertion independently confirms coverage of that public getter beyond the simpler fixed-extra regression. This is an admission/refusal test.

An attempted full-solve continuation of this synthetic aggregation setup reported infeasibility both with finite-fibers enabled and disabled, although the mathematical original model has optimum -6. Finite-fibers made zero fixings. The matching continuation outputs are retained as `reviewer_inactive_owner_continuation_{on,off}.log`; they are an ordinary-solver limitation outside this feature's admitted path, not evidence for a final-objective assertion. This does not change the exact-SHA review approval or authorize a baseline change or benchmark rerun.
