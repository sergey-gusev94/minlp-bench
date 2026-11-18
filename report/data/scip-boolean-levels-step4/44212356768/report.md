## scip benchmark: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` vs `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a`

- Base: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` = `9d7add26a4`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'FALSE', 'randomization/randomseedshift': '1'}`
- Candidate: `9d7add26a46f62d1a037b7e8586c36efd1d4dd6a` = `9d7add26a4`, options `{'presolving/booleanlowreach/enabled': 'TRUE', 'presolving/booleanlowreach/levels': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-boolean-levels-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 1 |
| unverified | 0 | 0 |
| limit | 0 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 43.17 s → 43.02 s, ratio **0.997**
- Finished by both (1): 43.17 s → 43.02 s, ratio **0.997**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 1 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 6.0, median 6.4, max 6.8 on 96 CPUs, from 2 samples; runnable processes min 9, median 10, max 11

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 0 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: sporttournament08, sporttournament10, sporttournament12, sporttournament16, sporttournament18, sporttournament20, sporttournament22, sporttournament24, sporttournament26, sporttournament28, sporttournament30, sporttournament32, sporttournament34, sporttournament36, sporttournament38, sporttournament40, sporttournament42, sporttournament44

### Outside A

- 1 instances at 60 s, 1 finished by both
- Identity on nodes and LP iterations: 0 of 1 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 0.997; finished by both 0.997 (band 0.031)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| sssd20-08 | solved | solved | 43.17 | 43.02 | 469619.810060534 | 469619.810060534 |

</details>
