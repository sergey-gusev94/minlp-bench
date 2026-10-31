Models with a wide Boolean polynomial can remain expensive even when a small exact reflection group removes the long interactions. This adds a bounded native presolver that verifies that group, chooses a zero-coordinate section, solves the section by exact integer window dynamic programming, and reconstructs an attaining original point before submitting an incumbent and a carrier bound. It makes no individual binary fixing.

The corrected-source feature head is `1f0f70568f91a06f8a7891be64d77f4e2aff360c` on `feat/reflection-rescue`, based on corrected SCIP source `820448400fca8c211672399974035ce8f2b3eeac`. The PR targets the holding branch `baseline/corrected-20261028`, keeping the feature diff separate from core repairs. Corrected-source performance and recommendation are **PENDING**. All old a767 results and the prior ON recommendation below are historical.

The parameter remains disabled by default. The exact candidate option is:

```text
presolving/reflectionrescue/enabled=TRUE
```

## Corrected-source qualification

The complete feature patch, production, committed tests and build/registration files remain identical to the durable original feature. Both independent exact-head reviews approve `1f0f70568f91a06f8a7891be64d77f4e2aff360c` against corrected source `820448400fca8c211672399974035ce8f2b3eeac`. Release and Debug builds both identify this exact feature head and use the approved same-mode corrected core objects. The feature translation unit, registration and truthful GitHash metadata are recompiled; no old a767 core objects or libraries are linked. This bounded reuse is not represented as another full core build.

Each mode passes nine groups: five native feature groups, three exact core groups and one focused domain-marker case. The additional case passes a genuine LOG−LOG cancellation through corrected-core simplification, retaining a zero-coefficient product carrying LOG. The owning reader accepts the supported polynomial control and rejects the retained partial-domain expression before transformation or domain narrowing. The original complete mathematical/source reviews remain applicable; this case checks their composition with the corrected core.

Actual recorded Debug test commands are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/debug/bin/unittest-reflectionrescue --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/debug/bin/unittest-reflectionrescue_core --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/debug/bin/unittest-reflectionrescue_capture --jobs=1 --verbose --timeout 120
```

Release has the corresponding recorded commands under `release/bin/`. Complete compiler/link arguments, object/binary hashes, settings and native invocations are preserved under `baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/` in its build, test, native and execution-binding receipts.

All three Release native targets activate and finish optimally at zero nodes: `reflection-cycle-25` at −25, `autocorr_bern30-23` at −30460 and `autocorr_bern35-26` at −55288. Debug activates on the first two. The additional dense Debug `autocorr_bern35-26` execution completes normally without feature activation and reaches the ordinary one-node limit. Its precise refusal reason is not logged; it is preserved as a declined diagnostic, not counted as an activation or a solver error. No local timing or speed claim follows from it. One actual Release activation command was:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/reflection-rescue/release/native/activation-autocorr_bern30-23.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/autocorr_bern30-23.nl' -c optimize -c 'display statistics' -c quit
```

The settings use one solver/LP thread, `limits/nodes=1`, a nonbinding `limits/time=3600` and the enabled option above. `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are explicitly one.

For each mode, `reflection-cycle-25`, `nvs03`, `nvs06` and `autocorr_bern20-03` each have two corrected-baseline and two candidate-disabled repetitions. All four repetitions agree on status, primal/dual bounds, nodes, every printed integer column of all nine LP rows, and first/final root iteration summaries. Both reviewers checked all 37 native invocation bindings and the eight four-run OFF equalities. The local checks support activation, refusal and disabled-mode equivalence only.

The completed local batch is `baseline-transition-20261028/rebase-plan/ready-local-batch-02-reflection-grid-aliases.json`, SHA256 `b3123054bf8324bba127aa42cdf3822c493124faa77b7015aa4a20121d0b137b`. Its reflection row binds these files relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`:

- Author qualification: `feature-requalification-156/A/reflection-rescue/qualification-receipt.json`, SHA256 `8a6439416e81186852d3ca2c15906eb9b140685b1f7c4b5c9d645b977dfe0b0e`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol/reflection-rescue/receipt.json`, SHA256 `55d4da83204f72cb5b330e876928ba5f2db81bfe922dfb1997f58fbb8572a8ad`.
- Separate independent review: `review-independent/feature-rebase/reflection-rescue/receipt.json`, SHA256 `eea749ae96eb7348b29a20c0dd77a3fa873a29ce34e8f9605d756509784a731c`.

The author receipt's earlier pending-review status predates these completed approvals and remains preserved as history. Source/core review caveats, including the native/default problem contract, are unchanged. Local qualification establishes no server performance result or default change.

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

Corrected-source performance and the recommendation for `1f0f70568f91a06f8a7891be64d77f4e2aff360c` remain **PENDING**. Local code/math approval does not transfer the old ON judgment. Keep the switch disabled and the PR unmerged; the [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) preserves the historical results and corrected-baseline transition.
