# Independent final finite-energy-cover review with bounded midpoint fallback

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the implementation and committed test authors.
Date: 2026-10-27.

Exact reviewed commit: `a86d6f2cfb2c7c43e7fa7e4d97c818c8d4337e37`.
Production module SHA-256: `6e0d88a94b443b0294d7883711627ae4006e920fd8495fb3660db6df7c519832`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **APPROVED for the protocol decision run at exact commit `a86d6f2cfb2c7c43e7fa7e4d97c818c8d4337e37`**, with no unresolved finding in the reviewed scope. The final qualification addendum below is complete. Operational authorization remains with root.

This review covers the whole final feature. I previously read and independently reviewed the complete source, mathematics, integration and tests through `5839c637b7`, recorded in `review-gpt-6.1-sol.md`. I have now read every production and test change from that commit through `a86d6f2c`, checked their composition with the complete original proofs and source/publication contract, and rerun all final committed groups. This does not approve only an isolated arithmetic helper. The old signed receipt remains exact to its historical source rather than being relabeled.

## Midpoint theorem and implementation

The final midpoint note is independently approved in `../review-midpoint-gpt-6.1-sol.md`, bound to SHA-256 `a139fd97b0347a9cd30d645742f779df65eccdba3bbd7ab4139215442a5c7ee8`. Before fixed substitution, the exact average of two necessary oriented source inequalities is necessary for every original feasible point. After verified fixed substitution and current bounds, the existing complete-cover tests apply to the captured current subproblem; valid prior equivalent or optimum-preserving transformations transfer its attained optimum to the original problem. This does not claim to recover original alternatives already removed by valid strong-dual reductions.

The code averages already normalized resources, so finite sides, constants, inequality orientation and exact fixed contributions are included. Both inputs must independently satisfy the positive-diagonal grammar on every active independent integer coordinate. The free carrier's owning row was excluded by the original `resources()` contract. No cross terms, indefinite-resource recovery, negative multipliers, multiplier search or recursively derived resources are added.

Only after the old singleton, integer network and binary chord routes fail does `midpointCover()` collect eligible source resources and try unordered pairs in deterministic order. It checks the 32-pair limit before combination and charges the attempt, scaling and coefficient merge against the same model budget. It keeps one derived candidate at a time and never resets work or deadlines. Existing singleton or integer-rectangle tests are freshly applied to that exact candidate. A derived row is never installed into the user's model and does not replace either original row.

The original complete witness filter still checks all original rows, current bounds and carrier reconstruction. A relaxed midpoint-cover lower bound alone does not authorize fixing. An infeasible relaxed minimizer requires the complete explicit scan, or a feasible tie at the already proved lower bound. A failed singleton, empty feasible cover or exhausted resource budget cannot publish a point, bound, cutoff or fixing. Successful old paths do not call the fallback. The default-off branch remains unchanged.

The complete prior proofs for singleton gaps, the strict `min(E6,4*E4)` integer cover, energy-prefix minima, full quadratic deltas, signed weighted binary chord enumeration and free-carrier endpoints remain valid. Original/current exact source identity, genuine row ownership, native hidden-store and inactive-owner closure, local domain checks, explicit type requirements, numerical round trips, solver stop checks and publication sequencing are unchanged. The static-problem and pinned stock-plugin scope of the previous receipt remains in force. The feature preserves an optimal assignment; it does not repair inherited SCIP numerical objective reporting or install its exact proof value as a native bound.

## Tests and independent checks

I independently reran final **23 integration groups and 16 kernel groups** with one test job and BLAS/OpenMP thread variables fixed to one. All pass, with no ERROR, invalid-stage or crash diagnostic. Logs: `review-sol-a86d-integration.log` and `review-sol-a86d-kernel.log`.

The new committed tests provide distinct confidence for zero/positive-slack native activation; upper/lower orientation with unequal weights and gradients; the strict budget boundary; pair 32 versus pair 33; full original side-row filtering; exact coefficients where a binary64 midpoint would incorrectly remove a feasible binary point; refusal of original indefinite inputs; midpoint rectangle fallback requiring a complete scan; and shared operation/deadline refusal. I found an uninitialized `Row.hasupper` in an intermediate orientation fixture. The final frozen test initializes it explicitly. The corrected rectangle test also accurately expects explicit filtering when the implicit minimizer violates an original resource.

I independently authored `review-sol-midpoint.cpp` and rebuilt it against the actual final source using C++11 and UBSan. It generates 200 complete two-row integer models with unequal positive weights, shifted centers, opposite gradients, varying positive slack and full linear objectives, then compares the result with exhaustive evaluation of the original two inequalities and objective at **128,366 integer points**. All exact optima match. Separate cases confirm that pair 32 is processed and pair 33 is skipped. No UBSan diagnostic occurs. Final executable/log: `review-sol-midpoint-a86d` and `review-sol-midpoint-a86d.log`.

The prior final-source prefix/delta oracle, arithmetic review and whole-source tests remain supporting evidence for unchanged kernels, without being relabeled as later-source executions. New final-source tests above exercise their composition with the fallback.

## Qualification addendum

Signed 2026-10-27 by GPT gpt-6.1-sol, `/root/sol_protocol_review`.

Verified clean final HEAD, the production hash above, and clean `git diff --check`. The refreshed manifest and affected-subset metadata name final `a86d6f2c`, source `6e0d88a9...` and clean CLI marker `a86d6f2cfb`. All 11 activation records and logs use exactly `presolving/finiteenergycover/enabled=TRUE`, show positive feature fixings, return the expected optimum and carry that marker. This includes both new original two-row midpoint cases; independently reran their exact recorded commands and verified matching status, objective, bound, zero nodes and `midpoint-singleton` activation. Commands/results/logs are retained in `review-sol-a86d-activations.json` and corresponding log files.

The five four-way off-check sets again match exactly for status, objective, bound, nodes and all recorded LP-iteration categories. The feature does not activate, candidate logs carry the final marker, threads are one and no time budget binds. The refreshed structural census includes the new fallback with the same pair/work/admission caps, disabling only the private recognition deadline. It still reports two admitted original NL sources, 744 declines and three baseline-reproduced unsupported-reader errors among the 749 sampled inputs; 860 inputs exceed safe raw dimensions. The affected set remains the two `ball_mk2` inputs. This establishes scope and deterministic off behavior without a speed claim.

The author's final UBSan log passes all 16 kernel groups without a diagnostic. My independently run committed groups and actual-final-source UBSan exhaustive oracle are described above. Final evidence SHA-256 bindings:

- `local-evidence.json`: `c8c74e26fb8cd7fd98ce91c18bfb434c6d9129ae0caec618b3b1bc8dba322a0f`.
- `affected-subset.json`: `7eca0f0285fc963cdd5af52a749201e199d2a80769c18fd462313372d1f90177`.
- `census.cpp`: `8ff60b3c807100adbcf43f05ef744d4372ea0888892703daf0920926c12191e2`.
- `census.tsv`: `6d57fd2e1cea9254b54e4e067ea90b322e01deecd0b0b4d6343496a0e305292e`.

This completes the whole final feature's correctness, mathematics and local qualification review. Publication, benchmark dispatch and performance/default decisions remain outside this receipt. A revised report chapter requires its own final hash binding; the prior chapter receipt remains tied to the earlier draft.
