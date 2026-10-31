# Native integer-quadratic repeat: independent saved-data audit

PASS for run 40558754978 at candidate `e7656bcdfcac49d6eeed20e714bc23d7b609976e`. This audit recomputes statistics directly from CSV using a standalone standard-library script and independently checks all 3,218 raw classifications. No report-calculator or harness functions, solver runs or source tests are used. The initial feature measurement and separate baseline diagnostic are context only; no causal, policy-credit or ON/OFF conclusion follows.

Metadata confirms frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty base options, exactly `presolving/integerquadratic/enabled=TRUE`, full 1609, 60 seconds, 48 workers, memory 16000 MB and recipe `ec76801e5129`. Host, platform, CPU set and shift match the frozen comparison contract. The stored base is reused from 40077599340. All 11,263 base CSV fields match that self-comparison; independently, every complete raw base JSON record and original line bytes match the preserved base in diagnostic 40555497107.

| View | Finished base/candidate | SGM base/candidate (s) | Ratio | Common finished | Common ratio |
|---|---:|---:|---:|---:|---:|
| Full | 796/795 | 13.403075313482/13.352237992245 | 0.996207040544980 | 795 | 0.989745509754112 |
| Declared 15 | 15/15 | 0.771646541546/0.041110124183 | 0.053275848422035 | 15 | 0.053275848422035 |
| Frozen self-comparison full | 796/796 | 13.403075313482/13.396481332630 | 0.999508024785508 | 796 | 0.998672117132079 |
| Same 15 in frozen self-comparison | 15/15 | 0.771646541546/0.772624276982 | 1.001267076807802 | 15 | 1.001267076807802 |
| Outside declared 15 | 781/780 | 13.689916582981/13.710990877935 | 1.001539402729450 | 780 | 1.004192077840880 |

SGM uses shift one and exactly 60 seconds for every unfinished/wrong/error row. Actual times are retained in the row audits. Raw-summary SGM is 13.409398220119552/13.359066672872796 (ratio 0.996246546905346); its difference from the CSV figures reflects time rounding.

There are no completion gains and one borderline loss: `crudeoil_lee2_09`, solved/optimal at 59.87 seconds and 204 nodes in the stored base, limited at 60.06 seconds and 131 nodes in the repeat. The node deficit is 73/204 = 35.7843%. This maximization model retains incumbent 101.174566259022; the candidate upper bound is 102.800238963156, gap 0.015814. Both processes return zero and are not killed. This is a proof-completion loss, not a worse reported incumbent. No pair exceeds both strict slowdown thresholds (candidate >2 times base and >5 seconds more), across all CSV classes or unrounded raw wall times; none occurs in common-finished rows either.

Every declared case remains solved. The current declaration equals the initial fifteen-name declaration, and all fifteen candidate class/status/time/objective/bound/node fields exactly equal the initial rounded CSV observations. Nine models move from positive nodes to zero versus the stored base; six retain their node count. The only exact common-finished objective/bound difference is `nvs11`, -431.000000000003 versus -431.0, far below tolerance; all common-finished statuses agree. No server activation counter is inferred from zero nodes.

| Declared case | Time base/candidate (s) | Nodes base/candidate | Candidate objective = bound |
|---|---:|---:|---:|
| nvs03 | 0.03/0.03 | 1/1 | 16.0 |
| nvs10 | 0.03/0.03 | 1/0 | -310.8 |
| nvs11 | 0.06/0.03 | 1/0 | -431.0 |
| nvs12 | 0.12/0.03 | 5/0 | -481.2 |
| nvs13 | 0.36/0.03 | 21/0 | -585.2 |
| nvs15 | 0.06/0.06 | 1/1 | 1.0 |
| nvs17 | 2.27/0.03 | 90/0 | -1100.4 |
| nvs18 | 0.67/0.03 | 62/0 | -778.4 |
| nvs19 | 3.27/0.03 | 167/0 | -1098.4 |
| nvs23 | 6.22/0.06 | 343/0 | -1125.2 |
| nvs24 | 13.34/0.06 | 986/0 | -1033.2 |
| st_miqp1 | 0.03/0.03 | 0/0 | 281.0 |
| st_test6 | 0.03/0.03 | 0/0 | 471.0 |
| st_testgr1 | 0.11/0.11 | 12/12 | -12.8116 |
| st_testph4 | 0.03/0.03 | 1/1 | -80.5 |

Among 801 paired limit cases, 759 have references. Incumbents are present on 635 base and 631 candidate rows: seven improve, nine worsen, 619 agree and 166 are missing in both. Bounds improve on 66, worsen on 89, agree on 585 and are missing on 61. Mean final gaps are 0.6457377029435143/0.6482774653515297; primal gaps 0.3330325069489679/0.33697563343529113; dual gaps 0.5101288311244387/0.5100096073685639. These counts and means agree with the saved summary. JSON retains every changed limit row plus the same-cohort frozen-self comparison. Limited progress is mixed.

The five inherited wrong rows are `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent`. Their statuses, objective/bound and nodes agree across stored base, candidate, both frozen-self arms and the initial candidate. Their reference/tolerance triggers and README explanations remain baseline issues: the emfl listed feasible value conflicts with the reported proven optimum; the middle three involve small feasibility tolerances; sepasequ has the documented tiny feasibility violation. No new reference-direction/tolerance trigger occurs, and there is no strict primal/dual inversion. These scalar checks do not independently prove every returned point feasible.

