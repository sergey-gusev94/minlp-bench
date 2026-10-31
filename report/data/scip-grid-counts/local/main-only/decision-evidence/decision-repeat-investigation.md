# Native grid-count main-only repeat: raw and source investigation

Run `40551787665` measures `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee`, with only `presolving/gridcounts/enabled=TRUE` in the candidate. Initial run `40526309748` remains **USED** evidence for `fd6257cc8352f7ed0f103590f9a24d74f1de5227`. This investigation does not replace, invalidate or erase either measurement. The recommendation remains pending the separate baseline-only diagnostic `40555497107` and root's judgment. This note makes no default-on recommendation or noise/causation finding.

This is a bounded read-only artifact and source audit. No solver, build, test suite, timing experiment, server operation or feature/shared-report source edit was performed. The audit script writes only its own evidence files.

## Complete raw-record checks

`audit-repeat.py` reads all **3,218** JSONL records, requiring exactly one base and candidate record for each of **1,609** names. It imports the retained harness classifier only after checking that local `bench.py` bytes equal measured harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Every raw classification, status, objective, bound, node count and rounded wall time agrees with `instances.csv`; the class totals and gain/loss names agree with `summary.json`. All 1,609 reused base records are byte-value identical as parsed JSON objects to the initial grid run's base records. This is reuse, not a contemporaneous base repeat.

| Class | Base | Main-only candidate |
| --- | ---: | ---: |
| Solved | 796 | 799 |
| Limited | 801 | 798 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

The full-set shifted geometric mean ratio is **0.9869779357014739**, and the 794 common-finished cases have ratio **0.9937395775980725**. These reproduce root's independent calculation from rounded CSV, using a one-second shift and charging the 60-second limit to every unfinished, wrong or error arm. They are distinct from the unrounded harness-summary values.

The six declared clique models move from **two to six solved**. The four clear gains remain `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60`, and `graphpart_clique-70`. Every candidate cohort result is optimal, with matching objective/bound and zero nodes. All **12** base/candidate cohort tuples `(class,status,objective,bound,nodes)` equal the initial run's corresponding tuples. The affected-set ratio is **0.002374993098205909**; the rounded cohort times also equal those in the initial measurement. These results do not credit any off-target gain to grid mathematics.

