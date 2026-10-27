# Independent whole-feature review: Discopt concave cardinality

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Candidate: `efc711c59354eaa56cc56eb9a3890396a82bd999`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Verdict: **APPROVE for the protocol decision run**. No unresolved blocker.
I authored neither the implementation nor its mathematical derivation.

## Complete mathematical review

The recognized normalized minimization objective is
`F(x)=C+a'x-A*(t'x)^2`, with `A>0` and exactly the full Boolean count interval
`L<=sum x<=U`. For every real `r`,
`-A*r^2=min_lambda(lambda^2/(4*A)-lambda*r)`, attained at `lambda=2*A*r`.
The feasible binary set is finite and nonempty, so the two minima commute.
For any fixed count, the inner linear minimum selects a prefix of the
ordered scores `a_i-lambda*t_i`.

This argument also establishes completeness at crossings, rather than only
inside generic intervals. Choose any global optimizer `x*` and its attaining
parameter. Its selected set minimizes the linear score at that count;
otherwise a strictly cheaper linear choice gives a strictly cheaper original
objective, because the original concave term is the minimum over parameters.
Every tied minimizing choice at that parameter satisfies `F(y)<=F(x*)`, hence
equality by global optimality. One of the adjacent interval prefixes is
therefore optimal. Persistent identical lines have identical unary cost and
weight, so a fixed internal index order changes neither value nor feasibility.
The proof covers signed/zero/repeated weights, tied scores, count zero,
count n and nonunique optima. There is no required uniqueness assumption.

The initial ordering is ascending `(t,a,index)`, the order at negative
infinity. Every unequal-slope pair has exact crossing `(a_i-a_j)/(t_i-t_j)`;
sorting all crossings covers all subsequent open intervals, including the
positive unbounded interval. At a simultaneous event, the crossing graph's
connected components are tied-score blocks. The implementation checks their
exact heights and contiguity before sorting each by descending slope and
stable index, the order immediately to the right. Persistent identical lines
that share an event with a different line belong to that same component.
All simultaneous components are updated before candidates are recorded.

A reordered block changes only prefixes inside it: its total unary cost
and weight are unchanged at the end. Processing disjoint blocks in any
order therefore preserves the other prefix totals. Checking every initial
allowed prefix and the changed prefixes after every event evaluates every
distinct candidate needed by the proof. The event/count of the best value
is enough for one final exact one-sided sort and witness reconstruction.
An unfinished sweep has no optimality authority.

The chord precheck is a separate complete certificate. Sorting weights and
scanning all allowed counts gives the true attainable resource extrema
`l,u`, including signed weights and varying counts. On this interval,
`-A*r^2 >= -A*(l+u)*r+A*l*u`, with exact residual
`A*(r-l)*(u-r)>=0`. The affine lower bound is minimized by score prefixes
over the same count interval. If a minimizing witness has resource l or u,
it attains that lower bound and is globally optimal. For a fixed count,
opposite weight orders inside equal affine scores attain the smallest and
largest possible resource among minimizing choices; they find an endpoint
attainer whenever one exists. The l=u case is valid. Without an attainer,
the complete kinetic sweep is still required.

## Source and publication review

Reviewed every changed file from the frozen baseline: exact parser,
whole-model recognition, source rank-one factorization/recomposition,
chord, event handling, prefix updates, reconstruction, exact source point
evaluation, result/provenance fields, dispatch, docs and committed tests.

The parser interprets supplied finite binary64 literals as exact rationals.
It audits every operand with active-node cycle detection before cancellation,
including under zero products/powers. Unsupported functions, foreign nodes,
variable denominators, nonstandard unary opcodes and opaque semantics decline.
Topological additive propagation and memoized factors avoid expanding all
paths of a shared DAG. Degree remains at most two. Rational/work/fanout/depth
caps are checked during parsing and evaluation, including every intermediate
source-evaluation sum before later cancellation.

Every source variable must be an owned scalar explicitly BINARY/INTEGER with
exact full `[0,1]` bounds and unique identity/name. Every constraint must be
a plain full unweighted count row. Signed scaling is normalized correctly,
and ceil/floor intersections give the exact integer count interval. Extra
rows, builders, complementarity, disjunction and recorded domain semantics
decline. An empty interval declines rather than inventing a new infeasibility
certificate. Minimization/maximization normalization covers the complete
objective.

