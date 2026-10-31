Protocol recommendation: **OFF**, overriding the mechanical numerical ON default. Two short targets save 0.75 CSV seconds in total, while full-set timing is neutral/slower and adverse limited-solve quality/overruns remain unresolved. The useful method stays behind its disabled switch; this PR remains open and unmerged.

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

## Protocol decision: OFF, overriding the mechanical numerical default

The accepted recommendation is **OFF**, explicitly overriding the numerical default ON. The [decision run 40584616452](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40584616452) measured the exact reviewed head above using `solver=discopt`, `candidate=feat/finite-energy-cover`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_FINITE_ENERGY_COVER=1`, and all other defaults: 48 workers, no base options and no `fresh_base`. Frozen baseline 40441271447 was reused with identical base CSV fields.

Both declared targets have a real narrow benefit, with objective zero and zero nodes in both arms:

| Instance | Baseline seconds | Candidate seconds |
| --- | ---: | ---: |
| `ball_mk2_10` | 1.07 | 0.67 |
| `ball_mk2_30` | 1.07 | 0.72 |

The total saving is 0.75 CSV seconds. With only two already short cases, their individual rows and absolute savings carry the judgment; the 0.649360 two-row SGM summary is not general solver-speed evidence. Full/common-finished ratios 1.000619/1.001950 are neutral/slightly slower. All 1,609 completion classes are unchanged, with no wrong result, error, completion loss, process anomaly or strict actual-wall slowdown exceeding both 2x and 5 seconds.

Limited-solve quality and overruns still matter. Seven incumbent outcomes worsen (`arki0015`, `autocorr_bern30-30`, `cesam2cent`, `knp4-24`, `ringpack_20_3`, `rocket400`, `watertreatnd_flow`), including three disappearances. Fifty bounds weaken, including two lost finite bounds. The substantial `watertreatnd_flow` disappearance and all reference context remain recorded; favorable means do not erase these losses. Their causes are not established or dismissed as noise.

Actual wall increases above five seconds remain visible even when the strict 2x-and-5-second threshold is not crossed:

| Instance | Baseline actual seconds | Candidate actual seconds |
| --- | ---: | ---: |
| `super3t` | 60.661 | 75.400 |
| `rsyn0810m04m` | 60.618 | 71.126 |
| `oil` | 60.609 | 69.474 |
| `crudeoil_li03` | 60.711 | 66.526 |

The bounded owning-path assessment found no simple justified material improvement: early layout guards already exist, and available telemetry cannot isolate import, capture or refusal cost. It identified no correctness defect or justified policy variant/extra experiment. Root accepts retaining the mathematically valid method behind its switch, but these modest demonstrated savings and unresolved costs do not support default-on.

Root independently checked exact metadata, baseline identity and bound raw/source audits. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1), organized by mathematical topic, retains both useful cases and every adverse outcome. No broad, uniform-quality or combined-feature claim is made. No new source change or run is authorized. Keep this PR open and **unmerged**, with its switch disabled by default; baseline tags, caches and noise references remain unchanged.
