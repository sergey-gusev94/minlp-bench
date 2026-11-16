# Main adaptation after the baseline decision

The current revision is measured against the frozen baselines. Keep these branch bases for the decision run. If the outcome is on or off (available), adapt the feature on each solver's main and measure that adaptation with main as base under PROTOCOL section 6. These notes describe future integration; they do not claim it has been performed.

For discopt:

- Resolve the `_try_boolean_entry` collision. Main's helper returns a `SolveResult`; the baseline candidate's imported helper returns a Boolean and stores its result in a `ContextVar`. Keep one clear result convention and distinct names so a truthy result cannot accidentally return `None`.
- Preserve main's decided default-on `DISCOPT_BOOLEAN_EXACT` behavior and per-solve switch reading. The baseline candidate remains default off with availability captured at import for its baseline frame contract. Keep the new level switch off until its decision.
- Put the exact DP entry before frustrated-cycles preparation and other route-budget changes. A completed certificate bypasses preparation; refusal passes the original arguments and budgets through. Check all four switch combinations on admitted, refused and nonmatching models.
- Re-pin the ordinary solve frame fixtures to main and verify both ordinary inline and worker paths with switches off and with a structural refusal. Resolve main's frame fixture and the baseline candidate's fixture together. Repeat the five ordinary-path timing controls against main.
- Reconcile the Boolean extractor and publication checks with main, retaining the exact native-objective epsilon guard in both routes. Repeat default-environment tests, the full switch-on suite, publication regressions and affected-set activation/identity checks before the main-based measurement.

For SCIP, preserve main's `presolving/booleanlowreach/enabled=TRUE`; the baseline candidate's default is deliberately off for its revision run. Keep `presolving/booleanlowreach/levels=FALSE` until decided. Retain the window and level publication guards, weak-dual-reduction and reoptimization checks. Resolve build/plugin lists without changing the existing priorities, then check activation under main defaults, including reflection precedence. The separate main fixer owns reflection-rescue's missing publication guards.
