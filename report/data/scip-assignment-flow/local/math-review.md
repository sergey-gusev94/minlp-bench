# Independent mathematics review: exact assignment flow

Reviewer: `/root/grid_counts/scip_grid_counts/flow_math`.
Date: 2026-10-27.
Scope: the uniform-clique assignment theorem, integral flow construction and compact rational price certificate. This review does not approve native source recognition, hidden-state ownership, arithmetic code, publication or runtime performance. A final protocol review must cover those separately.

I read the local idea sources `theory/theory2471.md` and `research/concave_resource/compact_flow2472.py`, then independently derived the claims below. I did not edit solver code.

**Verdict: the proposed mathematics is correct within the stated scope.**

Let item i select exactly one allowed group from a nonempty set A_i. Its unary cost is arbitrary rational c_ig. Group g has nonnegative uniform pair coefficient b_g. If k_g items select g, its pair contribution is H_g(k_g)=b_g k_g(k_g-1)/2. Missing choices are allowed. This review assumes no extra count lower bounds, upper capacities, indivisible loads or negative pair curvature.

For arbitrary prices p_g, define alpha_i=min_{g in A_i}(c_ig+p_g) and beta_g=min_{0<=k<=N}(H_g(k)-p_g k). Every assignment satisfies

    sum_i c_i,a_i + sum_g H_g(k_g) >= sum_i alpha_i + sum_g beta_g,

because the added group-price terms cancel exactly. Equality holds if each chosen group minimizes its item's adjusted unary cost and each actual count minimizes its adjusted count cost. The count differences are H_g(k+1)-H_g(k)=b_g k, which are nondecreasing. Therefore count optimality is equivalent to the two applicable adjacent conditions

    b_g(k_g-1) <= p_g  when k_g>0,
    p_g <= b_g k_g      when k_g<N.

These conditions also handle k=0, k=N, b=0 and ties. For a singleton recognized group, b=0 is correct: it has no pair interaction. Group labels and missing edges have no effect on the proof. A singleton variable may be treated as its own zero-curvature group; merging otherwise independent zero-curvature groups is unnecessary.

The network has capacity-one source-to-item arcs of cost0, allowed item-to-group arcs of cost c_ig, and N capacity-one marginal group-to-sink arcs of costs0,b_g,...,(N-1)b_g. An integral N-unit flow assigns each item exactly once. For any group count k, the cheapest k marginal slots sum to H_g(k); hence the minimum network cost equals the minimum assignment objective. Group-slot capacities N are sufficient even when a group has fewer than N allowed items, because the item-to-group arcs already impose its actual availability.

Zero initial flow has no negative residual cycle: the forward graph is acyclic. A shortest residual source-to-sink augmentation preserves minimum cost at the new flow value. One elementary proof decomposes the difference between a hypothetical cheaper new flow and the old optimum into one source-to-sink residual path and residual cycles. The cycles have nonnegative total cost because the old flow is optimal; a cheapest augmenting path is no more expensive than the path in that decomposition. Repeating N times yields a minimum-cost N-unit flow. Negative unary costs are safe with exact Bellman-Ford distances; Dijkstra without valid reduced costs would not be safe.

At the final optimum there is no negative residual cycle. Add a zero-cost super-source to every vertex and compute shortest-distance potentials pi. Then every residual edge satisfies c_uv+pi_u-pi_v>=0. Let p_g=pi_sink-pi_group. A used item-to-group edge has a reverse residual edge, while every unused choice has a forward residual edge. Their inequalities imply that the selected adjusted unary cost is no larger than any alternative. Used group slots imply p_g is at least their marginal costs; unused slots imply it is at most their marginal costs. Since the marginals are sorted, these give exactly the adjacent count inequalities above. Thus an independent compact checker can certify optimality without trusting the augmenting-path implementation or its residual graph.

Implementation conditions that matter:

- Distances, costs, potentials, path sums and objective accumulation must all use exact arithmetic or conservatively refuse on overflow/budget exhaustion.
- Bellman-Ford must refuse if a negative cycle is detected. A reconstructed augmentation must reach the source within at most the number of vertices; this guards implementation corruption or cyclic predecessor chains.
- Never interpret a failed flow computation or compact check as original-model infeasibility. In this uncapped assignment scope, each nonempty item row always admits a complete assignment.
- Extract an assignment with exactly one selected allowed arc per item and independently recompute its group counts, original unary/pair objective and compact price conditions before using it.
- The compact proof establishes an optimum value and an attaining point, not uniqueness. Fixing one optimum requires the solver's permission for strong dual reductions and complete original/live model ownership and feasibility guards.

Independent targeted check:

```sh
python3 /home/sgusev/work/minlp-campaign/assignment-flow/scip/math-check.py
```

Result: **242 checks passed**. The check enumerates every assignment of 240 generated small rational models with 1--6 items and 1--4 groups, derives a best assignment independently of the production algorithm, constructs its residual graph directly, computes exact super-source potentials, and verifies both compact conditions and lower-bound equality. The cases include166 models with missing choices,113 with zero curvature and212 with negative unary costs. Two explicit controls cover a saturated one-item group and all-zero ties. The script and `math-check.json` are retained next to this review. These checks support the finite theorem; they do not replace the proof or qualify solver speed.
