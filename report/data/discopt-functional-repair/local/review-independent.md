Independent review of verified unique primal repair completion

Reviewed initial whole-feature commit: `e6307ba91bedaa2673766fa58e4a20b440333af8` in `/home/sgusev/worktrees/minlp-functional-repair`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewer authored none of this feature code or its tests. Reviewer read all nine changed files, the entire helper and lifter/caller integration, all three new test modules, the existing integer-row tests, `REVIEW.md`, manifest, activation and off-check records. No feature code was edited.

Final disposition: approved at `6bdece656942eb755e4657dfc6ae60424de5ac58`. FR-IR-01 below is the initial defect and is corrected in the final addendum. No unresolved mathematics, correctness or API blocker remains.

FR-IR-01 (medium): completion returns before the existing `_heuristic_nlp_options(nlp_options)` and time-budget preparation. As a result malformed public helper arguments are silently accepted only with the feature on. Independent reproduction uses a fixed one-integer model, original built-in POUNCE alias and `nlp_options=3`: feature off raises `TypeError: 'int' object is not iterable`; feature on returns `(array([1.]),1.0)`. Similar invalid time-budget comparisons can be bypassed. Build the existing cheap options/time-budget values before attempting the optional shortcut, preserving the old validation and saved-bounds restoration. Add an observable malformed-argument regression. This does not require starting an optimizer or adding a new validation framework.

The mathematical claim is valid and appropriately limited to primal proposals. Once every independent coordinate is fixed, an acyclic sequence of single-valued defined functions determines at most one point by induction. A finite singleton box is its zero-definition case. Additional rows/bounds reject that point but do not create a second completion. Floating-point evaluation is not an exact-real proof; the implementation independently checks the candidate numerically and falls back to the old NLP on refusal. It publishes no bound, node infeasibility, fixing or global optimum. No new cutoff authority follows from the helper's return. Standard later cutoff authority remains conditional on the solver's ordinary verified-primal contract.

The owning lifter records only definitions it creates and only when enabled and the pre-lift independent continuous coordinates are already fixed. It retains original expression and owning equality-row references; partial/incomplete metadata is discarded on cap exhaustion, and no plan is attached to an abandoned rewrite. Monomial, expression and fractional-power constructors all record their actual owning row. Defined expressions can depend on other newly created auxiliaries; reconstruction waits until every dependency is known and declines if no pass makes progress. This supports topological reconstruction even when nested lift registration order is not topological.

Plan validation binds current variable identity/order/shape/type on both lifted and source models. Owning rows must remain present with identical equality sense, zero RHS and structural body fingerprint; defining expressions and variable dependencies must match. Constants bind exact dtype/shape/bytes. Parameters bind identity/shape while values stay live. Iterative DAG inspection memoizes each node, detects cycles and uses child indices rather than recursively expanding shared paths. Unknown variables, unsupported nodes, replaced rows, reordered/appended variables and incompatible fixed auxiliaries refuse. These checks preserve owning-row semantics rather than trusting a variable name or a detached mutable signature.

The reconstruction copies its point and changes no bounds. It uses the caller's existing saved-bounds scope; returning inside that context still restores all variable bounds. Every initially fixed integer is required to equal its integral realization exactly, so a fractional singleton cannot be silently snapped into a different domain. All independent coordinates must be known when reconstruction ends. Fresh expression evaluation reads current parameters; fresh pre-lift source verification prevents stale source evaluations from supplying a candidate. The helper then checks integrality, the existing strict heuristic row screen, current lifted feasibility/objective, pre-lift source feasibility/objective and finite normalized objective agreement. Maximization sign conversion is handled explicitly. The source verifier covers the pre-factorable model; it does not independently prove all earlier transformations or the raw NL semantics. The ordinary outer original-model guard remains necessary and the author documents this distinction.

Original backend identities are stored by the owning POUNCE/Ipopt modules and compared with `is`. Wrapped, custom, replaced public functions and callable names/equality cannot earn shortcut admission. Default-off lifters record no definitions, construct no fingerprints and perform no completion; the helper is imported only when enabled. Appending the tuning field after the old dataclass fields preserves every old positional constructor argument. Existing caller work charges are outside `subnlp`, so cheaper completion does not grant extra deterministic repair requests.

