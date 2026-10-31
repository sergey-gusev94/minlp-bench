# Finite-fibers numerical witness correction

This directory preserves the local qualification for the replacement of unmeasured native commit `7b85e870a714c2a0243f7cb63b8a83368339598a`. The native decision entry remains held until two renewed whole-feature reviews and root authorization. No server run, merge, default flip or baseline change is made by this work.

The regression compares a canceled finite SUM chain with an otherwise identical chain whose raw intermediate value is invalid in SCIP. Both canonical exact models have optimum zero. On the pinned old producer the finite case passes and the invalid-original case fails the expected zero-fixings assertion: the original numerical point check is false but the producer fixes one integer coordinate. Full enabled/disabled continuations keep optimum zero. This does not demonstrate a wrong optimum or status.

The replacement checks the full original and current numerical witness and then revalidates live proof authority before fixing. The exact optimizer is unchanged. Final source, tests, activations, disabled comparisons, reviews and compilation receipts will be bound to one clean source commit in the final manifest.
