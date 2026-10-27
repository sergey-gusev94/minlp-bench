# Independent code and mathematical review

Final reviewed commit: `4dc4335f362113e7dd4ed5a9726743d08da84e01`.
Initial reviewed commit: `57da2f001a260b66009623a8848b33311c0ec448`.
Reviewer: `/root/grid_counts`; not an author of this feature.
Status: **approved** at the final reviewed commit after the corrections below.

## Proof and implementation checks

The strict field and strong-bond conditions follow from the exact Ising expansion. Their inequalities are strict, their signs agree with `x_i=(s_i+1)/2`, and reverse substitutions preserve an attaining original assignment. The min-sum elimination tables, Gray-code projected indices, and reverse traceback implement exact variable elimination. The final source-polynomial evaluation independently checks the computed constant.

The side-constraint publication rule is sound: the unconstrained Boolean optimum is a lower bound, and a point attaining it that satisfies every exact original row also proves the constrained optimum. Failed attainers cause refusal. Objective-variable elimination handles objective sense, row direction, nonzero coefficients and genuinely infinite bounds correctly. Fixed integer-domain coordinates, rational common scaling, exact binary64 publication, the public sentinel range and the explicit `exact_search` source were checked. The route preserves the explicit backend and callback gates inspected in this commit, while its off path performs no feature recognition.

Independent checks:

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_boolean_exact.py
```

Final result: 31 passed. The existing missing `pytest-timeout` configuration warning remains.

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/discopt-boolean/independent_check.py
```

Result: 168 independent exact kernel comparisons and 168 independent whole-model comparisons, dimensions 2 through 8, mixed polynomial degrees, dyadic costs, minimization/maximization and additional source equalities. All kernel answers match exhaustive enumeration. All 144 published original-model answers match the independently enumerated constrained optimum and pass `verify_point`.

## Findings and verified corrections

1. **A cycle can disappear under exponent zero.** The source audit uses a visited set without an active-node cycle check. Reproduction with mutable public expression objects:

   ```python
   e = BinaryOp('+', Constant(0), Constant(1))
   e.left = e
   hidden = BinaryOp('**', e, Constant(0))
   m.minimize(BinaryOp('+', x*y, hidden))
   result = try_solve_boolean(m)
   ```

   The reviewed commit returns `optimal`, objective/bound 1, although the source expression graph is cyclic and has no polynomial evaluation. Use an active/ready DFS or equivalent cycle detection before cancellation, and add a regression. This is an unsupported-source refusal contract; no claim is made that an ordinary MINLPLib input contains such a cycle.

2. **Bound aggregate source-audit fanout before queue growth.** Each individual sum is capped, but `pending.extend(children)` can grow by nearly 40,000 records at each nested sum before the next periodic deadline check. Check aggregate pending length and the available work allowance before scheduling or allocating the child sequence. Add a regression that establishes refusal before scheduling a wide/nested source.

An additional inexpensive performance guard is recommended: a monomial factor of scope larger than `MAX_FRONTIER+1` already induces an unavoidable clique wider than the allowed frontier. Rejecting it before adjacency construction avoids unnecessary pairwise expansion on a source that must decline.

No timing claims are made. Final correction review: active/complete DFS now rejects source cycles before cancellation. The audit charges every edge before scheduling, uses the existing sum-child list, and checks an 80,000 pending-frame cap before queue growth. Oversized monomial scopes refuse before adjacency construction, and adjacency work is charged before expansion. Exact original-row accumulation and auxiliary reconstruction now also enforce the rational bit/work caps, as requested by the separate reviewer. All four new regression tests pass.

I inspected the complete corrective diff from the initial to the final commit and reran the 31 targeted tests plus all 168 independent exact-kernel and 168 independent whole-model comparisons. All results passed; 144 published points again passed original-model `verify_point`. No unresolved correctness, mathematical, or resource-guard finding remains in this bounded scope. Final logs are `independent-pytest-final.log` and `independent-final.json`. The worktree was clean at the final commit. The local checks establish no timing claim.
