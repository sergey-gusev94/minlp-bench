## scip benchmark: `7e615452fd7a8dbb058a5487feb0422b56390cd5` vs `7e615452fd7a8dbb058a5487feb0422b56390cd5`

- Base: `7e615452fd7a8dbb058a5487feb0422b56390cd5` = `7e615452fd`, options `{'constraints/optionzonotopes/enabled': 'FALSE'}`
- Candidate: `7e615452fd7a8dbb058a5487feb0422b56390cd5` = `7e615452fd`, options `{'constraints/optionzonotopes/enabled': 'TRUE'}`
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

- All instances (unfinished counted at 60 s): shifted geometric mean 16.22 s → 9.07 s, ratio **0.584**
- Finished by both (23): 9.50 s → 4.83 s, ratio **0.555**
- Largest speedups: rsyn0830m03m (37.6 → 9.8 s), rsyn0810m02m (17.9 → 4.7 s), rsyn0830m02m (13.3 → 3.5 s), rsyn0805m03m (20.8 → 5.9 s), rsyn0810m03m (26.1 → 9.4 s), rsyn0810m04m (18.6 → 7.1 s), rsyn0820m02m (17.6 → 7.1 s), rsyn0820m04m (35.4 → 15.1 s)
- Largest slowdowns: product2 (3.8 → 5.5 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 9.1, median 15.7, max 18.5 on 96 CPUs, from 4 samples; runnable processes min 5, median 16.5, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.4348 | 0.4527 |
| Mean primal gap to reference | 0.0345 | 0.0569 |
| Mean dual gap to reference | 0.4197 | 0.4205 |

Candidate against base: incumbent better on 0, worse on 3, same on 3, missing in both on 0; bound better on 2, worse on 2, same on 2, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 32 instances at 60 s (shift 1 s): 23 finished by both, 6 unfinished by both
- Clear gains: 3 (rsyn0815m04m, rsyn0830m04m, rsyn0840m04m)
- Clear gains by family: rsyn 3; seconds saved on them: at least 128.4
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.555 (band 0.010), nodes 0.039, LP iterations 0.189, seconds saved 180.3
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.507 on 32 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 32 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| cecil_13 | limit | limit | 60.13 | 60.11 | -115656.499771307 | -115656.499768382 |
| hda | limit | limit | 60.05 | 60.1 | -5469.58920143451 | -4818.3636270775 |
| multiplants_mtg1a | limit | limit | 60.11 | 60.13 | 391.613370229193 | 385.927332585258 |
| multiplants_mtg1c | limit | limit | 60.11 | 60.06 | 667.414585821818 | 660.352239517298 |
| product2 | solved | solved | 3.82 | 5.52 | -2102.38931041979 | -2102.3893105902 |
| rsyn0805m | solved | solved | 1.27 | 0.97 | 1296.12062464823 | 1296.12073789121 |
| rsyn0805m02m | solved | solved | 12.83 | 7.98 | 2238.39587057582 | 2238.39618687313 |
| rsyn0805m03m | solved | solved | 20.79 | 5.92 | 3068.93198740616 | 3068.93214745588 |
| rsyn0805m04m | solved | solved | 15.34 | 8.27 | 7174.21965398679 | 7174.21994363688 |
| rsyn0810m | solved | solved | 1.62 | 0.72 | 1721.44771111128 | 1721.4477299621 |
| rsyn0810m02m | solved | solved | 17.86 | 4.67 | 1741.38743139729 | 1741.38758561874 |
| rsyn0810m03m | solved | solved | 26.06 | 9.39 | 2722.44920873512 | 2722.44930062685 |
| rsyn0810m04m | solved | solved | 18.6 | 7.08 | 6581.93602596216 | 6581.9358673644 |
| rsyn0815m | solved | solved | 3.27 | 1.37 | 1269.92567826096 | 1269.92580291116 |
| rsyn0815m02m | solved | solved | 13.34 | 7.49 | 1774.39752106822 | 1774.39794211995 |
| rsyn0815m03m | solved | solved | 21.25 | 9.98 | 2827.92638930501 | 2827.9270507778 |
| rsyn0815m04m | limit | solved | 60.1 | 19.35 | 3410.85520739434 | 3410.85510303784 |
| rsyn0820m | solved | solved | 2.73 | 1.77 | 1150.30125575202 | 1150.30142593785 |
| rsyn0820m02m | solved | solved | 17.6 | 7.13 | 1092.09137805492 | 1092.09156619722 |
| rsyn0820m03m | solved | solved | 26.36 | 13.54 | 2028.81268044901 | 2028.8127632842 |
| rsyn0820m04m | solved | solved | 35.43 | 15.15 | 2450.77343832208 | 2450.77265177749 |
| rsyn0830m | solved | solved | 2.87 | 2.32 | 510.07233535384 | 510.072520725205 |
| rsyn0830m02m | solved | solved | 13.34 | 3.52 | 730.507706701599 | 730.508447879083 |
| rsyn0830m03m | solved | solved | 37.57 | 9.83 | 1543.06119098915 | 1543.06115104865 |
| rsyn0830m04m | limit | solved | 60.1 | 16.54 | 2526.74628867497 | 2529.07568171216 |
| rsyn0840m | solved | solved | 4.03 | 3.12 | 325.554820976384 | 325.554815913059 |
| rsyn0840m02m | solved | solved | 10.69 | 6.68 | 734.985252312357 | 734.985313261424 |
| rsyn0840m03m | solved | solved | 14.89 | 8.93 | 2742.64708823332 | 2742.64656839599 |
| rsyn0840m04m | limit | solved | 60.09 | 15.68 | 2558.47552730691 | 2564.50337050651 |
| sepasequ_complex | limit | limit | 60.09 | 60.11 | 352.696377441997 | 352.696377441997 |
| super3t | limit | limit | 60.07 | 60.06 | -0.647239063209095 | -0.647239063209095 |
| synthes3 | solved | solved | 0.16 | 0.11 | 68.0097389712323 | 68.0097389701813 |

</details>
