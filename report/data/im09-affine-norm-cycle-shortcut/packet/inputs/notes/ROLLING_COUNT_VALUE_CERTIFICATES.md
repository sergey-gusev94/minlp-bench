# Rolling-count certificates for value-only families
Status: theoretical design only. Not implemented or benchmarked. Rolling DP memory reduction itself is standard, not claimed as a new primitive.

Current family construction retains binary witnesses for each count, and the original DP retains predecessor information. For an explicit VALUE-ONLY API, that output/storage requirement can be removed.

Use the same fixed-root cycle DP but retain only previous/current layers of (last bit,count) optimum costs. Add the closing-edge cost and violation exactly once. This computes every h_j with O(nK) arithmetic and O(K) working state, up to constant root/bit factors. No predecessor paths are needed to establish the optimal VALUES: induction over finite predecessor sets proves that every finite state value is attained by at least one binary path. Closing the cycle proves an attaining binary assignment exists.

Combine those exact h_j values with the source-verified free-ellipsoid support theorem and the envelope. This proves a continuous/binary attaining assignment EXISTS for each supported budget even when no explicit binary witness vector is retained. A checker can recompute the value DP once from the immutable source, then retain the verified h_j/envelope/family identifier for later symbolic-value queries.

Do not present this as a drop-in improvement for the full-primal API:
- A caller requesting an explicit assignment requires backtracking information or recomputation. That time/memory must be charged.
- Original source description/proof storage remains at least its own sparse size; O(K) is DP working state, not total process memory.
- A certificate received by an untrusted checker still needs source/DP verification; a Boolean trusted flag alone is not a portable mathematical proof.
- Extra original constraints beyond the strict free-fiber family invalidate analytic attainment unless separately proved.
- The existing all-witness benchmark remains unchanged and cannot be relabeled as measuring this memory-saving variant.

Potential use: exact optimal-value queries, certified dual bounds, or interactive budget curves where explicit primal vectors are requested only occasionally. Measure against the same value-only output requirement, not against a baseline forced to return more information.
