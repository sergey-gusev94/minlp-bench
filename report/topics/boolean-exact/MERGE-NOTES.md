# Main integration contracts

The accepted decisions are recorded in the ledger and chapter. Earlier incremental measurements remain in history; each solver's metadata identifies its accepted main-based measurement separately from later integration references.

## SCIP

- Preserve current main's `optimum_publication.h` and `optimum_publication.cpp` unchanged. The obsolete `booleanlowreach_publication.h` is deleted. Both Boolean routes call `SCIPoptimumIncumbentsCompatible` and the four-argument `SCIPoptimumPublicationAllowed(scip, minimum, witness, stored)`.
- The shared guard requires a stored best witness, compatible incumbents, reported and exactly summed stored objectives within the capped absolute epsilon in transformed and original units, exact transport, an attained upper bound, and SCIP cutoff closure. It is also used by reflection-rescue and other exact presolvers. The Boolean source gate retains its single free unit carrier, zero offsets, unit scale and exactly representable minimum.
- Retain the measured scalar pre-submission objective check in the private native adapter header. It is an additional early check, not a second publication implementation. All exact-optimum carrier tightening goes through main's shared guard.
- Keep both switches default on. The level default flip remains in its own earlier commit. Preserve inherited/reflection scheduling and skip levels after either earlier exact route acts. Main's reflection source and event/rowless-handler inventory are unchanged; levels adds no event or constraint handler.
- Keep the measured reoptimization and weak-dual admission refusals. Native submission dispatches callbacks, so both routes recheck weak-dual permission after submission and the shared guard, immediately before tightening. The committed BESTSOLFOUND regression covers both senses, both routes and controls.
- The earlier integration was semantic because it changed the inherited route even with levels off; the accepted main-based run measures that revision against main with default options. The current merge is a mechanical migration to main's mandatory shared guard and independent registration lists, with five-model equivalence and all 28 default-on activations passing. Opus classifies the resolution mechanical and CLEAN; its small precheck-linkage note is fixed by internal linkage. All eight final-head native tests pass; the Sol review is pending. Stop for coordinator direction if a reviewer identifies a semantic design choice.
- Run the five-model equivalence sample against the measured candidate with earlier on features explicitly disabled, including deep pedigree. Run default activation for every default-on main feature and the level, inherited, reflection and shared-guard native tests. Keep the structural SCIP list at eighteen models; runtime preemption does not shrink it.

## Discopt

The coordinator merged discopt-dev #90 after the main-based on-with-cost decision. Main's default-on inherited Boolean route and per-solve switch reading are preserved. Levels runs first; on refusal, main's existing flow performs cycle preparation if enabled and reaches the inherited route later. A complete level certificate bypasses preparation. Both routes share the native-objective check and report the actual witness gap.

The measured entry contract preserves original arguments and route budgets, charges elapsed time once, respects an earlier outer deadline, validates public declarations before early completion, and excludes ordinary shared verifier-import time from the level marker. Main frame fixtures and ordered fingerprints are pinned. The later current-main documentation merge preserved both audit entries and the exclusive-region ownership hooks. Its test-only followup selects baseline startup flags explicitly in the exclusive-region frame fixture.

Use the separate eighteen-model `discopt-boolean-levels-main` list for the main-based result. Level-first routing admits 08/10/12/16 before the inherited route can finish them. The original fourteen-model incremental list remains tied to the earlier measurement. Keep level-only activity markers separate from inherited-route markers in both solvers.
