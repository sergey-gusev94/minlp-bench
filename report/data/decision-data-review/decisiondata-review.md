# Independent review of four completed Discopt decisions

Reviewer: GPT gpt-6.1-sol. This is an independent data and decision review, separate from implementation authorship and from the report calculator. No report, solver source, ledger, branch default, PR, remote workflow or operational authorization was changed.

Disposition: the archived data support the four stated recommendations: integer-energy **off**, grid-counts **on**, diagonal-attainment **on by explicit narrow judgment**, and integer-quadratic **on**. These are recommendations for unmerged PRs. They do not claim merged code or authorize a default change. No blocking data/report discrepancy was found.

## Method and immutable inputs

The standalone `audit.py` in this directory parses archived CSVs directly and imports neither the harness nor report calculator. It independently computes 1-second shifted geometric means from CSV times, charging every unfinished class at 60 seconds; finished means solved or unverified. It computes the intersection of finished rows, gains/losses, all class flips, >55-second borderline flips, and every raw-time slowdown greater than 2x and costing more than 5 seconds. It recomputes all paired-limit incumbent/bound changes and mean gaps using the pinned objective sense and documented check tolerance `1e-6 + 1e-4*max(1,abs(value))`. Exact results, instance lists and artifact/report snapshot hashes are in `audit.json` and the four per-feature `audit.json` files.

Every run has exactly 1,609 unique names matching self-comparison 40441271447. Every base/reference field matches that self-comparison CSV byte-for-byte. Metadata confirm frozen base `8740242d1688072bd9b444cc106a5b2370ccad86`, full set, 60 seconds, 48 workers, 16,000 MB, empty base options, stored base reuse from 40441271447, common host dantzig, common result recipe `c83b22f43a69`, and each exact declared candidate switch/commit. Both self-comparison arms use the frozen base SHA. The harness commits differ only in report/protocol/documentation: the relevant `bench.py`, build recipe and workflow are unchanged between the recorded baseline and feature harness commits.

The four protocol artifacts are present for each run: `instances.csv`, `run.json`, `summary.json`, and `report.md`. The result artifacts contain no solver output/activation trace and cannot independently verify returned witnesses or hard-kill details. Local activation evidence supports the mechanism; these measurements support the reported instance effects.

| Feature | Run | Candidate SHA | CSV SHA-256 |
|---|---|---|---|
| integer-energy | 40456908790 | `79313220d892c26cfb467429cd772c05d915a4e5` | `8507925dbeb7200bf9d1902a3483f0d3d90e794cec75cc23427eedc1fa071c3c` |
| grid-counts | 40457246063 | `c50a3fbf8c990a530615c1d61e452fda01ac8f63` | `b016d395f5bbd7403ce1a95f246d6752e0db0358f4b5fe08295d67b0ef6d0bba` |
| diagonal-attainment | 40457775266 | `546f119c5b118e8566d8afc99c71b0dbf7907106` | `96fedf80d8e552f47917aa8f07c1f04b80f2e25d4b347d2fc8f1d2977cff9b1c` |
| integer-quadratic | 40463321645 | `be321d7d363e479be17501eb2e7cc208d78f958b` | `b8ec812aa4a468aaad7d580d4c8c7a2c4dc5a82b2ab2cab247cdf8d111803c19` |

Self-comparison CSV SHA-256: `9bc5f390d3132a6087b7606a9d310f0fc5e63e75bd99a311d7d589378a5fe937`. Pinned objective-senses CSV SHA-256: `88d9b271e0f15f192f8c900c3eefd9467049270a6727988550a8ec672f545b74`. All four hashes of every run artifact and reviewed chapter/generated analysis are in the JSON receipt; this binds the review even while report editing continues.

## Independently recomputed timing and completion metrics

| Feature | Finished base/candidate | Full SGM base/candidate (s) | Full ratio | Common-finished ratio | Affected count | Affected ratio | Same affected baseline-noise ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| integer-energy | 605/605 | 23.281522658/23.295198576 | 1.000587415 | 1.001849979 | 6 | 0.975960711 | 0.975960711 |
| grid-counts | 605/610 | 23.281522658/23.035831629 | 0.989446952 | 0.998657650 | 6 | 0.035397444 | 1.001170342 |
| diagonal-attainment | 605/605 | 23.281522658/23.294703512 | 1.000566151 | 1.001782980 | 1 | 0.067472306 | 1.000000000 |
| integer-quadratic | 605/605 | 23.281522658/23.172713635 | 0.995326379 | 0.985342633 | 15 | 0.379883657 | 0.997209789 |

