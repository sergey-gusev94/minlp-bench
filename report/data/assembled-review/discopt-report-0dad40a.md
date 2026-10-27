# Discopt assembled-report review at 0dad40a

Reviewed exact report checkpoint `0dad40abd5b07dc0d8706b65ec9188f829a4fb65` in `/home/sgusev/worktrees/minlp-campaign-report`. All report and copied evidence bytes were read from that Git object or an external snapshot created with `git show`; the active editor worktree was not used as authority.

Verdict: no serious mathematical error, missing theorem assumption or unsupported solver-speed claim was found in the 21 Discopt chapters and their shared derivations. Three factual status statements should be synchronized before this checkpoint is treated as a consistent assembled report. None requires a feature-code change or new solver measurement.

## Findings

1. **Count-frontier publication status is internally contradictory.** `report/features/discopt-count-frontier.tex:20–24` records published, unmerged PR21, while lines 386–387 say `ready:false` pending root publication and lines 415–417 say no published pull request exists. The frozen declaration is `ready:true`, records PR21 and root authorization, and binds source `10e73b336cc44b802d879c5f1f8251b974dcb3fc`. Replace those stale current-status claims, or explicitly identify their earlier author snapshot as historical. Preserve the pending measurement/default decision.

2. **LP-unused prework omits its already-frozen coverage declaration.** `report/features/discopt-lp-unused-prework.tex:98–100` says a prospective list or conservative full-set superset must still be settled. Its copied declaration PR body already freezes all 1,609 full-set instances, and `declaration/affected.txt` contains that list with SHA-256 `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`. State that complete coverage superset and explain that full/affected views coincide. Keep the separate, correct qualification that no official activation has been established and original metadata lists no LPs. This is a report/declaration synchronization issue, not a missing pre-run declaration.

3. **Finite-log PR status contains a minor contradiction.** `report/features/discopt-finite-log-images.tex:27–29` says the PR and measurement remain pending, then says the PR is open. The table and copied publication declaration support open/unmerged PR12. Only measurement is pending.

## Mathematical and implementation coverage

The parent reviewer read the grid-counts, diagonal-attainment, functional-repair, Boolean-exact, resource-band, constrained-counts, native-HiGHS, LP-unused-prework and separable-refusal chapters, including the Boolean and separable shared theory files. The two delegated read-only reviews covered the other twelve Discopt chapters and shared finite-image/integer-quadratic derivations. Their exact receipts are bound below. No delegated reviewer edited source or shared report files.

- Grid counts: the rank-distance identity, simultaneous consecutive-block attainment and nondecreasing marginal allocation are valid under complete cliques, common order, nonnegative distance/constant pair coefficients and uniform group unary costs. The text does not infer unique coordinates from tied count optima.
- Diagonal attainment: concavity in log coordinates gives the stated Jensen average; strict separation of the diagonal values makes any different vector strictly worse, without requiring strict concavity. Identical independent positive finite domains, negative aggregate coefficients, defined full-product powers and rigorous directed interval comparisons remain explicit.
- Functional repair: acyclic single-valued definitions at fixed independent coordinates uniquely determine a candidate; numerical/source checks and backend identity remain required. Rejected construction does not establish infeasibility, and accepted repair gives no global bound. The checked source is accurately identified as the immediate pre-factorable-lift model, with earlier/raw authority left to the existing outer solver.
- Boolean optimization: the spin scaling and strict field/bond domination inequalities are correct; min-sum elimination preserves the complete unconstrained minimum. No constrained fixing is inferred. An original feasible attainer is required before a complete constrained certificate, and a rejected or interrupted attainer is only refusal.
- Resource bands: density gives unique mixed-radix counts, exact carry-fee extrema bound every objective edge, inclusive sign thresholds retain zero-edge ties, and independent endpoint clipping preserves boundary minima. One local residue contraction and at most three complete candidate values suffice only inside the verified source contract. Every extra original row must accept the relaxed winner. Historical component admissions and timings are explicitly separated from official completions/current solver evidence.
- Constrained counts: signed nondecreasing pair profiles give rank-distance lower costs; Monge-sorted blocks attain those pair floors and the fixed-count unary minimum simultaneously. Item potentials preserve count-only rows. The old bounded DP/enumeration contract and refusal semantics are stated correctly. The checkpoint explicitly marks its c43 source as the narrower historical packet pending an R204 extension. This report review does not silently approve the new extension through the old chapter; its later integration needs the scheduled delta review.
- HiGHS: arbitrary-multiplier box weak duality supports the unchanged original-array bound evaluator. HiGHS objective/status/primal/basis proposals are not new proof authority. The sign-changing unit-column basis translation and basic cut-slack deletion rank arguments are valid. The investigation distinguishes observed changed local LP/search trajectories and fallback work from the unobserved exact causal split of the server slowdown.
- LP unused work and separable refusal: the first is a guarded dependency argument with increased remaining time, not a promise of identical binding-time outcomes. The second uses an exact nonzero mixed-difference witness plus a conservative dyadic rewrite envelope and the baseline expansion ceiling; nonseparability alone would not justify refusing an unexpanded even-power bound. Neither adds a mathematical bound or feasibility authority.

