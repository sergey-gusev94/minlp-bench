# Enclosing-deadline repair: source ready

The bounded repair is published as the new, open, unmerged PR https://github.com/sergey-gusev94/discopt-dev/pull/32. Source readiness is qualified; Model MIQP activation and performance are not qualified. ROOT acceptance remains pending.

The exact base is `ef4ab0d18d430cbd432eee2e9b21202f4dbea30c`, on the unchanged PR30 base branch `fix/certified-affine-source-r2`. The new repair branch is `fix/miqp-enclosing-deadline-20261031-r2`, final head `b8c685459b693ee67a720fa1a120145a91cde758`. The four commits, original review subjects, complete source patch and final source bytes are retained in `commits-r4.json`, the individual commit patches, `source-r1.diff` through `source-r4.diff`, `source-r4.diff`, and `source-final-r4/`.

## Behavior and scope

The remaining module chain now shares the earliest absolute deadline across structured node recovery and verifiers, serial QP fallback, rounding rungs, fixed-integer dual reporting, callback QP/LP Phase-1, simplex and recession-ray phases, and directly reached HiGHS/simplex helpers. A stricter child budget cannot extend its parent. Native arguments and callback objects are prepared before the final admission check. Each actual native grant uses the same positive remainder sample that admitted it; expiry never becomes a zero/unlimited sentinel. Expired recovery leaves a node unresolved. Existing safe box-bound fallback information and previously completed node results remain available under their existing contracts.

The thread-capability probe no longer joins with an independent 30-second allowance. Successful thread start answers the capability question. Thread start and opaque backend/setup calls cannot be forcibly interrupted.

Final simplex and HiGHS verdicts include validation and result assembly. Callback LP/QP elapsed time includes all recovery phases. Successful source-bound solve elapsed time includes mandatory final source publication; publication polls the native owner before and after validation, and failures remain sticky. Existing feasibility, objective drift, source and result guards remain intact. Explicit no-limit behavior is preserved, including the documented legacy root LP exemption.

The historical Model MIQP driver and its final 0.1-second recovery call are already absent at this exact base: `_solve_miqp_bb` remains a suspension. They were not restored. The retained fixed-integer reporting helper itself now accounts for setup and declines expired reporting. The result-authority sibling is not integrated. No source grammar, native tree result fields, feature defaults/holds, benchmark references, FINISHED semantics or baselines changed.

## Qualification

All tests used the private venv, private native build/extension and private cargo target in this packet. No editable install or extension link in a production checkout was changed. The final wheel was rebuilt from the exact final source and installed privately. `runtime-map-r4.json` binds all nine changed files, Git objects, wheel bytes, actual loaded Python/native paths, Rust/Cargo inputs, backend versions and binary hashes. All eight changed production files match the final Git bytes in the installed wheel and copied runtime. The loaded compiled Discopt module SHA256 is `6cebc952b4836c47837397ee574960aac960e10fe5214fc6868d6f6476268988`.

- Final installed-wheel focused suite: **145 passed, 2 skipped**, including **27 new deadline cases** (`wheel-tests-r4.log`). The copied-runtime replay has the same result (`tests-r7.log`).
- Existing structured/callback node recovery and round/retry controls: **8 passed** (`recovery-controls-r3.log`).
- Focused thread-capability smoke controls: **2 passed** (`smoke-focused.log`).
- Fresh-process native source-expiry guard: **1 passed** (`fresh-native-source.log`). Both broad-suite skips occur when the native NumPy C API is already initialized; their fresh-process controls are recorded separately.
- Ruff checks, format checks and Git diff checks passed. Rust source is unchanged; the compiled binding and actual Rust simplex were exercised, without claiming a Rust unit-suite run.

Controlled clocks instrument actual native/backend seams rather than using sleeps or timing ratios. Cases distinguish already expired owners, near expiry, earlier child deadlines, sequential budget consumption, no-limit behavior, zero forwarding, native preparation costs, late proofs, rounding, optional fixed-integer reporting, sticky source failure and final publication cost. Real POUNCE, HiGHS and compiled simplex controls establish module/binding qualification without removing Model guards.

Six older Model-route expectations in `test_1336_simplex_feasibility_oracle.py` fail identically at the exact base and candidate (`base-controls.log`, `tests-r3.log`); they are not hidden or relabelled as passes. Full smoke/adversarial corpus runs were not performed because this explicit release prohibits corpus/campaign execution. This packet does not assert the repository's whole-suite gates passed.

## Independent reviews and failures

Two independent reviewers covered all nine changed files and reached/affected callers. Each initial review requested changes. Both rechecked affected fixes using completed unchanged coverage, preserved all earlier votes and objections, and issued unconditional complete **SOURCE PASS** on the exact final head. Final records are `reviews/one/receipt-r4.json` and `reviews/two/receipt-r4.json`, with readable reviews and independent logs alongside them.

The reviews caught zero-budget forwarding across separate clock reads, late simplex and Phase-1 publication, backend construction after expired setup, a private-path assertion in a committed test, and final native argument/callback preparation after admission. All were fixed; none remain conditions. The final reviewers independently replayed meaningful controls: reviewer one reports 29 final tests plus eight real no-limit controls; reviewer two reports 145 passed and 2 skipped. The initial and intermediate objections and their failing reproducers remain unchanged in the review directories.

`failures.md` identifies the preserved baseline reproductions, fixture/API mistakes, incomplete fixes, lint/syntax attempt and publication readback assertion mistake. Original iteration scripts, test sources where retained, logs and committed source subjects are retained. Heavy build/dependency files remain private; the inventories bind their retained contents. The initial build wheel is not asserted to be an exact base Python package: the independently exported `base-runtime` supplies exact base Python bytes, while unchanged Rust sources identify the fresh native build.

## Preservation and remaining gates

`preservation-final-r4.json` verifies the reserved checkout is restored clean on its original `feat/singleton-repair` at `33dbb6ab53db755a8db7795c2694fb2caa7d8bd8`; the old ref remains exact and the new implementation branch remains available. All 212 captured pre-existing ignored files and link targets are exact. Two newly created Ruff cache files were moved into this private packet. No reset/clean or discarding of user work was used.

The original solver checkout remains clean at `90d0dd45e64262ca1977cc7a8eaf3004b34b5200`, with its runtime/link exact. The parent minlp-bench checkout is unchanged and clean. All **476** protected report originals match their preservation-map hashes and remain unstaged. The shared report and sibling checkout/output were not edited.

The remote PR snapshot verifies the exact base, head, body, OPEN state and null merge time. No remote CI checks or GitHub review decision were reported in that snapshot; the two SOURCE PASS records are independent local reviews. No watch or merge was requested or performed.

This is Linux x86_64 native/module qualification, not cross-platform qualification or a hard deadline guarantee. No native overrun on the research fixture, restored finish count, speed benefit, route activation, DATA qualification, combined-sibling qualification or ROOT acceptance is claimed. Both feature-comparison holds remain.
