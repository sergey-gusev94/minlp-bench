# Native matching-certificate run 40601721396: measurement investigation

This bounded read-only audit concerns exact candidate `4e726d940cb81fa494a79b45b2be44faa890a079` against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Run `40601721396` used `full`, 60 seconds, 48 workers, empty base options and only `presolving/matchingcert/enabled=TRUE` in the candidate. Stored base results were reused from `40077599340`. Root owns independent CSV/meta calculations and final judgment; this note supplies no recommendation.

The nine prospective cases are **metadata-selected**, not a source-census admission list or proof of native feature activation. Their complete original declaration and all nine measured rows are retained below. Existing whole-feature reviews and qualification remain accepted. No source policy, witness rule or numerical implementation is reopened here.

No solver, test, build, source/shared-report edit, dispatch or other remote action was performed. The existing source, local evidence and narrow domain argument were read, not rerun. Only audit evidence files are written.

## All raw records and process outcomes

`decision-audit/audit.py 40601721396` reads all **3,218** JSONL records, requiring exactly one base/candidate pair for each of **1,609** names. Before importing the classifier it verifies that local `bench.py` bytes match measured harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Every classification, status, objective, bound, node count and rounded wall time agrees with `instances.csv`. Recomputed class totals, gain/loss names, hard-kill totals and every paired-limit quality field agree with `summary.json`.

| Class | Base | Candidate |
| --- | ---: | ---: |
| Solved | 796 | 795 |
| Limited | 801 | 802 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

There are no gains, one borderline loss, no new wrong/error classification and no strict primal/dual inversion in any raw record. No actual-wall pair in any result class exceeds both twice its base wall time and an additional five seconds. The completion loss remains counted despite not meeting that separate slowdown threshold.

The **26 process events** are exactly seven errors in each arm and six hard kills in each arm. Five reader failures per arm return code zero with no solver status; the classifier correctly treats them as errors. Two numerical LP failures per arm return code 255. Six hard kills per arm return code -9 and remain limit results. Return code zero alone is not treated as a successful solve.

