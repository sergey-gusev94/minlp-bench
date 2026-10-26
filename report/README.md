# Report

The cumulative report of the SCIP and discopt development campaign: one
chapter per decided feature, the baselines they were measured against, and
the final comparison. [PROTOCOL.md](../PROTOCOL.md) defines the process the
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
| `features/<name>.tex` | one chapter per feature, written from [features/TEMPLATE.tex](features/TEMPLATE.tex) and added to `main.tex` with `\include{features/<name>}` |
| `data/<name>/<run-id>/` | data copied from each run's artifact; see [data/README.md](data/README.md) |
| `decisions.csv` | the decisions ledger |

## Ledger

[decisions.csv](decisions.csv) has one row per feature decision or baseline
event (freeze or move), with the columns described in
[PROTOCOL.md](../PROTOCOL.md#ledger). A withdrawn feature has a ledger row but
no chapter.
