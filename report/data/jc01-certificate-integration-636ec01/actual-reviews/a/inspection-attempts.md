All failures were private inspection errors. No frozen input was corrected.

- Entry `ls -la .../a` reported that the role directory did not exist; it was then created fresh.
- A guessed `preliminary-pdf-readback/review.md` did not exist. The actual complete `report.md` was read.
- An exploratory `tail -6` over several absolute paths failed with `tail: option used in invalid context -- 6`. A Python bounded log reader replaced that display command; all four test logs were inspected.
- Some combined/large terminal reads were truncated, including an accidental display of the complete matrix after treating a list like a dictionary. Later bounded reads and independent complete parsing supplied the required evidence. No truncated display was used to assert full semantic review.
- `presentation_check-xml-failure.py` and `presentation-xml-failure.log` retain the first XML parser failure caused by XML-invalid control characters in pdftotext's raw output. `main-bbox.html` is preserved unchanged. The final parser strips those control characters in memory only; coordinate attributes are unchanged.
- `presentation_check-name-count-failure.py` and `presentation-name-count-failure.log` retain the mistaken use of `summary.names`, an integer, as a name list. The final check reads every CSV instance name.
- `report_check-bytes-only.py`, `active-check-bytes-only.json` and its log retain the successful but incomplete first 680-path staged read trace. The final driver also traces Path.read_text and obtains 1,225 paths. This was not an active-checker failure.
- `controls_check-initial.py` and `controls-initial.log` retain a failed equality assertion caused by comparing the entire primal-bound annotation, including varying discovery elapsed times. The final check compares status/nodes, actual primal/dual values and LP call/iteration counts. All twelve observations agree on those required fields.

The final versions of every independent check pass. No target/predecessor checker, solver, native test executable, scientific producer or build was run. Report-tool unit tests used private temporary directories under `a/tmp`; their fixtures cleaned them up.
