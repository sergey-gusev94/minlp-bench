This optional native presolver handles static one-hot signed Potts objectives. Complete categorical elimination proves a carrier bound and reconstructs an attaining point. If unary fields are label-independent, separator label partitions remove global color-permutation duplicates. Complete min-sum elimination and reverse traceback cover every label assignment with checked exact integer arithmetic; bounded-resource refusal leaves ordinary SCIP in control.

Recognition requires complete disjoint equal-size exactly-one groups, full Boolean domains, an integral quadratic objective and one continuous unit-objective carrier. Each pair block must be a signed equal-label potential plus unary row/column terms. Expression operators are scanned eagerly, including canceled zero-factor operands. Unsupported syntax, extra rows and noninteger coefficients decline. The code never dispatches on instance names, reference answers or observed timings; the derivation and caps are in `doc/features/potts-elimination.md`.

Proof authority is explicit: every live row is checked, enforced, enabled, active, global, nonmodifiable and undeleted, while originals are checked and enforced. Every original variable maps directly to the complete active set and the fixed/aggregated inventory must be empty, including transformed-only owners. Pricing, Benders, reoptimization, cliques, implications, VLB/VUB and domain holes decline. Native transformed and original point checks precede storage/publication. These checks complement the metadata guards; they do not replace them. Static-problem and admitted-handler assumptions remain in force.

- Corrected source baseline: `820448400fca8c211672399974035ce8f2b3eeac`.
- PR base branch: `baseline/corrected-20261028`.
- Branch: `feat/potts-elimination`.
- Qualified candidate: `dfcd5a4e1a43fbbbeb70fcffe1a3c81efca17122`.
- Exact option: `presolving/pottselimination/enabled=TRUE`; default **FALSE**.
- Corrected-baseline performance and recommendation: **PENDING**. No feature decision against this corrected baseline is claimed here. The PR remains open and unmerged.

## Current local qualification

Final `dfcd5a4e1a43fbbbeb70fcffe1a3c81efca17122` passes **20 Criterion registration/authority groups in each mode**, plus the independently checked final-head native domain model. The unchanged kernel suite (720 exhaustive randomized cases plus fixtures, signed-grid and refusal checks), sixteen native regression cases per mode, and native ON/OFF records execute production-identical `9247cdace339b75292da6498155b2af908466ace`. Their actual execution identity is preserved. Only `tests/src/presol/potts_registration.c` changes in the final successor.

Per mode, five enabled target observations contain four activations and the `nvs01` refusal control. Four OFF instances each have two corrected-baseline and two disabled-candidate observations. Across both modes, eight complete four-observation OFF groups match status, objective, bound, nodes, every integer column of all nine LP rows, and first/final root LP summaries. The limits are nonbinding and solver/LP execution is single-threaded. These are correctness/activation checks, not server timing evidence.

Independent enumeration of 27 one-hot assignments gives unrestricted optimum 1. The native `LOG(x0)` domain requires binary `x0=1`, leaving nine assignments with optimum 11. Actual final-head Debug and Release solves return primal/dual 11 without optional source-bound or stored-point publication. This establishes the safe complete native outcome, not a traced parser branch.

The test amendment constructs authority flags before adding original rows and replaces a current row in early presolving for live-only variations. Such tests establish complete refusal outcomes; replacement can also trigger mapping/lifecycle checks, so isolated branch coverage is not claimed. The original failed fixture evidence remains preserved.

Two independent final exact-head reviews, including GPT `gpt-6.1-sol`, approve the current source composition, the unchanged feature proof and the recorded local qualification. The corrected core and final test-only baseline rebind are included. Build/source/object/binary hashes and the actual executed-head bridges are retained in the release packet. These approvals establish code/local correctness scope; they do not supply a corrected-baseline speed recommendation.

## Declared cohort

The unchanged declaration contains all 31 graphpart inputs: seven 2g, six 2pm, six 3g, six 3pm and six clique models, including admission and resource refusals. Every declared member remains in the comparison/report cohort. This is source-family coverage, not universal activation evidence.

Qualification retains the documented clock-assertion history; its cause is unclassified. It also retains the corrected-core reviews’ limits for custom plugins. The public checked-status/lock-lifecycle API defects remain unfixed: the bounded investigation found no current campaign trigger or Release wrong answer, but did not prove those paths unreachable in every solve.

## Historical measurements only

