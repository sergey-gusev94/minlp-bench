# Independent whole Discopt count-frontier review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the implementation and committed-test authors.
Date: 2026-10-27.
Reviewed final commit: `10e73b336cc44b802d879c5f1f8251b974dcb3fc`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: **APPROVED for protocol benchmarking at exact commit `10e73b336cc44b802d879c5f1f8251b974dcb3fc`**, with no unresolved finding in the reviewed scope. All identified scalar-index and pre-flatten allocation gaps are corrected. The final qualification addendum below is complete. Publication and workflow authorization remain with root.

I read the complete source module, all baseline-to-feature integration/provenance/documentation changes, the complete committed feature tests, derivation, local qualification driver/records and prospective cohort. I reviewed the original `02ea6790` feature and every correction through final `10e73b33`. This is a whole-feature review, not acceptance only of the final guard diff or the native kernel's proof. Source SHA-256:

- `python/discopt/solvers/count_frontier.py`: `fd4abf27172e4f0ef3da22e45bca34b44f76d19cdad809b8aae519221adb8d7e`.
- `python/discopt/solver.py`: `c90a3e98155c481ee8fed171be79e3c7b147ba63cefded44bf496cb8ccb4e744`.

## Complete mathematics

Unlike the native min-fill tree, this implementation uses the original flat variable order. A nonconstant monomial is charged once when its last variable is introduced. Every earlier member remains in the previous frontier by the last-use definition. Forgetting a variable is valid only after no future monomial can contain it. Thus future costs depend on the retained frontier assignment and the accumulated resource total, while the cost already charged may be minimized over other prefix details.

The state invariant is the minimum charged cost of every introduced-prefix assignment with the given retained bits and **entire introduced** resource total. Each transition appends one bit, charges precisely its ending monomials, adds its weight once and projects the retained frontier. The constant is initialized once. Induction proves the state invariant; the empty final frontier and selected final totals give the exact constrained optimum. Signed prefixes must keep their full enclosing interval and may leave and later return to the final selected range. The implementation correctly applies resource bounds only at the last table.

Every improved cell stores its actual full prefix witness. Copying the predecessor and setting the new bit preserves the witness/cost/total invariant, including ties and bit 63. Independent replay checks the full polynomial and resource. A completed empty table is mathematically meaningful, but this wrapper deliberately declines rather than publishing infeasibility. A partial or refused table grants no bound.

The source grammar accepts finite literal integers, not arbitrary rational coefficients. For each affine resource side, a positive gcd and a sign giving the first nonzero primitive weight positive define a canonical integer vector. Signed floor/ceiling division exactly transports upper/lower sides, including a reversed inequality. Two sides must share that entire vector. No LCM or arbitrary rational row normalization is claimed. With primitive absolute weight sum at most 256, every prefix range has at most 257 positions. Constants and opposing row orientations are retained exactly.

For a free continuous carrier, the original cost and sole linear owning coefficient are ±1. The effective minimization pressure chooses the permitted inequality endpoint, or the equality value. Substituting it retains the full original constant and polynomial remainder. It gives an optimizing endpoint representative for every binary assignment, not the assertion that loose inequality-carrier values are infeasible. The resource remains inside the constrained DP. Both original senses and all coefficient signs are valid. Original rows and the original objective are replayed before publication.

## Source, resource and API contract

Every declared independent coordinate is explicit BINARY/INTEGER with the complete exact box [0,1]; implied-integral continuous coordinates are not admitted. One free scalar continuous carrier is optional. Builder rows/objectives, logic, complementarity, Parameters, independent extra resources, nonzero separately stored row RHS and unsupported grammar refuse. Iterative source traversal visits every operand before cancellation or a zero power can erase it, detects active cycles, memoizes shared DAGs and caps source frames, nodes/payload and polynomial terms. Binary idempotence is valid only on these checked domains; continuous-carrier self-products are not idempotently reduced. Carrier cross terms are refused by the owning-row/objective checks.

Raw coefficients and completed/cached AST-node polynomial absolute sums stay below 2^46. Temporary product/power factors enforce individual coefficient and term caps, use exact Python arithmetic and are checked for the absolute-sum bound when the AST node completes. The final DP polynomial is checked independently. Every DP path charges disjoint source terms, so Python integer arithmetic converts exactly to int64 and cannot collide with the 2^62 unreachable sentinel. Final objectives and endpoints are integer/binary64 representable, and the ordinary complete `verify_point` must additionally report the same objective. No numerical evaluation disagreement is turned into an exact certificate. The final result uses the registered `exact_search` provenance and matching primal/dual value.

The four-million allowance includes source/planning work and a conservative complete table estimate before table allocation. Width 11 and 24 MiB planned simultaneously live cost/witness arrays bound the table. Deadline checks occur during traversal, planning and tables and around final validation/publication; this is cooperative admission, not forced preemption inside a library call. The granted recognition time is at most one second, five percent of the solve limit and the whole-solve remainder. Resource refusal returns to the ordinary solver with no partial certificate or model mutation.

Default-off execution reads only its environment switch before skipping the feature. The final gate reuses the existing caller-intent table and checks the remaining explicit backend/start/decomposition controls. It leaves presolve=False, callbacks, custom solver/backends, NLP options and heuristic overrides on their ordinary dispatch/validation path. Existing outer strategy and budget checks remain active. There is no inserted SolverTuning field or positional compatibility change. Adding `exact_search` to the closed result provenance vocabulary has the correct meaning and preserves serialization.

