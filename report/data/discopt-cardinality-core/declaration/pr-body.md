This adds a default-off exact solver for a quadratic objective on one complete binary cardinality slice. It subtracts an exact weak-sum term, finds a bounded residual vertex cover, enumerates the core and selects the remaining coordinates by exact top-k sorting. The full original model and attainer are checked before returning an exact-search result; unsupported syntax, additional model semantics and exhausted budgets retain the ordinary solver.

Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. Branch: `feat/cardinality-core`. Measured candidate: `3971fe7e6cdda65d3edc451833fb1c47df9b0fba`. Planned options: `DISCOPT_CARDINALITY_CORE=1`; default off. No native extension change.

The prospective affected subset is the complete MINLPLib cohort with 2–120 declared binaries, no continuous variables, one full cardinality equality and a quadratic objective: `cardqp_iqp`. Keep this member in the affected table although its exact coefficients have no bounded residual cover under the source proposals. Other eligible representations remain visible in the full-set comparison. No official activation or historical speedup is claimed.

Validation:
- `env PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_cardinality_core.py -q`: 26 passed, including 260 exhaustive original quadratic/count checks.
- `ruff check` and `ruff format --check` on the new module and test, plus `git diff --check`: passed.
- `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/cardinality-core/discopt/checks.py`: exact planned options activate on constructed `core20`, `core32`, `core50`, with expected original objectives -23, -55, 115 and zero nodes. This supports activation and correctness, not timing.
- The same command compares baseline and feature-off twice each on `nvs03`, `nvs06`, `cardqp_iqp`. `DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0`, numeric threads1, `max_nodes=3`, nonbinding `time_limit=3600`: status, objective, bound and nodes match in all 12 solves.
- Two independent complete mathematical/code reviews accepted this commit, including GPT gpt-6.1-sol. The first ran 48 additional brute comparisons plus 8 sign/carrier/source cases; GPT gpt-6.1-sol ran 64 independent complete source models against an exhaustive oracle. The full 60-second protocol decision run remains pending.

Mathematics and bounds: `docs/dev/cardinality-core.md`. Recognition covers every expression operand, complete original domains and rows; recaptures source identity and exact polynomials after optimization; refuses callbacks, explicit warm starts/tuning and unsupported routes; and requires exactly representable output. No model state is changed.

No merge is requested by this campaign.

