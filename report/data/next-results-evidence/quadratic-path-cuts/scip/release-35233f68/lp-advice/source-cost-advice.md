# SCIP JC02 bounded native-LP counterfactual diagnosis

The tested rows have sound arithmetic export and substantial native violations. They produced no material objective improvement in independent numerical copies of three strengthened native root LPs. This supports a limited cost/usefulness deferral if no other qualified consumer is established. It does not prove family redundancy or exclude downstream search benefits. Neither conditioning, three-variable physical support nor a simpler closure deficiency is a sufficient reason by itself to defer these rows.

This is diagnostic evidence only. No row was installed in a live SCIP solve. No production source, candidate build, runtime option, committed solver test, default activation, OFF comparison, PR, dispatch or speed measurement was created. Parent owns final qualification and independent whole-investigation reviews.

## Native capture and source identity

A new observer main was compiled and linked to the approved pristine AB5 release object composition, replacing only executable main. Its source, commands, reused-object hashes, binary hash and execution receipts are retained in this directory and `extended/`. The SCIP checkout was not edited or rebuilt. The observer uses the parent's delayed root route with ordinary separation policies unchanged, one node, ten solver seconds, and one LP/parallel thread. It reads public solved-LP arrays and writes exact hexadecimal binary64 values. It adds no live cut, bound, constraint or LP basis change.

All three target query objects exactly reproduce their respective parent `delayed/` query records, including means, bounds, square/product values, lock data and callback metadata; `offline-rows.py` asserts this equality before running counterfactuals. The snapshots have no non-LP row entries, all row constants are zero, and loose objective contributions are zero. The finite LP is therefore copied directly by its objective, column bounds, row sides and coefficients, with no hidden non-LP contribution inferred. Pending cuts are zero at all three captures:

- nvs17 POINT3: 44 columns, 66 rows, separation round145, 3266 LP iterations, 542 cuts applied, native objective −1104.948423639108.
- nvs19 POINT3: 54 columns, 78 rows, separation round127, 10450 LP iterations, 569 cuts applied, native objective −1104.502926245008.
- nvs24 POINT10: 77 columns, 84 rows, separation round277, 18136 LP iterations, 1455 cuts applied, native objective −1035.8799562244444.

These are genuine default-policy strengthened root LP queries, not proofs of exact or exhaustive baseline closure. The observer itself is a diagnostic addition and is not a feature activation.

## Selected rows and export

The six-row selection was fixed in `extended/counterfactual-selection.json` before offline outcomes. It includes the strongest reported pending-zero uniform/fan candidate for nvs17 and nvs19; the nvs24 exact generic31 certificate on path `(12,11,20,16)`, mask5; the explicitly requested simple scales `(7,8,2,2,0)` and `(17,20,6,5,0)` on that same embedding; and nvs24's strongest overall reported uniform candidate on the saved query.

`extended/offline-rows.py` independently expands each row from the stored dyadic source bounds/values and rational scales, coalesces physical columns and constants, scales the largest coefficient to1, pays a directed graph-box coefficient conversion reserve and rounds the RHS downward. Every used product has both positive and negative expression locks. Every used nonbinary square has a positive expression lock. The final direct physical square coefficients are nonnegative. Thus graph reserve plus physical square recession signs support the corresponding upward-square-epigraph validity contract. This arithmetic export does not qualify production variable retention, aggregation handling or SCIP row construction/cleanup.

Native exported violations, with normalized largest coefficient1, are:

- nvs17 strongest uniform: −3.919024388850836, 11 columns, coefficient ratio55.31.
- nvs19 strongest uniform: −4.0789073849957, 11 columns, coefficient ratio66.27.
- nvs24 exact generic31: −0.013625266901441734, 8 columns, coefficient ratio158.41.
- nvs24 simple `(7,8,2,2,0)`: −0.0045425966482873096, 7 columns, coefficient ratio168.
- nvs24 simple `(17,20,6,5,0)`: −0.012741445373224735, 8 columns, coefficient ratio172.8.
- nvs24 strongest uniform: −0.1507208868407471, 11 columns, coefficient ratio67.17.