The unchanged-baseline full CSV ratio is 1.000258475; its 605-common-finished ratio is 1.000813817. Feature and baseline archived summaries compute SGM from unrounded raw durations; the report correctly recomputes from the 0.01-second CSV, so the displayed CSV means differ slightly from summary.json. This expected precision difference is not a data error. Diagonal’s one-case affected ratio is shown here only as an arithmetic diagnostic; it is not used as meaningful aggregate subset evidence.

## Correctness, losses and slowdowns

All four archived runs have zero wrong/error classes, and independent reference checks find no infeasibility claim contradicted by a known feasible point, bound cutting a reference feasible value, objective beating a proven reference bound beyond tolerance, or claimed optimum worse than a reference feasible value. No reported incumbent appears for a reference-proven infeasible case. This checks reference compatibility, not the full mathematical feasibility of returned points.

All runs have **zero lost instances, zero borderline class flips and zero qualifying >2x/>5-second slowdowns**, even when raw limited-run times are included in the slowdown screen. Grid has exactly five gains, all far from the 55-second borderline. No loss or qualifying slowdown remains unexplained. Base/candidate class counts are 604 solved + 1 unverified + 1004 limited except grid candidate, which has 609 solved + 1 unverified + 999 limited.

Three tiny bound/incumbent inversions occur in baseline observations: ex1265a (about 1.8e-15), st_miqp5 (about 5.9e-7), st_testgr1 (about 5.3e-15). All are far below the harness tolerance. Grid, diagonal and Q03 retain the exact same values; energy retains the latter two and removes the ex1265a inversion. None is a new wrong result. There are no material internal bound/incumbent inversions.

Some diagonal finished cases cost more than five additional seconds (syn20m04m: 21.80 to 27.70; house: 19.15 to 24.96), but neither exceeds 2x. The report’s combined-threshold statement is accurate; it does not mean every individual duration is unchanged. Many limited raw times exceed 60 seconds in both arms; they are charged exactly 60 in decision SGM, and the report does not turn those wall-clock overruns into feature speed claims.

## Independent paired-limit recomputation

| Feature | Both limited | Reference-known | Incumbents B/C | Incumbents better/worse/equal/missing | Bounds better/worse/equal/missing |
|---|---:|---:|---:|---:|---:|
| integer-energy | 1004 | 962 | 554/552 | 5/6/544/449 | 66/49/621/268 |
| grid-counts | 999 | 957 | 549/549 | 4/6/542/447 | 59/40/631/269 |
| diagonal-attainment | 1004 | 962 | 554/553 | 4/3/548/449 | 51/45/639/269 |
| integer-quadratic | 1004 | 962 | 554/552 | 8/11/539/446 | 52/60/623/269 |

| Feature | Mean final gap B/C | Mean primal gap B/C | Mean dual gap B/C |
|---|---:|---:|---:|
| integer-energy | 0.824521441/0.823905309 | 0.473976145/0.475995010 | 0.704472912/0.704397633 |
| grid-counts | 0.824305609/0.823679123 | 0.475948139/0.476370893 | 0.703620474/0.702393434 |
| diagonal-attainment | 0.824521441/0.825237612 | 0.473976145/0.475144917 | 0.704472912/0.704347518 |
| integer-quadratic | 0.824521441/0.824834469 | 0.473976145/0.476666622 | 0.704472912/0.704646841 |

Every independently calculated paired-limit count and mean matches the copied summary. The report appropriately avoids attributing these fluctuations outside declared cohorts to the exact specialized mechanism. The self-comparison itself has 9 better/4 worse incumbents and 28 better/32 worse bounds, so these are not a controlled demonstration of feature causality.

## Decisions and attribution

**Integer-energy — recommend off, overriding numerical on.** All six affected cases retain the same class, status, objective, bound and nodes. The candidate time is 0.67 seconds on every target, exactly matching the unchanged self-comparison candidate observations at CSV precision. The entire 0.975960711 affected ratio is reproduced by baseline subset noise, and there is no completion gain. The report explicitly explains why the numerical 0.98 subset rule is overridden. Retaining off is supported; no feature-specific timing benefit is established.

**Grid-counts — recommend on, matching numerical on.** The six declared cases improve from one to six finished. The five gains are graphpart_clique-30/-40/-50/-60/-70, at 1.02–2.57 seconds and zero nodes, with no losses. The already solved -20 improves 6.27 to 0.82 seconds and 43 to zero nodes. The baseline -30 ends feasible at 39.73 seconds; it is unfinished, not a 60-second timeout. Full ratio 0.989446952 is below 1.01 and the large cohort benefit dwarfs same-subset noise. This satisfies the first default-on rule and supports the stated recommendation.

