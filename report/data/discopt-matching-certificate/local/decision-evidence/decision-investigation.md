# Discopt matching certificate: independent measurement investigation

Run `40598708912` compares exact candidate `1b79181049233acf46875e594eec0bf60dfce34c` with frozen Discopt `8740242d1688072bd9b444cc106a5b2370ccad86`. This investigation reads saved raw data, source excerpts and the existing qualification packet. It performs no solver run, test, source edit, parser/probe experiment, remote action or new variant search. Root's immutable predecision metrics are `decision-root-metrics-prejudgment.json`, SHA-256 `13523696ccd7ca6b72b849842092a369f3c4270e2b0d556cf0c797909fd675e3`.

There is no gained instance, one clear proof loss and one severe slowdown. Finished instances decrease from 605 to 604, including the same one unverified case. All nine prospective cohort names remain, with four solved and five limited in both arms. No new recorded correctness or process failure is found. The measured evidence fails the protocol's ON performance conditions; the unexplained adverse timings must remain visible.

## Full raw and process audit

`decision-raw-audit.py` independently reconstructs classifications from all 3,218 raw records and pinned MINLPLib reference data. It uses the harness's absolute tolerance `1e-6` and relative tolerance `1e-4`, normalized by objective sense. It imports no solver, harness or report calculator. `decision-context-audit.py` checks the exact metadata, all nine declarations, source-context excerpts and every saved paired-limit summary field.

Exactly 1,609 unique instances have one record per arm. Every class, status, objective, bound, node value and numerically rounded wall time agrees with the copied CSV. Every stored base CSV field matches baseline run `40441271447`. The independently reconstructed totals are 604/603 solved, one/one unverified, 1,004/1,005 limited and zero wrong/error in both arms. The unverified case is unchanged `ball_mk4_15`: both arms report infeasible, but the pinned reference has no primal bound or proof of infeasibility, so the harness does not label that result verified.

There are 1,605 return-code-zero records and four code-minus-nine hard kills per arm, with identical killed names: `acopf_caseactivsg70k_qcqp`, `parabol_p`, `watercontamination0202` and `watercontamination0303`. Each is correctly limited. All other recorded processes exit normally; no malformed scalar or unexpected return-code outcome is present. All 1,605 normally returned records in each arm report `DISCOPT_MILP_CONCURRENT_CROSS=0` and version `0.9.1.dev0`. Three tiny strict bound/incumbent inversions recur identically in both arms (`st_testgr1`, `st_miqp5`, `ex1265a`); all are within the published tolerance and create no new gate failure.

Metadata confirms the exact option `DISCOPT_MATCHING_CERTIFICATE=1`, empty base options, full/60 seconds/default 48 workers, CPUs 0–47 and 16,000 MB. Baseline reuse names `40441271447`, measured `2026-10-27T00:07:36.205065`; recipe is `c83b22f43a69`, host `dantzig.ecn.purdue.edu` and harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. The artifact contains neither returned point vectors nor full matching/refusal telemetry. This is an audit of the saved correctness gate, not a new feasibility proof for every returned point.

## Required loss and severe slowdown

| Instance | Base actual wall / nodes | Candidate actual wall / nodes | Objective and bound context |
| --- | ---: | ---: | --- |
| `smallinvDAXr5b100-110` | 54.79762 s / 23,224 | 61.06468 s / 22,642 | Same incumbent 39.1621418625; lower bound weakens from 39.1614547315 to 39.1559423784; optimal → feasible/limited |
| `m7_ar5_1` | 25.40506 s / 10,130 | 50.94377 s / 10,130 | Both optimal, with identical objective 106.4600060006 and lower bound 106.4551529696 |

The portfolio case is the sole lost completion and is outside the nine-name cohort. Its base finish is below 55 seconds, so it is a clear loss under the campaign's fixed borderline rule. Candidate adds 6.26706 seconds. The incumbent still agrees with the pinned reference feasible value within tolerance, but its lower bound is 0.00551235 weaker than base, leaving the proof incomplete. It is not an incumbent loss, a false optimality claim or a killed process. Raw base/candidate anchors are 405/2027.

The layout case is also outside the cohort and is the only pair exceeding **both** twice the base's actual wall time and five additional seconds. Its ratio is 2.0052610316 and added wall is 25.538712 seconds. The threshold is met strictly using raw times, not caused by CSV rounding. Solver time itself rises from 25.03930 to 50.15391 seconds; load time rises only from 0.00726 to 0.02379 seconds. Equal final objective, bound and node count establish an unchanged final tuple, not identical intermediate LPs, callbacks, relaxations or work. Raw anchors are 308/1932. The full 1,609-pair conjunction check finds no other severe case.

The bounded source check narrows what can be claimed. The hook sits before ordinary declared-box setup. If entered on the original `m7_ar5_1` model, its 112 variables and 269 rows fail the matching helper's initial 16–37-variable/1–16-row metadata gate. The original portfolio model has 31 variables and four rows, but 30 integer coordinates; it fails the permitted square count 16/25/36 before expression capture. Neither ordinary original source reaches matching-polynomial capture, sparse bounds or attainer search. These conclusions follow from pinned metadata, original NL headers and exact source `_metadata` lines 176–219, not a new probe.

