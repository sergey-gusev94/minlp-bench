# Report calculations

`analyze_run.py` reads copied `run.json`, `summary.json` and `instances.csv`; it never runs a solver or changes the harness. It generates `analysis.json`, `summary.tex` and a table containing every declared affected instance.

Example, from the repository root:

```sh
python3 report/tools/analyze_run.py report/data/feature/run-id \
  --affected report/data/feature/declaration/affected.txt \
  --self-comparison report/data/discopt-baseline/40441271447 \
  --label feature --out report/features/generated/feature
```

The example uses the historical pinned Discopt noise reference. A new
automatic-placement run needs its own reviewed automatic-placement reference;
do not reuse that example's run ID across execution epochs. The calculator
requires an explicit `cpus` field in both metadata files and exact equality:
null matches null, and an ordered pinning list matches only the same list.
Missing metadata or automatic/pinned mismatches fail before output is written.
The host, memory limit, build recipe and existing baseline checks still apply.

The affected list must be fixed by the structural declaration before the run. Add `--summarize-affected` only when its size and structure warrant aggregate statistics; a one-instance subset should use its individual row instead. The summary then includes the same affected subset in the baseline self-comparison, so subset noise can be compared directly with the feature result.

Times come from the copied CSV, rounded to 0.01 s. The shifted geometric mean uses a 1 s shift and the run's time limit for every result outside `solved` or `unverified`. The common-finished view uses only instances finished by both arms. Gains and losses include unverified finishes and retain flips after 55 s as explicitly marked borderline cases. Wrong-result classification does not establish attribution: every wrong row, loss and large slowdown still needs human investigation in the chapter. Full paired limit comparisons are copied from the harness summary, which knows objective sense.

Large-slowdown auditing uses the actual serialized CSV wall times across every result class, including unfinished solves. Both thresholds are strict: more than twice the base time and more than five added seconds. Exact fractions prevent decimal boundary roundoff; this does not change unfinished SGM penalties. The slowdown and metadata regression tests run with `python3 -m unittest discover -s report/tools -p test_analyze_run.py -v`.

Saved-result auditors must load the measured harness object named by
`run.json`'s `bench_commit`, rather than assume the current `bench.py` matches
an older run. Automatic-placement metadata uses `cpus: null` and null raw
CPU identifiers; pinned records keep their integer CPU identifiers.

The original numerical review binds tool hash `a8adda75…`. Subsequent grouped table headers and the all-class/exact-threshold audit have separately bound focused reviews in `data/report-calculator/`; no statistical values changed on the eight retained analyses checked during that correction. Later decision runs use the corrected tool.

`decision_impact_table.py` renders the compact measured-evidence overview from the decision JSON, preserving borderline counts and historical qualification status:

```sh
python3 report/tools/decision_impact_table.py \
  report/data/campaign-decisions/measured-decisions.json \
  --topic-map report/data/campaign-execution/topic-map.json --document main \
  --out report/features/generated/decision-impact.tex
```

Document selection is explicit: `main` excludes archived methods according to the master topic map. The historical performance master and all ledger events remain intact. A scope disposition does not generically suppress legitimate later performance decisions.

The archived historical view was also checked with the same selector:

```sh
python3 report/tools/decision_impact_table.py \
  report/data/campaign-decisions/measured-decisions.json \
  --topic-map report/data/campaign-execution/topic-map.json --document heuristics \
  --out /tmp/heuristics-impact-selection-check.tex
```

The standalone archive uses the original retained result and full provenance inputs. This selector check returns its one historical OFF row; it does not make the archived method active again.
