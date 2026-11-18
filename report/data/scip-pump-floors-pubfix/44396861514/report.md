## scip benchmark: `bd440a86baf7e5495a5dc0e7e52c5c056b5ba245` vs `bd440a86baf7e5495a5dc0e7e52c5c056b5ba245`

- Base: `bd440a86baf7e5495a5dc0e7e52c5c056b5ba245` = `bd440a86ba`, options `{'constraints/nonlinear/pumpfloors': 'FALSE'}`
- Candidate: `bd440a86baf7e5495a5dc0e7e52c5c056b5ba245` = `bd440a86ba`, options `{'constraints/nonlinear/pumpfloors': 'TRUE'}`
- Test set `affected/scip-pump-floors`: 9 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 3 | 3 |
| unverified | 0 | 0 |
| limit | 6 | 6 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 31.55 s → 26.16 s, ratio **0.835**
- Finished by both (3): 8.26 s → 4.39 s, ratio **0.581**
- Largest speedups: waterno2_03 (53.0 → 27.3 s), waterno2_02 (5.2 → 2.4 s), waterno2_01 (1.4 → 0.6 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 14.9, median 17.9, max 19.2 on 96 CPUs, from 3 samples; runnable processes min 16, median 21, max 22

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

6 instances, 6 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 5 |
| Mean final gap | 0.8207 | 0.4219 |
| Mean primal gap to reference | 0.0964 | 0.2252 |
| Mean dual gap to reference | 0.8093 | 0.2735 |

Candidate against base: incumbent better on 4, worse on 2, same on 0, missing in both on 0; bound better on 6, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 9 instances at 60 s (shift 1 s): 3 finished by both, 6 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.582 (band 0.018), nodes 0.580, LP iterations 0.582, seconds saved 29.2
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 6 (waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.576 on 9 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 9 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| waterno2_01 | solved | solved | 1.37 | 0.62 | 19.4566771862194 | 19.4566743237745 |
| waterno2_02 | solved | solved | 5.22 | 2.42 | 39.5709885681708 | 39.5710891022756 |
| waterno2_03 | solved | solved | 52.98 | 27.3 | 115.003819765424 | 115.003660005515 |
| waterno2_04 | limit | limit | 60.14 | 60.12 | 147.02146694243 | 146.091893121832 |
| waterno2_06 | limit | limit | 60.1 | 60.1 | 292.723592554314 | 289.424936629567 |
| waterno2_09 | limit | limit | 60.09 | 60.09 | 1009.87765073784 | 932.256335923552 |
| waterno2_12 | limit | limit | 60.14 | 60.1 | 2675.42410037253 | 2317.69445722739 |
| waterno2_18 | limit | limit | 60.09 | 60.1 | 5642.16380326928 | 7427.01095203966 |
| waterno2_24 | limit | limit | 60.12 | 60.15 | 9490.77549750889 | None |

</details>
