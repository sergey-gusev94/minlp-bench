R185 amendment: R112 explicit omitted-linear-row cores and native bounds are now tested and measured. Current APIs rebind the private core view to the original model; historical direct 2048 requires the external original-model audit. See release185-status.md.

R184: interval-resource certificates, lower-resource dominance and lower-quota heaps.
Production and all 646 frozen v79 files remain unchanged. All features are OFF.

R121 is implemented and benchmarked for two-sided resource intervals. Conditional concave minima are covered by one variable-full-count corner family and at most two fractional resource-boundary families. The reader normalizes positive proportional resource weights exactly, retains all original rows, and rejects hidden or mismatched constraints. Every family needed for the lower bound is independently checked.

First campaign: 216 measured calls and 72 warmups, 60 strict original certificates, 8160 conditional blocks, zero invalid results. The interval lower/upper 32-activity cases improve from native 1.932/2.716 seconds to 73.392/63.317 ms. A 64-activity corner case regresses from 73.705 to 161.004 ms.

R122's cheap q>=0 monotonicity gate is implemented: continuous costs are nondecreasing, so holding binary decisions fixed permits reducing resource to its lower bound without raising cost, including with negative fixed charges. Only that equality family is then needed. The stronger derivative-enclosure gate and upper-resource reachability extension remain unimplemented. Negative q alone does not justify selecting the upper resource bound; an explicit counterexample is tested.

The lower-quota corner heap is implemented. It starts with kmin cheapest full items and uses a six-node augmentation graph. Its final residual certificate MUST retain the sink, unlike the earlier fixed-full-count network. Independent lower-quota dual verification remains inline. Standalone tests check every intermediate flow value and a sink-cycle counterexample.

Refinement campaign: 288 measured calls and 96 warmups, 162 strict original certificates, 21984 conditional blocks, zero invalid results. It checks 192 full-network corner and 84 heap corner certificates, 480 boundary certificates, 100752 residual arcs and 48 lower-resource dominance certificates. Heap counts are 1776 augmentations, 11520 pushes, 6048 pops and zero existing-item switches in this particular campaign; random tests cover reassignments.

Native/full-interval/monotone-full/heap-monotone milliseconds for lower32 are 1956.275/64.885/17.084/16.998. Upper32 is 2668.919/59.330/60.528/46.408. Corner64 remains native 80.047 versus heap-monotone 93.439, despite improving over full-network 163.765. Zero throughput and some rejected controls retain overhead. The interval route rejects exact-equality models, so it must coexist with earlier routes rather than replace them.

205 new tests pass: 101 base interval tests, 18 monotonicity tests, 85 heap tests and one negative-q counterexample. Full original-point validation, mutation guards, row-order tests and native/NL checks are included.

R112 explicit omitted-linear-row relaxation cores have a concrete plan but no implementation. Only aggregate PDF and source/tests/generators are uploaded; new raw logs, generated models/manifests, per-run results and rational/interval witnesses stay local. No universal no-overhead, novelty or default-safe deployment claim is made.
