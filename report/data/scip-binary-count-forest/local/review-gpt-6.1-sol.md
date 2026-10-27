# Independent whole-code and mathematics review: SCIP binary count forest

Reviewer: GPT gpt-6.1-sol, independent of implementation authors and the other reviewer. No production source or committed tests edited.

Verdict: APPROVED at `c8905fdb6325eaf892ede7c18166145a61b46855`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No blocking finding remains. This covers the entire feature, including every production/test/build delta and its mathematical proof, not only reuse of earlier source guards. No report chapter, benchmark, publication, default change, baseline movement or merge authorization is inferred.

## Independent proof

A free genuine continuous carrier in exactly one supported one-sided row can be eliminated only under the stated improving pressure. With a*e+p<=r and sense sign s, positive k=-s*c_e/a yields signed objective lower bound k*(p-r) plus the remaining original signed linear objective and offset. The exact endpoint (r-p)/a attains it. The opposite row side is correctly reoriented. Multiple appearances, wrong pressure, equality/ranged rows and unsupported carrier types decline. Boolean reduction x²=x then preserves this full-cube objective exactly. Exact dyadic capture followed by one common positive rational denominator gives an equivalent integer optimization, including non-dyadic carrier division.

Interaction-twin equivalence is transitive: equality of interactions to an external vertex passes through the middle vertex, and the two pairwise comparisons on three distinct vertices force their three mutual weights equal. Thus internal and cross type weights are uniform. The implementation independently checks every original pair, including zero edges, rather than trusting grouping alone. Conditional on a class count, all pair terms are fixed; sorting arbitrary unequal unary costs and taking the cheapest prefix attains the least unary sum. This proves exact equivalence with the count objective, including negative cross/internal weights and positive internal weights with interior count minima.

On a quotient forest, the parent edge is the only interaction leaving a child subtree. The message min_l[A_child(l)+w*k*l] therefore minimizes that subtree conditional on parent count. Reverse traversal computes every table exactly; independent root minima sum with the constant. Traceback selects consistent child counts, and cheapest class members attain the count minimum. Ordinary forests safely use singleton classes without the eight-type restriction. No monotone-search premise, convexity or uniform-unary assumption is used. Independent reconstruction evaluates the original polynomial and verifies equality to the complete DP minimum.

The complete full-cube minimum is a lower bound for the constrained source. Publication requires an original-row-feasible attainer with its exact carrier and a validated current native model. A failed attainer, partial computation or exhausted budget gives no fixing or infeasibility claim. This is an optimal-point fixing rule, not a constrained count-allocation solver or a rounded objective-bound installation.

## Whole implementation, source authority and resources

Read the full module, header, default registration, optional Boost/CMake/Makefile changes, all committed tests and full method document. Every operand is captured before cancellation, preserving unsupported hidden domains. Source grammar degree/depth/term caps, exact binary64 conversion including subnormals, 4096-bit rational/integer checks and the shared 262144 operation allowance bound the arithmetic. Stop polling occurs every 256 charged operations and explicitly before admission and before fixings. No external user callback runs between proof and those fixings; the only changed bounds are exact binary values. The carrier stays with the native solver and need not have a binary64-representable optimum. This is cooperative stopping, not a hard preemption or solve-time guarantee.

Current admission refuses active pricing/Benders, exact solving, strong-dual-disabled mode and reoptimization (the frozen public SCIPallowStrongDualReds implementation explicitly checks reopt_enable). Active countsols and unknown NeedsCons=FALSE handlers decline. Original rows must be checked, enforced, nondeleted, global and nonmodifiable; current rows additionally active/enabled. All exact canonical original row sides, including the carrier, must remain live. Every current row and global/local bound is checked at the full exact witness; live boxes cannot expand source boxes. Transformed types/statuses and genuine carrier integrality are checked, and the live objective must be a positive sense-compatible scaling of original objective on unfixed coordinates.

The variable map must own both active and fixed/aggregated native inventories. Unknown inactive bounds, original/global/local holes, cliques, implications and VLB/VUB metadata decline. This closes hidden feasibility that explicit row or point checks alone miss. Conservative original-row guards and initial/final stop checks were added during this review; their complete final diff was reread. The earlier misleading direct-linear-objective comment was corrected: current native admission requires a carrier. No unsupported direct-linear admission is claimed.

