## scip benchmark: `b6547aa7724a3c6fe7e44e5c266df3c21e0a9be8` vs `b6547aa7724a3c6fe7e44e5c266df3c21e0a9be8`

- Base: `b6547aa7724a3c6fe7e44e5c266df3c21e0a9be8` = `b6547aa772`, options `{'presolving/binaryaliases/enabled': 'false'}`
- Candidate: `b6547aa7724a3c6fe7e44e5c266df3c21e0a9be8` = `b6547aa772`, options `{'presolving/binaryaliases/enabled': 'true'}`
- Test set `affected/scip-binary-aliases`: 57 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 26 | 29 |
| unverified | 0 | 0 |
| limit | 31 | 28 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (3): chimera_k64maxcut-01, chimera_k64maxcut-02, ising2_5-300_5555  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 16.07 s → 13.56 s, ratio **0.853**
- Finished by both (26): 2.74 s → 2.46 s, ratio **0.924**
- Largest speedups: chimera_k64ising-01 (23.2 → 3.0 s), toroidal2g20_5555 (5.8 → 3.4 s)
- Largest slowdowns: chimera_k64ising-02 (19.0 → 21.8 s)

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 11.3, median 22.1, max 26.1 on 96 CPUs, from 7 samples; runnable processes min 16, median 29, max 31

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

28 instances, 28 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 27 | 27 |
| Mean final gap | 0.3973 | 0.3955 |
| Mean primal gap to reference | 0.2568 | 0.2725 |
| Mean dual gap to reference | 0.2087 | 0.1924 |

Candidate against base: incumbent better on 5, worse on 4, same on 18, missing in both on 1; bound better on 8, worse on 1, same on 19, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

### Affected set A

- 57 instances at 60 s (shift 1 s): 26 finished by both, 28 unfinished by both
- Clear gains: 3 (chimera_k64maxcut-01, chimera_k64maxcut-02, ising2_5-300_5555)
- Clear gains by family: chimera 2, ising 1; seconds saved on them: at least 164.5
- Clear losses: 0 (none)
- Finished after 11/12 of the limit, not counted: gains none; losses none
- Finished by both: SGM ratio 0.924 (band 0.010), nodes 1.041, LP iterations 0.963, seconds saved 19.0
- Slowdowns over 2x costing more than 5 s: none
- Unfinished by both: materially better 2 (chimera_lga-01, chimera_lga-02), materially worse 1 (chimera_selby-c8-onc8-02); better where the feature did not act, not counted: none
- Primal-dual integral ratio: 0.844 on 57 instances

### Outside A

- 0 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): unknown; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: unknown

