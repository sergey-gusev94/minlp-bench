# HiGHS required-slowdown investigation

The original server artifacts show the nous1 slowdown and search counts but contain no LP activation trace. The separate local fixed-work observations explain concrete backend mechanisms; their elapsed times are not performance evidence or a replay of the server's ordinary-budget tree. Each engine repeats exactly on the recorded same native input.

Four full local nous1 traces are losslessly gzip-compressed with deterministic headers. The index records both stored and uncompressed original hashes. Use Python's standard `gzip.decompress()` and `json.loads()` to inspect them. Two small NPZ files preserve the corresponding original native input arrays; their hashes and first divergent observations appear in the comparison JSON. The local gained-target summary is retained without copying its much larger observer traces. Original complete local evidence remains in the campaign work directory.

`decision_trace.py` is the author's read-only observer, not production solver code. Exact commands and model names are retained. Builds use the stated frozen source and pinned dependencies; no new full benchmark, source edit, default change or merge is part of this investigation.

The current investigation corrects an unsupported refusal-count split in the initial author draft. The original c3ead3ee draft is retained under `superseded/` for audit only; its exact 17 pre-run/162 post-run assertion is withdrawn. Current totals are986 actual HiGHS calls plus 179 fallbacks, totaling 1165 actual LP solves versus 1003, with the logical-request/pre/post split unknown. The report and independent review state the same limitation.
