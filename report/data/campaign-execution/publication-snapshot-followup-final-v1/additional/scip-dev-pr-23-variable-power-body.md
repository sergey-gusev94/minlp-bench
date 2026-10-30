The NL reader's general-power branch asserted that the exponent was a constant after the preceding constant-exponent branch had already returned. A native variable-exponent NL model therefore aborted in Debug. The assertion now reflects the nonconstant-exponent invariant; Release behavior is unchanged.

The committed regression reads and solves min x^y with x,y in [2,3], whose exact optimum is 4. Standalone Debug and Release each pass all eight NL-reader test groups, and both complete executables solve the original fixture to primal/dual value 4. With the original reader object, Debug fails only the new regression; Release passes all eight groups. Matching-mode complete executables were incrementally relinked with only the reader translation unit replaced.

Source `9488536cd69af5e0a3bd779a314d053411fb0697` starts from baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This mandatory correctness fix has no switch or timing claim. Its OnBinary callback is byte-identical to the corresponding callback in the combined baseline repair; unrelated NL export changes in that combined file are separate. Final independent review and upstream reporting are tracked separately. Do not merge during this campaign.

Local commands (matching pinned dependencies and build objects):

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/variable-power/build-and-check.py
```

The qualification receipt retains exact compiler/linker arguments, parameter settings, negative controls and output logs.

Publication facts: head [`9488536cd69af5e0a3bd779a314d053411fb0697`](https://github.com/sergey-gusev94/scip-dev/tree/9488536cd69af5e0a3bd779a314d053411fb0697) is based on [`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`](https://github.com/sergey-gusev94/scip-dev/tree/a767087e2e1cc3908eb4fbb9581b2336a9a4529b). The OnBinary callback matches the corresponding callback in combined156; coefficient-aware NL export belongs to the dependent zero-domain fix. The local qualification commands shown above are the recorded commands for this standalone head and its pinned build inputs.

The corresponding production source is covered by [combined156](https://github.com/sergey-gusev94/scip-dev/tree/15634418c7c877fdf94502beed302c31db68bbfe) and the exact component mapping in the local [coverage archive](/home/sgusev/work/minlp-campaign/baseline-issues/combined-correctness/15634418c7c877fdf94502beed302c31db68bbfe/publication-prep/coverage.json). Local review bindings: [independent whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/final-15634418c7/receipt.json), SHA256 `a919558f64d364816db3c9985aa77c08c03c17c6c380e6ab97f8ce989d07b8da`; [GPT gpt-6.1-sol whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-sol/review-receipt.json), SHA256 `70264dd1abcd76c98e42d559dc1b37091b37d0622d625c827b12edcf321b7b34`; [root source approval](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/root-source-approval-15634418.json), SHA256 `596e153141f111da2bc0ff90226e271fa48374e8d9f245765f2de8726d502c53`. These bindings concern the corresponding production change; source-equivalence scopes are stated above. Local results support no speed claim. Keep this PR unmerged.

Upstream report: [SCIP issue 252](https://github.com/scipopt/scip/issues/252).
