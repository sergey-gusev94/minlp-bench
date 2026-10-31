Power monotonicity can omit rounding locks when a reduction leaves a fractional power's nonnegative domain or enters a reciprocal pole at zero. Original small models reproduce a false optimum or false infeasibility. The callback now retains both lock directions unless the entire argument interval lies within the required domain. Nonnegative integer powers retain their existing behavior.

Standalone Debug and Release each pass all 17 affected groups: the 12-test monotonicity suite and five complete original-model regressions covering square root, positive and negative reciprocals, reciprocal square and reciprocal square root. All five regressions fail with the old power object. Eight fixed Debug/Release CLI runs of four independent CIPs return the correct values; their baseline counterparts remain incorrect. Matching-mode complete executables were incrementally relinked with only the power translation unit replaced, without local timing or server claims.

Source `6708eebac2101ce645342bc1277f1f66a4e90042` starts from baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This mandatory correctness fix has no switch. Its monotonicityPow callback is byte-identical to the corresponding callback in the combined baseline repair; nested-power simplification changes in that combined file are separate. Final independent review and upstream reporting are tracked separately. Do not merge during this campaign.

Local commands (matching pinned dependencies and build objects):

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/power-domain/build-and-check.py
```

The qualification receipt retains exact compiler/linker arguments, parameter settings, negative controls and output logs.

Publication facts: head [`6708eebac2101ce645342bc1277f1f66a4e90042`](https://github.com/sergey-gusev94/scip-dev/tree/6708eebac2101ce645342bc1277f1f66a4e90042) is based on [`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`](https://github.com/sergey-gusev94/scip-dev/tree/a767087e2e1cc3908eb4fbb9581b2336a9a4529b). The monotonicityPow callback matches the corresponding callback in combined156; the shared file also contains separate simplification fixes. The local qualification commands shown above are the recorded commands for this standalone head and its pinned build inputs.

The corresponding production source is covered by [combined156](https://github.com/sergey-gusev94/scip-dev/tree/15634418c7c877fdf94502beed302c31db68bbfe) and the exact component mapping in the local [coverage archive](/home/sgusev/work/minlp-campaign/baseline-issues/combined-correctness/15634418c7c877fdf94502beed302c31db68bbfe/publication-prep/coverage.json). Local review bindings: [independent whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/final-15634418c7/receipt.json), SHA256 `a919558f64d364816db3c9985aa77c08c03c17c6c380e6ab97f8ce989d07b8da`; [GPT gpt-6.1-sol whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-sol/review-receipt.json), SHA256 `70264dd1abcd76c98e42d559dc1b37091b37d0622d625c827b12edcf321b7b34`; [root source approval](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/root-source-approval-15634418.json), SHA256 `596e153141f111da2bc0ff90226e271fa48374e8d9f245765f2de8726d502c53`. These bindings concern the corresponding production change; source-equivalence scopes are stated above. Local results support no speed claim. Keep this PR unmerged.

Upstream report: [SCIP issue 250 follow-up](https://github.com/scipopt/scip/issues/250#issuecomment-6477552038).
