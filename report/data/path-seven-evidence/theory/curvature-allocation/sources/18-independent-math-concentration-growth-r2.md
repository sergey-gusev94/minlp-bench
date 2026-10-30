Independent mathematical review of Chapters 30–31, round 2.

Both R1 findings are closed within this narrow static review. I found no new actionable issue in the repairs or the adjacent proof implications inspected. This disposition grants no execution, code, native, runtime, default or publication approval.

The reviewed Chapter 30 SHA256 is `451437ba406e5818a1841e620dd3d1098560041d27f0b4c427e7539fe07d2382`. Chapter 31 remains `b25429b3fa4ebc925363dcffe60bb2bae77fad57d739e90ad34b6bbea61b1921`. The companion [JSON](independent-math-concentration-growth-r2.json) records exact before/after hashes, byte/line counts and read scope for all 104 inputs, the 73 exact source keys, and separate finding dispositions.

**MCG-R1-01 — P2, closed: common-cap domain and cellwise projection**

[Chapter 30, lines 113 onward](/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/report/chapters/30-concentration-moment-extensions.tex:113) now defines the residual caps and the common-cap polytope before applying the vertex rule. Equal original caps give the exact residual domain. Enlarging them to a common cap gives a relaxation and requires concavity and function definition throughout the enlarged evaluation intervals. The upper-evaluated vertex must pass the original caps before its cost bounds the original minimum; a full-model witness must additionally pass the budget and every original row and domain.

The mathematical separation is sound. A capped-simplex vertex has full coordinates and at most one residual. Whole-vertex cancellation makes the lower surrogate exactly the sum of point lower evaluations at that vertex; minimizing all such estimates gives a floor. Upper point evaluations give an upper bound on the common-cap minimum. Sorting full surrogate costs and excluding the residual index selects the correct least surrogate value without requiring identical shifted functions. The zero-residual and full-capacity branches omit the residual term; the same reasoning handles a cap larger than total demand with zero full coordinates.

The added unequal-shift square-root example correctly shows why identical original functions need not retain the common normalized shape needed for heterogeneous-cap majorization. The residual-cap example correctly distinguishes the original minimum 302 from the relaxed cost 104. These examples and the domain qualifications prevent the common-cap theorem from becoming an unsupported unequal-function/unequal-cap greedy solver.

For uncapped groups, the pure-vertex cost branches are concave in the subset sum. For common-cap groups, a fixed cell has a fixed collection of feasible full/residual branches, each concave; their pointwise minimum remains concave, and disjoint group minima add. This proves cellwise concavity, without extending it across cap or reflected-cap breakpoints. The chapter separately preserves the identical-function heterogeneous-cap prefix cells and refuses to inherit them for arbitrary unequal shifted functions and caps.

The four-cap example is correct: the projected cost exceeds 9/4 at both stated endpoints but equals 2 at the midpoint. The revised rule requires a proved concavity cell, certification of every removed component, or a bound valid on the entire removed set. Point-enclosure cancellation alone supplies no global projection-concavity argument. The existing common-cap proof at Chapter 20 lines 142–168 supports the revised selection argument.

**MCG-R1-02 — P2, closed: concrete adverse proposal evidence**

[The new paragraph](/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/report/chapters/30-concentration-moment-extensions.tex:1577) agrees with the five adverse-evidence source notes read in full:

- Stable coordinates: held-out cases 5 and 15 chose upper-support assignments costing 10/9 above the supplied assignment, and the certificate refused closure. Cases 8 and 9 repaired only at theta=0; other lower-bound gaps remain.
- Low-only elimination: the 76-model diagnostic preserves 64 direct certificates, eight unresolved cases and four declines. It establishes neither extra closure nor timed improvement.
- Fixed root-free screen: six positive-slack exclusions per backend versus twelve adaptive/exact comparator exclusions. That note gives no full native target denominator; the separate fused cohort is not substituted for it.
- Fused helper: 8,800 warm calls on eighteen constructed targets preserve twelve infeasibility certificates. Six inside-gap cases stop immediately, six outside-gap cases use one refinement, and six loose-budget cases use two refinements without proving infeasibility. Exact R15 is faster on all six loose-budget cases and one outside-gap case. Preloading excludes conversion, recognition and native model work; no fused-helper native performance or default dispatch result follows.
- Structured KKT proposal: an initializer-matched ablation remains necessary before attributing gains to Newton.

