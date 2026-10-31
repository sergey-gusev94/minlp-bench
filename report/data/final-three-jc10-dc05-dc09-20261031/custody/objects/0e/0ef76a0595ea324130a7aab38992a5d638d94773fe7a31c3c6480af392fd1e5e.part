Add selective, certified binary alias reductions for multiway endpoint equalities and strict objective-dominance relations. Direct two-variable affine equalities remain with SCIP's native linear handler; stored-degree-one bonds remain available internally in proof/replay but are not published. The exact substitutions, fixing proofs, coefficient arithmetic, work limits and selection order are unchanged.

The corrected-source feature head is `a734fe04d99e2e54e4b6c60cb70fff2c09294a7a` on `feat/binary-aliases`, based on corrected SCIP source `820448400fca8c211672399974035ce8f2b3eeac`. The PR base branch is `baseline/corrected-20261028`, keeping the feature diff separate from the core repairs. Corrected-source performance and the current recommendation are **PENDING**. The switch still defaults to `FALSE`; its exact enabled option is:

```text
presolving/binaryaliases/enabled=TRUE
```

## Local qualification for the corrected source

Both final independent reviews approve exact `a734fe04d99e2e54e4b6c60cb70fff2c09294a7a` against `820448400fca8c211672399974035ce8f2b3eeac`. The entire feature patch, production, committed tests and registration/build files are identical to the durable approved original feature. Its mathematical reviews remain applicable. The requalification adds a concrete corrected-core composition check: genuine LOG−LOG cancellation simplifies to a retained zero-coefficient product carrying LOG, invalid at zero and valid at one. The owning capture accepts an otherwise supported binary-quadratic/carrier control and rejects that marked expression before transformation or domain narrowing.

Both Release and Debug builds and all qualification executions below use the exact final feature head. Each mode passes 34 groups: the 33 canonical contracts plus one focused domain-marker case. The corrected-core snapshot is immutable; builds reuse approved core objects from the same mode and recompile the feature translation unit, registration and truthful GitHash metadata. No old a767 core objects or libraries are linked. Complete compiler/link commands, dependency/object hashes and binary hashes are recorded in each `build-receipt.json`; this is bounded object reuse, not a new full solver build for each feature.

The following test commands are copied from the recorded executions:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/release/bin/unittest-binaryaliases --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/release/bin/unittest-binaryaliases_capture --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/debug/bin/unittest-binaryaliases --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/debug/bin/unittest-binaryaliases_capture --jobs=1 --verbose --timeout 120
```

Each mode has five exact-option native aggregation activations:

| Target | Aggregated variables |
| --- | ---: |
| `chimera_k64maxcut-01` | 1037 |
| `chimera_k64maxcut-02` | 1081 |
| `ising2_5-300_5555` | 263 |
| `chimera_k64ising-01` | 1007 |
| `chimera_k64ising-02` | 1042 |

These are node-limited activation checks, not new global-optimality or timing claims. Each mode also records zero feature fixings and aggregations on the node-limited scope controls `chimera_mis-01`, `chimera_mis-02` and `crudeoil_pooling_ct2`.

For each mode, `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09` were solved twice with the corrected baseline and twice with the candidate switch OFF. All four repetitions agree in status, objective, bound, nodes, all nine LP rows and every printed integer column, including zero-iteration calls and the first/final root LP iteration summaries. Both independent reviewers checked all 48 native invocation bindings: ten enabled targets, six scope controls and 32 OFF records. The settings use `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1` and the nonbinding `limits/time=1000`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are each explicitly one. One recorded Release activation command is:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/binary-aliases/release/native/activation-chimera_k64maxcut-01.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/chimera_k64maxcut-01.nl' -c optimize -c 'display statistics' -c quit
```

The referenced settings file contains those limits and the exact enabled option above. These local checks establish activation, guarded refusal and disabled-mode equivalence. They make no corrected-source server-speed claim.

The final local batch is `baseline-transition-20261028/rebase-plan/ready-local-batch-02-reflection-grid-aliases.json`, SHA256 `b3123054bf8324bba127aa42cdf3822c493124faa77b7015aa4a20121d0b137b`. Its aliases row binds:

- Author qualification: `feature-requalification-156/A/binary-aliases/qualification-receipt.json`, SHA256 `a841174a86b1c9b06faafb750250f99e5608b44f3e35d35b3e1458c3cce1c202`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol/binary-aliases/receipt.json`, SHA256 `06ceaa640c22203acc1c102c7e13b1fe317ae92fa140ef56c355e530bf6e4646`.
- Separate independent review: `review-independent/feature-rebase/binary-aliases/receipt.json`, SHA256 `58f5e61e6a56a82ac5e308396f08f9d3a2189d050f5ae0a66cea39ae4d6a566c`.

These three paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review wording predates the two completed reviews; its original bytes are preserved. Local code approval establishes no server performance result or default change.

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

Corrected-source performance and the recommendation for `a734fe04d99e2e54e4b6c60cb70fff2c09294a7a` remain **PENDING**. The old ON judgment is not carried forward by local requalification. The corrected-source performance comparison is separate from local code qualification; historical measurements are not relabeled as new-source outcomes. Keep the switch disabled by default and the PR unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the historical measurements, mathematical scope, all 57 rows and corrected-baseline transition. No combined-feature performance is claimed.
