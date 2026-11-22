## discopt benchmark: `1c9001975f6ec0743ccc92164b16e33553d68dca` vs `1c9001975f6ec0743ccc92164b16e33553d68dca`

- Base: `1c9001975f6ec0743ccc92164b16e33553d68dca` = `1c9001975f`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '0'}`
- Candidate: `1c9001975f6ec0743ccc92164b16e33553d68dca` = `1c9001975f`, options `{'DISCOPT_COMPOSITE_ENVELOPES': '1'}`
- Test set `affected/discopt-composite-envelopes`: 305 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 57 | 57 |
| unverified | 0 | 0 |
| limit | 248 | 248 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 3, candidate 3

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 37.54 s → 37.54 s, ratio **1.000**
- Finished by both (57): 4.23 s → 4.23 s, ratio **1.000**
- Largest speedups: ex1226 (5.1 → 4.2 s)
- Largest slowdowns: none

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: candidate over base time on 32 instances with an identical search, median 1.000, p10 0.923, p90 1.027 (fewer than 50 instances, so nothing is blocked)
- Server load: 1-minute load average min 16.6, median 28.1, max 28.6 on 96 CPUs, from 47 samples; runnable processes min 14, median 29, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

248 instances, 240 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 87 | 87 |
| Mean final gap | 0.8919 | 0.8849 |
| Mean primal gap to reference | 0.6644 | 0.6644 |
| Mean dual gap to reference | 0.8164 | 0.8079 |

Candidate against base: incumbent better on 0, worse on 1, same on 86, missing in both on 161; bound better on 18, worse on 8, same on 88, missing in both on 134.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 305 instances at 60 s (shift 1 s): 57 finished by both, 248 unfinished by both
- Clear gains: 0 (none)
- Clear gains by family: none; seconds saved on them: at least 0.0
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 1.000 (band 0.010), nodes 1.000, LP iterations unknown, seconds saved 1.3
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 5 (chain50, ex6_2_11, ex8_5_4, kriging_peaks-full020, procurement1mot), materially worse 3 (chain100, chain200, chain400); better where the feature did not act, not counted: ann_compressor_exp, optmass
- Primal-dual integral ratio: unknown on 0 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes (reported only: this solver's runs are not deterministic): 0 of 43 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 305 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| acopf_case1354pegase_qcqp | limit | limit | 63.81 | 63.75 | None | None |
| acopf_case13659pegase_qcqp | limit | limit | 76.91 | 77.11 | None | None |
| acopf_case6468rte_qcqp | limit | limit | 70.71 | 70.61 | None | None |
| acopf_case6515rte_qcqp | limit | limit | 71.36 | 71.56 | None | None |
| acopf_case9241pegase_qcqp | limit | limit | 74.16 | 74.11 | None | None |
| acopf_caseactivsg25k_qcqp | limit | limit | 83.83 | 84.19 | None | None |
| acopf_caseactivsg70k_qcqp | limit | limit | 120.32 | 120.31 | None | None |
| ann_compressor_exp | limit | limit | 63.41 | 60.9 | 22331.90063735418 | 22331.90063735418 |
| ann_cumene_exp | limit | limit | 59.24 | 59.5 | None | None |
| ann_fermentation_exp | limit | limit | 60.6 | 60.75 | -99.9366329224737 | -99.9366329224737 |
| ann_peaks_exp | limit | limit | 65.6 | 64.46 | -6.563039251006586 | -6.563039251006586 |
| arki0002 | limit | limit | 62.45 | 62.64 | 1.040408697075291 | 1.040408697075291 |
| arki0003 | limit | limit | 63.29 | 63.5 | None | None |
| arki0005 | limit | limit | 61.6 | 61.85 | None | None |
| arki0006 | limit | limit | 62.3 | 62.19 | None | None |
| arki0009 | limit | limit | 62.8 | 62.75 | None | None |
| arki0011 | limit | limit | 63.55 | 63.1 | None | None |
| arki0012 | limit | limit | 63.4 | 64.95 | None | None |
| arki0013 | limit | limit | 65.41 | 63.36 | None | None |
| arki0014 | limit | limit | 62.61 | 64.75 | None | None |
| arki0015 | limit | limit | 63.8 | 63.0 | -269.17175714618287 | -269.17175714618287 |
| arki0016 | limit | limit | 64.86 | 64.85 | None | None |
| arki0017 | limit | limit | 62.7 | 62.9 | -121.83307611724949 | -121.83307611724949 |
| arki0018 | limit | limit | 65.51 | 65.41 | None | None |
| arki0019 | solved | solved | 7.22 | 7.32 | -17.545327790627223 | -17.545327790627223 |
| arki0020 | solved | solved | 19.99 | 19.99 | -41.07495435888573 | -41.07495435888573 |
| arki0021 | solved | solved | 52.99 | 52.99 | -72.58210091300674 | -72.58210091300674 |
| autocorr_bern20-15 | limit | limit | 60.89 | 60.9 | -5871.999999999094 | -5871.999999999094 |
| autocorr_bern25-13 | limit | limit | 60.95 | 60.99 | -7955.999999999092 | -7955.999999999092 |
| autocorr_bern35-09 | solved | solved | 2.37 | 2.37 | -5108.0 | -5108.0 |
| autocorr_bern45-34 | limit | limit | 61.55 | 61.65 | None | None |
| autocorr_bern45-45 | limit | limit | 61.71 | 61.7 | None | None |
| autocorr_bern50-38 | limit | limit | 62.1 | 61.9 | None | None |
| autocorr_bern50-50 | limit | limit | 62.19 | 62.25 | None | None |
| autocorr_bern55-28 | limit | limit | 61.79 | 61.64 | None | None |
| autocorr_bern55-41 | limit | limit | 62.25 | 62.2 | None | None |
| autocorr_bern55-55 | limit | limit | 62.61 | 62.5 | None | None |
| autocorr_bern60-08 | solved | solved | 3.17 | 3.22 | -6792.0 | -6792.0 |
| autocorr_bern60-30 | limit | limit | 62.1 | 62.14 | None | None |
| autocorr_bern60-45 | limit | limit | 62.89 | 62.7 | None | None |
| autocorr_bern60-60 | limit | limit | 63.14 | 62.4 | None | None |
| btest14 | limit | limit | 60.65 | 60.7 | -59.81738780443839 | -59.81738780443839 |
| camcns | solved | solved | 63.75 | 63.4 | 0.0 | 0.0 |
| celar6-sub0 | limit | limit | 62.44 | 62.75 | None | None |
| cesam2log | limit | limit | 60.64 | 60.79 | 0.5079603685900559 | 0.5079603685900559 |
| chain100 | limit | limit | 60.6 | 60.69 | 5.069784610739209 | 5.069784610749501 |
| chain200 | limit | limit | 60.66 | 60.65 | 5.068917341798143 | 5.068917341796207 |
| chain400 | limit | limit | 60.8 | 60.79 | 5.068621695044866 | 5.068621695044866 |
| chain50 | limit | limit | 60.8 | 60.69 | 5.072261493983818 | 5.07226149398302 |
| chenery | limit | limit | 60.6 | 60.6 | -1058.9198556296938 | -1058.9198556296938 |
| chimera_mgw-c16-2031-01 | limit | limit | 62.58 | 62.55 | 1802.0 | 1802.0 |
| chimera_mgw-c16-2031-02 | limit | limit | 62.45 | 62.55 | 1815.0 | 1815.0 |
| chimera_rfr-01 | limit | limit | 63.25 | 62.89 | 1103.3999999999967 | 1103.3999999999967 |
| chimera_rfr-02 | limit | limit | 63.31 | 63.0 | 1059.2999999999965 | 1059.2999999999965 |
| chp_partload | limit | limit | 65.4 | 65.35 | None | None |
| chp_shorttermplan2d | limit | limit | 70.56 | 69.76 | None | None |
| color_lab2_4x0 | limit | limit | 62.46 | 62.5 | None | None |
| color_lab6b_4x20 | limit | limit | 42.42 | 42.52 | 13.849999999999795 | 13.849999999999795 |
| cont6-qq | limit | limit | 69.1 | 69.16 | None | None |
| contvar | limit | limit | 61.09 | 61.1 | 809149.8278593492 | 809149.827859349 |
| crudeoil_pooling_dt3 | limit | limit | 68.75 | 68.86 | None | None |
| cvxnonsep_nsig40r | limit | limit | 60.55 | 60.72 | 133.96133088978695 | 133.96133088978698 |
| densitymod | limit | limit | 86.08 | 85.07 | None | None |
| dtoc5 | limit | limit | 67.95 | 68.06 | None | None |
| edgecross24-057 | limit | limit | 65.1 | 64.85 | None | None |
| eg_all_s | limit | limit | 63.19 | 62.5 | None | None |
| eg_disc2_s | limit | limit | 65.3 | 62.34 | None | None |
| eg_disc_s | limit | limit | 62.5 | 62.35 | None | None |
| eg_int_s | limit | limit | 62.85 | 62.3 | None | None |
| eigena2 | limit | limit | 61.81 | 61.54 | None | None |
| elec100 | limit | limit | 62.75 | 62.7 | None | None |
| elec200 | limit | limit | 61.55 | 61.59 | None | None |
| elec50 | limit | limit | 41.77 | 43.03 | 1055.1823147262983 | 1055.1823147262983 |
| ex1226 | solved | solved | 5.12 | 4.22 | -17.0 | -17.0 |
| ex14_1_8 | solved | solved | 0.81 | 0.87 | 2.636360137762324e-08 | 2.636360137762324e-08 |
| ex14_1_9 | solved | solved | 1.37 | 1.32 | 2.0000051117584363e-11 | 2.0000051117584363e-11 |
| ex4_1_1 | solved | solved | 0.71 | 0.71 | -7.487312364902364 | -7.487312364902364 |
| ex4_1_2 | solved | solved | 7.47 | 7.47 | -663.5000966104997 | -663.5000966104997 |
| ex4_1_3 | solved | solved | 0.72 | 0.71 | -443.6717047411248 | -443.6717047411248 |
| ex4_1_4 | solved | solved | 0.72 | 0.72 | 0.0 | 0.0 |
| ex4_1_6 | solved | solved | 0.71 | 0.71 | 6.999999999999659 | 6.999999999999659 |
| ex4_1_7 | solved | solved | 0.71 | 0.77 | -7.5 | -7.5 |
| ex4_1_9 | solved | solved | 0.92 | 0.86 | -5.508013266590986 | -5.508013266590986 |
| ex6_1_2 | solved | solved | 5.42 | 5.42 | -0.03246375011334744 | -0.03246375011334744 |
| ex6_1_4 | solved | solved | 37.01 | 35.31 | -0.29454128777853106 | -0.29454128777853106 |
| ex6_2_10 | limit | limit | 60.57 | 60.64 | -3.051976125781755 | -3.051976125781755 |
| ex6_2_11 | limit | limit | 60.55 | 60.59 | -2.6724077602097163e-06 | -2.6724077602097163e-06 |
| ex6_2_12 | limit | limit | 60.59 | 60.65 | 0.2891947484708116 | 0.2891947484708116 |
| ex6_2_13 | limit | limit | 60.59 | 60.64 | -0.21620943687698935 | -0.21620943687699035 |
| ex6_2_14 | limit | limit | 60.74 | 60.55 | -0.6953579346244906 | -0.6953579346244906 |
| ex6_2_5 | limit | limit | 60.64 | 60.6 | -70.75207783344229 | -70.75207783344229 |
| ex6_2_6 | limit | limit | 60.59 | 60.6 | -2.598576740231451e-06 | -2.598576740231451e-06 |
| ex6_2_7 | limit | limit | 60.55 | 60.64 | -0.1608476154633709 | -0.1608476154633709 |
| ex6_2_8 | limit | limit | 60.6 | 60.65 | -0.027006348844854866 | -0.027006348844854866 |
| ex6_2_9 | limit | limit | 60.59 | 60.59 | -0.034066184115995934 | -0.034066184115995934 |
| ex8_1_1 | solved | solved | 1.37 | 1.22 | -2.0218067966601336 | -2.0218067966601336 |
| ex8_3_13 | limit | limit | 60.7 | 60.75 | -43.08947808173801 | -43.08947808173801 |
| ex8_4_4 | limit | limit | 60.64 | 60.7 | 0.21245983869021426 | 0.21245983869021426 |
| ex8_4_6 | limit | limit | 60.59 | 60.65 | 0.001104978992713875 | 0.001104978992713875 |
| ex8_4_8_bnd | limit | limit | 60.64 | 60.65 | 3.3218473141067753 | 3.3218473141067753 |
| ex8_5_1 | limit | limit | 60.59 | 60.59 | -4.071768659186237e-07 | -4.071768659186237e-07 |
| ex8_5_2 | limit | limit | 60.59 | 60.59 | -1.1503960173353533e-08 | -1.1503960173353533e-08 |
| ex8_5_3 | solved | solved | 36.61 | 36.56 | -0.004135429927368928 | -0.004135429927368928 |
| ex8_5_4 | limit | limit | 59.39 | 60.64 | -0.0004251471008509533 | -0.00042514710085161944 |
| ex8_5_5 | limit | limit | 60.59 | 60.65 | -0.010753342732513271 | -0.010753342732513271 |
| ex8_5_6 | limit | limit | 60.65 | 60.6 | -0.001167372150404744 | -0.0011673721504051882 |
| faclay60 | limit | limit | 73.11 | 72.26 | None | None |
| faclay70 | limit | limit | 64.36 | 64.4 | None | None |
| faclay75 | limit | limit | 69.95 | 69.9 | None | None |
| faclay80 | limit | limit | 73.56 | 73.12 | None | None |
| feedtray | limit | limit | 60.8 | 60.74 | -13.405997706203038 | -13.405997719378298 |
| filter | solved | solved | 0.76 | 0.76 | 8685.277077053193 | 8685.277077053193 |
| gabriel08 | limit | limit | 65.31 | 65.46 | None | None |
| gabriel10 | limit | limit | 65.2 | 65.15 | None | None |
| gams01 | limit | limit | 67.86 | 69.55 | 26319.380914352703 | 26319.380914352703 |
| gams03 | limit | limit | 63.8 | 63.79 | None | None |
| gams04 | limit | limit | 65.4 | 65.35 | None | None |
| gams05 | limit | limit | 61.99 | 61.45 | None | None |
| gancns | limit | limit | 78.27 | 79.47 | None | None |
| gasoil400 | limit | limit | 64.9 | 65.3 | None | None |
| ghg_1veh | limit | limit | 62.3 | 61.0 | 7.781634903327429 | 7.781634903327429 |
| ghg_2veh | limit | limit | 64.55 | 60.69 | 7.770904567641153 | 7.770904542681923 |
| ghg_3veh | limit | limit | 75.67 | 64.85 | None | None |
| gilbert | limit | limit | 60.89 | 60.94 | 482.0272994968233 | 482.0272994968233 |
| glider100 | limit | limit | 103.86 | 103.91 | None | None |
| glider200 | limit | limit | 61.25 | 61.4 | -1248.809425881946 | -1248.8094261992496 |
| glider400 | limit | limit | 61.44 | 61.9 | None | None |
| glider50 | limit | limit | 64.55 | 64.65 | None | None |
| hadamard_8 | limit | limit | 61.8 | 63.44 | None | None |
| hadamard_9 | limit | limit | 74.46 | 72.71 | None | None |
| hda | limit | limit | 60.8 | 60.85 | None | None |
| heatexch_gen1 | limit | limit | 61.4 | 61.5 | 154895.93297657184 | 154895.93297657184 |
| heatexch_gen2 | limit | limit | 65.15 | 65.23 | 635838.8464301969 | 635838.8464301969 |
| heatexch_gen3 | limit | limit | 61.15 | 61.34 | 346607.64775340166 | 346607.64775340166 |
| heatexch_trigen | limit | limit | 60.79 | 61.04 | None | None |
| hs62 | limit | limit | 60.6 | 60.64 | -26272.514487318287 | -26272.514487318287 |
| hvycrash | limit | limit | 57.89 | 58.39 | None | None |
| ibs2 | limit | limit | 63.55 | 65.32 | None | None |
| ising2_5-300_5555 | limit | limit | 64.4 | 63.85 | 8204037.0 | 8204037.0 |
| johnall | limit | limit | 60.9 | 61.04 | -224.73016157309078 | -224.73016157309078 |
| junkturn | limit | limit | 77.12 | 77.22 | None | None |
| kan_peaks_h1_n2_g24 | limit | limit | 86.23 | 85.33 | None | None |
| kan_peaks_h1_n2_g3 | solved | solved | 30.9 | 31.05 | -3.724299952695981 | -3.724299952695981 |
| kan_peaks_h1_n5 | limit | limit | 66.35 | 65.8 | None | None |
| kan_r3_h1_n3 | limit | limit | 62.6 | 62.5 | 407.46712238225604 | 407.46712238225604 |
| kan_r3_h1_n4 | limit | limit | 62.55 | 62.6 | None | None |
| kan_r3_h1_n5 | limit | limit | 63.15 | 66.3 | None | None |
| kan_r3_h1_n9 | limit | limit | 65.7 | 65.6 | None | None |
| kan_r5_h1_n3 | limit | limit | 62.2 | 62.35 | -143.4195732515439 | -143.4195732515439 |
| kan_r5_h1_n5 | limit | limit | 63.95 | 63.2 | None | None |
| kan_r5_h1_n8 | limit | limit | 64.25 | 64.15 | None | None |
| kissing2 | limit | limit | 61.7 | 61.64 | 109.31502303303435 | 110.73693430310213 |
| kriging_peaks-full010 | limit | limit | 60.59 | 60.59 | 0.29112078217353565 | 0.29112078217353565 |
| kriging_peaks-full020 | limit | limit | 60.64 | 60.64 | 0.37242853656128677 | 0.37242853656128677 |
| kriging_peaks-full030 | limit | limit | 60.9 | 60.64 | -1.5865879183085898 | -1.5865879183085898 |
| kriging_peaks-full050 | limit | limit | 60.59 | 60.99 | -1.1565899100085189 | -1.1565899100085189 |
| kriging_peaks-full100 | limit | limit | 61.55 | 61.5 | -2.6375123815247377 | -2.6375123815247377 |
| kriging_peaks-full200 | limit | limit | 60.8 | 60.85 | -3.8901988035880724 | -3.8901988035880204 |
| kriging_peaks-full500 | limit | limit | 17.39 | 17.19 | -2.3333235913673414 | -2.3333235913673414 |
| kriging_peaks-red010 | solved | solved | 0.56 | 0.56 | 0.2911207821735342 | 0.2911207821735342 |
| kriging_peaks-red020 | solved | solved | 0.61 | 0.61 | 0.3724285365612835 | 0.3724285365612835 |
| kriging_peaks-red030 | solved | solved | 0.61 | 0.61 | -1.5865879183085931 | -1.5865879183085931 |
| kriging_peaks-red050 | solved | solved | 0.72 | 0.77 | -1.1565899100085262 | -1.1565899100085262 |
| kriging_peaks-red100 | solved | solved | 0.92 | 0.97 | -2.63751238152476 | -2.63751238152476 |
| kriging_peaks-red200 | solved | solved | 1.52 | 1.47 | -3.8901988035880835 | -3.8901988035880835 |
| kriging_peaks-red500 | limit | limit | 62.1 | 61.19 | -4.927978686051985 | -4.927978685952789 |
| launch | solved | solved | 8.98 | 9.23 | 2257.7975608214465 | 2257.7975608214465 |
| mathopt5_4 | solved | solved | 0.72 | 0.87 | 2.295767684783203e-20 | 2.295767684783203e-20 |
| mathopt5_7 | solved | solved | 0.77 | 0.87 | -4.436728338451456 | -4.436728338451456 |
| mathopt5_8 | solved | solved | 0.71 | 0.71 | -0.6860722798102259 | -0.6860722798102259 |
| maxcsp-ehi-85-297-12 | limit | limit | 62.95 | 62.89 | None | None |
| maxcsp-ehi-85-297-36 | limit | limit | 62.8 | 62.9 | None | None |
| maxcsp-ehi-85-297-71 | limit | limit | 62.85 | 63.1 | None | None |
| maxcsp-ehi-90-315-70 | limit | limit | 63.02 | 63.1 | None | None |
| maxcsp-geo50-20-d4-75-36 | solved | solved | 46.52 | 46.45 | 0.0 | 0.0 |
| mbtd | limit | limit | 64.85 | 65.15 | None | None |
| meanvar-orl400_05_e_7 | limit | limit | 63.5 | 63.5 | None | None |
| meanvar-orl400_05_e_8 | limit | limit | 63.25 | 63.2 | None | None |
| methanol400 | limit | limit | 38.82 | 38.96 | 0.009022292360887519 | 0.009022292360887519 |
| milinfract | limit | limit | 71.27 | 71.61 | None | None |
| minlphi | solved | solved | 1.62 | 1.52 | 582.2361420612223 | 582.2361420612223 |
| nuclear104 | limit | limit | 82.52 | 85.67 | None | None |
| nuclear10a | limit | limit | 70.51 | 76.22 | None | None |
| nuclear10b | limit | limit | 77.47 | 88.68 | None | None |
| nvs01 | solved | solved | 2.57 | 2.37 | 12.46966882156821 | 12.46966882156821 |
| nvs08 | solved | solved | 1.42 | 1.47 | 23.449727356690495 | 23.449727356690495 |
| nvs09 | solved | solved | 0.62 | 0.66 | -43.1343369180353 | -43.1343369180353 |
| nvs20 | solved | solved | 3.37 | 3.47 | 230.9221652227349 | 230.9221652227349 |
| oil | limit | limit | 61.0 | 61.45 | None | None |
| oil2 | limit | limit | 62.8 | 62.19 | -0.7332599957961405 | -0.7332599957961405 |
| optcdeg2 | limit | limit | 73.27 | 73.16 | None | None |
| optmass | limit | limit | 64.4 | 65.4 | None | None |
| parabol5_2_2 | limit | limit | 64.0 | 63.7 | None | None |
| parabol5_2_3 | limit | limit | 63.65 | 63.65 | None | None |
| parabol5_2_4 | limit | limit | 68.5 | 68.46 | None | None |
| parabol_p | limit | limit | 115.97 | 116.22 | None | None |
| pb302035 | limit | limit | 66.55 | 67.0 | None | None |
| pb302055 | limit | limit | 66.85 | 66.35 | None | None |
| pb302075 | limit | limit | 67.31 | 67.1 | None | None |
| pb302095 | limit | limit | 66.33 | 66.6 | None | None |
| pb351535 | limit | limit | 66.41 | 65.91 | None | None |
| pb351555 | limit | limit | 66.55 | 66.25 | None | None |
| pb351575 | limit | limit | 66.7 | 66.37 | None | None |
| pb351595 | limit | limit | 65.75 | 66.06 | None | None |
| pedigree_ex1058 | limit | limit | 7.53 | 7.83 | -21944.87 | -21944.87 |
| pedigree_sim2000 | limit | limit | 38.31 | 38.47 | -9820.97 | -9820.97 |
| pedigree_sim400 | solved | solved | 11.33 | 11.28 | -2588.21 | -2588.21 |
| pedigree_sp_top5_200 | limit | limit | 5.22 | 5.27 | -23176.19 | -23176.19 |
| pooling_sppa9pq | limit | limit | 61.36 | 61.35 | None | None |
| pooling_sppa9stp | limit | limit | 61.35 | 61.45 | None | None |
| pooling_sppa9tp | limit | limit | 61.24 | 61.35 | None | None |
| pooling_sppb0pq | limit | limit | 61.29 | 61.24 | None | None |
| pooling_sppb0stp | limit | limit | 61.2 | 61.25 | None | None |
| pooling_sppb0tp | limit | limit | 61.25 | 61.25 | None | None |
| pooling_sppb2pq | limit | limit | 61.9 | 61.85 | None | None |
| pooling_sppb2stp | limit | limit | 61.94 | 61.99 | None | None |
| pooling_sppb2tp | limit | limit | 61.75 | 62.1 | None | None |
| pooling_sppb5pq | limit | limit | 66.35 | 66.46 | None | None |
| pooling_sppb5stp | limit | limit | 64.26 | 64.25 | None | None |
| pooling_sppb5tp | limit | limit | 66.96 | 66.76 | None | None |
| pooling_sppc0pq | limit | limit | 61.9 | 61.75 | None | None |
| pooling_sppc0stp | limit | limit | 62.3 | 62.4 | None | None |
| pooling_sppc0tp | limit | limit | 61.89 | 61.9 | None | None |
| pooling_sppc1pq | limit | limit | 64.75 | 64.76 | None | None |
| pooling_sppc1stp | limit | limit | 63.11 | 63.21 | None | None |
| pooling_sppc1tp | limit | limit | 65.2 | 65.24 | None | None |
| pooling_sppc3pq | limit | limit | 68.41 | 68.25 | None | None |
| pooling_sppc3stp | limit | limit | 65.0 | 65.05 | None | None |
| pooling_sppc3tp | limit | limit | 71.91 | 72.17 | None | None |
| portfol_classical200_2 | limit | limit | 68.31 | 68.76 | -0.09614296801160498 | -0.09614296801160498 |
| portfol_robust200_03 | limit | limit | 76.21 | 76.32 | 0.0 | 0.0 |
| portfol_shortfall200_05 | limit | limit | 63.45 | 63.7 | None | None |
| powerflow2383wpp | limit | limit | 64.4 | 65.45 | None | None |
| powerflow2383wpr | limit | limit | 64.89 | 64.9 | None | None |
| powerflow2736spp | limit | limit | 64.9 | 65.55 | None | None |
| powerflow2736spr | limit | limit | 64.71 | 65.6 | None | None |
| pricing050 | limit | limit | 60.64 | 60.64 | -1813.829078533791 | -1813.829078533791 |
| primary | limit | limit | 60.9 | 60.89 | None | None |
| procurement1large | limit | limit | 75.72 | 76.98 | None | None |
| procurement1mot | limit | limit | 61.09 | 60.99 | 251.7498846421454 | 251.7498846421454 |
| qap | limit | limit | 63.5 | 63.95 | 399796.0 | 399796.0 |
| qapw | limit | limit | 63.5 | 63.5 | None | None |
| qspp_0_13_0_1_10_1 | solved | solved | 4.62 | 4.57 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 7.07 | 7.17 | 1363.0 | 1363.0 |
| qspp_0_15_0_1_10_1 | solved | solved | 10.63 | 10.78 | 1551.0 | 1551.0 |
| radar-2000-10-a-6_lat_7 | limit | limit | 64.86 | 65.45 | None | None |
| rocket100 | limit | limit | 69.67 | 69.86 | -1.0128320035997942 | -1.0128320035997942 |
| rocket200 | limit | limit | 69.6 | 70.07 | -1.0128356872556656 | -1.0128356872556656 |
| rocket400 | limit | limit | 66.1 | 66.71 | -1.0128314921125794 | -1.0128314921125794 |
| rocket50 | limit | limit | 62.35 | 61.25 | -1.012816473647298 | -1.012816473647298 |
| saa_2 | limit | limit | 63.21 | 63.25 | None | None |
| sjup2 | limit | limit | 66.3 | 67.8 | None | None |
| sonet22v5 | solved | solved | 2.07 | 2.12 | -22984.0 | -22984.0 |
| sonet23v4 | solved | solved | 7.32 | 7.32 | -22747.5 | -22747.5 |
| sporttournament38 | solved | solved | 11.18 | 10.98 | 682.0 | 682.0 |
| sporttournament40 | solved | solved | 23.3 | 23.29 | 746.0 | 746.0 |
| spring | solved | solved | 4.42 | 4.27 | 0.846245666552353 | 0.846245666552353 |
| sssd08-04 | solved | solved | 2.42 | 2.52 | 182022.57030374135 | 182022.57030374135 |
| sssd12-05 | solved | solved | 5.82 | 6.07 | 281408.63530134974 | 281408.63530134974 |
| sssd15-04 | solved | solved | 3.22 | 3.22 | 205054.4585341852 | 205054.4585341852 |
| sssd15-06 | solved | solved | 24.8 | 24.99 | 539635.4697073713 | 539635.4697073713 |
| sssd15-08 | limit | limit | 61.65 | 61.69 | 562617.8818161167 | 562617.8818161167 |
| sssd16-07 | limit | limit | 61.45 | 61.5 | 417188.8104898391 | 417188.8104898391 |
| sssd18-06 | solved | solved | 17.64 | 17.89 | 397992.2950749714 | 397992.2950749714 |
| sssd18-08 | limit | limit | 60.96 | 61.0 | 832795.585217598 | 832795.585217598 |
| sssd20-04 | solved | solved | 5.47 | 5.47 | 347691.4104877149 | 347691.4104877149 |
| sssd20-08 | limit | limit | 60.95 | 60.99 | 469654.898806092 | 469654.898806092 |
| sssd22-08 | limit | limit | 61.01 | 61.0 | 508728.0450423225 | 508728.0450423225 |
| sssd25-04 | solved | solved | 4.52 | 4.52 | 300176.5636688836 | 300176.5636688836 |
| sssd25-08 | limit | limit | 60.99 | 60.99 | 472094.4241856856 | 472094.4241856856 |
| st_e04 | solved | solved | 1.77 | 1.62 | 5194.86624423498 | 5194.86624423498 |
| st_e19 | solved | solved | 0.72 | 0.77 | -118.70485977249062 | -118.70485977249062 |
| super3t | limit | limit | 61.8 | 61.8 | None | None |
| supplychainp1_053050 | limit | limit | 64.1 | 64.05 | None | None |
| t1000 | solved | solved | 45.82 | 46.43 | -9.072946547949232e-07 | -9.072946547949232e-07 |
| telecomsp_metro | limit | limit | 67.5 | 69.4 | None | None |
| telecomsp_njlata | limit | limit | 63.35 | 63.25 | None | None |
| telecomsp_nor_sun | limit | limit | 78.76 | 78.06 | None | None |
| telecomsp_pacbell | limit | limit | 65.4 | 66.4 | None | None |
| topopt-cantilever_60x40_50 | limit | limit | 69.15 | 68.96 | None | None |
| topopt-mbb_60x40_50 | limit | limit | 69.0 | 69.16 | None | None |
| torsion100 | limit | limit | 61.7 | 62.41 | None | None |
| torsion25 | limit | limit | 62.95 | 62.95 | -0.41751072894889046 | -0.41751072894889046 |
| torsion50 | limit | limit | 62.78 | 63.0 | None | None |
| torsion75 | limit | limit | 61.85 | 61.75 | None | None |
| trainf | limit | limit | 70.0 | 64.8 | 2.7663927227257723 | 2.7663927227257723 |
| transswitch2383wpp | limit | limit | 63.46 | 63.45 | None | None |
| transswitch2383wpr | limit | limit | 68.6 | 69.81 | None | None |
| transswitch2736spp | limit | limit | 63.85 | 64.16 | None | None |
| transswitch2736spr | limit | limit | 62.74 | 63.5 | None | None |
| truck | limit | limit | 60.99 | 61.04 | None | None |
| unitcommit_200_0_5_mod_7 | limit | limit | 65.14 | 65.45 | None | None |
| unitcommit_200_100_1_mod_8 | limit | limit | 66.3 | 66.4 | None | None |
| unitcommit_200_100_2_mod_7 | limit | limit | 65.3 | 65.46 | None | None |
| unitcommit_200_100_2_mod_8 | limit | limit | 66.31 | 66.56 | None | None |
| unitcommit_50_20_2_mod_8 | limit | limit | 64.76 | 64.75 | None | None |
| uselinear | limit | limit | 63.95 | 64.5 | None | None |
| water3 | limit | limit | 61.8 | 63.05 | None | None |
| watercontamination0202 | limit | limit | 120.3 | 120.34 | None | None |
| watercontamination0303 | limit | limit | 120.35 | 120.39 | None | None |
| waterful2 | limit | limit | 61.8 | 61.9 | None | None |
| waters | limit | limit | 62.25 | 62.95 | None | None |
| watersbp | limit | limit | 60.89 | 62.75 | None | None |
| watersym1 | limit | limit | 65.78 | 65.85 | None | None |
| watersym2 | limit | limit | 62.61 | 62.6 | None | None |

</details>
