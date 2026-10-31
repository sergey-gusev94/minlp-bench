# Independent review of three later topic data events

PASS for the bound saved files, with the display-format qualification below. This review covers the three decisions appended after the navigation-only topic migration: native integer energy ON, Discopt finite-energy cover OFF, and final native aliases ON. It does not review the unfinished main topic-current snippets, source or mathematical changes, solver tests, PDF/build or later checkpoint snapshots. No complete raw classification, numerical performance calculation or solver run was repeated.

## Conservation of the historical records

The comparison object is `ee4b8c3319b66d554b9d94c147459e68a5190941`. All seventeen older current-matrix records have the same fields and values apart from `chapter`. Their intermediate migrated records are exactly the first seventeen entries of the current matrix. The 22 historical ledger rows retain every non-`chapter` field, including date, source, baseline, run list, outcome, note and order; only eighteen feature navigation pointers change. The preserved intermediate ledger/matrix and migration receipt keep that navigation-only step separate from the three subsequent data events. The current ledger has 21 feature events and selects twenty current features, sixteen ON and four OFF. The real earlier Boolean OFF event remains before its later ON event.

Every current matrix record agrees with the latest ledger event for its solver and feature. All runtime switch defaults and unmerged status remain unchanged; HiGHS retains simplex. The three new primary metrics, affected metrics, original full/subset self-comparisons and paired-limit fields match their existing generated analyses, and the analyses agree with the copied root receipt metrics. Exact source SHA, baseline, options, full set, 60 seconds and 48 workers agree with retained run metadata.

## Final decisions and used-run roles

- Native integer energy: final root `0c178e5dd40cf5dc51a07edb684ba86d9c822cefdfd4bdc9e5c2149fa5a897cf`, ON agreeing with numerical ON. The chronological list is separate baseline control 40555497107, then feature measurement 40581615311. The primary run is the second entry, not the control.
- Discopt finite-energy cover: final root `91baa3c50eb2ce408dc774cfa95757811845c7f42455b91c5c28bd5927efcef0`, OFF explicitly overriding the mechanical numerical ON. Its sole used run is 40584616452. The two already-short cases save 0.75 rounded seconds; their helper ratio is marked unsuitable as a broad affected aggregate. Full completion classes are unchanged and full/common time is neutral or slower. Measured quality costs remain part of the OFF judgment rather than a mathematical rejection.
- Native aliases: final root `b61e6b548ab488874ea870ea4d15357d26ef0646787a71946e47fc35f5bee750`, ON agreeing with numerical ON. Runs are chronological control 40555497107, USED initial unrestricted 40574992593, then final selective 40589585949. The final source is `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a`; no earlier aliases OFF event is invented. The initial measurement remains evidence for its own source rather than being relabeled wrong or discarded.

The initial Ada data block from the old aliases chapter is retained byte for byte in the new provenance after only heading-level demotion (`section` to `subsection`, `subsection` to `subsubsection`). This includes the three new clear cohort losses, both severe MIS slowdowns, their worsened incumbent and bound values, the 57-case cohort, and all prior adverse quality rows. Current recovery statements remain separate observations from the selective-source repeat and do not establish zero overhead or a unique runtime cause.

## Native energy's unverified classification

`ball_mk4_15` remains class `unverified`, status `infeasible`, with blank candidate objective and bound. Pinned 58.828859 is the reference dual, not a candidate bound. `ball_mk4_10` is separately reference-supported. Generated summaries define finished to include both solved and unverified, so the two clear family finishes are not both relabeled externally verified solves. Current provenance preserves the independent original-row illustration's correct distinction: q is at least zero on integer points and the normalized residual q+1 is at least one. The mathematical context does not replace the missing external infeasibility reference or alter the harness class. The copied illustration receipt is retained as the proof-context authority; this review does not reprove it.

## Adverse quality tables and current provenance

A separate read-only table check verifies all 233 displayed adverse rows and 1,165 sense/reference/value fields against the retained CSV and assigned derived quality audits. The groups are exactly 3 adverse incumbents plus 78 weaker bounds for native energy, 7 plus 50 for Discopt cover, and 8 plus 87 for final aliases. No row is missing, extra or duplicated; name/order, objective sense, missing or infinite references, missing/departed incumbent or bound values, and cohort markers agree. Every generated quality section is included by its current provenance section, along with the full summary and complete declared cohort.

These tables use the existing `.8g` numeric display policy. They match that display policy exactly; they are not verbatim full-precision CSV/reference strings. Exact values remain in the bound CSV and saved audit records. For reader clarity, captions can state that displayed numeric values are rounded; this is a presentation qualification, not a decision or data discrepancy.