Every result and recommendation below belongs to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and historical feature candidate `f8c8cc074c73e9b658a073ad2ddd51303da1d866` (with any earlier candidate explicitly named). Those source/profile-specific measurements remain USED provenance. They do not establish performance for corrected source `820448400fca8c211672399974035ce8f2b3eeac` or candidate `dfcd5a4e1a43fbbbeb70fcffe1a3c81efca17122`. The corrected comparison and its recommendation remain pending.

## Historical a767 protocol decision: ON for a modest target speed improvement

The historical recommendation was **ON**, explicitly overriding the raw net-finished numerical default OFF. These runs have separate roles, in chronological order:

1. [Baseline-only control 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) re-executed the unchanged frozen baseline with no feature. It is diagnostic context, not another Potts run or a replacement baseline/noise reference.
2. [Feature run 40562017755](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40562017755) measured exact `f8c8cc074c73e9b658a073ad2ddd51303da1d866` with `presolving/pottselimination/enabled=TRUE`, full/60-second/default 48-worker settings and the reused stored baseline 40077599340. Both remain USED; no base options or `fresh_base` were used.

Six small declared targets changed from positive search counts to zero. Their total CSV time saving is 1.84 seconds, with maximum 0.59 seconds, so the recommendation is deliberately narrow:

| Target | Baseline seconds / nodes | Candidate seconds / nodes |
| --- | ---: | ---: |
| `graphpart_2g-0044-1601` | 0.06 / 1 | 0.03 / 0 |
| `graphpart_2g-0055-0062` | 0.36 / 1 | 0.03 / 0 |
| `graphpart_2pm-0044-0044` | 0.06 / 1 | 0.03 / 0 |
| `graphpart_2pm-0055-0055` | 0.51 / 3 | 0.03 / 0 |
| `graphpart_3g-0234-0234` | 0.62 / 7 | 0.03 / 0 |
| `graphpart_3pm-0234-0234` | 0.41 / 3 | 0.03 / 0 |

The 31-row affected SGM ratio (candidate/baseline, one-second shift) is 0.940886, common-finished 0.910516, versus original affected self-noise 1.001129. Full/common ratios 0.999872/0.999652 are effectively neutral. No target completion was added: affected counts stay 26 solved/five limited. All 31 prospective rows remain in scope, including these 11 adverse times:

| Instance | Baseline seconds | Candidate seconds |
| --- | ---: | ---: |
| `graphpart_2g-0066-0066` | 0.41 | 0.46 |
| `graphpart_2g-0077-0077` | 3.57 | 3.67 |
| `graphpart_2g-0099-9211` | 3.17 | 3.22 |
| `graphpart_2g-1010-0824` | 1.25 | 1.27 |
| `graphpart_2pm-0077-0777` | 0.97 | 1.02 |
| `graphpart_2pm-0088-0888` | 0.92 | 0.97 |
| `graphpart_2pm-0099-0999` | 2.22 | 2.27 |
| `graphpart_3g-0334-0334` | 2.32 | 2.37 |
| `graphpart_3g-0344-0344` | 2.87 | 2.92 |
| `graphpart_clique-50` | 60.07 | 60.08 |
| `graphpart_clique-60` | 60.1 | 60.11 |

The `graphpart_clique-30` timing decrease 10.64→10.08 seconds has 384 nodes in both arms and is not attributed to the optional method.

Full verified solves decreased 796→795. The actual raw losses remain:

| Instance | Baseline seconds / nodes | Feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 119 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.07 / 215 |

The packing gain is borderline and is not credited to Potts. The baseline-only control itself loses both crude-oil proofs (60.06 seconds/145 nodes and 60.08 seconds/225 nodes) and gains packing near the cutoff. All 1,609 final classes match that control, while the six target controls retain their positive search counts and comparable times. This supplies a baseline-level explanation between executions; it does not establish a unique timing cause, random noise, zero overhead or exact marginal feature cost.

The five wrong classifications and seven errors are inherited, with no new wrong/error or actual-wall slowdown above both 2x and 5 seconds. Main-source size guards exclude crude-oil capture, but copied instances can remain eligible and their optional activity is unmeasured. Root explicitly accepts that residual integration risk. No new completion, universal or broad speed gain, adjusted baseline metric, or combined-feature benefit is claimed.

Root verified the exact run inputs, baseline CSV identity and independent final source/raw audit. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains every affected row, raw loss, control and scope limit. At that stage no further identical repeat was authorized. That historical decision left the default disabled and the PR unmerged.


Current publication does not merge this PR or enable its switch. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the mathematical method, source qualification and historical measurement evidence; corrected-epoch results will be added after the required baseline and feature comparisons.
