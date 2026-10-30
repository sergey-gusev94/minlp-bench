The 42 existing tests remain: 19 admission, 19 source-history and four impact
CLI regressions. Their distinct contracts include independent descriptor pins,
qualification, two DATA votes, raw artifacts, analysis, source and transitive
hashes, source/run identity, correctness/loss and explicit judgment semantics,
ledger correspondence, immutable registry/ledger prefixes, document membership,
archive immutability, graph ownership and current-only table output.

Eleven additional tests use the real accepted published prefix with the original
validated synthetic admission builder in a private fixture:

- Exact full checker output identity for schema 2 and a no-op schema 3 migration.
- A synthetic first admission physically after accepted R2, followed by two
  same-feature source successors, with exact old 65-record/76-row preservation,
  frozen intermediate text, explicit current sources and one table row per
  physical feature. Measurements, successors, topics and implementations stay
  separate (68 records, 79 ledger rows, seven extension measurements, three
  successors, 23 main topics and 44 implementations in the synthetic fixture).
- A judgment successor adds no feature or measurement.
- Two later valid first admissions bind their declared feature to both physical
  rows. Matrix-only, ledger-only and paired reordering fail with unchanged pins;
  a falsely labeled plan/tranche fails after attempted resealing.
- Distinct fully bound first admissions cannot count one workflow twice.
- Duplicate, unowned, missing, reordered, invalid-type and wrong-owner positions
  fail even when the synthetic descriptor is repinned in the test.
- Published matrix/ledger/admission authority and actual report gate tampering,
  plus truncated historical chains, fail despite attempted resealing.
- A successor physically before its first admission and current-selection
  backtracking fail. Existing predecessor tests cover forged predecessor refs.
- Forged frozen source bytes and replacing a first-source snapshot with current
  source bodies fail hash validation.
- A real immutable Git snapshot with a missing blob cannot use a live file.
- Independent tranche and history pin mismatches fail.

Fixture setup runs the real checker while hydrating only requested exact Git
blobs into disposable files. It then restores normal Path operations before
any test runs. Neither Snapshot nor source/admission semantics is replaced for
real accepted history. Only deliberately synthetic future commits have a
frozen-byte test transport; unchanged bytes in those snapshots come from the
exact published Git commit, with no live-file fallback. Temporary fixtures are
removed, and no old corpus or environment is copied into the packet.

Caller audit at the exact published commit: source_history.load_history is the
only production caller of measured_extension.load_first_admissions;
measured_extension.load_campaign routes to load_history; check_topic_report.check
and the canonical decision_impact_table CLI consume load_campaign. The checker
uses immutable historical views for its old contracts and current for derived
counts. The canonical impact CLI uses current_decisions once per feature and
explicit document selection. current_sources retains first-source registries
and projects accepted successors. These callers require no code changes.
Archived copies under report/data are historical proposal evidence; they are
not runtime callers and must not be migrated. No scientific analysis is replayed.

Known limits: receipts encode trusted ROOT decisions rather than independently
proving scientific correctness. This proposal retains that accepted trust model.
Tests do not establish benchmark speed, real feature DATA acceptance, current PR
state or correctness of every possible solver input. Actual report integration,
PDF inspection and final publication reviews remain ROOT responsibilities.
