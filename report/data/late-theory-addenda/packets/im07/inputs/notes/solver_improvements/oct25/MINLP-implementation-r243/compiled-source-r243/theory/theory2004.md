# R121: interval resource bounds need at most three category-flow solves

Status: derived only, unimplemented and untested. This sharpens the earlier R102 interval-budget direction with an explicit corner network. No novelty claim.

Replace the exact resource balance by Rlo <= sum_i w_i*x_i <= Rup, while retaining equal effective weighted caps H, x_i>=0, activation and at-most-K on items, separable concave activity costs, and state-independent feasibility. Clip the interval to [0,K*H] and reject it if empty.

At a vertex for a fixed binary pattern, either every activity is at zero or cap, or exactly one activity is partial and one resource boundary is active. Therefore the conditional minimum is the minimum of:
1. all-box-corner assignments whose number k of full activities satisfies ceil(Rlo/H) <= k <= floor(Rup/H);
2. the existing exact-balance category problem at Rlo, if its residual is nonzero;
3. the existing exact-balance category problem at Rup, if its residual is nonzero.
Integral boundary cases are already included in the corner family. Negative charges retain empty-on choices in every family.

The corner family need not enumerate all k. Use off, empty-on and full categories in a small quota network:
- each item is assigned once;
- full flows into an on group with a lower capacity kmin and upper capacity kmax;
- empty flows into the same on group;
- on-to-root capacity K;
- off-to-root capacity n;
- root-to-sink carries n.
This simultaneously enforces kmin<=full<=kmax and full+empty<=K.

A feasible minimum-cost initial flow of value kmin consists of the kmin cheapest full-item costs and no other assignments. It is minimum cost among value-kmin flows satisfying the mandatory full lower quota, because all kmin units must be full. Subsequent shortest augmentations maintain the lower quota: reverse residual capacity on the full-group arc is flow-kmin, not flow. Initialize potentials consistently with this residual network rather than reusing zero-flow potentials.

The fixed-size compressed-augmentation argument should then give O(n log n) arithmetic/comparison work for the corner network, including initial sorting, followed by at most two existing equality-boundary assignment solves. This is a proposal for a new implementation path; the current four-category heap solver has fixed full/partial counts and cannot be reused unchanged.

For one shared state with affine conditional costs, all three feasible families remain state independent. The minimum conditional value is still concave in that state. Endpoint, stable-regime and secant-search arguments can therefore be reused only after the conditional oracle has correctly minimized across ALL applicable families.

Critical tests: kmin=0, kmin=kmax, K=kmin, empty resource interval, zero-width interval, integer versus fractional endpoints, negative fixed charges, and examples where each of the three families is uniquely best. Verify the initial-flow optimum and all intermediate augmentations exhaustively on tiny cases. Include original-model interval feasibility and independent lower-quota dual checks.
