Protocol decision: recommend **OFF** after [run 40456908790](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40456908790), using the predeclared affected subset and frozen baseline. The six-instance affected SGM ratio is 0.975961, exactly the same change observed for these six instances in the unchanged-baseline self-comparison. The run demonstrates no additional completion or speed benefit beyond that observed variation.

There are no wrong results, errors, lost instances, or qualifying large slowdowns in this run. The full derivation, copied data, subset tables, noise comparison and decision reasoning are documented in [the campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1). This is a recommendation only: the measured implementation remains off by default, and this PR remains unmerged at the user's request.

The decision used `full`, 60 seconds, 48 workers, the exact candidate switch below, and otherwise default inputs. Baseline results were reused from frozen self-comparison run `40441271447`.

---

This adds a default-off exact presolve pass for impossible integer quadratic rows. It decomposes cross terms into nonnegative graph squares and computes the remaining separable integer minima with rational arithmetic. A complete lower certificate above the feasibility threshold proves infeasibility; unsupported expressions and exhausted work budgets leave the ordinary solve in place. This does not change OBBT or dual-certificate reuse.

The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewed candidate: `79313220d892c26cfb467429cd772c05d915a4e5`. Enable with `DISCOPT_INTEGER_ENERGY=1`; default is off. The hook preserves existing option validation, explicit solver selection, callbacks, and positional `SolverTuning` arguments.

The affected subset is declared before benchmarking: globally imposed integer quadratic rows whose graph-square residual is convex and whose exact separable integer minimum exceeds `1e-6`. The known full-set instances are `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`, `ball_mk4_05`, `ball_mk4_10`, and `ball_mk4_15`. Selection uses source structure and an exact certificate, not observed timing. `ball_mk4_15` lacks a reference feasible value; its existing infeasibility classification is unverified.

Local validation:

- `PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_integer_energy.py -q`: 33 passed. Ruff and `git diff --check` passed.
- `python3 /home/sgusev/work/minlp-campaign/integer-energy/discopt/check.py`: the exact candidate option activated on all six target NL models, returning certified infeasibility with zero nodes.
- The same script ran two fresh baseline and two feature-off processes for each of `alan`, `nvs03`, and `prob03`, using deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=20`, and a nonbinding 300-second limit. Status, objective, bound, and node count matched exactly in all four solves of each model. These checks support no timing claim.
- Two independent reviewers checked the whole derivation and implementation, including GPT `gpt-6.1-sol`. Review found and corrected rational-work allocation gaps, positional argument compatibility, and explicit-route guards. Final receipts are retained with the campaign report.
