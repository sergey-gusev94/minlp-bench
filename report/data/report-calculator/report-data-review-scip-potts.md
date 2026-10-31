# Native Potts: independent saved-data audit

PASS for run 40562017755 at candidate `f8c8cc074c73e9b658a073ad2ddd51303da1d866`. This audit computes statistics directly from CSV with a standalone standard-library script. A separate independent script checks all 3,218 raw records against documented README classification and pinned senses. No report calculator/harness imports, solver runs, source tests or shared report edits occur. The separate baseline diagnostic is descriptive context only; no causal or recommendation conclusion follows.

Metadata confirms frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty base options, exactly `presolving/pottselimination/enabled=TRUE`, full 1609, 60 seconds, 48 workers, 16000 MB and recipe `ec76801e5129`. Host, platform, CPU set and shift match the frozen comparison contract. Stored base run 40077599340 is reused. All 11,263 base CSV fields match the frozen self-comparison. Every complete raw base JSON record and original line bytes match the preserved baseline in diagnostic 40555497107.

| View | Finished base/candidate | SGM base/candidate (s) | Ratio | Common finished | Common ratio |
|---|---:|---:|---:|---:|---:|
| Full | 796/795 | 13.403075313482/13.401354648127 | 0.999871621600687 | 794 | 0.999652057855815 |
| Declared 31 | 26/26 | 3.139952959053/2.954338658277 | 0.940886279763749 | 26 | 0.910516275519345 |
| Frozen self-comparison full | 796/796 | 13.403075313482/13.396481332630 | 0.999508024785508 | 796 | 0.998672117132079 |
| Same 31 in frozen self-comparison | 26/26 | 3.139952959053/3.143498122594 | 1.001129049889188 | 26 | 1.001716738407931 |
| Outside declared 31 | 770/769 | 13.760201117462/13.771708566152 | 1.000836284919929 | 768 | 1.002298460580037 |

SGM uses shift one and exactly 60 seconds for every unfinished/wrong/error row. Actual wall times remain available separately. Raw-summary means are 13.409398220119552/13.409027820602516, ratio 0.999972377618223; the difference from CSV means reflects time rounding.

There are no clear completion changes. All three full-set flips are borderline under the fixed finished-arm >55-second rule:

| Instance | Class base/candidate | Wall base/candidate (s) | Nodes base/candidate | Candidate incumbent | Candidate bound |
|---|---|---:|---:|---:|---:|
| p_ball_30b_5p_3d_m | limit/solved | 60.04/59.62 | 11124/11498 | 8.218287544216 | 8.218287544216 |
| crudeoil_lee2_09 | solved/limit | 59.87/60.06 | 204/119 | 101.174566259022 | 102.800238963156 |
| crudeoil_lee3_05 | solved/limit | 59.77/60.07 | 413/215 | 85.4489133394566 | 85.9201176841668 |

Both crude-oil models maximize and retain their stored incumbents. Their candidate bounds are valid upper bounds; neither proof is completed. The node deficits are 85/204 = 41.6667% and 198/413 = 47.9419%. Packing retains incumbent 8.218287544216 and closes its bound to that value. All three processes return zero and are not killed. No pair in any class exceeds both strict slowdown thresholds (candidate >2 times base and >5 seconds more), using either exact CSV decimal comparisons or unrounded raw wall times; none does in common-finished rows either.

The declared 31-case family remains 26 solved and five limited. Six solved cases move from positive nodes to zero: `graphpart_2g-0044-1601`, `graphpart_2g-0055-0062`, `graphpart_2pm-0044-0044`, `graphpart_2pm-0055-0055`, `graphpart_3g-0234-0234` and `graphpart_3pm-0234-0234`. Their candidate times are 0.03 seconds. This is an observation, not an inferred server activation counter. All 794 common-finished rows retain exact status/objective/bound fields; only those six rows change nodes. Moderate increases elsewhere in the cohort remain below and are included in its aggregate.

