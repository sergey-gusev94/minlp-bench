# Discopt count frontier: independent saved-data investigation

Run `40616068911` measures exact candidate `10e73b336cc44b802d879c5f1f8251b974dcb3fc` against frozen Discopt `8740242d1688072bd9b444cc106a5b2370ccad86`, with `DISCOPT_COUNT_FRONTIER=1`. This audit uses saved records and existing qualification artifacts only. It performs no solver run, test, feature-source review, parser/probe experiment, source change or remote action. Root's immutable predecision metrics are `decision-root-metrics-prejudgment.json`, SHA-256 `4479fcf2aae0bb485eca485fd3b8bcd2fa372db698502b9469b14f063386036e`. Root owns the final performance judgment; this investigation gives no default recommendation.

Both arms finish the same 609 instances, comprising 608 solved and one unverified, and both limit on the same 1,000. There is no gained or lost instance, new wrong/error result or slowdown exceeding both twice base actual wall time and five additional seconds. The entire ten-name cohort remains: nine solved and one limited, with identical objectives, bounds and node counts. Paired-limit quality changes in both directions and is retained in full.

## Actual comparison base and historical noise are different records

The latest user scheduling policy changed this execution to 24 workers with automatic CPU placement. The original preparation and ten-name declaration were not overwritten; the additional execution-profile record anticipated this change. Their hashes remain `6f81b7ff667b44eec663e38d369cecdeb20a7cabd552c63396a321c684f47a94` and `44af023a04b7deaca3bb4ff88f44e3f77bdfaef5bba1103c55a61a3201fee487` respectively.

The actual run has full/60 seconds/16,000 MB, 24 workers, `cpus:null`, empty base options, exact candidate option and harness `255831890a6a446257916e8f9e2df039976a9456`. Every raw CPU field is null, consistent with no individual CPU pinning. Both builds are recorded, including the frozen base build. Crucially, `base_reused_from` is null: the comparison base is the base arm measured in this same 24-worker run. It is not the older `40441271447` CSV.

The saved dispatch registry records 24 workers, blank CPU input and no `base_opts` or `fresh_base` request. At the exact harness commit, `bench.py` lines 309–320 put workers, CPU placement, results recipe, solver/source, options, time, memory, instance set and host in the baseline cache key. A null reused source selects both base and candidate execution; lines 345–378 queue both arms, in randomized interleaved order, on 24 unpinned worker threads. The artifact contains all 1,609 raw base records as well as all 1,609 candidate records, and each arm independently agrees with its own CSV fields. This reconciles the recorded normal automatic base measurement with the changed execution profile; it is not an explicitly requested fresh-base run, a baseline-tag move or a new self-comparison.

Historical `40441271447` uses 48 workers, CPU list 0–47 and recipe `c83b22f43a69`. This run uses 24/null and recipe `ef1da1dff85c`. The old execution is therefore ineligible as this run's matching cache entry. It remains a historical frozen-baseline/noise reference only. It is **not an execution-matched noise estimate** for the 24-worker profile, and it must not replace this run's actual base, supply feature gain counts or be subtracted as a new noise calibration. No cache inspection, mutation, extra self-comparison or noise refresh was performed by this reviewer.

The root helper's comparison with the historical CSV is explicitly labeled as a cross-profile comparison. Differences there are differences between measurements, not evidence that this run corrupted or substituted its base cache. This audit reconciles each current raw base record with its current CSV value; it does not demand identity with the older 48-worker CSV.

## All raw classifications and processes

`decision-raw-audit.py` reads all 3,218 records and pinned MINLPLib references without importing a solver, harness or report calculator. It reconstructs status/reference classification using absolute tolerance `1e-6` and relative tolerance `1e-4`, with objective-sense normalization. `decision-context-audit.py` independently checks the actual profile, existing dispatch record, exact harness cache semantics, all ten prospective names and every saved quality summary field.

Exactly 1,609 unique names have one record per arm. Every class, status, objective, bound, node and numerically rounded wall value agrees with the CSV. There are no malformed numeric fields, unexpected process outcomes, wrong or error records. The unchanged unverified case is `ball_mk4_15`: both arms report infeasible, but its pinned reference supplies neither a feasible value nor proof of infeasibility. It remains unverified rather than being credited as a newly verified result.

