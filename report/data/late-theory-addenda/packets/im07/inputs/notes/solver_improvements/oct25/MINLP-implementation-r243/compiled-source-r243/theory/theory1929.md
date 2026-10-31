# R111: constant-category shortest augmentations with lazy switch heaps

Status: derived only, unimplemented and untested. This specializes classical shortest-augmenting-path flow to a fixed number of assignment categories; novelty versus fixed-destination transportation algorithms is unresolved.

At an intermediate flow of value k, retain the k assigned activities and n-k unassigned activities. A shortest simple augmenting path starts with one unassigned activity, then switches previously assigned activities between categories, and ends in a category with available sink capacity. Compress source-to-category arcs to the cheapest unassigned activity cost, and category-to-category arcs to the cheapest assigned switch cost. Retain the empty/off quota residual arcs from R110.

There are only four category nodes plus source and sink. Any shortest augmenting path can be chosen simple because the current value-k flow is minimum cost and has no negative residual cycle. A simple category path visits each category at most once, so its switch witnesses come from distinct assigned categories and are distinct activities. The starting activity is unassigned and cannot collide with them. The compressed minimum path therefore lifts to a valid original augmenting path of exactly the same cost.

For four categories, all simple category paths can be enumerated with a fixed constant number of possibilities (at most 64 ordered nonempty category sequences before endpoint filtering). Sending n unit augmentations yields the exact value-n assignment by the standard successive-shortest-path invariant.

Rebuilding switch minima by scanning all activities at every augmentation gives O(n^2) arithmetic work, without full-network shortest-path heaps. A stronger implementation maintains one lazy heap for each category pair and one for each source/category choice. Each augmentation assigns one new activity and changes at most three previously assigned activities. Only those memberships need updates. Each changed activity inserts at most a constant number of switch entries, and a generation counter invalidates old entries.

Consequently the total number of inserted and discarded heap entries is O(n) for this fixed category count. Heap operations cost O(log n); compressed path evaluation is constant work per augmentation. This suggests O(n log n) arithmetic/comparison work and O(n) stored entries for the complete rational category assignment, not merely an optimality gate. Exact bit complexity and practical constants remain unproved experimentally.

Important invariants: source reverse arcs cannot help a shortest simple source-to-sink path; all prior assigned activities remain assigned, though their categories may change. Empty/off quota availability must use current empty counts. Full/partial/zero sink capacities must be respected at every augmentation. A compressed shortest path may use either an activity switch or a quota edge between the same category pair; retain the actual edge witness.

The final assignment must pass the existing full-network exact primal/dual certificate, constructed from R110 residual potentials. This gives an independent check without trusting the compressed shortest-path implementation. No performance claim or production activation is justified until exhaustive small cases, boundary quotas, negative costs, stale heap entries and original-model tests pass.

Potential value: remove the remaining general-flow fallback bottleneck for the fixed-category throughput class, while keeping simpler ranking where cheaper. This does not generalize to arbitrary numbers of categories or unequal-capacity concave knapsack.
