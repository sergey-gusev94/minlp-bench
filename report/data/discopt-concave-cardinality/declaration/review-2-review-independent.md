# Independent complete code and mathematical review

Candidate: `efc711c59354eaa56cc56eb9a3890396a82bd999`, branch `feat/concave-cardinality`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Reviewer: `/root/discopt_boolean`, independent of the feature's authors. No feature source or tests were edited during this review.

Verdict: **approved**. No unresolved mathematical, correctness, source-authority or integration finding remains in the declared bounded scope. This is a pre-benchmark correctness review, not a performance decision.

## Mathematical derivation

I independently checked the full objective and count-interval contract. The identity

`-A*r^2 = min_lambda {lambda^2/(4*A) - lambda*r}`

holds for positive `A`, with the minimum attained at `lambda=2*A*r`. The feasible Boolean set is finite, so exchanging its minimum with the parameter minimum is valid and attained. At a global minimizer, its selected set must minimize the affine scores for its own cardinality. Otherwise a better linearized set would have a strictly smaller original objective. At simultaneous score ties, every tied selected set at that parameter has original objective no greater than the linearized global optimum, hence equal by global optimality. Thus a consistent adjacent open-interval ordering contains an optimal prefix; persistent identical lines can retain a fixed index order.

The exact rational event sweep covers every open ordering interval. Unequal-weight pairs define every crossing. At each event, all connected crossing components have equal scores and must form contiguous blocks. Reordering by decreasing weight gives the right-sided order; all blocks are changed before considering candidates. A block's final prefix totals are unchanged, so only its internal prefixes require fresh evaluation. The code also considers all initial allowed cardinalities, including zero and the full count. Its saved event/count and exact one-sided reconstruction recover the same candidate. No partial event traversal can publish an optimum.

The chord precheck is also sound. Exact extreme feasible resource values `l,u` come from sorted weight prefixes over every allowed count. The identity

`-A*r^2 - (-A*(l+u)*r + A*l*u) = A*(r-l)*(u-r) >= 0`

holds on the full feasible resource interval, including signed and repeated weights. Sorted affine score prefixes minimize this lower bound. Opposite weight tie orders find its extremal-weight minimizers at each count. An endpoint attainer reaches the chord bound and proves a global optimum. If no minimizing endpoint attains it, the complete sweep is required. The constant and objective sense are transported correctly.

## Source capture and authority

I read the complete exact parser, recognition, chord, sweep, reconstruction, final original-source evaluation, and the production hook in their owning context. The parser retains diagonal squares until the exact rank-one matrix identity is verified; it does not fit an approximate rank or assume arbitrary Boolean diagonal gauges. The negative pivot, reconstructed factors, every present and absent quadratic coefficient, affine costs and objective offset are checked with exact rationals. Maximization negates the complete source objective before recognition.

Every constraint must be a complete unweighted cardinality row after exact scaling, with all coordinates and the same nonzero coefficient. Negative coefficients reverse the inequality. Exact ceil/floor intersection gives the complete integer count interval; unsupported or empty models decline without a partial infeasibility claim. Complete `[0,1]` scalar integer domains, variable ownership and unique identity/name are required. Builder payloads, undeclared semantic domains, complementarity and nonplain rows decline. Every operand is audited before cancellation, including zero products and zero powers; active-node cycle checks and bounded topological propagation handle shared graphs without exponential path expansion. Products, work, rational arithmetic, row/source sizes and deadlines are conservatively bounded.

Only a complete chord certificate or completed sweep followed by exact original-row and original-objective evaluation can publish. The witness stays in original coordinates. The final exact objective must be binary64 representable and below the central public certificate sentinel magnitude. The result uses `exact_search`; it reports zero branch-and-bound nodes and separate method telemetry. No source model is mutated.

The hook follows the existing solver/backend/callback validation and refuses explicit alternative routes, NLP-BB requests, callbacks, warm starts, engine option dictionaries and disabled presolve. Default-off execution reads its switch without feature recognition. The ordinary public objective and incumbent checks remain active.

## Corrective boundary review

I reviewed the small production correction from `39897ec40219138f888b5ce083d9f90418a8c407` to the final candidate. The earlier code could return an exactly representable objective outside `SolveResult`'s certificate range, after which result normalization discarded the bound. The required-model reviewer identified this defect. The final code refuses `abs(value) >= SENTINEL_THRESHOLD` before construction; both signs, exact thresholds and an accepted below-threshold certificate have committed regressions. I verified the correction and reran the entire feature suite on the final SHA. The mathematical kernel and source parser are unchanged by it.

## Independent verification

Commands used the final candidate's Python worktree and the matching freshly built baseline native extension:

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_concave_cardinality.py
```

Result: **44 passed**. The only warning concerns the unavailable pytest timeout configuration option.

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/independent-oracle.py
```

This separately authored oracle checked **400** exact rational kernel models against complete Boolean enumeration. It includes non-dyadic rational costs and weights, positive rational curvature, signed and repeated weights, arbitrary count intervals, and both endpoints. Both the complete sweep and every returned chord certificate match the enumerated optimum and witness objective. It additionally checked **180** complete source models with dyadic data, scaled/negated cardinality rows, fractional count bounds, both objective senses and exact offsets. Every returned objective/bound equals the independently enumerated constrained optimum; every original-coordinate point passes `verify_point`. The probe was rerun on the final corrected SHA.

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/independent-local.py
```

This independently replayed **six actual NL activations** using `DISCOPT_CONCAVE_CARDINALITY=1`: the minimization, maximization, count-interval, small kinetic fallback, 70-variable chord, and 70-variable kinetic targets. Every result is optimal, certified with `exact_search`, and has zero nodes; every point passes original-source `verify_point`. It also ran **16** fresh-process off-check solves: two frozen-baseline and two candidate-off repetitions on each of `rank4-min`, `nvs01`, `nvs02`, and `ex4_1_1`. Deterministic mode, one thread, concurrent-cross disabled, 20 nodes and a nonbinding 600-second limit were used. All repeated status/objective/bound/node tuples match exactly, and every reported original point verifies. Loaded-source markers distinguish isolated baseline imports from candidate imports.

Artifacts are `independent-oracle.py/.json/.log` and `independent-local.py/.json/.log`, with per-process logs, beside this receipt. The candidate worktree is clean. No timing claim, PR action, benchmark dispatch or merge was performed by this reviewer.
