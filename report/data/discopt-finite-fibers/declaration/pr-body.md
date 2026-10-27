Adds an optional exact root method for finite product images and constrained rational fibers. It can complete small integer polynomial models before ordinary search, including private binary/copy encodings of ratio objectives. The default is off; unsupported or unfinished work follows the ordinary solver route.

Every source coefficient is its exact stored binary64 rational. A complete product-image search uses sorted distinct images and exact quadratic nearest-value queries instead of a Cartesian product. The constrained method covers every finite integer core assignment or quadratic fiber, preserves original denominator holes, and permits continuous coordinates only when exact affine equalities force a unique rational lift. Private projection belongs only to the image proof; after any image refusal, generic fibers restart from the original source. Publication requires a complete proof, an exactly representable original feasible witness, independent original numerical verification, an unchanged source snapshot, outward objective/bound conversion and the requested gap. No partial bound or infeasibility result is published. Work, source size, exact arithmetic and common-denominator growth are bounded.

- Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- Branch: `feat/finite-fibers`, created from that baseline.
- Reviewed candidate: `dc4d20007c040d7a93cf1a84fdac92c63e50f671`.
- Switch and exact planned `cand_opts`: `DISCOPT_FINITE_FIBERS=1`; default off.
- With the switch off, the feature module stays unimported and its source/proof code does not run.
- Explicit solver families other than `bb`, explicit MILP engines, `nlp_bb=True`, decomposition, callbacks, tree options and residual solver keyword options retain their ordinary handling. The normal NLP subsolver choice does not require a subsolve after a complete exact root proof.

The affected subset is declared before the decision run: all 177 pinned MINLPLib `full` instances with metadata `nvars <= 40`, `ncons <= 32` and `nbinvars + nintvars >= 1`. This is a conservative structural superset, including additional source/resource refusals and recognition overhead. It is independent of solver outcomes or observed speed. The complete list is preserved as `finite-fibers/discopt/affected.txt` in the campaign evidence and will accompany the report's declaration data. The full-set view remains necessary for side effects outside this subset.

Local checks passed, using the fresh baseline wheel/native extension and candidate Python source:

```sh
cd /home/sgusev/worktrees/minlp-discopt-finite-fibers
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_finite_fibers.py -q
ruff check python/discopt/solvers/finite_fibers.py python/tests/test_finite_fibers.py python/discopt/solver.py python/discopt/modeling/core.py
ruff format --check python/discopt/solvers/finite_fibers.py python/tests/test_finite_fibers.py
git diff --check
```

All 28 committed test cases pass. These include 1,500 exact quadratic feasible-set comparisons, 50 constrained quadratic min/max comparisons and 40 signed product-image comparisons against independently enumerated original formulas. Other cases cover private decoding and coupling, retained denominator domains, unique/underdetermined rational lifts, arithmetic growth, shared DAGs, lazy off behavior, callbacks and nonrepresentable witnesses. Ruff and diff checks pass. The pytest environment emits one configuration warning because its timeout plugin is absent.

Activation used the exact planned option:

```sh
DISCOPT_FINITE_FIBERS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-finite-fibers/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/finite-fibers/discopt/activate.py
```

All ten public solves activate and return optimal results with valid certified `exact_search` bounds and zero B&B nodes: `nvs03`, `nvs04`, `nvs10`, `nvs11`, `nvs12`, `nvs15`, `nvs16`, `gear`, `gear2`, `gear3`. The helper uses `time_limit=60` and `threads=1`. `st_e40` completes its internal rational proof but safely refuses publication because its continuous witness is not exactly binary64 representable.

The deterministic off-check command was:

```sh
python3 /home/sgusev/work/minlp-campaign/finite-fibers/discopt/run_checks.py
```

It solves `nvs03`, `nvs04` and `gear` twice per build with the switch unset, `deterministic=True`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=3`, `threads=1` and a nonbinding 600-second limit. Status, objective, bound and node count match exactly within and between builds. These local checks support correctness and activation, not speed claims.

Two independent reviewers approved the exact final candidate: GPT `gpt-6.1-sol` and a separate whole-feature reviewer. Both reviewed the source capture, derivations, complete-search/witness authority, publication and resource boundaries. Their receipts bind `dc4d20007c040d7a93cf1a84fdac92c63e50f671`; independent extra original-grid, Laurent/triangular and publication/selector checks pass. Initial decoder-domain, repeated-owner and common-denominator resource findings were fixed and re-reviewed before approval.

The protocol decision run, data preservation and performance decision remain pending. Expected workflow inputs are `solver=discopt`, `candidate=feat/finite-fibers`, `base=baseline`, `set=full`, `time_limit=60`, and `cand_opts=DISCOPT_FINITE_FIBERS=1`, with all other inputs left at their defaults and no `fresh_base`.

Keep this pull request unmerged, as requested by the user. No local timing measurement is used as evidence of solver speed.

