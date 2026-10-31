# IM08 whole-final review A, round 1

Verdict: FINDINGS. One material cost-scope qualification is required before final acceptance. The scoped replacement theorem and the separate Discopt/SCIP source-cost deferrals are supported.

Reviewer: /root/im08_review_a, inherited gpt-6.1-sol with inherited settings. No provider-signed runtime attestation is claimed. This is a fresh independent whole-packet review, not a split review. I did not read or rely on reviewer B and launched no descendants.

Reviewed payload manifest SHA256: `04e34d0fc83eac9aa19a6de2cabdc4c4e7342cf65077d6ffaa4b2ef4b28a0310`. All 69 payload entries were independently checked for byte count and SHA256 before and after review. The receipt binds the complete manifest record list and the review text.

## Material finding A1: qualify the linear substitution bound

Location: development.md Sections 2 and 5; report.tex, Complete private alternatives and Algorithm, paid cost and refusal.

The admission text permits other local expressions that are affine *after substitution*. The cost discussion then gives O(n*S) arithmetic steps for simple substitution, with S the original expression encoding size. Final affinity does not by itself make symbolic recognition/substitution linear in S. Polynomial intermediates can grow even when cancellation leaves an affine final row. For example P_m(z)-P_m(z)+x_i*z with P_m(z)=product_(k=1)^m(1+z) has linear source expression length and an affine substituted result, while expanding the two P_m expressions before cancellation requires nonconstant-size polynomial intermediates and quadratic arithmetic work. More general compact product expressions can produce much greater expansion. The standalone diagnostic's pmul performs polynomial expansion and is not a proof of a linear general-purpose admission algorithm.

Required correction: restrict the O(n*S) and associated streaming-storage claims to original affine local rows plus the displayed activity-product equalities, or specify a bottom-up substitution algorithm that carries only constant/affine forms and refuses nonlinear intermediate forms. If broader identities are allowed, charge their actual normalization/expansion/proof work separately and do not infer the same bound from final affinity. Keep source/cost/code gates false. This is a cost/report scope correction; the full-model replacement theorem remains valid whenever complete domains and costs have actually been established.

## Complete mathematical assessment

The positive-resource, nonnegative-activity, positive-weight, at-most-one proof gives exactly one active binary and a unique full private vector at each interface state. Complete active and inactive bounds, product bounds, every private row and all expression domains must be substituted. Exact signed affine restrictions yield the claimed closed interval/singleton/empty cases. The packet explicitly refuses zero resource, unsupported private integrality, unknown domains and hidden semantics. An omitted-row containing core cannot certify target feasibility.

Interval inclusion plus a checked upper constant difference and the larger of the two signed endpoint products proves a feasible no-worse identity replacement. Keeping the anchor makes all accepted fixings jointly covered. The subset and replacement maps establish equality of infima, preserve an attained optimizer and handle unbounded-below or infeasible full problems without inventing attainment. Outside nonlinearity cancels because its inputs remain unchanged. The reflection counterexample is valid.

Root enclosure verification by l^q <= a^p <= u^q is valid for the stated nonnegative base and positive rational exponent. Coalescing freshly reconstructed root identities before signed enclosure preserves correlation; cancellation does not remove domain checks. Empty, non-strict, strict and uniform-margin preservation claims are correct. The closed additive near-optimal-set rule requires delta>epsilon; the equality example is valid. Native relative tolerances are correctly separated from additive epsilon. Retained anchors prevent tie-cycle loss.

Interface tightening restricts both source and target domains and preserves the comparison with unchanged private data. Private changes or widening require revalidation. Full-data binding, coordinate identity, mode and postsolve requirements remain contractual; none is claimed implemented. Bit growth, indivisible arithmetic limits, absolute deadlines, work/storage budgets and transactional refusal are appropriately identified, subject to A1's arithmetic-step scope correction.

## Algorithms, improvements and source/native assessment

Direct R144 pointwise proof correctly avoids irrelevant scalar minima and local optimizer witnesses. Shared-root cancellation before enclosure subtraction, cheap complete infeasibility checks and one anchor before multiple anchors are supported. The explanation that identical slope/domain grouping already shares antecedent scalar certificates is correct; cross-slope/domain comparisons can suppress distinct scalar problems. The deferred variants retain their missing proof, source or native-contract limits. No unsupported speed or novelty claim follows.

I independently verified all 13 frozen native blobs against the assigned Git commits and blob OIDs, using immutable git show/rev-parse reads. I read the relevant ownership scopes in Discopt's modules, delta/pass/passes, expression structures, symmetry, structural reductions and reconstruction references, and in SCIP's domcol/dualcomp/dualinfer and nonlinear occurrence/lock owners. The baseline audit accurately states domcol's bounded comparisons, strong-dual gate and lock-conflict exclusions; dualcomp's complete-matrix/strong-dual and dualinfer's weak-dual/all-optima statements are preserved. IM08's possible increment is a complete private nonlinear block replacement, not permission to bypass locks. The selected Discopt carriers do not establish a complete IM08 dual/enumeration contract. Neither solver is qualified by these source observations.

I independently verified the pinned archive hash and the three original NL payloads. I inspected every raw original C-record body independently of the supplied decoded summary: procsel has the two stated unary nonlinear bodies; both supply-chain models have constant C-record bodies and affine Jacobian terms throughout. Bounds, row-side counts and complete decoded records agree with the stated 10/7, 150/255 and 93/114 sizes. Refusing this literal product-row grammar is supported, while semantic absence, prevalence, implied components and transformed coordinates remain explicitly unproved. No native payoff exists to charge as avoided search work; separate false source/cost gates for Discopt and SCIP are warranted.

The mandatory historical notes, chapter contracts/dependency, pending-review handoff/coverage and selected component/root/anchor/test sources were read as historical evidence. Their removable assertions, narrow equal-capacity/fixed-row reader and absent warm2204/warm2225 payloads receive no native, timing or inherited proof credit. The supplied previous report gate hash also independently matched; its prior PASS reviews do not accept this new packet.

## Checks and evidence limits

I reran `python check_exact.py`, `python -O check_exact.py`, and `python validate_packet.py`. Both exact modes returned PASS with 32 checks and 5,949 full-model replacements. Static validation returned PASS for 51 frozen inputs and mode parity. The finite accepted states are independently evaluated in the full original expressions, including nonlinear outside cost, bounds, rows and domains. The diagnostic's rational-square evaluation scope and separate irrational-root checks are correctly disclosed. These are finite diagnostics, not continuum proof, unique independent observations, official prevalence, native timing, numerical integration qualification or actual report build/readback.

No solver/project module, historical native runner, build, TeX compilation, native probe, network or remote action was executed. I wrote only this review and its receipt. The scientific files retained their bound bytes after the deterministic diagnostic reruns.

## Disposition

A1 is unresolved in this payload. Correct the cost scope, preserve this round, and obtain two renewed independent whole-final reviews bound to the corrected packet. `ready_for_code=false`, `report_integration_pending=true`, Discopt source_ready=false/cost_ready=false, and SCIP source_ready=false/cost_ready=false remain required. This review does not authorize implementation or report integration.
