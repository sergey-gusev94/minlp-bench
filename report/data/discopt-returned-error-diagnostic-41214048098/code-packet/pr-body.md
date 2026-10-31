Discopt returned failure reasons and source/route metadata are currently discarded by the benchmark worker. Retain a bounded whitelist as diagnostics, with `returned_error` separate from exception `error`; preserve legacy metrics and classification.

Freeze an eight-case development-exposed diagnostic cohort from completed run 41205577690 and document its selection and interpretation. No solver code, workflow, baseline or formal comparison changes.

Validation: 29 unit tests pass with fake model/results and mocked process launches. A fresh fake-solve cache check confirms the changed results recipe and cohort use a separate BASE entry and retain its observed origin; no native solve/build was run. Two independent scoped reviews and live gates are required before the single authorized diagnostic dispatch. Leave this PR open and unmerged; both feature holds remain.
