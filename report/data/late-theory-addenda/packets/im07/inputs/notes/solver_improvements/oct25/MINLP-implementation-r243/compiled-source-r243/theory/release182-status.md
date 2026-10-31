R183 amendment: R115 has two tested interval-reference kernels, but no four-variable LP implementation. R120 is implemented and benchmarked. R119 and R121 remain derived only. See release183-status.md.

R182: one-solve interval certificates and stable-assignment scalar reduction.
Production and all 646 frozen v79 files remain unchanged. All research features are OFF.

R113 is implemented and benchmarked. A lower-cost optimal assignment also supplies a feasible upper witness. It preserves the interval-width guarantee, not necessarily the same upper bound as a separate upper optimization. An optional upper refinement runs when the requested global gap stays open. Wide-enclosure tests retain the counterexample where refinement improves the upper bound.

One-solve campaign: 330 measured calls and 110 warmups; 216 strict original certificates, 13440 conditional blocks, 468 network certificates and 75456 residual arcs, zero invalid results. The 216 one-solve endpoint evaluations use 216 assignment solves and no upper refinements. For 64 binding activities, two-solve heap/one-solve heap take 73.171/53.967 ms; the respective shortcut portfolios take 49.031/42.674 ms. Zero throughput remains slower than native.

R114 is implemented and benchmarked. If the SAME lower-cost assignment is certified optimal at both state endpoints, it is optimal throughout. The remaining arbitrary quartic is minimized with an independently checked scalar certificate. No shared-state concavity or balance alignment is required, but all original equal-capacity, separable concavity, state-independent quota and redundant-product-bound admission checks remain.

Stable campaign: 288 measured calls and 96 warmups; 54 strict original certificates, 2208 conditional blocks and 132 scalar leaves, zero invalid results. Of these, 42 are stable-route original proofs with 84 endpoint network certificates and 14736 residual arcs. The 64-activity quartic takes native 561.337 ms versus stable 49.579 ms. Changing-assignment32 takes the old endpoint route 17.931 ms but stable mode 508.021 ms after declining to native. That severe regression is retained; stable mode is not a universal replacement.

175 new tests: 98 one-solve tests, 56 stable-assignment tests and 21 tiny root-superset checks. The latter support R118 only on three-item examples: no original-model regime-enumeration solver or timing exists.

R115 constant-dimensional regime-boundary LP, R116 upper-refinement gap floor and R117 fixed-size laminar quota extension remain derived only. R118 proposes an O(n^4) superset of possible breakpoint roots for this FOUR-category subclass, not general parametric assignment. It has a conservative reference root enumerator with small exhaustive checks, but its full theoretical review, practical solver and novelty assessment remain open. R112 extra-constraint relaxation cores remain unimplemented.

Prior art is explicit: fast fixed-destination transportation and parametric optimality regions are classical. No first transportation-complexity breakthrough or novel general parametric assignment theorem is claimed. Only aggregate report and source/tests/generators are uploaded; new raw data, logs, generated models/manifests and rational/interval witnesses stay local.
