## scip benchmark: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` vs `32a2dd86eb2a0c0723d800300ad0c7e88682e314`

- Base: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` = `32a2dd86eb`, options `{'constraints/optionzonotopes/enabled': 'FALSE'}`
- Candidate: `32a2dd86eb2a0c0723d800300ad0c7e88682e314` = `32a2dd86eb`, options `{'constraints/optionzonotopes/enabled': 'TRUE'}`
- Test set `affected/scip-option-zonotopes`: 32 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 23 | 26 |
| unverified | 0 | 0 |
| limit | 9 | 6 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): rsyn0815m04m, rsyn0830m04m, rsyn0840m04m  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 16.21 s → 9.22 s, ratio **0.594**
- Finished by both (23): 9.49 s → 4.98 s, ratio **0.570**
- Largest speedups: rsyn0830m03m (37.7 → 8.3 s), rsyn0810m02m (17.9 → 4.4 s), rsyn0820m02m (17.5 → 4.4 s), rsyn0810m04m (18.6 → 5.7 s), rsyn0805m03m (20.7 → 6.5 s), rsyn0810m03m (26.3 → 8.4 s), rsyn0830m02m (13.3 → 4.9 s), rsyn0805m04m (15.2 → 5.9 s)
- Largest slowdowns: rsyn0805m (1.3 → 1.7 s), rsyn0840m03m (14.9 → 16.6 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 6.8, median 15.2, max 17.8 on 96 CPUs, from 3 samples; runnable processes min 9, median 20, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.4348 | 0.4569 |
| Mean primal gap to reference | 0.0345 | 0.0553 |
| Mean dual gap to reference | 0.4197 | 0.4255 |

Candidate against base: incumbent better on 0, worse on 2, same on 4, missing in both on 0; bound better on 0, worse on 4, same on 2, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 32 instances at 60 s (shift 1 s): 23 finished by both, 6 unfinished by both
- Clear gains: 3 (rsyn0815m04m, rsyn0830m04m, rsyn0840m04m)
- Clear gains by family: rsyn 3; seconds saved on them: at least 125.5
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.570 (band 0.010), nodes 0.037, LP iterations 0.191, seconds saved 167.8
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.525 on 32 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 32 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| cecil_13 | limit | limit | 60.12 | 60.15 | -115656.499771307 | -115656.499774229 |
| hda | limit | limit | 60.1 | 60.09 | -5469.58920143451 | -4818.36362502361 |
| multiplants_mtg1a | limit | limit | 60.11 | 60.13 | 391.613370229193 | 391.613370260218 |
| multiplants_mtg1c | limit | limit | 60.12 | 60.07 | 667.414585821818 | 656.896121803532 |
| product2 | solved | solved | 3.87 | 4.07 | -2102.38931041979 | -2102.3893104198 |
| rsyn0805m | solved | solved | 1.27 | 1.67 | 1296.12062464823 | 1296.12066326998 |
| rsyn0805m02m | solved | solved | 12.63 | 4.93 | 2238.39587057582 | 2238.39593225051 |
| rsyn0805m03m | solved | solved | 20.74 | 6.47 | 3068.93198740616 | 3068.93220993897 |
| rsyn0805m04m | solved | solved | 15.24 | 5.88 | 7174.21965398679 | 7174.21996684388 |
| rsyn0810m | solved | solved | 1.57 | 0.72 | 1721.44771111128 | 1721.44772991898 |
| rsyn0810m02m | solved | solved | 17.9 | 4.42 | 1741.38743139729 | 1741.38759583414 |
| rsyn0810m03m | solved | solved | 26.26 | 8.43 | 2722.44920873512 | 2722.44875535964 |
| rsyn0810m04m | solved | solved | 18.65 | 5.68 | 6581.93602596216 | 6581.9361176785 |
| rsyn0815m | solved | solved | 3.27 | 2.07 | 1269.92567826096 | 1269.92583090413 |
| rsyn0815m02m | solved | solved | 13.45 | 7.98 | 1774.39752106822 | 1774.39789643653 |
| rsyn0815m03m | solved | solved | 21.24 | 16.64 | 2827.92638930501 | 2827.92668177655 |
| rsyn0815m04m | limit | solved | 60.1 | 9.93 | 3410.85520739434 | 3410.85566188262 |
| rsyn0820m | solved | solved | 2.72 | 2.12 | 1150.30125575202 | 1150.30122623538 |
| rsyn0820m02m | solved | solved | 17.55 | 4.37 | 1092.09137805492 | 1092.09181049136 |
| rsyn0820m03m | solved | solved | 26.21 | 18.45 | 2028.81268044901 | 2028.81268141875 |
| rsyn0820m04m | solved | solved | 35.48 | 17.85 | 2450.77343832208 | 2450.77306886251 |
| rsyn0830m | solved | solved | 2.87 | 2.12 | 510.07233535384 | 510.07257648887 |
| rsyn0830m02m | solved | solved | 13.34 | 4.92 | 730.507706701599 | 730.508223844928 |
| rsyn0830m03m | solved | solved | 37.67 | 8.32 | 1543.06119098915 | 1543.06130753297 |
| rsyn0830m04m | limit | solved | 60.1 | 14.53 | 2526.50429931648 | 2529.07577013681 |
| rsyn0840m | solved | solved | 4.02 | 2.57 | 325.554820976384 | 325.554927945947 |
| rsyn0840m02m | solved | solved | 10.58 | 7.38 | 734.985252312357 | 734.985184558117 |
| rsyn0840m03m | solved | solved | 14.94 | 16.64 | 2742.64708823332 | 2742.64625820394 |
| rsyn0840m04m | limit | solved | 60.09 | 30.05 | 2558.47552730691 | 2564.50360249313 |
| sepasequ_complex | limit | limit | 60.11 | 60.11 | 352.696377441997 | 352.696377441997 |
| super3t | limit | limit | 60.1 | 60.05 | -0.647239063209095 | -0.647239063209095 |
| synthes3 | solved | solved | 0.16 | 0.11 | 68.0097389712323 | 68.0097389701813 |

</details>
