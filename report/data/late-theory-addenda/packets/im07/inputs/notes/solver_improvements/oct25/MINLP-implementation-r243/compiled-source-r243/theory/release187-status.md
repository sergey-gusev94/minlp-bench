R188 CORRECTION: R187 was held locally and not published after a coherent-payload/stale-signature verifier gap was found. Current APIs compare canonical original data, not just a claimed signature. The 516 saved certificates pass the stronger re-audit. See release188-status.md.

R187: explicitly unchecked construction followed by one complete final verification.
Production and all 646 frozen v79 files remain unchanged. All features are OFF.

R126's first implementation removes duplicate nested full audits, not the final mathematical checks. Private unchecked builders create candidates; candidate_dual2091.build exposes only an unchecked_candidate wrapper. The public checked API and native pipeline invoke the unchanged zero_first_dual2078 verifier before any direct result or native objective cut.

The pipeline captures the original-model fingerprint BEFORE invoking the builder and checks it again afterward. A builder mutation, including one before its own internal fingerprint, causes the private immutable NL snapshot to be reloaded for native fallback and validation. Claimed verified flags are not accepted. Normal measured runs still load the original model once.

15 new tests pass, including exact agreement with the prior route, sorted serialized replay, corrupted candidates, private-view mutation, wrong Lagrangian mapping, caller-model mutation with snapshot reload, forged verified flags, and prevention of an invalid native cut.

Campaign: 216 measured calls plus 72 warmups; 48 zero-core checks, 96 bounded-dual checks, 192 inner oracle checks, 84 direct original certificates, 96 closed multiplier boxes and 60 native cuts; zero invalid original point, objective or bound found. All groups qualify six of six times.

Excluded32 improves from the previous zero-first route's 161.950 to 93.650 ms, versus native 173.931 ms. Excluded64 improves from 343.653 to 214.599 ms, versus native 495.407 ms. Coupled32 is near parity, native 185.403 versus candidate 183.888 ms, not a robust speedup claim. The tiny dual-gap control still favors native 4.248 versus 13.488 ms, and nvs01 retains overhead.

A separate profiler diagnostic records six structural recognizer calls versus ten previously, and nine flow-verifier calls versus nineteen. These are diagnostic counts for one excluded32 run, not benchmark times. Immutable-descriptor and exact power-enclosure caches are still unimplemented.

R127 at-most-one activation plus exact resource balance is derived only at this snapshot. It reduces each possible active activity to a scalar state problem and could solve the deliberate dual-gap case directly. Complete candidate coverage, original bounds and extra-row interval reconstruction remain required; no implementation or performance claim yet.

Only aggregate PDF and source/tests/generators are uploaded. New raw logs, generated models/manifests, per-run results and rational/interval witnesses stay local. Private unchecked builder records must never be used as certified original bounds. No novelty, universal zero-overhead or default-safe deployment claim is made.
