Retained development evidence; no adverse result is discarded.

The first suite ran 50 tests: all 42 existing tests passed; six new tests failed
because the sparse schema 2 setup had not hydrated the newly protected actual
report gate files. The standalone first interleaving run reproduced the same
six errors. Both complete logs are retained. The fixture now explicitly checks
the migration checkpoint during setup, which loads those exact Git blobs before
filesystem hydration ends. Production checks were not relaxed.

interleaving-second.log records all eight then-existing interleaving tests
passing. A ninth test subsequently added full-output schema 2/no-op schema 3
identity. tests-final-candidate.log records the complete final 51-test PASS.
The two edit scripts preserve implementation provenance; they are not an
application mechanism and must not be run. No independent review has yet been
performed at this initial freeze. Later review findings and any superseded
freezes/reviews will remain here or under reviews/.


Both first whole reviews FAIL on freeze cef6e95c81e308b22d1cad3e71960c9e476a4830dcf2d783d6753b81d0d25545.
Their independent full-checker probes found the same blocking gap: first
positions did not bind declared feature identity to their physical rows, and
v1's feature-keyed dictionaries masked swapped or mismatched later first rows.
All original reviews, receipts, logs and probes remain under reviews/a and b;
the entire reviewed payload is preserved under history/reviewed-v1/.

The correction binds every first position to both its matrix feature and ledger
solver/name pair before projection. Two regressions add fully validated later
first admissions to cover matrix-only, ledger-only and paired swaps under
unchanged pins, a repinned mislabeled plan, and duplicate workflow counting.
The existing builder now accepts explicit synthetic feature/run/candidate
identities; acceptance validation and all 42 original test bodies are unchanged.
New whole reviews must bind the corrected final freeze; earlier FAIL reviews
are not votes for the correction. fix_ownership.py records the transformation
attempt and is not an application tool; its initial test-builder parameter
shadowing and PR string interpolation were caught on inspection and corrected
before running the corrected suite. No production check was relaxed.

The corrected complete suite passed all 53 tests in 99.722 seconds; see
tests-corrected.log. contracts-check.json confirms all 42 original test bodies,
unchanged canonical caller files, unchanged production pins and a clean shared
repository. The corrected application patch reproduces all five postimages.