<details><summary>All 57 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| chimera_k64ising-01 | solved | solved | 23.2 | 3.02 | 24.3 | 24.3 |
| chimera_k64ising-02 | solved | solved | 19.0 | 21.75 | 24.3000000000001 | 24.3 |
| chimera_k64maxcut-01 | limit | solved | 60.1 | 6.48 | 23.1 | 23.6 |
| chimera_k64maxcut-02 | limit | solved | 60.07 | 6.38 | 22.9000000000001 | 23.6 |
| chimera_lga-01 | limit | limit | 60.11 | 60.14 | 140.200000000003 | 142.199999999998 |
| chimera_lga-02 | limit | limit | 60.12 | 60.15 | 129.500000000003 | 122.999999999999 |
| chimera_mgw-c16-2031-01 | limit | limit | 60.15 | 60.16 | 582.0 | 582.0 |
| chimera_mgw-c16-2031-02 | limit | limit | 60.21 | 60.21 | 598.0 | 598.0 |
| chimera_mgw-c8-439-onc8-001 | limit | limit | 60.2 | 60.17 | 404.0 | 404.0 |
| chimera_mgw-c8-439-onc8-002 | limit | limit | 60.1 | 60.1 | 395.0 | 395.0 |
| chimera_mgw-c8-507-onc8-01 | limit | limit | 60.1 | 60.1 | 144.0 | 144.0 |
| chimera_mgw-c8-507-onc8-02 | limit | limit | 60.1 | 60.1 | 415.0 | 415.0 |
| chimera_mis-01 | solved | solved | 8.28 | 8.68 | 389.399999999999 | 389.399999999999 |
| chimera_mis-02 | solved | solved | 9.93 | 10.13 | 398.599999999999 | 398.599999999999 |
| chimera_rfr-01 | limit | limit | 60.21 | 60.19 | 176.800000000002 | 177.700000000002 |
| chimera_rfr-02 | limit | limit | 60.25 | 60.21 | 188.075325560419 | 191.035902525252 |
| chimera_selby-c16-01 | limit | limit | 60.15 | 60.14 | 187.1 | 64.3712023148148 |
| chimera_selby-c16-02 | limit | limit | 60.2 | 60.2 | 112.0 | 175.9 |
| chimera_selby-c8-onc8-01 | limit | limit | 60.11 | 60.11 | 157.7 | 164.6 |
| chimera_selby-c8-onc8-02 | limit | limit | 60.09 | 60.1 | 148.697002863295 | 86.6 |
| clay0203m | solved | solved | 0.66 | 0.61 | 41573.2625075116 | 41573.2625075116 |
| clay0204m | solved | solved | 2.02 | 2.07 | 6544.99991228194 | 6544.99991228194 |
| clay0205m | solved | solved | 8.63 | 8.52 | 8092.4999005327 | 8092.4999005327 |
| crudeoil_pooling_ct1 | limit | limit | 60.1 | 60.1 | 213690.557640673 | 213690.557640673 |
| crudeoil_pooling_ct2 | solved | solved | 37.36 | 37.62 | 10246.2199641663 | 10246.2199641663 |
| crudeoil_pooling_ct3 | limit | limit | 60.05 | 60.05 | 323579.885186026 | 323579.885186026 |
| crudeoil_pooling_ct4 | limit | limit | 60.05 | 60.06 | 13258.2688025425 | 13258.2688025425 |
| forest | solved | solved | 18.49 | 18.54 | 14396226.489106 | 14396226.489106 |
| gasprod_sarawak01 | solved | solved | 1.82 | 1.77 | -32445.4049126477 | -32445.4049126477 |
| gasprod_sarawak16 | limit | limit | 60.07 | 60.1 | -32093.9632263371 | -32093.9632263371 |
| ising2_5-300_5555 | limit | solved | 60.2 | 2.67 | 7460093.0 | 8579363.0 |
| multiplants_mtg5 | limit | limit | 60.09 | 60.1 | 5890.59640151089 | 5890.59640151089 |
| netmod_dol2 | limit | limit | 60.14 | 60.14 | -0.56000837001674 | -0.56000837001674 |
| nuclearva | limit | limit | 60.05 | 60.05 | None | None |
| nuclearvb | limit | limit | 60.1 | 60.1 | -1.02264655054025 | -1.02264655054025 |
| nuclearvc | limit | limit | 60.1 | 60.09 | -0.993640770382173 | -0.993640770382173 |
| nuclearvd | limit | limit | 60.06 | 60.06 | -1.02680847991723 | -1.02680847991723 |
| nuclearve | limit | limit | 60.1 | 60.1 | -1.02809929340392 | -1.02809929340392 |
| nuclearvf | limit | limit | 60.09 | 60.05 | -1.01213161851331 | -1.01213161851331 |
| qspp_0_10_0_1_10_1 | solved | solved | 0.57 | 0.56 | 621.0 | 621.0 |
| qspp_0_11_0_1_10_1 | solved | solved | 0.72 | 0.72 | 813.0 | 813.0 |
| qspp_0_12_0_1_10_1 | solved | solved | 0.87 | 0.87 | 959.0 | 959.0 |
| qspp_0_13_0_1_10_1 | solved | solved | 1.07 | 1.12 | 1159.0 | 1159.0 |
| qspp_0_14_0_1_10_1 | solved | solved | 1.37 | 1.37 | 1363.0 | 1363.0 |
| qspp_0_15_0_1_10_1 | solved | solved | 1.82 | 1.82 | 1551.0 | 1551.0 |
| sfacloc2_2_80 | limit | limit | 60.1 | 60.09 | 14.7959926563 | 14.7959926563 |
| sfacloc2_2_90 | solved | solved | 0.11 | 0.11 | 18.5941091941333 | 18.5941091941333 |
| sfacloc2_2_95 | solved | solved | 0.07 | 0.07 | 19.5775516542 | 19.5775516542 |
| sonet22v5 | solved | solved | 0.76 | 0.76 | -22984.0 | -22984.0 |
| sonet23v4 | solved | solved | 8.73 | 8.78 | -22747.5 | -22747.5 |
| sonet24v5 | solved | solved | 1.22 | 1.22 | -34704.0 | -34704.0 |
| sonet25v6 | solved | solved | 1.02 | 1.02 | -30820.0 | -30820.0 |
| sonetgr17 | solved | solved | 0.27 | 0.27 | -9594.0 | -9594.0 |
| st_e31 | solved | solved | 1.22 | 1.22 | -2.00000136743582 | -2.00000136743582 |
| toroidal2g20_5555 | solved | solved | 5.82 | 3.37 | 24838942.0 | 24838942.0 |
| toroidal3g7_6666 | limit | limit | 60.11 | 60.1 | 32744732.0 | 32717340.0 |
| util | solved | solved | 0.32 | 0.32 | 999.578746763317 | 999.578746763317 |

</details>
