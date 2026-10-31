# JC07 diagonal post-default diagnostic

Result: **ACQUISITION_DEFERRED**, `ready_for_code=false` for both solvers. The valid row-1 support6387 survives. No current native primal/owner was acquired and no solve or production change was made.

Read development.md for the complete proof, source, export/scope, facility bounds, adverse evidence and cost decision. report-theory.tex and standalone.pdf are the three-page diagnostic report. They are separate from the shared campaign report. Exact reproduction is `PYTHONDONTWRITEBYTECODE=1 python -B check_diagnostic.py`; it prints results and writes nothing unless given an output path. It invokes no native solver.

The entire earlier sealed packet is copied unchanged under inputs/budget-star-support, including both earlier final reviews and all failures. New fresh whole-diagnostic reviews bind content-manifest.json; FINAL-SEAL.json records their actual outcomes. Do not rerun prepare.py, metadata probes or source captures as a mathematical check. The pure checker can be run with output redirected to a review-owned path. Final reviewers write only their own review directory, do not inspect the other fresh reviewer, and do not start children or native observers. No shared report/solver/PR/dispatch change is authorized here.