The hard-killed names are `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their raw `(rc,killed,status,objective,bound,nodes)` tuples agree armwise. The same tuple agrees for all 12 inherited wrong/error names below, and all seven extracted reader/LP error diagnostic lists agree. Timing-bearing progress tails need not be identical.

All 1,609 base records also equal their corresponding base records in preserved grid run `40526309748`, which reused the same baseline. This is an additional raw witness of stored-base reuse, not a new baseline measurement or a contemporaneous self-comparison.

## Every wrong classification

The five inherited wrong names retain exactly the same statuses, objectives, bounds and nodes as the base. Both arms report optimality and objective equal to bound for each. The unchanged classifier uses tolerance `1e-6 + 1e-4*max(1,abs(reference))` and MINLPLib's stored primal/dual references.

| Instance | Both-arm objective/bound | Triggering reference comparison | Difference | Allowed tolerance |
| --- | ---: | --- | ---: | ---: |
| `emfl050_5_5` | 18.9135980590373 | bound/value above primal 18.91165289 | 0.0019451690373 | 0.001892165289 |
| `ex7_3_5` | 1.20593672543405 | value below dual 1.206653048 | 0.00071632256595 | 0.0001216653048 |
| `hybriddynamic_fixedcc` | 1.47352686807125 | value below dual 1.473777778 | 0.00025090992875 | 0.0001483777778 |
| `hybriddynamic_varcc` | 1.53587537971815 | value below dual 1.536415161 | 0.00053978128185 | 0.0001546415161 |
| `sepasequ_convent` | 481.120332550933 | value below dual 482.4997952 | 1.379462649067 | 0.04825097952 |

All five comparisons exceed the fixed tolerance; none is silently excused as numerically equal. `emfl050_5_5` also has stored primal 18.91165289 below stored dual 18.91340776. That reference relationship does not change the reported classification. The audit identifies the exact inherited scalar/reference disagreements and confirms no new candidate disagreement. It cannot settle the original reference-versus-solver cause or certify solution vectors from these scalar records. The retained baseline-correctness discussion remains applicable; this feature audit does not move the baseline or change tolerances.

## Every error

| Instance(s) | Retained diagnostic in both arms |
| --- | --- |
| `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh` | AMPL NL reader: `unsupported: tanh` |
| `fuzzy` | AMPL NL reader: `unsupported: vararg expression` |
| `batchs201210m` | unresolved numerical troubles at node 688, LP 2021; SCIP error -6 in LP solver |
| `wastewater12m2` | unresolved numerical troubles at node 1616, LP 8016; SCIP error -6 in LP solver |

The reader/LP diagnostic lists and scalar process tuples are identical across arms. There is no new error classification, diagnostic kind or observed failure node/LP in these records. This does not claim all progress logs or timings are identical.

## The loss and actual-wall slowdown check

`crudeoil_lee2_09` is the only completion loss. It maximizes and was finished by the stored base after 55 seconds, making this a borderline flip under the fixed protocol. Both records have return code zero and are not hard-killed.

| Arm | Raw wall time (s) | Status | Incumbent | Bound | Nodes |
| --- | ---: | --- | ---: | ---: | ---: |
| Base | 59.874130244018 | optimal | 101.174566259022 | 101.174566259022 | 204 |
| Candidate | 60.071794908028 | time limit | 101.174566259022 | 102.800238963156 | 124 |

The candidate retains the same incumbent and stops with a **1.5813900051%** gap. It completes **80 fewer nodes**, a **39.22%** deficit. The material work difference cannot be described as an identical search shifted by only the final 0.197665 wall seconds. Its upper bound has the correct MAX direction and does not cut off a known feasible reference. The incumbent's approximately `4.10e-8` difference from reference 101.1745663 remains inside the unchanged classifier tolerance. Scalar checks reproduce the solved-to-limit classification but cannot independently certify an unavailable point vector.

No actual-wall result in any class meets both the strict greater-than-two-times and greater-than-five-seconds thresholds. `crudeoil_lee3_05` is not lost in this run; it remains solved in both arms. No result from another feature or baseline diagnostic is substituted for this run's **124-node** candidate record.

### Measured source applicability

The companion `decision-audit/source-losses.md` binds this feature's exact source and copy/lifecycle behavior. In the Boost-enabled implementation, the callback first checks enabled, then nonzero round, public sub-SCIP depth, exact/reoptimization mode and strong-dual permission. A passed outer gate assigns `SCIP_DIDNOTFIND` and constructs `Work`/`Model` before `basic` reads original variable count. `basic` requires exactly **17, 26 or 37 original variables** and **2–16 original constraints**. Lee2 has **2079 variables and 4827 constraints** in its pinned original main model. Its variable count alone therefore causes refusal before row parsing, matching recovery, search, attainer checks or carrier-bound/solution publication.

Normal transformed presolve and restarts retain that original inventory, so smaller current models do not remove the main-source exclusion. Both original objective senses are supported by normalization; MAX is not the refusal reason. The callback publishes a checked solution and a carrier bound when successful, not integer-coordinate fixings. No such main-model certificate/publication is possible here.

The main basic-shape refusal keeps `SCIP_DIDNOTFIND`, which consumes the configured one counted call under the pinned driver. The earlier outer refusals keep `SCIP_DIDNOTRUN`, which do not consume it. This is not a global one-entry or zero-overhead assertion across all plugin lifecycles. Parameter lookup, outer branches, Work/Model setup, dispatch/clock handling, automatic storage and compiler/layout effects are not quantified.

The **public positive-depth guard** excludes ordinary problem-copy sub-SCIPs before Work/Model construction. It is more restrictive than the unguarded copy behavior of diagonal or finite cover and must be described on its own terms. However, the copy callback includes a fresh plugin and there is **no private copied-plugin marker**. Plugin/parameter copying followed by fresh problem creation at depth zero can inherit enabled TRUE and pass the public-depth test. Independently reconstructed depth-zero models also are not provenance-detected. Such contexts still require all mathematical and ownership premises. The artifact has no complete subsolver inventory/callback trace establishing whether any such route ran in this solve. No actual child activation, universal copy exclusion, or whole-solve inactivity is asserted.

The available loss account is thus an unchanged incumbent and unfinished borderline proof, permanent main original-shape exclusion, an explicit ordinary-copy depth guard, and unresolved residual work/whole-solve attribution. The node deficit is not attributed to random noise, the matching theorem, a particular heuristic, or execution conditions. No new source policy or experiment is proposed.

## All nine prospective metadata rows

The original formula selects pinned full-set names with `nbinvars+nintvars` in `{16,25,36}`, `nvars <= nbinvars+nintvars+1`, and `ncons <= 16`. `decision-audit/metadata-cohort-check.json` independently recomputes exactly the original nine names from retained metadata. This is a conservative metadata superset. A case may fail source count, domain, polynomial, ownership, resource or attainment checks. The declaration is not narrowed after these outcomes.

Times below are rounded CSV wall seconds. Objective and bound values are the reported scalar results, with B/C showing a changed bound explicitly.

| Instance | Both classes | Base → cand. time | Base → cand. nodes | Both objectives | Base → cand. bounds |
| --- | --- | --- | --- | ---: | --- |
| `autocorr_bern25-03` | solved | 0.03 → 0.03 | 1 → 1 | -92 | -92 → -92 |
| `autocorr_bern25-06` | solved | 38.73 → 39.08 | 16929 → 16929 | -960 | -960 → -960 |
| `autocorr_bern25-13` | limit | 60.09 → 60.08 | 650 → 627 | -7992 | -15170.6666666667 → -15255.6666666667 |
| `autocorr_bern25-19` | limit | 60.07 → 60.12 | 28 → 28 | -13388 | -49850 → -49850 |
| `autocorr_bern25-25` | limit | 60.13 → 60.12 | 15 → 15 | -6220 | -56264.8888888889 → -56264.8888888889 |
| `hadamard_4` | solved | 0.16 → 0.16 | 15 → 15 | 3 | 3 → 3 |
| `hadamard_5` | solved | 2.52 → 2.52 | 875 → 875 | 5 | 5 → 5 |
| `hadamard_6` | limit | 60.06 → 60.06 | 177 → 175 | 4 | 107.507179626971 → 107.507179626971 |
| `hmittelman` | solved | 0.03 → 0.03 | 1 → 1 | 13 | 13 → 13 |

The nine stay **five solved and four limited**. All five finished cases have unchanged objective, bound and nodes. The longer finished case `autocorr_bern25-06` takes raw 38.732725581969 → 39.082509084838 seconds at the same 16,929 nodes. Seven of nine semantic `(class,status,objective,bound,nodes)` tuples are unchanged. `autocorr_bern25-13` has a weaker MIN lower bound and 23 fewer nodes: its final gap changes from 0.473194 to 0.476129. The other three limited cases keep objective/bound; only `hadamard_6` changes nodes, by two. Their reference feasible values are respectively -8148, -14644, -10664 and 9; the MAX Hadamard6 reference bound is 25. These results retain unfinished proof quality rather than treating metadata membership as promised exact completion.

The raw artifact supplies final records, not source-admission/refusal traces or native activation counters. It proves neither admission nor absence of feature work for the nine. The ten existing constructed exact-option NL activations are separate local evidence and were not rerun. No native source census is newly performed or inferred from a Discopt census.

### Fundamental Hadamard count-domain barrier under the native consumer

This narrow read-only crosscheck reuses `matching-certificate/discopt/decision-opportunity-assessment.md` (SHA-256 `17d2c7f1747eef36e8e435e37019538b454f64484ec6c96670ebb8f9d03d9008`) and `count-domain-witness-review.json` (SHA-256 `7978150dcc1223aba5c42379f778a2b31d7b705a2f0f26f6a685f5c8e3617b51`). It applies the already-checked domain argument to the measured native consumer; it is not a new solver/probe, dense optimum proof or whole-feature requalification.

Native `count` (lines 282–314) requires an **original linear row** containing every Boolean coordinate exactly as a singleton, with uniform absolute coefficient, no carrier, and a normalized literal-count upper bound **K <= r+5**. The signed row determines fixed coordinate complements. This source authority is required before matching recovery/bounding; recognizing determinant coefficients does not supply it.

The original Hadamard NL inputs at orders 4, 5 and 6 have **16, 25 and 36 direct Boolean `[0,1]` coordinates**, a free continuous carrier, and the sole row **det(A)-z >= 0**, maximizing z. They are not hidden spin encodings. For every Boolean A, choose **z=det(A)**: the row holds at equality and the carrier is free. Hence projection onto A is the **entire Boolean cube**. Any fixed choice of complemented or uncomplemented literals also permits all **r²** literals to equal one, greater than **r+5 = 9, 10, 11**. No globally valid sparse full-count cap of the admitted form follows from this source. In particular the all-ones original matrix with z=0 is a simple feasible counterexample to the uncomplemented cap.

This domain argument is independent of the first actual native refusal, which is not recorded in the server artifacts. Earlier source/row/ownership checks may refuse first. It also does not claim dense Hadamard optima, verify the reference optima or prove that a representation change would admit any source. Equivalent representation alone cannot supply a false count premise. Constructed local certificates have an explicit sparse count row, so their successful NL round trips solve a different admitted domain. No count-guard removal, cap expansion, new dense-bound theory, heuristic reclassification or variant/run is proposed. The exact matching method remains within its stated source scope.

## Paired-limit solution and bound quality

All **801** cases limited in both arms are retained instance by instance in `decision-audit/raw-audit.json`, with original reference sense/primal/dual, minimization-normalized incumbents/bounds and comparison signs. **759** have a finite reference feasible value. Independent reconstruction exactly matches the harness summary:

| Measure | Base | Candidate |
| --- | ---: | ---: |
| Cases with an incumbent | 635 | 632 |
| Mean final gap | 0.645737702944 | 0.646515630902 |
| Mean primal gap to reference | 0.333032506949 | 0.336556719556 |
| Mean dual gap to reference | 0.510128831124 | 0.510046893906 |

Incumbents improve on **6**, worsen on **4**, agree on **625**, and are absent in both on **166** cases. Bounds improve on **67**, worsen on **90**, agree on **583**, and are absent in both on **61**. `nuclearvb`, `parabol5_2_4`, and `telecomsp_njlata` lose an incumbent present in the base; no incumbent becomes newly present. There is no bound present/missing transition. These availability changes contribute to comparisons and means rather than being hidden.

All comparisons first normalize to minimization: lower incumbents and higher bounds are better, and finite values are better than missing. The harness gap uses `abs(a-b)/max(abs(a),abs(b))`, zero within its tolerance and one for missing values or opposite signs. Primal/dual gaps compare against the best known feasible reference, not a proved optimum in every case. The mixed counts and means are retained without attributing every change to the matching certificate.

## Provenance and decision boundary

The baseline was measured October 24. According to `run.json`, the candidate ran October 27 from `20:07:53.082287` to `20:27:30.129249`, on the same named host with 48 workers and different per-instance worker assignments. This is not simultaneous paired measurement and does not identify the cause of the loss.

Root's immutable pre-judgment metrics snapshot is `decision-root-metrics-prejudgment.json`, SHA-256 `2cbd517874b56e0e84e5941ff471e3b775e9eb06d59fce644e0a7d0a97fea7e5`. It records full/common-finished CSV time ratios **1.0004133951743361** and **1.001115602963**. The prospective metadata-nine ratio is **1.0010723942638466**, against its frozen self-comparison **1.0000834275910302**. All nine individual results are reported above. This audit agrees with root's class/flip lists and binds the immutable snapshot, not the mutable root file that may later receive a final judgment.

No recommendation is made here. Root owns the final judgment after considering the retained borderline loss, source/copy limits, inherited correctness exceptions, all metadata-neighbor results, the sparse Hadamard domain barrier, paired-limit quality and maintenance cost. The feature remains off by default and the PR unmerged. `decision-investigation-receipt.json` binds the notes, raw scripts/outputs, source/domain inputs, immutable metrics and retained run files. The shared report editor owns incorporation.
