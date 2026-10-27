# Exact interval quotas for constrained assignment counts

The existing sorted-block theorem and source/live/native ownership contract are unchanged. The new step replaces complete count-vector enumeration when every retained count row has the required interval form. All references to group positions below use the already verified Monge order, not declaration order.

Let a retained row have coefficient vector a and integer sides l,u. Find two distinct levels base and base+delta, delta nonzero, whose second level occupies exactly one contiguous group interval [s,t]. Try the complementary level as well. When both choices are intervals, prefer the prefix interval (s=0), since its initial prefix total is known and needs no memory. A row with more than two coefficient levels or neither contiguous choice is not eligible for this DP. Since total group counts equal N, the row is exactly

    l - base*N <= delta * sum_{g=s}^t k_g <= u - base*N.

Signed integer ceiling and floor division normalize this to L <= sum_[s,t] k_g <= U, intersected with [0,N]. Infinite source sides remain absent. A contradictory interval produces no attaining point; it does not authorize an infeasibility result. The source row remains retained for the final exact original quota check.

Write S_j=sum_{g<j} k_g. An interval row is L <= S_(t+1)-S_s <= U. At the boundary before processing group j, keep the used total S_j and the saved S_s for each distinct nonzero start s<j whose row has not yet closed (some corresponding end is at least j). S_0=0 is implicit. A start equal to j uses current S_j directly. Rows sharing a start share one saved value. Before optimization, compute these start sets at every boundary; more than two saved starts makes the interval method inapplicable and preserves the old complete-enumeration fallback.

A transition chooses the next count k_j within existing per-group bounds and N-S_j. Add the exact existing block cost

    phi_j(S_j,k_j) = B_j(k_j) + P_j(S_j+k_j)-P_j(S_j).

Test every row ending at j using the new used total minus its remembered start prefix. Reject an invalid transition. At the next boundary, remember S_j for newly opened starts and forget any start whose final row has closed. Store the cheapest cost for each resulting tuple (new used total, retained start prefixes).

This merge is exact. At a fixed boundary, equal tuples give the same future block costs because their used total is equal. They give the same future quota tests because every past start still needed by an unclosed row is retained. Closed rows have already been tested, and starts not yet opened will receive future used totals. Their feasible continuations are therefore identical. Retaining the cheapest prefix loses no global optimum, even when the monotone pair profiles are signed and count costs are nonconvex. A 7-bit count per group preserves one full attaining history; there are at most eight groups and each count is at most64, so56 bits suffice.

The tuple key uses base N+1, with used total followed by at most two saved values. Thus it is injective and below 65^3, within uint32. Fixed open addressing stores frontier entries; hash collisions affect work only, not equality. Each transition attempt pays one work checkpoint covering its initial hash lookup; each additional collision probe pays another checkpoint. The shared interval budget is5,000,000 such checkpoints, with periodic SCIP stop polling. Each frontier has at most 100,000 states and the hash has 262,144 slots, so insertion has an empty slot and no unbounded allocation. Two bounded frontier arrays and one hash table are freed before returning. Allocation, work or state exhaustion returns no point, bound or infeasibility claim and does not switch to enumeration after a partial DP. The earlier500,000-checkpoint source/ordinary-search budget remains separate.

At the final boundary, only a state using all N items supplies a candidate. Reconstruct its counts, recheck every retained original count row exactly, build the same sorted blocks, and verify the original polynomial and exact objective carrier as before. All original/live source and native metadata checks still precede fixing; an explicit final SCIP stop check now also precedes publication.

The original 64-item/eight-group caps remain. The total-column cap increases from257 to513, so a full40-by-eight assignment and the objective carrier are representable. The original96-row cap remains. The retained-quota cap rises from24 to 32 because a native NL reader represents the eight two-sided group bounds and five two-sided interval quotas as26 separate genuine affine rows. The integer arithmetic limit2^40, expression syntax/depth and native ownership boundaries remain. General weighted/noninterval count rows and more than two saved starts use the existing bounded complete enumeration, decided before interval optimization begins.
