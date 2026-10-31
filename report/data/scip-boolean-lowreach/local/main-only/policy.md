# Main-instance deployment policy

The revision `96437b4f9dcb5e05418536c51bac909112791655` changes only where Boolean quotient optimization may run. It follows measured revision `b056113e71052358c3950b30ba12d7ac83f466c3` on the same `feat/boolean-lowreach` branch, from frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

The exact kernel, source grammar, row and objective authority, arithmetic, work/storage limits, attainer checks and carrier-bound publication are unchanged. The production delta is seven lines in `presol_booleanlowreach.cpp`; the other changed file adds one regression fixture. This is a bounded deployment policy, not a correction of a demonstrated wrong answer in b056 or a claim to have identified the causes of its three borderline benchmark losses.

## Scope rule and API contract

The callback still returns immediately when its enabled switch is false. Only after that read, it now returns without source construction, DP or publication if either:

- its private `copied` field is true; or
- the public `SCIPgetSubscipDepth(scip)` is positive.

Normal plugin inclusion initializes the private field to false. The existing presolver COPY callback includes the new target plugin and sets its field to true. The field is not a SCIP parameter. Consequently standard copying of `presolving/booleanlowreach/enabled=TRUE` cannot clear the ownership field and re-enable optimization in that copied plugin.

SCIP's public copy APIs copy plugins before parameter settings and problem data. The pinned implementation of `copyProb` creates the target's statistics and sets its sub-SCIP depth to the source depth plus one. This second guard also covers a target whose plugins were installed independently and whose problem is subsequently copied with the public problem/variable/constraint APIs. The getter is legal during the presolving callback. Neither guard uses an instance name or inspects a model expression.

The private marker additionally covers plugin-only copy constructions followed by `SCIPcopyParamSettings` and `SCIPcreateProbBasic`, whose public depth can remain zero. Its ownership persists for that plugin instance. A fresh, independently created SCIP instance at depth zero with an independently included plugin remains a main instance. No claim is made to identify an external manual clone that uses neither SCIP's plugin-copy callbacks nor its depth metadata.

This scope has one purpose: run the complete optional optimization at main presolve, while excluding copied or explicitly marked auxiliary instances from its source/DP/publication work. The Boolean parameter stays enabled in the copied instances; their scope guard is decisive. The disabled route remains the same first return as before this revision.

## Regression fixture

The new committed `copied_eligible_models_do_not_run_even_with_enabled_parameter` test creates an otherwise eligible two-bit source with objective polynomial `-3*x-3*y+6*x*y` and one continuous epigraph carrier. Its exact optimum is -3. It exercises three distinct public routes:

1. Full `SCIPcopyOrig`: plugin copying, parameter copying and problem copying, with depth one.
2. Plugin-only `SCIPcopyPlugins`, then `SCIPcopyParamSettings`, then construction of the same eligible problem with `SCIPcreateProbBasic`. Its depth is zero, so the private copy marker is necessary.
3. Independently loaded default plugins, then copied parameters and `SCIPcopyOrigProb`, `SCIPcopyOrigVars`, and `SCIPcopyOrigConss`. No Boolean COPY callback runs, but the copied problem has depth one, so the public depth guard is necessary.

All three have an enabled Boolean parameter, three original variables and one original constraint. With all other presolvers and heuristics disabled and a zero-node limit, each publishes no Boolean bound and no incumbent. The original depth-zero instance still activates, tightens the carrier and stores objective -3 at zero nodes. The fixture frees all memory.

The pinned library's full `SCIPcopyOrig` cannot be applied to a target that already includes all default plugins: duplicate constraint-handler inclusion fails. The fixture therefore uses the supported low-level problem-copy APIs for the independently installed-plugin route. That initial test-construction failure is retained in `tests-first.log`; it is not a new solver or feature defect.

## Local qualification and review

Both matching CTest targets pass: four core groups and twelve native integration groups. The exact core is unchanged. The new integration fixture also passes against the frozen baseline's Debug library with the revised plugin compiled as C++11; this separate check adapts default registration in the test driver and is not a fresh Debug solver rebuild.

The three main-instance NL targets still activate with the exact planned option `presolving/booleanlowreach/enabled=TRUE` and a clean `96437b4f9d` binary marker:

| Target | Objective / bound | Nodes | LP iterations |
| --- | ---: | ---: | ---: |
| autocorr_bern20-05 | -416 / -416 | 0 | 0 |
| autocorr_bern25-06 | -960 / -960 | 0 | 0 |
| autocorr_bern30-08 | -2952 / -2952 | 0 | 0 |

Four off-check models are each solved twice with the frozen baseline and twice with the revised candidate disabled. All status, objective, bound and node tuples agree, as do calls and iterations in every LP-table row. The main LP-iteration totals are 13, 172, 29 and 15064 for nvs03, nvs06, autocorr_bern20-03 and autocorr_bern25-06 respectively. The last model stops at the fixed 50-node limit; the others are optimal at one node. `qualification/local-results.json` and `qualification/lp-counts-check.json` retain all commands and results. BLAS, OMP, MKL and BLIS thread counts are explicitly one; SCIP LP and parallel thread counts are one, and the nonbinding time limit is 3600 seconds. No local timing or speedup claim is made.

Fresh reviews cover the deployment scope and the complete code delta while retaining the earlier exact kernel/source proofs. They do not withdraw the old b056 approval or reinterpret its measured outcomes. Exact final receipts and hashes are in the current manifest. Root, rather than the feature author, controls the PR-head update and the one repeat full-set decision run.

## First measurement and repeat rationale

Run `40526279754` remains retained and used as the first measurement of b056. It is not marked superseded before a new decision exists. It measured 796 to 809 solved instances overall, and 14 to 29 in the predeclared 55-member cohort. All fifteen clear cohort gains and all three borderline non-cohort losses remain in the data and report. The extra p_ball gain is also borderline. The full and cohort shifted-mean ratios are approximately 0.952094 and 0.239469 respectively. Five known wrong classifications and seven errors are unchanged between arms.

The separate investigation records identical incumbents in the four borderline flips and substantial crude-oil node differences. The main first-call census proves immediate constraint-count refusal in those main problems. It cannot observe later copied heuristic sub-SCIPs, so it does not establish whole-solve absence of Boolean work or the exact loss cause. The new policy removes this unobserved deployment scope whether or not it contributed to those outcomes. A repeat run is needed because it measures a different bounded deployment policy, not because the first data are discarded or a wrong result was found.

The same 55-member structural declaration is retained without outcome-based additions or removals. It now explicitly describes expected main-instance behavior. The repeat uses full set, 60 seconds, stored frozen baseline reuse, the same exact option and all other protocol defaults. No new default recommendation is made before that measurement. No merge or default flip is authorized.
