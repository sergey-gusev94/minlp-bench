A valid weak node bound could become an incumbent objective and retire an integral convex node. For example, dual floor `-36` with feasible point `(1, 4)` (objective `-6`) stored incumbent `-36`. Recovery's exact-pin snap and round consumers also reused a dual value as a point objective.

This separates checked primal values from dual floors through recovery, the native binding and TreeManager. Incumbents use checked point values; integral convex retirement requires checked primal/dual closure. Unclosed no-branch regions retain their valid unresolved floor. The Rust MILP caller evaluates its vertex independently and revokes primal evidence after a lazy veto/failure; sentinel results cannot admit stale primals.

Based exactly on `ef4ab0d18d430cbd432eee2e9b21202f4dbea30c`, stacked on `fix/certified-affine-source-r2`. Existing PR30 is unchanged. Model MIQP remains suspended, both prospective feature holds remain, and all final source/result safeguards remain. No route activation, performance, DATA or combined deadline-sibling qualification is claimed.

Validation:

- Final production Python/native binding and recovery regressions: **30 passed**.
- Rust B&B tests after review fixes: **342 passed**, including the actual MILP/lazy driver and unaffected controls.
- Bounded smoke: **19 passed**; selected synthetic adversarial OA control: **1 passed**.
- Full core run: **813 library tests passed**; two later `presolve_determinism` integration failures also reproduce at the exact base.
- Extended focused Python controls: **60 passed, 3 skipped, 2 failed** at existing suspended/error routes. Those failures and all review objections/reproductions are retained. Full smoke/adversarial corpus selections were not run under the authorized no-corpus-scan limit.
- Two independent complete changed-source reviews: final **SOURCE PASS**, unconditionally, after fixing the originally rejected lazy downgrade paths. This is source/module qualification, not a claim of green repository-wide checks.

Private build/runtime identities, exact source maps, tests, original failed attempts, review receipts and report-ready text are retained in the sealed implementation packet. No shared report, original solver runtime, sibling checkout, baseline, reference, default or tag was changed.
