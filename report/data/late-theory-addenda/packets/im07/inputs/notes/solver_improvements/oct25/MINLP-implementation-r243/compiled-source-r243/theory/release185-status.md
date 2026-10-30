R186 amendment: R123 exact-data penalties and the bounded R124 master are implemented and measured. R125 has a tested upper-witness prototype; R126 verification reuse remains a plan. See release186-status.md.

R185: explicit linear-row relaxation cores and checked native full-objective bounds.
Production and all 646 frozen v79 files remain unchanged. All features are OFF.

R112 now has a tested prototype. The caller supplies omitted linear-row indices; the complete objective, variables and bounds remain unchanged. A complete-model fingerprint includes ALL original rows. A core point violating any omitted row yields only a verified original lower bound, with no original upper bound or primal point. Such a point is never installed as a native seed.

Two matched campaigns each contain 144 measured calls plus 48 warmups. Each independently checks 66 relaxation certificates/cuts, including 36 lower-only and 30 strict-original certificates, with zero invalid original point, objective or bound found. Both arms always call SCIP and receive identical initial seeds. No additional proof-derived seed is installed, isolating the bound-only comparison. Row selection is supplied offline, not a general automatic core extractor.

The first campaign uses native_relaxation2050. Its original-model verifier runs before every cut. A later adversarial test found that the direct relaxation_core2048 API alone could accept a mutated private core view unless that external original-model verifier was called. The historical API remains only for reproduction. The current relaxation_core2058 explicitly rebinds the core to a fresh view of the original model before returning. native_relaxation2059 uses this strengthened version, and the complete campaign was repeated.

In the repeated study, equality_satisfied32 improves from native 456.952 to 63.959 ms. equality_excluded64 regresses from 479.644 to 946.667 ms. interval_satisfied8 regresses from 10.636 to 40.099 ms. All groups qualify six of six times, but the weak excluded-core lower bounds often fail to repay proof and cut overhead. The results do not justify unconditional activation.

The full-objective cut verifies the actual ASCII NL G0 linear coefficients, single minimization objective, unit nonlinear objective auxiliary and native offset. Linear-looking terms can reside inside the NL O record, so canonical polynomial coefficients are not necessarily the native linear-objective coefficients. This distinction caused two safe mapping declines in early tests and was corrected before timing. RHS rounding is downward. The cut is on the full native objective, never blindly on nlobjvar alone.

45 new tests pass across the historical pipeline, mapping parser, strengthened rebind guard and native checks. The initial test syntax typo and safe mapping declines are retained in local logs. The adversarial historical direct-API behavior is explicitly reproduced and rejected by the original-model verifier; no invalid measured native cut was found.

R123 objective-preserving Lagrangian coefficient updates and R124 non-improvement screening/bounded dual upper models are derived only, unimplemented and untested at this snapshot. Nonconvex duality gaps, multiplier signs and exact coefficient identity remain essential caveats.

Only aggregate PDF and source/tests/generators are uploaded. New raw logs, generated models/manifests, per-run results and rational/interval witnesses stay local. Use the strengthened 2058/2059 APIs for new experiments, not the historical direct 2048 API. No novelty, universal zero-overhead or default-safe deployment claim is made.