These are honest source-reported limitations. They do not authenticate raw evidence, prove a false certificate, add successful studies, or turn numerical proposals into complete solvers. The adjacent root-free section still separates fixed unconditional corrections from reciprocal-sublevel conditional refinements; the proposal section still requires original primal checks and a global lower bound covering all assignments/counts. The six current coverage contracts preserve these distinctions.

**Identity checks and unchanged scope**

The exact 35 concentration source keys and 38 growth source keys match R1 and the U01–U06 assignment inventory, with no duplicates, missing or extra edges, materialized-source mismatches or manifest mismatches. Group counts remain 2/9/21/3 and 17/21. All declared source-location labels exist. The sorted compact-JSON concentration `(id,path,SHA256)` digest reproduces the author's `458bd81c7592e80d679060fe3342f9f2a75d95ea63b5b2a83602bd6cc55a9b7c`. Fifteen supplemental growth-note manifest identities also match. These are bookkeeping checks, not 73 independent proof approvals.

Exactly three of R1's 102 inputs differ: Chapter 30, its coverage JSON and its handoff. The other 99 inputs and both R1 review artifacts retain their exact hashes. Current coverage is `2fb638a8a45c0325937c1647b17bb92ebc8699eac684d20dac430a5d406e03f5`; current handoff is `71acf1760de3ef8e817cd61b82c6c93ef0de6a725681e6ae14afd55187cbe69c`. All 104 inputs stayed unchanged during this review's recorded before/after window.

Reverse-applying the handoff diff in memory reconstructs the exact R1 Chapter 30 hash `135fa49a83c663a415567c59a2da2d4fc5b8ada2dc8e02c6cf31d8d02939269b`. Regenerating the diff reproduces its exact SHA256 `7554a98bbd56ec97d3034809d3a57e768aa6c024d7860da7d2692863619438bf`. Thus the entire chapter delta is confined to the two stated hunks; R15, general-power and other chapter arguments outside them are unchanged.

Chapter 31, growth coverage/handoff and all 38 growth bodies are identical to their R1 identities. R1's no-actionable-mathematical-finding disposition under the explicit growth hypotheses remains the prior review boundary. I did not reread that full chapter or those 38 bodies and grant no broader growth acceptance.

**Assurance limits and actual checks**

This new reviewer read six primary bodies in full: extended concentration, stable local support coordinates, bordered low-only elimination, root-free count integrality, fused count refinement and structured KKT proposal. The other 67 assigned primary bodies and fifteen supplemental bodies were identity-checked without fresh body review. Decisive untruncated Chapter 30 reads cover lines 69–222, 852–968, 1160–1345 and 1535–1635; Chapter 20 was read at lines 130–180. Both handoffs and the R1 Markdown review were read. JSON parsing inspected the recorded fields and identity/location mappings, without a claim of reading every repeated metadata field as prose.

The complete R1 chapter preimage is cryptographically reconstructed. For the coverage JSON and handoff, exact prior hashes agree with immutable R1 records, but no complete independently inspected R1 byte preimages or full metadata diffs were available in this narrow bundle. Consequently, the author's claim that exactly six metadata contracts changed is not independently proved byte-for-byte. The current six contracts and all source identities were checked. This limit does not leave either mathematical repair unresolved.

Actual checks used scoped text reads and inline standard-library Python for byte/line/SHA256 snapshots, exact R1/universe/manifest comparisons, location checks and reversible diff validation. All passed. The targeted pre-write `git status --short --` on the two output paths was empty. Initial broad filename discovery and combined metadata/chapter output were truncated; decisive passages and source bodies were subsequently read without truncation. No project import, test, mathematical executable check, solver/native call, build, TeX compilation, benchmark, resource job or CI inspection ran. No delegation occurred.

Only these two new review files were written. Old published evidence was not edited; its complete archive, all ledgers/master files and raw experimental provenance were not independently inventoried. No producer/admission/adapter code body, native exposure, performance result or default decision was approved. The parent retains responsibility for integration and any separately authorized qualification.

The final targeted document check parsed this review JSON, counted 104 input records, 73 source identity records and two closed findings, and found no input drift since the after snapshot. Targeted git status lists exactly the two named review paths as new untracked files. These are document checks only.

