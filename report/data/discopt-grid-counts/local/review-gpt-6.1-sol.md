# Independent review: discopt grid-counts

Reviewer: GPT gpt-6.1-sol, task `/root/sol_grid_review`, 2026-10-27.
Candidate: `c50a3fbf8c990a530615c1d61e452fda01ac8f63`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Verdict: **approve for the protocol decision run**. No blocking finding remains.
I authored neither implementation nor its mathematical derivation. This is a
whole-derivation and code review, not approval inferred from passing tests.

## Mathematical review

For selected ordered grid positions `p_1 < ... < p_k`, integer distinctness
gives `p_j-p_i >= j-i` term by term. Summing gives
`sum_{i<j}(j-i) = sum_{t=1}^{k-1} t(k-t) = (k^3-k)/6`.
Every group's nonnegative distance coefficient preserves that lower bound;
the constant pair term is exactly `b_g k(k-1)/2`, and its uniform linear cost
is exactly `c_g k`. Signed `c_g` is permitted. Consecutive disjoint blocks
in the common row order attain all group bounds at once for every integral
count vector summing to the row count. This establishes exactness of the
count problem, including its feasibility, rather than just a lower bound.

The next marginal is `c_g + a_g k(k+1)/2 + b_g k`; its next difference is
`a_g(k+1)+b_g >= 0`. The cheapest available next marginal algorithm therefore
chooses the cheapest required number of elements from nondecreasing lists,
with a prefix in each list. The selected-last/unselected-next boundary
checked by the implementation also proves optimality: any redistribution
removes selected elements no larger than the elements it adds. Ties do not
prove uniqueness, but the implementation needs only one attaining optimum.
The formulas cover zero slopes, negative linear costs and two rows.

## Code review

Reviewed all changes from the frozen baseline: the new parser, recognizer,
count optimizer and result publication; the public solve dispatch; bound
provenance; documentation and committed tests.

Recognition requires the whole scalar model to be an exactly-one partition
over full Boolean domains. It refuses extra constraints, opaque builders,
complementarity/GDP/domain side conditions, foreign expressions and unsupported
variable types. Exact binary squares become linear costs. Nonzero pair terms
must be positive and form complete disjoint cliques with exactly one variable
per assignment row. The inferred common permutation is subsequently checked
against every pair in every group, so inference does not substitute for
verification. Equal row widths and coverage establish the full partition.

All supplied finite binary64 constants are interpreted as exact rationals.
Every operand is audited before simplification, including both operands under
zero products and exponents: variable division and other hidden partial
domains cannot disappear by cancellation. Constant nonzero division and
literal nonnegative integer powers admitted here are everywhere defined.
Unsupported syntax declines conservatively. Exact source objective
reevaluation, exact assignment feasibility and the marginal boundary are
checked before a certificate is returned. Constants and signed linear terms
are included. Maximization declines. The exact optimum must be finite and
exactly representable as binary64 before the same number is published as
objective and bound; there is no inward-rounded dual endpoint.

Reviewed the corrective diff from `0509820c`: the additive graph is processed
in reverse postorder, with weights from all parents accumulated before each
child is expanded. Completed factor polynomials are memoized. The separate
domain audit still visits all syntax before zero accumulated weights can be
skipped. Pending fanout is bounded before scheduling, and exact coefficient
sizes are bounded before weight propagation. These changes preserve the
polynomial and prevent shared additive DAGs from expanding by path count.

The enabled dispatch refuses callbacks, explicit other solver/decomposition
routes and unsupported option bags. Deadlines are inside the remaining
solve limit and capped at one second; dimension, work, coefficient and depth
limits bound recognition. Declining leaves the model untouched and resumes
the existing route. The disabled path reads its environment switch without
importing the new module or inspecting the model. The added bound provenance
name changes no existing producer's behavior.

## Validation

Independently reran on the exact candidate:

```sh
OPENBLAS_NUM_THREADS=1 \
PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-grid-counts/python \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_grid_counts.py
```

Result on the final candidate: **30 passed**. The environment emits an unrelated unknown pytest
`timeout` configuration warning. Tests exercise exhaustive assignment optima,
dyadic coefficients, binary squares, ties, hidden domains, whole-model
refusals, budget behavior, public publication, callbacks and the disabled path.
The corrective cases also verify a shared 35-level doubling DAG and rejection
of a wide sum before its children are scheduled.

Also independently reran
`/home/sgusev/work/minlp-campaign/grid-counts/independent_math_check.py` with
the same Python/PYTHONPATH. Result: **100 checks passed**: 52 exhaustive subset
distance identities and 48 complete-model exhaustive comparisons with signed
costs, dyadic coefficients, objective offsets, negative scaled assignment
rows and independently permuted declarations, rows and grid orders.

Inspected the author's `activation.json`, `offcheck.json`, commands and logs
in this directory. All six declared graphpart clique targets activate with
the exact proposed option `DISCOPT_GRID_COUNTS=1`. Four off-check instances
each repeat baseline and candidate twice with identical status, objective,
bound and nodes under deterministic single-node runs with nonbinding time.
These local checks make no server timing or decision claim.

## Limits

This approval concerns the exact candidate and its conservative structural
contract. Groups with zero pair edges, arbitrary nonuniform costs, extra model
semantics and nonrepresentable exact optima correctly fall back. The server
correctness gate, full-set side effects and performance decision are still
required by PROTOCOL.md.
