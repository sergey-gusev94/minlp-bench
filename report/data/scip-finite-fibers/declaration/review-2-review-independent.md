# Independent native SCIP finite-fibers review

Verdict: **APPROVE** exact commit `7b85e870a714c2a0243f7cb63b8a83368339598a`, branch `feat/finite-fibers`, compared with frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The final worktree was clean. This is a complete code/mathematical/source-authority review, not a component-only review. The reviewer made no production or committed-test edits.

Reviewed all feature implementation, CMake/Makefile/header/default-plugin registration, the complete committed regression suite, mathematical report, target/off-check evidence and the final corrective deltas.

## Mathematical and implementation coverage

- Exact binary64-to-rational capture, polynomial/Laurent expansion, eager child validation, original-box nonzero restrictions for negative powers, coefficient/degree/source/work bounds and cooperative cancellation.
- Private binary encodings and unit integer copies with exact reverse lifting. Unlike the earlier Discopt issue, multiple owners of the same continuous image intersect the previous image box and retain every decoding equality; both decoders reconstruct and check their original children. Raw negative-power box guards prevent cancelled denominator holes from disappearing during projection.
- Exhaustive finite-core coverage, safe termwise interval contraction and branch pruning, unique affine rational triangular lifting, original bounds/row checking, and completeness of infeasibility after all retained assignments are excluded. Unsupported or unresolved fibers decline the entire proof.
- Complete product-image coverage and convex-quadratic predecessor/successor pricing, including signed images, linear/concave objectives, maximization and exact preimages. The one-coordinate quadratic method's endpoint/vertex candidates cover every discrete minimum in its row-free projected scope.
- Free isolated objective-carrier normalization and the chosen finite side have the correct sign in both objective senses. The documented single-objective-carrier recognition is conservative; mixed direct-linear objective normalization remains outside the admitted scope.
- Positive proportional live objective authority, exact mapped source-row correspondence, current bounds and variable ownership, type/integrality preservation, exact witness feasibility on added live rows, and safe fixing of only representable original integer coordinates. Continuous rational fibers remain with SCIP's native constraint handlers.
- The final guards exclude pricing, Benders, sub-SCIPs, exact-solving mode, disabled strong dual reductions, native cliques/implications/VLB/VUBs/domain holes, changed declared or implied integrality, unknown no-constraint feasibility handlers, active counting mode, unsupported/current source changes, and inactive/disabled/deleted/unchecked/unenforced mapped source rows. Fresh current polynomial capture detects generic expression edits, including constant mutation before an infeasibility result.
- The final bit limit uses the correct zero-based `msb` comparison. A charge at every captured row covers empty added linear rows as well as expression arithmetic. A latched stop cannot be bypassed by method fallback, and a final stop check precedes publication.

The central publication argument is valid: the admitted current problem restricts the captured source problem and has a positive proportional objective plus a constant. A proved source optimum that also satisfies every admitted live restriction is therefore a live optimum. If the source is proved infeasible, an admitted restriction is infeasible too. Fixing the original integer coordinates of such an attaining point preserves at least one optimum.

## Findings resolved before approval

The `576e671...` version could accept an original optimum violating native restrictions stored outside the explicit constraint array. The reviewer reproduced this with legal `SCIPaddClique` calls: full binary x,y, free carrier w, sole row `-6x-6y+xy-w<=0`, and hidden clique `x+y<=1`. The old live check accepted x=y=1, although the constrained optimum is -6. The preserved repro is `review-hidden-cube.cpp` / `review-hidden-cube.log`.

The review also identified missing mapped-row state checks, continuous-fiber integrality strengthening, and an off-by-one bit-limit statement. The final source refuses the relevant hidden/native restrictions, checks both declared and implied types, checks live integer witnesses, validates mapped row state, and corrects the bit bound. Public-API regressions are committed. A final resource correction charges each captured row so additional empty rows cannot bypass the work/cancellation budget. All findings are resolved. The final no-constraint-handler delta additionally declines unknown handlers that can enforce hidden feasibility without constraint objects, and explicitly declines active counting mode even when strong dual reductions remain permitted. The known default handlers retain their existing type/bound/Benders/mode guards. Both legal-API registration and counting regressions pass in the then-final 25-case suite.

## Final ownership delta

The final `7b85e87...` delta additionally refuses local domain holes and performs a budgeted scan of the fixed/aggregated variable array. Every such owner must map to a captured original variable; unsupported statuses already refuse during the source-variable mapping. This closes the gap where a later presolver creates and fixes an extra transformed variable that no longer appears in the active array. The committed public-API regression creates that state, confirms the feature callback runs, and observes zero fixings. These conservative checks preserve the publication argument above.

The separate pending-deletion question is not a blocker: `SCIPprobDelVar` explicitly refuses deleting a direct transformed-original counterpart. Newly created transformed variables are rejected by the unmapped active/fixed ownership checks. No speculative source change is needed.

## Independent checks

Executed the final native Criterion suite:

```
LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/tests/presol/unittest-presol-finitefibers --verbose
```

Result: **26 tests passed**, including the committed 100-case constrained min/max enumeration test, the new fixed-extra ownership regression, and all source-authority regressions. Log: `review-independent-tests.log`.

Compiled `review-mathematics.cpp` against the exact final feature source and the independently built Debug SCIP baseline. Its oracle enumerates the original mathematical grid using separate rational formulas. Checks passed for **80 signed Laurent product-image problems**, **40 uniquely lifted rational triangular problems**, and **two multiple-owner integer-copy problems**. It also retested the preserved hidden-clique construction and confirmed refusal. Log: `review-mathematics.log` states `122` cases passed and hidden-clique refused.

The final source was read from `git show 7b85e87...`; `review-source-final.cpp` preserves that inspected version. `git diff --check baseline..7b85e87...` passed. The documented targeted off-check and actual target records were inspected. These checks support correctness and local contracts; they do not establish runtime improvement or replace the protocol decision run.

No unresolved correctness, mathematical, source-authority or resource-contract issue remains in this review. The documented bounded recognition scope, conservative carrier normalization, native floating-point handling after exact integer fixings, and untested feature interactions remain limitations.
