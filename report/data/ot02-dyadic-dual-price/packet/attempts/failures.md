The first new source checker refused `kappa nonnegativity`: it mistakenly required an original nonnegative kappa lower bound. The F1 average identities imply that consequence even when the original kappa domain is unbounded. `check_source-v1.py` preserves that attempt. No source or model was changed.

The first exact native trace comparison failed because buffered stdout and stderr interleaved the width summary into line 62745. `raw/source-native.log` preserves the output; the source tape arithmetic itself matched after separating that inserted summary. Both replay programs now flush stdout before printing their summary. The initial fixtures.py and log are retained here; no failed checker run is represented as PASS. These were diagnostic defects, not solver defects or invalid cap mathematics.

One interactive inspection command had an unmatched parenthesis in a Python loop and failed before reading/comparing results. The corrected inspection identified the interleaved summary. No evidence input changed.

The first custody verifier counted the compiler link output argument as a capture invocation. The check now counts argv[0] only. `verify-v1.py` preserves the failed checker. There was exactly one actual capture invocation.

Whole-final reviewer A found the earlier 189-operation fixture stdin was bound in command receipts but its file had been replaced by the 193-operation tape. The old tape was reconstructed by removing the four added parser-refusal lines and reindexing later references; its exact SHA256 matches both original receipts. The bytes are retained as dyadic-fixtures-189.tape. No native rerun or result correction was needed.
