# R102: equal capacities plus one exact balance retain a finite conditional oracle

Status: derived only, not implemented or tested. Prior-art novelty is unresolved. This is a potentially more engineering-relevant extension than independent activity/cardinality decisions because it permits a prescribed total throughput.

Assume the fixed-state activity cost is separable and concave, the ordinary activation capacities are identical M>0, and a single state-independent balance requires sum_i x_i=R. Let 0<=x_i<=M*b_i, b_i binary, and sum b_i<=K. Product bounds must still be redundant across the state interval for the earlier conditional-value concavity argument.

For any fixed feasible binary pattern, a concave objective has a minimum at a vertex of its bounded box-plus-one-equality polytope. At such a vertex, at most one x is strictly between zero and M: if two coordinates were interior, shifting a small amount between them would preserve the sum and bounds, contradicting extremality. Thus write R=k*M+r with integer k=floor(R/M) and 0<=r<M. A vertex has exactly k full activities and, if r>0, exactly one partial activity at r; all remaining activities are zero.

Consequently conditional optimization reduces to choosing per-activity categories: off (b=0,x=0), empty-on (b=1,x=0), full (b=1,x=M), and partial (b=1,x=r). Require exactly k full categories, exactly one partial if r>0 (none otherwise), and at most K on categories. A dynamic program indexed by processed activities, full count, partial flag and on count gives an exact finite conditional optimization with O(n*k*K) state transitions up to constant category factors. With interval-enclosed costs, run lower-cost and feasible-upper-cost versions and retain the upper witness. Do not assume an exact ordering when intervals overlap.

If fixed charges are nonnegative, empty-on is unnecessary. If they can be negative, it must remain, because extra zero-throughput activations can improve cost while consuming cardinality. Feasibility requires R<=K*M and K<=n; exact equality R=k*M needs no partial category. R=0 still allows negative-charge empty-on choices.

Each category cost is affine in the shared state plus a state-independent concave-cost evaluation. Therefore the optimized conditional value is again concave in the state, and the R91/R94 endpoint and R95 separation proofs can apply without a continuous conditional solve. The finite throughput balance is not to be dropped or relaxed in the cardinality master.

Important boundary: unequal capacities destroy the fixed common residual r. Selecting a subset of full capacities creates a subset-sum/knapsack structure; the same count dynamic program is no longer valid. Several independent balance rows permit several fractional activities but do not immediately give a polynomial-time algorithm. Mixed convex costs also invalidate the vertex-minimizer argument. These cases must be rejected by this proposed specialized oracle or handled by a different proof.

Potential application: identical candidate modules with a required total flow and positive concave installation/operating costs. The linear shared-state interaction may represent a common price or process state. This does not establish tractability of arbitrary process-synthesis networks. Validate the exact balance, equal effective caps and cost concavity before applying it.

## Derived extension: equal resource contributions and interval budgets

The equality argument also applies to positive weights w_i when the effective weighted capacities w_i*M_i are all the same exact value H. Set t_i=w_i*x_i. The transformed cost C_i(t_i/w_i)+q_i(z)*t_i/w_i remains concave, and a partial resource amount r corresponds to original activity r/w_i. Equality must be checked exactly in model arithmetic; nearly equal weighted capacities are not enough.

A single interval resource constraint Rlo<=sum_i t_i<=Rhi also has vertices with at most one fractional coordinate. A fractional vertex lies on one of the two resource boundaries. Thus conditional minimization can compare three finite scenarios: all-full-or-zero vertices with the full count in the allowed integer range; the equality oracle at the lower boundary; and the equality oracle at the upper boundary. Infeasible or duplicate scenarios are omitted. For a one-sided budget, the same reasoning uses its active boundary plus feasible all-corner choices. Do not allow two unrelated partial activities merely because there are two bounds on the same scalar resource.

This remains a derived extension, not current parser/oracle support. Arbitrary unequal weighted capacities, nonparallel multiple balances, mixed convex activity costs, or state-dependent resource bounds are outside the claim. The potential improvement is a polynomial finite conditional oracle for a narrow concave-cost resource-allocation class, not a general solution to concave knapsack.
