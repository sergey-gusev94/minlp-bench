TL-R3-01 test-only response for NEW narrow R4

The unchanged optimized-Python nonmatch test mocked `_ordinary`, receipt admission,
raw authority and SCIP source comparison but omitted `_import_frozen`. The SCIP
reader calls that real importer before the mocked authority. Runtime imports may
fail first; if they succeed, the inert `receipt=object()` has no `.nl`. The mocked
source revalidation then permits a `declined` fallback, which cannot satisfy the
script's required `no_change`. This failure is predicted from source, not observed:
no old/new test, subprocess, package import or native operation was executed.

Only features/transport/tests/test_native_contracts.py changed. The embedded
script now supplies an explicit inert theorem-import boundary. It requires the
same receipt identity, returns a separate theorem sentinel and records the import.
The mocked authority checks the exact receipt/theorem pair and records its entry.
The final ordered boundary check requires import then authority; the original
ordinary-model identity and no_change checks remain, and a non-None handle also
refuses. The forbidden replacement builder remains. Every new condition raises
explicitly, so -O cannot erase it. The fixture explicitly states that raw/native
admission is mocked. It tests nonmatch preservation, not raw equivalence.

The actual mandatory full raw checker, original-model authority and public inherited
reader cap are unchanged. No production, other test, fixture, README, current API,
R3/R2/R1 review or old handoff/receipt was rewritten. R3's static TL-R2-01 closure
remains its scoped disposition; new narrow R4 is pending. P0/raw checker scope is a
separate accepted static premise, not execution or native qualification.

All 72 exact R3 input hashes were checked before edits and copied before correction,
along with both R3 review files, to transport-r3-preimages. The old embedded script
was extracted there as text only, never executed. The preservation index records
74 files and that extracted stand-in. All copies match. Exactly one of the 74 live
input paths now differs: the intended test file. All production and nine dependency
hashes remain unchanged, including shared checker 742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27.
Old R3 response/manifest hashes still identify the preserved candidate; the new
transport-r4-manifest.json records the one changed test's current identity.

Only AST syntax parsing of the changed file and its embedded script, text diff and
hash/preservation checks ran. Project imports, collection/tests, -O subprocesses,
native/ASL/solver calls, builds, CI and jobs remain UNRUN. The suite still has 36
authored functions; no collected/passing-case count is claimed. No release was made.

Predicted negative controls, all NOT executed: remove the theorem-import stub and
the original real-import/inert-receipt failure returns; pass a different receipt or
theorem and the explicit boundary checks fail; skip either boundary and the final
order check fails; invoke replacement and forbidden _build fails; return a changed
ordinary model/status/handle and the final explicit condition fails. These controls
explain the test's discrimination; they are not invented runtime results.

The JSON response lists physical paths, before/after hashes, exact test-only diff,
production/dependency identities and preserved evidence. Root may separately release
the pure/mock tests after narrow R4; this response grants no test/native permission.
Historical evidence, stopped attempts, scientific distinctions and defaults are
unchanged. No harness/log route acceptance is inferred.
