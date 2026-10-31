This optional native presolver solves recognized integer energy fibers and small-rank binary network models before generic search. It fixes one globally optimal representative only after optimizing a complete finite cover and checking its feasible attainer against the full recognized original and current model. The switch remains disabled by default.

- Corrected source baseline: `820448400fca8c211672399974035ce8f2b3eeac`.
- PR base branch: `baseline/corrected-20261028` at that exact baseline.
- Feature branch: `feat/finite-energy-cover`.
- Qualified candidate: `2b819e738b4b34bb1ee6701e5a194b894deb9842`.
- Candidate option: `presolving/finiteenergycover/enabled=TRUE`.
- Corrected-baseline performance and recommendation: **PENDING**. The source rebase and local qualification establish no new timing result. Keep this PR open and unmerged, with the default off.

The integer cover is either a unique minimum of a positive separable quadratic, or the center and signed unit four-cycles of a simple bipartite balance graph under the strict energy threshold `B < min(E6,4*E4)`. A separate signed weighted binary cover enumerates at most eight non-tree chords, including odd graphs, parallel edges and disconnected objective interactions. The separable four-cycle objective uses exact energy-sorted prefix minima; a general quadratic objective uses complete sparse four-coordinate increments. A sole free continuous objective carrier is eliminated at its pressure-compatible finite endpoint, supporting NL epigraphs, hypographs, either objective sense and an independent objective remainder.

After the original-resource singleton, C4 and binary routes decline, a bounded fallback tries at most the first 32 unordered pairs of original oriented positive-diagonal resources. Each exact midpoint `(q_i+q_j)/2 <= 0` is a necessary row. It feeds the existing singleton and C4 proofs lazily with the same complete original-row checks, publication guards, operation cap and deadline. Derived rows do not form another pair. Constructed examples with twelve integers in `[-2,2]` and source rows `sum(x_i^2) +/- 2*sum(x_i) <= B`, for `B=0` or `3/4`, demonstrate a midpoint singleton that neither row establishes alone. These are local early-entry examples, not server timing evidence.

Recognition captures exact scalar degree-two source polynomials and requires exact original/current row equivalence and objective-order equivalence. Unsupported syntax, decomposition or pricing, aggregates and untracked variables, native hidden variable relations, foreign event handlers, implied-integral free carriers, local/global domain differences and exhausted work cause refusal. Fractions, intermediate polynomials and covers are bounded. An empty or partial cover does not publish an optimum or infeasibility proof. Coordinate and objective values must round-trip exactly to finite binary64 before native validation and strong-dual fixing. The singleton specialization minimizes over the whole integer line, so useful box-clamped fibers can decline.

Publication requires both `SCIPcheckSolOrig` and the current-model `SCIPcheckSol` before incumbent submission or any fixing. Original and current expression evaluation remain separate from the exact polynomial proof. The earlier, unmeasured `a86d6f2c` source admitted a canceled-expression point whose original native evaluation was invalid; its successor refused it. Enabled and disabled ordinary continuations both had the correct mathematical optimum/status. This was a numerical witness-scope correction, with no demonstrated wrong optimum/status and no benchmark of the held source.

## Corrected-source qualification

Two final independent whole-source/mathematical review bindings approve exact candidate `2b819e73`, including GPT gpt-6.1-sol. They compose the original complete cover proof with the corrected core and the test-only fixture amendments; the production feature patch is unchanged.

- Debug and Release each pass **25 native C groups** at exact final head `2b819e738b4b34bb1ee6701e5a194b894deb9842`: 24 updated committed groups and one additional actual-cancellation domain-marker group. The GPT reviewer independently reran five amended/marker groups per mode.
- The **16 unchanged kernel groups**, the native activation checks and repeated OFF observations actually execute predecessor `f75b86e117de10433dd318dece4805b581e2d963` in both modes. Its complete production `src` tree is identical to final `2b819e73`; the receipts preserve that execution identity rather than claiming these runs occurred at the final test-only head.
- Eleven targets activate per mode with exact expected primal/dual values: `-529`, `-1049`, `9`, `-11`, `-3`, `-4`, and five zeros. They cover energy grids, a maximizing hypograph, mixed objectives, signed/parallel binary networks, positive-slack singleton and two-row midpoint cases, including `ball_mk2_10` and `ball_mk2_30`.
- Five OFF instances are each run twice with the corrected core and twice with the feature disabled: **20 native observations per mode**. All four-run groups match status, objective, bound, nodes, all nine LP rows and their integer columns, and first/final root LP iteration summaries; the author also checks conditional Safe Bounding integer rows. LP/solver threading is one and the time limit is nonbinding. These are correctness and inactivity checks, with no local speed claim.
- The domain-marker test first establishes that actual `log-log` cancellation retains `PROD(coef0,LOG)` and checks invalid/valid post-simplification points. A supported native model then calls the feature without fixings. This certifies the observed safe outcome; it is not a traced parser branch or an unsimplified-expression runtime oracle.

The test-only amendments repair fixture stage, infinity and lock construction. Original failed fixtures remain preserved. Build receipts bind actual corrected-core, feature, test, dependency and binary inputs. Final author qualification is `feature-requalification-156/B/ready/finite-energy-cover-2b819e73.json`; final reviews are `feature-review-sol/finite-energy-cover/receipt.json` and `review-independent/feature-rebase/finite-energy-cover/receipt.json`, all bound by the final 20-feature release index.

The declared affected list retains **two names**, `ball_mk2_10` and `ball_mk2_30`. The historical pre-timing source census accounted for all 1,609 pinned inputs: 860 exceeded dimension caps, 744 declined source/theorem/deterministic limits, three unsupported-tanh reader errors occurred before recognition, and these two were admitted. The three reader failures were independently reproduced with the old reader. That census describes the earlier source and is not a new corrected-core runtime census or held-out validation. The declared list is retained before the corrected-epoch benchmark; it is not proof that other transformed or copied instances have no cost.

Qualification retains the documented clock-assertion history; its cause is unclassified. It also retains the corrected-core reviews’ limits for custom plugins. The public checked-status/lock-lifecycle API defects remain unfixed: the bounded investigation found no current campaign trigger or Release wrong answer, but did not prove those paths unreachable in every solve.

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