Resource scope is explicit. The helper caps scalar variables, definitions, constraint groups, per-expression nodes, fanout and scalar constant/parameter data. These are finite size limits, not a hard wall-time guarantee. The helper currently does not receive the NLP's time_budget as a cooperative deadline; expression lowering and fresh source verification can outlive that discretionary allowance. This is a documented limitation rather than a proof-safety defect, and the complete solver timer still charges the work. Do not claim `max_wall_time` preempts optional completion/verification. If measured costs make this limitation material, carry the owning deadline through the bounded helper rather than weakening source checks.

Tests provide distinct observable coverage: nested lifter completion, whole-model/source verification, opt-out/typed override, both built-ins, custom/wrapped/publicly replaced backend invocation, maximization, live parameter updates, row removal/body/sense/RHS/in-place edits, source/lifted layout changes, free continuous refusal, extra rejecting constraints, nonfinite values, singleton vectors/logic/integral realization, saved-bound restoration, shared DAG and cycles. The remaining FR-IR-01 test concerns public behavior, not a mirror of helper internals.

Actual independent checks and inspected evidence:

- Executed the targeted four-file pytest command specified by the author; final post-correction run passed48tests in1.11s, with the existing missing-timeout-plugin configuration warning.
- Independently reproduced FR-IR-01 using the same fixed model, backend and arguments in both tuning states; no optimizer or repository mutation was needed.
- Independently parsed all12 authored feature-off records, joined status/objective/bound/nodes for nvs06,nvs09,nvs16 across baseline/candidate and both repetitions, and confirmed exact equality. All have the existing3-node batch stop.
- Inspected exact harness-mode target records: nvs06 reports optimal with46completed repairs and nvs09 reports optimal with128completed repairs under `DISCOPT_FUNCTIONAL_REPAIR=1`. These are successful current-route activation cases. They are not timing evidence.
- The source and type-based declared647-instance affected subset and112-instance pure-integer focus are prospective, not selected from measured winners. Full-set reporting remains necessary for transformed cases and recognition overhead outside that focus.

No server timing claim or default decision follows from this review. Final corrected-commit verification is recorded below.

Final correction and approval: `6bdece656942eb755e4657dfc6ae60424de5ac58`

Reviewer verified a clean worktree and read the complete2-file successor delta. Existing option construction and positive time-budget preparation now execute before the optional completion, in the same saved-bounds scope and order as the baseline. Four parameterized malformed-option/time-budget tests exercise flag0and1and verify bounds restoration. FR-IR-01 is fixed without changing the mathematical/source completion mechanism.

Independent final command:

```
env PYTHONPATH=python OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_functional_repair.py python/tests/test_functional_repair_guards.py python/tests/test_functional_repair_singleton.py python/tests/test_subnlp_integer_row_refutation.py
```

Result:48passed, no skipped or failed tests, one existing unknown-timeout configuration warning, in1.11s. `git diff --check` passed. These are targeted feature and adjacent integer-row contracts; no project-wide clean-test claim is made. The complete initial code/math/source review plus this narrow correction check binds the final commit. No further code change is requested.

Final file SHA-256 identities:

| File | SHA-256 |
| --- | --- |
| `python/discopt/_relax/factorable_reform.py` | `ce77fe9d4a0ab5546a8fa2b59c83f48da77198e46d61a832f82f4ad3e7be04bc` |
| `python/discopt/_relax/functional_repair.py` | `4f79578d83936040414b929834385fee718161b77a7d8d16571d1d06e0d215d8` |
| `python/discopt/_relax/primal_heuristics.py` | `3f2ff3530a3679348af7d598712921bb1ef9c8f12a211a8c018c83b8fe144db8` |
| `python/discopt/solver_tuning.py` | `695aeaf18700ea30965dccbddaff137da95257cd72de1ae253b5035f75d06c96` |
| `python/discopt/solvers/nlp_ipopt.py` | `80c8669cea22d4a9ae05683930d87ad94076bd1067df5a537c781b2daf248f2f` |
| `python/discopt/solvers/nlp_pounce.py` | `3b8a2cc54a324714fbc909841f75d222e247a7c5a649d53d6f5d9f163ab170a8` |
| `python/tests/test_functional_repair.py` | `e8ba2d95c35f1b828911b6cb02402d118a0d8a0f2fb83457c4692086f82601e5` |
| `python/tests/test_functional_repair_guards.py` | `109726868785d26b47569723fd3aa46259a4a183c26b52b4d1dff478112c4bb5` |
| `python/tests/test_functional_repair_singleton.py` | `923bf99d6989ebd67640cc6fbe32739ef7bd4c044fdfaee7786767900f4b14b6` |

Final approval covers implementation and mathematics before server measurement; it does not promote a default or approve future semantic successors without review.
