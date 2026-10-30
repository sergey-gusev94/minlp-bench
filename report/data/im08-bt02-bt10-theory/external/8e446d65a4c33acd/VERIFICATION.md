# Targeted exact verification and paid history

2026-10-27. Every CCFP0–CCFP5 unit and all helper, cost and example claims remain **0/2 full independent reviews**. These are author checks, not review votes. No numerical solver, endpoint acquisition, network, install, integration, project-wide verification or CI check was run.

## Commands and actual work

The working directory was `/home/sgusev/repo/minlp-notes`. The direction path below is abbreviated D:

```
research-20261026-bound-tightening/directions/coupled-component-floor-projection
```

1. `python3 -S -B D/scan.py --output-dir D > D/scan.log`: one committed symbolic partition and deterministic cost recipe, producing scan.json. It passed with 21 components, no source-fit obstruction and all 21 section floors above G. This first scan checked the constructor/raw/parser hard pins. The larger source inventory was captured afterward; it is not described as a pre-scan 108-file audit.
2. `python3 -S -B D/check_exact.py --output-dir D > D/verification.log`: PASS. It replayed the same rule once, checked full cost identities and four full points, and emitted fixture.json/verification.json. The source inventory then contained 86 files and was checked before/after. This first checker preceded the later explicit graph-coefficient, raw-objective-constant and shared-cap-unit assertions; the pinned constructor already enforced the graph structure.
3. One narrow model inspection printed the first raw product definition and decoder keys. It constructed the model once, with no solve or partition search, to bind the explicit raw graph-coefficient assertions added to the checker.
4. `python3 -S -B D/check_exact.py > D/default-check.log`: PASS after those assertions. Read-only helper mode; one repeated same-rule structural scan, two model constructions, four full point replays. All 86 source pins passed before/after.
5. The final default-mode packaging check, recorded in default-readonly.json and final-check.log, runs `python3 -S -B D/check_exact.py` with no output option, captures stdout in memory, and compares every existing file under D before/after. It includes the final conservative cost wording and explicit accepted CTR3 threshold binding. The 108 final source pins pass before/after. The wrapper writes its evidence only after comparing the directory. This repeats the same fixture, not a new state or search.

The initial scan plus the three checker executions total **four executions of the same deterministic partition/cap recipe**. The three checker executions perform **12 full point replays**, all using the same four distinct points at one nominal state/floor. Including the one narrow model inspection, there are **eight full model constructions**: one initial scan, six inside checkers, one inspection. No failed numerical call or optimization attempt is hidden. Each checker independently pays inherited XML parsing/recognition, source hashing, model construction, repeated cap recognition, exact arithmetic and serialization. The scan was refactored to be read-only by default before checker use; it now writes only under an explicit --output-dir.

Source inventory revisions were source-scope bookkeeping: live LI/DS comparison pointers were replaced by immutable frozen copies; DS's compared difference was only a later prose clarification of dense allocation costs. Then the 22 immutable CTR files were added to bind accepted G validity, giving 108 final pins. No model, point, chosen component, cap recipe, or arithmetic fixture changed.

## What the final checker covers

- All 1,537 fields, 1,957 raw rows, 1,153 graph roles, 17 q simplexes, 115 complete columns and 174 RLT rows, including the restored target. It exhaustively compares all 4,612 nominal actual plane templates.
- The full symbolic partition without q-value substitution, every raw affine row role and every support owner. The actual cross-component raw rows are all upper unit caps. The 714 homogeneous rows and complete row-ID assignment are stored.
- All 21 selected raw caps with complete coefficient/column collapse. All 21 section-cost identities are checked in 1,537 variable coefficients and a constant each (32,277 variable coefficient checks, 21 constants), with all inequality multipliers nonnegative. The 1,363 primitive/W nonnegative bound terms are accounted for. Equality column prices may be signed.
- All 122 inherited nonzero lower-certificate row prices, row signs, 1,537 residuals, RHS sum and complete finite-box correction. No stationarity or numeric solver status is assumed. The exact lower value matches frozen RCE.
- Existing root V and accepted original J, four complete 5,705-row/1,537-box replays and 1,153 graph checks per point. Only the incumbent is graph feasible. Exact tau and retained q/component fields, G attainment, current cutoff feasibility of root/incumbent/retarget, and the section's uncut feasibility are verified.
- Every B_C≥J and G≤U; the pinned accepted CTR3 refinement's exact threshold equals G. The complete CTR minor proof is a dependency, not independently re-proved by this new helper. CCFP's new proof still needs its own fresh pair.
- Exact old lower/primal bracket and new band attainer prove economic gain in `(4.05-1e-7,4.05]`. The uniform all-state projection proof is algebra in RESULTS.md; four point checks alone do not prove it. No actual endpoint optimum is computed.

The fixture's largest point numerators/denominators have 1,565/1,559 bits. Dense reconstructed retarget JSON would occupy 191,948 bytes; fixture.json stores an exact reproducible handle instead. These measured sizes do not replace the asymptotic bit/output accounting in CCFP5. Elapsed helper seconds in JSON are local observations, not a solver comparison or process-runtime theorem.

## Reviewer startup

From this repository root, default replay is read-only:

```
python3 -S -B FROZEN_PACKAGE/check_exact.py
```

It resolves all dependencies through the ancestor PROGRAM.md and repo-relative pinned paths. It imports no numerical libraries. To save a new report/fixture, use only reviewer-owned scratch:

```
python3 -S -B FROZEN_PACKAGE/check_exact.py --output-dir REVIEWER_SCRATCH
```

Do not point --output-dir at a frozen package. The scanner also defaults to read-only; its --output-dir explicitly writes scan.json. `sources.json` pins all 108 model/data/comparison inputs, and author-freeze-manifest.json records every author file except itself. Frozen wrapper manifests are separate. No mutable acceptance ledger is a mathematical dependency.
