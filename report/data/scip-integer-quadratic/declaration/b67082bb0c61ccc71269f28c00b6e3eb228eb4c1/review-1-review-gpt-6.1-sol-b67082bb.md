# Independent closure review: native integer quadratic ownership

Reviewer: GPT gpt-6.1-sol, independent of implementation. No production source or committed tests authored or edited by this reviewer.

Verdict: APPROVED as a code/mathematics review at `b67082bb0c61ccc71269f28c00b6e3eb228eb4c1`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This replaces the revoked approval at `d6e669feec207000de2a7373b81c4aa286f71bd8` and covers the complete corrective delta through the final SHA. No blocking finding remains. This review does not itself amend root-ready records, authorize publication, or dispatch a benchmark.

## Finding and complete correction

My legal API reproducer registered an always-active `NeedsCons=FALSE` handler imposing x>=1 without any SCIP_CONS objects, with proper transformed-variable locks. The visible model was min e, x integer in [0,2], x^2-e<=0. At the old SHA, feature OFF returned optimal 1; feature ON fixed x=0 and reported optimal 100000. Enumerating explicit constraints did not establish full native source authority.

The final code conservatively rejects unknown handlers that can operate without constraints. Known native rowless handlers are confined to their ordinary optimization semantics; active solution counting is explicitly rejected. `SCIPallowStrongDualReds` alone does not exclude that mode: counting adds model locks, which this custom complete optimizer does not use. The explicit parameter guard therefore closes a real mode boundary.

The closed current model now also excludes cliques, implications, variable-bound records, original/global/local domain holes, unknown active and fixed/aggregated variables, and implied-integral carrier semantics. Every retained live row is active, enabled, checked, enforced and not deleted. The proposed full rational point satisfies global and local bounds, and the exact original-inequality retention check still prevents current-row deletion or weakening. Objective-order and type guards remain in force. Exact solving mode is explicitly declined, keeping the binary64 source theorem separate from higher-precision native rational data.

This conservative scope is preferable to treating a rounded carrier passed to SCIPcheckSol as exact attainer authority for arbitrary hidden carrier restrictions. The full carrier can be a nonrepresentable exact rational. Within the final admitted ordinary explicit source, its exact row/bound validation is sufficient, and the feature continues to fix only exactly representable integer coordinates.

## Mathematical and code review

Reviewed all production/test changes from the previously audited implementation through the final SHA, together with the revised complete derivation. The exact signed carrier elimination, positive-pivot LDL decomposition, ellipsoid enumeration, feasible seed, strict incumbent pruning, tie handling and arithmetic/resource proof are unchanged and remain sound. The new exclusions strengthen admission; they publish no partial certificate. The disabled route remains an immediate switch check. Existing optional-Boost behavior remains intact.

The final rowless-handler checks run during initial capture and again before publication. Native cliques and variable-domain tables cannot silently exclude the exact winner. All active and fixed/aggregated problem variables are owned by the captured source. Local bound checks and local-hole refusal complete the root-domain witness boundary. Explicit current row flags prevent an advisory or disabled row from masquerading as proof authority.

## Independent checks

- Replayed `review-sol/hidden_handler.c` against the final rebuilt library: feature OFF and ON both return optimal objective 1 with zero feature fixings. The former wrong answer is gone.
- Reran the final matching CMake test executable: all 24 tests passed, no failures or crashes. Output is `review-sol/unit-closed-model-final.log`.
- Inspected the meaningful new regressions: legal rowless handler, active counting despite strong-dual flag, disabled current row, native clique, implication and variable-bound tables, implied carrier, and unknown fixed variable. Existing current-row mutation/weakening tests remain.
- Replayed final-guard real target activations on nvs18, nvs23 and nvs24: the feature remains active with native optimal bounds -778.4, -1125.2 and -1033.2. The one-line final exact-mode refusal does not change these ordinary-mode paths. Inspected the author's final-SHA activation/off-check refresh and fifteen-instance structural census.
- The earlier independent 350-case rational C++ oracle (270 exact matches, 80 safe refusals) remains applicable to the unchanged arithmetic/search kernel; no new arithmetic behavior was introduced.

Reviewed mathematical document SHA-256: `f65a3f25b2d0a451dbeadaddabe0fab48e58616a32ff65e7e43328ac7c02e115`. No local timing claim is made.
