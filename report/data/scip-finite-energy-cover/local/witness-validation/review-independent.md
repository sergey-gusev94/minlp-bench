# Independent whole-feature review: native finite energy covers

Approved commit `ca411b9e6de604987a26d475722998e64a11ca29`, based on frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Reviewer: `/root/cover_validation/whole_independent_review`. This is a new whole mathematical and code review, independent of both the author and the required-model reviewer. The worktree was clean at the final check. No solver source, tests, shared report, PR, parameter default, tag or server state was changed by this reviewer.

## Scope and conclusion

I inspected the complete feature source and build wiring, its integration and kernel tests, and the singleton, carrier, midpoint and integer-network threshold proofs. The reviewed production source has SHA-256 `874919cb10ab2bbb53900ce769b389115701efdcfdf14ac425abc7e8d80a52dc`; the integration fixture has SHA-256 `95b824302282adb8a178c1a3acaa7244bdb9652a3c1853e79c56c93d3ab08ef3`.

No required correction remains in this commit under its stated contract: recognized scalar quadratic source, exact bounded arithmetic, closed original/current ownership and native side restrictions, and pinned unmodified stock constraint and event-handler semantics. This is code and mathematical approval. Publication, the first protocol decision run and the performance judgment remain with root; the switch remains off.

## Mathematical verification

- The singleton criterion uses the unique global integer minimum and the least neighboring alternative gap. `leastgap + minimum > tolerance` is the strict sufficient condition; box containment and all source rows are checked afterward. This global-integer specialization may decline useful endpoint cases but cannot omit a competing resource-feasible integer point.
- In a simple bipartite balance graph every nonzero balanced support has minimum degree two. A support of at most five edges must be a four-cycle. Nonunit amplitude costs at least `4*E4`; every other support costs at least `E6`. Thus the strict `B < min(E6,4*E4)` cover is complete, including disconnected graphs and missing-edge infinity conventions. The code additionally enlarges B by a conservative tolerance.
- Exact row normalization, balance and gradient-potential checks establish the energy identity. The separable implicit minimum keeps two distinct column choices and is only published with a feasible attaining point. Otherwise the complete bounded scan or a feasible tie at that lower bound is required. General quadratic deltas include all diagonal, linear and cross contributions.
- The binary route verifies row scaling consistency, enumerates every global chord assignment and uniquely completes forest edges by leaf balances. Amount/sign checks and zero residuals give a complete finite cover; all other original rows and the full objective remain in the filter, including disconnected cross terms.
- The free carrier endpoint follows the sign of the sense-normalized objective coefficient divided by its unique linear row coefficient. The carrier must be free, have one owner, have no implicit-integrality tag, and have the required finite optimizing endpoint. Loose feasible carrier values are not claimed unique.
- The midpoint fallback combines only necessary oriented original resources using exact nonnegative halves, after ordinary routes decline, with one shared budget and at most 32 unordered pairs. It retains every original row, never recursively pairs derived resources, and gains authority only from an existing complete cover and attainer.

## Source and publication verification

I checked injective original/current mapping, exact row-side and objective proportionality, complete current row ownership and checked/enforced flags, fixed-owner inventory, local/global bounds and holes, lazy bounds, cliques, implications, variable-bound stores, counting, dynamic plugins and unknown events. The closed stock-plugin contract excludes arbitrary callback replacement; no speculative generic callback layer is needed for this correction.

The new original-model check is necessary because exact polynomial equivalence can coexist with different numerical expression evaluation after an equivalent presolve. It now runs before the existing current-model check, incumbent submission or any fixing. A false original check frees the temporary solution and publishes nothing. Both check return codes and feasible flags are handled correctly. Existing stop/deadline checks still run before and after publication; native checker calls remain cooperative rather than preemptible. The off path returns before constructing the model or proof budget. Registration is outside the PaPILO conditional and uses only standard C++/SCIP interfaces.

## Independent executions

1. Reran the 24 final integration groups: all pass, including the owner-preserving original-expression regression and its finite control.
2. Compiled a separate kernel executable with UBSan and the exact production source; all 16 groups pass with no diagnostic. The linked core SCIP library is not claimed instrumented.
3. Compiled an independent owner-preserving public-producer fixture against this exact source. The invalid original expression has original/current numerical checks false/true; enabled production now returns DIDNOTFIND with zero fixings. A finite control has true/true checks and still fixes one coordinate. Disabled production makes zero fixings. All three complete ordinary solves at objective -1 and exit zero.
4. Recompiled and ran those same three producer-boundary cases with UBSan covering the producer and driver. All pass without a diagnostic; the linked core SCIP library remains uninstrumented.
5. Ran an independent exact-Fraction threshold oracle on 120 weight models and 26,200 balanced original assignments. All 700 strict-energy admissions are zero or signed unit four-cycles. This finite support check supplements the proof; it is not a timing study.

The first independent reuse of the older crosscut driver reproduced a later cleanup failure after replacing an owned nonlinear child with an ownerless node. The same later failure occurs with the feature disabled, so it is not attributed to the new check. Those failed observations are preserved. The final owner-preserving fixture above avoids replacing nodes and exits cleanly in every mode. The stable old-source reproducer demonstrates a numerical original-witness validation gap, not a wrong mathematical optimum or status; both old ON and OFF ordinary solves return -1.

## Clean author qualification inspected independently

I inspected all 11 intended activation logs, each with clean runtime marker `ca411b9e6d`, the exact candidate option `presolving/finiteenergycover/enabled=TRUE`, an optimal result and zero nodes. I also checked all five models times four baseline/off records: status, objective, bound, nodes and all eight recorded LP iteration categories agree, and no time limit binds. These are local qualification results and support no timing claim. The declaration and eventual server evidence must retain their own provenance.

Exact source, test, command, log, oracle and clean qualification hashes are retained in `witness-validation/independent/final-provenance.json`. All independent artifacts are under `witness-validation/independent/`.