Current provenance distinguishes native energy's accepted gain from its Lee losses and uncredited packing change; Discopt cover's OFF override from its real small individual benefit; and final aliases recovery from the initial adverse measurement. No unique cause, zero marginal overhead, control-adjusted score, combined-feature gain, source-default change or merge is asserted. Earlier pending-status sentences are retained inside an explicitly historical provenance section; current assessed subsections follow them.

## Reproduction and scope

```sh
python3 /home/sgusev/work/minlp-campaign/topic-restructure/check-data-events.py /home/sgusev/worktrees/minlp-campaign-report --output /tmp/topic-data-events-review.json
```

Script SHA-256: `f8b0f05974f8f97a3e4d8e9b46c13e1ae649fd1371c6a323f50635328cddc347`. Data-events JSON SHA-256: `6d00af520db1f15f4d95683d4d3b03605283525f06745e520b6138768987e5a3`. Delegated table receipt SHA-256: `5bafe1688e88333a1f3076766eae60b493bd2ff4a9f9260acaf574c998e375f5`.

## Bound report files

- `report/data/topic-restructure/migration/ledger-after-pointer-migration.csv`: `33a481cda1be55fb68b5c72d9caf277c81027c55777c31476f004f91771d61b8`
- `report/data/topic-restructure/migration/matrix-after-pointer-migration.json`: `7b94ec517576180361984093c7d5f9b96df8c7f95ae766697b2b087693e4757e`
- `report/data/campaign-decisions/measured-decisions.json`: `c1b6c722358f14b1db2282eb6920ae927240e9869ec64db8866ca9e761f6f154`
- `report/decisions.csv`: `01a4ecf4ffe75125c87e6e700aa42a5d64b2cc0c537f98563ab5d19971ce87cb`
- `report/data/scip-integer-energy/local/decision-evidence/decision-root-independent.json`: `0c178e5dd40cf5dc51a07edb684ba86d9c822cefdfd4bdc9e5c2149fa5a897cf`
- `report/features/generated/scip-integer-energy/analysis.json`: `b8b6ec29b3158d957a5a7b47a6da66745f13b5c3045d36d5331cee9a1cd1341b`
- `report/data/scip-integer-energy/40581615311/run.json`: `75c07db0e27c01dbf5e02a03b8a74ac70d0a32530ae71393d24c5d23feceb1df`
- `report/provenance/scip-integer-energy.tex`: `d31716e082685c3e85bfe87503368c9477947e9fbe7dbb83b01d47be7be7bc53`
- `report/data/discopt-finite-energy-cover/local/decision-evidence/decision-root-independent.json`: `91baa3c50eb2ce408dc774cfa95757811845c7f42455b91c5c28bd5927efcef0`
- `report/features/generated/discopt-finite-energy-cover/analysis.json`: `395c6d97de06e8ee73b45540316cd45719a4015ff59f54f4c33553885328325b`
- `report/data/discopt-finite-energy-cover/40584616452/run.json`: `a859779f7b61b48f48d4ec5192289c7a317e35ddf9b969d97a1fe6e4f57c9f6c`
- `report/provenance/discopt-finite-energy-cover.tex`: `7786ecb10ebb1dc27bb9a41a07bfbfb24842ac982ee316afd2968d79f519f827`
- `report/data/scip-binary-aliases/local/structural-revision/decision-evidence/decision-root-independent.json`: `b61e6b548ab488874ea870ea4d15357d26ef0646787a71946e47fc35f5bee750`
- `report/features/generated/scip-binary-aliases-repeat/analysis.json`: `d039ad2b6780c129d3a37150e419a01d5a7c283b2219115a56d39fbb67268192`
- `report/data/scip-binary-aliases/40589585949/run.json`: `435da5a442bd60b25dc07396c457b58d4efc263788077b7759a2d9e0f44248c2`
- `report/provenance/scip-binary-aliases.tex`: `10d06e9ffc32df15d8c82a7ec4d25f30e2701e6300ed41bf80b3dbe67a5f32e3`
- `report/data/scip-integer-energy/40581615311/instances.csv`: `bc86355be21e9b7bc9ac61850bc81c190eb749725ef62698e09161eb941bf4bf`
- `report/data/scip-integer-energy/local/decision-evidence/report-illustration-check.md`: `77acca5680fbc0576f64a203660fc365289c1bbb2f80b6d760886167470be487`
- `report/features/generated/scip-integer-energy/summary.tex`: `9455d4468142389179dfa70279ac4add97cfdef5046d3dbfa59821c559998ba6`
