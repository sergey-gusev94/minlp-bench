## discopt benchmark: `8ecaef42f0b68530cb4968173facfb9d92f4339e` vs `8ecaef42f0b68530cb4968173facfb9d92f4339e`

- Base: `8ecaef42f0b68530cb4968173facfb9d92f4339e` = `8ecaef42f0`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '0'}`
- Candidate: `8ecaef42f0b68530cb4968173facfb9d92f4339e` = `8ecaef42f0`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '1'}`
- Test set `affected/discopt-composite-envelopes`: 305 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 48 | 51 |
| unverified | 0 | 0 |
| limit | 257 | 254 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 3, candidate 3

Finished only by the candidate (3): kriging_peaks-red030, kriging_peaks-red050, kriging_peaks-red100  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 40.60 s → 40.18 s, ratio **0.990**
- Finished by both (48): 4.36 s → 4.36 s, ratio **1.000**
- Largest speedups: ex1226 (5.0 → 4.1 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 29 instances with an identical search, median 1.000, p10 0.951, p90 1.025 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 4.7, median 27.1, max 27.4 on 96 CPUs, from 48 samples; runnable processes min 6, median 28, max 29

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

254 instances, 246 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 93 | 93 |
| Mean final gap | 0.8879 | 0.8738 |
| Mean primal gap to reference | 0.6479 | 0.6480 |
| Mean dual gap to reference | 0.8141 | 0.7983 |

Candidate against base: incumbent better on 0, worse on 1, same on 92, missing in both on 161; bound better on 18, worse on 8, same on 93, missing in both on 135.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 305 instances at 60 s (shift 1 s): 48 finished by both, 254 unfinished by both
- Clear gains: 3 (kriging_peaks-red030, kriging_peaks-red050, kriging_peaks-red100)
- Clear gains by family: kriging 3; seconds saved on them: at least 107.6
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.000 (band 0.010), nodes 1.000, LP iterations unknown, seconds saved -0.7
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 9 (chain50, ex6_2_11, ex8_5_4, kriging_peaks-full010, kriging_peaks-full020, kriging_peaks-red010, kriging_peaks-red020, kriging_peaks-red200, procurement1mot), materially worse 4 (chain100, chain200, chain400, ex6_2_6); better where the feature did not act, not counted: ann_compressor_exp, optmass
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 40 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 305 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| acopf_case1354pegase_qcqp | limit | limit | 63.5 | 63.4 | None | None |
| acopf_case13659pegase_qcqp | limit | limit | 76.01 | 74.66 | None | None |
| acopf_case6468rte_qcqp | limit | limit | 69.66 | 69.97 | None | None |
| acopf_case6515rte_qcqp | limit | limit | 70.36 | 70.22 | None | None |
| acopf_case9241pegase_qcqp | limit | limit | 71.51 | 71.52 | None | None |
| acopf_caseactivsg25k_qcqp | limit | limit | 82.27 | 82.68 | None | None |
| acopf_caseactivsg70k_qcqp | limit | limit | 120.32 | 120.28 | None | None |
| ann_compressor_exp | limit | limit | 62.0 | 60.54 | 22331.90063735418 | 22331.90063735418 |
| ann_cumene_exp | limit | limit | 59.59 | 58.89 | None | None |
| ann_fermentation_exp | limit | limit | 60.39 | 60.39 | -99.9366329224737 | -99.9366329224737 |
| ann_peaks_exp | limit | limit | 65.45 | 64.5 | -6.563039251006586 | -6.563039251006586 |
| arki0002 | limit | limit | 62.8 | 62.66 | 1.040408697075291 | 1.040408697075291 |
| arki0003 | limit | limit | 63.2 | 63.1 | None | None |
| arki0005 | limit | limit | 61.4 | 62.16 | None | None |
| arki0006 | limit | limit | 61.74 | 61.85 | None | None |
| arki0009 | limit | limit | 60.49 | 60.65 | None | None |
| arki0011 | limit | limit | 62.9 | 64.5 | None | None |
| arki0012 | limit | limit | 64.29 | 63.35 | None | None |
| arki0013 | limit | limit | 62.69 | 63.66 | None | None |
| arki0014 | limit | limit | 64.05 | 62.24 | None | None |
| arki0015 | limit | limit | 63.44 | 63.4 | -269.17175714618287 | -269.17175714618287 |
| arki0016 | limit | limit | 64.8 | 64.63 | None | None |
| arki0017 | limit | limit | 62.65 | 62.6 | -121.83307611724949 | -121.83307611724949 |
| arki0018 | limit | limit | 63.51 | 63.4 | None | None |
| arki0019 | limit | limit | 61.1 | 60.9 | -17.545327790627248 | -17.545327790627248 |
| arki0020 | limit | limit | 62.19 | 62.09 | -41.074954358885485 | -41.07495435775509 |
| arki0021 | limit | limit | 61.8 | 61.74 | -72.58210091300674 | -72.58210091300674 |
| autocorr_bern20-15 | limit | limit | 60.7 | 60.7 | -5871.999999999094 | -5871.999999999094 |
| autocorr_bern25-13 | limit | limit | 60.7 | 60.64 | -7955.999999999092 | -7955.999999999092 |
| autocorr_bern35-09 | solved | solved | 2.42 | 2.37 | -5108.0 | -5108.0 |
| autocorr_bern45-34 | limit | limit | 61.3 | 61.5 | None | None |
| autocorr_bern45-45 | limit | limit | 61.6 | 61.45 | None | None |
| autocorr_bern50-38 | limit | limit | 61.95 | 61.8 | None | None |
| autocorr_bern50-50 | limit | limit | 61.89 | 62.14 | None | None |
| autocorr_bern55-28 | limit | limit | 61.7 | 61.65 | None | None |
| autocorr_bern55-41 | limit | limit | 61.95 | 62.05 | None | None |
| autocorr_bern55-55 | limit | limit | 62.4 | 62.1 | None | None |
| autocorr_bern60-08 | solved | solved | 3.17 | 3.17 | -6792.0 | -6792.0 |
| autocorr_bern60-30 | limit | limit | 61.94 | 61.65 | None | None |
| autocorr_bern60-45 | limit | limit | 62.09 | 62.4 | None | None |
| autocorr_bern60-60 | limit | limit | 62.75 | 63.45 | None | None |
| btest14 | limit | limit | 60.5 | 60.75 | -59.81738780443839 | -59.81738780443839 |
| camcns | solved | solved | 63.01 | 63.7 | 0.0 | 0.0 |
| celar6-sub0 | limit | limit | 62.24 | 62.15 | None | None |
| cesam2log | limit | limit | 60.95 | 60.6 | 0.5079603685900559 | 0.5079603685900571 |
| chain100 | limit | limit | 60.55 | 60.45 | 5.069784610739009 | 5.0697846107432705 |
| chain200 | limit | limit | 60.47 | 60.44 | 5.068917341944 | 5.068917341794966 |
| chain400 | limit | limit | 60.64 | 60.59 | 5.068621695044866 | 5.068621695044866 |
| chain50 | limit | limit | 60.39 | 60.61 | 5.072261493983079 | 5.072261493983074 |
| chenery | limit | limit | 60.55 | 60.49 | -1058.9198556296938 | -1058.9198556296938 |
| chimera_mgw-c16-2031-01 | limit | limit | 62.71 | 62.89 | 1802.0 | 1802.0 |
| chimera_mgw-c16-2031-02 | limit | limit | 62.65 | 62.7 | 1815.0 | 1815.0 |
| chimera_rfr-01 | limit | limit | 63.55 | 63.24 | 1103.3999999999967 | 1103.3999999999967 |
| chimera_rfr-02 | limit | limit | 63.25 | 63.45 | 1059.2999999999965 | 1059.2999999999965 |
| chp_partload | limit | limit | 63.14 | 63.1 | None | None |
| chp_shorttermplan2d | limit | limit | 62.4 | 61.49 | None | None |
| color_lab2_4x0 | limit | limit | 62.37 | 63.25 | None | None |
| color_lab6b_4x20 | limit | limit | 43.07 | 42.82 | 13.849999999999795 | 13.849999999999795 |
| cont6-qq | limit | limit | 68.46 | 68.2 | None | None |
| contvar | limit | limit | 60.6 | 60.6 | 809149.8278593492 | 809149.827859349 |
| crudeoil_pooling_dt3 | limit | limit | 62.04 | 61.59 | None | None |
| cvxnonsep_nsig40r | limit | limit | 60.39 | 60.5 | 133.96133088978695 | 133.96133088978698 |
| densitymod | limit | limit | 77.42 | 78.21 | None | None |
| dtoc5 | limit | limit | 67.61 | 67.71 | None | None |
| edgecross24-057 | limit | limit | 63.14 | 63.65 | None | None |
| eg_all_s | limit | limit | 62.3 | 62.32 | None | None |
| eg_disc2_s | limit | limit | 62.45 | 62.15 | None | None |
| eg_disc_s | limit | limit | 62.07 | 62.29 | None | None |
| eg_int_s | limit | limit | 64.75 | 62.39 | None | None |
| eigena2 | limit | limit | 61.69 | 62.64 | None | None |
| elec100 | limit | limit | 62.45 | 62.14 | None | None |
| elec200 | limit | limit | 62.04 | 62.1 | None | None |
| elec50 | limit | limit | 42.12 | 42.82 | 1055.1823147262983 | 1055.1823147262983 |
| ex1226 | solved | solved | 5.02 | 4.07 | -17.0 | -17.0 |
| ex14_1_8 | solved | solved | 0.82 | 0.87 | 2.636360137762324e-08 | 2.636360137762324e-08 |
| ex14_1_9 | solved | solved | 1.32 | 1.32 | 2.0000051117584363e-11 | 2.0000051117584363e-11 |
| ex4_1_1 | solved | solved | 0.71 | 0.72 | -7.487312364902364 | -7.487312364902364 |
| ex4_1_2 | solved | solved | 7.48 | 7.42 | -663.5000966104997 | -663.5000966104997 |
| ex4_1_3 | solved | solved | 0.71 | 0.87 | -443.6717047411248 | -443.6717047411248 |
| ex4_1_4 | solved | solved | 0.66 | 0.67 | 0.0 | 0.0 |
| ex4_1_6 | solved | solved | 0.66 | 0.71 | 6.999999999999659 | 6.999999999999659 |
| ex4_1_7 | solved | solved | 0.66 | 0.66 | -7.5 | -7.5 |
| ex4_1_9 | solved | solved | 0.87 | 0.87 | -5.508013266590986 | -5.508013266590986 |
| ex6_1_2 | solved | solved | 5.42 | 5.47 | -0.03246375011334744 | -0.03246375011334744 |
| ex6_1_4 | solved | solved | 35.71 | 35.21 | -0.29454128777853106 | -0.29454128777853106 |
| ex6_2_10 | limit | limit | 60.39 | 60.4 | -3.051976125781755 | -3.051976125781755 |
| ex6_2_11 | limit | limit | 60.4 | 60.4 | -2.6724077602097163e-06 | -2.6724077602097163e-06 |
| ex6_2_12 | limit | limit | 60.39 | 60.45 | 0.2891947484708116 | 0.2891947484708116 |
| ex6_2_13 | limit | limit | 60.45 | 60.4 | -0.21620943687699035 | -0.21620943687699035 |
| ex6_2_14 | limit | limit | 60.54 | 60.64 | -0.6953579346244906 | -0.6953579346244906 |
| ex6_2_5 | limit | limit | 60.35 | 60.44 | -70.75207783344229 | -70.75207783344229 |
| ex6_2_6 | limit | limit | 60.45 | 60.55 | -2.598576740231451e-06 | -2.598576740231451e-06 |
| ex6_2_7 | limit | limit | 60.54 | 60.45 | -0.1608476154633709 | -0.1608476154633709 |
| ex6_2_8 | limit | limit | 60.49 | 60.5 | -0.027006348844854866 | -0.027006348844854866 |
| ex6_2_9 | limit | limit | 60.44 | 60.4 | -0.034066184115995934 | -0.034066184115995934 |
| ex8_1_1 | solved | solved | 1.27 | 1.17 | -2.0218067966601336 | -2.0218067966601336 |
| ex8_3_13 | limit | limit | 60.49 | 60.49 | -43.08947808173801 | -43.08947808173801 |
| ex8_4_4 | limit | limit | 60.45 | 60.4 | 0.21245983869021426 | 0.21245983869021426 |
| ex8_4_6 | limit | limit | 60.4 | 60.5 | 0.001104978992713875 | 0.001104978992713875 |
| ex8_4_8_bnd | limit | limit | 60.49 | 60.4 | 3.3218473141067753 | 3.3218473141067753 |
| ex8_5_1 | limit | limit | 60.46 | 60.45 | -4.071768659186237e-07 | -4.071768659186237e-07 |
| ex8_5_2 | limit | limit | 60.44 | 60.39 | -1.1503960173353533e-08 | -1.1503960173353533e-08 |
| ex8_5_3 | solved | solved | 38.02 | 37.46 | -0.004135429927368928 | -0.004135429927368928 |
| ex8_5_4 | limit | limit | 58.89 | 60.4 | -0.0004251471008509533 | -0.00042514710085161944 |
| ex8_5_5 | limit | limit | 60.39 | 60.41 | -0.010753342732513271 | -0.010753342732513271 |
| ex8_5_6 | limit | limit | 60.45 | 60.44 | -0.001167372150404744 | -0.0011673721504051882 |
| faclay60 | limit | limit | 70.86 | 69.91 | None | None |
| faclay70 | limit | limit | 69.6 | 64.54 | None | None |
| faclay75 | limit | limit | 68.01 | 68.31 | None | None |
| faclay80 | limit | limit | 72.66 | 72.11 | None | None |
| feedtray | limit | limit | 60.44 | 60.5 | -13.405997706203038 | -13.405997719378298 |
| filter | solved | solved | 0.77 | 0.77 | 8685.277077053193 | 8685.277077053193 |
| gabriel08 | limit | limit | 62.1 | 62.95 | None | None |
| gabriel10 | limit | limit | 64.75 | 64.7 | None | None |
| gams01 | limit | limit | 60.89 | 60.8 | 26319.380914352703 | 26319.380914352703 |
| gams03 | limit | limit | 62.5 | 62.45 | None | None |
| gams04 | limit | limit | 64.95 | 65.65 | None | None |
| gams05 | limit | limit | 61.85 | 61.95 | None | None |
| gancns | limit | limit | 75.77 | 77.47 | None | None |
| gasoil400 | limit | limit | 64.6 | 64.5 | None | None |
| ghg_1veh | limit | limit | 61.55 | 61.75 | 7.781634903327429 | 7.781634903327428 |
| ghg_2veh | limit | limit | 67.05 | 64.0 | 7.770904567641153 | 7.7709045676411534 |
| ghg_3veh | limit | limit | 75.01 | 66.85 | None | None |
| gilbert | limit | limit | 60.75 | 60.8 | 482.0272994968233 | 482.0272994968233 |
| glider100 | limit | limit | 104.0 | 106.06 | None | None |
| glider200 | limit | limit | 61.85 | 61.25 | -1248.8094261992496 | -1248.8094261992496 |
| glider400 | limit | limit | 61.3 | 61.7 | None | None |
| glider50 | limit | limit | 64.6 | 64.49 | None | None |
| hadamard_8 | limit | limit | 62.89 | 64.4 | None | None |
| hadamard_9 | limit | limit | 72.87 | 72.96 | None | None |
| hda | limit | limit | 60.79 | 61.15 | None | None |
| heatexch_gen1 | limit | limit | 61.59 | 61.81 | 154895.93297657184 | 154895.93297657184 |
| heatexch_gen2 | limit | limit | 65.0 | 65.05 | 635838.8464301969 | 635838.8464301969 |
| heatexch_gen3 | limit | limit | 60.79 | 63.3 | 346607.64775340166 | 346607.64775340166 |
| heatexch_trigen | limit | limit | 60.49 | 60.5 | None | None |
| hs62 | limit | limit | 60.44 | 60.45 | -26272.514487318287 | -26272.514487318287 |
| hvycrash | limit | limit | 58.29 | 58.09 | None | None |
| ibs2 | limit | limit | 62.45 | 64.35 | None | None |
| ising2_5-300_5555 | limit | limit | 62.55 | 62.4 | 8557730.0 | 8557730.0 |
| johnall | limit | limit | 60.64 | 60.74 | -224.73016157309078 | -224.73016157309078 |
| junkturn | limit | limit | 76.72 | 76.77 | None | None |
| kan_peaks_h1_n2_g24 | limit | limit | 87.18 | 82.13 | None | None |
| kan_peaks_h1_n2_g3 | solved | solved | 30.76 | 31.11 | -3.724299952695981 | -3.724299952695981 |
| kan_peaks_h1_n5 | limit | limit | 60.79 | 64.85 | None | None |
| kan_r3_h1_n3 | limit | limit | 61.54 | 61.11 | 407.46712238225604 | 407.46712238225604 |
| kan_r3_h1_n4 | limit | limit | 60.89 | 62.15 | None | None |
| kan_r3_h1_n5 | limit | limit | 63.01 | 61.35 | None | None |
| kan_r3_h1_n9 | limit | limit | 60.94 | 60.9 | None | None |
| kan_r5_h1_n3 | limit | limit | 61.19 | 60.94 | -143.4195732515439 | -143.4195732515439 |
| kan_r5_h1_n5 | limit | limit | 64.6 | 63.55 | None | None |
| kan_r5_h1_n8 | limit | limit | 60.79 | 60.8 | None | None |
| kissing2 | limit | limit | 61.5 | 61.55 | 107.84207068273729 | 109.80058739291877 |
| kriging_peaks-full010 | limit | limit | 60.39 | 60.4 | 0.29112078217353565 | 0.29112078217353565 |
| kriging_peaks-full020 | limit | limit | 60.4 | 60.44 | 0.37242853656128677 | 0.37242853656128677 |
| kriging_peaks-full030 | limit | limit | 60.65 | 60.45 | -1.5865879183085898 | -1.5865879183085898 |
| kriging_peaks-full050 | limit | limit | 60.44 | 61.19 | -1.1565899100085189 | -1.1565899100085189 |
| kriging_peaks-full100 | limit | limit | 61.35 | 61.29 | -2.6375123815247377 | -2.637512381524737 |
| kriging_peaks-full200 | limit | limit | 60.65 | 60.64 | -3.8901988035880724 | -3.8901988035880204 |
| kriging_peaks-full500 | limit | limit | 17.09 | 17.19 | -2.3333235913673414 | -2.3333235913673414 |
| kriging_peaks-red010 | limit | limit | 60.69 | 60.54 | 0.29112078215570436 | 0.2911207821735342 |
| kriging_peaks-red020 | limit | limit | 60.9 | 61.55 | 0.37242853656136 | 0.3724285365612836 |
| kriging_peaks-red030 | limit | solved | 60.75 | 8.07 | -1.586587919173125 | -1.5865879183085931 |
| kriging_peaks-red050 | limit | solved | 61.14 | 26.5 | -1.1565899117997962 | -1.156589910008526 |
| kriging_peaks-red100 | limit | solved | 60.49 | 37.87 | -2.637512381524613 | -2.637512381524761 |
| kriging_peaks-red200 | limit | limit | 62.8 | 60.55 | -3.8901988037156134 | -3.8901988035880826 |
| kriging_peaks-red500 | limit | limit | 62.4 | 60.89 | -4.927978686051985 | -4.927978685952789 |
| launch | solved | solved | 8.88 | 8.93 | 2257.7975608214465 | 2257.7975608214465 |
| mathopt5_4 | solved | solved | 0.71 | 0.87 | 2.295767684783203e-20 | 2.295767684783203e-20 |
| mathopt5_7 | solved | solved | 0.66 | 0.71 | -4.436728338451456 | -4.436728338451456 |
| mathopt5_8 | solved | solved | 0.71 | 0.71 | -0.6860722798102259 | -0.6860722798102259 |
| maxcsp-ehi-85-297-12 | limit | limit | 62.65 | 62.45 | None | None |
| maxcsp-ehi-85-297-36 | limit | limit | 62.64 | 62.54 | None | None |
| maxcsp-ehi-85-297-71 | limit | limit | 62.39 | 62.4 | None | None |
| maxcsp-ehi-90-315-70 | limit | limit | 62.64 | 62.49 | None | None |
| maxcsp-geo50-20-d4-75-36 | solved | solved | 46.23 | 46.32 | 0.0 | 0.0 |
| mbtd | limit | limit | 65.0 | 67.96 | None | None |
| meanvar-orl400_05_e_7 | limit | limit | 62.55 | 62.59 | None | None |
| meanvar-orl400_05_e_8 | limit | limit | 62.81 | 62.75 | None | None |
| methanol400 | limit | limit | 38.97 | 39.31 | 0.009022292360887519 | 0.009022292360887519 |
| milinfract | limit | limit | 64.91 | 66.0 | None | None |
| minlphi | solved | solved | 1.47 | 1.52 | 582.2361420612223 | 582.2361420612223 |
| nuclear104 | limit | limit | 63.65 | 63.55 | None | None |
| nuclear10a | limit | limit | 62.56 | 62.55 | None | None |
| nuclear10b | limit | limit | 63.55 | 63.5 | None | None |
| nvs01 | solved | solved | 2.52 | 2.42 | 12.46966882156821 | 12.46966882156821 |
| nvs08 | solved | solved | 1.47 | 1.42 | 23.449727356690495 | 23.449727356690495 |
| nvs09 | solved | solved | 0.66 | 0.61 | -43.1343369180353 | -43.1343369180353 |
| nvs20 | solved | solved | 3.42 | 3.37 | 230.9221652227349 | 230.9221652227349 |
| oil | limit | limit | 60.65 | 61.19 | None | None |
| oil2 | limit | limit | 61.39 | 61.25 | -0.7332599957961405 | -0.7332599957961405 |
| optcdeg2 | limit | limit | 72.21 | 71.91 | None | None |
| optmass | limit | limit | 64.1 | 65.26 | None | None |
| parabol5_2_2 | limit | limit | 63.16 | 63.35 | None | None |
| parabol5_2_3 | limit | limit | 63.18 | 63.29 | None | None |
| parabol5_2_4 | limit | limit | 68.1 | 68.51 | None | None |
| parabol_p | limit | limit | 116.57 | 115.42 | None | None |
| pb302035 | limit | limit | 63.45 | 63.6 | None | None |
| pb302055 | limit | limit | 63.79 | 63.64 | None | None |
| pb302075 | limit | limit | 63.8 | 63.7 | None | None |
| pb302095 | limit | limit | 63.45 | 63.5 | None | None |
| pb351535 | limit | limit | 63.9 | 63.85 | None | None |
| pb351555 | limit | limit | 64.15 | 64.0 | None | None |
| pb351575 | limit | limit | 62.81 | 63.05 | None | None |
| pb351595 | limit | limit | 64.4 | 63.84 | None | None |
| pedigree_ex1058 | limit | limit | 7.32 | 7.27 | -21944.87 | -21944.87 |
| pedigree_sim2000 | limit | limit | 37.86 | 38.32 | -9820.97 | -9820.97 |
| pedigree_sim400 | solved | solved | 11.13 | 11.13 | -2588.21 | -2588.21 |
| pedigree_sp_top5_200 | limit | limit | 5.02 | 5.02 | -23176.19 | -23176.19 |
| pooling_sppa9pq | limit | limit | 60.89 | 60.89 | None | None |
| pooling_sppa9stp | limit | limit | 60.94 | 60.85 | None | None |
| pooling_sppa9tp | limit | limit | 60.84 | 60.9 | None | None |
| pooling_sppb0pq | limit | limit | 61.0 | 60.8 | None | None |
| pooling_sppb0stp | limit | limit | 60.84 | 60.84 | None | None |
| pooling_sppb0tp | limit | limit | 60.74 | 60.79 | None | None |
| pooling_sppb2pq | limit | limit | 61.39 | 61.35 | None | None |
| pooling_sppb2stp | limit | limit | 61.74 | 61.34 | None | None |
| pooling_sppb2tp | limit | limit | 61.34 | 61.45 | None | None |
| pooling_sppb5pq | limit | limit | 66.5 | 66.26 | None | None |
| pooling_sppb5stp | limit | limit | 64.1 | 64.25 | None | None |
| pooling_sppb5tp | limit | limit | 67.41 | 66.4 | None | None |
| pooling_sppc0pq | limit | limit | 61.3 | 61.55 | None | None |
| pooling_sppc0stp | limit | limit | 62.05 | 62.14 | None | None |
| pooling_sppc0tp | limit | limit | 61.44 | 61.35 | None | None |
| pooling_sppc1pq | limit | limit | 64.55 | 64.55 | None | None |
| pooling_sppc1stp | limit | limit | 63.1 | 63.05 | None | None |
| pooling_sppc1tp | limit | limit | 65.15 | 65.1 | None | None |
| pooling_sppc3pq | limit | limit | 67.86 | 67.96 | None | None |
| pooling_sppc3stp | limit | limit | 64.7 | 64.8 | None | None |
| pooling_sppc3tp | limit | limit | 71.42 | 71.31 | None | None |
| portfol_classical200_2 | limit | limit | 66.2 | 65.75 | -0.09614296801160498 | -0.09614296801160498 |
| portfol_robust200_03 | limit | limit | 71.85 | 74.13 | 0.0 | 0.0 |
| portfol_shortfall200_05 | limit | limit | 61.15 | 61.09 | None | None |
| powerflow2383wpp | limit | limit | 64.15 | 65.25 | None | None |
| powerflow2383wpr | limit | limit | 64.45 | 64.65 | None | None |
| powerflow2736spp | limit | limit | 64.9 | 65.45 | None | None |
| powerflow2736spr | limit | limit | 64.9 | 65.45 | None | None |
| pricing050 | limit | limit | 60.39 | 60.46 | -1813.829078533791 | -1813.829078533791 |
| primary | limit | limit | 60.54 | 61.0 | None | None |
| procurement1large | limit | limit | 73.07 | 73.86 | None | None |
| procurement1mot | limit | limit | 60.71 | 60.79 | 251.7498846421454 | 251.7498846421454 |
| qap | limit | limit | 64.71 | 63.8 | 399796.0 | 399796.0 |
| qapw | limit | limit | 61.35 | 61.55 | None | None |
| qspp_0_13_0_1_10_1 | solved | solved | 4.47 | 4.37 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 6.92 | 7.02 | 1363.0 | 1363.0 |
| qspp_0_15_0_1_10_1 | solved | solved | 10.53 | 10.48 | 1551.0 | 1551.0 |
| radar-2000-10-a-6_lat_7 | limit | limit | 64.27 | 64.45 | None | None |
| rocket100 | limit | limit | 71.97 | 68.36 | -1.0128320035997942 | -1.0128320035997942 |
| rocket200 | limit | limit | 70.76 | 70.61 | -1.0128356872556656 | -1.0128356872556656 |
| rocket400 | limit | limit | 64.9 | 65.6 | -1.0128314921125794 | -1.0128314921125794 |
| rocket50 | limit | limit | 61.55 | 60.8 | -1.012816473647298 | -1.012816473647298 |
| saa_2 | limit | limit | 61.09 | 61.14 | None | None |
| sjup2 | limit | limit | 61.54 | 61.64 | None | None |
| sonet22v5 | solved | solved | 1.72 | 1.77 | -22984.0 | -22984.0 |
| sonet23v4 | solved | solved | 7.07 | 7.07 | -22747.5 | -22747.5 |
| sporttournament38 | solved | solved | 10.93 | 10.93 | 682.0 | 682.0 |
| sporttournament40 | solved | solved | 23.75 | 24.0 | 746.0 | 746.0 |
| spring | solved | solved | 4.37 | 4.17 | 0.846245666552353 | 0.846245666552353 |
| sssd08-04 | solved | solved | 2.07 | 2.12 | 182022.57030374135 | 182022.57030374135 |
| sssd12-05 | solved | solved | 5.57 | 5.62 | 281408.63530134974 | 281408.63530134974 |
| sssd15-04 | solved | solved | 2.92 | 2.97 | 205054.4585341852 | 205054.4585341852 |
| sssd15-06 | solved | solved | 24.4 | 24.35 | 539635.4697073713 | 539635.4697073713 |
| sssd15-08 | limit | limit | 60.85 | 60.94 | 562617.8818161167 | 562617.8818161167 |
| sssd16-07 | limit | limit | 60.8 | 60.89 | 417188.8104898391 | 417188.8104898391 |
| sssd18-06 | solved | solved | 17.14 | 17.39 | 397992.2950749714 | 397992.2950749714 |
| sssd18-08 | limit | limit | 60.69 | 60.8 | 832795.585217598 | 832795.585217598 |
| sssd20-04 | solved | solved | 5.17 | 5.32 | 347691.4104877149 | 347691.4104877149 |
| sssd20-08 | limit | limit | 60.69 | 60.75 | 469654.898806092 | 469654.898806092 |
| sssd22-08 | limit | limit | 60.74 | 60.75 | 508728.0450423225 | 508728.0450423225 |
| sssd25-04 | solved | solved | 4.12 | 4.17 | 300176.5636688836 | 300176.5636688836 |
| sssd25-08 | limit | limit | 60.79 | 60.74 | 472094.4241856856 | 472094.4241856856 |
| st_e04 | solved | solved | 1.72 | 1.62 | 5194.86624423498 | 5194.86624423498 |
| st_e19 | solved | solved | 0.72 | 0.71 | -118.70485977249062 | -118.70485977249062 |
| super3t | limit | limit | 61.95 | 61.94 | None | None |
| supplychainp1_053050 | limit | limit | 64.05 | 64.2 | None | None |
| t1000 | solved | solved | 42.62 | 43.52 | -9.072946547949232e-07 | -9.072946547949232e-07 |
| telecomsp_metro | limit | limit | 62.55 | 62.1 | None | None |
| telecomsp_njlata | limit | limit | 62.25 | 62.3 | None | None |
| telecomsp_nor_sun | limit | limit | 75.97 | 75.61 | None | None |
| telecomsp_pacbell | limit | limit | 64.31 | 61.49 | None | None |
| topopt-cantilever_60x40_50 | limit | limit | 63.5 | 63.75 | None | None |
| topopt-mbb_60x40_50 | limit | limit | 63.7 | 63.55 | None | None |
| torsion100 | limit | limit | 61.14 | 61.65 | None | None |
| torsion25 | limit | limit | 62.65 | 62.64 | -0.41751072894889046 | -0.4175107273431933 |
| torsion50 | limit | limit | 61.6 | 62.55 | None | None |
| torsion75 | limit | limit | 61.34 | 61.25 | None | None |
| trainf | limit | limit | 69.16 | 63.95 | 2.7663927227257723 | 2.7663927227257723 |
| transswitch2383wpp | limit | limit | 63.25 | 63.0 | None | None |
| transswitch2383wpr | limit | limit | 62.14 | 62.13 | None | None |
| transswitch2736spp | limit | limit | 63.9 | 63.85 | None | None |
| transswitch2736spr | limit | limit | 62.64 | 62.94 | None | None |
| truck | limit | limit | 60.8 | 60.79 | None | None |
| unitcommit_200_0_5_mod_7 | limit | limit | 64.85 | 64.95 | None | None |
| unitcommit_200_100_1_mod_8 | limit | limit | 65.85 | 65.7 | None | None |
| unitcommit_200_100_2_mod_7 | limit | limit | 64.95 | 64.95 | None | None |
| unitcommit_200_100_2_mod_8 | limit | limit | 65.9 | 66.06 | None | None |
| unitcommit_50_20_2_mod_8 | limit | limit | 61.54 | 61.85 | None | None |
| uselinear | limit | limit | 61.01 | 61.0 | None | None |
| water3 | limit | limit | 60.49 | 62.25 | None | None |
| watercontamination0202 | limit | limit | 120.29 | 120.35 | None | None |
| watercontamination0303 | limit | limit | 120.32 | 120.29 | None | None |
| waterful2 | limit | limit | 61.51 | 61.6 | None | None |
| waters | limit | limit | 60.6 | 62.4 | None | None |
| watersbp | limit | limit | 60.39 | 62.15 | None | None |
| watersym1 | limit | limit | 65.51 | 65.4 | None | None |
| watersym2 | limit | limit | 62.31 | 62.15 | None | None |

</details>