All seven errors remain inherited: the four `ann_*_tanh` inputs report `unsupported: tanh`, and `fuzzy` reports `unsupported: vararg expression` (return code zero, no final scalar/status fields). `batchs201210m` and `wastewater12m2` return 255 and terminate with `SCIP Error (-6): error in LP solver`; their native diagnostics identify unresolved numerical trouble at node 688 / LP 2021 and node 1616 / LP 8016. The LP numbers are identifiers, not return codes. Exact raw fragments/records and all scalar fields are retained in the JSON and independent classification receipt. The same six names are hard-killed in both arms with rc -9; per-arm return codes remain 1601 zero, two 255 and six -9.

Initial run 40530506259 is retained, not superseded. Its full ratio was 0.9945431472016864, with two crude-oil losses and a borderline packing gain; the repeat also finishes 795 cases but has only the first crude-oil loss. Initial-to-repeat classes differ on exactly crudeoil_lee3_05 and packing. In the repeat, crudeoil_lee3_05 finishes at 59.63 seconds / 413 nodes with unchanged incumbent/bound 85.4489133394566; packing stays limited at 60.05 seconds / 11319 nodes with incumbent 8.218287544216 and bound zero. Wastepaper finishes at 58.23 seconds / 18671 nodes with unchanged objective/bound. The initial/repeat exact candidate-field difference counts are 2 classes, 2 statuses, 16 objectives, 203 bounds, 438 nodes and 959 times. These are separate-run observations and identify no cause.

Shared baseline-only diagnostic 40555497107 remains a separate control, not a feature cohort or replacement baseline/noise reference. It limits crudeoil2/3 at 60.06/60.08 seconds and 145/225 nodes, solves packing at 59.76 seconds / 11498 nodes and solves wastepaper at 58.05 seconds / 18671 nodes. No control-adjusted feature counts or ratios are constructed. The JSON retains exact context rows for these four names and all declared cases across initial, repeat and diagnostic, without assigning policy or causal credit.

Reproduce CSV/metadata/statistics and unrounded wall-time checks:

```sh
python /home/sgusev/work/minlp-campaign/baseline-audit/scip_integer_quadratic_repeat_review.py /path/to/report --output audit.json --raw-jsonl /path/to/bench-40558754978/results.jsonl
```

The separate classification script takes the repository root, new raw path and prior diagnostic raw path. Its complete command and raw-classification details are in `report-data-review-scip-integer-quadratic-repeat-classification.md`. Portable script SHA-256: `37eaec9d206d978221cd382f15f53d6fb5404c6714462529e8e9de905f045233`; independent classification script: `8ce8ced5471d603332a86655fbf62a43f0de3f8789957e22f7161f9084202f6c`.

## Input bindings

| Input | SHA-256 |
|---|---|
| `data/scip-integer-quadratic/40558754978/instances.csv` | `3c6eca009e3fa7f0a5bdde5d2193d93b6b4f652564af3a9bc85b5caf1281e274` |
| `data/scip-integer-quadratic/40558754978/summary.json` | `64014693625ab749253493b0da4e576c4be6c9e5b20c86661bd4783ca2e80437` |
| `data/scip-integer-quadratic/40558754978/report.md` | `6017ce0eea58e7976a844dbecdf91a1710d6cfa9a858ba43ca117fce6db5e88c` |
| `data/scip-integer-quadratic/40558754978/run.json` | `ce869bd8afbf22f37efb237c2a5a3834631cb2fa2225f67dc3e0efba068e1595` |
| `data/scip-baseline/40077599340/instances.csv` | `a63d24027d7714dc51f1fad0d4a5863e43bdc1caf6a5c5d69fec3135941bbffe` |
| `data/scip-baseline/40077599340/run.json` | `74233b4bea763b8cb31ae4fdcff4941c178ba1330bc2689416b34e8ae006c328` |
| `data/scip-integer-quadratic/declaration/e7656bcdfcac49d6eeed20e714bc23d7b609976e/affected.txt` | `8c9301f43640f4600f2ab89b3e291196f73d53cfd274728bfd3bdd1bcf96cc13` |
| `data/scip-integer-quadratic/declaration/b67082bb0c61ccc71269f28c00b6e3eb228eb4c1/affected.txt` | `8c9301f43640f4600f2ab89b3e291196f73d53cfd274728bfd3bdd1bcf96cc13` |
| `data/baseline-audit/objective-senses.csv` | `88d9b271e0f15f192f8c900c3eefd9467049270a6727988550a8ec672f545b74` |
| `../README.md` | `7fe784da00cae72dc5ca699509b06c127f2039dc4ce24ace937b559400b4b9d0` |
| `data/scip-integer-quadratic/40530506259/instances.csv` | `1eb06e6649432069cb06f94292d435216b0c932faf3e0f54cc359f697a45669c` |
| `data/scip-integer-quadratic/40530506259/run.json` | `1cd508fdecf8ad1dcc9effbd9110929ee6fd466c2b266f566419b659b75f84b7` |
| `data/scip-baseline-diagnostic/40555497107/instances.csv` | `cb83018b94ef938db8e39c57c613c11740f919c42ef1021236521c83e5a0c43e` |
| `data/scip-baseline-diagnostic/40555497107/run.json` | `98c39b2586cd6f55c076f64b723b7a9a5318f9e77d81e16fe96f9374ac2620cb` |
| Repeat raw JSONL | `32f50a632df8e9506715a8c8b5d1273b5fcaa18bdc9b1b68ab6ed7af1e8df2ca` |
| Independent classification JSON | `267188d5305fcd66215034e4a0c3f6669aa841224364b4ee1a6c1a0ba796a916` |
