Protocol decision: recommend **ON** after [run 40463321645](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40463321645), using the predeclared affected subset and frozen baseline. No class changes occur. The full-set SGM ratio is 0.995326 and the fifteen-instance affected ratio is 0.379884, with substantial search reduction and no lost instances.

There are no wrong results, errors, lost instances, or qualifying large slowdowns in this run. The full derivation, copied data, subset tables, noise comparison and decision reasoning are documented in [the campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1). This is a recommendation only: the measured implementation remains off by default, and this PR remains unmerged at the user's request.

The decision used `full`, 60 seconds, 48 workers, the exact candidate switch below, and otherwise default inputs. Baseline results were reused from frozen self-comparison run `40441271447`.

---

This adds a default-off complete exact search for small positive-definite integer quadratic models. Exact Fraction LDL decomposition and complete reverse-coordinate integer sphere enumeration exclude every strict improvement of an exactly feasible seed. Entire original source and witness are recaptured and verified before outward finite primal/dual publication with exact_search provenance. Any incomplete search or unsupported route declines.

Branch `feat/integer-quadratic` starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewed candidate: `be321d7d363e479be17501eb2e7cc208d78f958b`. Enable with `DISCOPT_INTEGER_QUADRATIC=1`; default is off. Mathematical derivation and source/publication guards are documented in the feature and campaign report.

The affected subset is declared before benchmarking: 1--10 scalar declared integer/binary coordinates, finite boxes in [-1e6,1e6] with nonempty integer domains, at most16 supported quadratic rows, and signed objective strictly positive definite by exact LDL. Census uses structural capture and independent exact Schur complements, no successful-seed or timing selection.

The structural census identifies all 15 instances: `nvs03`, `nvs10`, `nvs11`, `nvs12`, `nvs13`, `nvs15`, `nvs17`, `nvs18`, `nvs19`, `nvs23`, `nvs24`, `st_miqp1`, `st_test6`, `st_testgr1`, `st_testph4`. This includes resource/seed refusals and uses no solve outcomes or timing selection.

Local checks:

- `env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-quadratic/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_integer_quadratic.py -q`: 19 passed; known environment warning for unavailable pytest-timeout.
- `ruff check python/discopt/_relax/integer_quadratic.py python/tests/test_integer_quadratic.py`: passed.
- `ruff format --check python/discopt/_relax/integer_quadratic.py python/tests/test_integer_quadratic.py`: passed.
- `git diff --check`: passed.

The exact candidate option activated on `nvs18`, `nvs23`, `nvs24`: all certified optimal with zero nodes and algorithm_route integer-quadratic, exact_search bound provenance. The activation uses the same single-thread environment as the harness. These are correctness/activation checks, not local speed claims.

The off-check ran two baseline and two disabled-feature solves per instance on `nvs03`, `nvs04`, `nvs06`, `nvs08`, `nvs10`. Settings: `{"DISCOPT_DETERMINISTIC": 1, "DISCOPT_MILP_CONCURRENT_CROSS": 0, "max_nodes": 5, "threads": 1, "time_limit": 300}`. Outcome: all status,objective,bound,nodes identical across baseline twice and feature off twice. The time limit did not bind.

Two independent reviewers approved the complete mathematics and implementation at the candidate SHA, including GPT `gpt-6.1-sol`. Their receipts are `review-gpt-6.1-sol.md` and `review/review.json` in the campaign evidence. Review corrections preserve explicit solver selection and the original model's mathematical authority; SCIP additionally validates the live transformed model before publishing fixings.
