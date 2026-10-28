# Discopt assignment flow: independent classification and process audit

All 3218 classifications match the preserved CSV and summary. Both arms retain 604 solved, one unverified and 1004 limited instances, with zero wrong and zero error cases. Finished counts remain 605→605, with no per-instance class change or finished gain/loss. Process kills fall from four to three; the changed instance remains limited. No new process anomaly appears. This receipt makes no recommendation.

Run `40604050344` binds candidate `799ba42248d473407090c14c63677e9044035be9` against baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, with `DISCOPT_ASSIGNMENT_FLOW=1`, the full 1609-instance set, a 60-second limit and 48 workers. Baseline data are reused from 40441271447, measured on 2026-10-27T00:07:36.205065; the candidate ran 20:28–20:51 later that day. These are not simultaneous paired measurements. Predecision binding SHA-256 `90f20c0c6e459801402fc9995c2cb4dcaefa741c22aaf90b9a38b8e6350f76d5` and manifest SHA-256 `520b6b047b0d249d881f2e32d113d2f563fd03a1dc07274a67763e7bcea1362c` remain unchanged. Manifest, cohort and measured source/options match the frozen binding. Readiness metadata changes are recorded separately below.

The declaration ready snapshot changed from prebound SHA c4e897809a63fae7f8500c4ce5b84f762d7187d5e116e9b580106dbd63c4c7a8 to SHA 37f4a369c4be85fbf3e5578693f0dd61c5231487b4522ec0c64852059b86d87a. The latter is exactly the approved live-ready file hash already bound before measurement. The live-ready file now also records dispatch/completion metadata. Candidate, baseline, options and cohort are unchanged. This audit records the refresh without rewriting either snapshot or the predecision binding.

The original official cohort is empty and remains empty. Constructed activation evidence stays separate from the official set, and no source proof or local qualification was reopened for this audit.

Raw artifact: [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl), SHA-256 `5e602d74f05b6471db6eb544c27f09f912d0dc6245f287cab60c53a0e293e05a`. There is exactly one record per name/arm for all 1609 frozen full-set names. All four preserved report files match the download byte for byte. [The JSON receipt](/home/sgusev/work/minlp-campaign/assignment-flow/discopt/decision-investigation/classification-independent.json) records input hashes and raw anchors.

The pure classifier helpers from the run harness match the current local helpers by AST. Pinned MINLPLib reference data match the repository hash. Reclassification reproduces every CSV class, summary count, empty wrong list and empty gain/loss list. There is no inherited or new wrong/error case to adjudicate.

The sole unverified instance is ball_mk4_15 in both arms: infeasible with rc=0, nonkilled, zero nodes and absent objective/bound. Its reference has no primal value and finite dual 58.828859, so external infeasibility is not marked. The unchanged class remains unverified rather than reference-verified solved.

Unverified raw anchors: base [line 808](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:808); candidate [line 2394](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:2394).

All 1609 baseline raw objects exactly equal the reused-base objects retained in the prior binary-count-forest artifact [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl), SHA-256 `3029ed823b30dc4a59800f8d7e01edbc938b167a7f51ac1c48a96237f53945a2`. All current base CSV fields—class, status, rounded time, objective, bound, gap and nodes—also match the first frozen 40441271447 self-comparison arm. Original baseline raw is not separately available locally; the raw identity claim is to retained reused-base objects. No equality is claimed for the independently measured second self-comparison arm.

## Process outcomes

The baseline has 1605 rc=0/nonkilled records and four rc=−9/killed records. The candidate has 1606 rc=0/nonkilled records and three rc=−9/killed records. Numeric fields are finite when present; load/solver/wall times are nonnegative and node counts are nonnegative integers. No nonzero return code has a terminal status, no killed solve is finished, optimal records have objective and bound, and infeasible records have no incumbent. No reported bound cuts its reported incumbent beyond the scalar tolerance.

| Parsed status | Base | Candidate |
| --- | ---: | ---: |
| optimal | 598 | 598 |
| infeasible | 7 | 7 |
| feasible | 491 | 489 |
| time_limit | 509 | 512 |
| None | 4 | 3 |

Feasible and time_limit statuses remain within the limited class. All 3211 nonkilled records report discopt_version=0.9.1.dev0 and milp_concurrent_cross=0. Those generic markers do not prove an exact source SHA; the validated run/build metadata supplies the source binding.

| Instance killed in at least one arm | Status / class, base → candidate | Wall seconds, base → candidate | Raw anchors |
| --- | --- | ---: | --- |
| `acopf_caseactivsg70k_qcqp` | None/limit → None/limit | 120.448518823 → 120.334501944 | [line 989](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:989) / [line 2637](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:2637) |
| `parabol_p` | None/limit → None/limit | 120.059882727 → 120.056339442 | [line 1433](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:1433) / [line 3084](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:3084) |
| `watercontamination0202` | None/limit → time_limit/limit | 124.407582444 → 68.421329126 | [line 1347](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:1347) / [line 2946](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:2946) |
| `watercontamination0303` | None/limit → None/limit | 123.338069909 → 123.277122440 | [line 982](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:982) / [line 2626](/home/sgusev/work/minlp-campaign/downloads/40604050344/bench-40604050344/results.jsonl:2626) |

Watercontamination0202 changes from a hard kill to a normal rc=0 time_limit return: candidate objective/bound remain absent, nodes 0, load 5.582817878 seconds, solver 61.140293906 seconds and wall 68.421329126 seconds. Both arms are limited, so this is not a finished gain. The three shared kills have absent terminal status/objective/bound/nodes/load/solver time and rc=−9/killed=true; their semantic fields agree. There is no new killed instance. Actual wall values remain visible without treating them as completed 60-second solves.

## Finished flips and severe slowdown check

There are no finished flips, including borderline flips. The scan used precise actual wall values on every one of 1609 pairs, including limits and kills: candidate_wall>2*base_wall AND candidate_wall-base_wall>5 seconds. It found no instance. No limited or killed wall value was replaced with 60 seconds for this check. This is not an assertion that all elapsed times are unchanged, and it attributes no timing noise, overhead, activation or cause.

Reproduction command: `python3 /home/sgusev/work/minlp-campaign/assignment-flow/discopt/decision-investigation/classification-independent.py`. The script reads local `git show e8843128c3c362e74ff9658ec190a2cfb4e2a9da:bench.py` and executes only pure fnum/tol/classify/gap helpers. It refuses to overwrite receipts; reproduce into a fresh evidence destination. Script SHA-256: `d568c6e67c368f2e9eb52d73ec02928f05816725813055878df782963315eacc`. All inputs and preserved-copy hashes are in the JSON.

Independent reference_audit separately checked classifications, process outcomes, the changed kill, retained-baseline identity and artifact copies. No solver, test, feature-source/proof, remote/server or shared-report action was performed. Source policy was not reopened. Parent owns paired-limit quality and source-opportunity metadata; root owns metadata publication and final judgment. No future root metric snapshot is an input here.
