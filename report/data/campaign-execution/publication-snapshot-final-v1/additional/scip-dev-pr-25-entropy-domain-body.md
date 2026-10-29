Entropy domain handling can permit invalid dual fixings, produce nonfinite initial secants at the valid zero endpoint, and fold negative constant arguments through log into NaN values. This mandatory correctness repair keeps rounding locks when the argument box crosses the domain boundary, handles h(0)=0 in initial estimates, and preserves undefined negative constants for domain propagation.

An original three-variable model has exact optimum zero; unchanged baseline Debug aborts and Release falsely certifies -200. Final standalone Debug and Release solve it correctly with default settings and with the trivial heuristic disabled. Both builds pass all 24 affected test groups. Old-object negative controls fail as expected, including exactly the new public simplify/evaluate regression in the entropy suite. These are incremental same-mode executable relinks with unchanged pinned baseline objects, without timing or server claims.

Source: `1dc3ce783582538aa1275d6c921aa739a36be3fb`, from `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No feature switch or other production handler is changed. The production file matches the combined baseline repair byte for byte. Independent review and upstream reporting are tracked separately. Do not merge this PR during the campaign.

Local commands (matching pinned dependencies and build objects):

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/entropy-domain/1dc3ce783582538aa1275d6c921aa739a36be3fb/build.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/entropy-domain/1dc3ce783582538aa1275d6c921aa739a36be3fb/checks.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/entropy-domain/1dc3ce783582538aa1275d6c921aa739a36be3fb/reproduce.py
```

The qualification receipt retains exact compiler/linker arguments, parameter settings, negative controls and output logs.

Publication facts: head [`1dc3ce783582538aa1275d6c921aa739a36be3fb`](https://github.com/sergey-gusev94/scip-dev/tree/1dc3ce783582538aa1275d6c921aa739a36be3fb) is based on [`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`](https://github.com/sergey-gusev94/scip-dev/tree/a767087e2e1cc3908eb4fbb9581b2336a9a4529b). The complete production entropy file is byte-identical to combined156. The local qualification commands shown above are the recorded commands for this standalone head and its pinned build inputs.

The corresponding production source is covered by [combined156](https://github.com/sergey-gusev94/scip-dev/tree/15634418c7c877fdf94502beed302c31db68bbfe) and the exact component mapping in the local [coverage archive](/home/sgusev/work/minlp-campaign/baseline-issues/combined-correctness/15634418c7c877fdf94502beed302c31db68bbfe/publication-prep/coverage.json). Local review bindings: [independent whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/final-15634418c7/receipt.json), SHA256 `a919558f64d364816db3c9985aa77c08c03c17c6c380e6ab97f8ce989d07b8da`; [GPT gpt-6.1-sol whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-sol/review-receipt.json), SHA256 `70264dd1abcd76c98e42d559dc1b37091b37d0622d625c827b12edcf321b7b34`; [root source approval](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/root-source-approval-15634418.json), SHA256 `596e153141f111da2bc0ff90226e271fa48374e8d9f245765f2de8726d502c53`. These bindings concern the corresponding production change; source-equivalence scopes are stated above. Local results support no speed claim. Keep this PR unmerged.

Upstream report: [SCIP issue 253](https://github.com/scipopt/scip/issues/253).
