Models with a wide Boolean polynomial can remain expensive even when a small exact reflection group removes the long interactions. This adds a bounded native presolver that verifies that group, chooses a zero-coordinate section, solves the section by exact integer window dynamic programming, and reconstructs an attaining original point before submitting an incumbent and a carrier bound. It makes no individual binary fixing.

The current candidate is [fc8cc5ddb83f7badba4db4919b558c117daddb2a](https://github.com/sergey-gusev94/scip-dev/commit/fc8cc5ddb83f7badba4db4919b558c117daddb2a), based on corrected SCIP source [ab5d7f0d7f94588f9112b5a2800e53da1a855bcf](https://github.com/sergey-gusev94/scip-dev/commit/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf). Its publication branch is `feat/reflection-rescue`; the prepared local branch is `epoch/ab5/reflection-rescue`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The parameter still defaults to `FALSE`, and the enabled option is unchanged:

```text
presolving/reflectionrescue/enabled=TRUE
```

Corrected-source performance and the current recommendation are **PENDING**. At this packet's preparation, the separate core replacement comparison [40771432260](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771432260) is running; baseline-tag promotion, corrected-source self-comparison and freeze have not yet occurred. These source reviews and local checks do not grant a feature timing or default-on judgment. All old a767 results and recommendations below are **HISTORICAL**. The intervening 820 feature package was never benchmarked and supplies no measured feature result.

## Exact method and admitted model

The source contract admits 25–36 full binary coordinates, one free continuous variable carrying the sole unit objective coefficient, and one unchanged static checked/enforced nonlinear ranged row. The Boolean polynomial has integer degree at most four and natural reach greater than 16; the exact reflection group must have dimension one through three and admit a coordinate section of reach at most 24. Original and current source, variables, domains, objective and row sides must agree. The complete original/current column, row, handler and hidden-owner checks protect the whole-model attainer proof; no symmetry of an unknown extra constraint is assumed.

For an oriented Boolean objective `f(x)=sum_M c_M product_(i in M) x_i`, write `chi_S(x)=(-1)^(sum_(i in S)x_i)`. Its Walsh coefficient is `a_S=(-1)^|S| sum_(M containing S)c_M/2^|M|`. Scaling by 16 is integral because degree is at most four. Translation `x -> x xor g` multiplies each character by `(-1)^(S dot g)`, so uniqueness of the expansion identifies the complete reflection group as the nullspace, over the two-element field, of all nonzero supports. Gaussian elimination computes that group and every returned vector is independently checked against every support.

Choose pivot coordinates on which the group basis has full rank. Every orbit has exactly one point with these pivots zero: there is a unique group element canceling their pivot bits. Thus minimizing that section preserves all objective values needed for an exact optimum. Substitution removes pivot-containing monomials without reordering surviving coordinates. Every allowed pivot tuple is inspected, up to 8,192 proposals, choosing the lexicographic minimum of reduced reach, surviving term count and pivot tuple.

For reduced reach `W`, retain the preceding `W-1` bits as a state and charge each monomial exactly once at its largest coordinate. A subset zeta transform evaluates the initial prefix costs and the new-coordinate cost tables. For each retained suffix, minimizing over the two forgotten-bit predecessors preserves exactly the minimum charged cost with that suffix; all unfinished terms depend only on retained or future bits. Induction gives the complete section minimum. Packed predecessor bits reconstruct a Boolean witness, lifted by the zero pivots. Strict tie comparison chooses the zero predecessor without claiming a globally lexicographically least witness.

For minimized carrier direction `d` and row coefficient `a`, the appropriate finite side implies `d*z >= d*a*(side-p(x))`. The exact objective minimum gives the carrier bound. The free original carrier can attain the chosen side; the resulting value must also satisfy its current box. Exact polynomial replay must equal the DP optimum. The full point passes original and current SCIP feasibility checks. Source and hidden stores are captured again around point checks and incumbent submission before the complete carrier bound is tightened. There is no binary fixing or partial lower-bound publication.

The implementation refuses hidden owners and restrictions that ordinary solution checks do not cover: retained fixed/aggregated variables, cliques, implications, variable bounds, original/global/local holes, counting, unsupported handler/event stores, pricing/Benders and reoptimization. Every original coordinate maps directly and distinctly to a loose transformed coordinate. Current rows must also be active and enabled. All expression operands are audited before zero multiplication, cancellation or zero powers, so unsupported descendants remain refusal cases; Boolean idempotence is applied only to verified Boolean coordinates.

Source coefficient mass must be below `2^30`; disjoint source-term sums keep dense arithmetic exact in signed 32-bit integers, with scaled Walsh normalization in 64-bit integers. Parsing separately uses checked 64-bit bounds below `2^50`. Limits include 20,000 terms, three million charged extraction operations, depth 128, fanout 20,000 and 400,000 cached polynomial records per reader. Proposal work is capped at 150 million units and dense work at two billion. The 160 MiB cap bounds dense-array payload, not total allocator/process RSS. Cooperative SCIP-stop checks and an eight-second optional deadline cover capture, search and publication, without preempting one bounded in-flight transform block. Incomplete work publishes no partial or stale bound; later cancellation may retain an already validated incumbent. Refusal is not infeasibility. With the switch disabled, the callback returns after reading the switch.

The unchanged prospective cohort is the following six names:

```text
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-23
autocorr_bern35-18
autocorr_bern35-26
sporttournament08
```

The declaration is `/home/sgusev/work/minlp-campaign/reflection-rescue/scip/affected.txt`, SHA256 `2dcea07cf86f1a6f8a811fe33454f20062501b8056f0a2c611b33114e1ed3016`. It originated from the pre-run structural census of all 1,609 headers: 26 possible files, all 26 parsed without reader errors, and these six admitted before dense DP. This preserves that original coverage declaration; it is not a newly rerun corrected-source census or a promise of runtime activation. Point, source, resource and stop guards can still cause fallback. Selection used no timing, solved-status or measured-benefit outcome. The full-set experiment must retain effects outside this cohort.

## Local qualification on AB5

Both fresh independent whole-feature composition/runtime reviews approve exact candidate `fc8cc5ddb83f7badba4db4919b558c117daddb2a` against `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The complete feature production/test/build patch equals its preserved 820 package byte for byte; the original mathematical and legal-fixture proofs are retained through that exact identity. Their reuse is not described as a fresh proof or a rerun of the old source census. This epoch has its own exact-head Release and Debug binaries, tests and native logs; earlier 156/820 execution prefixes are not relabeled as AB5 runs.

The immutable same-mode AB5 core snapshot includes the repaired production overlays. The builds reuse those same-mode core objects and rebuild the feature translation units, registration and truthful candidate GitHash metadata; no 820 or a767 library is relabeled or linked as the corrected core. The recorded 435-object inventory is not a claim that 435 objects were reused unchanged, or that a full SCIP build was repeated for each feature. Complete compile/link commands and binary/object hashes are in the current build receipts.

Each mode passes nine groups: five feature, three exact-core and one focused domain-marker case. Release records three enabled targets: `reflection-cycle-25`, `autocorr_bern30-23` and `autocorr_bern35-26`, with objective/bound −25, −30460 and −55288, all at zero nodes. Debug records the first two targets only. Each mode records four OFF instances: `reflection-cycle-25`, `nvs03`, `nvs06` and `autocorr_bern20-03`. These are 37 actual native records: five enabled and 32 OFF, forming eight four-run OFF comparisons; all 37 selected current runs report optimal status. The earlier optional dense Debug diagnostic is historical 820 evidence, was not repeated in AB5, and is not counted as a current activation. Its earlier decline and unknown cause remain preserved; the two smaller Debug checks do not establish dense-Debug activation.

The focused case uses genuine LOG−LOG cancellation retained as a zero-coefficient product carrying LOG, invalid at zero and valid at one. The owning feature reader or recognizer refuses the partial-domain expression and accepts an otherwise supported positive control. Both reviews bind the actual AB5 core/feature composition and original-feasibility audit; no final original-solution infeasibility warning was found in these selected native logs.

For each OFF instance, each mode runs two immutable AB5-baseline repetitions and two exact candidate repetitions with the option explicitly `FALSE`. All four agree on status, primal/dual bounds, nodes, every printed signed integer column of all nine LP rows, and first/final root LP iteration summaries. Local commands set `lp/threads=1` and `parallel/maxnthreads=1`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are each one. These activation, refusal and OFF checks make no server-speed, whole-corpus-correctness or global-bug-freedom claim.

Two recorded current test commands, one per mode, are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/reflection-rescue/release/bin/unittest-reflectionrescue --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/reflection-rescue/debug/bin/unittest-reflectionrescue --jobs=1 --verbose --timeout 120
```

One recorded current Release activation command is:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/reflection-rescue/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/reflection-rescue/release/native/activation-reflection-cycle-25.set -c 'read /home/sgusev/work/minlp-campaign/reflection-rescue/discopt/reflection-cycle-25.nl' -c optimize -c 'display statistics' -c quit
```

The full command/settings/input/binary/log bindings are under `feature-requalification-ab5/A/reflection-rescue/`, not the earlier 156/820 qualification directory. The accepted core retains three documented inherited numerical LP ERROR outcomes and one normal TIME/LIMIT; their backend cause remains unresolved, and the original 62-case batch is not called 62 PASS. The separate public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established. These limits are not cleared by this selected feature qualification.

The final release index is `rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json`, SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`. Its current row binds:

- Author qualification: `feature-requalification-ab5/A/reflection-rescue/qualification-receipt.json`, SHA256 `a1e3ba765390c14c9bc842fcff20954e30d242c8d9c7040ca178adfaba544473`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol-ab5/reflection-rescue/receipt.json`, SHA256 `fe1e7d1ea601f1919773ff213a197b5335dd31bc979612eb56db401e53abfd0a`.
- Separate independent review: `review-independent/feature-rebase-ab5/reflection-rescue/receipt.json`, SHA256 `bd589bdc42fefee580be57755136e82425b12cfeef1d614845dc08f9ea389ed9`.

These paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review wording predates the two completed exact-head review receipts and final index; its bytes remain preserved. Current core qualification is bound by `regression-407420/final-ab5d7f0d-core-handoff.json`, SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`, and the immutable same-mode core snapshot receipt, SHA256 `7b3aba54043ab1417cabf6f8670fa8f4ee763f703a41989c0098739dc97f8fec`.

## Historical a767 measurement and recommendation

All results in this section belong to old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, old feature `881467871d671a92c080dd09b3836329cf4a0a43` and the old full60/48-worker pinned profile. They do not measure the corrected feature/source above. The original stored baseline/noise reference was [40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340). Both the [historical feature run 40548556025](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40548556025) and [historical baseline-only diagnostic 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) remain USED. The old accepted ON recommendation is preserved as historical judgment, pending corrected-baseline validation.

The old feature had five clear gains inside the six-member declaration, increasing cohort solves 1→6 and full solves 796→799 after two off-target proof losses. Historical SGM ratios were 0.986838 full-set, 0.998044 common-finished and0.0119007 affected. All five gains finished with zero nodes and equal objective/bound:

| Historical clear gain | Candidate seconds | Objective and bound |
| --- | ---: | ---: |
| `autocorr_bern25-19` |0.16|−14644|
| `autocorr_bern25-25` |0.26|−10664|
| `autocorr_bern30-23` |0.36|−30460|
| `autocorr_bern35-18` |0.31|−31168|
| `autocorr_bern35-26` |1.32|−55288|

Five wrong classifications and seven errors were unchanged; there was no all-class actual-wall slowdown above both 2× and five seconds. This did not independently verify every returned point vector. The two raw proof losses remain:

| Instance | Old stored baseline seconds / nodes | Old feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` |59.87/204|limit/60.06/126|
| `crudeoil_lee3_05` |59.77/413|limit/60.06/385|

Their node deficits were 38.24% and 6.78%, with unchanged incumbents and unexplained search/timing differences. Of 796 paired limited cases, incumbent outcomes improved/worsened on 9/4 and bounds strengthened/weakened on 80/68, including availability changes. Incumbents were present on 630 base and 628 candidate cases. Mean final gaps 0.644029→0.644426 and primal gaps 0.330841→0.331779 worsened slightly, while mean dual gaps 0.508161→0.507865 improved. These mixed quality observations and all adverse rows remain retained; the historical ON judgment was not a uniform quality claim or a per-row causal explanation.

The old baseline-only diagnostic re-executed identical a767 source with no feature, reusing the original stored base CSV exactly. It also lost both crude-oil proofs (60.06s/145 nodes and 60.08s/225 nodes) and gained the near-cutoff packing completion. It did not replace the stored baseline, original noise reference or feature ratios. Root and two independent methodology assessments accepted the bounded baseline-level explanation for the proof losses while retaining them. This established neither a unique hardware/timing cause nor random noise, marginal feature cost or zero overhead.

Packing remained the sole outside-cohort class difference against that diagnostic: reflection stayed limited while the control finished near the cutoff. It received no feature-gain credit. Unlike the Boolean and grid main-instance policies, reflection does not exclude all copied instances; their optional activity is unmeasured. Root historically accepted that residual integration risk in exchange for the five clear target gains. The control does not prove no copied work or measure its cost. Isolated gains are not additive and combined feature interactions have not been measured.

## Corrected-source disposition remains pending

Corrected-source performance and the recommendation for `fc8cc5ddb83f7badba4db4919b558c117daddb2a` remain **PENDING**. Old a767 ON judgments remain historical; neither those judgments nor the unmeasured 820 packages establish AB5 performance. Feature measurement waits for the accepted-source comparison, actual tag promotion, independently audited corrected-source self-comparison and freeze. Keep the switch disabled by default and this PR open and unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the historical measurements, unchanged prospective declaration and corrected-baseline transition. Isolated feature gains are not additive, and no combined-feature performance is claimed.

