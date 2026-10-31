# R145: classify each fixing by the solution set it preserves

Status: derived only. Current native pilots still use the conservative strong-dual gate.

A single component proof can produce reductions with different logical strength:
1. Infeasible-pattern fixing: the complete local domain is empty. This preserves every feasible point.
2. Strict-dominance fixing: a feasible replacement has a certified strictly lower objective at every source state. This removes only nonoptimal points and preserves every optimum.
3. Non-strict dominance fixing: objective never increases, but ties may occur. This preserves at least one optimum, not necessarily all.

For the scalar identity rule, the upper cost difference is affine after the checked correlated constant bound. Its maximum is the larger endpoint value. A strictly negative maximum certifies type2; a zero maximum only certifies type3. An empty-domain proof gives type1 independently of objective comparisons.

A future native pipeline could apply only the subset permitted by the active solver/task contract, instead of treating every certificate as the most restrictive type. The checker would reconstruct the classification from exact domains and cost bounds, not trust a supplied label. The applied-fixing list must be a verified permitted subset, with replacement targets retained.

This can enlarge safe applicability when preserving all optima matters: many ordinary unequal-cost alternatives are strictly dominated, while tied/shared-cost examples remain non-strict. It does not justify enumeration of all feasible solutions under type2 or type3. Native strong/weak dual settings and reoptimization semantics must be mapped to these mathematical classes explicitly, not inferred from a successful solve.

Combining coverage regions needs care. Every point of a source domain must have a valid strict replacement for type2. A region with a zero comparison margin cannot be silently counted as strict. Bound uncertainty may cause conservative classification as type3 even when actual costs are strictly ordered.

The current implementation does NOT yet use these classes to override its strong-dual gate. This is a proposed contract-aware extension, not a measured speedup or a native-API compatibility claim.
