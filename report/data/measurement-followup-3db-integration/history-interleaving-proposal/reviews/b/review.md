FAIL — one material ordering/ownership defect remains in this freeze.

Reviewer: /root/whole_review_b. Model: inherited gpt-6.1-sol; no provider-signed
runtime attestation is claimed. This is an independent whole-proposal review,
not a review of one assigned area. I did not consult another reviewer.

Reviewed freeze SHA-256:
cef6e95c81e308b22d1cad3e71960c9e476a4830dcf2d783d6753b81d0d25545

Payload manifest SHA-256:
5dc55942262dda45cb570c558262c5b171f06bfc16f4b19c78751411dc6df37c

Finding B1 (high): first positions do not own their physical rows.

In proposed/report/tools/source_history.py, validate_positions lines 134–142
checks uniqueness and tranche order of the declared first-position feature,
but never requires that feature to match the physical matrix record or the
physical ledger row at the named indices. measured_extension.load_first_admissions
projects the selected first records and ledger rows and subsequently builds
separate dictionaries by feature. Its admission validator therefore validates
each feature against its own receipt and event while losing the pairing and
ordering that the position plan claims.

The full-checker reproduction is probe_first_ownership.py, with complete output
in probe_first_ownership.log. It starts from the exact real accepted 65-record /
76-ledger prefix, then reuses the validated fixture builder for two disjoint
synthetic first admissions. Both admissions initially pass every real checker
gate. The plan and ledger say extension A at matrix 65 / ledger 76, then B at
66 / 77. Swapping only the two matrix records, while leaving descriptor, pins,
receipts, source map and ledger unchanged, still passes checker.check and gives
identical current output. The physical matrix says B,A; the physical ledger and
pinned positions say A,B. The real immutable history remains untouched.

This violates the required complete ROOT-pinned physical ordering and ownership
contract. It also makes the predecessor-order test rely on an unverified declared
first position rather than the feature's actual first row. Passing the current
suite does not cover this case because it adds only one later first feature.

Required correction: bind each first-position feature to both the exact physical
matrix feature and the exact physical ledger solver/name pair before projection.
Keep receipt/content/qualification/DATA validation in the existing owner. Add a
meaningful regression with two fully validated later first admissions showing
that matrix-only, ledger-only and paired row permutations cannot disagree with
the pinned plan. Preserve the previous suite and real prefix; do not edit real
admission evidence or descriptor pins to satisfy the test.

Other whole-proposal findings and verification:

- verify_packet.py passed, and the reviewed payload remained unchanged at the
  end of review. All original Git-backed review context and target preimages
  match published commit 3dbdf186668e3c7b9817c269116f9a3c5b1e0b79 exactly.
  Independent release checks match the actual report gate ade6ee7f…598, input
  manifest, PDF, and both earlier actual-report review receipts/reviews.
- I reran the complete 51-test suite: 51 passed in 97.517 seconds. The original
  19 admission, 19 history and four impact test method bodies are AST-identical.
  The sparse fixture restores ordinary filesystem operations before tests,
  so missing-file/tamper checks are not silently hydrated during tests.
- I independently compared complete checker JSON from the original published
  schema 2 loader and the proposed loader on the same sparse captured published
  report. They are identical, including 22 main topics / 43 implementations /
  13 ON / 30 OFF, 65 matrix rows / 76 ledger rows, four extension measurements
  and one successor. See independent-checks.json and independent_checks.log.
- The patch passes --check, applies only to disposable exact preimages, and
  reproduces all five exact postimages. See patch.log. It changes only the
  two owning production modules, fixture/tests, and report-tools documentation.
  No runtime default, tag, baseline, real registry, branch or PR change occurs.
- Full source/admission semantics remain in measured_extension.validate_admission.
  The original qualification, exact source/options/baseline/run, six-layer and
  dependency hashes, two independent DATA reviews, correctness/loss, judgment,
  ledger, archive and include-graph checks remain. The added checkpoint preserves
  accepted first-admission authorities and R2 acceptance/source/kind plus the
  actual-report gate and reviews. Immutable Snapshot has no live-file fallback.
- The canonical checker and impact CLI share load_campaign. Current counts come
  from mapped physical features, while measurement/event counts are separate.
  Same-feature successors retain first-source registry rows and explicit current
  selection. No extra consumer migration is needed once B1 is fixed.
- Descriptor shape/type/order, predecessor chains, frozen source bodies and
  pins fail closed in the covered cases. The simple typed positions extension
  is appropriate; no generic event system, new dependency or speculative layer
  is needed. B1 can be fixed in the existing position validator.
- Migration instructions name exact preimages, pins and ROOT-only application,
  distinguish tooling review from later DATA/report acceptance, retain the
  NONAUTHORITATIVE example, and explain why tooling-only rollback after actual
  schema 3 DATA admission would be invalid. Existing failure logs and patch
  preflight history are retained. No IM02 or JC04 acceptance is asserted.

No additional blocking finding was identified in the full review. This FAIL is
specific to B1; it is not a scientific DATA verdict. A corrected material
proposal needs a fresh whole-proposal review bound to its new freeze. I changed
no frozen payload, shared registry, source pin, solver, branch, PR or benchmark.