The delegated receipts check finite logarithm selectors and residual-dual bounds, monomial/rational fibers, determinant/permanent matching attainment, assignment-flow prices, Potts elimination, SPD enumeration, integer energy, finite energy covers, primitive aggregate rows, count forests, cardinality residual cores and retained-total elimination. Their theorem assumptions, original-point/source authority, exact arithmetic limits, incomplete-search refusals and candidate revision bindings were found consistent.

## Exact source and evidence boundaries

For the nine chapters read directly, the named implementation commits match the frozen ready/declaration and final review receipts:

| Feature | Exact implementation |
| --- | --- |
| grid-counts | `c50a3fbf8c990a530615c1d61e452fda01ac8f63` |
| diagonal-attainment | `546f119c5b118e8566d8afc99c71b0dbf7907106` |
| functional-repair | `6bdece656942eb755e4657dfc6ae60424de5ac58` |
| boolean-exact | `4dc4335f362113e7dd4ed5a9726743d08da84e01` |
| resource-band | `828db79b1e0b181e4330ec4697c3dd2e53ff7137` |
| constrained-counts | `c43cedcc7aa0859406316bcfc92640d74ed300d7` |
| highs-node-lp-v2 | `1e36857ba96807ac8d025385532cb2fb89ee3278` |
| lp-unused-prework | `d5fb5860f7352f14b4188de854523091c83e4589` |
| separable-refusal | `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1` |

The delegated receipts provide the corresponding exact bindings for the remaining twelve chapters. Source approvals and tests remain attributed to their actual revisions and reviewers; panels are not combined into an invented unique coverage count. This is an assembled claim audit, not a fresh whole-code approval for every feature. The parent reviewer previously authored the Discopt resource-band implementation/chapter draft; its existing two independent code/math/report receipts remain the independent authority for that lane.

Frozen run metadata for grid counts, diagonal attainment and HiGHS matches each chapter: exact candidate switch/SHA, frozen baseline, full set, 60 seconds, 48 workers, no base options and reused baseline self-comparison 40441271447. The principal classes/gains/losses agree with their saved summaries; generated analysis and prior independent direct-CSV reviews support the chapter ratios. The delegated quadratic review checked the corresponding energy and integer-quadratic decision bindings. This review did not rerun server analyses or overwrite their decisions.

Local exact-option activation and exhaustive/original-point checks are consistently described as correctness evidence rather than speed measurements. Source-admission censuses are not treated as activation telemetry; constructed examples and older notes are not counted as official-library completions. The HiGHS chapter preserves its real nous1 slowdown, worse permitted incumbent, local/server node differences and slightly worse common-finished aggregate. The diagonal recommendation openly overrides its numerical default for one individual benefit. Pending chapters do not manufacture a performance recommendation. The standard limitations are explicit: the corpus has been seen, each arm is measured once, stored baselines came from an earlier run, numerical classification does not certify returned points, and feature interactions remain unmeasured. Branch defaults and the user no-merge instruction remain distinct from recommendations.

The four later feature chapters and later decision/R204/native-resource updates outside this checkpoint require the parent-requested delta review. No approval is inferred for bytes absent from this checkpoint.

## Hash binding

All 21 frozen Discopt chapter hashes are listed here; shared derivation and general-chapter hashes are also retained in `frozen-0dad40a/file-hashes.json`.

