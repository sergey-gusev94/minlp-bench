# Report

The cumulative report of the SCIP and discopt development campaign: one
chapter per reviewed feature, with measured recommendations and pending
measurements distinguished, the frozen baselines, and the comparison. [PROTOCOL.md](../PROTOCOL.md) defines the process the
report follows.

## Building

```sh
cd report
latexmk -pdf main.tex
```

The compiled `main.pdf` is committed; rebuild and commit it with every change
to the sources. Build products are ignored by [.gitignore](.gitignore).

## Layout

| Path | Contents |
| --- | --- |
| `main.tex` | document root; includes the chapters in order |
| `chapters/` | introduction, baselines, features overview, final comparison |
| `chapters/scope.tex` | October 27 topic selection, exclusions and coverage boundary |
| `features/<name>.tex` | one chapter per feature, written from [features/TEMPLATE.tex](features/TEMPLATE.tex) and added to `main.tex` with `\include{features/<name>}` |
| `data/<name>/<run-id>/` | data copied from each run's artifact; see [data/README.md](data/README.md) |
| `data/campaign-scope/` | source inventories used for topic selection, separate from benchmark evidence |
| `data/baseline-audit/` | reproducible calculations from the committed self-comparisons |
| `decisions.csv` | the decisions ledger |

## Ledger

[decisions.csv](decisions.csv) has one row per feature decision or baseline
event (freeze or move), with the columns described in
[PROTOCOL.md](../PROTOCOL.md#ledger). A withdrawn feature has a ledger row but
no chapter.

For this campaign, feature ledger outcomes `on` and `off` record accepted
recommendations. The user requires all solver PRs to remain unmerged; the
ledger note and chapter separately state the actual branch switch default.
An `on` recommendation alone does not change the code default.
