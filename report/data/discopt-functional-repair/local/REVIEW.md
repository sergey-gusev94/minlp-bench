# Verified completion of unique primal repairs

Implementation: discopt branch `feat/functional-repair`, created from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Current commit `6bdece656942eb755e4657dfc6ae60424de5ac58`. The single opt-in is `DISCOPT_FUNCTIONAL_REPAIR=1` (`SolverTuning.functional_repair`, default false). The exact planned `cand_opts` string is `DISCOPT_FUNCTIONAL_REPAIR=1`.

## Derivation

Consider one primal repair after its existing integer rounding and fixing. Let z denote all independent pre-lift coordinates and let z=zbar be their finite fixed values. Suppose the factorable lifter introduced scalar coordinates with definitions

w_j = h_j(z, w_1, ..., w_{j-1}), j=1,...,k.

Assume each h_j is a single-valued real function defined and finite at its supplied arguments. Induction determines w_1, then w_2, and so on. Thus at most one point satisfies all these definitions and the fixed independent coordinates. Additional bounds and constraints can reject this point; they cannot create another point satisfying the definitions. When k=0 and the whole repair box consists of finite singletons, the same argument applies without any definitions. A nonintegral fixed integer coordinate does not qualify, even if it lies inside an integrality tolerance.

If the determined point passes every required numerical check, a local NLP optimizer has no additional degree of freedom to optimize. Direct evaluation can therefore replace this *primal* repair attempt. If construction or any check fails, the implementation runs the original NLP repair. A failure never proves infeasibility. A successful evaluation supplies no node lower bound, global optimality claim, variable reduction or pruning certificate.

This derivation concerns exact real functional definitions. The implementation evaluates floating-point proposals and verifies them numerically. It does not turn floating-point function evaluation into an exact-real certificate. The surrounding branch-and-bound solver retains all authority for global conclusions.

## Owning code and checks

`factorable_reform._Lifter` records its original monomial, general-expression and fractional-power definitions with their owning equality rows, only when the switch is enabled. It records nothing for a source model with an independent free continuous coordinate. Metadata is attached only to a successful fresh reformulation.

The new helper `functional_repair.py` checks variable identity, order, shape and type; owning row identity, equality sense and zero right hand side; and unchanged definition and row expression structure. Its iterative flat DAG fingerprints have child indices and memoize shared nodes. Revalidation does not recursively expand shared paths. Cycles, unsupported nodes and unknown source coordinates cause refusal. Dependencies on an indexed variable conservatively require that whole variable block to be known.

The closed expression grammar contains constants, live parameters, variables, supported indices, binary and unary arithmetic, matrix multiplication, sums and the pure unary elementary functions named explicitly in `_FUNCTIONS`. Custom and external definition nodes are excluded. Limits are 512 scalar variables, 512 definitions, 1,024 constraint groups, and 10,000 nodes/constant-or-parameter scalar values per inspected expression. These are size limits, not a hard wall-time bound. Source verification may inspect other source rows through the existing evaluator. Completion receives no hard wall-time budget; the existing max_wall_time option applies only to the fallback NLP, whose enforcement is itself cooperative.

The helper runs inside `subnlp`'s existing saved-bounds context after the existing fixing mask and integer-only row checks. It preserves custom, wrapped and publicly replaced backends by admitting only immutable original callable identities for the built-in POUNCE and Ipopt adapters. Existing option preparation and time-budget type comparison run before the optional helper, preserving their validation errors and ordinary fallback calls. Successful completion does not invoke the optimizer or its internal option processing. The new tuning field is appended after the old fields, preserving positional construction.

After reconstruction, it checks the existing strict heuristic rows, integrality, the full current lifted point verifier and a fresh point verifier on the *pre-factorable-lift source model*. It also checks finite normalized objective agreement at relative tolerance 1e-9 with unit absolute scale floor. The pre-lift source can already contain earlier owning reformulations. The helper does not independently validate the raw NL model across earlier transformations; the outer `Model.solve` original-model verification and objective reconciliation remain in place.

All exceptional unsupported/domain/size cases covered by the helper retain the original NLP fallback. The feature does not alter model bounds outside the existing saved-bounds scope. With the switch off, the feature does not record definitions, build fingerprints, evaluate points or bypass any backend.

## Tests actually run

Matching native extension: freshly built baseline wheel in `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv`; Python-only candidate package imported from the isolated worktree. Candidate extension symlink points to the exact baseline extension. No native source changes.

Command:

```
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_functional_repair.py python/tests/test_functional_repair_guards.py python/tests/test_functional_repair_singleton.py python/tests/test_subnlp_integer_row_refutation.py
```

48 passed. The existing pytest configuration names a timeout option, but this local environment lacks the timeout plugin, producing one configuration warning. No test failed or skipped. The three feature files contain independent guard and singleton tests authored by two other agents, alongside the author's direct-completion tests. `ruff check`, `ruff format --check` on the new helper/test files, and `git diff --check` passed.