| Frozen chapter | SHA-256 |
| --- | --- |
| `report/features/discopt-assignment-flow.tex` | `56919958502b788c782b5aba6c450bc3dcdc3f24f9911c1efa630937f2c3344e` |
| `report/features/discopt-binary-count-forest.tex` | `58f093967bed74fd71cc3caf5b57565ab56ba53f210000ff947224b37bece7f9` |
| `report/features/discopt-boolean-exact.tex` | `9467f5002b099564408f714766c08894d4cb9291a7879313fdc8be3515712dbf` |
| `report/features/discopt-cardinality-core.tex` | `13c7e9553de86e1948b926d55e01fc817970add0d13d7636391ec69e9fbd5eeb` |
| `report/features/discopt-constrained-counts.tex` | `7899b5360ce6f57a9e70f7c9ba497d0fa0b428f884bce54c0ea91eac90ff6647` |
| `report/features/discopt-count-frontier.tex` | `02fdb70a6847966abd2a749ab2ddda3b1aa14a2b2b23f710063c62e9b611b39c` |
| `report/features/discopt-diagonal-attainment.tex` | `691fada70fe03df5b1f6c1868485fb59a1ffddc8622d02e3db328ac3d44865af` |
| `report/features/discopt-finite-energy-cover.tex` | `dd34af1e1b6ff3c97ade816a6213155961cf0c0476993b8c2196475d2085c0d4` |
| `report/features/discopt-finite-fibers.tex` | `8e483298af375da807116502e3f1fb9a0b2e72a7c2e516658c179ac9f8122ff4` |
| `report/features/discopt-finite-log-images.tex` | `75cdbc4a2709ba705e3913a9d4f0bb082a3eaeac7d200de223ecb808387e48f4` |
| `report/features/discopt-functional-repair.tex` | `a32c99e6ea85923a6fde6cb77591db811e87e93e4228bf35534342a609253eeb` |
| `report/features/discopt-grid-counts.tex` | `ddec5be349a30333454fd77d89cbc054908439f77cfec5939bd000b9089b4970` |
| `report/features/discopt-highs-node-lp-v2.tex` | `7d691196f86c4c1b45ee7c17db8ca9ae24faab027bb6cc9cd7fb372a7f627546` |
| `report/features/discopt-integer-aggregate-row.tex` | `ee0381756e364ff3527ab5d07502da7c5791b9e66abcd687483c1876f0f81a73` |
| `report/features/discopt-integer-energy.tex` | `838862d2f2e0df7d6b56ebf21fb45dd2c7e3958c9ee1326f5fee524a6372f52f` |
| `report/features/discopt-integer-quadratic.tex` | `6175909c419c5168fdb98c7cf5146a15d0b1e9e94ce07242bc72bde042097133` |
| `report/features/discopt-lp-unused-prework.tex` | `cf508ee13c99eeb816393071bfb67747d51779b6482c38641951a5c9e061aac0` |
| `report/features/discopt-matching-certificate.tex` | `52c5a8983f9d69907d57137ce8e69c5ad5cb93c3f37604b297dec58a4290085b` |
| `report/features/discopt-potts-elimination.tex` | `f26565df274af2217c3932f758aaf32727cfcb43e879305d25e03a8357c06607` |
| `report/features/discopt-resource-band.tex` | `0888efffe0278ee891e936119d179cf0735f97101306043cf8cb3f23abaa9e15` |
| `report/features/discopt-separable-refusal.tex` | `4adf16c618cb7b110545700c1a8955f10d0c2129706e27299aee224ddbaa269c` |

Delegated review receipts:

- `discopt-discrete-0dad40a.md` — SHA-256 `34574f14c96b5a3baa2f89c9e5a45de1d883897f3eff5d42e970e9ba92206584`.
- `discopt-quadratic-0dad40a.md` — SHA-256 `f7b8171f9cadbe86733b7e6dc2ebd17bce090aa1d7db84b195cef05dc44f21f9`.

Factual-finding evidence bytes:

- `report/data/discopt-lp-unused-prework/declaration/pr-body.md` — SHA-256 `ef60d36af865d76c757c683390ffda92fcd810b824662178830702b0b9d9bf64`.
- `report/data/discopt-lp-unused-prework/declaration/affected.txt` — SHA-256 `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`.
- `report/data/discopt-count-frontier/declaration/ready.json` — SHA-256 `4d863663a2ac7ca80f9b6d907469139bc0a8a538c3ab3ba62a390e661f80280d`.
- `report/data/discopt-finite-log-images/declaration/ready.json` — SHA-256 `3169aae29f97854dc0b5552343f6640847cd7c2a977438baae31cff9340e3593`.

Signed by `/root/discopt_inventory`, with independent chunks from `/root/discopt_inventory/assembled_discrete_math` and `/root/discopt_inventory/assembled_quadratic_math`. No feature/shared-report edit, test suite rerun, remote action, benchmark dispatch or merge was performed.
