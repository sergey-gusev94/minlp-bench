# Main-instance scope for native grid counts

Final local candidate: `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee`, branch `feat/grid-counts`.
Scope-delta parent: `fd6257cc8352f7ed0f103590f9a24d74f1de5227`.
Frozen solver baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Worktree: `/home/sgusev/worktrees/minlp-scip-grid-counts`, clean.
Exact candidate options remain `presolving/gridcounts/enabled=TRUE`; the switch remains off by default.

This is a deployment-policy restriction. It is not a wrong-answer correction and does not establish that copied feature work caused any measured loss. The earlier full decision run `40526309748` remains valid **used initial evidence** for its own `fd6257` candidate, with every recorded loss, gain and limitation retained. The revised exact commit requires a separate root-authorized protocol decision run. No remote publication, workflow dispatch, ready-ledger update, merge, default flip or server action was performed by this author.

## Change and mathematical scope

The seven-line production delta adds a private `copied` Boolean to the existing target-owned presolver data. Inclusion initializes it to `FALSE`. The presolver-copy callback includes the plugin in the target and marks that fresh target's data `TRUE`. The execution callback still checks the feature's enabled parameter first and returns immediately when off. When on, it returns `SCIP_DIDNOTRUN` if either its private copied marker is `TRUE` or `SCIPgetSubscipDepth(scip)>0`, before the existing eligibility checks, source recognition, buffer allocation, count optimization, primal checking or fixing.

The two guards serve distinct native copy routes. Copying plugins/parameters and then independently creating a fresh problem can retain depth 0, so it needs the private marker. Independently loading plugins and then copying problem/variable/constraint data may not invoke the plugin-copy callback, but native problem copying sets positive sub-SCIP depth. Parameter copying does not clear the private marker: it is not a parameter or a parameter callback destination. Nested plugin copies each initialize and mark their own target-owned data; no marker storage is shared with the parent. The existing free callback continues to release target-owned data.

The policy identifies copies through SCIP's public problem-copy depth and the plugin-copy callback. It does not infer arbitrary external provenance. A manually reconstructed depth-zero problem with independently loaded plugins remains eligible under the normal mathematical source guards. The marker persists for that copied SCIP instance's plugin lifetime, including later fresh problem creation in the same copied instance.

The exact count kernel, original/live recognition, integer arithmetic, source ownership, hidden-store checks, witness validation and fixing loop are unchanged. The existing proof applies on every still-admitted main instance. In set terms, the new admission set is a subset of the previous admission set; rejecting additional SCIP instances adds no new mathematical authority. No derivation or performance claim is added. Kernel mathematics and its prior two independent reviews remain in the parent report and receipts.

## Committed regression

`copied_eligible_models_are_refused_with_switch_enabled` exercises all three routes with the same otherwise admitted five-position/two-group grid model. It checks that enabled remains `TRUE`, that each copied source has 11 variables and 6 constraints, and directly calls the unchanged recognition and construction helpers to confirm source eligibility and certified optimum 3 before the copied solver runs. Thus the copies are not made ineligible by parameter disabling, unsupported source shape or fixed domains.

The routes are:

1. Ordinary `SCIPcopyOrig`, which carries a positive depth and copied plugin data.
2. Plugin copying followed by parameter copying and fresh problem creation at depth 0, which isolates the private copied marker.
3. Independently installed default plugins followed by original-problem/variable/constraint copying at depth 1, which isolates the public depth guard.

Other presolvers and heuristics are disabled and the copies use node limit 0. Every copy withholds all grid fixings, retains 11 active variables and publishes no solution. The original main control then restores ordinary presolving and node limit 1: grid fixes all 11 variables, returns optimum 3, and the main solve finishes at 0 nodes. The existing fixture builder and pure certificate helper now accept an explicit owning SCIP argument so the new regression can create and inspect multiple independently owned models; their mathematics is unchanged.

