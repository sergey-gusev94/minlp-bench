This is a private report-tooling proposal for ROOT. It makes no DATA judgment,
adds no real admission, and changes no shared registry, branch, PR, tag, baseline
or runtime default. IM02 run 41036228871 and JC04 run 41048856763 remain unaccepted.

The exact input is published commit 3dbdf186668e3c7b9817c269116f9a3c5b1e0b79.
`authority-binding.json` verifies its actual-report gate
ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598,
input manifest, PDF and both accepted actual-review receipts/reviews directly
from Git. Unchanged corpus files remain at their exact Git references; this
packet contains only tooling, reference descriptors and small verification files.

The application patch changes only:

- report/tools/source_history.py
- report/tools/measured_extension.py
- report/tools/test_measured_extension.py
- report/tools/test_interleaving.py (new)
- report/tools/README.md

`preimages.json` gives exact SHA-256 preimages and postimages. Other original
files are review context, unchanged in the patch. In particular,
check_topic_report.py, decision_impact_table.py, all original test method bodies
(except the reusable fixture builder), and both compiled descriptor pins retain
their accepted identities or behavior. The existing 19 admission, 19 history
and four impact tests remain; 11 additional interleaving tests add distinct
coverage. No new dependency is required.

ROOT application procedure:

1. Verify `payload-manifest.json` and `freeze.json` using `verify_packet.py`.
   Verify `ready.json` binds two fresh independent whole-proposal PASS reviews to
   exactly that freeze. Review any retained failures in `history/` and reviews/.
2. In ROOT's owning report checkout, verify every patch target against
   preimages.json. New files must be absent. Do not apply over different tooling.
   The private check_patch.py already reproduces all five postimages on disposable
   exact preimages. Inspect application.patch, then run `git apply --check /absolute/packet/application.patch`
   and `git apply /absolute/packet/application.patch` in that checkout. This
   proposal does not perform either mutation.
3. Run the 19 admission, 19 source-history, four impact and 11 interleaving
   tests through unittest discovery. The proposal's private reproduction is
   `python3 /absolute/packet/private_validation.py`; its explicit read-only
   Git object store is /home/sgusev/repo/minlp-bench/.git. ROOT may use its own
   checkout's object store when running normal unittest discovery.
4. Run the actual report checker with unchanged schema 2 descriptor and pins.
   The current output must remain 22 main topics, 43 implementations, 13 ON,
   30 OFF, 65 matrix records, 76 ledger rows, four extension measurements and
   one successor. No descriptor update is necessary to install these tools.
5. Any later schema 3 use is a separate ROOT-controlled change. Start from the
   clearly NONAUTHORITATIVE preserved-history example in examples/. Do not
   install or pin it merely because tooling tests passed. It contains only
   already accepted history and adds no future verdict. To admit a future first
   feature, obtain its complete qualification, two fresh independent DATA
   reviews, explicit ROOT decision and six-layer/dependency evidence through
   the unchanged admission process. Append its topic/source/first decision and
   ledger event, extend the tranche and its independent compiled pin, append
   the typed first position, and pin the complete reviewed history descriptor.
   Never edit any existing row or receipt to make the plan fit.
6. For any later successor, preserve its first-admission source row; append its
   accepted matrix/ledger pair and matching typed successor position. Extend
   that feature's predecessor-bound chain and select only its final acceptance.
   When superseding a live source version, set its prior snapshot_commit to an
   immutable accepted commit that contains the exact physical prefix ending
   at that event. Preserve the existing acceptance/source/kind objects. A new
   chain's origin_commit must contain its first-admission source, event and
   real physical prefix. No environmental or CLI option grants authority.
7. ROOT must validate the complete actual report after application and any
   later pin/admission, regenerate canonical impact output as needed, build
   and inspect the actual PDF, and obtain required whole-actual-report reviews.
   The two proposal reviews cover this tooling packet only. They supply no
   scientific DATA vote or report publication acceptance.

Positions are zero-based physical matrix and ledger indices. Every extension
row pair from 61/72 onward must appear once, in contiguous physical order. The
old three first admissions and R2 successor occupy 61/72 through 64/75. The next
append is 65/76. First positions name a feature; successor positions name the
exact bound acceptance reference from a chain. A first admission precedes its
own successors; each chain is linear and chronological. Descriptor chain order
does not supply cross-feature physical order in schema 3. Missing, duplicated,
reordered, unowned and forward positions fail closed. Schema 2 retains its
original first-prefix/successor-tail semantics.

Rollback is ROOT-only. Before installing any schema 3 descriptor or later DATA,
verify target files equal their recorded postimages, restore the four changed
existing files from original/, and remove the added test_interleaving.py. Do not
reset the checkout or touch unrelated changes. The accepted schema 2 descriptor
and both pins are unchanged by this patch. After a schema 3 admission has been
installed, reverting tooling alone is invalid: the old loader cannot represent
that history. Preserve all admissions and evidence; ROOT must choose an approved
compatible correction or a separately authorized matched report-state recovery.
This proposal authorizes no truncation or rewriting of accepted history.
