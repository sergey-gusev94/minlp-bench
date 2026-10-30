# Next campaign protocol preflight

Read-only audit, 2026-10-29 local / 2026-10-30 UTC. No repository edits, checkouts, solver executions, tests, workflow dispatches, baseline/tag changes, PR changes or subagents. Only this `/tmp` memo is written. Sources inspected: complete current `PROTOCOL.md`, report guide, topic template, report checker/calculator/generator, readiness/declaration and publication examples, local build/source receipts and GitHub queued/in-progress workflow lists.

## Immediate operational conclusions

1. The latest user explicitly authorizes implementations, solver PRs, multiple independent mathematical/code/data reviews, qualified experiments, revisions and report publication. They prohibit merging. This is sufficient standing authorization to start qualified feature experiments; do not ask again for each ordinary dispatch. Every source/qualification/review gate still applies. Branch switches stay OFF even when advice is ON.
2. The workflow queue was empty at inspection: `gh run list -R sergey-gusev94/minlp-bench --status queued` and `--status in_progress` both returned `[]`. Keep all *qualified* independent work queued, not a small buffer, but never queue unqualified placeholders just to keep the machine busy. No FIFO guarantee should be assumed.
3. Old selected work is complete. Existing controls, old-baseline reruns or frozen PRs are not new tasks. New families are an authorized new tranche, not a reopening of source-complete prior experiments.
4. Existing report worktree is dirty: **476 pre-existing files**, none staged. Their hashes still exactly match `/tmp/minlp-before-task.json`. Preserve them; use explicit stage paths, not `git add .`, reset or clean. Solver authors should not edit shared report registries concurrently.
5. **Do not run old `/home/sgusev/work/minlp-campaign/audit_ready.py` unchanged.** It is mutating, has a finite legacy lane map, writes pending approvals/readiness matrices and emits historical SCIP a767 as baseline. The old publication script is also heavily bound to exact old epoch indexes/receipts; it is a structural example, not a generic dispatcher.

## Frozen source and publication identities

Verified with `git rev-parse 'baseline^{}'`:

- Discopt: `8740242d1688072bd9b444cc106a5b2370ccad86`. New `feat/<name>` from this source; PR base `main` (currently same source).
- SCIP: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` (AB5). New `feat/<name>` from this source; PR base `baseline/corrected-20261028`, **not historical `main` a767**.
- Read-only remote check: `git -C /home/sgusev/repo/scip-dev ls-remote origin refs/heads/baseline/corrected-20261028 refs/tags/baseline refs/tags/baseline^{}` returned holding head AB5, annotated tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`, peeled source AB5. Annotated tag object and source commit are distinct.

Check remote base/feature head again before publication and dispatch. Do not move `official`, `baseline`, main or old feature branches. If a reachable new baseline defect is found, hold affected solver work and follow the exact repaired-source review/comparison/self/freeze sequence; old noise or a narrow feature guard does not exempt shared-core defects. Other solver's qualified lanes can run meanwhile.

## Per-feature release gate

One feature = one PR in one solver. A topic can own two solver implementations but each has independent qualification and decision.

1. Re-derive the supported mathematics and numerical contract from current accepted notes; historical prototypes are references only. Write production code from scratch. Verify source expression/domain/row ownership before relying on simplification. State whether output is an unconditional bound, cutoff-local result, local row, feasible point, attained optimum or optimum-preserving reduction.
2. Pick a useful actual source/owning route before building a large dormant plugin. Demonstrate a plausible search/LP-work saving. A stronger diagnostic bound, isolated faster kernel, fewer LP calls or incumbent-only repair does not alone meet the solver-speed goal. Unsupported cases and exhausted work fail closed with no published consequence.
3. New behavior is gated by a default-OFF SCIP parameter or `DISCOPT_*` environment variable. OFF does no work beyond switch reading. Match the exact switch string planned for the benchmark; a Python tuning field alone is insufficient for the harness.
4. Commit meaningful tests for behavior, risky numerical/source boundaries and realistic regressions. Run the applicable existing checks and a few exact-option target activations. Keep source-bound command/output receipts; local tests make no timing claim. Avoid global test reruns merely to duplicate CI or satisfy coverage.
5. Build baseline and candidate and run deterministic OFF checks, with repeated baseline and candidate observations. Status, objective, bound and node count must agree; SCIP LP iterations must also agree. For SCIP: `lp/threads=1`, `parallel/maxnthreads=1`, node limit, nonbinding time limit. For Discopt: `deterministic=True` or `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, node limit and no binding internal/global time budget. A self-nonreproducing case cannot qualify an OFF check.
6. **Two independent reviewers before server dispatch, including GPT gpt-6.1-sol.** Review whole changed production/test sources, original-source admission, arithmetic/publication, theorem proof, output contracts, refusal/OFF path and costs. A math-only or component review is insufficient. Bind reviews to exact candidate SHA/file hashes. Authors cannot replace the two independent reviews with their own assessment. Revisions renew reviews and relevant local checks; source changes affecting evidence require a new decision run.
7. Before outcomes are known, declare affected instances by source structure, retain every official name and census procedure. Do not select only wins or copy an activation list as the prospective cohort. A useful declaration/readiness packet contains exact solver/feature/base/head, branch/base ref, switch/default, command receipts, source/theory hashes, two current whole-review receipts, affected list/hash, complete draft PR description and explicit ready status. Historical `ready` booleans in copied manifests are not live authority.
8. Publish exact branch and PR description; verify remote source/base/body and preserve the release packet. Root can then dispatch the standard comparison. T3 requires PR linking immediately after every creation/takeover/push; solver children never merge or watch PRs.

## Standard server dispatch and preservation

For each qualified independent lane:

```
gh workflow run bench.yml -R sergey-gusev94/minlp-bench --ref main \
  -f solver=<discopt|scip> -f candidate=feat/<name> -f base=baseline \
  -f set=full -f time_limit=60 -f cand_opts='<exact on switch>'