Default-off execution reads its switch and returns without capture. Builds without Boost preserve that switch, while explicitly enabling it fails with SCIP_INVALIDCALL and resets false. The Makefile includes the C++ plugin object and matching availability macro; CMake discovery is optional. No mandatory new arithmetic dependency is introduced.

## Independent checks

- Reran the matching final native suite and CTest target: **19 tests passed**, including 32 seeded eight-bit original enumerations, dense interior-count behavior, source flags, added/disabled live rows, rowless hidden checker, countsols, reoptimization, clique/implication/VUB and unknown fixed-variable refusal. Memory checks pass.
- Authored a separate **280-case exact rational oracle** with 1-12 original bits, mixed internal/cross signs, unequal unary costs, disconnected forests, permutations and denominators 1/3/4/7. Exhaustive optimization used original binary assignments and independently generated integer formulas. The actual included C++ DP matched all 280 optima and reconstructed values with zero refusals. Eight literal conversions, including minimum normal/subnormal and a large exponent, round-tripped exactly. C++14 compilation passed with the pinned modern Boost dependency. A trial C++11 supported build failed in that dependency, which requires C++14; the baseline Boost-enabled Makefile already selects C++14.
- Independently adapted the previously authored public bounded-MULTAGGR-owner probe to this plugin: an earlier presolver adds y in [0,1], aggregates y=x0+x1 and deletes the temporary link. Original/active counts remain equal, no clique/VLB/VUB appears, but fixed inventory contains the unknown owner. The final feature executes and refuses with **zero fixings**. This directly checks the cross-campaign inactive-owner failure mode.
- Independently compiled and ran the unavailable-Boost branch with **C++11** against the pinned baseline library: switch starts false, explicit enable returns INVALIDCALL and restores false.
- Inspected final exact-SHA activation/off records: constructed clique32/clique64 and original st_test1 activate at zero nodes with matching primal/dual; five instances each have four identical deterministic baseline/candidate-off tuples including LP counts. Local activation supports no timing claim. Source and diff whitespace checks remain clean.

The mathematical document agrees with the final source and correctly limits its authority, resource bounds and provenance. Any assembled empirical chapter needs its own exact-source/data review. Python's separate fanout resource finding does not affect this native parser, which processes children incrementally and charges their captures.

## Evidence bindings

- `/home/sgusev/worktrees/minlp-scip-binary-count-forest/src/scip/presol_binarycountforest.cpp`: `6c69494a02d3bab55697690ba0cab25d68338578a214762a3f205b4a72e79b1b`.
- `/home/sgusev/worktrees/minlp-scip-binary-count-forest/doc/features/binary-count-forest.md`: `b880dd35bfadb7b46e3a625909570812cf8ed077d8475604cef96529c710d783`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/oracle.py`: `6e0fcfc6d5739000312fa2bc0c6abc456d0c64a51f60f897e89629f914d63955`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/cases.txt`: `c68a76e25a7fcfcbee15ccf368075f1315d5cf9c10a8ca94be30a50194fabb6b`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/kernel.cpp`: `6d0149eb0cfc26dbeba861bbccac88c6325fbf3a64d4880a5afd775eb16dcf0e`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/native-results.log`: `c2b8fa336c5efd8471e02a42a8428c8ba68d239c338dcbad9fac5761d44bbb6f`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/native-tests.log`: `6acc85ca02dd49626413aa674c11f3dedaf3dd56f33c1dabed392f48a10d8aaf`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/bounded-owner.c`: `ed4f8a209d78a9efa4d5124dbf86c59f9a68e3c1de2d8a5c4701f667ef124b9e`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/bounded-owner.log`: `c830f6b816cedb8244b9067024a767c2c5dcb72b6689c739a94099066d0c2967`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/no-boost.log`: `7395676043ce17effc2853b35f09776aa86d610f58bf5b9c4a83ac65076e848b`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/scip/activation.json`: `acb7cab50a5a19d22d0a42913f70ca81e0df6bb913f9ca83afc1ffdeb47012e0`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/scip/offcheck.json`: `7a67726ad3a196e998aaec70ce172b29c35d8249527537065fdc05a4648c73f5`.
