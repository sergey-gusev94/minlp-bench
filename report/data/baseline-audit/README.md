# Baseline calculations

Run `python3 report/data/baseline-audit/analyze.py` from any directory to reproduce `analysis.json` from the committed self-comparison CSV and summary files. The script does not change those files.

The report uses CSV-derived shifted geometric means and identifies the small differences from the original unrounded summaries. Quantiles use linear interpolation between neighboring sorted observations. Differences in node counts or limit-stopped values are not evidence of a failed deterministic off-check: the server self-comparisons used wall time limits.

Independent decision-run checks are preserved in `decision_review.py` (energy and grid), `diagonal_review.py` and `quadratic_review.py`. Run them with Python 3 from any directory; they recreate the corresponding JSON in `../report-calculator/` and print the independently computed values. These scripts do not import the report calculator. Paths were made relative when archiving; their calculation logic is unchanged from the review. `objective-senses.csv` contains only the pinned MINLPLib name and objective sense needed for limit diagnostics, with its source hash in `objective-senses-source.json`.

`highs_review.py` independently reproduces the fifth completed comparison. Its arithmetic and checks are unchanged; only input/output paths were made relative to these retained files. The original reviewer script is preserved in `../decision-data-review/highs-review.py`.

`scip_boolean_review.py report-root --output audit.json` independently recomputes run 40526279754 from portable CSVs and its fixed declaration. Optional `--raw-jsonl` checks original server error/hard-kill records; the hash-bound review JSON retains those diagnostic excerpts without requiring raw JSONL in the report. It imports no benchmark or report-calculator code.

`scip_grid_review.py report-root --output audit.json` independently recomputes run 40526309748 and its six-case declaration, including comparison of the three shared borderline names with the separate Boolean run. Those cross-run records are observations, not causal attribution. Optional original server JSONL checks inherited error diagnostics and hard kills.
