# Discopt finite fibers: independent saved-data audit

PASS for run 40564946748 at candidate `dc4d20007c040d7a93cf1a84fdac92c63e50f671`. A standalone standard-library script computes statistics directly from CSV; a separate independent script checks all 3,218 raw classifications against README semantics and pinned senses. No report-calculator/harness imports, solver/source tests or shared edits occur. No server activation or recommendation is inferred.

Metadata confirms frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, empty base options, exactly `DISCOPT_FINITE_FIBERS=1`, full 1609, 60 seconds, 48 workers, 16000 MB and recipe `c83b22f43a69`. Host, platform, CPU set and shift match the frozen comparison contract. Stored base 40441271447 is reused, measured 2026-10-27T00:07:36.205065. All 11,263 base CSV fields match the frozen self-comparison. All 1609 complete raw base JSON records and original line bytes match the preserved frozen base in 40544625075.

| View | Finished base/candidate | SGM base/candidate (s) | Ratio | Common finished | Common ratio |
|---|---:|---:|---:|---:|---:|
| Full | 605/605 | 23.281522658206/23.216964446210 | 0.997227062295557 | 605 | 0.991290360477937 |
| Declared 177 | 154/154 | 6.596493781022/6.374034979596 | 0.966276205388655 | 154 | 0.959059944391304 |
| Frozen self full | 605/605 | 23.281522658206/23.287540355910 | 1.000258475263501 | 605 | 1.000813817357800 |
| Same 177 in frozen self | 154/154 | 6.596493781022/6.600347919877 | 1.000584270823706 | 154 | 1.000710888389365 |
| Outside declared 177 | 451/451 | 27.031989533083/27.051124045993 | 1.000707847007961 | 451 | 1.002689601248913 |

Both arms have 604 solved, one unverified and 1004 limit cases. There are no gains, losses, borderline flips, wrong results or errors. Finished includes solved and unverified. SGM uses shift one and exactly 60 seconds for all other classes; actual wall times remain separately retained. Raw-summary means are 23.273515862342773/23.20888756191415 (ratio 0.997223096810517); their difference from CSV means reflects time rounding.

The declaration has 177 unique names, all present in the full corpus. It retains 153 solved, one unverified and 23 limited cases. Every affected and frozen-self row is retained in the JSON. No pair in any class exceeds both strict slowdown thresholds (candidate >2 times base and >5 seconds more), using exact CSV decimal comparisons or unrounded raw walls. None does in common-finished rows either.

Prominent completed-case reductions include nvs16 (13.59→0.67 seconds, 237→0 nodes) and gear2 (5.37→0.72 seconds, 159→0 nodes). All 605 common-finished statuses agree; exact CSV strings differ on nine objectives, thirteen bounds and 29 node counts. Those observations do not establish server activation. The following rows show the largest completed-case time reductions and increases within the declared cohort; all 177 rows remain in the JSON/CSV.

| Case | Wall base/candidate (s) | Nodes base/candidate | Direction |
|---|---:|---:|---|
| nvs16 | 13.59/0.67 | 237/0 | reduction |
| gear2 | 5.37/0.72 | 159/0 | reduction |
| smallinvDAXr3b150-165 | 50.49/49.44 | 32554/32554 | reduction |
| nvs11 | 1.37/0.72 | 7/0 | reduction |
| nvs10 | 1.22/0.62 | 6/0 | reduction |
| st_test1 | 1.22/0.62 | 7/0 | reduction |
| st_e36 | 11.23/10.68 | 109/109 | reduction |
| nvs03 | 1.17/0.67 | 3/0 | reduction |
| nvs15 | 1.17/0.67 | 6/0 | reduction |
| smallinvDAXr2b200-220 | 40.29/39.83 | 20800/20800 | reduction |
| smallinvDAXr2b150-165 | 52.8/54.05 | 30206/30206 | increase |
| nvs05 | 42.43/43.28 | 89/89 | increase |
| cvxnonsep_nsig30 | 39.92/40.54 | 619/618 | increase |
| smallinvDAXr1b200-220 | 34.97/35.57 | 16034/16034 | increase |
| st_e40 | 27.56/28.11 | 9/9 | increase |
| cvxnonsep_nsig40 | 41.53/41.93 | 565/565 | increase |
| smallinvDAXr3b010-011 | 12.73/13.09 | 2721/2721 | increase |
| smallinvDAXr3b200-220 | 30.66/30.92 | 23013/23013 | increase |
| nvs24 | 17.79/18.04 | 468/486 | increase |
| prob02 | 0.77/1.02 | 37/37 | increase |

Scalar checks normalize objective senses and use tolerance `1e-6 + 1e-4*max(1,abs(reference))`. No reference-direction/tolerance issue occurs. Three inherited strict primal/dual inversions have identical values in both arms: ex1265a (~1.78e-15), st_miqp5 (~5.90e-7), st_testgr1 (~5.33e-15), all below tolerance. The aggregate script displays binary64 subtraction; the independent classifier also retains exact decimal-text differences. No new inversion occurs. Every exact objective/bound difference is retained in JSON. Scalar checks do not independently establish every returned point's feasibility.

