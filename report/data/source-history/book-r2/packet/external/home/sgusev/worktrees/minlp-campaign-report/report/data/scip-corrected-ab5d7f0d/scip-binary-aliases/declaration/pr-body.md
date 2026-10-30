Add selective, certified binary alias reductions for multiway endpoint equalities and strict objective-dominance relations. Direct two-variable affine equalities remain with SCIP's native linear handler; stored-degree-one bonds remain available internally in proof/replay but are not published. The exact substitutions, fixing proofs, coefficient arithmetic, work limits and selection order are unchanged.

The current candidate is [2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9](https://github.com/sergey-gusev94/scip-dev/commit/2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9), based on corrected SCIP source [ab5d7f0d7f94588f9112b5a2800e53da1a855bcf](https://github.com/sergey-gusev94/scip-dev/commit/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf). Its publication branch is `feat/binary-aliases`; the prepared local branch is `epoch/ab5/binary-aliases`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The parameter still defaults to `FALSE`, and the enabled option is unchanged:

```text
presolving/binaryaliases/enabled=TRUE
```

Corrected-source performance and the current recommendation are **PENDING**. At this packet's preparation, the separate core replacement comparison [40771432260](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771432260) is running; baseline-tag promotion, corrected-source self-comparison and freeze have not yet occurred. These source reviews and local checks do not grant a feature timing or default-on judgment. All old a767 results and recommendations below are **HISTORICAL**. The intervening 820 feature package was never benchmarked and supplies no measured feature result.

## Mathematical and native scope

Endpoint participation is counted after exact duplicate-coefficient combination, excluding zero entries. An equality needs at least three distinct nonzero participants for this plugin's endpoint inference. SCIP's linear handler retains ownership of direct two-variable equalities through its existing aggregation path.

For strict quadratic domination, every internal fixing or bond identity holds at every minimizer of the captured current binary-cube objective at the start of the proof sequence. A stored-degree-one bond remains an internal lemma and is substituted into the proof graph, but is omitted from the native publication list. Every later identity still holds at all those minimizers, so publishing the subset retains an optimum of the current native problem. Omitted variables remain ordinary SCIP variables. Stored zero/uncertain adjacency entries retain their existing semantics; the filter is not an exact graph-core computation.

The existing interval, polynomial grammar, full-cube ownership, native metadata and source-row guards remain in force. Endpoint identities preserve every feasible point; objective identities require permitted strong dual reductions and the complete admitted unconstrained objective. Ordinary plugin/problem copying can enable the feature subject to the same guards. No copied-instance exclusion or whole-solve zero-overhead claim is added.

The proof tests use outward SCIP intervals and strict comparisons. The endpoint rule additionally requires exact activity/constant alignment. Objective domination checks the live transformed variables, objective, and sole nonlinear constraint, with a free objective carrier without implied integrality and no side constraints. It refuses inactive fixed/aggregate owners whose retained bounds can restrict the cube, and requires local/global bounds to coincide. Retained original and current syntax must be polynomial; unsupported domains remain refusals even under zero coefficients. Inactive/disabled/deleted/modifiable/local/unenforced/unchecked rows, weakly implied continuous columns, active pricing or Benders, missing interval rounding control, exact-solving mode, and unsupported/budget-exhausted sources decline. The objective route also refuses hidden native cliques, implications, variable bounds, original/global/local domain holes, unsupported no-constraint-object handlers and active counting mode. Strong-dual permission is respected. With the feature off, execution returns before inspecting the model.

## Unchanged prospective declaration

The original source-based declaration is retained unchanged: 23 unconstrained full-binary quadratic-objective instances with at most 2,048 original variables, plus 34 source-census instances within the native 2,049-variable polynomial scope containing a full-binary affine endpoint equality admitted by the two-extrema rule. This is the historical outcome-independent declaration carried forward, not a new corrected-source census or a claim that all 57 cases activate. The original census attempted 783 structurally selected imports, including 111 additional declared-integer-only models that added no matches. `fuzzy` failed in the reader with return code −2 and was retained as unsupported. Full-library outcomes remain necessary for effects outside the declared cohort.

The original 57-name affected declaration is unchanged, SHA256 `df67b0f0f40eb08f6dfa363adf05953c6011c5013621908ecbead69a7264fb65`. Full-library losses, severe slowdowns and quality changes must still be inspected; the cohort will not be selected again from favorable outcomes.

<details>
<summary>Unchanged affected declaration: 57 instances</summary>

```text
chimera_k64ising-01
chimera_k64ising-02
chimera_k64maxcut-01
chimera_k64maxcut-02
chimera_lga-01
chimera_lga-02
chimera_mgw-c16-2031-01
chimera_mgw-c16-2031-02
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_mis-01
chimera_mis-02
chimera_rfr-01
chimera_rfr-02
chimera_selby-c16-01
chimera_selby-c16-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
clay0203m
clay0204m
clay0205m
crudeoil_pooling_ct1
crudeoil_pooling_ct2
crudeoil_pooling_ct3
crudeoil_pooling_ct4
forest
gasprod_sarawak01
gasprod_sarawak16
ising2_5-300_5555
multiplants_mtg5
netmod_dol2
nuclearva
nuclearvb
nuclearvc
nuclearvd
nuclearve
nuclearvf
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
sfacloc2_2_80
sfacloc2_2_90
sfacloc2_2_95
sonet22v5
sonet23v4
sonet24v5
sonet25v6
sonetgr17
st_e31
toroidal2g20_5555
toroidal3g7_6666
util
```

</details>

## Local qualification on AB5

Both fresh independent whole-feature composition/runtime reviews approve exact candidate `2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9` against `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The complete feature production/test/build patch equals its preserved 820 package byte for byte; the original mathematical and legal-fixture proofs are retained through that exact identity. Their reuse is not described as a fresh proof or a rerun of the old source census. This epoch has its own exact-head Release and Debug binaries, tests and native logs; earlier 156/820 execution prefixes are not relabeled as AB5 runs.

The immutable same-mode AB5 core snapshot includes the repaired production overlays. The builds reuse those same-mode core objects and rebuild the feature translation units, registration and truthful candidate GitHash metadata; no 820 or a767 library is relabeled or linked as the corrected core. The recorded 435-object inventory is not a claim that 435 objects were reused unchanged, or that a full SCIP build was repeated for each feature. Complete compile/link commands and binary/object hashes are in the current build receipts.

Each mode passes 34 groups: 33 committed contracts and one focused domain-marker case. Both modes record five structural activations with aggregation counts 1037, 1081, 263, 1007 and 1042 on `chimera_k64maxcut-01`, `chimera_k64maxcut-02`, `ising2_5-300_5555`, `chimera_k64ising-01` and `chimera_k64ising-02`. Each mode also records zero feature fixings and aggregations on `chimera_mis-01`, `chimera_mis-02` and `crudeoil_pooling_ct2`. These node-one controls establish publication scope, not global optima. Each mode has four OFF instances: `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09`. There are 48 actual native records: ten enabled, six scope controls and 32 OFF, forming eight four-run OFF comparisons. Forty records are honest node-one limits; two crude-oil no-incumbent negative-infinity sentinels and two rejected initial candidates remain visible. Sentinels are not finite objectives.

The focused case uses genuine LOG−LOG cancellation retained as a zero-coefficient product carrying LOG, invalid at zero and valid at one. The owning feature reader or recognizer refuses the partial-domain expression and accepts an otherwise supported positive control. Both reviews bind the actual AB5 core/feature composition and original-feasibility audit; no final original-solution infeasibility warning was found in these selected native logs.

For each OFF instance, each mode runs two immutable AB5-baseline repetitions and two exact candidate repetitions with the option explicitly `FALSE`. All four agree on status, primal/dual bounds, nodes, every printed signed integer column of all nine LP rows, and first/final root LP iteration summaries. Local commands set `lp/threads=1` and `parallel/maxnthreads=1`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are each one. These activation, refusal and OFF checks make no server-speed, whole-corpus-correctness or global-bug-freedom claim.

Two recorded current test commands, one per mode, are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/binary-aliases/release/bin/unittest-binaryaliases --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/binary-aliases/debug/bin/unittest-binaryaliases --jobs=1 --verbose --timeout 120
```

One recorded current Release activation command is:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/binary-aliases/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/binary-aliases/release/native/activation-chimera_k64maxcut-01.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/chimera_k64maxcut-01.nl' -c optimize -c 'display statistics' -c quit
```

The full command/settings/input/binary/log bindings are under `feature-requalification-ab5/A/binary-aliases/`, not the earlier 156/820 qualification directory. The accepted core retains three documented inherited numerical LP ERROR outcomes and one normal TIME/LIMIT; their backend cause remains unresolved, and the original 62-case batch is not called 62 PASS. The separate public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established. These limits are not cleared by this selected feature qualification.

The final release index is `rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json`, SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`. Its current row binds:

- Author qualification: `feature-requalification-ab5/A/binary-aliases/qualification-receipt.json`, SHA256 `98ac5a710619f008a85d427550898c1d94378b84cff9e1ea11d1dfba1df936f7`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol-ab5/binary-aliases/receipt.json`, SHA256 `0dcc26cfd50547323194272d15f7839948c8cfca4f1e26db3d5be0c43affe9f3`.
- Separate independent review: `review-independent/feature-rebase-ab5/binary-aliases/receipt.json`, SHA256 `01cf6319ac9c09c9e73cfc2040b147414f1a031989aeea6e3ad79e51916681f9`.

These paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review wording predates the two completed exact-head review receipts and final index; its bytes remain preserved. Current core qualification is bound by `regression-407420/final-ab5d7f0d-core-handoff.json`, SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`, and the immutable same-mode core snapshot receipt, SHA256 `7b3aba54043ab1417cabf6f8670fa8f4ee763f703a41989c0098739dc97f8fec`.

## Historical a767 measurements and recommendation

Every performance result and ON recommendation in this section belongs to old SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, not the corrected-source head above. The historical original stored baseline and noise reference was [run 40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340). The feature runs and diagnostic used the then-current full-set, 60-second, 48-worker pinned-CPU profile. Their measurements and decisions remain preserved as provenance; none is relabeled as a corrected-baseline result.

The historical accepted recommendation was **ON**, agreeing with the numerical default, for old-source head `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a`. The [historical final structural-revision run 40589585949](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40589585949) used this branch, baseline, full/60-second/default 48-worker settings, the exact option above, no base options and no `fresh_base`. Frozen baseline 40077599340 was reused with identical base CSV fields.

All 57 prospective cases remain: finished count 16→19 with no affected loss, SGM ratio 0.848554 and common-finished 0.861364. Full solved count 796→799 and full/common ratios 0.994155/0.996790. The three clear target gains remain: `chimera_k64maxcut-01` 7.03 seconds, `chimera_k64maxcut-02` 6.78 seconds and `ising2_5-300_5555` 2.32 seconds instead of baseline limits.

All three initial clear losses recover baseline objective, bound and node counts, with small wall increases retained:

| Instance | Baseline seconds / nodes | Final seconds / nodes |
| --- | ---: | ---: |
| `chimera_mis-01` | 8.78 / 3 | 9.08 / 3 |
| `chimera_mis-02` | 10.59 / 7 | 10.73 / 7 |
| `crudeoil_pooling_ct2` | 44.49 / 4926 | 44.89 / 4926 |

The sole full loss is recurring borderline `crudeoil_lee2_09`: 59.87 seconds/204 nodes→60.07 seconds/159 nodes, with unchanged incumbent 101.174566259022 and upper bound 102.647607564523. The unchanged-baseline control loses the same proof with that identical incumbent/upper bound. This is a bounded baseline-level explanation, without a unique timing cause or zero-cost claim. Packing's borderline gain and Lee3 recovery are not credited as new clear feature effects. No strict actual-wall slowdown, new wrong/error or process anomaly remains; all 3218 raw classifications reconcile.

Limited-solve quality carries accepted losses: eight worse incumbents, two disappearing reports, 87 weaker bounds and two lost finite bounds. Four adverse incumbents/five weaker bounds lie in the 38 paired-limit cohort cases. Substantial Selby deterioration is retained, including maximization incumbents 187.1→64.3712023148148 on `chimera_selby-c16-01` and 148.697002863295→86.6 on `chimera_selby-c8-onc8-02`. All three gap means worsen slightly. Root accepts these outcomes against three substantial reference-supported finishes; their exact runtime causes remain unresolved.

Used runs in chronological order are [baseline control 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107), [initial ada run 40574992593](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40574992593), and the final a2a run above. The initial measurement remains USED, including every clear/severe loss and quality deterioration; it is not invalid or superseded, and no initial OFF decision existed. The control is context, not a replacement baseline or noise reference. Structural guards and independent proof/qualification support the observed recovery, but one revised run does not establish a unique runtime mechanism or held-out generalization.

### Historical initial measurement retained as USED

[Initial run 40574992593](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40574992593) measured `ada5977a9a83b4dfdf7958ef98eda272444d1eee` and remains **USED**. It is not a measurement of the corrected-source revision, and no mathematical wrong answer is inferred from its performance losses.

| Initial outcome | Instances | Base → initial candidate |
| --- | --- | --- |
| Clear gains | `chimera_k64maxcut-01`, `chimera_k64maxcut-02`, `ising2_5-300_5555` | limits → 7.13 s, 6.78 s, 2.27 s |
| Clear losses | `chimera_mis-01`, `chimera_mis-02`, `crudeoil_pooling_ct2` | 8.78 s, 10.59 s, 44.49 s → limits |
| Borderline losses | `crudeoil_lee2_09`, `crudeoil_lee3_05` | near-cutoff proofs → limits |

The initial full set changes 796→794 solved, with the same five wrong and seven error cases. The declared subset remains 16→16 solved through three gains and three different clear losses. Both MIS losses exceed the actual 2×-and-5-second slowdown rule and have worse incumbents and open upper bounds. Pooling also loses incumbent quality. Broader paired-limit deterioration, including missing incumbents, remains in the retained report; the baseline control does not reproduce these three new clear losses.

The bounded diagnostic found only degree-one MIS bond proposals and a direct two-binary pooling equality, while all three gained chains used stored degree at least two. It executed read/transform/recognition only. That supported this one structural restriction; it did not establish the server's applied relations, a unique adverse mechanism or that the revision recovers those solves. The historical final structural-revision measurement and historical ON judgment are stated above; this initial measurement remains USED supporting provenance, with no earlier OFF event fabricated.

## Corrected-source disposition remains pending

Corrected-source performance and the recommendation for `2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9` remain **PENDING**. Old a767 ON judgments remain historical; neither those judgments nor the unmeasured 820 packages establish AB5 performance. Feature measurement waits for the accepted-source comparison, actual tag promotion, independently audited corrected-source self-comparison and freeze. Keep the switch disabled by default and this PR open and unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the historical measurements, unchanged prospective declaration and corrected-baseline transition. Isolated feature gains are not additive, and no combined-feature performance is claimed.

