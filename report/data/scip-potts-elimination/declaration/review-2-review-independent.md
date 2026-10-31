# Independent whole-feature review

Reviewed final native SCIP commit `f8c8cc074c73e9b658a073ad2ddd51303da1d866`, relative to frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Current verdict: **APPROVE** exact `f8c8cc074c73e9b658a073ad2ddd51303da1d866`. The final row-authority and transformed-only inactive-owner corrections below resolve the reopened findings. Historical approvals apply only to their stated revisions. This is an independent mathematical/code review, not a claim of measured speed improvement.

## Coverage

I read the full source diff, both elimination kernels, default registration/build integration, every added test, and the complete feature derivation. The signed Potts matrix gauge identity is algebraically correct, including the factor-of-two normalization for half-integral gauges. The parser retains only exact integer source coefficients and checks all original operators before zero simplification. Boolean squares and products of distinct members of one exactly-one group are simplified only under their valid domain contract.

Both elimination kernels preserve exact conditional minima over complete separator assignments. In the general kernel, the message and traceback use the same little-endian separator indexing. In the symmetry kernel, restricted-growth strings enumerate all boundary equality patterns; each eliminated label joins a used class or a fresh class when available. Every projected factor is canonically renamed in its own scope order. Reverse traceback maps stored classes to actual boundary labels and chooses an unused actual label exactly when the forward transition allowed a new class. Signed weights and disconnected components do not change these arguments. Min-fill affects only the order. Table, arithmetic, storage and work refusals publish no incomplete result.

The presolver derives its proof from the complete current active model, with all current variables covered by complete full-domain Boolean groups plus a unit objective carrier. It refuses pricing, Benders, reoptimization, unsupported additional rows, local/modifiable/unchecked or inactive rows, and nonlinear carrier use. Current carrier bounds are retained. Its bound is a minimization over a relaxation of every original feasible point, and the original recovered point is independently replayed. Native transformed and original feasibility checks precede point storage and the final carrier-bound mutation. Objective sense, carrier orientation, row sides and objective offsets are handled correctly; the tightened endpoint is a carrier bound, not a guessed original objective constant.

## Findings and resolution

1. The original default-plugin registration was accidentally inside `SCIP_WITH_PAPILO`, although this feature has no PaPILO dependency. The final code registers Potts outside that guard. A committed runtime test compiles the real default registry with PaPILO undefined and verifies that the MILP presolver is absent while Potts and its default-off parameter are present. The private CONOPT registration uses its existing dummy implementation in this registry-only test.

2. After a related feature review exposed disabled source rows, I found that Potts checked row capability flags without checking current enabled/active/deleted status. The final code requires all three live-state conditions. I also requested original-row feasibility validation because transformed point checks alone do not establish that a recovered point satisfies original constraints removed during native transformations. The final code adds `SCIPcheckSolOrig` after `SCIPcheckSol`. Committed public-API tests disable the transformed carrier row and delete a transformed copy of an original feasibility row; both withhold publication. A positive control still tightens the exact carrier floor.

The disabled-row test is a conservative static-authority boundary. SCIP documents disabling for rows that cannot be violated, so it is not evidence of a baseline correctness defect.

## Independent validation

- Compiled and ran `tests/src/presol/pottselimination.cpp` independently. Its fixtures, 720 exhaustive random categorical models, signed grid and refusal checks passed.
- Ran `python3 tests/regression/potts_elimination.py <candidate>/bin/scip --baseline /home/sgusev/build-scip/fix-244-245/release/build/bin/scip`: all 16 native optimum/refusal cases and disabled comparisons passed.
- On the final commit, independently ran `ctest --test-dir /home/sgusev/work/minlp-campaign/potts/scip/build -R 'presol-potts|potts_registration' --output-on-failure`: all four entries passed, including the real no-PaPILO registry and all fourteen committed native registration/owner Criterion cases.
- Inspected final clean worktree and exact commit identity.

No mathematical or code blocker remains within the declared bounded source contract. The complete benchmark decision must still investigate any wrong result, lost completion or material slowdown under the repository protocol.


## Final closed-owner audit

Approval refreshed to exact final commit `292437f621f8d376c3ea3c31dcab7ac22708aef5` after reviewing the complete native-metadata delta. The mathematical kernels are unchanged.

