# Independent whole-feature mathematical and code review

**Outcome: APPROVED.** This review binds clean commit `304aa95078c74478b04279c2d29e9e536c7f2ee8` on `feat/finite-fibers`, relative to frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. It covers the complete feature, not only the numerical-check delta. The reviewer is `/root/fiber_validation/review_independent`; a disjoint independent mathematical audit was delegated to its `math` child. No production, committed-test, shared-report or remote state was changed by these reviewers.

## Mathematical review

Exact binary64-to-rational polynomial/Laurent capture, eager child-domain validation, conservative negative-power boxes, isolated decoder images and their reverse lifts, objective-carrier elimination, finite-domain interval pruning, full finite enumeration and unique affine continuous lifting were checked against the implementation. Interval row exclusion is an enclosure argument and cannot delete a feasible assignment. Unresolved continuous coordinates refuse the complete attempt, so they cannot turn partial enumeration into an infeasibility proof.

The accelerated monomial-image and conditional-quadratic paths admit only a complete Cartesian integer image with no source rows beyond the isolated decoders and objective carrier. The quadratic image minimum lies at an endpoint when concave, or at a predecessor/successor of the exact vertex when convex; a negative right image does not change the positive leading coefficient after squaring, and a zero image makes the objective constant. The conditional integer quadratic uses the clipped floor/ceiling of the vertex, with endpoints for nonpositive curvature. A failed final lift refuses or falls back; it cannot certify an optimum over a filtered set.

The current-source guard establishes retention of every captured source row, domain containment and positive proportionality of the current objective. A complete exact source optimum that remains feasible in the current model is therefore a current optimum. Fixing only its original integer coordinates preserves an optimum. The exact rational continuous lift remains the mathematical witness. The newly rounded full point is an additional numerical feasibility filter; it is not a replacement proof and its continuous coordinates are not fixed.

No mathematical blocker was found. The detailed mathematical receipt is `review-math-independent.md`.

## Native code and publication review

The complete baseline diff, source, committed tests and source/ownership report were read. Default registration, Makefile/CMake integration and the switch were checked. With the flag false, execution returns before feature capture, arithmetic, numerical checks or fixing. The existing explicit Boost 1.68 requirement remains a documented build limitation; this review does not claim a no-Boost build.

The source/live mapping checks, variable statuses/types, current objective scale, current bounds, fixed-owner inventory, row presence/sides/polynomial identity, constraint flags, clique/implication/variable-bound/hole restrictions, and ordinary rowless-handler/counting/mode restrictions were inspected. The proof applies to the supported static source model and ordinary stock-handler semantics; it does not confer authority on arbitrary problem-changing foreign callbacks.

The new full-point conversion rejects nonfinite or SCIP-infinite values and preserves exact representability for every integer coordinate. `checkNumericalWitness` creates a transformed full solution, checks it against the original model and then the current model with bounds, integrality and LP-row checking, and releases the solution on each native return-code path. Failure or an error produces no feature fixing. After these native checks, the code repeats live-source authority validation and checks cancellation and strong-dual permission before fixing. No incumbent or objective bound is published by this feature.

The one-million-operation and 4,096-expression-node allowances remain cumulative, including the second live capture. Stop checks are cooperative and latched across method fallbacks. The review does not claim a hard wall-clock bound for native feasibility calls.

## Distinct verification

- Read the final author canonical log: all 28 committed cases pass, including the new finite and numerically invalid original-expression controls. This reviewer does not claim to have rerun the entire suite.
- Independently ran a native helper lifecycle probe at the legal presolving stage. Setting a nonmatching value on an already fixed variable returns `SCIP_INVALIDDATA` after solution creation; the helper returns the error with feasibility false and balances one real creation with one real successful free. The finite control succeeds and brings the totals to two creations/two frees. `independent-review/cleanup-receipt.json` binds the source, executable, commands and log. Its standalone source includes the exact final producer; this is not another complete solver rebuild. The release BMS memory counter is not treated as proof of leak freedom.
- The mathematical reviewer independently ran eight public-API accelerated-image cases covering signs, zero images, Laurent powers, ties, dyadic coefficients and maximization. Each activates with two feature fixings and matches its exact Fraction oracle; the panel enumerates 191 original assignments in total. The final library marker, source/library hashes and dynamic binding are retained in `math-sign-panel-receipt.json`.
- The existing 100 randomized constrained min/max cases compare full SCIP outcomes with 49-point exhaustive integer search per trial. They do not individually assert that the optional kernel certifies every trial; positive named and additional sign-panel cases separately assert activation.

An initial lifecycle fixture attempted solution creation after presolving and hit an unsupported API stage. It was corrected to run inside a legal presolver callback; the failed fixture log remains `independent-review/initial-stage-failure.log`. This was a test-fixture error, not a producer finding.

