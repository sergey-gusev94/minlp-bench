Protocol decision: recommend **ON** after [run 40457775266](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40457775266), using the predeclared affected subset and frozen baseline. The targeted nvs09 solve falls from 9.93 to 0.67 seconds with zero search nodes. The full-set SGM ratio is 1.000566. The recommendation overrides the numerical default because of this clear individual benefit; a one-instance subset is not treated as a meaningful aggregate threshold.

There are no wrong results, errors, lost instances, or qualifying large slowdowns in this run. The full derivation, copied data, subset tables, noise comparison and decision reasoning are documented in [the campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1). This is a recommendation only: the measured implementation remains off by default, and this PR remains unmerged at the user's request.

The decision used `full`, 60 seconds, 48 workers, the exact candidate switch below, and otherwise default inputs. Baseline results were reused from frozen self-comparison run `40441271447`.

---

For an unconstrained common positive integer box, minimize an identical sum of univariate terms plus negative constant multiples of powers of the full coordinate product by checking its diagonal values. Jensen's inequality in the summed logarithms proves diagonal attainment; strictly separated directed intervals prove a unique original optimum. The optional route returns a conservative objective/bound pair only when the requested gap criterion accepts it. Other inputs use the existing solve path.

Branch `feat/diagonal-attainment` starts from frozen `baseline` commit `8740242d1688072bd9b444cc106a5b2370ccad86`. Candidate commit: `546f119c5b118e8566d8afc99c71b0dbf7907106`. The switch is `DISCOPT_DIAGONAL_ATTAINMENT=1`, default off; Python callers may use `SolverTuning(diagonal_attainment=True)`.

The recognizer checks every source node and rejects constrained/opaque models, mismatched templates or domains, incomplete/repeated product factors, unsupported operations, undefined domains, ties, uncertain arithmetic and exhausted budgets. Original binary64 exponents are retained exactly, including 0.2. Standard-library Decimal supplies directed elementary arithmetic and widened correctly rounded log/exp. The original model remains unchanged. The route preserves callback and explicit-engine contracts, validates options before dispatch, and retains deterministic mode's complete-solve deadline and fixed work caps. No new dependency is required.

Validation on the fresh baseline native extension:

```
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_diagonal_attainment.py python/tests/test_1244_bound_valid.py::test_an_unknown_bound_source_is_refused -q
ruff check python/discopt/_relax/diagonal_attainment.py python/tests/test_diagonal_attainment.py python/discopt/solver.py python/discopt/solver_tuning.py python/discopt/modeling/core.py
```

All 25 targeted tests passed (24 new tests and one existing bound-source vocabulary contract), ruff and `git diff --check` passed. Tests cover independent full-box enumeration, the exact 0.2 source exponent versus 1/5, domain preservation under zero multipliers, source/refusal boundaries, shared-DAG boundedness, option/callback intent and positional tuning compatibility. The baseline environment lacks pytest-timeout and prints the existing unknown-timeout-config warning.

Activation with the exact planned `cand_opts=DISCOPT_DIAGONAL_ATTAINMENT=1`:

```
DISCOPT_DIAGONAL_ATTAINMENT=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/diagonal/discopt/offcheck.py nvs09
```

Both repetitions return optimal, objective −43.1343369180353, bound −43.13433691803531, zero nodes, route `diagonal_attainment`, with all 10 original coordinates equal to 9.

The off-check uses `nvs02 nvs03 nvs09 ex2_1_1`, each twice, with `threads=1`, `deterministic=True`, `max_nodes=3`, `time_limit=600` and `DISCOPT_MILP_CONCURRENT_CROSS=0`. Baseline uses the fresh 8740242d installed package under Python -I; the candidate uses `PYTHONPATH=python` with `DISCOPT_DIAGONAL_ATTAINMENT=0`. Status, objective, bound and node count agree exactly within both repeated builds and across baseline/candidate. All terminate on work with ample time slack. Local checks make no timing claim.

Declare the affected subset before the decision run: unconstrained minimized models with 2–64 scalar declared integers on the same independent positive interval (at most 64 values), identical univariate templates, and at least one power of a complete positive coordinate product with a negative coefficient. Source census over the full MINLPLib metadata prefilter admits only `nvs09`; `gear`, `nvs04`, `nvs06` and `nvs16` refuse. The affected subset is `{nvs09}`; the full set checks recognition overhead and side effects.

Two independent reviewers, including GPT gpt-6.1-sol, approved candidate `546f119c5b118e8566d8afc99c71b0dbf7907106`; no findings remain open. The protocol decision run has completed. This PR remains unmerged at the user's request.
