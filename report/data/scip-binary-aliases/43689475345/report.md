## scip benchmark: `9af77206107c45401ccc66e564d4371c3a823cba` vs `481940617f9fe2a9dadc3e0314748e1f591a028c`

- Base: `481940617f9fe2a9dadc3e0314748e1f591a028c` = `481940617f`, options `{'randomization/randomseedshift': '1'}`
- Candidate: `9af77206107c45401ccc66e564d4371c3a823cba` = `9af7720610`, options `{'presolving/binaryaliases/enabled': 'TRUE', 'randomization/randomseedshift': '1'}`
- Test set `scip-binary-aliases-epoch3-step4`: 1 instances, time limit 60 s, 24 workers on dantzig.ecn.purdue.edu

### Correctness

No wrong results in either arm.

### Outcomes

| Class | Base | Candidate |
|---|---:|---:|
| solved | 0 | 0 |
| unverified | 0 | 0 |
| limit | 1 | 1 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Killed at the hard time limit: base 0, candidate 0

Finished only by the candidate (0): none  
Finished only by the base (0): none

### Time

- All instances (unfinished counted at 60 s): shifted geometric mean 60.00 s → 60.00 s, ratio **1.000**

Shifted geometric means use a 1 s shift; a ratio is taken between the shifted means before the shift is subtracted, and below 1 favors the candidate. Times are wall-clock times including model loading.

### Run fairness

- Time ratio where both arms ran the same search: unknown: 0 instances with an identical search, fewer than 50
- Server load: 1-minute load average min 22.8, median 25.0, max 28.2 on 96 CPUs, from 3 samples; runnable processes min 18, median 20, max 22

Where both arms finish with equal nodes (and equal LP iterations when known) and the base takes at least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed count: those where it did not act, and those outside the affected set with unknown activity and no gate seconds. A disturbed run is repeated before any decision.

### Stopped at a limit by both arms

1 instances, 0 of them with a reference feasible value.

| | Base | Candidate |
|---|---:|---:|
| With an incumbent | 0 | 0 |
| Mean final gap | 1.0000 | 1.0000 |
| Mean primal gap to reference | – | – |
| Mean dual gap to reference | – | – |

Candidate against base: incumbent better on 0, worse on 0, same on 0, missing in both on 1; bound better on 0, worse on 0, same on 1, missing in both on 0.

A gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and 1 when a value is missing or the signs differ. The final gap is between the incumbent and the bound; the primal and dual gaps are the distances of the incumbent and the bound to the reference feasible value (the best known value), so an incumbent better than a non-optimal reference also has a positive primal gap. Lower gaps are better. The better, worse and same counts measure improvement, with the check tolerance: in minimization a lower incumbent and a higher bound are better, in maximization a higher incumbent and a lower bound; a missing value is worse than any value.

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
- Without a paired result in this run: chimera_k64ising-01, chimera_k64ising-02, chimera_k64maxcut-01, chimera_k64maxcut-02, chimera_lga-01, chimera_lga-02, chimera_mgw-c16-2031-01, chimera_mgw-c16-2031-02, chimera_mgw-c8-439-onc8-001, chimera_mgw-c8-439-onc8-002, chimera_mgw-c8-507-onc8-01, chimera_mgw-c8-507-onc8-02, chimera_mis-01, chimera_mis-02, chimera_rfr-01, chimera_rfr-02, chimera_selby-c16-01, chimera_selby-c16-02, chimera_selby-c8-onc8-01, chimera_selby-c8-onc8-02, clay0203m, clay0204m, clay0205m, crudeoil_pooling_ct1, crudeoil_pooling_ct2, crudeoil_pooling_ct3, crudeoil_pooling_ct4, forest, gasprod_sarawak01, gasprod_sarawak16, ising2_5-300_5555, multiplants_mtg5, netmod_dol2, nuclearva, nuclearvb, nuclearvc, nuclearvd, nuclearve, nuclearvf, qspp_0_10_0_1_10_1, qspp_0_11_0_1_10_1, qspp_0_12_0_1_10_1, qspp_0_13_0_1_10_1, qspp_0_14_0_1_10_1, qspp_0_15_0_1_10_1, sfacloc2_2_80, sfacloc2_2_90, sfacloc2_2_95, sonet22v5, sonet23v4, sonet24v5, sonet25v6, sonetgr17, st_e31, toroidal2g20_5555, toroidal3g7_6666, util

### Outside A

- 1 instances at 60 s, 0 finished by both
- Identity on nodes: 0 of 0 differ (none); exempt as nondeterministic 0
- Outside slowdown (SGM ratio on all instances, unfinished at the limit): 1.000; finished by both unknown (band 0.010)
- Clear losses: none
- Gate overhead: at most 0.000 s on an instance, 0.000 s in total, 0.0000% of solve time; known on 1 of 1 instances; small cost: yes

<details><summary>All 1 instances</summary>

| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |
|---|---|---|---:|---:|---:|---:|
| gastrans582_freezing27 | limit | limit | 60.1 | 60.09 | None | None |

</details>
