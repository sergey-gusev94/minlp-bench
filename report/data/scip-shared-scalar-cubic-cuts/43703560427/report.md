## scip benchmark: `bb8e9a7d37569029d76619a07be70ebbbdb6965b` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `bb8e9a7d37569029d76619a07be70ebbbdb6965b` = `bb8e9a7d37`, options `{'separating/sharedscalar/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-shared-scalar-cubic-cuts-epoch3-step4`: 3 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 2 | 3 |
| unverified | 0 | 0 |
| limit | 1 | 0 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (1): waterno2_03  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 46.16 s → 44.84 s, ratio **0.972**
- Finished by both (2): 40.47 s → 40.74 s, ratio **1.006**
- Largest speedups: none
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 2 instances with an identical search, median 1.007, p10 1.003, p90 1.010 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 14.2, median 16.5, max 16.5 on 96 CPUs, from 3 samples; runnable processes min 16, median 20, max 21

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

None.

### Affected set A

- 1 instances at 60 s (shift 1 s): 0 finished by both, 0 unfinished by both
- Clear gains: 1 (waterno2_03)
- Clear gains by family: waterno 1; seconds saved on them: at least 5.7
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio unknown (band 0.010), nodes unknown, LP iterations unknown, seconds saved 0.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 0 (none), materially worse 0 (none); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.856 on 1 instances
- Without a paired result in this run: 4stufen, ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh, ann_peaks_tanh, arki0003, arki0018, autocorr_bern35-35fix, autocorr_bern40-30, autocorr_bern40-40, autocorr_bern45-23, autocorr_bern45-34, autocorr_bern45-45, autocorr_bern50-25, autocorr_bern50-38, autocorr_bern50-50, autocorr_bern55-28, autocorr_bern55-41, autocorr_bern55-55, autocorr_bern60-30, autocorr_bern60-45, autocorr_bern60-60, beuster, btest14, camcns, case_1scv2, chenery, chp_partload, cvxnonsep_psig40, densitymod, elec100, elec200, ex1226, ex1252, ex1252a, ex14_1_1, ex4_1_1, ex4_1_2, ex4_1_3, ex4_1_4, ex4_1_5, ex4_1_6, ex4_1_7, ex4_1_9, ex7_2_4, ex7_3_1, ex7_3_4, ex7_3_5, ex7_3_6, ex8_1_4, ex8_1_5, ex8_1_7, ex8_3_13, ex8_4_2, ex8_4_7, ex8_5_1, ex8_5_2, ex8_5_3, ex8_5_4, ex8_5_5, ex8_5_6, ex8_6_1, feedtray, fuzzy, gams02, gams04, gancns, ghg_1veh, ghg_2veh, ghg_3veh, hadamard_8, hadamard_9, hybriddynamic_var, ibs2, johnall, kan_peaks_h1_n5, kan_r3_h1_n9, korcns, launch, mathopt5_4, mathopt5_7, mathopt5_8, mbtd, mhw4d, milinfract, nvs04, nvs05, nvs08, nvs16, nvs20, nvs21, nvs22, oil, oil2, ortez, otpop, pooling_epa1, pooling_epa2, pooling_epa3, powerflow2383wpp, powerflow2736spp, pricing050, primary, rocket100, rocket200, rocket400, rocket50, saa_2, spring, st_e19, st_e35, st_e36, st_e38, st_e40, steenbrf, super3t, supplychainp1_053050, transswitch2383wpp, transswitch2383wpr, transswitch2736spp, transswitch2736spr, truck, uselinear, wastepaper3, wastepaper4, wastepaper5, wastepaper6, water, waterno2_01, waterno2_02, waterno2_04, waterno2_06, waterno2_09, waterno2_12, waterno2_18, waterno2_24, waterx

### Outside A

- 2 instances at 60 s, 2 finished by both
- Identity on nodes and LP iterations: 0 of 2 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.006; finished by both 1.006 (band 0.022)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0002% of solve time; known on 2 of 2 instances; small cost: yes

<details><summary>All 3 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| crudeoil_lee2_05 | solved | solved | 43.32 | 43.43 | 96.1698750040949 | 96.1698750040949 |
| rsyn0815m04hfsg | solved | solved | 37.81 | 38.21 | 3410.85525864203 | 3410.85525864203 |
| waterno2_03 | limit | solved | 60.14 | 54.28 | 115.004514447004 | 115.003856072294 |

</details>
