# R103: remove the activation-count dimension when zero-throughput choices cannot exhaust it

Status: derived, not yet tested or benchmarked. This is a sufficient state-space reduction for the R102 finite category master, not a new general dynamic-programming principle.

Fix the required numbers f of full and p of partial activities. They consume exactly f+p activations. Let E=K-f-p be the remaining activation allowance. Every other activity is at zero throughput and may be off or empty-on; the latter changes only its fixed charge and consumes one activation.

If E=0, all zero-throughput activities must be off. The count master needs only full and partial counters: O(n*f) transitions up to constant factors, rather than O(n*f*K).

If E>0 and at most m<=E activities have a negative empty-on minus off cost, each full/partial assignment can activate all remaining negative-charge zero-throughput activities without violating K. Replace each zero-throughput category by the cheaper of off and empty-on, retaining the actual binary witness. The full and partial count dynamic program again needs no activation counter. The bound f+p+m<=K is conservative because some negative-charge activities may already be full or partial, but it proves feasibility for every assignment considered.

The condition includes all nonnegative fixed charges (m=0) and a tight required-throughput activation budget (E=0), both common structural regimes. If m>E and E>0, retain the original three-counter master. Do not drop the activation counter just because a particular incumbent uses few empty activations.

For interval-enclosed category costs, each exact lower-cost and upper-cost discrete problem may apply this reduction separately using its scalar cost ordering. Every reconstructed upper assignment must still satisfy the original on-count limit. In the intended model, empty-minus-off is the exact fixed charge, so its sign is shared by both problems.

Potential effect: lower memory and fewer exact-rational additions in the conditional oracle, with no change to the feasible upper witness or certified lower bound. A matched on/off test must include negative-charge fallback cases and zero/full/fractional throughput. Recognition and power evaluation costs remain, so an arithmetic transition reduction does not imply proportional end-to-end acceleration.

## Stronger derived reduction: sorting plus one exceptional partial choice

Once the activation counter is safely removed, the remaining two-counter DP is also unnecessary. Let Z_i be the allowed cheapest zero-throughput category (off only when E=0, otherwise the cheaper feasible off/empty choice). Define full increment A_i=cost(full_i)-cost(Z_i), and partial increment B_i=cost(partial_i)-cost(Z_i).

With no partial activity, choose the f smallest A_i exactly. With one partial activity j, choose the f smallest A_i among i!=j and add B_j. Sort A once. If j is outside the first f positions, the full sum is the ordinary prefix sum. If j is inside, use the first f+1 prefix sum minus A_j. Scanning all j then gives an exact optimum in O(n log n) arithmetic/comparison work. Retain the actual off/empty/full/partial roles and check their on count.

Lower-cost and upper-cost interval problems can sort differently; solve both independently. If the empty-budget condition fails, the original DP remains the safe fallback. This is a sufficient recognized regime, not a claim that every category assignment can be solved by this simple ranking rule.