Complete `SCIPcheckSol` and `SCIPcheckSolOrig` checks cover unknown no-constraint handlers and active countsols, but do not independently check native clique, implication or variable-bound tables. I reproduced this distinction using two exactly-one groups and source objective `1+x0+x0*x2+x1*x3`. Its unique source minimizer has x1=x2=1 and value 1. A native clique x1+x2<=1 excludes that attainer, leaving metadata-restricted value 2. Both native checkers nevertheless accept the source point, and the old feature stores it and tightens the carrier to 1. I also reproduced non-clique carrier metadata z>=2*x1 and z<=3*x0, each with zero global cliques but nonempty VLB/VUB and implication metadata. Both checkers omit these facts too.

The final code refuses any global clique; any current-variable implication, VLB, VUB, global or local domain hole; original domain holes; and nontrivial original-to-live reconstruction or mismatched original/current counts. This defines a conservative explicit-row and interval-box proof scope. It retains the complete checker path for no-constraint handlers and countsols. These guards correctly protect point storage as well as bound publication.

Independent external probes use public SCIP APIs in `owner-audit-probe.c`. The old library was preserved separately. I linked a distinct `owner-audit-probe-final` to the final library and ran fourteen ON/OFF cases: six metadata variants and a plain valid control. Every metadata variant withholds feature bound publication, and the positive control still publishes. Results are preserved in `owner-audit-old-results.json` and `owner-audit-final-results.json`. The final library SHA256 is `3fa8b89a5494e3e96c8d0dbe6b03530b2f29cef8e824620c1dbdf7c517e19cff`.

The OFF solver can also return the relaxed point when native metadata is merely asserted without a corresponding primal checker. These are conservative proof-owner probes, not a demonstrated default-client baseline correctness regression. They establish why the feature must not treat the two complete point checkers as a replacement for metadata ownership.

I independently reran all four final targeted CTests; all pass, including fourteen Criterion registration/owner cases, the 720-model exact kernel suite and 16 native integration/refusal cases. No production code, committed tests, server state or shared report sources were edited by this reviewer. Final verdict: **APPROVE** at `292437f621f8d376c3ea3c31dcab7ac22708aef5`; no blocker remains within its now-closed source scope.


## Test-only final revision

Approval refreshed to exact final commit `bf2d0e60ea7359a41f65c76a253db5c7c948cdeb`. I independently confirmed a clean worktree and an empty `git diff 292437f621f8d376c3ea3c31dcab7ac22708aef5 bf2d0e60ea7359a41f65c76a253db5c7c948cdeb -- src`. The only changed file is `tests/src/presol/potts_registration.c`; there is no production or mathematical delta.

I read the complete test change. Its earlier test presolver uses public APIs to multiaggregate an original continuous variable bounded in [0,1] to x1+x2, then deletes the now-redundant explicit equality. Assertions establish the retained inactive upper bound, actual MULTAGGR status, six original versus five active variables, and no clique, implication, VLB or VUB metadata on the active cube. This covers a retained proof owner outside both current explicit rows and active-variable metadata. The existing original/current variable-count guard conservatively declines it. The regression checks that the carrier stays at its initial lower bound -100 and that the Potts presolver changes no bounds and stores no solutions.

I independently reran `ctest --test-dir /home/sgusev/work/minlp-campaign/potts/scip/build -R 'presol-potts|potts_registration' --output-on-failure` at this exact revision: all four entries passed, including all fifteen committed registration/owner Criterion cases. The previous independent kernel, integration and owner-probe findings remain applicable because production sources are identical. This is admission/refusal coverage; no new solver speed or full-solve correctness claim is inferred from the earlier-presolver fixture.

Final verdict: **APPROVE** at `bf2d0e60ea7359a41f65c76a253db5c7c948cdeb`. No production sources, committed tests, server state or shared report sources were edited by this reviewer.


## Reopened authority review

The prior `bf2d0e60...` approval is held. The required-model reviewer reproduced a checked but unenforced objective row: OFF solves to -100 while ON publishes source value1. The `bbfc49645d1b15d18f0727da0ec040c57bab4ea6` delta adds mandatory original checked/enforced and live enforced ownership guards. I read the complete delta and independently reran all four targeted CTests, including its nineteen Criterion cases; these pass. Approval remains held because of the separate finding below.

