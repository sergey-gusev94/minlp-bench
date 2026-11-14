## discopt benchmark: `8678f1e52ab40a7afca7fb988b44d27cc9e21989` vs `8678f1e52ab40a7afca7fb988b44d27cc9e21989`

- Base: `8678f1e52ab40a7afca7fb988b44d27cc9e21989` = `8678f1e52a`, options `{'DISCOPT_CHORDAL_SHOR': '0'}`
- Candidate: `8678f1e52ab40a7afca7fb988b44d27cc9e21989` = `8678f1e52a`, options `{'DISCOPT_CHORDAL_SHOR': '0'}`
- Test set `discopt-chordal-shor-main-control`: 1 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

**No solve matched the feature name `chordal-shor`**, so its gate and activity are unmeasured. Give the SCIP plugin's name or the name in the marker lines.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 1 |
| unverified | 0 | 0 |
| limit | 1 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): crudeoil_pooling_ct2  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 600.00 s → 509.58 s, ratio **0.852**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 13.5, median 14.2, max 18.2 on 96 CPUs, from 21 samples; runnable processes min 14, median 15, max 17

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| crudeoil_pooling_ct2 | limit | solved | 600.43 | 509.58 | None | 10246.219956216675 |

</details>
