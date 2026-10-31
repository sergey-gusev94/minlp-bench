# Discopt binary count forest: independent classification and process audit

All 3218 scalar classifications match the preserved CSV and summary. Both arms have 604 solved, one unverified and 1004 limited instances, with zero wrong and zero error cases. Finished counts remain 605→605, with no finished-class gain or loss. The same four process kills occur in both arms. No new process-consistency issue appears. This receipt makes no recommendation.

Run `40593625949` binds candidate `a153e65970b4efbbc4879a59fcd1a76bfe98cc06` against baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, with `DISCOPT_BINARY_COUNT_FOREST=1`, the full 1609-instance set, 60 seconds and 48 workers. The baseline is reused from run 40441271447, measured on 2026-10-27T00:07:36.205065; the candidate ran later on 2026-10-27. The arms were not measured side by side. Predecision binding SHA-256 `408cd97b579a3392dcba8a46dd9ca5bd53e8d6db4d9f0fdb3c252a74961bb76c` and manifest SHA-256 `9c47f90afc3727e39bd85850df167727d810e6836e74828f0811e75b8dae26f1` are unchanged. Frozen packet hashes agree; readiness may add dispatch/completion metadata.

Raw data: [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl), SHA-256 `3029ed823b30dc4a59800f8d7e01edbc938b167a7f51ac1c48a96237f53945a2`. Every instance has exactly one record per arm, and all 1609 names match the frozen full set. The four preserved report files match the download byte for byte. [The JSON receipt](/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/decision-investigation/classification-independent.json) retains all input hashes, raw anchors and checks.

The pure classifier helpers from the run harness match the current local helpers by AST. The MINLPLib reference CSV matches its repository-pinned SHA-256. Reclassifying every raw record reproduces every CSV class and the summary counts, wrong list and empty gain/loss lists. Every instance has the same class in both arms.

## Reference gate and baseline identity

There is no wrong or error case to adjudicate, inherited or new. The sole unverified result in both arms is `ball_mk4_15`: infeasible, rc=0, nonkilled, zero nodes, absent objective and bound. The reference has no primal value and finite dual 58.828859, so it does not independently mark infeasibility. This remains unverified rather than reference-verified solved.

Raw anchors for that unchanged unverified case: base [line 808](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:808); candidate [line 2394](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:2394).

All 1609 base raw objects exactly equal those in the prior retained finite-energy-cover artifact [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40584616452/bench-40584616452/results.jsonl), SHA-256 `f97afe6bf9ea8c775414fcb6bed58efdf982d07e45ac4bac98e016c61dcc1e92`. Its run metadata also records reuse of 40441271447. All current base CSV fields—class, status, rounded wall time, objective, bound, gap and nodes—match the first arm of the frozen baseline self-comparison CSV. The original baseline raw file is not separately available locally; this is equality to retained reused-base objects. The independently measured second baseline self-comparison arm is not claimed identical.

## Process outcomes

Each arm has 1605 rc=0/nonkilled records and four rc=−9/killed records. Numeric fields are finite when present; times are nonnegative and node counts are nonnegative integers when present. No nonzero return code has a terminal solver status, no killed solve is finished, every optimal record has an objective and bound, and no infeasible record reports an incumbent. Reported bounds do not cut reported incumbents beyond the scalar tolerance. There are no reader, LP or other process errors in this run.

| Parsed status | Base | Candidate |
| --- | ---: | ---: |
| optimal | 598 | 598 |
| infeasible | 7 | 7 |
| feasible | 491 | 492 |
| time_limit | 509 | 508 |
| None | 4 | 4 |

The different feasible/time_limit status totals remain within the same limited classification and do not constitute finished-class flips. All 3210 nonkilled records retain `discopt_version=0.9.1.dev0` and `milp_concurrent_cross=0`. The generic version does not prove an exact runtime source SHA; the exact candidate/build binding comes from run.json.

| Killed instance | Wall seconds, base → candidate | Raw lines, base / candidate |
| --- | ---: | --- |
| `acopf_caseactivsg70k_qcqp` | 120.448518823 → 120.333701077 | [line 989](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:989) / [line 2635](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:2635) |
| `parabol_p` | 120.059882727 → 120.049827557 | [line 1433](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:1433) / [line 3085](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:3085) |
| `watercontamination0202` | 124.407582444 → 123.937966649 | [line 1347](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:1347) / [line 3010](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:3010) |
| `watercontamination0303` | 123.338069909 → 123.078461515 | [line 982](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:982) / [line 2626](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl:2626) |

All four kill tuples have absent status/objective/bound/nodes/load_time/solver_time and rc=−9 with killed=true; they correctly remain limited. These names and semantic tuples agree across both current arms and the prior retained artifact. Their actual wall values remain visible, rather than being interpreted as ordinary 60-second completed solves.

## Finished flips and severe slowdown scan

There are no finished flips, so no loss or borderline gain/loss instance needs classification review. The severe-slowdown scan used precise actual wall values on all 1609 pairs: `cand.wall>2*base.wall` and `cand.wall-base.wall>5 seconds`. It found no instance. This scan did not replace limited or killed wall values with 60 seconds. It makes no timing-noise, overhead or feature-cause claim.

Existing qualification is reused without executing its runners: clique32, clique64 and st_test1 each record optimality at zero nodes with exact_search provenance and the binary-count-forest route; nvs03/nvs04/nvs06/nvs08/nvs10 each retain two baseline and two disabled-candidate records with identical status/objective/bound/nodes. Both final review receipts remain bound to a153. These local qualifications are separate from the scalar benchmark records, which do not establish activation.

Reproduction command: `python3 /home/sgusev/work/minlp-campaign/binary-count-forest/discopt/decision-investigation/classification-independent.py`. The script reads local `git show e8843128c3c362e74ff9658ec190a2cfb4e2a9da:bench.py` and executes only pure fnum/tol/classify/gap helpers. It creates new receipts and refuses to overwrite them; use a fresh evidence destination to reproduce. Script SHA-256: `a370ab79cddf1ebef208a2837f816738a4d3a8dbebcf0bd144296d7d0619529c`. All input and artifact-copy hashes are recorded in the JSON.

Independent agent reference_audit separately checked all classifications, process fields, kills, unverified status, exact retained-base identity and artifact copies. No solver, test, feature-source, remote/server or shared-report action was performed. Source policy was not reopened. Parent owns paired-limit quality and cohort interpretation; root owns metadata/CSV publication and final judgment. No future root metric snapshot is an input here.