That read-only fact does not time imports, refusal handling, subsequent ordinary solving or possible descendant invocations. An enabled route can import the feature before metadata refusal; no server trace apportions its cost. The admitted proof attempt has a two-second allowance and two-million-work budget, not a blanket 50 ms bound or a process-wide cost guarantee. No concrete implementation defect or significant simple fix is demonstrated. There is no separate-execution Discopt baseline-only control explaining these cases. Their causes remain unresolved, and neither may be excused as noise or assigned a unique system cause.

## Entire prospective cohort and missing benefit

The original nine-name list matches the copied premeasurement declaration byte for byte, SHA-256 `6a715131383ce0311cfabf6287e1835250f13b9aece99969c5af4539fa45f0d8`. Independently reconstructing the stated metadata screen over all 1,609 reference records yields exactly the same nine. Metadata membership is not source admission or activation evidence.

| Instance | Base wall / nodes | Candidate wall / nodes | Paired class and quality |
| --- | ---: | ---: | --- |
| `autocorr_bern25-03` | 1.11610 / 1 | 1.16594 / 1 | solved; same objective and bound |
| `autocorr_bern25-06` | 60.51270 / 8,296 | 60.51345 / 7,996 | limited; incumbent -960 unchanged, lower bound -2,216 → -2,312 |
| `autocorr_bern25-13` | 60.61105 / 95 | 60.66022 / 95 | limited; same objective and bound |
| `autocorr_bern25-19` | 60.65971 / 63 | 60.66214 / 63 | limited; same objective and bound |
| `autocorr_bern25-25` | 67.17520 / 3 | 67.37162 / 3 | limited; same objective and bound |
| `hadamard_4` | 1.31659 / 11 | 1.31620 / 11 | solved; same objective and bound |
| `hadamard_5` | 10.53075 / 3,829 | 10.53225 / 3,829 | solved; same objective and bound |
| `hadamard_6` | 60.77155 / 1,129 | 60.71556 / 1,105 | limited; same incumbent 9 and upper bound 215 |
| `hmittelman` | 1.21582 / 1 | 1.26618 / 1 | solved; same objective and bound |

All four cohort finishes have unchanged node counts. The five paired-limited incumbents agree; four bounds agree and one weakens. The root's separate protocol CSV calculation gives cohort ratio 1.0053991776 and common-finished ratio 1.0163388703. The small cohort does not support a broad timing or activation claim. No refusal is removed from it.

`decision-opportunity-assessment.md` records the bounded diagnosis requested by root. Existing census attempts return no certificate for all nine, without internal refusal reasons. The original Hadamards are genuine Boolean determinant models with a bare linear objective carrier, but **lack the independent full-count sparsity bound `K <= r+5`** required by this method. Their one row enforces the determinant/carrier relationship. The constructed activations also use linear carrier objectives and NL round trips, but add the missing count row. A representation-only change therefore does not bridge the mathematical domain gap. Feasible original values five and nine at orders five and six already exceed the sparse determinant bound three. Removing the count guard would be unsafe. No new source extension, cap search or dense determinant theory is justified here.

## Paired-limit quality and reference context

The independent raw calculation exactly matches every saved summary quality field. On 1,004 common-limit cases, 962 have a reference feasible value. Incumbents are present in 554/552 cases: six improve, ten worsen, 539 agree and 449 are absent in both. Bounds improve on 53, weaken on 54, agree on 627 and are absent in both on 270.

| Paired-limit mean | Base | Candidate |
| --- | ---: | ---: |
| Final primal/dual gap | 0.82452144 | 0.82605333 |
| Primal gap to reference | 0.47397614 | 0.47646300 |
| Dual gap to reference | 0.70447291 | 0.70440745 |

Final and primal quality worsen; dual quality improves slightly. Candidate loses the base incumbent on `autocorr_bern30-30`, `transswitch0039r` and `watertreatnd_flow`, and gains one on `hadamard_7`, for the net two-incumbent reduction. Material adverse values include minimization `cesam2cent` -163.65685 → -90.43187, maximization `rsyn0840m02m` 701.08879 → 428.53510 with a weaker upper bound, and `sporttournament34` 528 → 484 with upper bound 632 → 634. Improvements include `pooling_epa2` -4,468.81481 → -4,567.35581 and a new `hadamard_7` incumbent near 32. A better `ex1252` incumbent accompanies a weaker lower bound, illustrating that primal and dual changes need separate reporting. None of these names is in the nine-name cohort. Every changed incumbent/bound and its original sense is retained in the audit JSON; their causes are not inferred from metadata.

## Bounded conclusion

Root's independent protocol metrics give full finished 605→604, no gains, full ratio 1.0076876691 and common-finished ratio 1.0242253991. The negative completion count fails the ON performance conditions independently of timing ratios. The measured clear loss and severe slowdown remain unexplained causally; there is no basis to erase them, apply a baseline-control excuse or recommend ON. The evidence supports OFF under the protocol, with final state and wording owned by root. This investigation changes no default, ready record, PR, ledger or merge state.

No wrong mathematical optimum or source-policy bug is established. The original-nine domain check finds no simple, significant and safely justified representation correction that creates the missing sparsity authority. Existing constructed activations remain valid local speed-potential evidence for their admitted domain, not official original-corpus gains. Development has seen the corpus, each arm was measured once, base measurements were reused, and interactions with other features remain unmeasured. The user forbids merging.
