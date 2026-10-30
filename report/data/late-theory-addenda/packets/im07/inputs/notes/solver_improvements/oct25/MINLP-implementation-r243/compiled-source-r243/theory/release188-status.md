R189 UPDATE: The at-most-one reference is now native-integrated and timed. It is usually slower than native; compact shared-fact certificates improve it but do not establish general speed superiority. The R188 full-data binding correction remains mandatory.

R188: mandatory canonical model-data binding and a tested at-most-one reference solver.
Production and all 646 frozen v79 files remain unchanged. All features are OFF.

IMPORTANT CORRECTION: historical zero-core verifiers compared a certificate's stored admission signature with the fresh original signature but did not compare the supplied core DATA. A coherently altered objective/proof payload retaining the old signature could pass. The adversarial test reproduces that acceptance. Current bound_data_core2102 and bound_data_dual2103 compare the full canonical fresh data with the supplied data before mathematical verification. Use bound_candidate2104/bound_pipeline2105 and bound_native2106 for new experiments; historical checkers are retained only for reproducibility.

R187 was built locally but not published after this gap was found. Its historical pages and sources are inherited here with this correction taking precedence. Its unchanged-checker wording is not the current acceptance policy.

The stronger binding re-audit passed all 516 saved certificates across five measured campaigns: 66+66+96+144+144. No invalid generated result was found. A fresh 216-measured-call, 72-warmup comparison also passed 48 zero-core checks, 96 bounded-dual checks, 192 inner oracle checks, 84 direct original certificates, 96 closed multiplier boxes and 60 native cuts, with zero invalid results. All groups qualify six of six times.

Current bound-check timing remains useful on selected cases: excluded32 native 197.407 ms versus 101.739 ms; excluded64 native 509.012 versus 214.389 ms. Coupled32 native 187.945 versus 170.173 ms is a limited case result, not a broad guarantee. The tiny dual-gap control still favors native 4.224 versus 13.722 ms.

There are 29 new tests in this corrective snapshot: 10 canonical-binding/native tests and 19 at-most-one reference tests. Together with the 15 locally held R187 tests, that is 44 tests since the last delivered R186.

R127 single_active2100 with single_active_reader2109 is a tested reference, not timed or native-integrated. For K=1 and an exact resource balance, it enumerates every possible active pattern, derives its exact state interval from original bounds and omitted linear rows, and checks scalar polynomial/power certificates. R=0 includes no-on and empty-on patterns. It can certify all-pattern infeasibility and handle candidate-specific nonredundant product bounds. The current reader still requires equal effective capacities and positive concave power terms. An initial test was rejected by the old reader's off-product-zero requirement; a dedicated K=1 reader now handles that condition per candidate. The original reader is unchanged.

The historical re-audit script requires locally generated results from the earlier campaigns; no raw results are included. Only aggregate PDF and source/tests/generators are uploaded. No new raw logs, generated models/manifests, per-run results or rational/interval witnesses leave the workspace. No novelty, universal zero-overhead or default-safe deployment claim is made.
