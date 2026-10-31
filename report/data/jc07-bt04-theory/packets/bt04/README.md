# BT04 packet

Start with development.md for the complete theory, original/live source gate,
solver-specific observations, improvement dispositions and joint deferral.
`bt04.tex` is the report-ready fragment; `report-driver.pdf` is its locally
compiled five-page standalone readback.

Run the narrow exact mathematics check with `python -B check_exact.py`.
`source_audit.py` requires the supplied matching Discopt baseline Python and
reads only the frozen packet inputs plus the pinned external official archive.
Do not run antecedent programs as new experiments: they preserve history and
may refer to their original research paths. `observe_discopt.py` preserves the
single already-run bounded diagnostic and need not be rerun for review.

`source-audit.json` lists every original row/domain correspondence.
`source-manifest.json` binds antecedents, solver objects and source identities.
`observations/admission.json` records the two native admission failures.
`validation.md` records actual targeted commands and limits.
`content-manifest.json` freezes the entire review target except review/control
receipts and transient Python caches. `reviews/` holds two fresh independent
whole-packet assessments. `seal.json` binds their identities/hashes and final
readiness decisions. No production implementation or measurement is started;
ready_for_code=false for both solvers.
