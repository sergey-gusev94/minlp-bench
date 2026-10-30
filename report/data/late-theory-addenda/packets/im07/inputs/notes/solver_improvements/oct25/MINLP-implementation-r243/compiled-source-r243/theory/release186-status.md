R187 amendment: one complete final verification with explicitly unchecked internal construction is implemented and measured. Immutable-descriptor and enclosure caches remain unimplemented. R127 at-most-one activation remains derived only. See release187-status.md.

R186: exact-data Lagrangian bounds, bounded dual certificates and limited primal recovery.
Production and all 646 frozen v79 files remain unchanged. All features are OFF.

R123 now updates admitted rational coefficient data exactly, with an independent coefficient-difference check against the original omitted rows. The modified-core point is original-feasible only after all omitted rows pass. Its original upper enclosure subtracts the exact multiplier term. Negative inequality multipliers are rejected.

R124's bounded one-multiplier master is implemented. Core-feasible witnesses provide affine upper models, maximized exactly over an explicit box. An independent convex-combination certificate using at most two lines verifies the master upper bound. Closing that multiplier-box gap is NOT an original primal solution. A deliberate two-item example retains a primal-dual gap of one.

First campaign: 162 measured calls plus 54 warmups; 48 zero-core checks, 48 bounded-dual checks, 96 inner oracle checks, 42 direct original certificates, 48 closed multiplier-box certificates and 54 native cuts; zero invalid results. All seven larger applicable cases obtain direct original certificates, but coupled32 still regresses from native 180.611 to 332.624 ms. The dual-gap control retains native fallback.

The zero-first variant reuses the cheaper R112 zero-multiplier core. Second campaign: 216 measured calls plus 72 warmups; 48 zero-core checks, 96 bounded-dual checks, 192 inner core-oracle checks, 84 direct original certificates, 96 closed multiplier boxes and 60 native cuts; zero invalid results. Excluded64 is native 478.255, zero cut 846.560, plain dual 321.686 and zero-first dual 319.222 ms. Coupled32 is native 196.927 versus zero-first 330.892 ms. Satisfied cases often favor the simpler zero-cut route.

57 new tests pass: 8 exact-data Lagrangian, 8 bounded-master, 21 coefficient-identity, 4 direct/fallback pipeline, 12 zero-first and 4 primal-segment tests. One early test incorrectly assumed a dual-optimal tie would return an original-feasible minimizer; corrected test records the genuine gap and allows the infeasible tie. Initial failure log is retained locally.

R125 two-witness activity-segment primal recovery has a tested original-upper prototype but no timing/native integration. It requires activity-only omitted rows and positive-support union at most K. It never rounds binaries or supplies a global lower bound. The two-item cardinality counterexample declines.

R126 certificate-factoring and exact cache reuse remains a plan. An optional profiled excluded32 call observes repeated model scans and verification; profiler timing is NOT benchmark timing. Any future optimization must preserve a complete independent final acceptance check and full-input cache keys.

Only aggregate PDF and source/tests/generators are uploaded. New raw logs, generated models/manifests, per-run results and rational/interval witnesses remain local. Multiplier limits and omitted row indices are supplied, not inferred by a general automatic extractor. No novelty, universal no-overhead or default-safe activation claim is made.
