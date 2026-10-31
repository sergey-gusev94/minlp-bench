# Native finite fibers: independent CSV-only audit

PASS for CSV/metadata/reference/statistical consistency of run 40568108998 at candidate `304aa95078c74478b04279c2d29e9e536c7f2ee8`. The portable standard-library script reads only saved CSV, metadata, summary/report and declaration/reference files. **No raw JSONL is read or classified.** Complete raw classification, correctness/process/loss/slowdown/paired-quality diagnosis and source review are assigned separately. No activation, causal, scope-policy or recommendation inference follows here.

Metadata confirms frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty base options, exactly `presolving/finitefibers/enabled=TRUE`, full 1609, 60 seconds, 48 workers, 16000 MB and recipe `ec76801e5129`. Candidate build suffix is exactly the measured SHA plus recipe. Host, platform, CPU set and shift match the frozen comparison contract. Stored base 40077599340 is reused with its original 2026-10-24T05:03:28.471340 measurement time. All 11,263 base CSV fields and both reference columns agree with the frozen self-comparison. The current and old harness commit IDs differ; no whole-harness identity is claimed or source requalification performed here.

All 1609 names are unique and match the frozen set. The declaration contains 192 unique names, all in the corpus, and is byte-identical to the exact measured-head declaration. A second reviewer independently confirmed these metadata/CSV/declaration facts without accessing raw records or source.

| View | Finished base/candidate | SGM base/candidate (s) | Ratio | Common finished | Common ratio |
|---|---:|---:|---:|---:|---:|
| Full | 796/795 | 13.403075313482/13.360561398689 | 0.996828047757839 | 794 | 0.991384516766208 |
| Declared 192 | 149/149 | 3.279379669032/3.168103917704 | 0.966068048668271 | 149 | 0.932825195220080 |
| Frozen self full | 796/796 | 13.403075313482/13.396481332630 | 0.999508024785508 | 796 | 0.998672117132079 |
| Same 192 in frozen self | 149/149 | 3.279379669032/3.274053326722 | 0.998375807973455 | 149 | 0.996772994580940 |
| Outside declared 192 | 647/646 | 15.977452053591/15.981073682463 | 1.000226671240215 | 645 | 1.000625154602342 |

The full CSV has 796→795 solved, 801→802 limited, and the same five wrong/seven errors; no unverified rows occur. The cohort remains 149 solved and 43 limited with no cohort completion flips. All 192 affected and frozen-self rows remain in JSON. SGM uses shift one, actual CSV time for finished rows and exactly 60 seconds for every other class. The supplied summary's unrounded-artifact SGM is 13.409398220119552/13.36745179184785, ratio 0.9968718634808857; CSV rounding explains the difference. This audit did not recompute raw-record means.

| Full CSV completion flip | Class base/candidate | Wall base/candidate (s) | Nodes base/candidate | Candidate objective | Candidate bound |
|---|---|---:|---:|---:|---:|
| squfl030-150persp | limit/solved | 60.23/60.18 | 4/5 | 430.557993505906 | 430.557993505906 |
| crudeoil_lee2_09 | solved/limit | 59.87/60.07 | 204/116 | 101.174566259022 | 102.800238963156 |
| crudeoil_lee3_05 | solved/limit | 59.77/60.07 | 413/247 | 85.4489133394566 | 85.903516335253 |

All three flips are borderline under the fixed finished-arm >55-second rule and outside the declared 192. The gain squfl030-150persp closes the bound to its unchanged reported incumbent at five nodes. Its finished SGM contribution is the actual 60.18 seconds, not a 60-second cap; the unfinished base contribution is 60. Neither its route nor the crude-oil loss mechanisms are diagnosed in this CSV review. The CSV-only all-class strict >2x and >5-second screen has no rows; unrounded raw slowdown auditing belongs to the assigned reviewer.

Prominent cohort observations include gear2 (6.52→0.06 seconds, 14806→1 nodes), gear (5.58→0.06 seconds, 14765→0 nodes) and gear3 (5.47→0.03 seconds, 14866→0 nodes). These observations do not identify server activation. All 794 common-finished status strings agree; exact CSV strings differ on six objectives, six bounds and twelve node counts. Every difference is retained in JSON.

