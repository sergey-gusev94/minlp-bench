Latest disposition: **APPROVED at `f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6`** after the retained-owner correction. See [the final follow-up review](review-gpt-6.1-sol-owner-followup.md). The historical `f12aceea` approval below remains revoked; its finding is preserved at the end. This code review is not operational authorization.

# Independent review: SCIP cardinality core

Reviewer: GPT gpt-6.1-sol, independent of implementation and the first reviewer. No production source or committed tests authored or edited by this reviewer.

Verdict: APPROVED as a code/mathematics review at `f12aceea426ac2b22324efa4c7a6876364b3c8bc`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This supersedes initial review targets `fe89e7b1` and `8aafc026`. No blocking findings remain. This preparatory review is not root-ready authorization, benchmark dispatch approval, publication approval or a measured merge decision.

## Complete mathematical and code review

Reviewed the full baseline-to-final diff, exact arithmetic, complete original/current source capture, kernel, native witness and bound publication, both build systems, committed tests and mathematical design.

The fixed-count identity with doubled potentials is correct for arbitrary potentials and signed coefficients. Exact residual graph support and complete bounded vertex-cover search preserve that identity. Every cover assignment leaves a purely linear outside count problem, solved by its smallest exact scores. Complete enumeration and source replay prove the retained global minimum. Boundary counts need only their unique point. The thirteen-anchor explanation correctly covers clean triples conditional on resource availability; it makes no unsupported completeness claim under caps.

Checked int64 addition, multiplication, alignment, dyadic normalization and source magnitude limits avoid overflow. Under final coefficient limits, the selected exact carrier value is representable in binary64. Missing pairs, Boolean diagonal idempotence, negative costs, ties and nonprefix cores are handled correctly. All matrix row dimensions are now validated before symmetric indexing, including malformed standalone input.

The native adapter owns exactly the stated count row, quadratic carrier row and original variable domains. Current variables/rows map directly to the original source; cardinality semantics, row sides, exact canonical polynomial, objective ordering and required active/enabled/checked/enforced flags agree. Additional source/current rows, hidden global cliques, implications, variable bounds, domain holes, pricing, Benders and reoptimization refuse. Explicit source/current polynomial comparison covers public generic expression mutation after transformation.

The source objective bound remains valid even under further feasibility restrictions, but witness submission needs actual feasibility. The complete exactly representable point is checked through transformed SCIPcheckSol and the original feasibility check before native submission. My legal NeedsCons=FALSE checker test confirms that an unrestricted winner excluded by hidden rowless feasibility is rejected; no carrier bound is published. This path differs from integer-quadratic fixing, whose unrounded carrier and missing native checker required a separate admission repair. The feature fixes no individual binary variables; its carrier bound holds for every source-feasible point.

## Resolved review issues

- Cooperative stop polling now covers source extraction, shared kernel work and prepublication boundaries. An interrupted computation produces no partial certificate, and a canceled owned solution is freed. Kernel users can omit the native callback.
- Current source rows must be enabled/active, and original/current rows must remain checked, enforced and nondeleted. Hidden domain tables/holes are conservatively excluded.
- C++11 compatibility is preserved for the established no-Boost Makefile path: the comparator now names pair types, and Stop has an explicit callable constructor instead of relying on C++14 aggregate rules.

## Independent final checks

- Reran both canonical CTest targets against the matching final library: all five core and three integration test functions passed, including the 1,260 committed exhaustive comparisons, cancellation, malformed matrix and source-authority regressions.
- Independently compiled and ran `review-sol/oracle.cpp` as C++11: 96 structured signed integer kernels of dimensions 2–16 matched a separate complete original binary-grid oracle; no refusal or wrong result.
- Reran `cxx11-check.sh`: the complete current production plugin compiled as C++11 and the standalone core suite passed all five tests. Output is `review-sol/cxx11-final.log`.
- Independently ran the legal hidden-handler probe `review-sol/hidden_handler.c`: both feature-off and feature-on returned native optimal objective 1 with zero feature bound changes, correctly rejecting the unrestricted hidden-invalid attainer.
- Inspected refreshed three-target activation and four-instance repeated off-check evidence. Targets activate at zero nodes with carrier optima 2, 4.5 and -2; disabled results match baseline status, objective, bound, nodes and LP counts.

The official `cardqp_iqp` arithmetic refusal remains in the declared affected cohort. Constructed models establish correctness/activation only. No local timing or official speedup claim is made.


## Later blocking transformed-owner finding

The author independently reproduced the cross-feature inactive-owner case in `review-transformed-owner.c` / `.log`: a legal earlier callback adds transformed-only continuous y in [0,1] and multiaggregates y=x0+x1. All original variables remain active, original/active counts remain five, and original/active rows remain two; `SCIPgetNFixedVars` is one. The old feature submits unrestricted objective -11, while the hidden owner bound requires x0+x1<=1 and the restricted optimum is -6. A submitted owner's stored value can be zero rather than the actual derived sum, so the existing feasibility calls do not establish owner coverage.

This refutes the broader assumption that active inventory plus a general point checker covers unknown inactive owners. The prior legal rowless-handler probe remains valid but does not establish this separate boundary. Reject unknown fixed/aggregated inventory (all original variables are required active here), add the legal regression and bind a corrected SHA before approval. Root/coordinator and author were notified; no operational records were changed.
