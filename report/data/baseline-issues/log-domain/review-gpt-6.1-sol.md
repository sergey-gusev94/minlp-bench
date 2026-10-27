# Independent code and mathematics review: logarithm domain locks

Reviewer: GPT gpt-6.1-sol, independent of the implementation author and other reviewer. No production source or committed tests edited.

Verdict: APPROVED at `ec33d40bebcce693c4abaccf40acca7020d642ae`, against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No blocking finding remains. This is complete code/math review of this baseline fix, not publication, merge, baseline movement or benchmark authorization. The separate integer-log secant patch is not part of this source.

Read every production/test change, the owning callback, nonlinear lock propagation/caching and removal, activity evaluation and reverse-propagation storage, all affected committed suites and the complete proof/reproduction packet. The only production change evaluates the log child's activity and reports increasing monotonicity only for a strictly positive lower endpoint; otherwise it reports unknown. No constraint, objective, evaluation formula, generic presolver or explicit option contract changes.

## Correctness argument

The logarithm increases on its strict positive domain. Over an argument enclosure whose lower endpoint is positive, ordinary increasing monotonicity is valid. An enclosure crossing zero cannot justify decreasing a positive feasible argument to a nonpositive one. UNKNOWN is the conservative result: existing propagation gives both directions locks rather than losing the domain-protecting down-lock. It may suppress reductions with loose enclosures but cannot authorize a new reduction. Empty or unsupported activity cannot create new feasible solutions. Existing activity precision, domain-distance parameters and feasibility tolerances remain in force; this is not exact-real solver certification.

The callback calls the ordinary activity evaluator before reading the interval. In nonlinear-owned expressions, forward activity and reverse propbounds are distinct: SCIPtightenExprIntervalNonlinear stores reverse bounds in ownerdata->propbounds rather than overwriting expr activity. Consequently the log's own proposed domain bound does not simply masquerade as a positive forward child enclosure. Forward evaluation recomputes/intersects handler enclosures with current tag/invalidation rules. Existing monotonicity caching keeps lock removal paired with the originally stored information. Other bound-dependent expression callbacks use the same evaluation convention.

The proof is about the evaluated owner interval in its existing context. It does not assert that every callback always evaluates the raw global box. In particular consLockNonlinear/addLocks itself does not switch the globalbounds flag; the local-node switch appears in detectNlhdlrs. No incorrect global-box-only claim appears in the written proof. Broader changes to generic activity owners, lock context or other restricted-domain handlers are outside this minimal correction.

The original model minimizes z with z >= log(x + y), integers x,y in [-2,2] and z in [-200,200]. Positive integer x + y is at least one, so z >= 0; x = 1, y = 0, z = 0 attains zero. The baseline trace shows prop_dualfix fixing both integer variables to -2 after observing only up-locks. This eliminates the positive argument domain. A stored trivial value 200 then becomes falsely certified; disabling that heuristic instead produces false infeasibility. This is a real wrong answer in both builds, independent of tolerance.

## Independent validation

- Rebuilt the changed expression implementation and all affected test translation units, incrementally linked with unchanged frozen objects and dependencies in both debug and optimized modes. This is not a clean full-source rebuild.
- Independently reran all **19 committed targeted tests in each build**: 12 expression monotonicity, five nonlinear locks, one original-model solve and one unchanged log estimation. All passed, including memory checks. The new solve regression linked against unfixed objects failed in both builds as expected.
- Replayed all eight original-CIP configurations. Both baselines falsely report optimal 200 under defaults and infeasible without the trivial heuristic. All four corrected configurations report optimum and bound within 1e-8 of zero. Slight negative values are existing native tolerance, explicitly acknowledged in the packet.
- Authored **24 signed affine, half-integer argument models**, with exact original integer-grid minima computed independently. Solved each with debug and release candidates: **48 original-grid objective/bound matches**, all optimal within native tolerance. Cases vary both coefficient signs and constants and retain arguments whose boxes cross zero.
- Authored an extra actual-callback Criterion test covering positive quadratic children, zero-touching quadratic children, exp children, nested log children with positive/crossing inner ranges, and signed affine children whose bounds change from crossing to positive. Both builds passed all **13 monotonicity tests**, including seven extra boundary checks.

Source remained clean at the reviewed immutable commit and diff whitespace checks passed. No performance finding is claimed. Read-only upstream inspection in the author packet establishes only the recorded source snapshot and searches, not an executed upstream-master regression or proof that no duplicate exists.

## Evidence hashes

- `/home/sgusev/worktrees/minlp-scip-fix-log-domain/src/scip/expr_log.c`: `9dfe4d810769d09d4a82f6f81f86c7c76642e243d323088fe944a43159d4e8b8`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/proof-and-tests.md`: `072144db5d8f858d9e94db25627932a6049e3d070b4703199d35ca4a059b15df`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/endpoint-domain.cip`: `f189177cff117a34ed2bc3955666b4451ead219f1df1cbd6628708c18d9356d3`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/review-sol/affine-grid.py`: `020ac70358c5d0c4b97421bfecbe99035bd850f67920ebf3647dead3d01d312a`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/review-sol/affine-results.json`: `57e7bd7c78e45379d507a7b829c8ef844accf0f4560654377aba424624f7bd8b`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/review-sol/nested-check.py`: `86b3af97ad8a54f7679b2e47c648336c8c4b00ce2bb7126371c45e18b3080404`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/review-sol/debug-nested.log`: `40ff7282d2738b01693920d9f4d165c8fb8a48245c6febde0ad60efca4dbe435`.
- `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/review-sol/release-nested.log`: `ff779a2b614b95abf96e185cc33944ee3f28bdba028a0a86a816edebe26df739`.