Each arm has 1,605 return-code-zero processes and four code-minus-nine hard kills. Killed names agree: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`. All are limited. The acopf kill retains a parsed time-limit record; the other three have no parsed terminal status, which is correctly classified using the kill flag. The eight killed raw records have actual walls of roughly 120–126 seconds and were included without a 60-second cap in the slowdown check. Normal records report version `0.9.1.dev0` and `DISCOPT_MILP_CONCURRENT_CROSS=0`.

The same tiny strict primal/dual inversions occur in both arms on `st_testgr1`, `squfl020-150` and `st_miqp5`. Their sizes are about `5.33e-15`, `5.78e-9` and `5.90e-7`, all within the published tolerance. No new reference crossing or correctness-gate failure is present. The artifact does not retain returned point vectors, so this is a classification/scalar audit rather than a new feasibility proof for each point.

Every one of the 1,609 raw pairs was checked, across **all result classes**, for `candidate_wall > 2 * base_wall` and `candidate_wall - base_wall > 5`. No pair meets both criteria. This check used actual uncapped process wall time and included limited, unverified and killed processes. It was not restricted to common solved cases or computed from CSV rounding. No completion loss needs a separate explanation because no class flips occur.

## Entire prospective cohort

All ten names match the published declaration byte for byte, SHA-256 `e753c03222d878dff9abc9ad80d0fcf88d417e93196c258694a6e9146c6bcb99`. Reconstructing its stated metadata conditions over all 1,609 reference names yields the same set. No refusal or slow case has been removed.

| Instance | Base actual wall | Candidate actual wall | Shared node count | Shared class |
| --- | ---: | ---: | ---: | --- |
| `cardqp_iqp` | 39.66730 s | 39.67004 s | 2,148 | limited |
| `nvs01` | 2.31665 s | 2.26657 s | 5 | solved |
| `nvs03` | 0.66483 s | 0.71484 s | 3 | solved |
| `nvs07` | 0.66496 s | 0.61466 s | 3 | solved |
| `nvs15` | 0.66491 s | 0.66475 s | 6 | solved |
| `st_miqp1` | 0.66503 s | 0.66467 s | 3 | solved |
| `st_miqp2` | 0.66494 s | 0.71495 s | 4 | solved |
| `st_miqp3` | 0.61490 s | 0.61478 s | 1 | solved |
| `st_test1` | 0.66487 s | 0.66484 s | 7 | solved |
| `st_test2` | 0.66490 s | 0.66490 s | 2 | solved |

Every cohort objective and bound agrees exactly across arms. The sole common-limit case, `cardqp_iqp`, retains incumbent 3,905.35567039 and lower bound 458.5411300125. A limited class does not require wall time to reach 60 seconds; the recorded result remains unproved. Its actual 39.67-second walls were retained in the uncapped slowdown audit, while the separate protocol timing calculation treats a limited case according to the protocol's censoring rule.

The existing `affected-structure.json` records three `literal integer range` refusals (`cardqp_iqp`, `st_miqp1`, `st_test1`) and seven `declared variable scope` refusals. These are existing source-census observations, not new experiments or server activation traces. They explain why metadata membership does not promise a useful count-frontier certificate. The manifest's constructed path certificates establish correctness and potential benefit on their admitted domain, not a completion gain on these original sources. Current artifacts establish neither a useful original activation nor a cheap, significant and safely justified correction. No feature policy was reopened, and no additional source/theory variant, probe, test or solve was pursued.

Root's separate protocol calculation reports full ratio 1.0000463744 and common-finished ratio 1.0001494373. The ten-case cohort ratio is 1.0012503309. These figures describe this actual 24-worker comparison and immutable predecision snapshot. This single measurement does not establish a causal timing effect, equivalence or an activation count.

## All paired-limit quality, including adverse values

The independent raw calculations match every saved summary quality field exactly. There are 1,000 common-limit cases, of which 958 have a reference feasible value. Incumbents are present on 564/566 cases: five improve, five worsen, 557 agree and 433 are absent in both. Bounds improve on 50, weaken on 34, agree on 655 and are absent in both on 261.

| Paired-limit mean | Base | Candidate |
| --- | ---: | ---: |
| Final primal/dual gap | 0.81863632 | 0.81812829 |
| Primal gap to reference | 0.46362668 | 0.46198110 |
| Dual gap to reference | 0.70107565 | 0.70022543 |

All three aggregate means improve slightly, but adverse individual values remain. The complete five worse incumbent outcomes are `kissing2` 106.72065 → 109.31502, `oil` -0.85138 → no incumbent, `ringpack_20_3` -0.86221 → -0.57481, `sfacloc1_2_80` 12.75206 → 12.86126 and `sfacloc1_4_80` 11.24939 → 11.25501, all minimizations. `oil` also has a weaker lower bound, -2.58934 → -3.08786. None belongs to the ten-name cohort.

The five improvements are `deb7` 186.08232 → 184.04502, new incumbents on `faclay35`, `sfacloc2_3_80` and `watertreatnd_flow`, and `sssd25-08` 476,768.08910 → 476,100.94820. The latter's lower bound weakens from 251,035.35444 to 235,470.84944 despite the better incumbent. Three newly present incumbents and the one lost `oil` incumbent explain the net increase of two. Every changed incumbent and bound, original sense, raw-line anchor and cohort flag is retained in `decision-raw-audit.json`. These quality changes do not establish individual activation or a unique feature cause.

## Review boundary

The saved correctness/process gate and execution-profile checks pass. There is no measured completion gain, completion loss, severe slowdown or confirmed useful original-source activation in this audit. Quality changes are mixed and remain fully visible. Root separately owns CSV metrics, performance judgment, report changes and operational state; this investigation recommends no default or further run. The user forbids merging.

The comparison uses one measurement per arm on a seen corpus; there is no held-out set. The newly measured base is normal execution-profile-specific comparison data and does not create a new frozen noise policy. Historical 48-worker noise remains separate. Point vectors, full activation traces and interactions with other features are not available from this isolated run. The original preparation, declaration and prior frozen evidence remain unchanged.
