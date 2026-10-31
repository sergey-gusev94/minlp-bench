# Discopt binary interaction-count forest feature

Implementation complete at `a153e65970b4efbbc4879a59fcd1a76bfe98cc06`, branch `feat/binary-count-forest`, worktree `/home/sgusev/worktrees/minlp-discopt-binary-count-forest`, frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Nothing has been pushed, published, run on the server, or merged by this author.

Enable with `DISCOPT_BINARY_COUNT_FOREST=1`. Default off. Entire derivation, source grammar, count equivalence, forest induction and publication limits are committed in `docs/dev/binary-count-forest.md`.

## Theory and implementation

For signed binary quadratic objective c+sum a_i*x_i+sum q_ij*x_i*x_j, vertices with matching interactions to every other vertex form interaction types. Their unary coefficients need not match. Sorting those costs yields prefix P_g(k); uniform internal weight w_gg contributes w_gg*k*(k-1)/2 and uniform cross weight w_gh contributes w_gh*k*l. Every binary point bounds its count expression below; taking each type's cheapest k members attains it. Every internal and cross pair, including zero weights, is verified again after grouping.

If the nonzero quotient edges form a forest, exact messages M_g->p(k)=min_l(A_g(l)+w_pg*k*l) solve the count optimization by subtree independence. Stored minimizing l choices recover counts; cheapest-member selection recovers a binary point. Ordinary interaction forests use singleton types directly. Positive internal weights are allowed, and an explicit 128-bit test has interior optimum count13/value-442.

The recognizer supports at most 128 scalar declared integer/binary variables whose actual integer domains equal {0,1}, at most 128 original quadratic rows, and either an ordinary interaction forest or no more than8 interaction types with a quotient forest. The older archived 512-bit ordinary-forest scope is intentionally not claimed by this bounded implementation. No Monge-message machinery is required at these limits; direct bounded table queries keep implementation simple.

The parser is independently written from the mathematical source rules and the campaign's own reviewed scalar grammar. It checks all original operands before cancellation, uses Boolean squarefree monomials, and accumulates additive weights with parents processed before additive children. This avoids retaining every polynomial prefix and exponential shared-DAG expansion. Exact coefficient arithmetic uses Python Fraction; a common rational denominator gives integer DP messages. Division by supported nonzero constant expressions can produce nondyadic rationals, handled exactly.

Only a reconstructed unconstrained objective minimizer that satisfies every original row exactly can close a constrained model. The full supported source is recaptured before publication and the source objective reevaluated at the witness. A failing row refuses; no constrained infeasibility, alternative-tie search or partial bound is inferred. The pair is rounded outward, finite/sentinel-scale checked and judged at the caller's requested gap tolerances.

Source, recognition, DP and publication share 262144 operations, 4096 rational bits, and at most 0.5s of remaining solve time. All refusal paths leave source unchanged and publish no proof. The off integration only reads its switch. Explicit algorithm/backend/callback options and explicit tuning remain on their original route; authoritative signature defaults prevent silently bypassing new future controls.

## Local verification

`pytest.txt` records 24 passing targeted tests; one preexisting environment warning concerns unavailable pytest-timeout configuration. Lint, formatter check and diff whitespace check pass. Exact commands are in `manifest.json` and `pr-body.md`.

Tests compare random small ordinary forests and dense interaction-type forests with exhaustive binary optimization. They cover both objective senses, unequal unary costs, mixed-sign interactions, positive internal weights/interior count, original constraints, source changes, unsupported source domains/operators, nonforest/admission failures, shared DAGs, actual exported/reparsed `.nl`, resource boundaries, outward values, invalid selector validation and explicit tuning.

Independent review is accepted in `review/review.json`, with source hashes and candidate SHA. Additional independent checks matched 500 shared-DAG cases across 10464 exact point evaluations and 500 rational typed-forest cases against exhaustive optima and witnesses. The mandatory GPT gpt-6.1-sol whole review also approved the final SHA; its receipt is `review-gpt-6.1-sol.md` (SHA256 `d737a66170778fac68fe2df274a565434429b38bd7a9abeeeaf1a2af0e56dce6`). Both reviews bind the final source, including both resource corrections. The manifest is ready for PR publication and the decision run.

## Activation

`activation.py` creates and exports clique32.nl and clique64.nl, reparses them, and runs the public Model.solve with the exact environment switch and harness thread settings. Their source objective is sum_i(i-n/2)*x_i+4*sum_{i<j}x_i*x_j. Independent reference: min over integer 0<=k<=n of k(k-1)/2-(n/2)k+2k(k-1). It gives -34 at k=4 for n=32 and -119 at k=7 for n=64.

The same runner solves actual MINLPLib st_test1. All 3 certify optimal with zero nodes, exact_search provenance, and binary_count_forest/closed=1. Raw points and operation counters are in `activation.jsonl`. No timing ratio is claimed.

Command:

```
env DISCOPT_BINARY_COUNT_FOREST=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/binary-count-forest/discopt/activation.py
```

## Off-check

`check_instances.py` repeats nvs03, nvs04, nvs06, nvs08 and nvs10 twice per build with deterministic=True, threads 1, max_nodes 5, time_limit 300, DISCOPT_MILP_CONCURRENT_CROSS=0 and feature switch 0. Baseline uses the fresh matching baseline wheel through Python -I; feature uses that unchanged extension plus branch Python sources through PYTHONPATH. OMP/OPENBLAS/MKL thread limits 1 apply to both.

All five instances repeat identically and every status/objective/bound/node field matches between builds. `off-baseline.jsonl`, `off-feature.jsonl` and `off-check.json` preserve the evidence. Time did not bind. The baseline's convex-kernel route on nvs10 reports 22 nodes despite max_nodes 5; both feature-off repetitions and both baseline repetitions are identical, and that baseline route was not changed.

## Prospective affected subset

Structural membership is independent of seed success, row/witness acceptance, resource outcome and timing: original source 1-128 scalar actual Boolean-domain coordinates, <=128 supported quadratic rows, quadratic interactions forming either an ordinary forest or at most 8-type interaction-twin quotient forest. `census.py` uses generous nondecision structural work limits and no solve outcomes. `affected.json`/`affected.txt` identify st_miqp1, st_test1, st_test5 and st_test6. This includes all 3 whose unconstrained attainer is refused by original constraints.

## Historical source disposition

The archived binary-count-forest notes motivate the exact count contract and showed constructed-case improvements; their 40-model public comparison had zero successful count proof. Those data are not reused as campaign measurements. The current source entry and safe parser can close st_test1, but solver-speed impact remains for the protocol decision run. No archived default-on status is imported; this branch stays off until a fresh decision.
