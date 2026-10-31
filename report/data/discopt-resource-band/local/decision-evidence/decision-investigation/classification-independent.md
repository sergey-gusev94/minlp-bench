# Discopt resource-band: independent classification and process audit

All 3218 raw classifications and every CSV scalar field agree. Both arms retain 604 reference-verified solved cases, one unverified infeasibility result and 1004 limits. There are no wrong/error cases, finished gains/losses, new process anomalies or actual-wall slowdowns exceeding both twice the baseline and five additional seconds. This audit makes no recommendation.

Run `40608927549` measures `828db79b1e0b181e4330ec4697c3dd2e53ff7137` against `8740242d1688072bd9b444cc106a5b2370ccad86` with `DISCOPT_RESOURCE_BAND=1`. The preserved metadata names `full`, 60 seconds, 48 workers pinned to CPUs 0–47, empty base options and the reused baseline run40441271447. The exact frozen binding `210d1b3a923f1fa93d3d750a4865cb14a37a7866b4e90d8f045f8b2edd33e080` and manifest `f7e7202b9266517bbb2b6b9064f8e62c95f28cb716f48f2fc1b6fdbff5dffba1` remain intact. External readiness may add dispatch/completion metadata. The declared official cohort remains empty; constructed activation inputs are separate local qualification.

The declaration readiness file acquired exactly three publication-only fields: publication_status=prepared, its declaration path, and existing_pr_requires_head_and_body_update=false. All earlier fields are unchanged. Its original frozen bytes, hash90c47e47…, remain in Git commit0dad40abd5b07dc0d8706b65ec9188f829a4fb65; the current hash is baef4974…. This explicit delta changes no source, approval, option, cohort or measurement. The JSON receipt records both hashes and exact fields.

Only pure scalar checker functions from measured Git object `e8843128c3c362e74ff9658ec190a2cfb4e2a9da:bench.py` were executed. The newer scheduling object was not used. The pinned reference CSV and full instance set are read from that measured object. All 1609 names have exactly one record per arm. The four preserved report files equal their downloaded copies byte for byte.

Raw records: [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl), SHA-256 `6e200c4da602af9bd365fc95fc845afa7a78edd9747802d60adffc23e4cb50a2`. [The JSON receipt](/home/sgusev/work/minlp-campaign/resource-band/discopt/decision-investigation/classification-independent.json) retains exact input hashes, raw anchors and all checks.

## Reference gate and baseline identity

There is no wrong or error case in either arm. The one unchanged unverified result is ball_mk4_15: infeasible, zero nodes, return code zero, not killed, and no objective or bound. The pinned reference has no primal value and finite dual58.828859, so it does not independently establish infeasibility. The unverified class must remain distinct from a reference-verified solve.

Unverified raw anchors: base [line 808](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:808); candidate [line 2394](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:2394).

All1609 reused base raw objects exactly equal the retained prior [count-forest raw records](/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl). Every base CSV field equals the first arm of the original frozen self-comparison. The original frozen self-run raw is not separately present locally; no equality claim is made about its independently measured second arm.

## Process outcomes

Each arm has1605 return-code-zero, non-killed records and the same four hard kills with return code−9. Numeric fields are finite when present; times are nonnegative and node counts are nonnegative integers. Optimal status has an objective and bound; infeasible status has no incumbent. No killed record is finished, and no reported bound cuts its incumbent beyond the measured scalar tolerance.

| Parsed status | Base | Candidate |
| --- | ---: | ---: |
| optimal | 598 | 598 |
| infeasible | 7 | 7 |
| feasible | 491 | 490 |
| time_limit | 509 | 510 |
| None | 4 | 4 |

| Killed instance | Actual wall, base → candidate | Raw anchors |
| --- | ---: | --- |
| acopf_caseactivsg70k_qcqp | 120.448518823 → 120.338522007 | [line 989](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:989) / [line 2636](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:2636) |
| parabol_p | 120.059882727 → 120.050150805 | [line 1433](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:1433) / [line 3084](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:3084) |
| watercontamination0202 | 124.407582444 → 124.291172683 | [line 1347](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:1347) / [line 3011](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:3011) |
| watercontamination0303 | 123.338069909 → 123.132535025 | [line 982](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:982) / [line 2626](/home/sgusev/work/minlp-campaign/downloads/40608927549/bench-40608927549/results.jsonl:2626) |

All four kill semantic tuples match both arms of the prior retained run: absent status, objective, bound, nodes, load time and solver time; return code−9; killed=true. Their actual elapsed times remain visible. All3210 non-killed records report discopt_version0.9.1.dev0 and milp_concurrent_cross0. Those markers do not establish an exact runtime source SHA.

## Finished flips and actual-wall scan

Every instance retains its classification. No finished flip or borderline flip exists. The severe-slowdown scan uses all1609 precise raw wall pairs, including killed and limited records, without replacing their times by60. No pair satisfies both candidate_wall>2*base_wall and candidate_wall−base_wall>5. Other elapsed-time increases and paired-limit quality remain the parent audit’s responsibility; this absence is not a zero-overhead, random-noise or causal claim.

The report artifacts do not contain point vectors, feature route, refusal trace or hook timing. Classification agreement is not an independent feasibility certificate for every point, nor an activation trace for this feature. No local activation or OFF-check runner was executed by this audit.

Reproduction: `python3 /home/sgusev/work/minlp-campaign/resource-band/discopt/decision-investigation/classification-independent.py`. The script refuses to overwrite its frozen JSON and Markdown receipts; use a fresh output destination to reproduce. Script SHA-256 `213962c36b698e493fce0f15a57d8c1cf88887154bacabf9a59cbd164e86d88a`. No solver, test, feature-source, remote/server or shared-report action was performed.