| Declared case | Class base/candidate | Time base/candidate (s) | Nodes base/candidate | Objective base/candidate | Bound base/candidate |
|---|---|---:|---:|---:|---:|
| graphpart_2g-0044-1601 | solved/solved | 0.06/0.03 | 1/0 | -954077.0/-954077.0 | -954077.0/-954077.0 |
| graphpart_2g-0055-0062 | solved/solved | 0.36/0.03 | 1/0 | -1484348.0/-1484348.0 | -1484348.0/-1484348.0 |
| graphpart_2g-0066-0066 | solved/solved | 0.41/0.46 | 3/3 | -2865560.0/-2865560.0 | -2865560.0/-2865560.0 |
| graphpart_2g-0077-0077 | solved/solved | 3.57/3.67 | 1/1 | -3282435.0/-3282435.0 | -3282435.0/-3282435.0 |
| graphpart_2g-0088-0088 | solved/solved | 0.97/0.97 | 5/5 | -5935341.0/-5935341.0 | -5935341.0/-5935341.0 |
| graphpart_2g-0099-9211 | solved/solved | 3.17/3.22 | 34/34 | -5070020.0/-5070020.0 | -5070020.0/-5070020.0 |
| graphpart_2g-1010-0824 | solved/solved | 1.25/1.27 | 4/4 | -7024864.0/-7024864.0 | -7024864.0/-7024864.0 |
| graphpart_2pm-0044-0044 | solved/solved | 0.06/0.03 | 1/0 | -13.0/-13.0 | -13.0/-13.0 |
| graphpart_2pm-0055-0055 | solved/solved | 0.51/0.03 | 3/0 | -20.0/-20.0 | -20.0/-20.0 |
| graphpart_2pm-0066-0066 | solved/solved | 0.62/0.62 | 4/4 | -29.0/-29.0 | -29.0/-29.0 |
| graphpart_2pm-0077-0777 | solved/solved | 0.97/1.02 | 5/5 | -40.0/-40.0 | -40.0/-40.0 |
| graphpart_2pm-0088-0888 | solved/solved | 0.92/0.97 | 6/6 | -55.0/-55.0 | -55.0/-55.0 |
| graphpart_2pm-0099-0999 | solved/solved | 2.22/2.27 | 15/15 | -64.0/-64.0 | -64.0/-64.0 |
| graphpart_3g-0234-0234 | solved/solved | 0.62/0.03 | 7/0 | -1952753.0/-1952753.0 | -1952753.0/-1952753.0 |
| graphpart_3g-0244-0244 | solved/solved | 0.62/0.62 | 7/7 | -2725383.0/-2725383.0 | -2725383.0/-2725383.0 |
| graphpart_3g-0333-0333 | solved/solved | 0.57/0.51 | 5/5 | -1882389.0/-1882389.0 | -1882389.0/-1882389.0 |
| graphpart_3g-0334-0334 | solved/solved | 2.32/2.37 | 90/90 | -3410696.0/-3410696.0 | -3410696.0/-3410696.0 |
| graphpart_3g-0344-0344 | solved/solved | 2.87/2.92 | 9/9 | -5301516.0/-5301516.0 | -5301516.0/-5301516.0 |
| graphpart_3g-0444-0444 | solved/solved | 14.09/13.94 | 532/532 | -7603756.0/-7603756.0 | -7603756.0/-7603756.0 |
| graphpart_3pm-0234-0234 | solved/solved | 0.41/0.03 | 3/0 | -20.0/-20.0 | -20.0/-20.0 |
| graphpart_3pm-0244-0244 | solved/solved | 0.72/0.72 | 7/7 | -28.0/-28.0 | -28.0/-28.0 |
| graphpart_3pm-0333-0333 | solved/solved | 0.92/0.92 | 22/22 | -26.0/-26.0 | -26.0/-26.0 |
| graphpart_3pm-0334-0334 | solved/solved | 2.47/2.47 | 48/48 | -36.0/-36.0 | -36.0/-36.0 |
| graphpart_3pm-0344-0344 | solved/solved | 8.88/8.78 | 530/530 | -48.0/-48.0 | -48.0/-48.0 |
| graphpart_3pm-0444-0444 | limit/limit | 60.24/60.2 | 1388/1401 | -65.0/-65.0 | -71.4375/-71.4375 |
| graphpart_clique-20 | solved/solved | 0.97/0.97 | 111/111 | 147.0/147.0 | 147.0/147.0 |
| graphpart_clique-30 | solved/solved | 10.64/10.08 | 384/384 | 495.0/495.0 | 495.0/495.0 |
| graphpart_clique-40 | limit/limit | 60.13/60.12 | 601/601 | 1501.0/1501.0 | 694.75/694.75 |
| graphpart_clique-50 | limit/limit | 60.07/60.08 | 425/423 | 3068.0/3068.0 | 776.5/776.5 |
| graphpart_clique-60 | limit/limit | 60.1/60.11 | 138/143 | 6764.0/6764.0 | 496.75520582417/767.127071757927 |
| graphpart_clique-70 | limit/limit | 60.13/60.1 | 118/120 | 12644.0/12644.0 | 535.739287378548/535.739287378548 |

Among 800 paired limits, 758 have references. Incumbents occur in 634 base and 632 candidate cases: seven improve, seven worsen, 620 agree and 166 are missing in both. Bounds improve on 68, worsen on 91, agree on 581 and are missing on 60. Mean final gaps are 0.6452948750721937/0.6451693253761817; primal gaps 0.33347186381829375/0.3371438462103666; dual gaps 0.5094825630916213/0.5094093945119103. Counts/means agree with the saved summary, and the JSON retains every changed row and the same-cohort frozen-self comparison. This progress is mixed.

