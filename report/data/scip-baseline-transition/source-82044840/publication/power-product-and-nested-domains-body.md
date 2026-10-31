Power simplification can enlarge a model's domain: `sqrt(x)*sqrt(x) -> x` admits negative bases, and cancellation of negative powers can admit a forbidden zero. Nested signed powers can also change the expression's sign. Preserve the original domain and value when merging powers or applying nonzero-exponent nested-power rewrites, and normalize mixed ordinary/signed operands before applying their rules.

Keep a rewrite when the resulting exponent preserves every original restriction, or when direct global variable bounds prove the missing restriction redundant. Composite bases remain conservative. Outer zero exponents and zero-coefficient absorption are handled by the stacked domain-only-zero fix. Correct the signed nested-power cases and update obsolete structural expectations that previously required domain-erasing rewrites.

Debug and Release validation covers original-versus-simplified domains, values and idempotence, with reference values captured before simplification can mutate descendants. The four focused groups and the existing 80 simplification and eight power groups pass. Original objects fail three bug groups, while the safe global-bound control continues to pass.

Publication facts: head [`014946a1651ff861d88ffaf92b48303c4ab47320`](https://github.com/sergey-gusev94/scip-dev/tree/014946a1651ff861d88ffaf92b48303c4ab47320) is based on [`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`](https://github.com/sergey-gusev94/scip-dev/tree/a767087e2e1cc3908eb4fbb9581b2336a9a4529b). The production patch has the same stable patch identity as its component in combined156; separate zero-domain changes in the shared files are excluded.

Recorded qualification commands (pinned dependencies and same-mode objects):

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/build.py
/home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/debug/expr-simplify -j1 --verbose
/home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/debug/expr-pow-pow -j1 --verbose
/home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/release/expr-simplify -j1 --verbose
/home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/release/expr-pow-pow -j1 --verbose
python3 /home/sgusev/work/minlp-campaign/baseline-issues/domain-preserving-powers/test-oracle-followup-014946a1/check.py
```

The unchanged production and existing88 groups are qualified by receipt35351761; the stronger four-group oracle and old-object controls are qualified by receipt8b417825. All checks pass in Debug and Release; the expected old-object failures remain recorded.

The corresponding production source is covered by [combined156](https://github.com/sergey-gusev94/scip-dev/tree/15634418c7c877fdf94502beed302c31db68bbfe) and the exact component mapping in the local [coverage archive](/home/sgusev/work/minlp-campaign/baseline-issues/combined-correctness/15634418c7c877fdf94502beed302c31db68bbfe/publication-prep/coverage.json). Local review bindings: [independent whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/final-15634418c7/receipt.json), SHA256 `a919558f64d364816db3c9985aa77c08c03c17c6c380e6ab97f8ce989d07b8da`; [GPT gpt-6.1-sol whole review](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-sol/review-receipt.json), SHA256 `70264dd1abcd76c98e42d559dc1b37091b37d0622d625c827b12edcf321b7b34`; [root source approval](/home/sgusev/work/minlp-campaign/baseline-transition-20261028/root-source-approval-15634418.json), SHA256 `596e153141f111da2bc0ff90226e271fa48374e8d9f245765f2de8726d502c53`. These bindings concern the corresponding production change; source-equivalence scopes are stated above. Local results support no speed claim. Keep this PR unmerged.
