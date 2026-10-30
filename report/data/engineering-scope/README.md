# Solver engineering archive

The user requested moving Discopt PRs #5, #13 and #17 out of the mathematical
report and closing them as not planned. `engineering.tex` and `engineering.pdf`
preserve their complete arguments, local qualification, results, adverse
outcomes and provenance. All three PRs are now closed and unmerged; their
branches and `rejected/<feature>` tags retain the measured source.

- `scope-decision.json`: exact instruction, document membership, source/run
  identities and hashes binding the pre-exclusion metadata. The unchanged
  performance master is referenced in place instead of duplicated.
- `before-d2f9ba3/`: original topic/source maps and the full prior ledger.
- `before-check.json`: passing checker output before this scope change.
- `report-check.json`: current document counts, include/label checks,
  source hashes and preservation of performance history.
- `publication-check.json`: builds, compiled-PDF exclusion readback and
  representative-page inspection, with any layout diagnostics.
- `pr-closures.json`: archive publication commit, verified remote closure
  states, timestamps, unchanged source heads, retained branches/tags and comments.
- `pr*-body-before.md`, `pr*-body-closed.md`: exact body snapshots. Each
  updated body preserves the entire original body below its scope banner.
- `publication-status.tex`: current closure status included by the archive.

The main report has 20 topics and 40 implementations (13 ON / 27 OFF). The
archive has three topics with their original one ON / two OFF assessments.
The 61-record performance master and prior 69 ledger rows are unchanged;
three separate not-merged scope events are appended. Mathematical,
implementation, result and provenance component files are unchanged, as
are the heuristic source/PDF. No solver experiment or solver test was run.