All five declared paired limits have references and incumbents in both arms. Their incumbents agree; four bounds agree and the bound on `graphpart_clique-60` improves from 496.75520582417 to 767.127071757927. Mean final gaps are 0.6516694181967029/0.6436749810017367; primal gaps agree at 0.27326588228591786; dual gaps are 0.5916168406996217/0.5780643662167266. No per-row cause is assigned.

The five inherited wrong rows remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent`. Their class/status/objective/bound/nodes agree across both current arms and both frozen-self arms. The same documented reference/tolerance triggers persist: emfl's listed feasible value conflicts with the reported proven optimum; the next three have known small feasibility-tolerance issues; sepasequ has the README's documented tiny feasibility violation. There is no new reference-direction/tolerance issue or strict primal/dual inversion. Scalar checks do not independently verify every returned point's feasibility.

All seven errors are inherited: `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh` report `unsupported: tanh`; `fuzzy` reports `unsupported: vararg expression`. These return zero with no final status/scalars. `batchs201210m` and `wastewater12m2` return 255 and terminate with `SCIP Error (-6): error in LP solver`; the exact native fragments identify unresolved numerical trouble at node 688 / LP 2021 and node 1616 / LP 8016. LP 2021/8016 are identifiers, not return codes. Exact diagnostics/raw records are retained. The same six hard-killed names occur in both arms: `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, `saa_2`. They have rc -9 and null final scalars. Per-arm return-code counts are 1601 zero, two 255 and six -9.

Separate baseline-only diagnostic 40555497107 also has both crude-oil losses and the packing gain; every candidate class outside the declared 31-name family matches that control. That is descriptive class agreement, not identical wall time, proof progress or a causal explanation assigned by this audit. The diagnostic has crudeoil2/3 at 145/225 nodes and bounds 102.647607564523/85.9201176841668, while packing completes at 59.76 seconds. Wastepaper completes at 58.05 seconds/18671 nodes in the diagnostic and 58.05 seconds/18671 nodes in this feature run. The JSON retains exact four-target and cohort context rows. The control is not another feature measurement, affected cohort, replacement baseline/noise reference or adjusted score; no feature result is removed or credited to a source policy.

Reproduce the CSV/metadata/statistics and unrounded wall checks:

```sh
python /home/sgusev/work/minlp-campaign/baseline-audit/scip_potts_review.py /path/to/report --output audit.json --raw-jsonl /path/to/bench-40562017755/results.jsonl
```

The separate classification script takes repository root, feature raw path and prior diagnostic raw path; its complete command is in `report-data-review-scip-potts-classification.md`. Main script SHA-256: `ee8c9361778b5e004fabab5f92a0eaf3526adc69214eb00657dbad4984b75e69`; independent classification script SHA-256: `eeefd6053f3df48ef4643939c7b73bb026b8fbabaf8fc696616d81ff4fff5b1e`.

## Input bindings

| Input | SHA-256 |
|---|---|
| `data/scip-potts-elimination/40562017755/instances.csv` | `2f0a0cbd986feac6ad7713f28f4d194a16d1880d921ee4ee1cc049a4820718bf` |
| `data/scip-potts-elimination/40562017755/summary.json` | `1ec07f92429d2d3fc0819c10e33832674cd56850046b24f0743aad1b283f3a49` |
| `data/scip-potts-elimination/40562017755/report.md` | `7415f6b1e0e674478438c9c0f4102cf32efd5e6f880c7a81cba70d5a5fa62096` |
| `data/scip-potts-elimination/40562017755/run.json` | `b7108fdd2f0d25424db3d5cc5663d7f01f8b56442b0832518039048d35cfb137` |
| `data/scip-baseline/40077599340/instances.csv` | `a63d24027d7714dc51f1fad0d4a5863e43bdc1caf6a5c5d69fec3135941bbffe` |
| `data/scip-baseline/40077599340/run.json` | `74233b4bea763b8cb31ae4fdcff4941c178ba1330bc2689416b34e8ae006c328` |
| `data/scip-potts-elimination/declaration/affected.txt` | `b1acc2a336eb6b826e159f5264861e80c47346e50d271427c44d30d70c71ce86` |
| `data/baseline-audit/objective-senses.csv` | `88d9b271e0f15f192f8c900c3eefd9467049270a6727988550a8ec672f545b74` |
| `../README.md` | `7fe784da00cae72dc5ca699509b06c127f2039dc4ce24ace937b559400b4b9d0` |
| `data/scip-baseline-diagnostic/40555497107/instances.csv` | `cb83018b94ef938db8e39c57c613c11740f919c42ef1021236521c83e5a0c43e` |
| `data/scip-baseline-diagnostic/40555497107/run.json` | `98c39b2586cd6f55c076f64b723b7a9a5318f9e77d81e16fe96f9374ac2620cb` |
| Feature raw JSONL | `f1d19c1a8787910686535b0b20a270333e81dbd6152210ac1b9c8915b610ca24` |
| Independent classification JSON | `15e38f4cb14f1ad59b34059a84801b4717fff90f8faa24cfeb3d7dd94a673c1e` |