Reference checks normalize minimization/maximization and use `1e-6 + 1e-4*max(1,abs(reference))`. Only the five inherited CSV reference/tolerance triggers remain: emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc, hybriddynamic_varcc and sepasequ_convent. Their class/status/objective/bound/node fields, and those of the seven error names, agree across current arms and frozen-self arms. No additional CSV trigger or strict primal/dual inversion occurs. In particular the squfl candidate's objective differs from the listed bound reference by about 0.01856, below the reference tolerance about 0.04306. This check does not establish point feasibility or replace independent raw correctness review. Killed counts in the summary are retained as unverified artifact fields here; raw diagnostics and return codes were not read.

Full paired limits total 800, with 758 references. Incumbents occur in 634 cases per arm: seven improve, four worsen, 623 agree and 166 are missing in both. Bounds improve on 73, worsen on 80, agree on 587 and are missing on 60. Mean final gaps are 0.6465427310090962/0.6461509711417908; primal gaps 0.33347186381829375/0.3331163619724815; dual gaps 0.5107995046684436/0.5105800813912553. Counts and means match the supplied summary.

Within 43 cohort paired limits, 41 have references and incumbents are present in 40 per arm: one improves, 39 agree and three are missing in both. Bounds improve on six, worsen on seven and agree on 30. Mean final gaps are 0.6429531569941381/0.6427157751341989; primal gaps 0.3509596470363214/0.3509519297429992; dual gaps 0.5655732729375228/0.5653033703048782. JSON retains changed rows and same-cohort frozen-self comparisons for consistency checking; the complete quality/loss interpretation remains separately assigned.

All saved summary class/gain/loss/wrong lists and paired-limit integer counts/mean gaps agree with these independent CSV calculations. No generated chapter/calculator analysis was present when this audit completed; no calculator was run or imported.

Reproduce:

```sh
python /home/sgusev/work/minlp-campaign/baseline-audit/scip_fibers_csv_review.py /path/to/report --output audit.json
```

Script SHA-256: `44d2d242ea8eb90e746523011e60677202154d127b523563227c9e9a426324ee`.

## Input bindings

| Input | SHA-256 |
|---|---|
| `data/scip-finite-fibers/40568108998/instances.csv` | `e3ca0c6035081398cfeea60de86617783afd396f6949a999f14c4c6aae033466` |
| `data/scip-finite-fibers/40568108998/summary.json` | `de7f22439e62cae9455f9708fb7a0c385ea6f62b2b0d7792e6e1652bd0fefd12` |
| `data/scip-finite-fibers/40568108998/report.md` | `52caf842e07829f84eec693630ff5a49dadac2bb091f0ae5b0623db76ed88b2f` |
| `data/scip-finite-fibers/40568108998/run.json` | `85d18faa8241f8e5554b5628107149e7dd2e6ba3bdc355ced8b4fd76a76e26f7` |
| `data/scip-baseline/40077599340/instances.csv` | `a63d24027d7714dc51f1fad0d4a5863e43bdc1caf6a5c5d69fec3135941bbffe` |
| `data/scip-baseline/40077599340/run.json` | `74233b4bea763b8cb31ae4fdcff4941c178ba1330bc2689416b34e8ae006c328` |
| `data/scip-finite-fibers/declaration/affected.txt` | `4ba879f5930e97d4c1260924e269c00d26a13d5686e6e62403505e91450721c8` |
| `data/scip-finite-fibers/declaration/304aa95078c74478b04279c2d29e9e536c7f2ee8/affected.txt` | `4ba879f5930e97d4c1260924e269c00d26a13d5686e6e62403505e91450721c8` |
| `data/baseline-audit/objective-senses.csv` | `88d9b271e0f15f192f8c900c3eefd9467049270a6727988550a8ec672f545b74` |
| `../README.md` | `7fe784da00cae72dc5ca699509b06c127f2039dc4ce24ace937b559400b4b9d0` |
