# R130: fixed-anchor affine dominance with complete proof coverage

Status: derived, small reference checker being tested. No native integration or timing yet.

Important refinement to R129: grouping identical slopes and domains does NOT remove distinct polynomial solves from R128, since R128 already shares those exact certificates. It can reduce cheap candidate bookkeeping, but should not be expected to deliver a large additional gain. Cross-slope or cross-domain dominance is the meaningful next target.

Select a bounded number t of feasible anchor patterns using cheap heuristic scores; selection itself need not be correct for validity. For every non-anchor pattern i, check each anchor j using:
- I_i is contained in I_j;
- U_j - L_i + max((s_j-s_i)*left(I_i),(s_j-s_i)*right(I_i)) <= 0.
If either condition fails, retain i. Retain all anchors. Each removed pattern has a direct edge to a retained anchor, so cycles cannot destroy coverage. Discovery and verification cost O(t*n), with fixed t rather than all pairs. A poor heuristic loses pruning opportunities but cannot invalidate the result.

This can suppress distinct scalar polynomials even when slopes differ. An anchor with sufficiently lower constant cost may dominate a high-cost alternative throughout its feasible interval. No assumption about h being convex is required because the common function cancels exactly. The proof applies to ANY shared h as long as every surviving scalar subproblem has a valid global solve or bound.

For a complete original solver certificate, each original candidate interval, root-cost enclosure, and slope must still be derived from original model data and checked. Removing objective minimization does not remove domain/cost verification. The total lower bound may be formed from retained candidate lower bounds alone: true global optimum over all patterns equals that over retained patterns by the pointwise replacement proof. The upper point must belong to a retained pattern and satisfy original constraints.

Bounded anchors cost linear work in candidate count, but are not a universal win. Try t=1 first; no geometric lower-hull construction or unconditional refinement. Overlapping constant enclosures should cause retention, not unsafe numerical tie-breaking.