## Findings addressed before the frozen revision

The initial indexed-source lookup could allocate `np.arange` using an undeclared base variable's uncapped size before recognizing that it was outside the model. The first correction checked captured declared identity/layout before indexed or summed allocation. A subsequent author audit correctly found that a small base still permits a huge advanced-index allocation, and that original bound `ravel` calls preceded the declared-size cap. Final `10e73b33` admits only scalar integer/full-arity integer tuple indexing, refuses bool and advanced indices before NumPy operations, and computes negative-index/C-order offsets arithmetically. Exact variable type, scalar count and cumulative column count, numeric bound array shape and size are checked before flattening. Thus every admitted flattening copy is tiny. Spy regressions cover undeclared huge bases, huge range/broadcast-view indices, oversized/bad-shape bounds and proper small noncontiguous controls.

The initial early hook did not protect presolve=False and several explicit caller options. Final gating uses the existing option-intent authority plus explicit additional controls; regressions exercise those routes and preserve later invalid-selector errors. The author also tightened cached-node storage in the preceding correction. I reviewed all final changes; no finding remains in these areas. No production source or committed test was edited by this reviewer.

## Independent checks

- Independently reran all **54 final feature tests**, passing. Log: `review-sol-final-10e7-tests.log`. Earlier targeted runs are retained separately rather than relabeled as final executions. The absent pytest-timeout configuration warning and expected LP node-callback warning are identified; neither is a feature failure.
- Independently reran the shared closed-provenance and serialization tests affected by the new result source: **2 passed**. Log: `review-sol-provenance-tests.log`.
- Independently authored `../review-sol-oracle.py`, testing **96 complete original source models** against **12,240 exhaustive binary assignments**, plus the standalone Python recurrence. Cases include signed/zero weights, positive gcd scales, opposing ranged sides, constants, degree-four objectives and all combinations of objective/carrier/row signs. Every Python source case activates and every exact objective/bound matches the independent optimum. The native implementation independently activates on the same original-model panel and matches too, despite its different elimination order. Final script, inputs, commands, native logs and aggregate results are retained under `../review-sol-oracle/`. The oracle was rerun on final `10e73b33`.
- Independently reran both final exact-option 64-variable epigraph NL activations, obtaining certified objective/bound 64 and 139, zero nodes and complete original-point validity. Final-source logs: `review-sol-final-10e7-path64-count32-epigraph.log` and `review-sol-final-10e7-path64-signedfields-epigraph.log`.
- Verified the four baseline/candidate-OFF repetitions of each of four qualification inputs have identical status, objective, bound and nodes. Deterministic mode, single-thread environment, disabled concurrent MILP cross-checking, fixed node caps and a nonbinding solve-time budget match the protocol. Ordinary positive controls are distinguished from feature activations.

The ten official prospective cohort members are included by metadata structure rather than outcome. All currently refuse declared boxes or literal-integer coefficients before the DP; no official activation is inferred from constructed targets. Natural-order and native tree admission can differ. No local timing/default-readiness claim is supported.

## Final qualification addendum

Signed 2026-10-27 by GPT gpt-6.1-sol, `/root/sol_protocol_review`.

Verified clean final HEAD, `git diff --check`, every source-file digest in the manifest and the exact final qualification digest. The final packet binds this source, exact option `DISCOPT_COUNT_FRONTIER=1`, frozen baseline, deterministic/thread settings and all original-point checks. Both final actual NL activations were independently rerun as listed above. Four off-check inputs each have two baseline and two candidate-OFF records with identical status, objective, bound and nodes. The original model/point provenance and official structural refusals remain explicit; no prototype speed or official positive admission is claimed.

The completed broader batch spanning source edits reports 3,779 passes, four failures and 215 skips. All four failures are classified. Three inspect/linecache-sensitive tests pass fresh stable-source and isolated-baseline replay; I additionally reran both source-inspection checks successfully. The fourth asserts package/extension directory identity, which failed in the source-PYTHONPATH setup loading the unchanged extension from the frozen baseline installation. The exact loaded Rust artifact is byte-identical in both arms, SHA-256 `8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224`; no Rust source changed. The owner placed that identical artifact in the ignored local package location, and both layout checks now pass. Another redundant broad repeat was stopped and is not counted as a passing suite. The separate three MissingJaxError adversarial failures reproduce in the isolated frozen baseline. These are recorded limitations of the local test runs, not silently omitted failures or a complete broad-suite passing claim.

I reread the final derivation and verified its corrected completed-node versus temporary-factor magnitude statement. The proof and final code agree. Final evidence SHA-256 bindings:

- `local-results.json`: `19f27ae3f0964368dfee2ba58dbbe63d3f8ddf67826f399a989583f8a9019875`.
- `derivation.md`: `7300a3cbb02129936e3f9db2b76afdd20536dd00b007a436cb05643e4aeff31c`.
- `affected-structure.json`: `5814fee4177fbe3cab7d9064f47250179b45872199a7c5ee54d557cca83fc835`.
- `smoke-classification.json`: `ff92d4ba58893f5dd9325cc7323a8154e8561406b1474c565fae5cd88877bb8e`.

The whole final feature's mathematics, source grammar, resource refusal, routing, original feasibility/objective replay, result provenance and local qualification are approved. No publication, dispatch, merge or ready-record action was taken by this reviewer.
