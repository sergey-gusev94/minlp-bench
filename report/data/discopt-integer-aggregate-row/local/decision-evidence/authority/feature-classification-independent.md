# Discopt integer aggregate row: independent classification and process audit

All 3218 classifications reproduce the preserved CSV and summary. Reference-verified solved cases rise 608→611; each arm also retains one unverified case, so finished counts rise 609→612. There are three finished gains, no losses, and zero wrong/error cases. The four killed-instance names are unchanged. No severe slowdown passes both elapsed-time thresholds. This receipt makes no recommendation.

Run `40623523333` binds exact candidate `32625d85c40617f7976871ee53bfb7a08f90db8b`, baseline `8740242d1688072bd9b444cc106a5b2370ccad86` and sole option `DISCOPT_INTEGER_AGGREGATE_ROW=1`. Its recorded harness is `255831890a6a446257916e8f9e2df039976a9456`; actual profile is full, 60 seconds, 24 workers, automatic cpus:null and 16000 MB. Every raw record explicitly has cpu:null. These markers describe the recorded automatic-placement profile; they do not prove physical affinity. The BASE is reused from actual origin 40616068911 under the same profile and harness. Origin run metadata records its finish at 2026-10-28T00:26:20.770985; the candidate ran 01:05–01:52 later that date. These are not simultaneous paired measurements.

Raw data: [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl), SHA-256 `ceeb511553ff07065eaadfea5f1fa82181dac3880e196ee381ce8ab830b43bb7`. There are 1609 names, one record per arm, matching the full set in the recorded Git object. The four preserved report files match downloaded bytes. [The JSON receipt](/home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/classification-independent.json) retains all inputs, archive hashes, scalar reference checks and raw anchors.

Predecision binding SHA-256 `aebc2f88a3141d1e6a07b88a63cfd56fdd5f0793eed4fdee5a7a1707c4d3a86a` and all separate preparation-role archive hashes match and remain unchanged. The source head, option and original 848-name exposure screen stay fixed. The operative 24-worker execution profile is recorded explicitly in run.json. No universal current-file-byte identity is inferred from the separate archived declaration and approved-ready roles.

## Recorded checker and actual origin identity

The audit loads bench.py directly from the Git object named by run.bench_commit, together with that revision's full set and reference checksum pin. It extracts only the pure scalar checker functions and their constants. It does not read or compare the current working bench.py. All 3218 classes and all summary counts/gain/loss/wrong lists agree, with no inherited or new wrong/error case to adjudicate.

All 1609 BASE raw objects exactly equal actual origin [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911/results.jsonl), SHA-256 `cd179d25056b2ce18cc1ac731e03d1534dd74cb8e5d4daec132b2e72bb3e71e5`. Base class, status, rounded time, objective, bound, gap and nodes also exactly match the origin CSV BASE fields. Origin metadata has base_reused_from:null: it is the actual measured 24-worker BASE sample. No comparison/rescore to historical 48-worker results or identity with the origin feature CAND arm is claimed.

The unchanged unverified case is ball_mk4_15: both arms report infeasible with rc=0, zero nodes and no incumbent/bound; the reference has no primal and finite dual 58.828859. It remains unverified under the recorded checker.

Unverified anchors: base [line 821](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:821); candidate [line 2417](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2417).

## Three finished gains

| Instance | Classes, base → candidate | Wall seconds, base → candidate | Nodes, base → candidate | Raw anchors |
| --- | --- | ---: | ---: | --- |
| `maxcsp-geo50-20-d4-75-36` | limit → solved; clear | 61.248663177 → 44.873690388 | 0 → 1 | [line 90](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:90) / [line 1697](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:1697) |
| `ortez` | limit → solved; borderline | 60.494436949 → 56.937088632 | 117 → 113 | [line 1428](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:1428) / [line 3036](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:3036) |
| `util` | limit → solved; borderline | 61.657767460 → 60.392366880 | 239 → 505 | [line 720](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:720) / [line 2330](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2330) |

The maxcsp gain finishes before 55 seconds. Ortez and util are borderline because their finished candidate arm exceeds 55 seconds. Util reports optimality after 60 seconds of wall time without a hard kill; the checker uses its reported status and reference tolerances, so the normal return remains solved. This audit does not replace its recorded time or claim an exact point certificate.

