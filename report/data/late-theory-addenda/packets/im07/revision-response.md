# Whole-packet round 1 corrections

The initial packet manifest was 653daa2e502a5b051ae43c25c84b93d9e090fb5f37e57e3e461cec4f56cdb060. Its manifest and changed artifact preimages are preserved in reviews/round1/. Initial independent review receipts remain in reviews/round1-a.* and round1-b.*. No initial failed review is replaced by a passing receipt against different content.

R1-A: the new prose said rational data and 0<=K<=n without explicitly requiring integer K. The actual source recognizer already requires it. Both development.md and report.tex now state K is an integer. With noninteger K, R<=KH would not imply feasible activation (for example n=1,K=1/2,R=H/4). No producer/checker logic changed.

R1-B: the raw NL row count is not in general the number of rows produced by the default reader, because ranged rows may split. The preliminary 62-file filter is retained as a preliminary diagnostic only. A stronger independent coordinate/discrete-only check, ignoring row counts, finds exactly nvs20, procsel and st_miqp5; all have zero square-root objective nodes. coarse_source_check.py uses a separate iterative syntax traversal and saves full actual reader models and original bytes. assess_sources.py now includes the two additional raw files, for 85 total candidate snapshots. The no-authenticated-literal-consumer conclusion survives without relying on the raw row filter.

The standalone TeX report was rebuilt and read back after both corrections. Checker logic and the 79-check normal/optimized results did not change. Final entire-packet reviews must bind the new identical manifest, including the new diagnostic and both corrections. The source/cost deferral and ready_for_code=false are unchanged.
