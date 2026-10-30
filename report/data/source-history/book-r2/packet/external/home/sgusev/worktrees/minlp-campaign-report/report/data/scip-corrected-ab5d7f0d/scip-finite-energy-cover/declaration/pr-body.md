This optional native presolver solves recognized integer energy fibers and small-rank binary network models before generic search. It fixes one globally optimal representative only after optimizing a complete finite cover and checking its feasible attainer against the full recognized original and current model. The switch remains disabled by default.

- Corrected source baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`.
- PR base branch: `baseline/corrected-20261028` at that exact baseline.
- Published feature branch: `feat/finite-energy-cover`; local qualification branch: `epoch/ab5/finite-energy-cover`.
- Qualified candidate: `ac66093de8a602f8b10c4b92c9cb5a937a3c06a2`.
- Candidate option: `presolving/finiteenergycover/enabled=TRUE`.
- Corrected-baseline performance and recommendation: **PENDING**. The source rebase and local qualification establish no new timing result. Keep this PR open and unmerged, with the default off.

The integer cover is either a unique minimum of a positive separable quadratic, or the center and signed unit four-cycles of a simple bipartite balance graph under the strict energy threshold `B < min(E6,4*E4)`. A separate signed weighted binary cover enumerates at most eight non-tree chords, including odd graphs, parallel edges and disconnected objective interactions. The separable four-cycle objective uses exact energy-sorted prefix minima; a general quadratic objective uses complete sparse four-coordinate increments. A sole free continuous objective carrier is eliminated at its pressure-compatible finite endpoint, supporting NL epigraphs, hypographs, either objective sense and an independent objective remainder.

After the original-resource singleton, C4 and binary routes decline, a bounded fallback tries at most the first 32 unordered pairs of original oriented positive-diagonal resources. Each exact midpoint `(q_i+q_j)/2 <= 0` is a necessary row. It feeds the existing singleton and C4 proofs lazily with the same complete original-row checks, publication guards, operation cap and deadline. Derived rows do not form another pair. Constructed examples with twelve integers in `[-2,2]` and source rows `sum(x_i^2) +/- 2*sum(x_i) <= B`, for `B=0` or `3/4`, demonstrate a midpoint singleton that neither row establishes alone. These are local early-entry examples, not server timing evidence.

Recognition captures exact scalar degree-two source polynomials and requires exact original/current row equivalence and objective-order equivalence. Unsupported syntax, decomposition or pricing, aggregates and untracked variables, native hidden variable relations, foreign event handlers, implied-integral free carriers, local/global domain differences and exhausted work cause refusal. Fractions, intermediate polynomials and covers are bounded. An empty or partial cover does not publish an optimum or infeasibility proof. Coordinate and objective values must round-trip exactly to finite binary64 before native validation and strong-dual fixing. The singleton specialization minimizes over the whole integer line, so useful box-clamped fibers can decline.

Publication requires both `SCIPcheckSolOrig` and the current-model `SCIPcheckSol` before incumbent submission or any fixing. Original and current expression evaluation remain separate from the exact polynomial proof. The earlier, unmeasured `a86d6f2c` source admitted a canceled-expression point whose original native evaluation was invalid; its successor refused it. Enabled and disabled ordinary continuations both had the correct mathematical optimum/status. This was a numerical witness-scope correction, with no demonstrated wrong optimum/status and no benchmark of the held source.

## Current AB5 local qualification

Fresh author qualification and two independent exact-head composition/runtime reviews, including GPT `gpt-6.1-sol`, approve `ac66093de8a602f8b10c4b92c9cb5a937a3c06a2` on AB5. The complete feature patch, including the prior legal-fixture amendments, is byte-identical to the published 820 feature patch. This AB5 rebase changes neither feature production code nor tests. Original mathematical proofs carry by that exact identity; the local execution evidence below is fresh AB5 evidence.

- Debug and Release each pass **41 groups** at this exact final head: 25 Criterion C cases and 16 existing kernel groups.
- Eleven targets activate per mode with exact expected primal/dual values `-529`, `-1049`, `9`, `-11`, `-3`, `-4`, and five zeros. They cover energy grids, a maximizing hypograph, mixed objectives, signed/parallel binary networks, positive-slack singleton and two-row midpoint cases, including `ball_mk2_10` and `ball_mk2_30`.
- Five OFF instances each have two AB5-baseline and two disabled-candidate observations: **20 OFF observations per mode**. Each quartet matches status, objective, bound, nodes, all nine native LP table rows and their integer columns, first/final root LP iterations and conditional Safe Bounding integer rows. The 11 ON plus 20 OFF observations give 31 retained native records per mode, 62 across both modes. These are separate from the core diagnostic count below.
- Actual same-mode baseline/candidate binaries, current input bytes and invocation sidecars are bound in the receipts. LP/solver threading is one and limits are nonbinding. Reviewers found no original-best/original-problem feasibility warning in the retained main native logs. These checks do not measure server speed or certify every callback path.
- The focused actual-cancellation case retains partial-function domains before coefficient/exponent simplification. Invalid and valid post-simplification points and the feature's safe native behavior are recorded; this is not a traced parser branch or a pre-simplification-expression runtime oracle.

Earlier stage/infinity/lock fixture failures and their legal test-only amendments remain preserved. The older 820 package qualified predecessor/final-test identities separately; it was never server-measured. Its local tests are historical qualification evidence, not AB5 execution records. Current author qualification is `feature-requalification-ab5/B/ready/finite-energy-cover-ac66093d.json`; final reviews are `feature-review-sol-ab5/finite-energy-cover/receipt.json` and `review-independent/feature-rebase-ab5/finite-energy-cover/receipt.json`, bound by `rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json`.

The declared affected list retains **two names**, `ball_mk2_10` and `ball_mk2_30`. The historical pre-timing source census accounted for all 1,609 pinned inputs: 860 exceeded dimension caps, 744 declined source/theorem/deterministic limits, three unsupported-tanh reader errors occurred before recognition, and these two were admitted. The three reader failures were independently reproduced with the old reader. That census describes the earlier source and is not a new corrected-core runtime census or held-out validation. The declared list is retained before the corrected-epoch benchmark; it is not proof that other transformed or copied instances have no cost.

Qualification retains the documented historical clock-assertion evidence; its cause remains unclassified. The core reviews retain limits for unknown custom plugins and fixed-variable graph bookkeeping. Separate public checked-flag and lifecycle API defects remain unfixed: no current campaign trigger or Release wrong-answer proof was established, and the investigation does not prove those paths unreachable in every solve.

The separate AB5 core diagnostics retain three explicit inherited numerical LP ERROR outcomes and one normal time limit, with unresolved numerical causes. Their original stopped execution is not relabeled an overall 62-case PASS. Displayed historical node/LP agreement does not prove identical internal LP data. These bounded core and feature reviews establish neither global bug freedom nor a speed recommendation.

## Historical a767 measurements

All results in this section apply to old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and old candidate `ca411b9e6de604987a26d475722998e64a11ca29`. They do not decide the corrected-source candidate above. The historical recommendation was **OFF**, agreeing with its numerical default.

Used runs, in chronological order, were [baseline-only control 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) and [first feature run 40590313958](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40590313958). The feature run used full60, the enabled option above, the then-default 48 pinned workers, no base options and no `fresh_base`; stored baseline `40077599340` was reused unchanged. The control provided descriptive context, not a replacement comparison baseline or noise reference.

Both declared targets already finished near 0.03 seconds with objective/bound zero. Nodes fell from one to zero, while raw time changes were approximately `+0.000124` and `-0.000170` seconds. No meaningful timing benefit or clear new completion was demonstrated. Verified finishes fell `796→794` through two retained borderline proof losses; full/common-finished time ratios were `1.000163/1.000432`.

| Instance | Old baseline seconds / nodes | Old feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 119 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.07 / 253 |

Incumbents were unchanged and proof bounds remained valid. The unchanged-baseline control reproduced both loss classes, without establishing a unique runtime cause or zero marginal cost. Original 256-variable/128-row caps exclude direct Lee mathematical search; pre-cap setup and copied-instance work remained unknown. Three worse limited incumbents, including one disappearing report, and 97 weaker bounds were retained. All 3,218 raw records reconciled, including five inherited wrong and seven error/process semantics unchanged; no new anomaly or actual-wall slowdown above both 2x and five seconds was found.

The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) preserves this historical mathematics, qualification, gains, losses and quality tradeoffs. Corrected-baseline performance and recommendation remain **PENDING**; no combined-feature gain, default change, tag change or merge is performed by this PR update.

