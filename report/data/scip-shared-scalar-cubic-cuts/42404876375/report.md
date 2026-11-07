## scip benchmark: `cff7c170c8d467289b842c39394d66a2396fbbd4` vs `baseline`

- Base: `baseline` = `1f1bdda0b4`
- Candidate: `cff7c170c8d467289b842c39394d66a2396fbbd4` = `cff7c170c8`, options `{'separating/sharedscalar/enabled': 'TRUE'}`
- Test set `scip-shared-scalar-cubic-cuts-step2`: 6 instances, time limit 600 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 1 |
| unverified | 0 | 0 |
| limit | 4 | 5 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (1): steenbrf

### Time

- All instances (unfinished counted at 600 s): shifted geometric mean 394.14 s → 412.18 s, ratio **1.045**
- Finished by both (1): 48.58 s → 57.04 s, ratio **1.145**
- Largest speedups: none
- Largest slowdowns: waterno2_03 (48.6 → 57.0 s)

Shifted geometric means use a 10 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 2.9, median 10.2, max 10.9 on 96 CPUs, from 21 samples; runnable processes min 10, median 11, max 15

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

4 instances, 4 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 3 | 4 |
| Mean final gap | 0.2774 | 0.1998 |
| Mean primal gap to reference | 0.2500 | 0.0113 |
| Mean dual gap to reference | 0.2202 | 0.1966 |

Candidate against base: incumbent better on 1, worse on 0, same on 3, missing in both on 0; bound better on 4, worse on 0, same on 0, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 6 instances at 600 s (shift 10 s): 1 finished by both, 4 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 1 (steenbrf)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.144 (band 0.029), nodes 1.156, LP iterations 1.305, seconds saved -8.5
- Slowdowns over 2x costing more than 50 s: none
- Unfinished by both: materially better 3 (btest14, ex1252a, ex8_4_2), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.586 on 6 instances
- Without a paired result in this run: 4stufen, ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh, ann_peaks_tanh, arki0003, arki0018, autocorr_bern35-35fix, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-25, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, camcns, case_1scv2, chenery, chp_partload, cvxnonsep_psig40, densitymod, elec100, elec200, ex1226, ex1252, ex14_1_1, ex4_1_1, ex4_1_2, ex4_1_3, ex4_1_4, ex4_1_5, ex4_1_6, ex4_1_7, ex4_1_9, ex7_2_4, ex7_3_1, ex7_3_4, ex7_3_5, ex7_3_6, ex8_1_4, ex8_1_5, ex8_1_7, ex8_3_13, ex8_4_7, ex8_5_1, ex8_5_2, ex8_5_3, ex8_5_4, ex8_5_5, ex8_5_6, ex8_6_1, feedtray, fuzzy, gams02, gams04, gancns, ghg_1veh, ghg_2veh, ghg_3veh, hadamard_8, hadamard_9, hybriddynamic_var, ibs2, johnall, kan_peaks_h1_n5, kan_r3_h1_n9, korcns, launch, mathopt5_4, mathopt5_7, mathopt5_8, mbtd, mhw4d, milinfract, nvs04, nvs05, nvs08, nvs16, nvs20, nvs21, nvs22, oil, oil2, ortez, otpop, pooling_epa1, pooling_epa2, pooling_epa3, powerflow2383wpp, powerflow2736spp, pricing050, primary, rocket100, rocket200, rocket400, rocket50, saa_2, spring, st_e19, st_e35, st_e36, st_e38, st_e40, super3t, supplychainp1_053050, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, uselinear, wastepaper3, wastepaper4, wastepaper5, wastepaper6, water, waterno2_01, waterno2_02, waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24, waterx

### Outside A

- 0 instances at 600 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 6 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| beuster | limit | limit | 600.23 | 600.5 | None | 121841.650872282 |
| btest14 | limit | limit | 600.6 | 600.9 | -59.8174982378262 | -59.8174982378379 |
| ex1252a | limit | limit | 600.4 | 601.06 | 128893.740626662 | 128893.740626482 |
| ex8_4_2 | limit | limit | 601.96 | 601.81 | 0.48515158646921 | 0.485151586288306 |
| steenbrf | solved | limit | 527.21 | 600.35 | 282.678055446761 | 282.678055446747 |
| waterno2_03 | solved | solved | 48.58 | 57.04 | 115.003819765424 | 115.003980773753 |

</details>