The old `7b85e870` example demonstrates a gap between canonical exact feasibility and SCIP's original numerical point check. Its full optimum remains correct in the retained fixture; no wrong optimum or status is inferred. Final author target and disabled-feature qualifications are separately owned by the author. This approval is for code and mathematics, not a server timing claim, performance recommendation, publication authorization or merge.

## Exact bindings

```json
{
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/CMakeLists.txt": "c81f4a362befce8a53d01969c1d1a77265af72f5b72fd2f44d34f87eb352c902",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/Makefile": "21c2993f971d60cc92d92479f9a4ce3ff1b081b78137bc4438aec1e55e37177c",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/src/CMakeLists.txt": "8cdff5a922ff9838c88ed7838d1fad6cc789f8754ade858e4a34a609b5e841ee",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/src/scip/presol_finitefibers.cpp": "600b5d39cea1d356a57be9fdf3f22d0e08f59fedaa178c5d9926197a3451785f",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/src/scip/presol_finitefibers.h": "ee4781f9d5aee4e1ae8a1774d5589bd445d4440a9584d94f1d71a05ee27bad44",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/src/scip/scipdefplugins.c": "17caa3cc0ae470e34f87579ef9ef3e575cdc6ae35c230061d74e27f9b6a858d4",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/src/scip/scipdefplugins.h": "72dc2a20c40d36d75cbdd552a69166b40bf1f8b499ccb6d5bcc1451600ca82e0",
  "/home/sgusev/worktrees/minlp-scip-finite-fibers/tests/src/presol/finitefibers.c": "3137919508ed661bb8c963bcd95bba90161adbdcc796c3a1f9dce09a9407ad81",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/review-math-independent.md": "88faece6019868e589d46f2093f72fe5e56c54d37beb41c2f1275d679d4d455a",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/math-sign-panel-receipt.json": "9d77d01d29383fab4870c9b1411ee0a86a4214e56b1b7f7b9890e77b60c02002",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/independent-review/cleanup-receipt.json": "fa4dc3e1c8171b1dafd4e9459e541cceea247b9ebb64cea25457effebbaafcb7",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/corrected-final-canonical-tests.log": "3b13f15f3254cd0e9c76ffc368ae28b107f6e70d08f409fa5fc647b8d8006337"
}
```

## Final qualification and chapter spotcheck

After code approval, the reviewer independently checked all 31 retained raw local logs against their recorded SHA-256 values and final candidate marker. All 20 disabled observations are identical within and between builds in status, objective, bound, nodes and the complete nine LP call/iteration rows. All eleven target solves are optimal; ten show the feature activation message and `nvs12` remains a safe refusal. This is a retained-data check, not another solve. The result is bound in `independent-review/qualification-audit.json`.

The final standalone `chapter-draft.tex` and `theory-finite-images.tex` were read against the reviewed source, original example, author qualification, UBSan-scope receipt and mathematical proof. The report accurately separates an exact rational witness, a rounded numerical feasibility screen, native scalar tolerances and the absence of a demonstrated wrong optimum/status. It records the 192-instance prospective superset, local-only evidence, unmeasured predecessor, pending decision run and unmerged/default-off state. The new regression cases are explicitly included in the 28-test total. No serious mathematical or factual omission was found. Code/math approval does not authorize a server run or publication.

Final report and evidence bindings:

```json
{
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/chapter-draft.tex": "9fddddf1957befaca352cc46079c293df1cc0bf43f22a74b7b1cfe95f9068402",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/theory-finite-images.tex": "7b479e857ded8b95b14b8e36cefd78a94a1b960d2aa7396c49b43ce0be6f77e3",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/qualification.json": "5ae68bd1691978841233d6002baaf85b8d73da723ea8df571d74b0248b4ba0f3",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/offcheck.json": "c71f5989ec1e5e6ddacbce130badf7a60c931299577b4065d2f14b23e7ffa19d",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/targets.json": "80f37391e5daa414cee447f081dc827652d6c765f5858c818d1ae305303ea010",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/ubsan-receipt.json": "82f9e2a5c4b84a9fdbf314aba353a7da619df1dda96a107bc88c598c048083d4",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/independent-review/qualification-audit.json": "6d1ab07422cfcbdc3b603a538b2ef7a656f7e47070333f514681df2a9e7a6a65",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/review-math-independent.md": "88faece6019868e589d46f2093f72fe5e56c54d37beb41c2f1275d679d4d455a",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/math-sign-panel-receipt.json": "9d77d01d29383fab4870c9b1411ee0a86a4214e56b1b7f7b9890e77b60c02002",
  "/home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/independent-review/cleanup-receipt.json": "fa4dc3e1c8171b1dafd4e9459e541cceea247b9ebb64cea25457effebbaafcb7"
}
```
