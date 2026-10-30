# OT05 evidence preservation

All 105 source packet files are retained: 102 manifest members and the three self-excluded controls `manifest.json`, `seal-run.txt`, and `checks/final-seal-receipt.json`. All 75 final-content bindings and the exact original report remain recoverable byte for byte. `transport-inventory.json` is the complete file-by-file transport map; `antecedent-inventory.json` maps every captured source identity and explicitly lists external runtime omissions. Nothing in the sealed packet is omitted.

The two large containers are stored as deterministic gzip (mtime zero). `inputs/original/optcdeg2.osil.gz` restores the original 23,167,624 bytes, SHA256 `6a9bcd91abdbe1b226b5e25aa2c7c61d82eea730e56b80506e186b2f64529ef9`. `inputs/notes/research-20260929/theory-bangbang/logs/optcdeg2_qcal_data.npz.gz` restores the original 2,401,470 bytes, SHA256 `08311d33efd8636f884c8a4e56ebb658b80faf43b9ceed8241991f0ea4d53be2`. The source manifest continues to name decoded original paths. Restore into a separate inspection directory before using that manifest; do not edit or reseal it to pretend it inventories compressed transport paths. Gzip byte restoration is not NPZ semantic decoding or a scientific replay.

The current source audit and historical original identity are distinct. Historical `model_check.json` lacks an OSiL hash. The stored binary64 fixture is conditional conversion evidence, not an actual native dump. Historical floors, IVT primal values, timings, threshold cells and negative loss records retain their original limitations.

| Preserved contract or adverse record | Exact packet evidence |
| --- | --- |
| Original equations, full source match, six mutations | `checks_source.py`, `checks/source-receipt.json`, `checks-source-run-v2.txt` |
| All 30 rational fixtures, invalid enclosure, wrong map, lower-only/native distinction and node/global counterexample | `checks_math.py`, `checks/math-receipt.json`, `checks-math-run-final.txt` |
| Initial source harness KeyError and wrong-sign unboundedness fixture | `checks_source.failed-v1.py`, `checks_math.failed-v1.py`, failed receipts and run files |
| Reviewer B default-bound harness failure | `reviews/round1/B/independent_checks.failed-v1.py`, `check-run.failed-v1.txt` |
| Historical rounding, synthesis/primal cost, excluded prototype branches and one threshold cell | `adverse-history.md`, all captured scientific programs and JSON logs, complete source reports |
| Earlier report and metadata, actual wording diffs | `provenance-history/`, `wording-response.json`, both reviewers' `final-report.diff` |
| Two independent whole-final theory acceptances and independent solver deferrals | both full `review.md` and `final-binding.md` files, original receipts, `review-binding.json`, `review-responses.md` |
| Exact sealing and self-exclusion rules | `manifest.json`, `final-content-manifest.json`, all three seal controls |

The table is an index. The full file inventory governs preservation, including entries not named in this table. Saved checkers, capture utilities and scientific programs were read as evidence and never executed. No new checks, native results or measurements are represented by their copied receipts.