```

Leave workers/CPU/options/fresh-base at protocol defaults: 24 workers, blank CPUs for automatic placement, no `base_opts`, no `fresh_base`. The workflow's own default set is **smoke**, so `set=full` must be explicit. `--ref main` follows the existing benchmark harness publication; a report-branch-only metadata/checker change is not a new execution recipe. Record the actual harness commit, inputs and full resolved solver heads returned by the run rather than assuming them. Candidate branches should be frozen while queued; a later push must not silently replace an already-qualified candidate before its checkout. Cancel stale queued runs if source revisions replace them and queue new qualified work.

The server workflow itself does **not** enforce source reviews/readiness. The coordinator must do that. It uses one self-hosted runner and uploads `run.json`, `results.jsonl`, `summary.json`, `instances.csv`, `report.md`; artifact capture is `always()` after run-directory setup.

Download immediately after completion with `gh run download <id> -R sergey-gusev94/minlp-bench`; copy the four canonical report files to a new immutable `<feature>/<run-id>/` path. Preserve full JSONL for independent DATA checks even if not embedded in the main PDF. Preserve source/profile/cache roles and raw/CSV identities. A failed upload after successful computation is administrative recovery, not grounds to rerun all solves or rewrite original metadata. No direct server access is assumed by protocol. Artifacts do not include solver logs; server activation claims need actually obtained output/list evidence with its origin. Do not infer activation merely from static admission or solved results.

## Analysis and decision gates

Use `report/tools/analyze_run.py`, not hand-built means. Inputs must match solver, frozen source, names, time, host, memory, shift and baseline options. The default run is 1609 full instances at 60 s; unfinished classes are charged 60 s and SGM shift is 1 s. `solved` and `unverified` both count as finished. Keep unverified label and point-feasibility limitations.

- SCIP self-reference: `report/data/scip-baseline-corrected-ab5d7f0d/40779254550`, same AB5/24-auto profile. Never bridge to a767 with the historical flag.
- Discopt self-reference: `report/data/discopt-baseline/40441271447`; its pinned/48 profile is historical noise. The protocol already authorizes use with `--historical-noise-reference` for the approved 24-auto/semantically-reviewed recipe difference. It is contextual, not current-profile variability. Retain actual 24-auto BASE identity independently.
- Only `--summarize-affected` when meaningful; a singleton needs its individual row. Full side effects remain mandatory even with a tiny target cohort.
- Independently review DATA before a published/accepted decision: exact input hashes/SHAs/options, metadata/cache, unique rows, raw/CSV status/bounds/objective identity, numerical summaries and adverse observations. Use new review assignments for reruns/revisions.
- Investigate every wrong result in either arm. A new solver-attributed wrong answer blocks acceptance until fixed and rerun. Known reference/tolerance flags retain their actual attribution.
- Retain clear/borderline gains/losses (finished after 55 s is borderline); every completion loss and slowdown strictly >2x and >5 s needs explanation. Unexplained loss blocks ON. Retain paired-limit incumbent/bound changes, uncapped costs and process risks.
- Numerical ON default: correctness/loss gates and either positive net finishes plus full SGM <=1.01, or nonnegative net with full/affected SGM <=0.98 while full <=1.01. State accepted judgment separately, including explicit override and reasoning. OFF/negative results remain documented when they genuinely test a plausible speed method. Do not force gains with speculative policy variants.
- No merge/default flip and no integrated-configuration experiment. ON is advice only.

## Report extension: current checker cannot accept new topics unchanged

`report/tools/check_topic_report.py` is a sealed historical-campaign checker. It currently asserts exact map/source identity, 24 master topics/44 implementations (main 20/40), 61 master performance records, 72 ledger rows, exact 69-row historical prefix plus three engineering scope events, exact allowed aliases addition, 65 frozen source hashes, fixed archive bodies/PDF and 13/27 advice. It also requires each mapped feature to have a current decision. Simply adding topics/rows or bumping `DOCUMENT_COUNTS` fails other checks or weakens old guarantees.

Recommended smallest coherent extension, to be reviewed independently:

1. Preserve the current completed campaign identities at immutable Git commit `8e5d98d82bf4d466caff7554a9fce2cf8d4eb734` and bind a new tranche manifest to the latest user instruction (standing authorization to implement/review/measure/report, no merge). Do not mutate old authorization/scope JSON or hashes.
2. Treat existing map topics, source records, 61 decision records and 72 ledger rows as immutable prefixes, with old ownership/hashes/archives still checked. Add explicit new feature/topic descriptors under a separate extension manifest; append admitted current records only after qualified measurement/decision, or define a separate explicit pending registry that does not pretend to be a recommendation.
3. Refactor the checker into historical invariant validation plus extension validation. Keep exact legacy comparisons against their frozen snapshot; calculate current totals from legacy+explicit additions. Require new IDs unique, supported default-OFF/PR/base/SHA roles, complete wrapper/theory/implementation/results/discussion/provenance inputs, file hashes, current per-solver decision receipts, and matching appended ledger/matrix records. Preserve include-graph, label, source-content, archive-exclusion and no-merge invariants. Do not globally discard `not-merged` decisions or relax old prefix equality.
4. Add distinct regression tests: valid authorized new topic, unauthorized old-row/source mutation rejected, duplicate/missing include/label/source rejected, missing or stale current receipt rejected, pending methods excluded from measured counts, archive membership unchanged. No need for a new framework or revalidation of unchanged mathematics.
5. `decision_impact_table.py` already selects explicit `document` IDs and latest record per feature; it rejects measured IDs absent from map. It needs updated maps/records, not arbitrary hardcoded count rewrites. It currently tolerates mapped-but-unmeasured IDs, unlike the checker; avoid allowing that inconsistency to turn pending rows into measured advice.
6. For each new topic, use the existing six-component structure: topic wrapper, shared or explicitly variant theory, separate solver implementation and result leaves, joint discussion, supporting provenance. Update `main.tex`, map/source registry, measurement-provenance include and overview/outcomes only from accepted current data. Append decisions, never rewrite old events or replace raw runs. Rebuild/commit `main.pdf` with sources; PDF readback and representative page inspection complement graph checks.
7. Update current narrative counts/status and roadmap disposition only for completed measured additions. Keep the 45-family roadmap a planning inventory, not a source of decision counts. Preserve earlier source outcomes even when a later revision improves them.

## Reusable local facilities (verify source identities before use)

- All 1609 local `.nl` files exist at `/home/sgusev/minlp-bench-data/minlplib/nl/`; a second 1609-file tree is `/home/sgusev/data/minlplib/nlraw/minlplib/nl/`. Use the pinned `data/minlplib.sha256`/set lists and actual reader route. Do not infer semantic identity from a matching filename alone.
- Matching Discopt baseline Python: `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python`; isolated existing test environment: `/home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python`. Existing Python-only lane manifest permits candidate Python via `PYTHONPATH` plus a verified matching unchanged Rust extension in an ignored candidate path; this is unsuitable when Rust changes.
- SCIP AB5 source/build snapshot: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/`, with `debug/bin/scip`, `release/bin/scip` and `snapshot-receipt.json`. Snapshot receipt binds release binary SHA256 `b5cef6077b523e2267f1e41590571dba1ae358b08e6ea572699bfaf6fbbdb006`, debug `c9b7fe63ea42bc14d17d9c3be5164b4dc2c43d98f11aef980ac868ebdfd16e2a` (read, not freshly rehashed here). Use the snapshot receipt/build configuration rather than older a767 binaries in build-scip.
- AB5 core release/source provenance: `.../regression-407420/final-ab5d7f0d-core-handoff.json`; qualified build receipt under `.../regression-407420/build/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf-final-v2/`.
- Canonical harness builds: `solvers/build_discopt.sh` uses Python/Rust toolchain and conda C++/libclang/sysroot plus static libstdc++; `solvers/build_scip.sh` uses SoPlex+PaPILO+Ipopt Release. Local source/build reuse must keep source/binary/config receipts truthful. Do not edit harness recipe just to simplify a feature build: substantive recipe/parser/execution changes require a fresh self/freeze between features.
- Existing detailed handoff example: `report/data/discopt-reflection-rescue/declaration/manifest.json` and `ready.json`. They illustrate complete source/testing/admission/review fields but have historical `ready:false`/publication-reserved content; new authorization and current exact head must be recorded separately, not inherited by copying a boolean.

## Concrete parallel handoff

Give authors isolated solver worktrees from the proper frozen source, one lane each, and disjoint packet paths. Keep a single coordinator responsible for report maps/ledger/PDF, remote publication/dispatch receipts and accepted DATA decisions. Authors produce code, math, tests, activation/OFF evidence, structural cohort and exact-head readiness packet. Separate reviewers assess math+whole implementation and improvements; another pair reviews resulting DATA/report derivations. Dispatch a lane immediately once all pre-run gates clear, while other authors continue. End a lane when its best supported scoped method is qualified and its result/decision is complete, or explicitly reject it on source/cost grounds; do not spend unlimited effort seeking a win.