The tests cover nested auxiliary completion, default-off and explicit-zero behavior, typed override, positional tuning compatibility, preservation of invalid option/time-budget errors, both original built-in backends, custom/wrapped/replaced backends, vector singleton feasibility, declared logic, bound restoration, free continuous refusal, changed/removed definitions and layouts, parameter changes, source objective disagreement, nonfinite evaluations, maximization, nonintegral singleton refusal, shared DAG revalidation and cycle refusal. Existing integer-row refutation contracts still pass.

## Local activation with the exact planned option

`check_instance.py` has a `harness` mode that calls exactly `Model.solve(time_limit=60, threads=1)`. Neither deterministic mode nor a node cap is imposed in these target checks. The only feature option is `DISCOPT_FUNCTIONAL_REPAIR=1`; `DISCOPT_MILP_CONCURRENT_CROSS=0` and single-thread dependency environment match the harness. Tasks ran on CPU 11 at nice 15. The DEBUG handler counts only actual successful helper records and does not replace any backend or feature function.

```
for n in nvs06 nvs09; do
  env PYTHONPATH=/home/sgusev/worktrees/minlp-functional-repair/python DISCOPT_FUNCTIONAL_REPAIR=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RUST_LOG=error taskset -c 11 nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/functional-repair/check_instance.py /home/sgusev/minlp-bench-data/minlplib/nl/$n.nl /home/sgusev/work/minlp-campaign/functional-repair/$n-harness-on.json harness
done
```

| Instance | Status | Objective | Bound | Nodes | Completed repairs |
| --- | --- | ---: | ---: | ---: | ---: |
| nvs06 | optimal | 1.7703124999998692 | 1.7703124999998692 | 5 | 46 |
| nvs09 | optimal | -43.13433691801566 | -43.134336918036695 | 5 | 128 |

These objectives agree with the MINLPLib reference within the harness tolerance. Local runs support no timing claims. Earlier diagnostic target checks with deterministic mode and a 20-node cap are retained separately as `*-on.json`; they are not speed measurements. nvs16 there returned a feasible point at a node limit and is not counted as an optimum.

## Feature-off check

The baseline and candidate with `DISCOPT_FUNCTIONAL_REPAIR=0` each solved nvs06, nvs09 and nvs16 twice, using `Model.solve(time_limit=600,max_nodes=1,threads=1,deterministic=True)` and `DISCOPT_MILP_CONCURRENT_CROSS=0`. This is 12 completed solves. Every instance reproduced within each build and between builds with identical status, objective, bound and nodes. Actual node count was 3 in each case because the existing solver processes a node batch before stopping.

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs06 | feasible | 1.7703124999998692 | 1.3000150498906848 | 3 |
| nvs09 | feasible | -37.894799641495474 | -53.676905566460306 | 3 |
| nvs16 | feasible | 0.7031250000002327 | -641579762536.4432 | 3 |

The baseline used the fresh wheel with Python `-I`; the candidate used its own Python source with the matching extension. The script and every JSON record are retained. `off-check.json` programmatically verifies all four records per instance match. The existing nvs09 objective-reconciliation warning appears identically in both arms. An initial attempted nvs23 baseline check was canceled before returning a result because its root route was too expensive for this local off-check; it is not evidence and is not in the comparison.

## Prospective affected subset

`affected.txt` names every member of `sets/full.txt` whose frozen MINLPLib metadata has nvars <=512, ncons <=1024, and nbinvars+nintvars >0: **647 instances**. This broad structural subset is fixed before the server run. It is deliberately broader than the instances on which a particular primal route invokes the feature. `pure-integer-focus.txt` is the prespecified subgroup with ncontvars=0: **112 instances**. These declarations use source size/types rather than observed improvements or activation outcomes. Later transformations may change sizes and fix coordinates; the `full` view must retain effects outside these expected-focus groups.

## Review correction

The first implementation e6307ba91bedaa2673766fa58e4a20b440333af8 bypassed existing option preparation on a successful shortcut. An independent reviewer showed that malformed nlp_options or time_budget could then be accepted with the feature on. Commit 6bdece656942eb755e4657dfc6ae60424de5ac58 moves the original cheap preparation before completion. Four regression cases cover both switch states and saved-bound restoration. The complete targeted suite now passes 48 tests. Final harness-equivalent activation records are retained as `*-harness-on-final.json`; earlier records remain unchanged. This correction leaves the feature-off algorithm and valid-option computations unchanged.

## Remaining work

Two independent whole-feature reviews, including GPT gpt-6.1-sol, must precede publication of the decision run. Root owns PR publication, the one full60s benchmark, copied artifacts, the report chapter and decision. No PR has been opened and no branch pushed by this author. No pull request is to be merged.
