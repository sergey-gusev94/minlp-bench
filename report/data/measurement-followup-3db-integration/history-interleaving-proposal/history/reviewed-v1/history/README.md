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