Both arms retain the same five wrong names: `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, and `sepasequ_convent`. They retain the same seven error names: `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`, `batchs201210m`, `fuzzy`, and `wastewater12m2`. For all 12 names, the armwise semantic CSV tuples and raw `(rc,killed,status,objective,bound,nodes)` fields agree. Extracted error diagnostics agree as well; timing-bearing progress tails need not be identical. The error records retain the four reader `tanh` failures, `fuzzy`'s reader failure, and the two numerical LP errors. No new wrong or error classification appears. No instance exceeds both twice its base wall time and an additional five seconds in either the raw or rounded comparison.

## Every loss and the off-target gain

All three flips have a finished arm after 55 seconds and remain borderline under the protocol. Every base/candidate incumbent is unchanged. Times below are raw wall seconds rounded to six decimals, not solver-reported time.

| Instance | Base status / wall | Repeat status / wall | Base → repeat nodes | Repeat bound |
| --- | --- | --- | ---: | ---: |
| `crudeoil_lee2_09` | optimal / 59.874130 | time limit / 60.057407 | 204 → 146 | 102.647607564523 |
| `crudeoil_lee3_05` | optimal / 59.774875 | time limit / 60.064165 | 413 → 253 | 85.903516335253 |
| `p_ball_30b_5p_3d_m` | time limit / 60.043149 | optimal / 59.511980 | 11124 → 11498 | 8.218287544216 |

The crude-oil problems maximize. Their unchanged incumbents are 101.174566259022 and 85.4489133394566. Their open upper bounds give gaps **1.4350468953%** and **0.5292018478%**. The losses concern unfinished proofs, not worse reported incumbent values. The candidate completes 58 and 160 fewer nodes, reductions of **28.43%** and **38.74%**. These material work differences cannot be reduced to identical searches shifted by the final 0.183 and 0.289 wall seconds. The artifact does not identify their source.

Packing retains incumbent 8.218287544216 and closes its bound at 11,498 nodes; the reused base stops with bound zero at 11,124 nodes. The candidate's 374 additional nodes are **3.36%** of the base count. It finishes 0.531169 seconds earlier in wall time. This remains a borderline proof-completion gain, not an improved packing solution or an activation of the grid theorem in that main model.

The six focus records have return code zero and are not hard-killed. Reapplying the measured reference tolerances reproduces solved/limit, solved/limit and limit/solved. The small crude-oil and packing reference crossings remain within the unchanged classifier tolerance. The artifact contains no corresponding point vectors, so this check cannot independently certify those vectors.

For comparison only, the initial candidate's crude-oil records had 126 and 247 nodes and upper bounds 102.800238963156 and 85.903516335253. The main-only repeat has 146 and 253 nodes, with a tighter first upper bound and the same second bound. Both packing candidates finish at 11,498 nodes and the same objective/bound; the initial wall time was 59.918808 seconds. These are distinct source-policy measurements, not controlled repeats of one treatment. Their persistence does not show that copying, callback overhead or host variation caused the outcomes, and does not prove the scope change had no effect.

## Main-source and copied-instance scope

The final callback first reads the enabled switch, then refuses a private copied-plugin marker or positive public `SCIPgetSubscipDepth`. The marker is set in the target plugin's copy callback and is not a parameter. Thus copying `enabled=TRUE` cannot clear it. Public problem copying supplies the second signal when target plugins were independently installed. This exact seven-line delta has two independent approvals, including the required-model review, and its three eligible copy-route regressions and preserved main activation already passed. This investigation reruns none of those tests.

For the supported static solve, the main models also fail permanent original-source caps:

| Main input | Original sense | Original variables | Original constraints | Decisive refusal |
| --- | --- | ---: | ---: | --- |
| `crudeoil_lee2_09` | max | 2079 | 4827 | sense and both original-size caps |
| `crudeoil_lee3_05` | max | 1280 | 2786 | sense and both original-size caps |
| `p_ball_30b_5p_3d_m` | min | 195 | 249 | original-row cap |

The caps are 512 original variables and 129 original constraints. `SCIPgetNOrigVars` and `SCIPgetNOrigConss` read the original problem inventory, not the reduced transformed inventory. Ordinary transformed presolve cannot make these inputs enter the size contract later; the explicit `nrounds!=0` guard independently refuses nonzero presolve rounds. A restart can reenter round zero, but it retains the original inventory and therefore still fails these size caps. The companion `decision-repeat-source.md` supplies pinned source/lifecycle anchors and input hashes. No new solver census is claimed.

These main refusals occur before `memset`, the dynamic pair buffer, source recognition, count optimization, point checking and fixing. The main-only gate separately excludes supported ordinary copied/sub-SCIP invocations before those operations, including transformed MIN copies of MAX parents. Unlike the initially measured `fd6257` source, the final source therefore does not leave the old supported-copy activation gap. The policy is not an arbitrary external-provenance detector: a manually reconstructed depth-zero SCIP with independently included plugins is a main instance under its stated contract.

This excludes the optional grid mathematics and publication on the three main sources and supported copied routes. It does **not** establish zero callback, registration, branch, clock or compiler/layout overhead. Refusal returns `SCIP_DIDNOTRUN`; SCIP's one-counted-call setting does not imply one dispatch because that return does not increment its call counter. Automatic callback stack storage is also not quantified by this source audit. No retained main/subsolver invocation trace, per-node LP/NLP account or remaining-time budget history identifies the work difference behind the two losses.

## Provenance and pending judgment

The baseline is the reused October 24 measurement of `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This candidate ran on October 27 from 14:19:04.338975 to 14:38:36.941426 according to `run.json`, on the same named host with 48 workers; per-instance worker assignments differ. These are noncontemporaneous measurements, not evidence that a particular execution condition caused the flips. The prior baseline self-comparison also does not measure October 24-to-27 change.

The available conclusion is four clear cohort proof-completion gains plus three retained borderline off-target flips, with unchanged focus incumbents and source-level exclusion of the optional count certificate in those off-target main/copy contexts. Material node differences and whole-solve attribution remain unresolved. Separate baseline-only diagnostic `40555497107` was running when this note was requested; its evidence and root's final judgment are deliberately outside this note. No default recommendation follows here. Both grid measurements remain used, the feature remains off by default, and the PR remains unmerged.

`decision-repeat-audit.json` records every input hash, full classification check, focus raw line number and exact value. `decision-repeat-receipt.json` binds this note, its companion source audit, the audit script/output and retained run inputs. The shared report editor owns incorporation; this audit changes no shared report file.
