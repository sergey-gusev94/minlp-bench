# SCIP OT02 native pilot output

Disposition: **DEFERRED_NO_PR**. No solver code changed. The released scope was investigated; the rational-facility reuse path is unavailable on the frozen default build and no replacement native recognizer/consumer qualified. A safe small port may still be possible. This packet is not an implementation or speed result.

Read `implementation-draft.md`, the report-ready `implementation.tex` and its three-page `standalone.pdf`. Exact evidence is in `source-audit.json`, `facility.json`, `probe-inputs.json`, `authentication.json`, `baseline-controls.json`, `commands.json`, and their raw logs. The initial source/proposal policy is `policy.json`. The solver remains clean on `feat/nuclear-root-bounds` at AB5; `solver-diff.patch` is empty.

The three nuclearva baseline repetitions agree. nuclear14a hit the external 90-second ceiling on its first attempt. The v1 runner failed to save partial stdout for that timeout; its original source, command receipts, exception summary and unavailable-output limitation remain under `attempts/`. Earlier report drafts there are superseded development artifacts, not current claims. No candidate OFF, exact-option activation, publication/readback, native resource/cost qualification or production regression gate passed.

`final-manifest.json` freezes all current and retained-attempt bytes except the review directory, final seal and validation receipts. Two fresh independent entire-final reviewers write only `reviews/a/` and `reviews/b/`. `ready.json` binds both reviews and all gate states. The reviews accept or reject the deferral evidence, not nonexistent production code.

Review/verification commands (read-only except isolated temporary evidence-runner fixtures):

```
PYTHONDONTWRITEBYTECODE=1 python3 check_evidence.py --target-only
PYTHONDONTWRITEBYTECODE=1 python3 test_runner.py
```

After final sealing, `PYTHONDONTWRITEBYTECODE=1 python3 check_evidence.py` also checks the review/seal bindings. The three runner regressions cover command receipt preservation on success, nonzero exit and timeout. They provide no mathematical/native feature or speed qualification.

Do not rerun `qualify.py`: it is a capture-time program and refuses to overwrite an existing attempted packet. `--reconcile-existing` was used once to recover successful observations from existing logs without rerunning native commands. Do not rerun any old sealed capture/checker. `upstream-before.json` binds all 719 original theory/diagnostic files, including negative evidence; `upstream-preservation.json` records their unchanged state. The final verifier rechecks them.

No shared report or ROOT metadata was written. No server dispatch, watch, merge, tag/baseline/default change, remote feature-head change or PR was made. ROOT alone decides whether to reopen source qualification and whether a later qualified implementation may enter a full1609/60/24-auto experiment.
