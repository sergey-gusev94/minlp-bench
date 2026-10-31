# Reviewer B commands and scope

All authoring was under this `reviews/B` directory. The parent's explicit review task was read from the tool message and the packet release/AGENTS were read from their frozen paths. No other-agent review was read.

Executed:

- `python reviews/B/integrity.py > reviews/B/integrity.log 2>&1`: every manifest/index digest, captured commit encoding and solver blob/tree-entry check.
- Copied `checker/exact_check.py` to `reviews/B/run/exact_check.py` and executed only that new checker copy: `python reviews/B/run/exact_check.py > reviews/B/run/checker.log 2>&1`.
- `python reviews/B/additional_checks.py > reviews/B/additional-checks.log 2>&1`: 72 full saved extra fixtures, a raw-row vertex reference, complementary-price recovery checks, flat-face and unbounded auxiliary examples, and byte-for-byte reproduction of all three saved JSON outputs.
- `python reviews/B/source_verify.py > reviews/B/source-verify.log 2>&1`: 16 direct complete immutable Git blob comparisons, preserving all exact Git argv/hash comparisons in source-direct-verification.json; affected source snippets copied to source-contract-evidence.txt with line numbers and original paths.

Read-only inspection used `cat`, `sed` and `rg` over frozen task/AGENTS, content manifest, development, standalone TeX, separate source dispositions, checker, captured affected source sections, final LaTeX log and disposition.json. Full extracted PDF text was read in ranges 1--190, 190--390 and 390--560. Source navigation covered the complete Discopt sweep and affected aggregation/elimination/extraction/presolve bodies; SCIP's captured bilinear probing function, basis/pricing APIs and affected presolve/component guards. All selected files were read completely as bytes for authentication, and the explicit affected contract regions were reviewed semantically. This was not a claim to audit every unrelated line of the retained large LP owners.

All nine retained page PNGs were opened individually with view_image in three groups: 1--3, 4--6 and 7--9. No re-render, native process, archive checker, browser, network research, performance experiment, solver build or whole-report review ran. One combined source-navigation display was truncated; it was not used for a negative/completeness claim. The full frozen source bytes and later complete local source-contract-evidence.txt are retained.

No command/test failed. No source/report change was requested. All local prep scripts, exact generated inputs/results, checker copy, stdout logs and static-source evidence are retained here and should be included by the parent's final manifest.
