# Replay the numerical study

Audit one draw jointly across SCIP and Discopt, then produce separate tables
for every 600-second attempt. The example uses the original first draw, which
guided repairs. Only the second draw can support [confirmation](study.md).

**GitHub Actions artifacts expire.** The four [core files](../tools/collect.py)
per collected run omit the raw solve and checker records needed for the
audit. If the artifacts are unavailable, you can still replay the tables
offline with a previously saved complete audit.

## Audit the draw

Use Bash from the repository root, CPython 3.13 on Linux, Git history including
the study and run revisions, and an authenticated `gh` with artifact access.
Use the [pinned inputs](README.md#reproduce-the-inputs) under
`$BENCH_HOME/minlplib` (default `~/minlp-bench-data/minlplib`). Set `scratch`
to an empty directory with space for about 1 GiB of generated inputs.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
draw=holdout
generated=${scratch:?}/$draw
python3 -m holdout.generate --set "$draw" "$generated"
python3 -m holdout.generate --set "$draw" --verify "$generated"

data=report/data
scip=$data/scip-holdout/52002031172
discopt=$data/discopt-holdout/52068065142
audit=$scratch/$draw.jsonl
python3 tools/draw_claims.py "$generated" "$scip" "$discopt" > "$audit"
```

For the second draw use `draw=confirmation` and substitute the numeric run
directories from the run index. Include **every attempt on the same
draw** from both solvers, including retries, fairness repeats and superseded
runs. The audit can describe an incomplete selection of attempts. Only the
table generator checks that the list includes both solvers. Use a fresh output path. Cross-run conflicts depend on the entire set.

[The audit](../tools/draw_claims.py) checks the 1,609 sources, generated NL
files, column maps, manifest and senses. It pins the study revision so both
draws use the same classification, metrics and [certificate rules](audit.md).
It downloads each `bench-<run-id>` artifact in memory, checks its identity,
GitHub digest and four core files, and joins `results.jsonl` to available
`primal_check.jsonl` records by model and arm. The two example artifacts also
have pinned digests to detect replacement since the first audit.

Exit 2 with “Audit complete with missing solves” leaves a complete export
listing the omissions under `coverage`. Keep it for the joint audit. Discard
partial output on any other failure. Exit 0 still requires review.

## Produce the tables

Pass the same audit and **all expected run IDs** to each invocation. Verify
the list against the run index. An attempt omitted from both the list and
the audit cannot be detected. Use a new output directory per attempt and
the same complete original-library run per solver across draws.

```bash
ids=(52002031172 52068065142)
python3 tools/study_tables.py "$scip" "$audit" "$data/scip-final/47637501739" \
  "$generated" "$scratch/scip-52002031172" --audit-runs "${ids[@]}"
python3 tools/study_tables.py "$discopt" "$audit" "$data/discopt-final/47695379761" \
  "$generated" "$scratch/discopt-52068065142" --audit-runs "${ids[@]}"
```

[The table script](../tools/study_tables.py) checks the joint audit, the
selected run and the original cohort. It uses the draw run's benchmark
revision for the manifest and timing noise, and requires matching local
metrics and binary NL reader. Discard partial tables on failure.

- `run.csv` gives revisions, options, server load, digests and coverage.
  Use its coverage fields to count absent checks. In `missing.csv` the
  count for a tier column includes both empty fields and the checker verdict
  `missing`, which records a missing solution.
- `summary.csv` reports raw, audited and strict results. Strict treats
  audited finishes after 600 seconds as limits using unrounded wall times.
  A missing pair leaves the score blank. Gains require a base limit. Every
  base-only finish is a loss. `sources.csv` and `losses.csv` identify the pairs.
- `timing.csv` uses a ten-second shift and charges unfinished arms 600 seconds.
  Only the protocol row of `fairness.csv` governs repeats.
- `transitions.csv`, `families.csv` and `subsets.csv` track original raw
  finishes by source. Check revisions and options before interpreting
  changes. Subsets overlap. The script checks that 1,240 models differ only
  in name and objective records.
- `both_limited.csv`, `movement.csv` and `joint.csv` compare incumbents and
  bounds for two audited limits. The tier-checked view compares reported
  values with passing checks and finite selected evaluations. A check does
  not prove feasibility. The material threshold is 0.5% of the absolute
  base value with a scale floor of one. The tolerance view uses the study rule.

**Scores are provisional.** Follow `audit_line` in `exceptions.csv` to the
one-based JSON Lines record. Joint conflicts recur across tables. Count each
once. Investigate flags on every attempt, obtain independent evidence for
disputed claims, and compare each failure and both error diagnoses within
its pair. The scripts neither adjudicate these cases nor select an attempt.
Reconcile any manual changes with all affected tables and apply the
[study rules](study.md) before drawing conclusions. Do not pool attempts.