Diagonal squares remain separate during recognition. A negative diagonal
chooses a rational pivot; every diagonal, cross coefficient and absent
coefficient is then reconstructed exactly. This is a genuine negative
rank-one proof rather than a numerical fit or an inference after Boolean
square folding. The sufficient source gauge may conservatively refuse an
equivalent Boolean objective; it cannot admit a different quadratic form.

After an attained chord or complete sweep, the original rows are evaluated
exactly at the reconstructed Boolean point and the original objective must
equal the normalized optimum. Publication requires exact finite binary64
representation and a value inside the public certificate range. Consequently
equal primal and dual endpoints require no inward rounding. The result
uses `exact_search`, zero nodes and complete-source authority; the input model
is untouched. Resource/deadline exhaustion publishes nothing. The optional
one-second deadline is within the remaining solve limit and polling is
cooperative, not hard preemption of an individual operation.

Explicit alternative engines, NLP-BB selections, callbacks, decomposition,
warm starts and unsupported route options preserve ordinary dispatch.
The default-off path reads only its switch. No tuning field/native dependency
or existing positional argument meaning is changed.

## Finding and resolution

On `39897ec4`, the exact source `sum(x,y)=1`, minimized objective
`2**120+sum(x,y)-sum(x,y)**2`, produced a mathematically exact optimum but
constructed a public result whose bound was removed by `SolveResult`'s
sentinel normalization. It returned optimal with no valid certified bound,
contrary to this route's stated equal-endpoint contract. I reported the
concrete case. The final candidate imports `SENTINEL_THRESHOLD` and declines
`abs(value)>=threshold` before construction. Four signed/threshold refusal
controls and a below-threshold positive control cover the boundary. I
reviewed the full corrective diff and reran the final tests. No mathematical
kernel change was needed.

## Independent validation on the exact candidate

```sh
OPENBLAS_NUM_THREADS=1 PYTHONPATH=python \
 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
 -m pytest -q python/tests/test_concave_cardinality.py \
 python/tests/test_1244_bound_valid.py -k 'concave_cardinality or bound_source'
```

Result: **45 passed, 63 deselected**. Only the environment's existing missing
pytest-timeout configuration warning occurred.

Also wrote and reran `../independent-sol-check.py`, importing the production
kernels but no feature-test oracle. Results: **420 kernel cases** against
complete binary enumeration, including **253 chord attainers** and **167
cases requiring sweep fallback**; **218 complete source models** against
enumeration, with independent declaration permutations, signed scaled rows,
fractional count bounds, dyadic coefficients and both objective senses;
and **8 larger 35–70-coordinate cases** against an independent full-sort
oracle at every exact ordering interval. All optima and reconstructed points
matched. Output is `independent-sol-check.json`. Finite checks support the
inspected proof and do not replace it.

Inspected six actual constructed NL activations at the exact candidate option:
min/max/range/fallback plus n=70 chord and kinetic cases. Objectives are
`-1`, `+1`, `-1`, `-3`, `-41427`, `-35000483`, all zero nodes; the records
distinguish chord and sweep. The 70-coordinate sweep target has an independent
separation proof for its expected optimum. Four off-check instances repeat
baseline and candidate twice with deterministic/cross-disabled, one-thread,
nonbinding-time node-limited settings and identical status/objective/bound/
nodes/route. The source census admits **0 of 30 necessary-metadata candidates**
from the official set; constructed activations establish no official speedup.
Historical notes and local wall times are not current performance evidence.

Worktree clean at the exact candidate. Production SHA-256:
`e8576b9cb4cf60aa1d6f1759e5fdf5aaff53946464f990b72468e99b1102b7b4`.
Documentation SHA-256:
`89285a0f334a0e3088c4619223c22f8f93ef9dbb46cc127d59ef620f3a1d0037`.
No production source, shared report or remote state was changed by this
reviewer. The protocol's server gate and performance decision remain required.
