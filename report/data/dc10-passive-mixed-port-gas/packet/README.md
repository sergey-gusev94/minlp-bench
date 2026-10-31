# DC10 private handoff packet

Read `development.md` for the self-contained theory, `source-map.md` for physical/fixture maps, `improvement-dispositions.md` for decisions, and `solver-dispositions.md` for separate Discopt/SCIP gates. The standalone `report-ready.tex` and `report-ready.pdf` contain these four documents. `readback/` records complete PDF text and all rendered pages. Nothing has been integrated into the shared report.

The result is a cheap conditional residual pruning contract plus a separate comparison-envelope contract. Neither supplies a rational incumbent or speed evidence. ROOT's later code gate is required: `ready_for_code=false`, `report_integration_pending=true`.

Inputs are immutable solver Git objects, scoped frozen notes/PDF originals, published report metadata, and complete synthetic fixture maps. `inputs/receipts.json` authenticates exact captured bytes. `results/source-audit.json` separates complete-file authenticity from selected source-region reads and bounded literal screens. There is no authenticated real benchmark component.

Commands actually used for targeted validation, run from this directory:

```
python capture.py
python capture_context.py
python source_audit.py
python make_fixtures.py
python checker.py
python validate_theorems.py
pandoc development.md source-map.md improvement-dispositions.md solver-dispositions.md --standalone --to latex -V colorlinks=true -o report-ready.tex
pdflatex -interaction=nonstopmode -halt-on-error report-ready.tex
pdflatex -interaction=nonstopmode -halt-on-error report-ready.tex
pdftotext -layout report-ready.pdf readback/report-ready.txt
pdftoppm -scale-to 1100 -png report-ready.pdf readback/page
```

Run scripts only if explicitly retaining the task's authorization: these are new stdlib exact/static bounded checkers, not native solver experiments. `capture.py` reads known immutable revisions; all other proof checking can use retained originals without external reads. Logs distinguish preparation, historical author candidate and final validation. No project-wide tests or CI work ran.

`review-target.json` binds the final content manifest, theory, checker, source dispositions and rendered report. Two independent complete scoped reviews belong in `reviews/A` and `reviews/B`. They review new theory and affected contracts, not the accumulated report. Any rejected review and superseded candidate must remain retained. `manifest.json` and `SEAL.json` cover the completed packet; those integrity files exclude themselves to avoid recursive hashes. Verify the seal hash and every listed file before integration. ROOT owns report integration and any later implementation release.
