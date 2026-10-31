# Independent native grid-counts main-only delta review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the implementation and committed-test authors.
Date: 2026-10-27.
Exact reviewed commit: `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee`.
Delta parent: `fd6257cc8352f7ed0f103590f9a24d74f1de5227`.
Frozen solver baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **APPROVED for the proposed protocol repeat**, with no unresolved finding in this scope/code delta. This receipt does not authorize publication, dispatch, merging or a default change.

The prior whole mathematical/source approvals of `fd6257cc` remain valid and are **not withdrawn**. They are retained in `../review-gpt-6.1-sol.md` and `../review-independent.md`; the former was written by a different required-model reviewer, `/root/sol_grid_review`. I am a fresh reviewer of this policy delta, not the author of that earlier receipt. Run `40526309748` remains used initial evidence for its actual `fd6257cc` source, not a measurement of this revision or a demonstrated wrong answer.

I read the complete two-file delta, unchanged execution/publication context, exact copy API behavior, final regression, qualification driver, scope report and retained measurement note. No production code, committed test or shared report was edited by this reviewer.

## Code and mathematical scope

The production delta is seven added lines: a private target-owned `copied` boolean, initialization to FALSE on inclusion, setting it TRUE after the COPY callback includes the target plugin, and an enabled-path early return if that marker is true or `SCIPgetSubscipDepth(scip)>0`.

The execution switch is still checked first. Copied/depth refusal occurs before the existing source eligibility checks, buffer allocation, recognition, count optimization, point validation or fixing. The result remains `SCIP_DIDNOTRUN`. Default-off execution does not query copy depth or allocate recognizer storage.

The two ownership signals cover distinct supported routes. Plugin/parameter copying followed by independent problem creation can retain depth zero and needs the private marker. Independently included plugins followed by public problem copying do not invoke this plugin's COPY callback but acquire positive public depth. Pinned SCIP copies plugins before parameters; its problem-copy routine sets target depth to source depth plus one. The marker is not a parameter and parameter copying cannot clear it. Every included/copied target owns and frees its own data; nested copying marks each new target. The existing BoolParam initialization still supplies the default enabled value.

The precise allowed context is an instance whose plugin was not installed through COPY and whose public sub-SCIP depth is zero. A manually reconstructed independent problem that uses neither signal is not claimed to be detectable as a clone. The marker persists for that copied plugin instance, including later problem creation there. This is a bounded deployment policy, not a universal external-provenance detector.

Recognition, exact integer arithmetic, the count theorem/construction, original/live source comparison, owner and native metadata checks, complete witness validation and the fixing loop are unchanged. Test fixture helpers now accept an explicit owning SCIP to support multiple models; all old call sites preserve their original owner. The new admission set is a subset of the old one, so it introduces no new mathematical authority. The existing proof remains applicable to every still-admitted main instance. This does not assert that copied work caused any earlier loss or that the revised policy will improve the benchmark.

## Regression and independent checks

The new committed group uses the same five-position/two-group source in three copy routes. Each retains enabled=TRUE, 11 original variables and six original constraints. It directly checks the unchanged recognizer/construction helpers and exact optimum three before solving, so refusal is not explained by an ineligible copied source.

1. Full `SCIPcopyOrig` exercises both COPY ownership and public depth one.
2. `SCIPcopyPlugins` plus parameter copying and fresh problem creation retains depth zero, isolating the private marker.
3. Independently installed plugins plus `SCIPcopyOrigProb`, `SCIPcopyOrigVars` and `SCIPcopyOrigConss` acquire depth one without this plugin's copy callback.

With other presolvers/heuristics disabled and node limit zero, all copies make zero grid fixings, retain 11 active variables and submit no incumbent. The original main control restores ordinary presolving, fixes all 11 variables and finishes optimal at value three with zero nodes. The owner-report negative control against unchanged `fd6257cc` fails the no-fixing/unchanged-variable assertions for all three routes, confirming that the test exercises the intended policy difference. That is not an old mathematics failure. Native memory is released.

I independently reran all **14 Release contracts** and all **14 contracts in the existing Debug-library/UBSan executable**. Both pass, with no ERROR, invalid-stage, sanitizer or crash diagnostic. Logs: `review-sol-release.log` and `review-sol-debug-ubsan.log`. The sanitizer executable uses the revised source against the matching frozen Debug library; it is not described as a fresh full Debug solver rebuild.

I independently reran all six real NL main targets using the exact final option and settings. Clean GitHash `39fdb21f20` is present, each activates, and matching objective/bound values are 147, 495, 1183, 2312, 3990 and 6348 for `graphpart_clique-20` through `-70`. Every target completes at zero nodes and zero LP iterations. The six independent logs are `review-sol-graphpart_clique-*.log`.

The final off-check has two frozen-baseline and two candidate-OFF solves for each of five inputs. I checked the complete recorded status/objective/bound/node/iteration tuples and independently reparsed all **20 raw LP tables**. All nine rows' calls and iterations match within each four-way set, including the root strong-branching subset. Candidate logs bind the clean final marker and show no feature activation. SCIP and dependency threads are one, node caps are fixed and solve-time budgets do not bind. These are correctness/scope/off checks, not local speed measurements.

## Final binding and history

The worktree is clean and `git diff --check` passes. Exact production `src/scip/presol_gridcounts.c` SHA-256 is `da1a13a1ac895ecd0e5445cf5301e0e98c50844d1ca5742e968a095c6fd8c13d`.

Evidence bindings:

- `qualification/local-results.json`: `0168c97166d91753211e85cd53d9eed7866af9f4c35626a7eabab805b790d412`.
- `REPORT.md`: `3bde5773440cdec92c57a2832aeab9ad8a7e3bb34d40bd26ec762e8a9a36ec3d`.
- `first-measurement-retained.json`: `1e5b17ad1ff0b3c741b44617d96712a406be34f0a9640707c9c6d2ffd7abe32a`.

The early missing-settings attempt and incomplete main-control fixture are retained separately, not used as final qualification. Their diagnosis required no additional production change.

The original run, all gains/losses and unresolved whole-solve attribution remain part of the history. The declared six main targets are unchanged. This policy revision needs its own root-authorized repeat and outcome assessment; its review neither discards the first measurement nor predicts the second. No remote, benchmark, merge, ready-ledger or default-setting action was taken by this reviewer.
