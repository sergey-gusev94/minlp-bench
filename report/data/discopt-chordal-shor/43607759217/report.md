## discopt benchmark: `205eb96f64de33955ac3ac455258c7b376035005` vs `8678f1e52ab40a7afca7fb988b44d27cc9e21989`

- Base: `8678f1e52ab40a7afca7fb988b44d27cc9e21989` = `8678f1e52a`, options `{'DISCOPT_CHORDAL_SHOR': '0'}`
- Candidate: `205eb96f64de33955ac3ac455258c7b376035005` = `205eb96f64`, options `{'DISCOPT_CHORDAL_SHOR': '1'}`
- Test set `discopt-chordal-shor-outside-step3`: 13 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 1 | 0 |
| unverified | 0 | 0 |
| limit | 12 | 13 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (1): crudeoil_pooling_ct2

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 590.67 s → 600.00 s, ratio **1.016**

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 12.6, median 21.3, max 35.5 on 96 CPUs, from 43 samples; runnable processes min 13, median 15, max 38

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

12 instances, 10 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 6 | 6 |
| Mean final gap | 0.7849 | 0.7849 |
| Mean primal gap to reference | 0.4000 | 0.4000 |
| Mean dual gap to reference | 0.5168 | 0.5166 |

Candidate against base: incumbent better on 0, worse on 0, same on 6, missing in both on 6; bound better on 5, worse on 2, same on 4, missing in both on 1.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 0 instances at 600 s (shift 10 s): 0 finished by both, 0 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: unknown on 0 instances
- Without a paired result in this run: powerflow0009p, powerflow0009r, powerflow0014p, powerflow0014r, powerflow0030p, powerflow0030r, powerflow0039p, powerflow0039r, powerflow0057p, powerflow0057r, powerflow0118p, powerflow0118r, powerflow0300p, powerflow0300r, powerflow2383wpp, powerflow2383wpr, powerflow2736spp, powerflow2736spr

### Outside A

- 13 instances at 600 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.016; finished by both unknown (band 0.010)
- Clear losses: crudeoil_pooling_ct2
- Gate overhead: at most 0.004 s on an instance, 0.005 s in total, 0.0001% of solve time; known on 13 of 13 instances; small cost: yes

<details><summary>All 13 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| blend480 | limit | limit | 600.51 | 600.5 | None | None |
| chain200 | limit | limit | 600.6 | 600.54 | 5.068917341793237 | 5.068917341793237 |
| chain50 | limit | limit | 600.42 | 600.46 | 5.072261493983515 | 5.072261493983513 |
| crudeoil_pooling_ct2 | solved | limit | 489.22 | 600.46 | 10245.829913986925 | None |
| ex6_2_11 | limit | limit | 600.51 | 600.54 | -2.6724077602097163e-06 | -2.6724077602097163e-06 |
| ex6_2_6 | limit | limit | 600.51 | 600.5 | -2.598576740231451e-06 | -2.598576740231451e-06 |
| hvb11 | limit | limit | 675.64 | 673.5 | None | None |
| johnall | limit | limit | 600.62 | 600.74 | -224.73016157309078 | -224.73016157309078 |
| mpbp_19 | limit | limit | 600.55 | 600.64 | None | None |
| mpbp_48 | limit | limit | 601.32 | 601.09 | None | None |
| rsyn0810m03m | limit | limit | 602.18 | 602.39 | 2722.4480051099445 | 2722.4480051099445 |
| sfacloc2_3_90 | limit | limit | 600.46 | 600.52 | None | None |
| sfacloc2_4_95 | limit | limit | 600.48 | 600.5 | None | None |

</details>
