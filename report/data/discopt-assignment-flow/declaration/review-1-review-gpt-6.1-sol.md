# Independent whole-feature review: Discopt assignment flow

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Candidate: `799ba42248d473407090c14c63677e9044035be9`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Verdict: **APPROVE for the protocol decision run**. No blocking finding.
I authored neither the implementation nor its mathematical derivation.

## Whole mathematical review

For an allowed assignment `a(i)`, each complete uniform clique contributes
exactly `b_g k_g(k_g-1)/2`. Arbitrary signed unary costs and missing choices
do not alter this identity. At most one column per item/group prevents
intra-item pair costs from entering it. An isolated column has no pair cost;
giving it a separate zero-curvature group preserves the original objective.

The unit-capacity source/item/group/sink network has an integral flow for
every assignment and conversely. Taking the cheapest `k_g` group slots
costs `sum_{j=0}^{k_g-1} b_g*j`, exactly the group cost. These slots are
nondecreasing for `b_g>=0`. No count capacity below its allowed-item count
is introduced, and each item has a nonempty allowed set. The minimum network
cost therefore equals the minimum complete assignment cost.

The exact shortest-augmentation algorithm has a valid potential invariant.
Initial item potentials are zero; each group potential is no greater than
any incoming unary cost and no greater than zero; the sink potential is
no greater than any group's. Thus every initial residual reduced cost is
nonnegative. Dijkstra is valid even with signed unary costs. Adding shortest
distances to reachable potentials preserves residual feasibility. Adding
the largest finite distance to unreachable potentials also preserves it:
a reachable-to-unreachable residual edge cannot exist, while for the reverse
case the added difference is nonnegative. Shortest-path edges become zero
reduced cost before they are reversed. One-unit augmentations preserve
integrality and minimum cost at each flow value.

Publication does not trust that construction history. For arbitrary group
prices `p_g`, let `alpha_i=min_g(c_ig+p_g)` over allowed choices and
`beta_g=min_{0<=k<=U_g}(b_g*k*(k-1)/2-p_g*k)`, with `U_g` the number of
allowed items. Every assignment costs at least `sum alpha_i+sum beta_g`,
because added group prices cancel exactly. The selected item must minimize
its adjusted unary cost. The actual group count minimizes the discrete
convex term exactly when its two available adjacent inequalities hold:
`b_g*(k-1)<=p_g` for `k>0`, and `p_g<=b_g*k` for `k<U_g`. Boundary counts,
zero curvature, missing choices, signed costs and ties are all covered.

Final residual potentials give `p_g=pi_sink-pi_group`. The reverse selected
item arc bounds its adjusted cost above by `pi_sink-pi_item`; each unused
forward choice bounds its adjusted cost below by the same value. Used and
unused group-slot residual inequalities give the adjacent count conditions.
The separate checker directly verifies these finite inequalities. Equal
primal and lower-bound values prove an attaining optimum, not uniqueness.

## Code and authority review

Reviewed every changed file from the frozen baseline: source parser,
recognition, residual graph, Dijkstra/potentials, compact-price checker,
reconstruction, result fields, solve dispatch, provenance and committed tests.

Recognition owns the complete ordinary model: explicit scalar BINARY/INTEGER
variables with exact full `[0,1]` bounds, disjoint exactly-one rows covering
all columns, a minimized quadratic source and no additional builder/GDP/
complementarity/guarded semantics. Scaled positive or negative assignment
equalities are recognized exactly. Every positive pair component must be
a complete uniform clique with at most one column per row. Nonuniform,
negative, extra-row and unsupported syntax cases decline.

Constants are exact rationals of the supplied finite binary64 literals.
All operands are audited with active-node cycle detection before cancellation,
including under zero products and zero powers. Variable denominators and
unsupported partial-domain functions cannot disappear. Additive graph
weights are accumulated in reverse postorder; factor polynomials are
memoized. Exact source polynomial evaluation and original assignment
feasibility independently establish attainment after checking prices.

Publication requires a finite, exactly representable binary64 objective
within the public sentinel range. Setting objective and bound to that value
therefore introduces no inward rounding. The checked `exact_search`
provenance, zero nodes and complete solution match the public result contract.
The optional path changes no model state and declines without partial
certificate authority on work, depth, fanout, coefficient or time limits.
Polling is cooperative. The one-second deadline is inside the remaining
solve budget; the public route restores total wall time since solve entry.

Explicit solver/NLP/decomposition choices, callbacks and unsupported option
bags keep their ordinary route. With the switch off, the callback reads only
the switch; imports and recognition stay in the enabled arm. No new tuning
field changes positional constructors. The added provenance enum leaves
existing producers unchanged.

## Independent validation

On the exact candidate, independently ran:

```sh
OPENBLAS_NUM_THREADS=1 PYTHONPATH=python \
 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
 -m pytest -q python/tests/test_assignment_flow.py
```

Result: **27 passed**. The existing environment warns about unavailable
pytest `timeout` configuration. Tests cover exhaustive flow costs, price
corruption, source/domain/cycle refusals, shared DAGs, budgets, callbacks,
explicit routes and off behavior.

Also wrote and ran the separate `../independent-sol-check.py`, without
importing feature tests. Result: **233 accepted complete-model exact optima**,
**7 intended dimension refusals**, and **240 kernel/price optima**, all matching
complete assignment enumeration. Models have independently permuted column
declarations and row order, missing choices, arbitrary signed dyadic costs,
positive/zero curvature, binary squares, negative scaled assignment rows and
objective offsets. Output: `independent-sol-check.log`. These are finite
checks supporting the inspected proof, not a substitute for it.

Inspected exact-option NL activations: all three constructed targets activate
with `DISCOPT_ASSIGNMENT_FLOW=1`, return optimal objective/bound `-15`, `-11`
and `-55`, zero nodes and verified original points. Four off-check instances
repeat baseline/candidate twice under deterministic one-node/nonbinding-time
settings; status, objective, bound and node counts match in all four arms.
The source-only census admits **0 of 69 metadata-eligible official models**;
it does not solve or select by outcome. This is constructed activation
evidence and makes no official-library benefit or timing claim.

Reviewed clean worktree at the exact SHA. Source SHA-256:
`042ce4535d0c93ee782f9c61722c043944e5644f5eed353ce4d156422a63578f`.
Documentation SHA-256:
`918f267bdcbd722bdf2032b1c4eed5c2d37175a95102827a15c2db5fb042899f`.
No production source was edited by this reviewer. The protocol's server
correctness gate, full-set side effects and performance decision remain.
