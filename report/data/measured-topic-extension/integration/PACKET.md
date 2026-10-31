# Root handoff: measured-topic report extension

The seven-file patch proposes an empty authority-bound measured tranche. It adds no measured result, recommendation, topic, implementation or ledger event. JC03 and JC02 statuses remain separate from measured advice. Root alone applies, integrates, rebuilds and publishes PR1.

- Exact patch: `proposed.patch`; changed/new file list with original and output hashes: `patch-files.json`.
- Proposed replacements: `proposed/` (apply only the seven manifest paths; unchanged copied tools are reference copies).
- Input seal, original checkpoint and 476-file before audit: `input-hashes.json`; final read-only preservation check: `preservation-audit.json`.
- Whole design/authority limits: `DESIGN.md`; concrete zero-tranche application, schema and later DATA admission: `MIGRATION.md`.
- Validation commands/results: `validation-commands.json`, `focused-tests.log`, `after-admission-tests.log`, `empty-check.json`, `empty-impact.tex` and final validation logs.
- Independent review history and approved receipts: `reviews/`; final packet status and hashes: `ready.json` and `packet-sha256.json`.

Validation: 19 focused behavioral tests and four existing impact-table tests pass. All 19 tests also pass when their input report already contains an authorized synthetic measured addition. The empty-tranche full checker passes with main 20 topics / 40 implementations and 13 ON / 27 OFF; both archives retain their original memberships and recommendations. Generated empty-tranche impact output is byte-identical to the captured current table. The unified patch passes `git apply --check` on plain captured input files, applies there, and produces exactly the seven sealed output hashes. No checkout was created.

Review findings led to exact transitive TeX dependency seals, immutable Git-archive regression fixtures, and typed canonical JSON historical comparisons. Earlier FAIL/REQUEST_CHANGES receipts are retained as history; only the final approved exact-file receipts satisfy readiness.

All 476 original dirty files and all captured task inputs remain unchanged. Shared report HEAD remained `0e5eebf4ac45a7f34f8990eeb5590f3ec80df6f2` at the final audit. No shared-repository, solver, harness, workflow, runtime recipe, wrapper, PDF or narrative edit was made. No PR or merge was performed. No live DATA decision was created. Real current-report integration and acceptance of any future measurement remain root-owned checks after applying this packet.

`fixture/`, `apply-fixture/`, `inputs/`, helper scripts and packet logs are local review evidence, never repository patch content. The large fixture is a plain file copy of the captured report; regression snapshots are plain Git archives with visibly synthetic isolated additions. The original scientific data and historical objects were read without replaying solves or all mathematics.