| Gain | Base objective / bound | Candidate objective / bound | Reference primal / dual |
| --- | ---: | ---: | ---: |
| `maxcsp-geo50-20-d4-75-36` | None / None | 0.0 / -1.007105427357608e-12 | -0.0 / 0.0 |
| `ortez` | -9532.039052964714 / -9564.043506574411 | -9532.039052964714 / -9532.039149088097 | -9532.039053 / -9532.039057 |
| `util` | 1000.7242316556276 / 999.553899046543 | 999.5787503299025 / 999.5538990471599 | 999.5787502 / 999.5787502 |

All six flip records have rc=0 and killed=false. Their scalar reference gates pass with the recorded tolerance 1e-6+1e-4*max(1,abs(reference)) in the proper objective sense. Gain records do not contain helper routes, interval certificates or returned point vectors; no feature-specific activation or cause is inferred.

## Process and elapsed-time checks

Each arm has 1605 rc=0/nonkilled records and four rc=−9/killed records. Times are finite and nonnegative when present; other numeric fields are finite, and node counts are integral and nonnegative. No nonkilled process has nonzero rc, no killed record is finished, optimal records have objective/bound, infeasible records have no incumbent, and no reported bound cuts its own incumbent beyond the scalar tolerance.

| Killed instance | Parsed status, base / candidate | Wall seconds, base → candidate | Raw anchors |
| --- | --- | ---: | --- |
| `acopf_caseactivsg70k_qcqp` | time_limit / time_limit | 120.264910818 → 120.239666898 | [line 966](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:966) / [line 2599](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2599) |
| `autocorr_bern30-30` | None / None | 120.028160894 → 120.033310209 | [line 681](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:681) / [line 2312](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2312) |
| `watercontamination0202` | None / None | 126.032740978 → 125.262399376 | [line 1322](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:1322) / [line 2956](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2956) |
| `watercontamination0303` | None / None | 124.708884349 → 124.686503654 | [line 955](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:955) / [line 2590](/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl:2590) |

Acopf_caseactivsg70k_qcqp retains a parsed time_limit status, nodes 0, load 40.094695422→40.283749195 seconds and solver 70.498638553→69.707094618 seconds before the process is killed. Both records correctly remain limited. A parsed-before-kill status with rc=−9 is not by itself a process inconsistency. The other three kills have null status/objective/bound/nodes/load/solver fields. Their actual walls remain visible rather than being called completed 60-second solves.

All 3210 nonkilled records report Discopt 0.9.1.dev0 and concurrent-cross 0. The two partially parsed killed records also carry those markers. Generic version text is not an exact runtime source SHA; run.json supplies the exact candidate/build binding.

The severe scan uses all 1609 precise actual wall pairs, including limits and kills, with candidate_wall>2*base_wall AND candidate_wall-base_wall>5 seconds. It finds no instance, without substituting 60 seconds for unfinished records. This does not mean every elapsed time is unchanged and attributes no overhead, timing noise or cause.

## Exposure screen and audit limits

The predeclared 848-member cohort is a conservative header exposure screen, not an admitted or activated source set. The existing declared source-only census records zero original recognitions; that is neither a runtime activation observation nor proof that no copied/reduced/rebuilt model was exposed. Local constructed activation/proof/qualification is separate and was not reopened. The scalar records do not establish feature work, zero cost or a mechanism for the three gains.

Reproduction command: `python3 /home/sgusev/work/minlp-campaign/integer-aggregate-row/discopt/decision-investigation/classification-independent.py`. The script loads only the recorded harness Git views and pure checker functions, never current working helpers. It refuses to overwrite receipts; reproduce into a fresh destination. Script SHA-256: `e8aef5bfb29f995f9df421214817b2928ca14701f5fa791afc63c3a6c57e52c5`. Independent reference_audit separately checked the classifications, actual-origin identity, process nuance, flips, elapsed-time gates and copied artifact hashes.

No solver, test, feature-source/proof, supplementary-control, remote/server, shared-report or prior-packet action was performed. Preparation archives and old decisions are untouched. Parent owns paired-limit quality and exposure interpretation; root owns metadata/CSV publication and final judgment. Future root metrics are not inputs to this receipt.
