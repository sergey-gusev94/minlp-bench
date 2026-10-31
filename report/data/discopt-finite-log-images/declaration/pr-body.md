Add an optional finite-image route for small scalar integer models with affine constraints and an affine objective plus weighted logarithms of affine arguments. Exact image selectors remove strict-domain holes from the discrete search. Directed table costs underestimate the original objective, and an independently validated LP bound can finish a solve at the root. Unsupported sources retain the ordinary route. This is a fresh implementation and derivation of the October 25 finite-image log and integer-domain lattice ideas in `minlp-notes/solver_improvements`; no archived code or speed result is reused.

Branch `feat/finite-log-images` starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Final candidate: `fb07c4b8fa65517722616e3d56b06ec6d22518a8`. Exact planned `cand_opts`: `DISCOPT_FINITE_LOG_IMAGES=1`. The switch is off by default, and disabled mode reads only the switch without importing the feature module. No baseline tag moves.

All source binary64 values are interpreted exactly as rationals. For each affine log argument, exact finite convolution gives its reachable integer-box image. Binary selectors choose one positive image value, with an exact integer equation linking the choice to the original variables. Both operands are inspected before zero multiplication or zero-power simplification, preserving hidden log and divisor domains. Logarithms use directed Decimal argument conversion and outward neighbors of correctly rounded logarithms. Signed weights reverse interval endpoints when required. Table costs and centered differences round down; exact power-of-two scaling restores the common source/table constant exactly.

HiGHS LP multipliers are suggestions only. Exact rational evaluation of the boxed Lagrangian residual gives the global lower bound for any finite multiplier suggestions, including incomplete or inaccurate suggestions. Native MILP bounds, optimality claims and infeasibility claims provide no certificate authority; MILP supplies candidate points only. An optional fully completed original-box enumeration of at most 256 points supplies a second certificate. Every incumbent satisfies exact original affine rows and strict domains. A directed original objective interval must close the requested gap against the downward-published validated bound before optimality is reported. The original float64 evaluator must also reproduce that value within the requested accuracy. Selector duals and KKT fields are not published as original diagnostics.

Admission is deliberately narrow: 1–32 scalar declared integer/binary variables, finite integral box width at most 16, at most 256 normalized affine rows, at most 16 affine logarithms, 64 image values per log and 256 total positive selectors, and at least one image crossing the strict log domain. Source traversal has memoization, visit/depth/rational-size caps and deadline checks. Native affine coefficients and links must be exactly representable, and nonzero native objective coefficient magnitude ratio must not exceed one million. Explicit solver/backend choices, NLP-BB, callbacks, custom NLP options, warm starts, decompositions and thread counts other than one retain their existing routes. The caller's complete solve deadline is shared throughout.

Validation commands, from `/home/sgusev/worktrees/minlp-discopt-finite-log`:

```sh
ruff check python/discopt/_relax/finite_log_images.py python/tests/test_finite_log_images.py --output-format concise
PYTHONPATH=python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_finite_log_images.py -q
git diff --check
```

All 32 tests pass; ruff and whitespace checks pass. The baseline environment emits its existing unknown pytest `timeout` configuration warning. Tests cover signed and tiny-scale log intervals, exact finite images, hidden domains, refusal contracts, shared DAGs, route validation, exact rows and original publication, arbitrary or interrupted LP dual suggestions, complete infeasibility coverage, and strict-zero/default-gap cancellation regressions. Those regressions established why native MIP bounds cannot be used as mathematical authority.

Exact-option activation through actual exported and re-read `.nl` sources:

```sh
PYTHONPATH=python DISCOPT_FINITE_LOG_IMAGES=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/finite-log/discopt/activate.py
```

For eight binary variables and `s=sum(x)`, both `s-3*log(s-1.5)` and `s-4*log(2^-60*(s-1.5))` activate one table with seven selectors and finish optimal at zero tree nodes. Objective/bound pairs are `1.241711094513896 / 1.2417110945138958` and `166.33901374728177 / 166.33901374728177`. Independent enumeration of the seven possible positive arguments verifies the answers. These checks make no timing claim.

The off-check command is `python3 /home/sgusev/work/minlp-campaign/finite-log/discopt/run_offcheck.py`. `chance`, `nvs03` and `prob03` each run twice on the frozen baseline and twice on the disabled candidate with `DISCOPT_MILP_CONCURRENT_CROSS=0`, deterministic mode, one thread, `max_nodes=20` and nonbinding `time_limit=600`. Required status/objective/bound/node tuples are identical within and between builds: `chance` optimal, `29.894378166613393 / 29.89437815425806`, 0 nodes; `nvs03` optimal, `16 / 16`, 3 nodes; `prob03` optimal, `10 / 9.999999999989`, 7 nodes.

Declare the affected subset before the decision run by the source admission contract above. A census of all 1609 frozen `full` names skips 1155 by header dimensions, loads and checks 454 sources, and finds **zero admissions and zero errors**. Thus `affected.txt` is empty. The synthetic application scope is demonstrated; current official-library coverage is absent. A full decision run measures overhead and side effects, without an expected affected-instance gain. Census command:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/finite-log/discopt/scan.py
```

Two independent whole-code and mathematical reviewers approved the final commit: GPT gpt-6.1-sol (`review-gpt-6.1-sol.md`) and the independent second reviewer (`review-independent.md`). They reran committed tests, checked independent high-precision original-model oracles and arbitrary signed-dual residual bounds, and replayed the cancellation regressions. Final proof: `derivation.md`, SHA-256 `80e72233babc674bbadae7984ead69f92140c5b21a7771e982576b43cd1dc9ee`. The full local packet is `/home/sgusev/work/minlp-campaign/finite-log/discopt/`.

Publication and the protocol decision run are pending. Planned workflow inputs are solver `discopt`, candidate `feat/finite-log-images`, base `baseline`, set `full`, 60 seconds, `cand_opts=DISCOPT_FINITE_LOG_IMAGES=1`, and all other defaults; stored baseline results remain unchanged. There is no local performance claim. This PR must remain unmerged at the user's request.

