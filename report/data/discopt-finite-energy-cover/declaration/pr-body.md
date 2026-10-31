This adds an optional exact route that can finish supported integer models before generic relaxation and search setup. It either proves that a separable integer energy row forces one independent assignment, optimizes a complete low-energy four-cycle cover, or enumerates a small binary balance-flow cover. It publishes an optimum only after exact original-model source, bounds, rows, objective and witness checks. After the existing routes decline, a bounded fallback tries exact midpoints of at most 32 eligible pairs of original positive diagonal resource rows. Each average is a necessary relaxation, and the existing finite-cover tests and every original row still determine authority.

- Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- Branch: `feat/finite-energy-cover`; reviewed candidate: `a6a7e1078063bbf381527bbad86020be07c19d14`.
- Candidate options: `DISCOPT_FINITE_ENERGY_COVER=1`; the branch default is **off**.
- The typed option is `SolverTuning(finite_energy_cover=True)`, appended after existing initializer fields. Off mode does not inspect optional source. Explicit engine selectors and callbacks retain their normal routes.

The exact rational capture accepts a bounded scalar quadratic source, with fixed coordinates and at most one free objective carrier. A pressure-compatible carrier equality or inequality is minimized at its exact finite endpoint. The energy and binary covers operate on the remaining integer coordinates, and every selected endpoint is checked against all original rows. The implementation retains a shared 200,000-unit work allowance, 256-bit rational limits and a 50 ms soft proof deadline; incomplete or late work falls through without publishing a point or bound. Fresh source recapture detects in-place semantic changes before publication. Existing public numerical validation remains enabled. Objectives at or beyond the shared result sentinel threshold are refused before publication, so an exact helper result cannot lose its matching bound during public result normalization.

The low-energy graph theorem uses the reviewed sufficient condition `B < min(E6, 4*E4)`. The implicit separable method enforces distinct column IDs; the general quadratic scan can stop early only at an attained, completely computed relaxation bound. The separate signed/weighted binary route enumerates at most eight binary non-tree edge variables (256 assignments) and checks all recovered flows and original rows.

Declared affected subset, before the decision run: models whose independent integer assignments admit a verified unique-energy minimum, a complete low-energy bipartite four-cycle cover, or a complete small-rank binary chord cover, with the complete source and original-model attainment guards. A source-only census of all 1,609 pinned inputs checked 749 within the 256-variable/128-row capture caps, skipped 860 outside those header caps, and found no reader errors. Exactly `ball_mk2_10` and `ball_mk2_30` were admitted. The network extensions have constructed activation evidence here; no full-library speed improvement is inferred from it.

Local validation:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_finite_energy_cover.py -q
ruff check python/discopt/_relax/finite_energy_cover.py python/tests/test_finite_energy_cover.py
ruff format --check python/discopt/_relax/finite_energy_cover.py python/tests/test_finite_energy_cover.py
git diff --check
python3 /home/sgusev/work/minlp-campaign/finite-energy-cover/discopt/check.py
```

The targeted suite passes **90 tests**; Ruff and the whitespace check pass. Pytest reports only the unavailable timeout configuration option. With the exact planned candidate option and concurrent cross disabled, all seven NL activations return the expected optimum and bound, zero nodes and `exact_search` provenance: the two original `ball_mk2` inputs give zero; constructed separable 2x2 and 12x12 inputs give -9 and -529; a signed binary triangle gives -3; two constructed opposing-resource inputs with 12/24 integers give zero through the midpoint route. These checks make no local timing claim. The midpoint examples contain only the two original rows q±=sum(x_i²)±2*sum(x_i)<=B, with B=.5/.75 and objective -sum(x_i²). Their exact average forces the origin while neither single-row minimum-gap test succeeds. The frozen baseline completes each in one node; the final feature completes with zero nodes and exact-search provenance. A linear-objective control takes an earlier public convex route and can bypass this optional hook, which remains outside the claimed activation. No redundant row is added in the final comparisons. Pair-32/pair-33, strict budget, exact large-literal averaging, full original-row filtering and shared-work/deadline tests cover the bounded fallback.

The off-check runs `alan`, `nvs03` and `prob03` in two fresh baseline processes and two fresh candidate processes per instance, with `DISCOPT_FINITE_ENERGY_COVER=0`, `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `deterministic=True`, one thread, 20 nodes and a nonbinding 300-second time limit. All four solves agree exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| alan | optimal | 2.925 | 2.9249999996590272 | 13 |
| nvs03 | optimal | 16 | 16 | 3 |
| prob03 | optimal | 10 | 9.999999999989 | 7 |

This is a Python-only change, tested with the freshly built matching pinned-baseline native extension. The local packet, scripts, inputs, census and logs are under `/home/sgusev/work/minlp-campaign/finite-energy-cover/discopt/`.

Two independent whole-feature mathematical and code reviews approve final `a6a7e107`, including the required `gpt-6.1-sol` review. `review-independent.md` covers the entire final feature. The required-model whole review in `review-gpt-6.1-sol.md`, together with its full final code/math meaning-delta supplement `review-gpt-6.1-sol-midpoint.md`, covers all routes, extraction/refactor changes, integration, tuning, source authority, resource limits and publication. The complete midpoint lemma and carrier endpoint lemma each also have two independent proof reviews. Earlier findings are fixed; no correctness finding remains in the reviewed scope.

The planned protocol decision run uses `solver=discopt`, `candidate=feat/finite-energy-cover`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_FINITE_ENERGY_COVER=1`, with all other workflow defaults, no base options and no `fresh_base`. Its results and the feature decision will be documented in the minlp-bench report. This PR must remain unmerged as requested.

