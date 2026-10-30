R189 UPDATE: Implemented and tested in compact_one_active2126; 216-call comparison audited. See release189-status.md for mixed timing results.

# R128: sparse pattern certificates for at-most-one activation

Status: derived, implementation pending at this note. This specializes exact shared-fact verification to R127; no novelty claim.

The first R127 implementation repeats n inactive activity costs and bounds for each of n active patterns, producing avoidable O(n^2) work and proof size. At most one activity differs from the all-off baseline.

Let [L0_i,U0_i] enclose activity i's off cost and [L1_i,U1_i] its fixed active-throughput cost including its fixed charge. Then pattern i has constant-cost bounds
  sum_j L0_j - L0_i + L1_i,
  sum_j U0_j - U0_i + U1_i.
These are exact sums of known enclosure endpoints, not subtraction of an unknown correlated quantity. A checker can verify each root enclosure once, then verify these sums for every pattern.

Original inactive x and binary bounds are already covered by the admitted structure. Inactive products require zero to lie in their bounds. Precompute the set F of product variables whose bounds exclude zero:
- R>0: only a pattern activating every member of F can survive; hence |F|>1 proves infeasibility.
- R=0: all products are zero, so any nonempty F excludes every pattern.
For each surviving active pattern, only its own product bound adds a state interval restriction.

An omitted linear row becomes constant + a_xi*(R/w_i) + a_bi plus state slope a_z + a_yi*(R/w_i). Precompute sparse coefficient lookups once; each pattern needs O(m) work for m omitted rows rather than scanning all variables again.

The shared-state polynomial for pattern i differs only in its linear coefficient. Identical full polynomial coefficients and state domains can share one rigorously checked scalar certificate. Cache keys must contain the complete rational coefficient tuple and both domain endpoints, not just an item or variable identifier.

A compact certificate can therefore contain O(n) root facts, one full original-core descriptor, O(n*m) local domain records and distinct scalar polynomial certificates. The returned full variable vector is needed only for the winning pattern. The checker still verifies complete pattern coverage, all static assumptions, every local interval, every distinct numerical fact and the original-model data binding.

This reduces duplicated construction/verification without dropping a candidate or weakening any bound. Mathematical validity is separate from speed: matched timing must include fact construction, lookup and final verification, and corrupted fact references/intervals must be rejected.
