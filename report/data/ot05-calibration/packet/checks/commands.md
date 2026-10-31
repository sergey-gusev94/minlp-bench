# Actual targeted commands

Run from `/home/sgusev/work/minlp-theory-speed-20261030/theory/control-calibration-optcdeg2` unless stated otherwise.

- `sha256sum` on the original brief and release before directory creation: both match user-provided SHA256.
- `test ! -e` on this output directory: exit 0 before the initial `mkdir`.
- `python capture_inputs.py`: exit 0, captured 41 inputs using file reads and immutable `git show`/`rev-parse`. Two further read-only dependencies were later captured by `python add_packet_support.py` (exit 0). These are provenance utilities, not scientific saved programs.
- Independent ElementTree metadata extraction: exit 0; no author checker executed.
- `python checks_source.py > checks-source-run.txt`: failed in the malformed-map negative-test harness (KeyError), preserved as `checks_source.failed-v1.py` and `checks/source-failed-v1.txt`. The literal audit before mutations passed. A separate receipt-save attempt failed because `checks/` was missing; fixed and documented.
- `python checks_source.py > checks-source-run-v2.txt 2>&1`: exit 0; full literal audit plus six mutation rejections in `checks/source-receipt.json`.
- `python checks_math.py > checks-math-run.txt 2>&1`: exit 1, wrong sign in an unbounded linear-y witness, retained source and traceback.
- `python checks_math.py > checks-math-run-v2.txt 2>&1`: exit 0, 26 initial small exact checks.
- `python checks_math.py > checks-math-run-final.txt 2>&1`: exit 0, 30 final checks after adding coupled min-y/min-u, concrete enclosure/map/feasible representation/subset examples and dropping a vacuous type-only check.
- Independent standard-library decimal-to-binary64 fixture: exit 0; `checks/native-coefficient-fixture.json`. This is conditional conventional parsing evidence, not a native runtime dump.
- Immutable `git show COMMIT:AGENTS.md` in the two permitted solver repositories: both exit 128, no such root blob. The original local notes AGENTS.md was read entirely and retained. Ancestor instruction-file inspection found no further applicable file in the source/topic ancestors.

Source reads used frozen solver/report blobs only. A mistaken `head` of the one-line XML produced a truncated display; no audit relied on that display. Complete source qualification instead uses the independent whole-body XML audit above.

No native/scientific saved code, solver, build, benchmark, package installation, network or CI inspection was run. No TeX build was run. Reviewer-only independent checks, if any, have separate receipts.
