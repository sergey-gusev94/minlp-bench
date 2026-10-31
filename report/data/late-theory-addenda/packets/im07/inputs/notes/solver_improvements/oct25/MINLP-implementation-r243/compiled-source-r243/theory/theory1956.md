# R114: a stable assignment removes the shared-state concavity requirement

Status: derived only, unimplemented and untested. This specializes classical parametric LP/assignment optimality to the balanced-product reduction. It overlaps the earlier R92 constant-regime direction but now uses an exact category residual certificate rather than independent activity rules.

All admitted conditional category costs have form a(i,r) + b(i,r) z. Directed power enclosures affect only a, not b, because the activity category amounts and shifts are independent of z. The feasible category assignments are also independent of z under the existing redundant product-bound checks.

Let a feasible assignment x be optimal for the LOWER-cost assignment matrices at both L and U. For every competing feasible assignment y, cost(y,z)-cost(x,z) is affine in z and is nonnegative at L and U. It is therefore nonnegative throughout [L,U]. Consequently the whole lower conditional value equals the single affine function cost(x,z) on that interval. Endpoint ties cause no problem. Merely having equal endpoint optimal values or different optimal endpoint assignments is not sufficient.

Implementation candidate: solve lower costs at one endpoint, then certify the SAME roles at the other endpoint using the four-category residual gate plus full-network dual verification. If accepted, minimize h(z)+cost_lower(x,z) using the existing rigorous quartic scalar minimizer. No concavity, above-chord condition, small coupling or cost-separation hypothesis on h is then needed.

At a scalar candidate z*, use the same feasible assignment x and upper-cost evaluations to obtain an original upper bound. Its original objective differs from the lower assignment polynomial by at most the selected category enclosure widths, plus the scalar minimizer's certified gap. The selected assignment remains feasible at every z only because the original product bounds were proved redundant and all category quotas are state independent. Preserve those admission checks.

This could solve arbitrary quartic shared-state behavior with strong state coupling whenever the assignment remains stable, unlike the earlier near-alignment screen. Failure of endpoint stability is a clean decline, not permission to use the assignment's affine line as a lower bound. A feasible assignment line is ordinarily an UPPER bound on a minimum of affine functions.

Possible next extension: certify stable subintervals and cover the domain with a small number of regimes, then minimize each polynomial piece. No bound on the number of regimes is established. Binary search alone cannot certify a complete cover or resolve every crossing; exact residual conditions or verified coverage are mandatory.

Tests should include strong nonaligned slopes with a stable assignment, a quartic whose interior minimum invalidates endpoint-only reasoning, endpoint ties, a model whose assignment changes, nonredundant product bounds, and corruption of the transferred dual. Benchmark the extra endpoint gate against native solving and existing approaches, retaining gate-failure overhead. No implementation or speed claim yet.
