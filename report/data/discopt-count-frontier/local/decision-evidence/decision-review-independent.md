# Independent saved-data receipt: Discopt count frontier

Reviewer: `/root/discopt_inventory`, 2026-10-28. This audit is independent of the implementation, completed whole-feature reviewers, root's CSV/meta calculator and report editor. It reads saved data, existing packet metadata and exact harness execution/cache excerpts. No solver, test, feature-source/proof review, parser/probe experiment, source change, remote action or polling was performed. No final performance recommendation is made.

Run `40616068911` is bound to candidate `10e73b336cc44b802d879c5f1f8251b974dcb3fc`, frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86` and `DISCOPT_COUNT_FRONTIER=1`. Root predecision snapshot SHA-256: `4479fcf2aae0bb485eca485fd3b8bcd2fa372db698502b9469b14f063386036e`.

**Audit result: saved classifications, process outcomes, current-arm CSV values, execution profile and paired-quality summaries agree.** All 3,218 raw records were audited. Each of 1,609 names has one record per arm. There are 608 solved, one unverified and 1,000 limited cases in each arm, with no wrong/error records, gains or losses. The shared unverified case is `ball_mk4_15`; its infeasibility status lacks the reference evidence required for verified classification. Four hard kills occur on the same names in both arms. Three tiny strict bound/incumbent inversions recur identically within tolerance; no new correctness-gate failure is established. Point vectors are not retained in the artifact.

The severe check uses **uncapped actual wall time for every class**, including the eight killed records with walls around 120–126 seconds. No pair exceeds both twice base wall and five additional seconds. This check is not limited to finished instances, rounded CSV times or 60-second-censored times.

The actual comparison base was newly measured in this 24-worker, automatic-CPU run. Metadata has `base_reused_from:null`, non-null base build and harness `255831890a6a446257916e8f9e2df039976a9456`; every raw CPU field is null. The preserved dispatch record requests 24 workers, blank CPUs and no fresh base. Exact harness cache semantics include workers, CPU placement and recipe in the key, then execute both arms when no base source is reused. Historical `40441271447` uses 48 workers, pinned CPUs 0–47 and recipe `c83b22f43a69`, while this run uses 24/null/`ef1da1dff85c`. It is not this run's comparison base or an execution-matched noise calibration. Historical CSV differences are cross-profile observations, not by themselves cache corruption. No new self-comparison, noise freeze or cache operation was performed.

All ten prospective cohort names remain, matching the original declaration SHA-256 `e753c03222d878dff9abc9ad80d0fcf88d417e93196c258694a6e9146c6bcb99`. The metadata selection was independently reconstructed over the full reference set. Nine are solved and one limited in both arms. Every cohort class, objective, bound and node count agrees exactly, including limited `cardqp_iqp`. The existing census records three literal-integer-range and seven declared-variable-scope refusals; metadata membership is not successful source admission or server activation evidence. No artifact establishes a useful original activation or a cheap significant correction. No new source policy or probe was pursued.

All quality fields exactly match the independent raw calculation on 1,000 common-limit pairs: incumbents 564→566, five better/five worse, and bounds 50 better/34 weaker. Mean final, primal-reference and dual-reference gaps improve slightly. All five worse incumbents, all 34 weaker bounds and the lost `oil` incumbent remain in the JSON and narrative; a mean does not erase these costs. The three newly present incumbents and one lost incumbent explain the net two-incumbent increase. Individual activation or unique feature causality is not inferred.

Root's separate protocol ratios and judgment remain distinct from this receipt. No current completion benefit is demonstrated, and no default, report, ledger, ready record, PR or merge state was changed by this reviewer. Original preparation and additive profile bindings remain intact. The user forbids merging.

## Immutable bindings

| Artifact | SHA-256 |
| --- | --- |
| `decision-investigation.md` | `16049a705e28d45b40a2418ed01c3af1622310a7ad7d3416336e204604e1bd90` |
| `decision-raw-audit.py` | `696b98a13922e37e5ab280d5ea9db9d61c51da320bea4dfb66ca41749db6b2bd` |
| `decision-raw-audit.json` | `7f716a9807e4610fa88e1ab8cb9aef8d68e513bc622b905169bc25b41e0b91ae` |
| `decision-context-audit.py` | `2e150a864f2bd71ac928f085270566af67e9c0cb39ef9cfb2aad5acaffe406e9` |
| `decision-context-audit.json` | `737c6d131e399a07f9b98decc82c0bea7118e029d9fc87695abddfee71dbc9d6` |
| `decision-review-evidence.json` | `78fc6c7641678fec03e2e473ab95bb9f1d093aef397c11b2e74efa38733250e3` |

The evidence JSON binds 22 saved inputs, including the current raw/four-file bundle, reference data, declaration, prebindings, root snapshot, existing census/reviews, historical profile metadata and protocol. The mutable registry's observed run entry is preserved inside the immutable context JSON with its observed whole-file hash; future registry contents are not treated as frozen evidence. Exact harness `bench.py` blob SHA-256 is `b6f62d6c34399f3d92117fa45e3d64e4a7fd6a53092d4b01c9b1812429a39169`. Both audit scripts import no solver, harness or report calculator. Bound file hashes were checked at sign-off.

Signed: `/root/discopt_inventory`.