The generic31 certificate is mathematically applicable to the epigraph query without the compact cap. Neither its incomplete physical support nor the other rows' failed necessary closure screens invalidates them. These rows have practical coefficient ranges and retained post-export violations; this diagnosis does not attribute their unresolved usefulness to poor conditioning.

## Independent offline LP results

HiGHS1.15.1 reads exact stored binary64 coefficients, uses deterministic single-thread simplex, presolve off, random seed0 and primal/dual feasibility tolerances1e−9. Each individual row is tested in three repetitions: solve the copied baseline LP, add the row and reoptimize from that independent solver's baseline basis, then solve a cold copy with the row present. The copied baseline objectives match native column objectives to at most about3.2e−12. Complete hexadecimal primal vectors and residuals are saved for independent reproduction.

All six individual baseline/warm/cold solves report optimal. Objective changes range from about −3.0e−12 to +9.1e−13: no material bound improvement was observed. Warm reoptimization uses zero or two HiGHS simplex pivots. For nvs24, adding all four selected rows jointly likewise changes the copied objective by at most about2.1e−12. All three repeated individual trials have the same numerical statuses, objectives, pivots and solutions. Maximum absolute original-row residual among the individual numerical copies is about1.73e−9; bound residuals are zero. These are numerical observations, not an exact rational proof of equal optimum.

The original seven-column nvs24 row is violated at the native optimum but permits another copied LP optimum at the same objective. The simple/generic variants and selected all-active uniform rows show the same lack of a measured dual-bound increment at these sampled LPs. The row can move auxiliary coordinates on an optimal face without improving the current objective. This is the relevant concrete consumer limitation in this bounded diagnosis.

Offline pivot counts and tiny elapsed times are mechanism evidence only. They do not measure SCIP cut discovery, exact arithmetic, row management, nonlinear enforcement or total solve cost. In particular, a different cold LP pivot count is not a solver-speed result.

## Original feasible points and reference checks

The current native incumbent in each capture passes `SCIPcheckSolOrig` under SCIP's floating feasibility contract. This is not an exact original-model feasibility proof. Its exact stored source graph extension also satisfies every exported row, with positive margins:

- nvs17 incumbent objective −1100.4 matches local metadata primal/dual reference −1100.4; its selected row graph margin is about0.41099.
- nvs19 incumbent objective −1098.4 matches local metadata primal/dual reference −1098.4; its selected row graph margin is about1.38583.
- nvs24 incumbent objective −1031.6 is weaker than the local metadata reference −1033.2. Its graph margins are about0.30801 for generic31, 0.27381 and0.28819 for the simple rows, and1.07091 for the uniform row.

The LP bounds stay below the respective metadata optima after each row and after the joint nvs24 rows. No reference solution point was available, so no reference-point row evaluation is claimed. Metadata is bound to the actual pinned local `instancedata.csv` hash in the result receipt.

## Decision boundary

There is a safe arithmetic path to a useful-looking row, and actual native strengthened LP violations exist. The missing demonstrated consumer is a consequential objective/search/work benefit after publication. Within this bounded selection, even stronger exact pricing, simpler rational scales, all-active uniform rows and joint publication at nvs24 did not create a material copied-LP bound increment. Implementing a root separator would still incur source discovery, proposal/pricing, exact certification, row insertion/selection and reoptimization costs.

A source/cost deferral may report this unresolved consumer gate while preserving the valid rows and their scope. It must not claim absence, universal redundancy, an invalid method, or that lower-order support/closure alone decides usefulness. These copied LPs omit subsequent propagation, nonlinear enforcement, cut aging, branching and search. A cut that moves the LP solution at unchanged objective could still reduce later work; that possibility remains unmeasured. Other embeddings, later queries, other sources or more rows may also improve bounds. A future port should be reopened on concrete evidence of such a consumer, rather than on a demand to implement the full global PLQ stack before useful native consequences are established.

No further broad scan, solver runs or alternative-policy experiment was performed after the six-row supplement. This advisory and all diagnostic sources/results are frozen for the parent's two fresh whole-investigation reviews.