| Common-finished objective change | Base | Candidate |
|---|---:|---:|
| gear | 1.4562510469423552e-08 | 2.7008571490643814e-12 |
| gear2 | 1.2492237047931615e-07 | 2.7008571490643814e-12 |
| gear3 | 1.4562510469423552e-08 | 2.7008571490643814e-12 |
| nvs04 | 0.720000000000006 | 0.7199999999999992 |
| nvs10 | -310.80000000000007 | -310.8 |
| nvs12 | -481.20000000000005 | -481.2 |
| nvs24 | -1033.1999999508876 | -1033.1999998213823 |
| tln4 | 8.299999999999645 | 8.299999999999432 |
| waterno2_02 | 39.571422006066115 | 39.57142200578958 |

The sole unverified input, ball_mk4_15, remains infeasible at 0.67 seconds and zero nodes in both arms, without an incumbent/bound. Its feasible reference is missing (listed dual 58.828859), so the harness does not verify the infeasibility claim; it counts as finished under the stated rule. The same four hard-killed names have rc -9 and null final scalars in both arms: acopf_caseactivsg70k_qcqp, parabol_p, watercontamination0202, watercontamination0303. All other 1605 processes per arm return zero. No new process anomaly occurs.

Among 1004 paired limits, 962 have references. Incumbents occur in 554 base and 555 candidate cases: six improve, four worsen, 547 agree and 447 are missing in both. Bounds improve on 55, worsen on 45, agree on 637 and are missing on 267. Mean final gaps are 0.8245214412346324/0.823018647768235; primal gaps 0.4739761449581197/0.4731493371516987; dual gaps 0.704472911993327/0.7029855082914188. Counts/means agree with the saved summary. All changed rows and identical-cohort frozen-self comparisons remain in JSON; progress is mixed.

The 23 declared paired limits all have references. Incumbents occur in 17 base and 16 candidate cases: sixteen agree, one worsens by becoming absent, six are missing in both. Bounds improve on three, agree on fifteen and are absent on five. The adverse incumbent row is autocorr_bern30-30: base reports feasible objective -22703.99999999091 at 63.82 seconds; candidate stops at time_limit after 60.66 seconds without an incumbent. Both have seven nodes and bound -818480. This is a limited-progress loss, not a finished-instance loss; no cause is assigned. Cohort mean final gaps are 0.858897422765438/0.8588919712105124; primal gaps 0.26813121312047994/0.31125994585301286; dual gaps 0.8571588479856105/0.8547445951564802.

Reproduce CSV/metadata/statistics and unrounded wall checks:

```sh
python /home/sgusev/work/minlp-campaign/baseline-audit/discopt_fibers_review.py /path/to/report --output audit.json --raw-jsonl /path/to/bench-40564946748/results.jsonl
```

The independent classification script takes repository root, feature raw path and prior frozen-base raw path; its complete command is in `report-data-review-discopt-fibers-classification.md`. Main script SHA-256: `e97adb57fd58803c1bc20bebea73e28a456c907245dbb471fc444e111ca475e8`; classification script: `7b9b4a0cee0271af2b2c78b8786b54fedf7ddf75f73e8e5387d31435cc118af6`.

## Input bindings

| Input | SHA-256 |
|---|---|
| `data/discopt-finite-fibers/40564946748/instances.csv` | `4c4e3762c556bff0f2855c68a2e73b6f9fe3cdab2c340fe0506041867b8ca92a` |
| `data/discopt-finite-fibers/40564946748/summary.json` | `645e10a54b0aa562d24cb8e755c6bb3d8f224b8f565a3042f084a0f4d105e069` |
| `data/discopt-finite-fibers/40564946748/report.md` | `e22ee4b5924a6fd3a642aa63d81ed019726e32220d27b17f9267d4094a4d150d` |
| `data/discopt-finite-fibers/40564946748/run.json` | `6847e7fe4c796f12a4c92cd5766d109f93d9a3331bd346a5ac792e2dabbad9f2` |
| `data/discopt-baseline/40441271447/instances.csv` | `9bc5f390d3132a6087b7606a9d310f0fc5e63e75bd99a311d7d589378a5fe937` |
| `data/discopt-baseline/40441271447/run.json` | `a9786ef89ae2b7be8f192c9425aace8f11bb74ff88719ddf42f7e0174dca2718` |
| `data/discopt-finite-fibers/declaration/affected.txt` | `101ce0ea5361d79f4f2469f4580c0c842df6d662f3910f0a8b8e12667fdc096b` |
| `data/baseline-audit/objective-senses.csv` | `88d9b271e0f15f192f8c900c3eefd9467049270a6727988550a8ec672f545b74` |
| `../README.md` | `7fe784da00cae72dc5ca699509b06c127f2039dc4ce24ace937b559400b4b9d0` |
| Feature raw JSONL | `5a202f50341c3e69109681ea3dca51b96da0c45808f438abc50b06ef096dd237` |
| Independent classification JSON | `4a8212f04d0f829517ed33a5f9f6f0d7d52f92a56b4801b656e5d16f71668174` |
