# Narrow fixed-data verification

2026-10-27. All new CFB0–CFB4 units remain **0/2** fresh full independent mathematical/issue reviews. These are author checks. No solver, numerical LP, new partition, basis/price search, state/mandatory-set enumeration, new fixture, endpoint acquisition, external resource, install, integration, project-wide or CI check was used.

Only `directions/component-floor-positive-lower-budget/` was written. The accepted immutable CCFP packet supplies the complete source-fit/owner/cost proofs. All 17 files in that frozen packet plus its 108 source pins are bound in sources.json, giving 125 distinct pinned paths. No mutable acceptance ledger is pinned. The helper hashes all 125 paths before and after its own work.

From the repository root, author command 1 was:

```
python3 -S -B research-20261026-bound-tightening/directions/component-floor-positive-lower-budget/check_exact.py --output research-20261026-bound-tightening/directions/component-floor-positive-lower-budget/verification.json
```

Stdout was redirected to verification.log. PASS: it checked the model fingerprint, all 210 saved primitive component assignments, all 1,363 saved non-q owner assignments (including 1,153 saved W assignments), 174 complementary q fields, the 21 saved cap/beta bound recalculations, the accepted raw role counts, `min B=-11310`, and the strict exact comparison `J<-33930`. It performs no model construction or raw partition/price reconstruction. In particular, checking the saved field partition is not represented as a new independent raw-XML owner proof. Those full identities remain accepted dependencies.

Author command 2 is the default read-only packaging replay, captured in default-check.log and default-readonly.json. It runs the same checker without --output and compares all existing direction file hashes before/after, then records its evidence. It repeats the same fixed-data calculations, with no new state or fixture. There are exactly two author helper executions, zero full model constructions, zero full point replays and zero mandatory-set enumerations. The source inventory is unchanged and all 125 identities pass before/after both executions. No event-maintenance simulation was run; its count/update proof and costs are analytical claims for the fresh pair.

Default checker startup from a frozen copy is:

```
python3 -S -B FROZEN_PACKAGE/check_exact.py
```

It is standard-library-only and read-only by default, and resolves the repository through the ancestor PROGRAM.md. To save a new report, pass `--output REVIEWER_OWNED_SCRATCH/report.json`; the output parent must already exist. Do not use frozen paths as output. The helper reads only fixed accepted JSON owner/cost data and the source hashes. It does not validate a new state or current matrix. Reviewers must assess every current-row proof, positive W ownership, sum/min quantifier, equality/empty boundary, cache scope, count implication and cost claim in RESULTS.md.

The checker prints exact J and its strict comparison margin; decimal prose is informational. Exact additions/comparisons and hash/JSON bytes are paid. No lower-floor optimality, endpoint value acquisition or runtime saving follows merely from these checks. author-freeze-manifest.json records every author file except itself; preserve it alongside the complete packet for the fresh pair.
