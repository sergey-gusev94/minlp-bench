R184 amendment: R121 interval-resource certificates and lower-quota heaps are implemented and benchmarked. R122 cheap monotonicity gate is tested and measured; stronger derivative and upper-resource extensions remain unimplemented. See release184-status.md.

R183: certificate reuse, exact regime references and certified one-dimensional search.
Production and all 646 frozen v79 files remain unchanged. All research features are OFF.

The reuse portfolio preserves a successful endpoint proof before attempting stable-regime scalar reduction, and transfers the first endpoint's assignment when independently certified at the second endpoint. Campaign: 336 measured calls, 112 warmups, 156 strict original certificates, 8064 conditional blocks, 192 scalar leaves and zero invalid results. Changing32 remains 16.692 ms instead of stable-only fallback 494.557 ms. Stable64 quartic is 54.229 ms versus native 578.928 ms, but pure stable is faster at 48.917 ms. Easy and rejected controls retain overhead.

R115 now has two generic reference implementations, not deployed original-model solvers: fixed category potentials give a sufficient interval (which can collapse to a point despite global stability); exhaustive simple-cycle inequalities give the full fixed-assignment interval on tiny instances. 73 tests cover those references, including exact agreement with all competing assignments. The proposed four-variable LP implementation remains absent.

R120 is implemented and benchmarked: exact conditional endpoint values define a concave-value secant; a quartic-plus-secant minimum bounds each state interval; feasible assignment-line polynomials give upper witnesses. All final intervals retain a gap-free coverage certificate. Campaign: 180 measured calls, 60 warmups, 90 strict original certificates, 4368 conditional blocks, 300 scalar leaves and zero invalid results. The 48 search-route proofs contain 54 final intervals, 6 splits, 102 assignment solves, 90 upper-candidate polynomials and 17256 residual-arc checks. Changing8 takes 12.371 ms versus native 662.333 ms; it uses one split and three assignment solves. Changing32 still favors reuse 17.260 ms over search 24.116 ms; zero throughput favors native.

133 new tests comprise 20 reuse/guard tests, 73 interval-reference tests and 40 state-search/original-model/guard tests. Initial original-search integration had a variable-renaming NameError in 14 tests; corrected before timing, initial failure log retained locally. No numerical validity counterexample was found in the subsequent checks.

R119 few distinct capacity types and R121 interval resource bounds remain derived only, unimplemented and untested. R121 proposes one variable-count corner network plus at most two equality-boundary problems. Earlier R112 relaxation cores and other unfinished theory remain separate.

Only aggregate PDF and source/tests/generators are uploaded. New raw logs, generated models/manifests, per-run results and rational/interval witnesses stay local. No universal no-overhead, novelty or default-safe activation claim is made.
