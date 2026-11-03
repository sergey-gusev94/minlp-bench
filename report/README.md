# Report

The report shows the current state of the campaign. [../PROTOCOL.md](../PROTOCOL.md), section 8, gives the rules.

Build it with `make report` in this directory. It generates the tables and writes `build/main.pdf` and `build/roadmap.pdf`, which are not committed. It needs `latexmk` and a TeX distribution with the `adjustbox` package.

- **Generated:** everything in `generated/` comes from `tools/tables.py`, which reads `decisions.csv`, `data/`, `noise/` and `../sets/affected/`. Never edit these files or type a table by hand.
- **Written:** `main.tex`, `chapters/` and `roadmap.tex`.
- **Topics:** each topic has `topics/<topic>/`, with `method.tex` (what it does, mathematics, implementation), `meta.json` (pull request, switch, class, gate) and `decision.tex` (recommended outcome, decision, reasons). `topics/topics.tex` sets the order of the chapters.
- **Run data:** `data/<solver>-<feature>/<run-id>/` holds the four core files of each run, and nothing else.

Chapters are rewritten to their final state and never appended to. History goes in the ledger and the generated history tables, not in prose.
