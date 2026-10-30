FAIL: one blocking physical-row ownership defect remains in the frozen proposal.

Reviewer: /root/whole_review_a. Model: inherited gpt-6.1-sol; no provider-signed
runtime attestation is claimed. This is an independent whole-proposal review of
freeze cef6e95c81e308b22d1cad3e71960c9e476a4830dcf2d783d6753b81d0d25545.

Finding A1 (blocking): source_history.py:134-142 validates first-position indices
and their declared feature order, but never binds each declared feature to its
actual matrix row and actual ledger row. measured_extension subsequently builds
dictionaries keyed by the rows' feature identities. Those dictionaries validate
every receipt, but discard the physical pairing that the schema 3 plan claims.
With two later first admissions, the full report checker therefore accepts a
physical reorder that the unchanged approved descriptor does not authorize.

The independent probe in probe_positions.py starts from the real published
65-record/76-row prefix and creates two clearly synthetic first admissions using
the existing validated fixture builder. Both first admissions pass all ordinary
source, DATA, qualification and graph checks. The probe approves its synthetic
tranche/history descriptors once, then swaps only the two later matrix rows and
their ledger rows, leaving both descriptors and both compiled test pins
unchanged. checker.check still succeeds. probe_positions.log records
unapproved_physical_reorder_accepted:true. The accepted published prefix remains
unchanged throughout; this is a private fixture, with no real admission or vote.

The same probe separately keeps the physical rows fixed but exchanges the two
first-position feature labels and the corresponding two tranche admission
entries, then repins those test descriptors. The full checker again succeeds,
even though position 65/76 declares discopt-synthetic-second while both physical
rows belong to discopt-synthetic-extension, and position 66/77 has the reverse
mismatch. The log records both mismatched pairs. This demonstrates a missing
semantic contract, rather than merely a wrong error message or hash mismatch.

Bind every first position to matrix[matrix_index].feature and the corresponding
ledger solver/name identity before projecting first admissions. Keep the current
receipt, DATA and qualification validation. Add a distinct regression with two
later valid first admissions that proves both physical rows cannot be reordered
under unchanged pins and that a repinned mislabeled ownership plan is refused.
A small parameterization of the existing fixture builder is suitable; no generic
event abstraction is needed. Preserve this failure and obtain fresh independent
whole-proposal reviews of the corrected final freeze.

I reviewed the complete changed source and the unchanged source/graph/qualification
validators and checker, their canonical impact-table caller, all original and
new regression tests, protocol and report/tool guides, exact published source
bindings, the nonauthoritative schema 3 example, patch/preimages, application and
rollback instructions, coverage inventory and retained development failures.
The proposed design otherwise keeps the right module ownership: source_history
owns the pinned physical plan and measured_extension keeps admission semantics.
Schema 2's accepted descriptor and both production pins remain unchanged. The
new checkpoint preserves published registry prefixes, old admission/chain
identities and actual-report gate/review files. Immutable Git Snapshot reads do
not fall back to live text. Source and judgment successors remain distinct, as
do physical feature, measurement and event counts. The scope contains no real
IM02/JC04 acceptance, solver action, PR, default, tag or baseline mutation.

Independent verification:

- verify_packet.py passed before and after the review: 49 frozen payload files
  and the exact requested freeze hash.
- private_validation.py passed all 51 tests in 96.320 seconds: the existing
  19 admission, 19 source-history and four impact tests plus nine new tests.
- check_patch.py passed and reproduced all five exact postimages from disposable
  exact preimages. It made no shared checkout mutation.
- The adversarial full-checker probe succeeded twice where refusal is required,
  as described above. Its source and complete output are retained here.
- Read-only provenance checks and the original test-body comparison are recorded
  in audit.json. The working repository remained clean.

The nine new tests exercise the real R2 prefix and meaningful boundaries, but
only create one later first-admitted feature. That misses the two-first-admission
case where identity dictionaries mask physical ownership. Passing the current
suite does not resolve A1. The proposal is not ready for ROOT application at this
freeze. Actual application, future DATA decisions/pins and whole-actual-report
publication reviews remain ROOT responsibilities.
