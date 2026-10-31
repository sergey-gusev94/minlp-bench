# Independent review: LP unused prework

Reviewer: GPT gpt-6.1-sol, independent of implementation and test authors.

Reviewed candidate: `d5fb5860f7352f14b4188de854523091c83e4589` (`feat/lp-unused-prework`), including the original implementation at `620baaff8a1e6431519fb7452e768201eaba0526` and the compatibility correction.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: **passed**. No blocking code, mathematics, test, or local qualification findings. This verdict permits the next protocol stages; it is not a performance decision.

## Compatibility correction

A later cross-feature audit found that inserting a dataclass field among existing `SolverTuning` fields changed positional constructor argument meanings. The final candidate makes only the new field keyword-only, preserving the existing positional parameter order. I reviewed the complete correction diff, independently reran the focused suite (**8 passed**), and checked the diff for whitespace errors. Production solve logic is unchanged from the original reviewed implementation. The regression verifies both the new keyword-only parameter and the original adjacent positional fields. This resolves the compatibility finding and binds approval to the final SHA above.

## Correctness and scope

The new predicate only skips the two generic primal seed blocks when the resolved solver is the default solver, the backend is HiGHS, the classified model is a pure continuous LP, and no feasibility callback is present. The existing dispatch subsequently returns `_solve_lp_highs(model, t_start, time_limit)`, which receives no `initial_point`. There is no intervening branch that consumes a skipped seed for an eligible model. The LP extraction, HiGHS options, primal and certificate checks, and callback warnings remain at their original sites.

Thus this change removes work that cannot contribute a primal point or certificate to that route. It changes no mathematical model or bound formula. Callback solves retain the seeds because they can proceed to spatial branch and bound. Native LP, QP, MILP, and explicitly selected solver routes retain their original preparation. With the switch off, short circuit evaluation reads the new tuning flag and preserves the old gates and seed behavior.

The switch uses the existing environment-backed `SolverTuning` pattern, defaults off, and respects an explicit tuning value. The exact planned setting `DISCOPT_LP_UNUSED_PREWORK=1` activates in a real `.nl` import and solve.

## Independently reproduced checks

From `/home/sgusev/worktrees/minlp-lp-unused-prework`, ran:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_lp_unused_prework.py python/tests/test_843_qubo_primal.py
```

Result: **7 passed, 1 skipped**. All seven new tests ran. The existing QUBO test module was skipped because its optional JAX dependency is unavailable; the result must not be described as a successful run of that module's QUBO regressions. The warnings concern the unavailable pytest timeout configuration and the expected callback route.

The committed tests exercise actual seed block entry; preserve every copied standard-form CSC array and scalar bit for bit; verify the optimum, primal point, bound, certificate, and node callback warning; and retain seeds on the native LP, QP, and feasibility callback routes. Their use of forced-on trivial seeds appropriately tests work that is off in the default configuration.

Independently reran both recorded off-check commands from `implementation.json`, using the baseline installed package and the candidate through `PYTHONPATH`, with deterministic mode, concurrent cross disabled, a 600 s time limit, 20-node limit, and one thread. All four records exactly match in status, objective, bound, nodes, route, and seed gate entry counts:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | --- | --- | --- |
| lp-target | optimal | -14.0 | -14.000000000015 | 0 |
| nvs01 | optimal | 12.46966882156821 | 12.469668821568018 | 5 |
| nvs02 | node_limit | null | 5.946944356773116 | 31 |
| ex4_1_1 | optimal | -7.487312364902364 | -7.487312371784307 | 3 |

The 31-node result despite a 20-node limit is shared baseline batching behavior. No time limit binds. The supplied evidence additionally contains two repetitions per arm. I verified that the baseline installation's `solver.py` and `solver_tuning.py` exactly match the frozen baseline files.

Independently reran the activation command in `implementation.json` with `DISCOPT_LP_UNUSED_PREWORK=1`: `lp-target` returns optimal, objective -14.0, bound -14.000000000015, zero nodes, the verified HiGHS LP route, and zero entries to either seed gate. This agrees with the analytic optimum `(2, 4, 0)` of the constructed target. `git diff --check` passes.

## Performance and reporting limits

No local timing claim is supported or made. Under the planned options the trivial seed remains off, and the QUBO structural gate already rejects a constrained LP immediately or rejects an unconstrained continuous LP at its first variable. The likely default benefit is therefore small, principally avoided module import and gate overhead. The archived broad LP speed gains also include convexity work already skipped in the frozen baseline; they cannot be attributed to this patch.

The structurally declared subset is appropriate and must remain fixed before a decision run. Zero original MINLPLib LP models does not establish zero activations after normalization or presolve. Synthetic activation proves the switch works, but does not prove an effect on the full benchmark. Any server improvement outside the declared route requires investigation rather than attribution to the feature. A second independent review and the remaining protocol stages are still required.