A separate negative control compiles the new regression against the unchanged `fd6257` production source with the matching baseline Debug library. The test fails its no-fixing and unchanged-variable assertions for **all three** copy routes. This is the expected policy difference, not a failure of the old mathematics. Its source and output are in `previous-fd625/`, particularly `copy-control.log`. No checked-out feature source was altered for this control.

## Final local verification

The final candidate binary and matching library were rebuilt after the commit. The CLI reports GitHash `39fdb21f20`, and the qualification script explicitly rejects another Git hash or a missing settings file. Build directory: `/home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts`. Dependencies remain the harness versions SoPlex 8.1.0, PaPILO 3.0.2 and Ipopt 3.14.20.

Commands and outcomes:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts --target scip unittest-presol-gridcounts -j 4`: passed. Final commit-binding build output is `build-final.log`.
- `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts -R '^unittest-presol-gridcounts$' --output-on-failure`: passed the selected executable, all 14 contracts. Raw result: `ctest.log`.
- `bash /home/sgusev/work/minlp-campaign/scip-grid-counts/verify-debug.sh`: passed all 14 contracts with the final source compiled against the matching frozen-baseline Debug library, Debug API stage checks and UndefinedBehaviorSanitizer. Raw result: `debug-tests.log`.
- `python3 /home/sgusev/work/minlp-campaign/scip-grid-counts/main-only/qualify.py`: passed six actual NL activations and twenty default-off comparison solves. Final settings, raw solver statistics and `local-results.json` are in `qualification/`; the combined log is `qualification.log`.

The six actual main targets are `graphpart_clique-20`, `-30`, `-40`, `-50`, `-60`, `-70`. Every one activates under the exact planned candidate option, finishes optimal with objective equal to bound 147, 495, 1183, 2312, 3990, 6348 respectively, and reports 0 solving nodes and 0 LP iterations. Target settings also specify `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100`, `limits/time=1000` (nonbinding).

The off-check repeats each of `nvs01`, `nvs02`, `nvs03`, `nvs04`, and `graphpart_clique-20` twice with the frozen baseline binary and twice with the final default-off feature binary. It uses `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and nonbinding `limits/time=1000`. Status, objective, bound, node count, all eight principal LP iteration categories and all nine LP-table rows' calls/iterations match across each instance's four solves, including the root strong-branching subset. The parser stops at the next statistics section and does not mix NLP fields into the LP table.

All local solver and test subprocesses use `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`. No timing comparison, project-wide test or CI inspection is part of this verification.

Two early local qualification/fixture attempts are retained separately and do not supply final results. The first test fixture disabled every other presolver and used node limit 0 even for the main control; grid activated and fixed 11 variables, but the ordinary solver could not yet finish a primal proof with the remaining work disabled. The main control now restores ordinary presolving and uses node limit 1. A first CLI qualification attempt omitted its relocated on.set file, so SCIP used defaults and correctly failed the activation assertion. That attempt is labeled `qualification-failed-settings/` and `qualification-failed-settings.log`. The final script writes exact settings and rejects missing-file warnings. Neither finding required changing the seven-line production policy.

## Reviews and next protocol step

Two independent delta reviews, one by GPT gpt-6.1-sol, must bind exact final `39fdb21` before root publication or the next server run. They supplement the existing full kernel/proof reviews of `fd6257`, which remain valid for the unchanged admitted mathematics. The local manifest records final receipt status.

The structurally declared main affected subset remains the six complete ordered-grid clique instances above. Copied sub-SCIPs are now outside the enabled deployment policy. The initial `fd6257` run `40526309748` remains used evidence for its different policy, not an incorrect or erased measurement. The report must preserve its two borderline crude-oil losses, borderline packing gain, clear cohort gains and unresolved whole-run attribution. A root-authorized repeat at `39fdb21` is required to assess the revised policy, without preclaiming that it improves those observations. The user has prohibited merging PRs.
