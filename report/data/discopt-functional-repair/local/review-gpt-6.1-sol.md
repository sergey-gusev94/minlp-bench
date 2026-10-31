# Independent functional-repair review

Exact reviewed commit: `6bdece656942eb755e4657dfc6ae60424de5ac58`.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Reviewer: independent GPT gpt-6.1-sol review required by PROTOCOL.md section 3.4.
Worktree: `/home/sgusev/worktrees/minlp-functional-repair`.
Verdict: **APPROVE for the protocol decision run**. No unresolved blocking finding from this review. Approval does not imply a performance/default decision.

## Whole-feature assessment

The mathematical claim is appropriately limited. Once every independent coordinate is fixed, acyclic single-valued auxiliary definitions determine at most one point by induction. A finite singleton box is the same argument with no definitions. Extra bounds and constraints can reject that point. Failure to construct or verify it says nothing about infeasibility. The implementation returns only a numerically verified primal candidate and its normalized objective; it introduces no dual bound, global certificate, reduction or pruning authority. Floating-point evaluation is not presented as an exact-real proof.

The recording sits with the factorable lifter that creates the defining variables and equality rows. A plan is attached only to a successful fresh reformulation and contains the pre-lift source model, source/lifted variable layouts, exact owning rows, definition structure and dependency information. Independent free continuous coordinates prevent recording. Revalidating variable identity/order/type/shape, owning row identity/sense/right-hand side, and current definition/row fingerprints protects mutable provenance. Fingerprints are flat, memoized DAG records, so shared children do not recursively expand during comparison; cycles and unknown expression nodes refuse. Parameters remain live but retain identity and shape, and a fresh point evaluator reads their values on each completion. Indexed dependencies conservatively require the whole block to be known.

The completion algorithm fills exact finite singleton values first, refusing nonintegral fixed integer coordinates. It then evaluates a definition only after all dependencies are known, marks its scalar output known, and rejects undefined/nonfinite values, inconsistent fixed outputs, cycles or remaining free coordinates. Bounds and integrality are judged afterward as well. The finite variable/definition/group/node/data caps limit inspected structure; the implementation and packet correctly state that these are size caps, not a hard wall-clock deadline. The existing time_budget option continues to apply to the fallback NLP.

A successful proposal passes the existing strict heuristic constraint check, integer check, current lifted point verifier and a fresh pre-lift source point verifier. It also requires finite source/lifted normalized objective agreement, including maximization. The source verifier is not a substitute for the outer Model.solve original-model guard across earlier reformulations; the packet says this explicitly. Added source constraints are therefore still judged even when they were never copied into the already-created lifted model.

## Backend and integration contracts

The shortcut admits only original built-in POUNCE/Ipopt callable identities. Custom callables, wrappers and publicly replaced adapters retain the original backend call. It does not infer backend identity from names or wrapper metadata. The successful shortcut intentionally avoids optimizer-specific internal option processing because it invokes no optimizer; common subnlp option preparation remains before the shortcut. In particular, the corrected commit restores the existing nlp_options conversion and time_budget comparison before completion, preserving their validation errors. Those operations remain inside saved_bounds, including when they raise.

The helper also runs after the existing integer-only row refutation and fixing mask, within the same saved-bounds context. Returning a completed point exits that context normally and restores all bounds; helper refusal continues through the unchanged backend path. The new tuning field is appended after the previous fields, preserving existing positional meanings. The switch defaults off. Disabled execution records no plans, builds no fingerprints, evaluates no completion points and does not bypass a backend. Changes to native solver adapters only retain their original callable identity; no native code changes.

I found no new correctness defect in these contracts on the reviewed SHA. The reported initial option-ordering defect is fixed, with both switch states covered by four explicit malformed-argument regressions.

## Independent checks

- Verified the exact HEAD and clean working tree.
- Independently ran:

```text
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_functional_repair.py python/tests/test_functional_repair_guards.py python/tests/test_functional_repair_singleton.py python/tests/test_subnlp_integer_row_refutation.py
48 passed, 1 warning in 1.14s
```

The warning is the pre-existing timeout configuration without pytest-timeout installed. There were no skipped or failed tests. The suite exercises owning-row and layout mutations, source disagreement, current parameters, nonfinite/domain failures, source logic, singleton vectors, both built-ins, custom/wrapped/replaced backends, defaults/typed override, shared DAGs/cycles, option errors and bound restoration, plus the existing integer-row-refutation contract.

- Independently enumerated 36 nested functional repairs: all assignments in a 3-by-3 integer box, both objective senses, and two successive live parameter values, for source objective p*sqrt(x*x*y). Every repair completed without entering the optimizer, matched the independently calculated normalized objective, passed both source/lifted point verifiers, and restored every bound.
- In each objective sense, added a new pre-lift source constraint after lifting that rejects the proposed integer assignment. Completion declined and called the ordinary fallback exactly once. This checks fresh source authority independently of the existing suite's lifted-row mutation checks.
- Reviewed the exact option activation records, repeated deterministic feature-off comparison, broad prospective affected subset and pure-integer focus subgroup in REVIEW.md/manifest. The off-check records identical status/objective/bound/nodes for nvs06, nvs09 and nvs16 across both builds and repetitions. The final harness-equivalent target records show actual successful completions on nvs06 and nvs09. No timing conclusion follows from these local records.

No feature files were edited. The server decision, copied artifacts and report remain root-coordinated work.