At unchanged `bbfc49645d1b15d18f0727da0ec040c57bab4ea6`, I independently reproduced a transformed-only inactive-owner gap. A higher-priority presolver uses public APIs to create continuous y in [0,1], add y=x1+x2, multiaggregate y, and delete that explicit link. Assertions establish actual MULTAGGR status, retained upper bound1, five original and five active variables, three active rows, no clique/implication/VLB/VUB metadata, and y's membership in `SCIPgetFixedVars`. The original/current count and original direct-map checks therefore pass while missing a retained feasibility owner.

For source objective `1+x0+x0*x2+x1*x3` on x0+x1=x2+x3=1, the unique source minimum1 has x1=x2=1. Retained y<=1 excludes that point, and exact enumeration of the remaining label pairs gives minimum2. ON nevertheless installs carrier floor1 and stores the original source point; OFF installs no feature bound or solution in this presolve-only probe. This demonstrates incomplete point ownership. It does not claim a default-client full-solve regression. The stored original solution's query for the extra transformed owner returns0; the exclusion argument uses the stored original bits x1+x2=2, not that absent transformed coordinate.

Evidence: independent `review-transformed-owner.c`, frozen old library in `review-bbfc-owner-lib/`, frozen executable `review-transformed-owner-bbfc-frozen`, and `review-transformed-owner-bbfc.json`. The author is adding a conservative refusal for a nonempty fixed/aggregated-variable inventory and a committed regression. A new exact-SHA review is required after that fix.


## Final row and inactive-owner correction

Final verdict: **APPROVE** exact clean commit `f8c8cc074c73e9b658a073ad2ddd51303da1d866`. This supersedes the held prior approval and resolves both findings above. The elimination kernels and exact mathematical derivation are unchanged.

I read the complete final production/test/documentation deltas. Original source rows now require checked and enforced status. Current source rows additionally require enforced status alongside their existing checked, active, enabled, global, nonmodifiable and undeleted conditions. This prevents using a syntax-only relation as an enforced carrier floor, even when the recovered source point passes native point checks. Four committed fixtures independently remove checked or enforced from one owner while preserving both flags on the other and preserving current active/enabled status.

The final preflight also refuses any nonempty `SCIPgetNFixedVars` inventory. Together with the original/current count equality and direct active original mapping checks, this conservatively excludes retained fixed or aggregated owners that are absent from the active proof cube, including extra transformed-only variables. It is intentionally stricter than parsing or reconstructing these owners. The new committed fixture creates a transformed-only continuous owner with bound [0,.25], multiaggregates it to (x1+x2)/4, and asserts actual MULTAGGR status, original/current counts5, fixed inventory1, and empty clique/implication/VLB/VUB metadata. Publication is withheld.

Independent final checks:

- `ctest --test-dir /home/sgusev/work/minlp-campaign/potts/scip/build -R 'presol-potts|potts_registration' --output-on-failure`: all four entries pass, including twenty Criterion registration/authority cases, the exact kernel suite and sixteen native integration/refusal cases.
- Recompiled the independently authored `review-transformed-owner.c` against the final library. Its two ON/OFF cases retain original/current counts5, actual bounded MULTAGGR owner in the fixed inventory, and empty active metadata. Both withhold feature bound changes and source point storage. The separately frozen old bbfc executable still records the old failure.
- Recompiled and ran the required-model reviewer's full-solve row-flag reproducer on eight ON/OFF cases. Both previously problematic checked/unenforced runs now return primal/dual -100 with zero feature bound changes. The ordinary fully checked/enforced positive control still publishes1.
- Recompiled and ran my independent active-metadata probe on fourteen ON/OFF cases. Clique, implication and non-clique VLB/VUB variants all withhold feature bound changes; the plain positive control still publishes.
- Exact clean HEAD and `git diff --check baseline..f8c8cc0` pass.

All twenty-four independent final public-API owner/row-flag/metadata cases pass. Their command arguments and outputs are recorded in `review-independent-final-owner-results.json`. Final library SHA256: `5f5bf3329671569f0a1a741b21c7fd6c062bbd2241070b383826c41b5a461952`. Earlier whole-feature source, mathematics, kernel, source-domain, integration and resource review remains applicable within this narrower accepted source contract. No remaining mathematical or code blocker was found. No production source, committed test, server state or shared report source was edited by this reviewer; no publication/run/merge authorization is implied.
