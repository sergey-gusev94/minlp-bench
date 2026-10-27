# Report calculations

`analyze_run.py` reads copied `run.json`, `summary.json` and `instances.csv`; it never runs a solver or changes the harness. It generates `analysis.json`, `summary.tex` and a table containing every declared affected instance.

Example, from the repository root:

```sh
python3 report/tools/analyze_run.py report/data/feature/run-id \
  --affected report/data/feature/declaration/affected.txt \
  --self-comparison report/data/discopt-baseline/40441271447 \
  --label feature --out report/features/generated/feature
```

The affected list must be fixed by the structural declaration before the run. Add `--summarize-affected` only when its size and structure warrant aggregate statistics; a one-instance subset should use its individual row instead. The summary then includes the same affected subset in the baseline self-comparison, so subset noise can be compared directly with the feature result.

Times come from the copied CSV, rounded to 0.01 s. The shifted geometric mean uses a 1 s shift and the run's time limit for every result outside `solved` or `unverified`. The common-finished view uses only instances finished by both arms. Gains and losses include unverified finishes and retain flips after 55 s as explicitly marked borderline cases. Wrong-result classification does not establish attribution: every wrong row, loss and large slowdown still needs human investigation in the chapter. Full paired limit comparisons are copied from the harness summary, which knows objective sense.