**Diagonal attainment — recommend on by explicit exception.** nvs09 improves 9.93 to 0.67 seconds, 31 to zero nodes; both unchanged-baseline target times are 9.93 seconds. There is no additional completion and no 2% full improvement, and one instance is too small for meaningful aggregate subset thresholds, so the numerical default is off. The chapter explicitly overrides it for the substantial 9.26-second individual benefit, narrow scope and full ratio 1.000566151, with no new wrong/lost/qualifying slowdown. That judgment is supported as a narrow model-specific recommendation, not evidence of a broad speedup.

**Integer quadratic — recommend on, matching numerical on.** All 15 declared rows remain solved. Nine change from positive search nodes to zero. Affected SGM falls 2.434870012 to 0.924967325 seconds versus only 0.997209789 same-cohort self-noise. Largest case nvs24 falls 17.79 seconds/468 nodes to 0.77/zero. Three cohort cases become 0.05 seconds slower with unchanged nodes; all remain in the complete affected table. Full ratio 0.995326379 stays below 1.01 and the affected ratio 0.379883657 is well below 0.98. This meets the second default-on rule and supports the recommendation.

## Report and protocol qualification

Reviewed all four feature chapters, generated full/affected tables, decision ledger, measured-decisions JSON/README, and common measurement limitations. All declared affected names are retained rather than selecting successful observations. There is no unsupported server activation claim: local exact-option checks establish activation, while the server artifact records status, values, timings and nodes. The chapters distinguish numerical defaults from explicit judgments and keep branch switches off and PRs unmerged, as requested. No recommendation is presented as a merged result.

The report acknowledges both development sets have been seen, no held-out evaluation exists, each arm is run once, stored baseline results were measured earlier, and side-by-side self-comparison does not quantify between-run variation. The isolated runs do not establish feature interactions. No repeat run or baseline movement is required by a new wrong result in these four artifacts; none is present.

The “on” label in the ledger is explicitly qualified as a recommendation with PR unmerged and switch still off. It should continue to carry that qualification until the user authorizes integration/default promotion. Future edits to measured values, attribution, affected declarations or decisions require rechecking the snapshot hashes; cosmetic edits do not change this arithmetic review.

Independent calculations found no report disagreement (`report_disagreements=[]` in all four audit objects).

## Separate peer cross-check

At root's explicit delegation permission, `/root/sol_grid_review` separately recomputed integer-energy and grid-counts using `recompute.py`, without importing or consulting the report calculator before saving its independent results. I read both final receipts. Their ratios, class changes, complete limit-result statistics and recommendation judgments agree with this audit. Receipts are `integer-energy/reviewer-data.md` (SHA-256 `a5b2702c4c604a6b2b6b2b00fe4713b330b8fc68d25d5e98e692e01cbfd7388f`) and `grid-counts/reviewer-data.md` (`aeab46cd4894feb974fe0a0584a2d03f50b44e2fb2550631438d70796673caaf`). The separate recomputation script SHA-256 is `601e7ceb0821caff34e57d22868f4511566fbbd7a4eaf437d293c07e7ac8e521`.

The primary standalone `audit.py` SHA-256 is `328b35c3079b1225cc1f5efb714b4555e06a694a0bd16411a7521cdd137ed00d`; its all-four `audit.json` SHA-256 is `65c3876dfae3978b90ab308c700913f0d13c7cf9b534b1865250dfcedaf2ec9c`. No differing result or blocking explanation remains after the separate check.

## Binding to the published report draft

After report draft commit `5aead18ed319be6d850357ff0e5bc5c7985ec69d` became available, I compared its git blobs to every reviewed feature chapter, generated analysis, affected declaration, all sixteen archived run artifacts, the decision ledger, introduction and measured-decisions JSON. Every compared blob matches the independent audit's snapshot hash exactly; `report-commit-binding.json` records each comparison. The verdict therefore binds directly to that report draft and its four recommendation rows, not merely to floating working-tree filenames.

Queued forwarding of review receipts, metadata status or report packaging does not change solver mathematics or the measured candidate SHAs. Such forwarding does not make these unmerged implementations merged or flip their defaults. Any later change to code, measured artifacts, affected membership, numerical decision claims or recommendation meaning requires its own review scope; this receipt makes no advance approval of those changes.
