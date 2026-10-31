# Initial read-only investigation receipts

Before any packet write, sha256sum of the requested task matched cdb1aad0f05397ba9ebc80a58155b5325b8dd4bd4cf4eb1338ed19070bbdcbb8; full task text was read. `ls -ld` at the output path returned missing. Exact used task bytes are retained.

An initial `rg --files -g AGENTS.md` over /home/sgusev/repo, the theory work directory, notes and the shared report returned a very large filename-only list, truncated by the tool (163755 tokens reported). This was an unnecessarily broad metadata enumeration, not source-content inspection or a report review; no solver source or unrelated AGENTS body was opened from it. The usable applicable ancestors were then checked explicitly, recorded in inputs/ancestor-instructions.json. There was no physical full-output log from that first terminal enumeration to preserve. No validity/absence conclusion uses it.

`ls -ld /home/sgusev/repo/discopt/.git /home/sgusev/repo/scip/.git` failed: both nonexistent. Read-only indexed neighboring packet docs were used solely to find the exact immutable Git object-store paths, recorded with complete original hashes in inputs/originals-index.json. No source from a mutable checkout was read. Subsequent solver reads were git show/cat-file/ls-tree/rev-parse at the two exact task commits.

A requested notes path ending bounded-family-comparison/RESULTS.md was absent; capture-index.json records the failure. Targeted directory enumeration found RESULT-v1.md, which was captured along with analysis-v1.json, PROTOCOL.txt and selection.json. No archive code or recovery routine ran.

The complete selected frozen source bytes are authenticated against the exact Git blob IDs and SHA256. Source-index.json retains the failed nlpbb.py lookup and its Git stderr. Historical missing-owner and raw-evidence assertions remain historical bounded reports. No global absence claim follows.
