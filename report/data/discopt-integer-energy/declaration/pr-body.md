This adds a default-off exact presolve pass for impossible integer quadratic rows. It decomposes cross terms into nonnegative graph squares and computes the remaining separable integer minima with rational arithmetic. A complete lower certificate above the feasibility threshold proves infeasibility; unsupported expressions and exhausted work budgets leave the ordinary solve in place. This does not change OBBT or dual-certificate reuse.

The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewed candidate: `79313220d892c26cfb467429cd772c05d915a4e5`. Enable with `DISCOPT_INTEGER_ENERGY=1`; default is off. The hook preserves existing option validation, explicit solver selection, callbacks, and positional `SolverTuning` arguments.

The affected subset is declared before benchmarking: globally imposed integer quadratic rows whose graph-square residual is convex and whose exact separable integer minimum exceeds `1e-6`. The known full-set instances are `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`, `ball_mk4_05`, `ball_mk4_10`, and `ball_mk4_15`. Selection uses source structure and an exact certificate, not observed timing. `ball_mk4_15` lacks a reference feasible value; its existing infeasibility classification is unverified.

Local validation:

- `PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_integer_energy.py -q`: 33 passed. Ruff and `git diff --check` passed.
- `python3 /home/sgusev/work/minlp-campaign/integer-energy/discopt/check.py`: the exact candidate option activated on all six target NL models, returning certified infeasibility with zero nodes.
- The same script ran two fresh baseline and two feature-off processes for each of `alan`, `nvs03`, and `prob03`, using deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=20`, and a nonbinding 300-second limit. Status, objective, bound, and node count matched exactly in all four solves of each model. These checks support no timing claim.
- Two independent reviewers checked the whole derivation and implementation, including GPT `gpt-6.1-sol`. Review found and corrected rational-work allocation gaps, positional argument compatibility, and explicit-route guards. Final receipts are retained with the campaign report.

Planned protocol decision run: `solver=discopt`, `candidate=feat/integer-energy`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_INTEGER_ENERGY=1`; all other inputs default, with stored base results reused. The report will record the run, all affected instances, correctness investigations, losses, and the resulting recommendation. This PR must remain unmerged at the user's request.

